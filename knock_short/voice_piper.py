#!/usr/bin/env python3
"""STEP 2 (Piper edition): local neural TTS, exact pauses, studio-style polish.

    python voice_piper.py                       # en_US-john-medium (default)
    python voice_piper.py --voice en_US-ryan-high --pitch -1.5

Writes voice.mp3, words.json, voice.srt and script.md in the same format as
voice.py (edge-tts), so make_short.py works unchanged.

Performance: per-line STYLE (hushed whisper, trembling voice, nervous breaths,
"Mom" through the door, low double on the twist) + room tone.

Pipeline: each sentence is synthesized separately (Piper), silence-trimmed and
joined with hand-set pauses -> pitch down ~1 semitone, warmth EQ, gentle
compression, short room reflection -> Whisper word timestamps per sentence.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from story import CONCEPTS, LINES, PICK_REASON  # noqa: E402

PIPER_DIR = HERE.parent / "manhua_extra" / ".cache" / "piper"
SR = 48000
LEAD = 0.10
GAP_SENT = 0.24                    # between sentences inside a line
GAP_LINE = 0.28                    # between lines
GAP_AFTER = {12: 0.45,             # "...from my closet." -> beat before the knocks
             13: 0.40, 17: 0.55, 18: 0.6, 19: 0.5}   # around the twist
GAP_INSIDE = {13: 0.34}            # "Knock. Knock. Knock."

# Per-line performance. len = Piper length scale (pace), hush = 0..1 whisper mix,
# shake = trembling voice (vibrato + tremolo), double = low demonic layer,
# breath = nervous inhale before the line, mom = the thing imitating Mom.
STYLE = {
    0: dict(len=0.97, hush=0.30),
    1: dict(len=0.95),
    2: dict(len=0.98, hush=0.20),
    3: dict(len=1.08, hush=0.60, breath=1),
    4: dict(len=0.95, shake=0.4),
    5: dict(mom=True, len=1.04),
    6: dict(len=1.02, shake=0.6, breath=1),
    7: dict(len=0.90, shake=0.6),
    8: dict(len=0.90, shake=0.7),
    9: dict(len=1.04, hush=0.50, breath=1),
    10: dict(len=0.93, shake=0.7),
    11: dict(len=0.93, shake=0.8),
    12: dict(len=1.05, hush=0.60, shake=0.6, breath=1),
    13: dict(len=1.00, hush=0.75),
    14: dict(len=0.88, shake=1.0, breath=1),
    15: dict(len=0.98, hush=0.40, shake=0.8),
    16: dict(len=0.92, shake=0.9),
    17: dict(len=1.02, hush=0.40, breath=1),
    18: dict(len=1.04, hush=0.50),
    19: dict(len=1.04, hush=0.60, double=0.30),
    20: dict(len=1.04, hush=0.62, double=0.35, breath=1),
}
MOM_VOICE = "en_US-amy-medium"


def _sos_bp(lo, hi, order=4):
    from scipy.signal import butter
    return butter(order, [lo, hi], btype="band", fs=SR, output="sos")


def bp(x, lo, hi):
    from scipy.signal import sosfiltfilt
    return sosfiltfilt(_sos_bp(lo, hi), x).astype(np.float32)


def whisperize(x):
    """Channel vocoder with a noise carrier: voiced speech -> breathy whisper."""
    rng = np.random.default_rng(len(x))
    noise = rng.normal(0, 1, len(x)).astype(np.float32)
    edges = np.geomspace(220, 7800, 19)
    out = np.zeros(len(x), np.float32)
    k = int(0.012 * SR)
    win = np.ones(k, np.float32) / k
    for lo, hi in zip(edges[:-1], edges[1:]):
        env = np.sqrt(np.convolve(bp(x, lo, hi) ** 2, win, mode="same"))
        out += bp(noise, lo, hi) * env
    return out / max(1e-6, np.abs(out).max())


def shake(x, amount, seed=0):
    """Frightened voice: irregular vibrato (pitch wobble) + tremolo."""
    t = np.arange(len(x)) / SR
    rng = np.random.default_rng(seed)
    f1, f2 = 5.2 + rng.uniform(-0.4, 0.4), 8.7 + rng.uniform(-0.6, 0.6)
    lfo = np.sin(2 * np.pi * f1 * t) + 0.45 * np.sin(2 * np.pi * f2 * t + 1.3)
    delay = (0.0011 + 0.0009 * amount * lfo) * SR          # +-~1.5 % pitch wobble
    y = np.interp(np.arange(len(x)) - delay, np.arange(len(x)), x).astype(np.float32)
    trem = 1 - 0.11 * amount * (0.5 + 0.5 * np.sin(2 * np.pi * (f1 * 1.1) * t))
    return y * trem


def pitch(x, semis):
    ratio = 2 ** (semis / 12)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1",
                          "-i", "-", "-af", f"asetrate={int(SR * ratio)},aresample={SR},"
                          f"atempo={1 / ratio:.5f}", "-f", "f32le", "-"],
                         input=x.astype(np.float32).tobytes(), capture_output=True).stdout
    y = np.frombuffer(pcm, np.float32)
    return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]


def mom_through_door(x):
    """Female voice behind a closed door, with a detuned second copy: not quite Mom."""
    y = bp(x, 180, 3200) * 1.2
    unc = pitch(x, 0.45)
    unc = np.roll(bp(unc, 180, 3200), int(0.02 * SR)) * 0.32
    y = y + unc
    # small hallway behind the door
    out = y.copy()
    for d, g in ((0.031, 0.35), (0.057, 0.25), (0.089, 0.16), (0.140, 0.09)):
        out[int(d * SR):] += y[:-int(d * SR)] * g
    return out * 0.85


def breath(seed, dur=0.42, level=0.09):
    """Short nervous inhale: band-limited noise with an asymmetric envelope."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    env = np.sin(np.pi * np.clip(t * 1.15, 0, 1)) ** 1.6 * (0.7 + 0.3 * t)
    nz = rng.normal(0, 1, n).astype(np.float32)
    b = bp(nz, 500, 2600) + 0.4 * bp(nz, 2600, 5500)
    return (b / np.abs(b).max() * env * level).astype(np.float32)


def perform(x, st, seed):
    peak = max(1e-6, np.abs(x).max())
    x = x / peak * 0.8
    if st.get("mom"):
        return mom_through_door(x)
    if st.get("shake"):
        x = shake(x, st["shake"], seed)
    h = st.get("hush", 0.0)
    if h:
        w = whisperize(x) * 0.8
        x = x * (1 - h) * (1 - 0.35 * h) + w * h
    if st.get("double"):
        x = x + pitch(x, -7) * st["double"]
    return x


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))


def decode(path, sr=SR):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1",
                          "-ar", str(sr), "-"], capture_output=True).stdout
    return np.frombuffer(pcm, np.float32).copy()


def piper(text, model, out, length, noise, noise_w):
    r = subprocess.run([sys.executable, "-m", "piper", "-m", str(model), "-f", str(out),
                        "--length-scale", str(length), "--noise-scale", str(noise),
                        "--noise-w-scale", str(noise_w), "--sentence-silence", "0"],
                       input=text, text=True, capture_output=True)
    if r.returncode or not Path(out).exists():
        sys.exit(r.stderr[-1500:])


def trim(a, thr_db=-45):
    hop = int(0.01 * SR)
    env = np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, mode="same"))
    idx = np.flatnonzero(env > 10 ** (thr_db / 20))
    if not len(idx):
        return a
    s0 = max(0, idx[0] - int(0.03 * SR))
    s1 = min(len(a), idx[-1] + int(0.06 * SR))
    out = a[s0:s1].copy()
    f = int(0.01 * SR)
    out[:f] *= np.linspace(0, 1, f)
    out[-f:] *= np.linspace(1, 0, f)
    return out


def polish(inp, out, pitch_semitones):
    """Pitch down without changing tempo + warm, compressed, slightly roomy voice."""
    ratio = 2 ** (pitch_semitones / 12)
    chain = ",".join([
        f"asetrate={int(SR * ratio)}", f"aresample={SR}", f"atempo={1 / ratio:.5f}",
        "highpass=f=65", "lowpass=f=11500",
        "equalizer=f=140:t=q:w=1.0:g=2.5",     # chest warmth
        "equalizer=f=420:t=q:w=1.2:g=-2",      # remove boxiness
        "equalizer=f=3200:t=q:w=1.4:g=2",      # presence / intelligibility
        "equalizer=f=7000:t=q:w=2:g=-2.5",     # tame synthetic fizz/sibilance
        "acompressor=threshold=0.12:ratio=3:attack=8:release=120:makeup=1.6",
        "aecho=0.9:0.55:23|41|67:0.10|0.07|0.04",   # small dark room
    ])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), "-af", chain,
                    "-ar", str(SR), "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k",
                    str(out)], check=True)


def align_sentence(model, audio16k, ref_tokens, offset, dur):
    """Whisper word timestamps for one sentence, mapped onto the script tokens."""
    segs, _ = model.transcribe(audio16k, language="en", word_timestamps=True,
                               beam_size=5, condition_on_previous_text=False)
    hyp = []
    for s in segs:
        for w in s.words:
            for t in re.findall(r"[a-z0-9']+", w.word.lower().replace("’", "'")):
                hyp.append((norm(t), w.start, w.end))
    ref_n = [norm(t) for t in ref_tokens]
    # Whisper writes "3 a.m." -> "3","am"; merge-friendly comparison
    sm = difflib.SequenceMatcher(a=ref_n, b=[h[0] for h in hyp], autojunk=False)
    times = [None] * len(ref_tokens)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (hyp[b + k][1], hyp[b + k][2])
    # interpolate unmatched tokens by character length
    known = [i for i, t in enumerate(times) if t]
    if not known:
        tot = sum(len(t) for t in ref_n) or 1
        acc = 0.0
        for i, t in enumerate(ref_n):
            s = dur * acc / tot
            acc += len(t)
            times[i] = (s, dur * acc / tot)
    else:
        for i in range(len(times)):
            if times[i] is None:
                prev = max([k for k in known if k < i], default=None)
                nxt = min([k for k in known if k > i], default=None)
                s0 = times[prev][1] if prev is not None else 0.0
                s1 = times[nxt][0] if nxt is not None else dur
                span = [j for j in range(i, len(times)) if times[j] is None and
                        (nxt is None or j < nxt)]
                step = (s1 - s0) / max(1, len(span))
                for k, j in enumerate(span):
                    times[j] = (s0 + k * step, s0 + (k + 1) * step)
    return [(tok, offset + s, offset + e) for tok, (s, e) in zip(ref_tokens, times)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="en_US-john-medium")
    ap.add_argument("--length", type=float, default=0.93, help="Piper length scale")
    ap.add_argument("--pitch", type=float, default=-1.0, help="semitones")
    ap.add_argument("--noise", type=float, default=0.667)   # livelier, less robotic
    ap.add_argument("--noise-w", type=float, default=0.85)
    args = ap.parse_args()
    model = PIPER_DIR / f"{args.voice}.onnx"
    if not model.exists():
        sys.exit(f"model not found: {model}")

    build = HERE / "build" / "piper"
    build.mkdir(parents=True, exist_ok=True)
    pieces, plan = [np.zeros(int(LEAD * SR), np.float32)], []
    clean_pieces = [np.zeros(int(LEAD * SR), np.float32)]
    mom_model = PIPER_DIR / f"{MOM_VOICE}.onnx"
    t = LEAD
    k = 0

    def add(a_styled, a_clean):
        pieces.append(a_styled)
        clean_pieces.append(a_clean)

    for li, (line, _) in enumerate(LINES):
        st = STYLE.get(li, {})
        sents = re.findall(r"[^.!?]+[.!?]*", line)
        sents = [s.strip() for s in sents if s.strip()]
        if st.get("breath"):
            # replace the end of the previous pause with an inhale
            br = breath(li, dur=0.34)
            pieces[-1] = pieces[-1][:max(int(0.05 * SR), len(pieces[-1]) - int(0.24 * SR))]
            clean_pieces[-1] = clean_pieces[-1][:len(pieces[-1])]
            t = sum(len(p) for p in pieces) / SR
            add(br, np.zeros_like(br))
            add(np.zeros(int(0.04 * SR), np.float32), np.zeros(int(0.04 * SR), np.float32))
            t += len(br) / SR + 0.04
        for si, sent in enumerate(sents):
            wav = build / f"s{k:03d}.wav"
            mdl = mom_model if st.get("mom") else model
            piper(sent, mdl, wav, args.length * st.get("len", 1.0), args.noise, args.noise_w)
            a = trim(decode(wav))
            add(perform(a, st, k), a)
            plan.append({"line": li, "text": sent, "start": t, "dur": len(a) / SR})
            t += len(a) / SR
            last = si == len(sents) - 1
            gap = (GAP_AFTER.get(li, GAP_LINE) if last else GAP_INSIDE.get(li, GAP_SENT))
            if li == len(LINES) - 1 and last:
                gap = 0.25
            z = np.zeros(int(gap * SR), np.float32)
            add(z, z)
            t += len(z) / SR
            k += 1
    raw = np.concatenate(pieces).astype(np.float32)
    clean = np.concatenate(clean_pieces).astype(np.float32)
    # room tone: faint noise floor so pauses never sound digitally dead
    rng = np.random.default_rng(3)
    tone = bp(rng.normal(0, 1, len(raw)).astype(np.float32), 60, 4000)
    raw = (raw + tone / np.abs(tone).max() * 10 ** (-58 / 20)).astype(np.float32)
    raw_wav = build / "voice_dry.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1",
                    "-i", "-", "-c:a", "pcm_s16le", str(raw_wav)], input=raw.tobytes(),
                   check=True)
    polish(raw_wav, HERE / "voice.mp3", args.pitch)

    # word timings: Whisper per sentence (pitch shift keeps timing, so dry audio is fine)
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    from faster_whisper import WhisperModel
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    words = []
    for p in plan:
        s0 = int(p["start"] * SR)
        seg = clean[s0:s0 + int(p["dur"] * SR)]
        seg16 = seg[::3].copy()               # 48k -> 16k (speech band is fine)
        toks = [x for x in re.findall(r"[A-Za-z0-9’']+", p["text"])]
        for tok, ws, we in align_sentence(wm, seg16, toks, p["start"], p["dur"]):
            words.append({"text": tok, "start": round(ws, 3), "end": round(we, 3),
                          "line": p["line"]})

    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", str(HERE / "voice.mp3")],
                               capture_output=True, text=True).stdout)
    (HERE / "words.json").write_text(json.dumps({"duration": dur, "words": words}, indent=1))

    def fmt(x):
        m, s = divmod(x, 60)
        return f"00:{int(m):02d}:{s:06.3f}".replace(".", ",")
    (HERE / "voice.srt").write_text("\n".join(
        f"{i}\n{fmt(w['start'])} --> {fmt(w['end'])}\n{w['text']}\n"
        for i, w in enumerate(words, 1)))

    starts = {}
    for w in words:
        starts.setdefault(w["line"], w["start"])
    md = ["# Script — \"Three Knocks\"", "", "## Concepts", ""]
    for i, c in enumerate(CONCEPTS, 1):
        md.append(f"{i}. **{c['title']}** — {c['logline']}")
    md += ["", f"**Pick:** {PICK_REASON}", "",
           f"## Voiceover (Piper {args.voice}, length {args.length}, pitch {args.pitch:+} st, "
           "warm EQ + compression + small room)", "",
           "| Time | Line | Shot |", "|---|---|---|"]
    for li, (line, shot) in enumerate(LINES):
        x = starts.get(li, 0)
        md.append(f"| {int(x // 60)}:{x % 60:05.2f} | {line} | {shot} |")
    nwords = sum(len(l.split()) for l, _ in LINES)
    md += ["", f"Words: {nwords} · Voice length: {dur:.1f} s"]
    (HERE / "script.md").write_text("\n".join(md) + "\n")
    print(f"voice={args.voice} words={len(words)} duration={dur:.2f}s")


if __name__ == "__main__":
    main()
