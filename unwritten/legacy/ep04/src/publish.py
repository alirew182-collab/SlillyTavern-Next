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
        im = bg("belltower", "sunset")
        BGS.glow(im, CYAN, (-60, 40, 640, 760), 70, 150)
        k = CH.get("Kai", "shock", 2).resize((760, 929))
        im.alpha_composite(k, (-110, -20))
        d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 600, 120, 1230, 380
        d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(40, 6, 12, 235), outline=FIRE, width=8)
        d.text(((x0 + x1) / 2, y0 + 48), "SUNSET IN", font=font("mono", 44), fill=(255, 210, 200), anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 165), "00:01:00", font=font("anton", 140), fill=FIRE, anchor="mm",
               stroke_width=6, stroke_fill=INK)
        d.text((900, 560), "I REFUSE TO DIE", font=font("anton", 100), fill=WHITE, anchor="mm",
               stroke_width=9, stroke_fill=INK)
    else:
        im = bg("system", "")
        BGS.glow(im, CYAN, (300, 60, 980, 760), 90, 170)
        k = CH.get("Kai", "smirk").resize((640, 782))
        im.alpha_composite(k, (-20, 0))
        d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 600, 130, 1240, 420
        d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(6, 26, 52, 235), outline=CYAN, width=8)
        d.text(((x0 + x1) / 2, y0 + 46), "[ SYSTEM ]", font=font("mono", 38), fill=CYAN, anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 120), "ROLE: CO-AUTHOR", font=font("mono", 46), fill=WHITE, anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 200), "QUEST: SAVE THE WORLD", font=font("mono", 40), fill=GOLD, anchor="mm")
        d.text((920, 560), "HE FINALLY LIVES", font=font("anton", 96), fill=CYAN, anchor="mm",
               stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 1280 - 170, 22, "EP 4")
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
    titles = ["I Refuse to Die Meaningfully — UNWRITTEN Ep. 4",
              "The Author Wrote My Death. I Had 3 Days to Survive.",
              "How I Survived Chapter 301 (and Got a REAL System)"]
    chap = {"s01_hook": "Sunset", "s02_chapter": "Chapter 301 arrives", "s03_run": "Attempt 1: just leave",
            "s04_tower": "Attempt 2: no tower, no bell", "s05_hollow": "Attempt 3: the Hollow",
            "s06_author": "Attempt 4: talk to the Author", "s07_sunset": "Sunset", "s08_system": "The real System"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap[s['scene']]}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 4", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 4 — I Refuse to Die Meaningfully. The Season 1 finale.", "",
           "The Author is writing Chapter 301 live, and pages are falling from the sky. On the third sunset, the bell "
           "tower falls and Kai dies saving Lucien: a beautiful, meaningful death. Kai has three days to refuse it. "
           "He runs. He tears the tower down. He trains the prince. He fights the Hollows. He even messages the Author. "
           "And when the sun sets, he finally gets what every manhwa protagonist gets: a real System, and a quest.", "",
           "▶ Episode 1: https://youtu.be/XXXXXXXXXXX", "▶ Episode 2: https://youtu.be/XXXXXXXXXXX",
           "▶ Episode 3: https://youtu.be/XXXXXXXXXXX", "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Season 2: help the protagonist save the world. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #transmigration #isekai", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, transmigration, death flag, "
           "reincarnated as an extra, system manhwa, season finale, web novel, crown of ash, episode 4", "",
           "## Pinned comment",
           "Kai finally has a real System. What's the FIRST skill you'd want if you were him? 👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Chapter three hundred one. Event: the bell tower falls. Casualties: one.", "Cold open: Kai's death is scheduled"),
    ("It was paper. Thousands of pages, falling from a clear blue sky.", "The Author writing live — wonder shot"),
    ("Death flag raised. Total death flags: one.", "Death flag comedy begins"),
    ("Deviation denied. Kai is required in chapter three hundred one.", "Escape fails — callback to Ep. 1"),
    ("Kai. You need to see this. The tower. It's... it's back.", "The tower rebuilds itself"),
    ("And at the very bottom, one empty space. As I watched, a scratch appeared in the bronze. The letter K.", "Creepy bell engraving"),
    ("The chapter. Requires. A sacrifice.", "The Hollow appears"),
    ("Let Kai live. Don't you dare kill the butler. I will riot. Hashtag justice for butler number two.", "Readers' campaign"),
    ("And this time, the prince saved the butler.", "Climax sentence"),
    ("Objective: help the protagonist, Lucien, save the world. Time limit: unknown.", "The real System + main quest"),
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
