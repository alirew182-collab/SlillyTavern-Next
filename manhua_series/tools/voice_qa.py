#!/usr/bin/env python3
"""Check every voice line with faster-whisper; drop takes that don't match the script so voice.py redoes them.
    python3 tools/voice_qa.py 6        # prints BAD lines and removes them; exit 1 if any were removed
"""
import difflib
import json
import re
import sys
from pathlib import Path

import librosa
import soundfile as sf
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[1]


def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t).replace("#47", "forty seven").lower()
    t = t.replace("two", "2").replace("one", "1")
    t = re.sub(r"\b(hm+|mm+|hmm+)\b", "hm", t)
    return re.sub(r"[^a-z0-9 ]", " ", t).split()


def main(ep):
    epd = ROOT / "episodes" / f"ep{int(ep):02d}"
    meta = json.loads((epd / "lines.json").read_text())
    m = WhisperModel("small", device="cpu", compute_type="int8")
    bad = []
    for lid, d in meta.items():
        x, sr = sf.read(epd / "audio" / f"{lid}.wav", dtype="float32")
        x = librosa.resample(x, orig_sr=sr, target_sr=16000)
        heard = " ".join(s.text for s in m.transcribe(x, language="en")[0])
        a, b = norm(d["text"]), norm(heard)
        r = difflib.SequenceMatcher(None, a, b).ratio()
        ok = r >= 0.75 and d["dur"] >= 0.18 * len(a)
        print(f"{'ok ' if ok else 'BAD'} {lid} {r:.2f} {d['dur']}s | {heard.strip()}", flush=True)
        if not ok:
            bad.append(lid)
    for lid in bad:
        (epd / "audio" / f"{lid}.wav").unlink(missing_ok=True)
        meta.pop(lid)
    (epd / "lines.json").write_text(json.dumps(meta, indent=1))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1])
