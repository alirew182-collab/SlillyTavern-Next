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
    if variant == "A":
        im = bg("system", "")
        d = ImageDraw.Draw(im)
        for k in range(7):          # infinite class list behind
            y = 105 + k * 68
            d.rounded_rectangle([620, y, 1240, y + 58], 12, fill=(8, 26, 52, 220), outline=CYAN, width=3)
            d.text((650, y + 29), ["SWORD SAINT", "DRAGON KNIGHT", "TAX WIZARD", "SENTIENT SPOON", "???", "MARGIN WRITER",
                                   "PROFESSIONAL NAPPER"][k], font=font("mono", 34),
                   fill=GOLD if k == 5 else (235, 245, 255), anchor="lm")
        BGS.glow(im, GOLD, (600, 410, 1260, 490), 40, 160)
        BGS.glow(im, CYAN, (-60, 40, 640, 760), 70, 150)
        k_ = CH.get("Kai", "shock", 2).resize((720, 880))
        im.alpha_composite(k_, (-100, -10))
        d = ImageDraw.Draw(im)
        d.text((880, 650), "INFINITE CLASSES", font=font("anton", 92), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
    else:
        im = bg("garden", "festival")
        BGS.glow(im, CYAN, (380, 60, 900, 720), 60, 90)
        party = [("Aria", "smirk", 900), ("Rook", "smile", 640), ("Seren", "smile", 380), ("Lucien", "smile", 120)]
        for n, ex, x in party:
            c = CH.get(n, ex).resize((420, 513))
            im.alpha_composite(c, (x, 230))
        k_ = CH.get("Kai", "smirk").resize((520, 636))
        im.alpha_composite(k_, (380, 120))
        d = ImageDraw.Draw(im)
        d.text((640, 650), "LEVEL UP = MAKE FRIENDS", font=font("anton", 82), fill=GOLD, anchor="mm",
               stroke_width=8, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 1280 - 170, 22, "EP 5")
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
    titles = ["Choose Your Class (From Infinity) — UNWRITTEN Ep. 5",
              "I Level Up by Making Friends, Not Killing Monsters",
              "Out of Infinite Classes, Only One Fits Him"]
    chap = {"s01_hook": "Infinite classes", "s02_level1": "Level one (and a slime)", "s03_lucien": "Breakfast with the prince",
            "s04_seren": "Ramen at midnight", "s05_elsa": "The broom master", "s06_aria": "Aria Valenhart",
            "s06b_festival": "The Founders Festival", "s06c_father": "The knight commander", "s07_rook": "Rook",
            "s07b_brothers": "Sworn brothers", "s08_varn": "Dinner with the villain", "s08b_corvin": "The Library of Roles",
            "s09_classes": "Infinity", "s10_battle": "The first party battle", "s10b_infirmary": "The infirmary",
            "s11_footnote": "Footnote"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 5", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 5 — Choose Your Class (From Infinity). Season 2 begins.", "",
           "Kai survived. He has a real System now. But Co-Authors get zero EXP from monsters: they level up through bonds "
           "with main characters. So the butler sets out to befriend the heroes and heroines of Crown of Ash: breakfast with "
           "the prince, midnight ramen with Seren, broom lessons with Elsa, a very strange spar with Aria, card games with Rook, "
           "and dinner with Duke Varn. At level five, he must choose one class from an infinite list: not the strongest one, but the one that truly fits him.", "",
           "▶ Episode 4 (Season 1 finale): https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: the party hunts for the missing chapter 400. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, class selection, hidden class, "
           "system manhwa, level up, found family, academy arc, web novel, crown of ash, episode 5, season 2", "",
           "## Pinned comment",
           "Kai's class is Margin Writer. If you could write ONE margin note in your own life, what would it say? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Class selection unlocked. Available classes: infinite.", "Cold open: the infinite class list"),
    ("Slime defeated. Experience gained: zero.", "Zero EXP from a slime — core joke"),
    ("Level two! From jam! I leveled up from jam!", "Bonds give levels"),
    ("Did you just level up from my emotional breakdown?", "Seren's ramen scene payoff"),
    ("...Did you just hit me by falling over?", "Aria's spar"),
    ("Sit.", "Dinner with Varn"),
    ("Why did the slime break up with the broom? It felt swept away.", "Class trial comedy"),
    ("I choose Margin Writer.", "Class reveal"),
    ("My sister has a doctor now. Paid for by friends. Get lost.", "Rook rejects his betrayal fate"),
    ("Fate. Dies in chapter four hundred. Cause of death: the Unfinished Ending.", "Cliffhanger"),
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
