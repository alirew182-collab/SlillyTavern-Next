#!/usr/bin/env python3
"""Voice lines for an episode.
VOICE=chatterbox (default): Chatterbox-Nano (Resemble AI, MIT) on CPU, cloning the per-character timbre clips in
series_bible/voice_refs (made from Kokoro Apache-2.0 voices), with native emotion/paralinguistic tags.
VOICE=eleven: ElevenLabs eleven_v3.  VOICE=kokoro: plain local temp voices.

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

ENGINE = os.environ.get("VOICE", "chatterbox")
VOICES = json.loads((ROOT / "series_bible" / "voices.json").read_text())
KOKORO = {"narrator": "Ren", "stranger_girl": "YinYu", "young_master": "Feng", "protagonist": "Tao",
          "system": "System", "editor": "Lan", "ancient_spirit": "YanShu", "author": "Tao"}
PRON = {"#47": "forty-seven"}


CB_DIR = "/home/user/models/chatterbox-nano"
CB_TAG = {"deadpan": "[sarcastic]", "flat": "[sarcastic]", "panicked": "[fear]", "nervous": "[fear]",
          "excited": "[happy]", "laughs": "[laugh]", "shocked": "[surprised]", "sighs": "[sigh]",
          "tired": "[sigh]", "cold": "[dramatic]", "urgent": "[fear]", "panting": "[gasp]",
          "determined": "[dramatic]", "shouts": "[angry]", "whispers": "[whispering]", "softly": "[whispering]"}
_CB = {}


def cb_text(t):
    """Our [emotion] cues -> Chatterbox tags; unknown cues dropped."""
    t = re.sub(r"\[([^\]]*)\]", lambda m: CB_TAG.get(m.group(1).strip().lower(), ""), t)
    for a, b in PRON.items():
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def chatterbox(text, who):
    import torch
    if "m" not in _CB:
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        torch.set_num_threads(2)
        _CB["m"] = ChatterboxTurboTTS.from_local(CB_DIR, "cpu", nano=True)
    m = _CB["m"]
    ref = ROOT / "series_bible" / "voice_refs" / f"{who}.wav"
    torch.manual_seed(abs(hash(text)) % 2 ** 31)
    w = m.generate(cb_text(text), audio_prompt_path=str(ref)).squeeze().numpy()
    return V.trim(V.resample(w, m.sr))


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
            if ENGINE == "chatterbox":
                x = chatterbox(l["text"], l["who"])
            elif ENGINE == "eleven":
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
