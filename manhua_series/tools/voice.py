#!/usr/bin/env python3
"""Voice lines for an episode.  VOICE=eleven (default, ElevenLabs eleven_v3, ids from series_bible/voices.json)
or VOICE=kokoro (local temp voices for timing when ElevenLabs credits are out).

    VOICE=kokoro python3 tools/voice.py 6
Writes episodes/epXX/audio/<shot>_<n>.wav (48 kHz mono) + lines.json. Existing takes from the same engine are kept;
ElevenLabs replaces Kokoro takes.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "lampkeeper" / "src"))
import voices as V  # noqa: E402  (decode/trim/resample/kokoro)

ENGINE = os.environ.get("VOICE", "eleven")
VOICES = json.loads((ROOT / "series_bible" / "voices.json").read_text())
KOKORO = {"narrator": "Ren", "stranger_girl": "YinYu", "young_master": "Feng", "protagonist": "Tao",
          "system": "System", "editor": "Lan", "ancient_spirit": "YanShu", "author": "Tao"}
PRON = {"#47": "forty-seven"}


def plain(t):
    t = re.sub(r"\[[^\]]*\]", "", t)
    for a, b in PRON.items():
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def eleven(text, voice_id, out_mp3):
    body = json.dumps({"text": text, "model_id": "eleven_v3"})
    r = subprocess.run(["curl", "-s", "-m", "120", "-o", str(out_mp3), "-w", "%{http_code}", "-X", "POST",
                        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                        "-H", "Content-Type: application/json", "--data-binary", body],
                       capture_output=True, text=True)
    if r.stdout.strip() != "200":
        msg = Path(out_mp3).read_text(errors="ignore")[:300] if Path(out_mp3).exists() else ""
        Path(out_mp3).unlink(missing_ok=True)
        raise RuntimeError(f"ElevenLabs HTTP {r.stdout}: {msg}")


def main(ep):
    epd = ROOT / "episodes" / f"ep{int(ep):02d}"
    ad = epd / "audio"
    ad.mkdir(exist_ok=True)
    shots = json.loads((epd / "shotlist.json").read_text())
    metaf = epd / "lines.json"
    meta = json.loads(metaf.read_text()) if metaf.exists() else {}
    for s in shots:
        for i, l in enumerate(s["lines"]):
            lid = f"{s['id']}_{i}"
            wav = ad / f"{lid}.wav"
            old = meta.get(lid, {})
            if wav.exists() and old.get("text") == l["text"] and (old.get("engine") == ENGINE or ENGINE == "kokoro"):
                continue
            if ENGINE == "eleven":
                mp3 = ad / f"{lid}.mp3"
                eleven(l["text"].replace("#47", "forty-seven"), VOICES[l["who"]]["voice_id"], mp3)
                x = V.trim(V.decode(mp3))
            else:
                x, _ = V.synth_raw(lid, KOKORO[l["who"]], plain(l["text"]))
            import numpy as np
            pcm = (np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(V.SR), "-ac", "1", "-i", "-",
                            str(wav)], input=pcm, check=True)
            meta[lid] = {"who": l["who"], "text": l["text"], "engine": ENGINE, "dur": round(len(x) / V.SR, 3)}
            print(f"  {lid} {ENGINE} {meta[lid]['dur']}s  {plain(l['text'])}", flush=True)
            metaf.write_text(json.dumps(meta, indent=1))
    metaf.write_text(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
