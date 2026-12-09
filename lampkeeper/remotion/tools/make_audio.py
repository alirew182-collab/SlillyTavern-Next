#!/usr/bin/env python3
"""Sound for Remotion episodes, reusing the series' audio engine (Kokoro cast voices, procedural SFX,
procedural wuxia score, ambience) from lampkeeper/src. Everything is local and royalty-free.

    python3 tools/make_audio.py tools/cues/test.json

A cue file lists music / ambience / sfx / voice lines with start times in seconds. Output:
  public/<name>/mix.wav            – mastered stereo mix (-14 LUFS), loaded by <Audio/>
  src/gen/<name>_lines.ts          – exact voice-line timings (frames @60) for subtitles + lip flaps
  out/<name>.srt                   – subtitle file
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
LK = HERE.parent
os.environ.setdefault("EP", "1")
sys.path.insert(0, str(LK / "src"))
import audio as A  # noqa: E402
import voices as V  # noqa: E402

SR = A.SR
FPS = 60


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main(cue_path):
    cue = json.loads(Path(cue_path).read_text())
    name, dur = cue["name"], float(cue["dur"])
    n = int((dur + 0.5) * SR)
    voice, fx, amb, mus = (np.zeros(n, np.float32) for _ in range(4))
    vox_dir = HERE / "public" / name / "vox"
    vox_dir.mkdir(parents=True, exist_ok=True)

    lines_out = []
    for ln in cue.get("lines", []):
        wav = vox_dir / f"{ln['id']}.wav"
        if wav.exists() and ln.get("cache", True) and wav.with_suffix(".txt").exists() and wav.with_suffix(".txt").read_text() == ln["text"] + ln["speaker"]:
            x = A.read_wav(wav)
        else:
            raw, _ = V.synth_raw(ln["id"], ln["speaker"], ln["text"], ln.get("emotion", "neutral"))
            x = V.process(raw, ln["speaker"], ln.get("emotion", ""))
            A.write_wav(wav, x)
            wav.with_suffix(".txt").write_text(ln["text"] + ln["speaker"])
        x = x if x.ndim == 1 else x.mean(axis=1)
        A.put(voice, x * ln.get("gain", 1.0), ln["at"])
        d = len(x) / SR
        lines_out.append({**ln, "dur": round(d, 3), "end": round(ln["at"] + d, 3)})
        # mouth-flap envelope on twos (every 5 frames @60): 0 closed / 1 half / 2 open
        hop = SR * 5 // FPS
        env = [float(np.sqrt(np.mean(x[i:i + hop] ** 2))) for i in range(0, len(x), hop)]
        pk = max(env) + 1e-9
        lines_out[-1]["mouth"] = [0 if e / pk < 0.18 else (1 if e / pk < 0.5 else 2) for e in env]

    for m in cue.get("music", []):
        x = A.music_for(m["mood"], m["dur"], m.get("seed", 0))
        fade = int(min(1.5, m["dur"] / 4) * SR)
        x = x[: int(m["dur"] * SR)].copy()
        x[:fade] *= np.linspace(0, 1, fade) if m.get("fade_in", True) else 1
        x[-fade:] *= np.linspace(1, 0, fade)
        A.put(mus, x * m.get("gain", 1.0), m["at"])
    for a in cue.get("amb", []):
        x = A.ambience(a["kind"], a["dur"])
        fade = int(0.6 * SR)
        x = x.copy()
        x[:fade] *= np.linspace(0, 1, fade)
        x[-fade:] *= np.linspace(1, 0, fade)
        A.put(amb, x * a.get("gain", 1.0), a["at"])
    for s in cue.get("sfx", []):
        x = A.sfx(s["name"])
        if x is None:
            print("missing sfx", s["name"])
            continue
        x = x if x.ndim == 1 else x.mean(axis=1)
        A.put(fx, x * s.get("gain", 1.0) * A.SFX_GAIN.get(s["name"], 1.0), s["at"])

    # duck music/ambience under dialogue
    env = np.abs(voice)
    k = int(0.25 * SR)
    cs = np.concatenate([[0.0], np.cumsum(env, dtype=np.float64)])
    lo = np.clip(np.arange(len(env)) - k // 2, 0, len(env)); hi = np.clip(np.arange(len(env)) + (k - k // 2), 0, len(env))
    env = ((cs[hi] - cs[lo]) / k).astype(np.float32)
    duck = 1.0 - 0.55 * np.clip(env / (env.max() + 1e-9) * 6, 0, 1)
    mixm = voice * 1.0 + fx * 0.85 + amb * 0.55 * duck + mus * 0.6 * duck
    mixm = mixm[: int(dur * SR)]
    # gentle stereo: ambience/music widened with a short Haas offset
    wide = (amb * 0.55 * duck + mus * 0.6 * duck)[: int(dur * SR)]
    d = int(0.012 * SR)
    L = mixm
    R = mixm.copy()
    R[d:] += (wide[:-d] - wide[d:]) * 0.25
    st = np.stack([L, R], axis=1)
    st = st / (np.abs(st).max() + 1e-9) * 0.89
    out_dir = HERE / "public" / name
    pre = out_dir / "premaster.wav"
    A.write_wav(pre, st.astype(np.float32))
    mix = out_dir / "mix.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(pre), "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-ar", "48000", str(mix)],
        check=True,
    )
    pre.unlink()

    gen = HERE / "src" / "gen"
    gen.mkdir(exist_ok=True)
    ts_lines = [
        {
            "id": l["id"],
            "speaker": l["speaker"],
            "text": l.get("sub", l["text"]),
            "from": int(round(l["at"] * FPS)),
            "to": int(round(l["end"] * FPS)),
            "mouth": l["mouth"],
        }
        for l in lines_out
    ]
    (gen / f"{name}_lines.ts").write_text(
        "// generated by tools/make_audio.py — do not edit\n"
        "export type Line = {id: string; speaker: string; text: string; from: number; to: number; mouth: number[]};\n"
        f"export const LINES: Line[] = {json.dumps(ts_lines, ensure_ascii=False)};\n"
    )
    (HERE / "out").mkdir(exist_ok=True)
    srt = []
    for i, l in enumerate(lines_out, 1):
        srt.append(f"{i}\n{srt_time(l['at'])} --> {srt_time(l['end'] + 0.25)}\n{l.get('sub', l['text'])}\n")
    (HERE / "out" / f"{name}.srt").write_text("\n".join(srt))
    for l in lines_out:
        print(f"{l['at']:6.2f}-{l['end']:6.2f}  {l['speaker']:9s} {l['text']}")
    print("wrote", mix)


if __name__ == "__main__":
    main(sys.argv[1])
