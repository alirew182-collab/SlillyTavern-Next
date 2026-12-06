"""Voice check: one line per cast member glued into output/voice_test.mp3."""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voices as V  # noqa: E402

TESTS = [
    ("Narrator", "Every story starts somewhere. This one starts tonight.", "quiet"),
    ("Hero", "Okay. Okay. I can do this. Probably.", "nervous"),
    ("Hero_inner", "I could not, in fact, do this.", "deadpan"),
    ("System", "New quest available. Accept?", "cold"),
]
out = []
gap = np.zeros(int(0.7 * V.SR), np.float32)
for spk, text, emo in TESTS:
    raw, src = V.synth_raw("test", spk, text, emo)
    y = V.process(raw, spk)
    if spk == "System":
        y = np.concatenate([V.system_chime(), np.zeros(int(0.08 * V.SR), np.float32), y])
    print(f"{spk:10s} {V.CAST[spk][0]:11s} {len(raw) / V.SR:5.2f}s")
    out += [y, gap]
a = np.concatenate(out)
dst = V.ROOT / "output" / "voice_test.mp3"
dst.parent.mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(V.SR), "-ac", "1", "-i", "-",
                "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", str(dst)],
               input=a.tobytes(), check=True)
print("->", dst)
