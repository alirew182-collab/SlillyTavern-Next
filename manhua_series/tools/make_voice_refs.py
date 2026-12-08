#!/usr/bin/env python3
"""Timbre reference clips (~10 s) for Chatterbox cloning, made with Kokoro (Apache-2.0 voices).
    python3 tools/make_voice_refs.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "lampkeeper" / "src"))
import voices as V  # noqa: E402

REFS = {  # speaker: (kokoro voice, speed, lang)
    "narrator": ("am_liam", 1.0, "en-us"),
    "protagonist": ("am_onyx", 0.95, "en-us"),
    "young_master": ("bm_fable", 1.0, "en-gb"),
    "stranger_girl": ("af_river", 1.0, "en-us"),
    "system": ("af_jessica", 1.05, "en-us"),
    "editor": ("bf_alice", 0.95, "en-gb"),
}
TEXT = ("Honestly, I didn't plan any of this. One morning I opened my eyes and the whole world was drawn in ink. "
        "So I did the only reasonable thing. I opened a noodle shop, and I tried very hard not to be important.")

for spk, (voice, speed, lang) in REFS.items():
    out = ROOT / "series_bible" / "voice_refs" / f"{spk}.wav"
    if out.exists():
        continue
    s, sr = V.kokoro().create(TEXT, voice=voice, speed=speed, lang=lang)
    x = V.trim(V.resample(np.asarray(s, np.float32), sr, 24000))
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", str(out)],
                   input=pcm, check=True)
    print(spk, voice, round(len(x) / 24000, 1), "s")
