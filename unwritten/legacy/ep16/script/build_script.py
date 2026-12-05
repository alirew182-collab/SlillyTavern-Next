"""UNWRITTEN — Episode 16: "Written" (series finale; one hour; closes the whole story).

speakers: Kai, Kai_inner, Lucien, Elsa, Seren, Rook, Pip, Corvin, Cassius, Hal, Vesper, Finn, Celia, HollowKing,
          Author, Mum, System, none
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = "UNWRITTEN"
EPISODE = 16
TITLE = "Written"
SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music, "lines": []})


def _split(text):
    sents = re.findall(r"[^.!?]+[.!?]+(?:\s+|$)", text)
    if len(text.split()) <= 20 or len(sents) < 2:
        return [text]
    best, cut = None, 1
    for k in range(1, len(sents)):
        d = abs(len(" ".join(sents[:k]).split()) - len(text.split()) / 2)
        if best is None or d < best:
            best, cut = d, k
    return ["".join(sents[:cut]).strip(), "".join(sents[cut:]).strip()]


def L(speaker, text, emotion="neutral", sfx=None, visual="", **kw):
    for j, part in enumerate(_split(text)):
        SCENES[-1]["lines"].append({"speaker": speaker, "text": part, "emotion": emotion,
                                    "sfx": (sfx or []) if j == 0 else [], "visual": visual, **kw})


exec(open(HERE / "part1.py").read())
exec(open(HERE / "part2.py").read())
exec(open(HERE / "part3.py").read())
exec(open(HERE / "part4.py").read())
exec(open(HERE / "part5.py").read())
exec(open(HERE / "part6.py").read())


def build():
    lines, n = [], 0
    for sc in SCENES:
        for ln in sc["lines"]:
            n += 1
            lines.append({"id": f"L{n:03d}", "scene": sc["scene"], **ln})
    words = sum(len(re.findall(r"[A-Za-z0-9']+", l["text"])) for l in lines)
    over = [l["id"] for l in lines if len(l["text"].split()) > 20]
    data = {"series": SERIES, "episode": EPISODE, "title": TITLE,
            "full_title": f"{SERIES} · Ep. {EPISODE} — {TITLE}",
            "scenes": [{k: v for k, v in sc.items() if k != "lines"} for sc in SCENES],
            "lines": lines, "word_count": words}
    (HERE / "script.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    md = [f"# {data['full_title']}", "", f"Words: {words} · Lines: {len(lines)}", ""]
    for sc in SCENES:
        md += [f"## {sc['scene']} — {sc['title']}", ""]
        for l in [x for x in lines if x["scene"] == sc["scene"]]:
            if l["speaker"] == "none":
                md.append(f"- _[{l['visual']} — {l.get('dur', 0)} s]_")
                continue
            who = {"Kai_inner": "Kai (thinks)"}.get(l["speaker"], l["speaker"])
            md.append(f"- **{who}** _({l['emotion']})_: {l['text']}")
        md.append("")
    (HERE / "script.md").write_text("\n".join(md))
    print(f"lines={len(lines)} words={words} over20={over}")
    for sc in SCENES:
        w = sum(len(x["text"].split()) for x in sc["lines"])
        print(f"  {sc['scene']:<14} {w:4d} words  ~{w / 150:.1f} min")


if __name__ == "__main__":
    build()
