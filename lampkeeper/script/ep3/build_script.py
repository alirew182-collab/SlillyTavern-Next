"""Episode builder: scenes live in part*.py (executed in order).

scene(id, title, ambience, music)
L(speaker, text, emotion, sfx=[], v="shot_key", cam=None, fx=[], win=None, lamp=None, overlay=None)
B(dur, v, sfx=[], cam=None, fx=[], ...)      # wordless visual beat
Produces script.json (for audio/render) and script.md (readable).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = "The Lamp Keeper Returns"
EPISODE = 3
TITLE = "The Iron Crane Banquet"
SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music, "lines": []})


def _split(text):
    sents = re.findall(r"[^.!?]+[.!?]+(?:\s+|$)", text)
    if len(text.split()) <= 22 or len(sents) < 2:
        return [text]
    best, cut = None, 1
    for k in range(1, len(sents)):
        d = abs(len(" ".join(sents[:k]).split()) - len(text.split()) / 2)
        if best is None or d < best:
            best, cut = d, k
    return ["".join(sents[:cut]).strip(), "".join(sents[cut:]).strip()]


def L(speaker, text, emotion="neutral", sfx=None, v=None, **kw):
    v = v or (SCENES[-1]["lines"][-1]["v"] if SCENES[-1]["lines"] else None)
    for j, part in enumerate(_split(text)):
        SCENES[-1]["lines"].append({"speaker": speaker, "text": part, "emotion": emotion,
                                    "sfx": (sfx or []) if j == 0 else [], "v": v,
                                    **({k: x for k, x in kw.items()} if j == 0 else
                                       {k: x for k, x in kw.items() if k in ("cam", "fx")})})


def B(dur, v=None, sfx=None, **kw):
    v = v or SCENES[-1]["lines"][-1]["v"]
    SCENES[-1]["lines"].append({"speaker": "none", "text": "", "emotion": "", "sfx": sfx or [], "v": v,
                                "dur": dur, **kw})


for part in sorted(HERE.glob("part*.py")):
    exec(part.read_text())


def build():
    lines, n = [], 0
    for sc in SCENES:
        for ln in sc["lines"]:
            n += 1
            lines.append({"id": f"L{n:03d}", "scene": sc["scene"], **ln})
    words = sum(len(re.findall(r"[A-Za-z0-9']+", l["text"])) for l in lines)
    data = {"series": SERIES, "episode": EPISODE, "title": TITLE,
            "full_title": f"{SERIES} · Episode {EPISODE} — {TITLE}",
            "scenes": [{k: v for k, v in sc.items() if k != "lines"} for sc in SCENES],
            "lines": lines, "word_count": words}
    (HERE / "script.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    shots = sorted({l["v"] for l in lines})
    print(f"lines={len(lines)} words={words} shots={len(shots)}")
    for sc in SCENES:
        w = sum(len(x["text"].split()) for x in sc["lines"])
        b = sum(x.get("dur", 0) for x in sc["lines"])
        print(f"  {sc['scene']:<6} {w:4d} words  beats {b:4.1f}s  ~{w / 145 + b / 60:.1f} min")
    return data


if __name__ == "__main__":
    build()
