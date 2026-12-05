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
        im = bg("library", "archive_gold")
        BGS.glow(im, GOLD, (-60, 40, 660, 760), 70, 170)
        k = CH.get("Kai", "shock", 2).resize((760, 929))
        im.alpha_composite(k, (-110, -20))
        d = ImageDraw.Draw(im)
        # glowing quill
        BGS.glow(im, GOLD, (620, 120, 1100, 600), 60, 200)
        d = ImageDraw.Draw(im)
        d.polygon([(700, 560), (1060, 170), (1100, 200), (730, 590)], fill=(250, 245, 235), outline=INK)
        x0, y0, x1, y1 = 820, 360, 1230, 560
        d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(40, 30, 8, 235), outline=GOLD, width=8)
        d.text(((x0 + x1) / 2, y0 + 44), "AUTHOR POWER", font=font("mono", 36), fill=(255, 230, 180), anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 130), "1%", font=font("anton", 120), fill=GOLD, anchor="mm",
               stroke_width=6, stroke_fill=INK)
        d.text((880, 640), "GOD'S PEN", font=font("anton", 96), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
    else:
        im = bg("garden", "night")
        BGS.glow(im, GOLD, (660, 0, 1300, 720), 70, 160)
        sr = CH.get("Seren", "smirk").resize((640, 782))
        im.alpha_composite(sr, (680, 0))
        BGS.glow(im, CYAN, (-60, 60, 600, 760), 70, 140)
        k = CH.get("Kai", "shock", 1).resize((620, 758))
        im.alpha_composite(k, (-40, 20))
        d = ImageDraw.Draw(im)
        d.text((640, 600), "SHE'S A READER TOO", font=font("anton", 104), fill=GOLD, anchor="mm",
               stroke_width=10, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 1280 - 170, 22, "EP 3")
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
    titles = ["One Percent Author — UNWRITTEN Ep. 3",
              "I Got the Author's Pen. Every Word Costs Someone.",
              "Another Reader Was Hiding in the Book All Along"]
    chap = {"s01_hook": "The book is cracking", "s02_pen": "The pen that writes reality",
            "s03_academy": "The Royal Academy", "s04_seren": "The other reader",
            "s05_price": "Chapter forty-one", "s06_heist": "The Restricted Section",
            "s07_manuscript": "One sentence", "s08_after": "The Author's message"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap[s['scene']]}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 3", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 3 — One Percent Author.", "",
           "Kai now holds the Author's quill: one percent of the power that writes Crown of Ash. He can stop the rain, "
           "save a falling boy, even make a crystal explode. But every word he writes is paid for with a word someone else "
           "loses. And at the Royal Academy, he meets Princess Seren, the heroine, who has been secretly surviving the "
           "script for two years. Because she is a reader too.", "",
           "▶ Episode 1: https://youtu.be/XXXXXXXXXXX", "▶ Episode 2: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Episode 4: the Author's room. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #transmigration #isekai", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, transmigration, reincarnated as an extra, "
           "isekai, system manhwa, the editor, royal academy arc, another reader, web novel, crown of ash, episode 3", "",
           "## Pinned comment",
           "Seren followed the script for two years to survive. Kai broke it to save people. Whose side are YOU on? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Warning. Plot integrity: twelve percent.", "Cold open: the book cracking around Kai"),
    ("I wrote four words on a blank page. It stopped raining.", "First use of the pen — wonder moment"),
    ("Especially not the abs.", "Best joke of the episode"),
    ("Every word I write has to be paid for. With a word somebody else loses.", "The rule that drives the episode"),
    ("It exploded.", "Crystal explosion at the entrance trial"),
    ("But her face... was just a blank space. Like a page somebody erased.", "Emotional gut punch: his mother's face"),
    ("You're not supposed to be here. The butler stays home in chapter four.", "Seren's reveal: another reader"),
    ("Kai... something's wrong. I can't feel it. The warmth. It's gone.", "Lucien loses his flame — the price"),
    ("I'm sorry, Kai.", "Seren's betrayal"),
    ("The Editor has no power over a story its readers love.", "Climax sentence"),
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
