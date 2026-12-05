"""Step 2: one line per character (+ System alt voice) glued into output/voice_test.mp3."""
import subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import voices as V

TESTS = [
    ("Kai", "So, uh. What's my skill? ... Fantastic. I'll polish my way out of a fire.", "deadpan"),
    ("Kai_inner", "In the original story, I die in exactly three chapters. This is chapter two.", "tense"),
    ("Lucien", "Something's... burning. Inside my hands. I'm panicking a little!", "panic"),
    ("Varn", "Step aside, servant. You are not in this story.", "threat"),
    ("Elsa", "Butler two. You are late. And you are staring.", "cold"),
    ("Tobias", "Long night, Kai? Here. Saved you some bread.", "warm"),
    ("System", "Role: Background Extra. Survival chance: zero point three percent.", "cold"),
]
out = []
gap = np.zeros(int(0.7 * V.SR), np.float32)
for spk, text, emo in TESTS:
    for alt in ([None, "af_sky"] if spk == "System" else [None]):
        if alt:
            V.CAST["System"] = ("af_sky", 0.95, "en-us")
        raw, src = V.synth_raw("test", spk, text, emo)
        y = V.process(raw, spk)
        if spk == "System":
            y = np.concatenate([V.system_chime(), np.zeros(int(0.08 * V.SR), np.float32), y])
        print(f"{spk:10s} {V.CAST[spk][0]:11s} {len(raw)/V.SR:5.2f}s  peak {20*np.log10(np.abs(raw).max()):5.1f} dB")
        out += [y, gap]
a = np.concatenate(out)
dst = V.ROOT / "output" / "voice_test.mp3"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(V.SR), "-ac", "1", "-i", "-",
                "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", str(dst)],
               input=a.tobytes(), check=True)
print("->", dst)
