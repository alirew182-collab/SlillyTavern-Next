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


def flags_over(d, cx, y, n, fw=34):
    gap = fw * 1.3
    x0 = cx - gap * (n - 1) / 2
    for k in range(n):
        fx = x0 + k * gap
        d.line([(fx, y), (fx, y + fw * 1.9)], fill=INK, width=6)
        d.polygon([(fx, y), (fx + fw, y + fw * 0.33), (fx, y + fw * 0.7)], fill=(230, 40, 50), outline=INK)


def thumbnail(variant):
    W, H = 1280, 720
    if variant == "A":
        im = bg("garden", "yard")
        BGS.glow(im, (255, 120, 140), (560, 0, 1300, 720), 100, 170)
        c = CH.get("Cassius", "smirk").resize((640, 783))
        im.alpha_composite(c, (620, 20))
        d = ImageDraw.Draw(im)
        d.text((940, 70), "0", font=font("anton", 120), fill=(220, 230, 255), anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 300), "THE PRINCE", font=font("anton", 104), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 420), "WHO CAN'T", font=font("anton", 104), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 560), "DIE", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
    else:
        im = bg("garden", "yard")
        BGS.glow(im, (255, 80, 60), (600, 0, 1300, 720), 90, 150)
        c = CH.get("Finn", "shock").resize((620, 759))
        im.alpha_composite(c, (640, 90))
        d = ImageDraw.Draw(im)
        flags_over(d, 950, 40, 6, 40)
        d.text((330, 270), "HIS NAME", font=font("anton", 112), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 400), "WAS NOT", font=font("anton", 112), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 540), "RECORDED", font=font("anton", 112), fill=(255, 80, 70), anchor="mm", stroke_width=8, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 8")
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
    titles = ["Nightmare — UNWRITTEN Ep. 8",
              "Now I Can See How Everyone Dies",
              "The Prince Who Can't Die"]
    chap = {"s01_hook": "The Tournament of Crowns", "s02_truth": "Day 21: death flags",
            "s03_dayoff": "The most powerful nap", "s03b_seren": "The reader's flags",
            "s04_arrival": "Day 23: Prince Cassius", "s04b_aria": "Two of anything",
            "s05_finn": "Day 24: the background boy", "s05b_knife": "One dishonest trick",
            "s06_banquet": "Day 25: the banquet", "s06b_walk": "The Saintess's bakery",
            "s07_training": "Days 26–28: how to lose differently", "s07b_eve": "The Unwritten",
            "s08_fortyone": "Day 29: the forty-first", "s09_tournament": "Day 30: the final",
            "s10_draw": "The prince who stood", "s11_roof": "The count", "s12_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 8", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 8 — Nightmare. Arc 'Level Up', part 3 of 10.", "",
           "Days 21–30, level 15 to 19. Difficulty: Nightmare. Kai can now see death flags over everyone he loves, "
           "and the only way to level up is to take them down together. A Saintess learns to nap, a knight learns to ask "
           "for help, and Prince Cassius of Valdren arrives with zero flags and a smile that has read the book. "
           "At the Tournament of Crowns, chapter 358 kills a servant boy whose name was never recorded. His name is Finn.", "",
           "▶ Episode 7: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: The North. A war camp, a snowstorm and Elsa of the Seventh Guard. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hard mode, level up, "
           "system manhwa, death flags, nightmare mode, rival prince, found family, web novel, crown of ash, episode 8, season 2", "",
           "## Pinned comment",
           "How many death flags do YOU think Kai has? 🚩👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Kneel properly, Lucien. The whole world is reading.", "Cold open"),
    ("Okay. Since midnight, I can see death flags. Over everyone. Little red flags. Like bookmarks.", "Death flags"),
    ("Level sixteen. For a nap. The most powerful nap in the history of Crown of Ash.", "The nap"),
    ("Zero flags. Nothing. Not one.", "Prince Cassius"),
    ("A servant boy died in the crowd. His name was not recorded.", "Chapter 358"),
    ("There are forty-one.", "The forty-first"),
    ("Margin note. The boy in the background has a name. His name is Finn.", "Margin note"),
    ("Nobody shoots my kitchen staff.", "Elsa"),
    ("I also can't leave. Can't choose. Can't stop being exactly who it needs.", "Cassius's cage"),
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
