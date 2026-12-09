"""Voice QA: transcribe every synthesized line with a local Whisper (faster-whisper base.en, MIT) and flag
lines whose transcript drifts from the script — mispronunciations, swallowed words, wrong names.
  python3 tools/voice_qa.py tools/cues/ep6.json [max_wer=0.3]   → out/<name>_voice_qa.md
"""
import json, re, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent.parent
norm = lambda s: re.sub(r"[^a-z0-9' ]+", " ", s.lower().replace("-", " ")).split()


def wer(ref, hyp):
    d = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        prev, d[0] = d[0], i
        for j, h in enumerate(hyp, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    return d[-1] / max(1, len(ref))


def main(cue, lim=0.3):
    c = json.loads(Path(cue).read_text())
    m = WhisperModel("Systran/faster-whisper-base.en", device="cpu", compute_type="int8")
    bad, n = [], 0
    for ln in c["lines"]:
        wav = HERE / "public" / c["name"] / "vox" / f"{ln['id']}.wav"
        if not wav.exists():
            continue
        x, sr = sf.read(str(wav), dtype="float32")
        x = x.mean(axis=1) if x.ndim > 1 else x
        x = resample_poly(x, 16000, sr).astype(np.float32)  # numpy input: no PyAV decode needed
        hyp = " ".join(s.text for s in m.transcribe(x, beam_size=1, language="en")[0])
        w = wer(norm(ln["text"]), norm(hyp))
        n += 1
        if w > lim:
            bad.append((w, ln["speaker"], ln["text"], hyp.strip()))
    bad.sort(reverse=True)
    out = HERE / "out" / f"{c['name']}_voice_qa.md"
    out.write_text(f"# Voice QA — {c['name']}: {n} lines, {len(bad)} flagged (WER > {lim})\n\n"
                   + "\n".join(f"- **{w:.2f}** {s}: `{t}`\n  heard: `{h}`" for w, s, t, h in bad))
    print(out, n, "lines,", len(bad), "flagged")


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0.3)
