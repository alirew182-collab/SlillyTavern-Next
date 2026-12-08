#!/usr/bin/env python3
"""QA for rig assets (WD tagger v3, CPU): puppets must be solo + safe, have a detected face (dialogue puppets) and a
clean cut-out; backgrounds/inserts marked 'no humans' must have no people; everything must be rating-safe.

    EP=6 python3 src/rig/qa_assets.py   → build/epN/qa_assets.json + report; exit 1 if anything is flagged
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import qa_tag as Q  # noqa: E402
from epcfg import EPB  # noqa: E402
from rig.assets import stage_src  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PUP = ROOT / "build" / "puppets"
RAW = EPB / "raw"


def unsafe(rating):
    return rating.get("questionable", 0) + rating.get("explicit", 0) > 0.35 or rating.get("sensitive", 0) > 0.6


def main():
    S = stage_src()
    rep, bad = {}, []
    for k, (char, pr, seed, face) in S.PUP.items():
        d = PUP / k
        if not (d / "base.png").exists():
            bad.append((k, "missing")); continue
        rating, gen = Q.tag(d / "base.png")
        rig = json.loads((d / "rig.json").read_text()) if (d / "rig.json").exists() else {}
        n = max([Q.MULTI.get(t, 1) for t in gen] + [1])
        issues = []
        if unsafe(rating):
            issues.append(f"rating {max(rating, key=rating.get)}")
        if n > 1 or "multiple views" in gen:
            issues.append("more than one person")
        if face and not rig.get("face_ok"):
            issues.append("face landmarks weak")
        if face:
            for p in ("eyes_half", "eyes_closed", "mouth_mid", "mouth_open"):
                if not (d / f"{p}.png").exists():
                    issues.append(f"missing {p}")
        al = (d / "alpha.png")
        if al.exists():
            import cv2
            a = cv2.imread(str(al), 0)
            if (a > 128).mean() < 0.08:
                issues.append("cut-out almost empty")
        rep[k] = {"rating": {r: round(v, 2) for r, v in rating.items()}, "issues": issues}
        if issues:
            bad.append((k, issues))
    for k, (pr, seed) in list(S.BG.items()) + list(S.INS.items()):
        f = RAW / f"{k}.png"
        if not f.exists():
            bad.append((k, "missing")); continue
        rating, gen = Q.tag(f)
        issues = []
        if unsafe(rating):
            issues.append("rating")
        if "no humans" in pr and (Q.PEOPLE & set(gen)) and gen.get("no humans", 0) < 0.5:
            issues.append("people in a 'no humans' plate: " + ",".join(sorted(Q.PEOPLE & set(gen))))
        rep[k] = {"rating": {r: round(v, 2) for r, v in rating.items()}, "issues": issues}
        if issues:
            bad.append((k, issues))
    (EPB / "qa_assets.json").write_text(json.dumps(rep, indent=1))
    print(f"checked {len(rep)} assets, flagged {len(bad)}")
    for k, i in bad:
        print("  !", k, i)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
