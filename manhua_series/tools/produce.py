#!/usr/bin/env python3
"""Episode production: keyframes -> motion-prompt embeddings -> animated shots.

    FAST=1 python3 tools/produce.py kf  EP [ids...]   # Animagine keyframes (+IP-Adapter refs)
    python3 tools/produce.py enc EP                   # T5 embeddings for every motion prompt
    python3 tools/produce.py vid EP [ids...]          # LTX-Video image-to-video, 576x1024
Skips outputs that exist; delete a file to redo it. Run phases one at a time (RAM).
"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W, H = 576, 1024


def frames_for(dur):
    n = math.ceil((dur + 0.4) * 24)          # a little slack for the edit
    return 8 * math.ceil((n - 1) / 8) + 1     # LTX wants 8k+1


def main(phase, ep, ids):
    epd = ROOT / "episodes" / f"ep{int(ep):02d}"
    shots = json.loads((epd / "shotlist.json").read_text())
    if ids:
        shots = [s for s in shots if s["id"] in ids]
    if phase == "kf":
        sys.path.insert(0, str(ROOT / "tools"))
        import keyframe  # noqa: F401  (sets PRE)
        from keyframe import gen
        for s in shots:
            for key, tag in (("kf", ""), ("kf_end", "_end")):
                if not s.get(key):
                    continue
                out = epd / "keyframes" / f"{s['id']}{tag}.png"
                if out.exists():
                    continue
                ref = ROOT / "series_bible" / "characters" / s["ref"] / "ref.png" if s.get("ref") else None
                gen.render(out, s[key], s.get("seed", 1000 + int(s["id"][1:])), w=832, h=1216,
                           ref=str(ref) if ref else None, scale=s.get("scale", 0.4))
    elif phase == "enc":
        pj = epd / "motion_prompts.json"
        pj.write_text(json.dumps({s["id"]: s["motion"] for s in shots}, indent=1))
        subprocess.run([sys.executable, str(ROOT / "tools" / "ltx_encode.py"), str(pj), str(epd / "embeds.pt")],
                       check=True)
    elif phase == "vid":
        import torch
        sys.path.insert(0, str(ROOT / "tools"))
        import ltx_i2v
        E = torch.load(epd / "embeds.pt")
        (epd / "shots").mkdir(exist_ok=True)
        for s in shots:
            out = epd / "shots" / f"{s['id']}.mp4"
            if out.exists():
                continue
            last = epd / "keyframes" / f"{s['id']}_end.png"
            t0 = time.time()
            ltx_i2v.main(E, s["id"], str(epd / "keyframes" / f"{s['id']}.png"), str(out), frames_for(s["dur"]), W, H,
                         s.get("vseed", 0), str(last) if last.exists() else None)
            print(f"SHOT {s['id']} {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
