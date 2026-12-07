#!/usr/bin/env python3
"""Generate every key frame (SDXL+IP-Adapter), then plate it (ESRGAN + depth) right away; sheets last."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen, prep
ROOT = Path(__file__).resolve().parents[1]
from epcfg import SCRIPT, EPB  # noqa: E402
data = json.loads((SCRIPT / "shots.json").read_text())
only = sys.argv[1:]
for k, v in data.items():
    if only and k not in only:
        continue
    o = gen.SHOTS / f"{k}.png"
    if not o.exists() or only:
        ref = v.get("ref")
        rp = gen.REFS / f"{ref}.png" if ref else None
        gen.render(o, v["prompt"], v.get("seed", 1), ref=rp, scale=v.get("scale", 0.35),
                   neg_extra=v.get("neg", ""), steps=20)
    if not (prep.PLATES / f"{k}.jpg").exists() or only:
        prep.process(o)
if not only:
    (EPB / "shots.done").write_text(time.ctime())
    print("SHOTS_DONE", flush=True)
    gen.sheets()
    print("SHEETS_DONE", flush=True)
