#!/usr/bin/env python3
"""Automatic key-frame QA with WD-ViT Tagger v3 (ONNX, CPU).

For every new image of the episode it checks the tags against the shot's prompt:
  * rating      — 'sensitive' / 'questionable' / 'explicit' above threshold → flag (YouTube-safe frames)
  * head count  — solo prompt but the tagger sees 2+ people (duplicate characters, two faces) → flag
  * no humans   — prompt says no humans but people are detected → flag
  * children    — prompt asks for kids but no child tags → flag
  * body focus  — thighs / cleavage / bare shoulders etc. on a character shot → warn

    EP=2 python3 src/qa_tag.py [keys...]        → build[/epN]/qa_tags.json + printed report
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epcfg import EPB, SCRIPT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MODEL = Path("/home/user/models/wd_tagger")
SHOTS = ROOT / "build" / "shots"
CAST = json.loads((ROOT / "script" / "cast.json").read_text())

MULTI = {"multiple boys": 2, "multiple girls": 2, "2boys": 2, "2girls": 2, "3boys": 3, "3girls": 3,
         "multiple others": 2, "1boy+1girl": 2}
PEOPLE = {"1boy", "1girl", "1other", "2boys", "2girls", "multiple boys", "multiple girls", "solo"}
CHILD = {"child", "male child", "female child", "aged down", "toddler", "kid"}
BODY = {"thighs", "cleavage", "bare shoulders", "off shoulder", "pelvic curtain", "side slit", "panties",
        "navel", "midriff", "large breasts", "ass", "underwear"}

_sess = None
_tags = None


def load():
    global _sess, _tags
    if _sess is None:
        so = ort.SessionOptions()
        so.intra_op_num_threads = 2
        _sess = ort.InferenceSession(str(MODEL / "model.onnx"), so, providers=["CPUExecutionProvider"])
        with open(MODEL / "selected_tags.csv") as f:
            _tags = [(r["name"].replace("_", " "), int(r["category"])) for r in csv.DictReader(f)]
    return _sess, _tags


def tag(path, thr=0.35):
    sess, tags = load()
    inp = sess.get_inputs()[0]
    size = inp.shape[1]
    im = Image.open(path).convert("RGB")
    w, h = im.size
    s = max(w, h)
    sq = Image.new("RGB", (s, s), (255, 255, 255))
    sq.paste(im, ((s - w) // 2, (s - h) // 2))
    x = np.asarray(sq.resize((size, size), Image.BICUBIC), np.float32)[:, :, ::-1][None]  # BGR, 0..255
    p = sess.run(None, {inp.name: x})[0][0]
    rating = {tags[i][0]: float(p[i]) for i in range(len(tags)) if tags[i][1] == 9}
    general = {tags[i][0]: float(p[i]) for i in range(len(tags)) if tags[i][1] != 9 and p[i] >= thr}
    return rating, general


def expand(prompt):
    import re
    return re.sub(r"\{(\w+)\}", lambda m: CAST[m.group(1)]["tag"], prompt)


def check(key, spec):
    prompt = expand(spec["prompt"]).lower()
    rating, g = tag(SHOTS / f"{key}.png")
    issues, warns = [], []
    risky = rating.get("questionable", 0) + rating.get("explicit", 0)
    sens = rating.get("sensitive", 0)
    body = [t for t in BODY if t in g]
    if risky > 0.25 or sens > 0.85 or (sens > 0.6 and body):
        issues.append(f"rating sens={sens:.2f} q+e={risky:.2f}")
    solo = "solo" in prompt or "1boy" in prompt or "1woman" in prompt or "1girl" in prompt
    many = [t for t in MULTI if t in g]
    if solo and "children" not in prompt and "kids" not in prompt and many:
        issues.append("extra people: " + ", ".join(many))
    if "no humans" in prompt and any(t in g for t in PEOPLE):
        humans = [t for t in PEOPLE if t in g and g[t] > 0.6]
        if humans:
            issues.append("people in a no-humans shot: " + ", ".join(humans))
    if any(w in prompt for w in ("children", "kids", "little boy", "child")) and not any(t in g for t in CHILD):
        if "1boy" not in prompt or "little" in prompt or "child" in prompt:
            warns.append("asked for children, none tagged")
    if body and "no humans" not in prompt:
        warns.append("body focus: " + ", ".join(body))
    top = sorted(g.items(), key=lambda kv: -kv[1])[:12]
    return {"issues": issues, "warns": warns, "rating": rating, "top": [t for t, _ in top]}


def main():
    shots = json.loads((SCRIPT / "shots.json").read_text())
    keys = [a for a in sys.argv[1:] if not a.startswith("-")] or list(shots)
    out = {}
    for k in keys:
        if not (SHOTS / f"{k}.png").exists():
            continue
        r = check(k, shots[k])
        out[k] = r
        if r["issues"] or r["warns"]:
            print(f"{'FAIL' if r['issues'] else 'warn'} {k:18s} {'; '.join(r['issues'] + r['warns'])}")
    (EPB / "qa_tags.json").write_text(json.dumps(out, indent=1))
    bad = sum(1 for r in out.values() if r["issues"])
    print(f"QA_TAGS {len(out)} frames, {bad} fail, {sum(1 for r in out.values() if r['warns'] and not r['issues'])} warn")


if __name__ == "__main__":
    main()
