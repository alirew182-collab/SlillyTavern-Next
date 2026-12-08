"""Per-episode paths.  EP=2 python3 src/audio.py  → script/ep2, build/ep2, output/ep2.
Episode 1 keeps the original flat layout (script/, build/audio, build/video, output/).
Key frames, plates, depth maps and character refs are shared by every episode (build/shots, build/plates, ...)."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EP = int(os.environ.get("EP", "1"))
B = ROOT / "build"
SCRIPT = ROOT / "script" if EP == 1 else ROOT / "script" / f"ep{EP}"
EPB = B if EP == 1 else B / f"ep{EP}"
OUT = ROOT / "output" if EP == 1 else ROOT / "output" / f"ep{EP}"
EPB.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
TITLES = {1: "Forty-One Days", 2: "Nine Days", 3: "The Iron Crane Banquet", 4: "Jade Rain", 5: "The Ferry Goes Back", 6: "Nine Peaks: Qualifiers", 7: "Nine Peaks: Finals",
          8: "The North Stairs"}
TITLE = TITLES[EP]
NEXT = TITLES.get(EP + 1, "")


def all_shots():
    """Every AI key frame defined in any episode (later episodes may reuse earlier frames)."""
    out = {}
    for p in [ROOT / "script" / "shots.json"] + sorted((ROOT / "script").glob("ep*/shots.json")):
        out.update(json.loads(p.read_text()))
    return out
