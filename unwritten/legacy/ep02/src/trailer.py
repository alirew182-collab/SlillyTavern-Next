#!/usr/bin/env python3
"""Vertical trailer (60–75 s) + two 15–20 s teasers, re-rendered in 9:16.

    python src/trailer.py trailer | teaser_funny | teaser_scary | cover | all
"""
import json
import math
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio_mix as AM  # noqa: E402
import voices as V  # noqa: E402
from common import (AUDIO, BUILD, CYAN, FIRE, GOLD, INK, OUT, SR, WHITE, ease_out, font,  # noqa: E402
                    load_script, read_wav, write_wav)

W, H, FPS = 1080, 1920, 30
BPM = 100
BEAT = 60 / BPM
TR = BUILD / "trailer"
TR.mkdir(parents=True, exist_ok=True)
SAFE_X1 = W - 140          # right UI column
SAFE_Y0, SAFE_Y1 = 200, H - 400

NEW_LINES = {"T001": ("Kai", "The Author wants me deleted. I have seventy-two hours.", "tense")}


def lines_by_text():
    data = load_script()
    tl = json.loads((AUDIO / "timeline.json").read_text())
    return {l["text"]: l for l in tl["lines"]}, tl


def new_line_wav(lid):
    out = AUDIO / "vox" / f"{lid}.wav"
    if not out.exists():
        spk, text, emo = NEW_LINES[lid]
        raw, _ = V.synth_raw(lid, spk, text, emo)
        write_wav(out, V.process(raw, spk))
    return out


# ---------------------------------------------------------------------------
# cut specs. Each item: ("clip", line text, {opts}) or ("broll", beats, visual, {opts})
# opts: visual=override, alts=[visuals for extra cuts], cut=seconds to keep, hit=True (BRAAM),
#       sfx=[...], flags
# ---------------------------------------------------------------------------
TRAILER = {
    "headline": ["UNWRITTEN · EPISODE 2", "HE'S BEING ERASED"],
    "items": [
        ("new", "T001", {"visual": "archive_red | kai:shock closeup erasing | ui:timer 72 red", "hit": True,
                         "chime": True}),
        ("clip", "And my name tag finally said Kai. Not butler number two. Kai.", {"visual": "manor_dawn | kai:smirk", "alts": ["manor_dawn | kai:smirk closeup", "garden_day | lucien:smile"]}),
        ("clip", "Then I blinked, and one letter was gone.", {"visual": "name_tag | text:KA", "hit": True}),
        ("clip", "Unauthorized character detected. Deletion scheduled in seventy-two hours.",
         {"alts": ["servant_room | kai:shock closeup | ui:timer 72 red", "mirror | kai:shock erasing | ui:timer 72 red"]}),
        ("clip", "Seventy-two hours? I just survived three chapters! Can I at least get a weekend?", {}),
        ("clip", "Request denied.", {"hit": True}),
        ("clip", "I'm sorry. Who are you again?", {}),
        ("clip", "...Kai? Are you feeling okay?", {}),
        ("clip", "Name spoken by the main character. Deletion delayed: twelve hours.", {}),
        ("clip", "Hello, Kai. Or should I say, hello, typo.", {"hit": True}),
        ("clip", "So here is a generous offer. Walk out of the story quietly, and I send you home.",
         {"alts": ["phone_comment"]}),
        ("clip", "Then no deal.", {"hit": True}),
        ("clip", "I spared this house because of your words. Lie to me again, and I burn it twice.",
         {"alts": ["great_hall | crowd_silhouettes"]}),
        ("clip", "Behind the door was a room that couldn't fit inside the manor.", {"alts": ["archive | pages"]}),
        ("clip", "Let's start with the maid. Elsa was never here.", {"hit": True,
                                                               "alts": ["archive_red | elsa:shock erasing"]}),
        ("clip", "Deletion accelerated. Time remaining: ten minutes.",
         {"alts": ["archive_red | kai:shock closeup erasing | ui:timer 0.17 red"]}),
        ("clip", "Close the book, Kai. It was a nice story. It just wasn't yours.", {"riser": True}),
        ("silence", 0.55),
        ("clip", "Then let's read.", {"cut": 0.45, "cut_words": ["Then", "let's—"],
                                  "visual": "archive_red | kai:shout closeup | speed_lines", "end_black": 0.35}),
        ("clip", "You said you could write it better. Prove it.", {"visual": "servant_room | ui:prove gold",
                                                                "chime": True}),
        ("tail", 2.6, {"text": ["FULL EPISODE", "ON THE CHANNEL"]}),
        ("loop", 0.9, {"visual": "archive_red | kai:shock closeup erasing | ui:timer 72 red"}),
    ],
}

TEASER_FUNNY = {
    "headline": ["HE NEEDS PEOPLE", "TO SAY HIS NAME"],
    "items": [
        ("clip", "Name spoken by a named character. Deletion delayed: six hours.", {"hit": True}),
        ("clip", "Excuse me, sir. Could you say Kai? Just once. For science.", {}),
        ("clip", "Background characters carry no narrative weight.", {"hit": True}),
        ("clip", "Kai. Kai! Yes, Kai. Is this a test? Why does it feel like a test?", {"hit": True}),
        ("tail", 2.2, {"text": ["FULL EPISODE", "ON THE CHANNEL"]}),
    ],
}

TEASER_SCARY = {
    "headline": ["HE DELETES PEOPLE.", "ONE WORD AT A TIME."],
    "items": [
        ("clip", "Hello, Kai. Or should I say, hello, typo.", {"hit": True,
                                                         "alts": ["library | editor:smile closeup"]}),
        ("clip", "And you are the biggest mistake this book has ever had.", {}),
        ("clip", "Let's start with the maid. Elsa was never here.", {"hit": True,
                                                               "alts": ["archive_red | elsa:shock erasing"]}),
        ("clip", "Elsa flickered. Like a candle in wind. Her outline began to blur.",
         {"visual": "archive_red | elsa:shock erasing"}),
        ("clip", "Close the book, Kai. It was a nice story. It just wasn't yours.", {"riser": True}),
        ("silence", 0.5),
        ("tail", 2.4, {"text": ["FULL EPISODE", "ON THE CHANNEL"]}),
    ],
}


def plan(spec):
    """Place clips on the beat grid -> trailer timeline (lines in Renderer format) + audio plan."""
    by_text, tl = lines_by_text()
    lines, audio, hits, risers, silences = [], [], [], [], []
    t = 0.0
    pending_silence = 0.0

    def snap(x):
        return math.ceil(x / (BEAT / 2) - 1e-6) * (BEAT / 2)

    for item in spec["items"]:
        kind = item[0]
        if kind == "silence":
            pending_silence = item[1]
            continue
        if kind in ("tail", "loop"):
            opts = item[2]
            start = t + 0.15
            lines.append({"id": f"TAIL{len(lines)}", "speaker": "none", "text": "", "emotion": "neutral",
                          "sfx": [], "visual": opts.get("visual", "manor_ext_night"), "start": start,
                          "end": start + item[1], "dur": item[1], "chime_at": None, "scene": "tr",
                          "overlay_text": opts.get("text"), "kind": kind})
            t = start + item[1]
            continue
        opts = item[2]
        if kind == "new":
            lid = item[1]
            new_line_wav(lid)
            spk, text, emo = NEW_LINES[lid]
            src = {"id": lid, "speaker": spk, "text": text, "emotion": emo, "sfx": [], "visual": opts["visual"]}
        else:
            src = by_text[item[1]]
        wav = read_wav(AUDIO / "vox" / f"{src['id']}.wav")
        if opts.get("cut"):
            wav = wav[:int(opts["cut"] * SR)].copy()
            f = int(0.012 * SR)
            wav[-f:] *= np.linspace(1, 0, f)
        dur = len(wav) / SR
        gap = 0.18 if t > 0 else 0.0
        start = snap(t + gap + pending_silence) if t > 0 else 0.15
        chime_at = None
        if src["speaker"] == "System" or opts.get("chime"):
            chime_at = start if t > 0 else 0.0
            start += 0.3 if t > 0 else 0.15
        if pending_silence:
            silences.append((start - pending_silence, start - 0.02))
            pending_silence = 0.0
        vis = opts.get("visual", src["visual"])
        ln = {"id": src["id"], "speaker": src["speaker"], "text": src["text"], "emotion": src["emotion"],
              "sfx": [s for s in src.get("sfx", []) if s not in ("silence",)], "visual": vis, "start": round(start, 3),
              "end": round(start + dur, 3), "dur": round(dur, 3), "chime_at": chime_at, "scene": "tr",
              "cut": opts.get("cut"), "cut_words": opts.get("cut_words")}
        if opts.get("glitch"):
            ln["emotion"] = "glitch"
        lines.append(ln)
        audio.append((src["id"], start, wav))
        if opts.get("hit"):
            hits.append(start - 0.02)
        if opts.get("riser"):
            risers.append(start + dur)
        # extra cuts every ~1.2-1.8 s inside long clips (beat-aligned)
        alts = opts.get("alts", [])
        k = 0
        cut_t = snap(start + 1.2)
        while cut_t < start + dur - 0.6:
            alt_vis = alts[k % len(alts)] if alts else vis
            if not alts and k % 2 == 0:
                alt_vis = vis + (" | closeup" if "closeup" not in vis else "")
            dup = dict(ln)
            dup["visual"] = alt_vis
            dup["shot_start"] = cut_t
            dup["alt"] = True
            lines.append(dup)
            k += 1
            cut_t = snap(cut_t + 1.5)
        t = start + dur
        if opts.get("end_black"):
            lines.append({"id": "BLACK", "speaker": "none", "text": "", "emotion": "neutral", "sfx": [],
                          "visual": "black", "start": t, "end": t + opts["end_black"], "dur": opts["end_black"],
                          "chime_at": None, "scene": "tr"})
            t += opts["end_black"]
    total = round(t + 0.05, 3)
    lines.sort(key=lambda l: l.get("shot_start", l["start"] if l["speaker"] != "System" or l["chime_at"] is None
                                    else l["chime_at"]))
    ttl = {"lines": lines, "scenes": [{"scene": "tr", "start": 0.0, "end": total, "ambience": "fire",
                                       "music": "climax"}], "story_end": total, "total": total}
    return ttl, audio, hits, risers, silences


# ---------------------------------------------------------------------------
# audio
# ---------------------------------------------------------------------------
def trailer_audio(name, ttl, audio, hits, risers, silences):
    total = ttl["total"]
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    for lid, st, wav in audio:
        AM.place(voice, wav, st)
    # phone-speaker friendly voice: +3 dB presence 2–4 kHz
    from pedalboard import Pedalboard, PeakFilter, HighpassFilter
    voice = Pedalboard([HighpassFilter(60), PeakFilter(3000, 3.0, 0.8)])(voice[None, :], SR)[0]
    fx = np.zeros(n, np.float32)
    mus = np.zeros(n, np.float32)
    for ln in ttl["lines"]:
        if ln.get("chime_at") is not None and not ln.get("alt"):
            AM.place(fx, AM.sfx_chime(), ln["chime_at"], 0.6)
        if ln["emotion"] == "glitch" and not ln.get("alt"):
            AM.place(fx, AM.sfx_glitch(0.6), ln["start"] - 0.25, 0.7)
            AM.place(fx, AM.sfx_sub_drop(), ln["start"], 0.9)
    for h in hits:
        AM.place(fx, AM.sfx_impact(True), h, 0.9)
    for r in risers:
        rs = AM.sfx_riser(3.2)
        AM.place(fx, rs, r - len(rs) / SR + 0.55, 0.8)
    # music on the beat grid: pulse -> build -> full, cut by silences and at the black
    last_voice = max(st + len(w) / SR for _, st, w in audio)
    mt = max(10.0, last_voice)
    m = np.zeros(n, np.float32)
    pulse = AM.ostinato(mt, BPM, ["D2", "D2", "D3", "D2"], 0.25, 0.12, 900)
    pad = AM.pad(mt, AM.PROG_MINOR, 4 * BEAT * 2, 800, 0.22)
    tt = np.arange(len(pulse)) / SR
    build = np.clip((tt - 8) / max(1, mt * 0.6), 0, 1)
    m[:len(pulse)] += pulse * (0.6 + 0.4 * build) + pad
    if mt > 25:
        dr = AM.drums(mt, BPM, "taiko", 0.55)
        st = AM.strings_trem(mt, AM.PROG_MINOR, 0.2)
        m[:len(dr)] += dr * np.clip((tt[:len(dr)] - mt * 0.35) / 4, 0, 1)
        m[:len(st)] += st * np.clip((tt[:len(st)] - mt * 0.25) / 6, 0, 1)
    else:
        dr = AM.drums(mt, BPM, "pulse", 0.4)
        m[:len(dr)] += dr * np.clip((tt[:len(dr)] - 3) / 3, 0, 1)
    # tail: low drone
    tail = next((l for l in ttl["lines"] if l.get("kind") == "tail"), None)
    if tail:
        a = int(tail["start"] * SR)
        m[a:] *= 0.0
        d = AM.pad(total - tail["start"] + 0.5, AM.PROG_MINOR, 6, 500, 0.25)
        AM.place(m, d, tail["start"])
    mus = m
    # planned silences + hard cut after the interrupted line
    for s0, s1 in silences:
        i0, i1 = int(s0 * SR), int(s1 * SR)
        mus[i0:i1] = 0
        fx[i0:i1] *= 0
    for ln in ttl["lines"]:
        if ln.get("cut") and not ln.get("alt"):
            i0 = int(ln["end"] * SR)
            mus[i0:i0 + int(0.5 * SR)] = 0
            AM.place(fx, AM.sfx_impact(True), ln["end"], 0.8)
    # ducking (-10 dB, 150/500 ms)
    k = int(0.02 * SR)
    venv = np.sqrt(np.convolve(voice ** 2, np.ones(k) / k, mode="same"))
    act = (venv > 0.01).astype(np.float32)
    g, out = 0.0, np.zeros_like(act[::64])
    a_c, r_c = math.exp(-1 / (0.15 * SR / 64)), math.exp(-1 / (0.5 * SR / 64))
    for i, v in enumerate(act[::64]):
        c = a_c if v > g else r_c
        g = c * g + (1 - c) * v
        out[i] = g
    duck = np.repeat(out, 64)[:n]
    mus = mus * (1 - duck * (1 - 10 ** (-10 / 20)))
    mix = voice + mus * 0.6 + fx * 0.6
    st = np.stack([mix, mix], 1)[:int(total * SR)]
    raw = TR / f"{name}_raw.wav"
    write_wav(raw, st)
    master = TR / f"{name}_master.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
                    "highpass=f=40,acompressor=threshold=0.25:ratio=2.5:attack=10:release=150,"
                    "loudnorm=I=-14:TP=-1.0:LRA=7", "-ar", str(SR), "-ac", "2", str(master)], check=True)
    return master


# ---------------------------------------------------------------------------
# word timings (faster-whisper) for karaoke captions
# ---------------------------------------------------------------------------
_WM = {}


def word_times(ln, wav):
    toks = re.findall(r"[A-Za-z0-9'%.:]+", ln["text"])
    toks = [t.strip(".:") or t for t in toks]
    if ln.get("cut"):
        toks = ln.get("cut_words") or toks[:2]
    dur = len(wav) / SR
    try:
        import os
        os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
        from faster_whisper import WhisperModel
        if "m" not in _WM:
            _WM["m"] = WhisperModel("small", device="cpu", compute_type="int8")
        segs, _ = _WM["m"].transcribe(wav[::3].copy(), language="en", word_timestamps=True)
        ws = [w for s in segs for w in s.words]
    except Exception:
        ws = []
    if len(ws) == len(toks) and not ln.get("cut"):
        return [(tok, ln["start"] + w.start, ln["start"] + w.end, ln["start"]) for tok, w in zip(toks, ws)]
    # fallback: distribute by word length
    lens = [max(2, len(t)) for t in toks]
    tot = sum(lens)
    out, acc = [], 0.0
    for tok, l in zip(toks, lens):
        a = ln["start"] + dur * acc / tot
        acc += l
        out.append((tok, a, ln["start"] + dur * acc / tot, ln["start"]))
    return out


def caption_chunks(words):
    """1–3 words per caption, never across two lines."""
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        line_end = nxt is None or nxt[3] != w[3]
        if len(cur) == 3 or line_end or sum(len(x[0]) for x in cur) > 13:
            chunks.append(cur)
            cur = []
    return chunks


def draw_karaoke(img, chunks, t):
    for ch in chunks:
        if ch[0][1] - 0.05 <= t <= ch[-1][2] + 0.15:
            break
    else:
        return
    d = ImageDraw.Draw(img)
    age = t - (ch[0][1] - 0.05)
    k = min(1.0, age / (4 / FPS))
    scale = 0.85 + 0.15 * k
    size = int(104 * scale)
    f = font("sans", size, "Black")
    texts = [w[0].upper() for w in ch]
    widths = [d.textlength(s, font=f) for s in texts]
    sp = d.textlength(" ", font=f)
    total = sum(widths) + sp * (len(texts) - 1)
    maxw = SAFE_X1 - 70
    if total > maxw:
        size = int(size * maxw / total)
        f = font("sans", size, "Black")
        widths = [d.textlength(s, font=f) for s in texts]
        sp = d.textlength(" ", font=f)
        total = sum(widths) + sp * (len(texts) - 1)
    cx = (70 + SAFE_X1) / 2
    x = cx - total / 2
    y = H * 0.665
    for s_, w_, (tok, a, b, _ls) in zip(texts, widths, ch):
        cur = a - 0.03 <= t <= b + 0.05
        col = CYAN if cur else WHITE
        d.text((x, y), s_, font=f, fill=col + (255,), anchor="lm", stroke_width=max(8, size // 9),
               stroke_fill=INK + (255,))
        x += w_ + sp


def draw_headline(img, lines, t, until=3.0):
    if t > until:
        return
    a = 1.0 if t < until - 0.3 else max(0, (until - t) / 0.3)
    d = ImageDraw.Draw(img)
    f = font("anton", 84)
    for j, ln in enumerate(lines):
        k = 1.0 if t < 0.05 else ease_out((t + 0.2 - j * 0.05) / 0.2)
        y = 270 + j * 104
        d.text(((70 + SAFE_X1) / 2, y), ln, font=f, fill=(GOLD if j else WHITE) + (int(255 * a),),
               anchor="mm", stroke_width=8, stroke_fill=INK + (int(255 * a),))


def draw_tail_text(img, ln, t):
    if not ln.get("overlay_text"):
        return
    age = t - ln["start"]
    d = ImageDraw.Draw(img)
    for j, s in enumerate(ln["overlay_text"]):
        k = ease_out((age - j * 0.15) / 0.3)
        if k <= 0:
            continue
        f = font("anton", int(120 * (0.8 + 0.2 * k)))
        d.text(((70 + SAFE_X1) / 2, H * 0.58 + j * 140), s, font=f, fill=(CYAN if j else WHITE) + (255,),
               anchor="mm", stroke_width=9, stroke_fill=INK + (255,))


# ---------------------------------------------------------------------------
_CTX = {}


def _init(name, ttl, chunks, headline):
    from renderer import Renderer
    _CTX["R"] = Renderer(ttl, W, H, FPS, subs=False, portrait=True, scene_fades=False, shake_mult=1.6)
    _CTX["ttl"], _CTX["chunks"], _CTX["headline"] = ttl, chunks, headline


def _render(args):
    n0, n1, path = args
    R = _CTX["R"]
    ttl = _CTX["ttl"]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        t = n / FPS
        shot = R.shot_at(t)
        ln = shot["line"]
        if ln.get("kind") == "tail":
            img = R.endscreen(0.8 + (t - ln["start"]) * 0.2, n).convert("RGBA")
            img = Image.fromarray((np.asarray(img, np.float32) * 0.6).astype(np.uint8), "RGBA")
            # endscreen() draws landscape-style slots; cover them with the trailer card instead
            img = R.base_frame(t, shot).convert("RGBA") if False else img
        else:
            img = R.frame(t, n).convert("RGBA")
        if ln.get("kind") == "tail":
            img = _tail_bg(R, t, n)
            draw_tail_text(img, ln, t)
        else:
            draw_karaoke(img, _CTX["chunks"], t)
        draw_headline(img, _CTX["headline"], t)
        p.stdin.write(img.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    return path


def _tail_bg(R, t, n):
    import backgrounds as BGS
    import effects as FX
    far, mid, fg = BGS.layers("hall", "fire")
    fr = R._layer(far, 1.03, 0, 0, 0.35).convert("RGBA")
    fr.alpha_composite(R._layer(mid, 1.03, 0, 0, 0.75))
    fr = Image.fromarray((np.asarray(fr, np.float32) * 0.35).astype(np.uint8), "RGBA")
    FX.particles(fr, "embers", t)
    return FX.post(fr, n, chroma=int(3 * abs(math.sin(t * 9)))).convert("RGBA")


def build(name, spec):
    ttl, audio, hits, risers, silences = plan(spec)
    total = ttl["total"]
    print(f"{name}: {total:.1f}s, {len(ttl['lines'])} shots")
    master = trailer_audio(name, ttl, audio, hits, risers, silences)
    words = []
    by_id = {a[0] + str(round(a[1], 2)): a for a in audio}
    for ln in ttl["lines"]:
        if ln["speaker"] in ("none",) or ln.get("alt"):
            continue
        wav = next(w for lid, st, w in audio if lid == ln["id"] and abs(st - ln["start"]) < 0.01)
        words += word_times(ln, wav)
    chunks = caption_chunks(words)
    nfr = int(round(total * FPS))
    step = 300
    jobs = [(a, min(nfr, a + step), TR / f"{name}_{a // step:03d}.mp4") for a in range(0, nfr, step)]
    with Pool(4, initializer=_init, initargs=(name, ttl, chunks, spec["headline"])) as pool:
        for pth in pool.imap_unordered(_render, jobs):
            pass
    lst = TR / f"{name}_list.txt"
    lst.write_text("".join(f"file '{j[2]}'\n" for j in jobs))
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(master),
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-shortest",
                    "-movflags", "+faststart", str(out)], check=True)
    for j in jobs:
        j[2].unlink()
    (TR / f"{name}_timeline.json").write_text(json.dumps({k: v for k, v in ttl.items()}, indent=1, default=str))
    print("->", out)
    return out


def cover():
    from renderer import Renderer
    by_text, tl = lines_by_text()
    spec = {"items": [("new", "T001", {"visual": "archive_red | kai:shock closeup erasing | ui:timer 72 red", "chime": True})]}
    ttl, audio, *_ = plan(spec)
    R = Renderer(ttl, W, H, FPS, subs=False, portrait=True, scene_fades=False)
    img = R.frame(1.6, 0).convert("RGBA")
    d = ImageDraw.Draw(img)
    f = font("anton", 120)
    for j, s in enumerate(["UNWRITTEN", "EPISODE 2"]):
        d.text(((70 + SAFE_X1) / 2, 1300 + j * 140), s, font=f, fill=(WHITE if j == 0 else FIRE) + (255,),
               anchor="mm", stroke_width=10, stroke_fill=INK + (255,))
    img.convert("RGB").save(OUT / "trailer_cover.png")
    print("->", OUT / "trailer_cover.png")


def post_md():
    md = """# Trailer post kit — UNWRITTEN · Episode 2

## Title options
1. The Author Is Deleting Him in 72 Hours 😳
2. Every Time They Say His Name, He Lives Longer
3. He Survived the Fire. Now the Book Wants Him Gone.

## Description
UNWRITTEN · Episode 2 — The Author Wants Me Deleted.
Kai broke the plot of Crown of Ash. Now he's being erased, one letter at a time. ✍️🔥
Full episode: https://youtu.be/XXXXXXXXXXX  ← replace with the long video link
Episode 1: https://youtu.be/XXXXXXXXXXX

## Hashtags
#manhwa #animation #isekai #unwritten #shorts

## Pinned comment
If everyone forgot you unless they said your name — who's the ONE person you'd trust to keep saying it? 👇
"""
    (OUT / "trailer_post.md").write_text(md)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("trailer", "all"):
        build("trailer_short", TRAILER)
    if what in ("teaser_funny", "all"):
        build("teaser_funny", TEASER_FUNNY)
    if what in ("teaser_scary", "all"):
        build("teaser_scary", TEASER_SCARY)
    if what in ("cover", "all"):
        cover()
        post_md()
