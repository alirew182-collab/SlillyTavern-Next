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
        im = INS.difficulty(W, H, 5.0, ("text:HARD",)).convert("RGBA")
        im = Image.fromarray((np.asarray(im, np.float32) * np.array([0.8, 0.8, 0.8, 1.0])).astype(np.uint8), "RGBA")
        k_ = CH.get("Kai", "shock", 2).resize((640, 783))
        BGS.glow(im, (255, 200, 90), (-80, 60, 600, 760), 70, 140)
        im.alpha_composite(k_, (-90, 0))
        d = ImageDraw.Draw(im)
        d.text((880, 640), "100 DAYS TO LEVEL 50", font=font("anton", 70), fill=WHITE, anchor="mm",
               stroke_width=7, stroke_fill=INK)
    else:
        im = bg("manor_ext", "academy")
        BGS.glow(im, (255, 230, 150), (700, 40, 1300, 720), 90, 150)
        c = CH.get("Celia", "angry").resize((560, 685))
        im.alpha_composite(c, (700, 60))
        k_ = CH.get("Kai", "shock").resize((560, 685))
        BGS.glow(im, CYAN, (-60, 60, 560, 720), 70, 110)
        im.alpha_composite(k_, (20, 60))
        d = ImageDraw.Draw(im)
        d.text((640, 650), "MIRACLE OR HERESY?", font=font("anton", 92), fill=GOLD, anchor="mm",
               stroke_width=8, stroke_fill=INK)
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
    titles = ["Difficulty: Hard — UNWRITTEN Ep. 6",
              "100 Days to Level 50 Before the World Ends",
              "Hard Mode Ruined Breakfast. Then the Saintess Came"]
    chap = {"s01_hook": "One hundred days", "s02_quiet": "One quiet week", "s03_difficulty": "The rules change",
            "s03b_author": "A message to the Author", "s03c_roof": "The protagonist on the roof",
            "s04_plan": "The plan", "s04b_seren": "The main characters we haven't met",
            "s05_hardlife": "Days 1–3: hard mode, everywhere", "s06_labyrinth": "Days 4–6: the labyrinth",
            "s07_golem": "Day 7: the golem", "s08_night": "Aria's father", "s09_floor20": "Days 8–10: the trust door",
            "s10_saintess": "The Saintess", "s10c_tea": "Judgment with tea", "s10b_chapel": "The chapel",
            "s11_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 6", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 6 — Difficulty: Hard. Arc 'Level Up' begins (1 of 10).", "",
           "The story has noticed Kai's changes. It raises the difficulty every twenty days. "
           "In one hundred days, chapter 399 ends, and there is no chapter 400. To survive, Kai must climb from "
           "level 6 to level 50, and he can only level up together with the main characters. Days 1–10: hard-mode "
           "breakfast, a stew that fights back, Aria's labyrinth, and the arrival of the Saintess Celia, "
           "who has come to decide whether Kai is a miracle or a heresy.", "",
           "▶ Episode 5: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: the Saintess's trial, and difficulty: nightmare. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hard mode, level up, "
           "system manhwa, training arc, saintess, found family, web novel, crown of ash, episode 6, season 2", "",
           "## Pinned comment",
           "Strength 3, Magic 0, Luck 99. How would YOU level up Kai? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("World collapse in one hundred days.", "Cold open"),
    ("Level fifty. I'm level six. I got level two from jam!", "Stakes + core joke"),
    ("Hard mode eggs! Kai, this is a crisis!", "Hard-mode daily life"),
    ("Margin note. This stew has been made with love.", "First co-op quest"),
    ("Margin note. Its left knee is cracked.", "Golem fight"),
    ("I think I love it.", "Aria's bond"),
    ("Main characters aren't born. They're the ones who keep showing up. You keep showing up.", "Finn"),
    ("Are you a miracle sent to save this world? Or a heresy that broke it?", "The Saintess"),
    ("Margin note. The Saintess is tired.", "Chapel"),
    ("You have ten days to show me which one you are.", "Cliffhanger"),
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
