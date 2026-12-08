#!/usr/bin/env python3
"""Keyframes for the manhua series: Animagine XL 4.0 (+Hyper-SD 8-step, +IP-Adapter refs) on CPU.

    FAST=1 python3 tools/keyframe.py out.png "prompt" seed [ref.png] [w h]
Reuses the generator from lampkeeper/src/gen.py with a manhua style prefix.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lampkeeper" / "src"))
import gen  # noqa: E402

gen.PRE = "masterpiece, high score, great score, absurdres, anime screencap, anime coloring, xianxia"

if __name__ == "__main__":
    out, prompt, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
    ref = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
    w, h = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (832, 1216)
    gen.render(out, prompt, seed, w=w, h=h, ref=ref)
