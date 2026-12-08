#!/usr/bin/env python3
"""Generate every drawing an episode's rig staging needs, in ONE SDXL process (loading takes ~4 min):
new character refs → dialogue puppets (+ eye/mouth replacement drawings) → backgrounds → action poses → inserts.
Then `--plates` (separate process, no SDXL in RAM) upscales backgrounds/inserts with ESRGAN-anime to 2688x1536.

    EP=6 FAST=1 python3 src/rig/assets.py [--only key,key] [--first key,key]
    EP=6 python3 src/rig/assets.py --plates
"""
import importlib.util
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from epcfg import EPB, SCRIPT  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = EPB / "raw"
PLATES = ROOT / "build" / "plates"


def stage_src():
    spec = importlib.util.spec_from_file_location("stage_src", SCRIPT / "stage_src.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


PHASE = "parts" if "--parts" in sys.argv else "bases"


def detect_all():
    """Phase 2 (no SDXL in RAM): cut-out + keypoints for every puppet base."""
    from rig import detect
    import cv2, json
    S = stage_src()
    for k in S.PUP:
        d = ROOT / "build" / "puppets" / k
        if (d / "base.png").exists() and not (d / "det.json").exists():
            rgb, a, kp, sc, box = detect.analyse(str(d / "base.png"))
            cv2.imwrite(str(d / "alpha.png"), (a * 255).astype("uint8"))
            (d / "det.json").write_text(json.dumps({"kp": kp.tolist(), "score": sc.tolist(), "box": [int(v) for v in box]}))
            print("  det", k, flush=True)
    print("DETECT_DONE", flush=True)


def main():
    import gen
    from rig import puppets
    S = stage_src()
    RAW.mkdir(parents=True, exist_ok=True)
    arg = lambda k: sys.argv[sys.argv.index(k) + 1].split(",") if k in sys.argv else []
    only, first = arg("--only"), arg("--first")
    jobs = []
    for k, (char, pr, seed, face) in S.PUP.items():
        if not (gen.REFS / f"{char}.png").exists():
            jobs.append(("ref", char, None))
    seen = set()
    jobs = [j for j in jobs if not (j[1] in seen or seen.add(j[1]))]
    jobs += [("pup", k, v) for k, v in S.PUP.items() if v[3]]
    jobs += [("bg", k, v) for k, v in S.BG.items()]
    jobs += [("pup", k, v) for k, v in S.PUP.items() if not v[3]]
    jobs += [("ins", k, v) for k, v in S.INS.items()]
    if first:
        jobs.sort(key=lambda j: 0 if j[1] in first or (j[0] == "ref") else 1)
    if only:
        jobs = [j for j in jobs if j[1] in only]
    if PHASE == "parts":
        jobs = [j for j in jobs if j[0] == "pup"]
    t0 = time.time()
    for i, (kind, k, v) in enumerate(jobs):
        try:
            if kind == "ref":
                gen.render(gen.REFS / f"{k}.png", f"{{{k}}}, upper body, portrait, looking at viewer, simple background, "
                           "soft lighting", seed=5000 + i, w=1024, h=1024)
            elif kind == "pup":
                char, pr, seed, face = v
                d = puppets.OUT / k
                if (d / "rig.json").exists() and (PHASE == "bases" or not face or
                                                  all((d / f"{n}.png").exists() for n in puppets.VAR)):
                    continue
                if PHASE == "bases":
                    puppets.base_only(char, pr, seed, k)
                else:   # parts: det.json must exist (phase --detect)
                    puppets.build(char, k.split("_", 1)[1], pr, seed, only=None if face else [], dirname=k)
            elif kind in ("bg", "ins"):
                out = RAW / f"{k}.png"
                if out.exists():
                    continue
                pr, seed = v
                w, h = (1344, 768)
                if k == "j_duck":
                    w, h = 1024, 1024
                gen.render(out, pr, seed=seed, w=w, h=h,
                           neg_extra="1girl, 1boy, person, people, human, character, face" if "no humans" in pr else "")
        except Exception as e:  # keep going; a failed item is reported and retried next run
            print(f"  ! {kind} {k}: {e!r}", flush=True)
        print(f"[{i + 1}/{len(jobs)}] {kind} {k}  {(time.time() - t0) / 60:.1f} min", flush=True)
    print("ASSETS_DONE", flush=True)


def plates():
    import prep
    from PIL import Image
    PLATES.mkdir(parents=True, exist_ok=True)
    for p in sorted(RAW.glob("*.png")):
        out = PLATES / f"e{os.environ.get('EP', '6')}_{p.stem}.jpg"
        if out.exists() or p.stem == "j_duck":
            continue
        t = time.time()
        up = prep.upscale(Image.open(p).convert("RGB")).resize((2688, 1536), Image.LANCZOS)
        up.save(out, quality=94)
        print(f"  plate {p.stem} {time.time() - t:.0f}s", flush=True)
    print("PLATES_DONE", flush=True)


if __name__ == "__main__":
    if "--plates" in sys.argv:
        plates()
    elif "--detect" in sys.argv:
        detect_all()
    else:
        main()
