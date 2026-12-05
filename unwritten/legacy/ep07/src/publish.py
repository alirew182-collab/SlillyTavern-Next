#!/usr/bin/env python3
"""UNWRITTEN · Ep. 2 — thumbnails (A/B, series-branded), playlist cover, youtube.md,
trailer_moments.json."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backgrounds as BGS  # noqa: E402
import characters as CH  # noqa: E402
from common import AUDIO, CYAN, FIRE, GOLD, INK, OUT, WHITE, font  # noqa: E402


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def logo(d, x, y, size, anchor_left=True):
    """UNWRITTEN wordmark: red UN + white WRITTEN."""
    f = font("anton", size)
    un = d.textlength("UN", font=f)
    full = d.textlength("UNWRITTEN", font=f)
    x0 = x if anchor_left else x - full / 2
    d.text((x0, y), "UN", font=f, fill=FIRE, anchor="lm", stroke_width=max(3, size // 18), stroke_fill=INK)
    d.text((x0 + un, y), "WRITTEN", font=f, fill=WHITE, anchor="lm", stroke_width=max(3, size // 18), stroke_fill=INK)
    return full


def badge(d, x, y, text, color=GOLD):
    f = font("anton", 46)
    w = d.textlength(text, font=f) + 36
    d.rounded_rectangle([x, y, x + w, y + 66], 12, fill=color, outline=INK, width=4)
    d.text((x + w / 2, y + 33), text, font=f, fill=INK, anchor="mm")


def bg(kind, variant, W=1280, H=720):
    far, mid, fg = BGS.layers(kind, variant)
    im = far.copy()
    im.alpha_composite(mid)
    return im.crop((0, 470, 2150, 470 + 1209)).resize((W, H)).convert("RGBA")


def erase(img, k=0.3, seed=3):
    a = np.asarray(img).copy()
    rows = np.random.default_rng(seed).random(a.shape[0]) < k
    a[rows, :, 3] = (a[rows, :, 3] * 0.15).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def finish(img, path):
    W, H = img.size
    a = np.asarray(img.convert("RGB"), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    vig = np.clip(1 - 0.35 * (((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2), 0.5, 1)
    out = ImageEnhance.Color(Image.fromarray(np.clip(a * vig[..., None], 0, 255).astype(np.uint8))).enhance(1.2)
    out.save(path)
    out.resize((168, 94), Image.LANCZOS).save(str(path).replace(".png", "_168.png"))
    return path


def thumbnail(variant):
    W, H = 1280, 720
    import inserts as INS
    if variant == "A":
        im = bg("hall", "cathedral")
        BGS.glow(im, (255, 225, 150), (380, 0, 1300, 720), 100, 170)
        c = CH.get("Celia", "calm", 2).resize((640, 783))
        im.alpha_composite(c, (600, 0))
        d = ImageDraw.Draw(im)
        d.text((360, 330), "SHE HEALS", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((360, 450), "EVERYONE", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((360, 590), "BUT HERSELF", font=font("anton", 96), fill=GOLD, anchor="mm", stroke_width=8, stroke_fill=INK)
    else:
        im = bg("hall", "cathedral")
        BGS.glow(im, (255, 80, 60), (700, 40, 1300, 720), 90, 150)
        c = CH.get("Celia", "shock").resize((560, 685))
        im.alpha_composite(c, (700, 60))
        d = ImageDraw.Draw(im)
        for k, (fx, fy) in enumerate(((860, 70), (940, 40), (1020, 30), (1100, 40), (1180, 70), (900, 150), (1140, 150))):
            d.line([(fx, fy), (fx, fy + 70)], fill=INK, width=7)
            d.polygon([(fx, fy), (fx + 46, fy + 16), (fx, fy + 32)], fill=(230, 40, 50), outline=INK)
        k_ = CH.get("Kai", "shock").resize((560, 685))
        BGS.glow(im, CYAN, (-60, 60, 560, 720), 70, 110)
        im.alpha_composite(k_, (20, 60))
        d = ImageDraw.Draw(im)
        d.text((640, 650), "7 DEATH FLAGS", font=font("anton", 100), fill=(255, 80, 70), anchor="mm",
               stroke_width=8, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 1280 - 170, 22, "EP 7")
    return finish(im, OUT / f"thumbnail{'' if variant == 'A' else '_B'}.png")


def playlist_cover():
    W, H = 1280, 720
    im = bg("library", "archive")
    d = ImageDraw.Draw(im)
    for name, x, ex in (("Lucien", 120, "calm"), ("Elsa", 900, "smirk")):
        c = CH.get(name, ex).resize((360, 440))
        im.alpha_composite(c, (x, 300))
    BGS.glow(im, CYAN, (330, 140, 950, 760), 80, 140)
    k = CH.get("Kai", "smirk").resize((520, 636))
    im.alpha_composite(k, (380, 120))
    d = ImageDraw.Draw(im)
    w = logo(d, 640, 120, 150, anchor_left=False)
    d.text((640, 215), "THE EXTRA WHO BROKE THE PLOT", font=font("mono", 34), fill=GOLD, anchor="mm",
           stroke_width=3, stroke_fill=INK)
    return finish(im, OUT / "playlist_cover.png")


def youtube_md(tl):
    titles = ["The Saintess — UNWRITTEN Ep. 7",
              "She Heals Everyone But Herself",
              "Miracle or Heresy? The Trial of the First Page"]
    chap = {"s01_hook": "The trial", "s02_morning": "Day 11: knights for breakfast", "s03_council": "The war council",
            "s04_rounds": "Days 12–13: the healing rounds", "s04b_roof": "Who told the sky",
            "s05_sweets": "The first cake", "s05b_class": "The Saintess goes to class",
            "s06_notebook": "Day 14: the notebook", "s07_fever": "Day 15: the Grey Fever",
            "s08_night": "The Saintess is allowed to rest", "s09_before": "Days 16–19: before the trial",
            "s10_trial": "Day 20: the Trial of the First Page", "s11_nightmare": "Nightmare",
            "s12_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 7", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 7 — The Saintess. Arc 'Level Up', part 2 of 10.", "",
           "Days 11–20, level 11 to 15. The Church has ten days to decide whether Kai is a miracle or a heresy, "
           "and the judge is Saintess Celia, who can heal anyone except herself. Healing rounds in the lower town, "
           "a cake that fights back, a stolen notebook that says how she dies, a fever that came two years early, "
           "and the Trial of the First Page. Then the clock strikes midnight on day twenty-one.", "",
           "▶ Episode 6: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: difficulty nightmare, visible death flags, and Prince Cassius. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hard mode, level up, "
           "system manhwa, saintess, heresy trial, found family, web novel, crown of ash, episode 7, season 2", "",
           "## Pinned comment",
           "Miracle or heresy? What would YOUR verdict be? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Co-Author. The First Page will now decide. Miracle. Or heresy.", "Cold open"),
    ("They wrote down the egg.", "Knights for breakfast"),
    ("You also said I'd write my heresy down. This is it. Your well is sick.", "First co-op quest with Celia"),
    ("This jam. Is a sin.", "The first cake"),
    ("...Can I get detention every day?", "Celia goes to class"),
    ("You knew. From the first day. You looked at me and you knew how I die.", "The notebook"),
    ("Margin note. The Saintess is allowed to rest.", "The Grey Fever"),
    ("He is a footnote. And footnotes are allowed.", "Verdict"),
    ("And over Celia, who had just been saved, who had just laughed... seven.", "Nightmare cliffhanger"),
]


def trailer_moments(tl):
    out = []
    for text, why in MOMENTS:
        l = next((x for x in tl["lines"] if x["text"] == text), None)
        if l:
            out.append({"id": l["id"], "start": l["start"], "end": l["end"], "timecode": mmss(l["start"]),
                        "speaker": l["speaker"], "text": text, "why": why})
    (OUT / "trailer_moments.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out


if __name__ == "__main__":
    tl = json.loads((AUDIO / "timeline.json").read_text())
    for v in ("A", "B"):
        print(thumbnail(v))
    import shutil
    shutil.copyfile(OUT.parents[1] / "unwritten_ep2" / "output" / "playlist_cover.png", OUT / "playlist_cover.png")
    youtube_md(tl)
    for m in trailer_moments(tl):
        print(m["timecode"], m["text"][:50])
