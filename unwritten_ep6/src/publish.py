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
        im = INS.difficulty(W, H, 5.0, ("text:MAXIMUM",)).convert("RGBA")
        im = Image.fromarray((np.asarray(im, np.float32) * np.array([0.8, 0.8, 0.8, 1.0])).astype(np.uint8), "RGBA")
        k_ = CH.get("Kai", "shock", 2).resize((640, 783))
        BGS.glow(im, (170, 40, 255), (-80, 60, 600, 760), 70, 160)
        im.alpha_composite(k_, (-90, 0))
        d = ImageDraw.Draw(im)
        d.text((880, 640), "30 DAYS TO LEVEL 50", font=font("anton", 70), fill=WHITE, anchor="mm",
               stroke_width=7, stroke_fill=INK)
    else:
        im = bg("manor_ext", "academy")
        d = ImageDraw.Draw(im)
        for k in range(9):          # torn sky
            x = 80 + k * 140
            d.line([(x, 0), (x + 60, 120), (x + 10, 230), (x + 70, 330)], fill=(255, 255, 255, 255), width=6)
        BGS.glow(im, (255, 255, 255), (0, -100, 1280, 300), 80, 120)
        party = [("Aria", "angry", 900), ("Varn", "calm", 660), ("Rook", "smirk", 400), ("Lucien", "angry", 140)]
        for n, ex, x in party:
            c = CH.get(n, ex).resize((400, 489))
            im.alpha_composite(c, (x, 250))
        k_ = CH.get("Kai", "angry").resize((520, 636))
        BGS.glow(im, GOLD, (400, 120, 900, 720), 70, 110)
        im.alpha_composite(k_, (380, 110))
        d = ImageDraw.Draw(im)
        d.text((640, 650), "LV 6 → 50", font=font("anton", 110), fill=GOLD, anchor="mm",
               stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 1280 - 170, 22, "EP 6")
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
    titles = ["Difficulty: Maximum — UNWRITTEN Ep. 6",
              "30 Days to Reach Level 50 Before the World Ends",
              "The Story Keeps Raising the Difficulty"]
    chap = {"s01_hook": "Difficulty rising", "s02_quiet": "One quiet week", "s03_difficulty": "The rules change",
            "s03b_author": "A message to the Author", "s04_plan": "The training schedule",
            "s05_aria": "Days 1–5: the labyrinth (Hard)", "s06_nightmare": "Day 6: Nightmare",
            "s07_north": "Days 6–12: Varn's war camp", "s08_hell": "Day 13: Hell",
            "s09_drafts": "Days 13–20: the Tower of Drafts", "s10_library": "Days 21–26: learning to write",
            "s11_maximum": "Day 27: Maximum", "s11b_eve": "The night before the raid",
            "s12_raid": "The Hollow King", "s13_last_level": "The last level", "s14_collapse": "The world begins to break",
            "s15_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 6", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 6 — Difficulty: Maximum.", "",
           "The story has noticed Kai's changes. To restore balance, it raises the difficulty every few days: "
           "Hard, Nightmare, Hell, Maximum. In thirty days, chapter 399 ends, and there is no chapter 400. "
           "When the story ends, the world collapses. To survive, Kai must climb from level 6 to level 50, "
           "and he can only do it together with the main characters: Aria's labyrinth, Duke Varn's war camp in the north, "
           "the Tower of Drafts with Lucien and Rook, and skill training with Seren and Headmaster Corvin.", "",
           "▶ Episode 5: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: the world is breaking. The Unwritten go to save it. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, difficulty maximum, level up, "
           "system manhwa, training arc, found family, world ending, web novel, crown of ash, episode 6, season 2", "",
           "## Pinned comment",
           "Which training arc was your favorite: the labyrinth, the north, or the Tower of Drafts? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Difficulty: maximum.", "Cold open: difficulty climbs"),
    ("Level fifty. I'm level six. I got level six from jam!", "Stakes + core joke"),
    ("Hard mode eggs! Kai, this is a crisis!", "Hard-mode daily life"),
    ("Margin note! Finn ducks!", "Nightmare mode: Finn saved"),
    ("Warmth makes you slow. Cold makes you honest. What do you want, butler? Honestly.", "Varn's training"),
    ("I remember who I am. You're just the draft. I'm the version with friends.", "Lucien vs draft Lucien"),
    ("World boss: The Hollow King. Level: ninety-nine. Difficulty: maximum.", "World boss"),
    ("I'm not from this world. I read it. Crown of Ash was a web novel. On my phone.", "Kai tells the truth"),
    ("Level up. Kai is now level fifty.", "Level 50"),
    ("World collapse has begun.", "Cliffhanger"),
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
