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
        im = bg("room", "servant")
        BGS.glow(im, (255, 60, 50), (560, 0, 1300, 720), 110, 190)
        c = CH.get("Kai", "shock").resize((600, 734))
        im.alpha_composite(c, (660, 150))
        d = ImageDraw.Draw(im)
        flags_over(d, 960, 20, 12, 30)
        flags_over(d, 960, 92, 11, 30)
        d.text((330, 250), "23", font=font("anton", 190), fill=(255, 80, 70), anchor="mm", stroke_width=10, stroke_fill=INK)
        d.text((330, 420), "DEATH FLAGS", font=font("anton", 96), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 540), "ALL MINE", font=font("anton", 96), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    else:
        im = bg("garden", "yard")
        BGS.glow(im, (255, 200, 110), (600, 0, 1300, 720), 90, 160)
        c = CH.get("Hal", "smirk").resize((640, 783))
        im.alpha_composite(c, (630, 40))
        d = ImageDraw.Draw(im)
        d.text((330, 250), "THE BOOK", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 390), "FORGOT", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 530), "HIM", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 10")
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
    titles = ["Hell — UNWRITTEN Ep. 10",
              "Twenty-Three Death Flags. All Mine.",
              "The Sword Master the Book Forgot"]
    chap = {"s01_hook": "The roof", "s02_hell": "Day 41: welcome to Hell",
            "s03_ribs": "Day 42: the Saintess's carriage", "s04_infirmary": "Three broken ribs",
            "s05_hal": "Day 43: the man the book forgot", "s06_training": "Days 44–46: how to stand",
            "s07_roof": "Night 45: something unwritten", "s08_knives": "Day 47: chapter 305",
            "s08b_prep": "Preparations", "s09_ball": "Night 48: the night of knives",
            "s10_after": "Day 49: the bill", "s11_roof2": "Night 49: the truth, later",
            "s12_duel": "Day 50: one touch", "s13_count": "The count", "s14_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 10", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 10 — Hell. Arc 'Level Up', part 5 of 10.", "",
           "Days 41–50, level 23 to 27. Difficulty: Hell. Healing no longer works on Kai, chapters arrive twice as fast, "
           "and for the first time he can see his own death flags. Twenty-three of them. Three broken ribs later, Aria takes him to "
           "Hal, the sword master the author forgot in chapter twelve, a man with nothing over his head at all. Two nights on a roof "
           "with Lucien, the night of knives, and one very small, very sensible touch.", "",
           "▶ Episode 9: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: Brothers. A city that never sleeps, Rook's little sister bet her life, and a game that cannot be won. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hell mode, level up, "
           "system manhwa, death flags, sword master, broken ribs, found family, web novel, crown of ash, episode 10, season 2", "",
           "## Pinned comment",
           "Hal waited twenty years for someone to remember him. Who else deserves a comeback? ⚔️👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Tell me the truth. Who are you? Not the butler.", "Cold open"),
    ("Day forty-one. Difficulty change. Nightmare is over. Welcome to Hell.", "Hell begins"),
    ("Okay. Okay. That's fine. That's a normal number of flags for a man to have.", "Twenty-three flags"),
    ("Celia! Move!", "The carriage"),
    ("With that elbow? No.", "Hal and Aria"),
    ("...I hate the color gold. Everything I own is gold. I'd like one blue thing. A blue cup. That's all.", "The roof"),
    ("Elbow, little thief.", "Hal returns"),
    ("Still terrible. Come back tomorrow.", "One touch"),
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
