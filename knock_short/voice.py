"""STEP 1+2: voiceover with word timings, script.md with timestamps."""
import asyncio
import json
import os
import re
import subprocess
from pathlib import Path

import edge_tts

from story import CONCEPTS, LINES, PICK_REASON, PITCH, RATE, VOICE

HERE = Path(__file__).resolve().parent
LEAD = 0.10  # seconds of silence before the first word


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


async def synth(text, out_mp3):
    kw = {}
    if os.environ.get("HTTPS_PROXY"):
        kw["proxy"] = os.environ["HTTPS_PROXY"]
    c = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH,
                             boundary="WordBoundary", **kw)
    words = []
    with open(out_mp3, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"text": ch["text"],
                              "start": ch["offset"] / 1e7,
                              "end": (ch["offset"] + ch["duration"]) / 1e7})
    return words


SR = 48000
DEFAULT_GAP = 0.30          # sentence pause after tightening
DRAMA_GAP = {13: 0.42,      # between "Knock. Knock. Knock."
             18: 0.55, 19: 0.6, 20: 0.5}   # beats before/around the twist


def tighten_pauses(words):
    """Shorten edge-tts sentence pauses (~0.9 s) to keep the Short under 58 s.

    Cuts only truly silent audio inside each long gap, then shifts word timings."""
    import numpy as np
    mp3 = HERE / "voice.mp3"
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "f32le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.float32).copy()
    hop = int(0.01 * SR)
    rms = np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, mode="same"))
    silent = rms < 10 ** (-48 / 20)
    cuts = []  # (start_sample, end_sample)
    for i in range(len(words) - 1):
        g0, g1 = words[i]["end"], words[i + 1]["start"]
        if g1 - g0 < 0.3:
            continue
        line = words[i + 1]["line"]
        same = words[i]["line"] == line
        target = DRAMA_GAP.get(line, DEFAULT_GAP) if not same or line == 13 else DEFAULT_GAP
        # widest silent run inside the gap
        s0, s1 = int(g0 * SR), int(g1 * SR)
        seg = silent[s0:s1]
        if not seg.any():
            continue
        idx = np.flatnonzero(seg)
        # contiguous run containing the middle of the gap
        runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        run = max(runs, key=len)
        r0, r1 = s0 + run[0], s0 + run[-1]
        length = (r1 - r0) / SR
        # keep `target` seconds of the silent run (minus speech already in gap)
        speechy = (g1 - g0) - length
        keep = max(0.12, target - speechy)
        remove = length - keep
        if remove > 0.02:
            mid = (r0 + r1) // 2
            c0 = int(mid - remove * SR / 2)
            cuts.append((c0, c0 + int(remove * SR)))
    keep_mask = np.ones(len(a), bool)
    for c0, c1 in cuts:
        keep_mask[c0:c1] = False
    out = a[keep_mask]
    # shift timings
    cut_starts = np.array([c[0] for c in cuts]) / SR
    cut_lens = np.array([c[1] - c[0] for c in cuts]) / SR
    for w in words:
        sh = cut_lens[cut_starts < w["start"]].sum()
        w["start"] = round(w["start"] - sh, 3)
        w["end"] = round(w["end"] - sh, 3)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac",
                    "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "192k", mp3],
                   input=out.tobytes(), check=True)
    print(f"tightened: removed {cut_lens.sum():.1f}s in {len(cuts)} pauses")


def fmt(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def main():
    text = " ".join(l for l, _ in LINES)
    raw = HERE / "voice_raw.mp3"
    for attempt in range(4):
        try:
            words = asyncio.run(synth(text, raw))
            break
        except Exception as e:  # network hiccups
            print("retry", attempt, e)
    # Deepen a touch (low shelf) + lead-in silence; keep as mp3.
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
                    f"adelay={int(LEAD*1000)},bass=g=3:f=110,highpass=f=60",
                    "-ar", "48000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k",
                    HERE / "voice.mp3"], check=True)
    for w in words:
        w["start"] = round(w["start"] + LEAD, 3)
        w["end"] = round(w["end"] + LEAD, 3)

    # assign words to lines by sequential token matching
    toks = []
    for li, (line, _) in enumerate(LINES):
        for t in line.split():
            if norm(t):
                toks.append((li, norm(t)))
    k = 0
    for w in words:
        nw = norm(w["text"])
        # edge may split/merge tokens ("3 AM"); advance greedily
        j = k
        while j < len(toks) and toks[j][1] != nw and j < k + 3:
            j += 1
        if j < len(toks) and toks[j][1] == nw:
            k = j
        w["line"] = toks[min(k, len(toks) - 1)][0]
        k = min(k + 1, len(toks) - 1)

    tighten_pauses(words)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                "format=duration", "-of", "csv=p=0", HERE / "voice.mp3"],
                               capture_output=True, text=True).stdout)
    (HERE / "words.json").write_text(json.dumps({"duration": dur, "words": words},
                                                indent=1))
    # word-level SRT
    srt = []
    for i, w in enumerate(words, 1):
        srt.append(f"{i}\n{fmt(w['start'])} --> {fmt(w['end'])}\n{w['text']}\n")
    (HERE / "voice.srt").write_text("\n".join(srt))

    # script.md
    starts = {}
    for w in words:
        starts.setdefault(w["line"], w["start"])
    md = ["# Script — \"Three Knocks\"", "", "## Concepts", ""]
    for i, c in enumerate(CONCEPTS, 1):
        md.append(f"{i}. **{c['title']}** — {c['logline']}")
    md += ["", f"**Pick:** {PICK_REASON}", "",
           f"## Voiceover ({VOICE}, rate {RATE}, pitch {PITCH})", "",
           "| Time | Line | Shot |", "|---|---|---|"]
    for li, (line, shot) in enumerate(LINES):
        t = starts.get(li, 0)
        md.append(f"| {int(t // 60)}:{t % 60:05.2f} | {line} | {shot} |")
    nwords = sum(len(l.split()) for l, _ in LINES)
    md += ["", f"Words: {nwords} · Voice length: {dur:.1f} s"]
    (HERE / "script.md").write_text("\n".join(md) + "\n")
    print(f"words={nwords} duration={dur:.2f}s timings={len(words)}")
    print("\n".join(md[-len(LINES) - 3:]))


if __name__ == "__main__":
    main()
