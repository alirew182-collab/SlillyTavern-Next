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
        im = bg("tower", "night")
        BGS.glow(im, (255, 60, 60), (760, 0, 1300, 720), 110, 170)
        BGS.glow(im, (255, 200, 110), (420, 0, 900, 720), 110, 150)
        c1 = CH.get("Lucien", "shock").resize((520, 636))
        c2 = CH.get("DraftLucien", "smirk").resize((560, 685))
        im.alpha_composite(c1, (520, 120))
        im.alpha_composite(c2, (790, 60))
        d = ImageDraw.Draw(im)
        d.text((270, 250), "HIS FIRST", font=font("anton", 100), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((270, 390), "DRAFT", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((270, 520), "WANTS HIS LIFE", font=font("anton", 64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
    else:
        im = bg("draft", "outline")
        BGS.glow(im, (255, 80, 70), (600, 0, 1300, 720), 110, 160)
        c = CH.get("Kai", "shock").resize((600, 734))
        im.alpha_composite(c, (660, 60))
        d = ImageDraw.Draw(im)
        d.text((330, 240), "SOMEONE", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 390), "SENT", font=font("anton", 160), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 530), "ME", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 12")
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
    titles = ["The Tower of Drafts — UNWRITTEN Ep. 12",
              "The Prince Met His First Draft",
              "Someone Sent Me Into This Book"]
    chap = {"s01_hook": "Two Luciens", "s02_key": "Day 61: the key", "s02b_roof": "Night 61: the roof, again",
            "s03_door": "Day 62: the door", "s03b_unfinished": "The unfinished", "s04_outline": "Floor one: the outline",
            "s05_sketch": "Floor two: the comedy draft", "s06_cut": "Floor three: deleted scenes",
            "s07_stairs": "Night 67: the stairs", "s08_top": "Day 68: draft one", "s08b_want": "What do you want?",
            "s08c_cassius": "The reader on the balcony", "s09_fall": "The fall of the Tower",
            "s10_count": "Night 70: the count", "s11_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 12", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 12 — The Tower of Drafts. Arc 'Level Up', part 7 of 10.", "",
           "Days 61–70, level 31 to 36. Still Hell. Cassius's key opens a tower made of everything the author threw away: "
           "the outline, a comedy she abandoned after nine pages, a deleted queen. At the top waits Draft One, the first Lucien. "
           "Perfect. Never tired. Never wanted anything. And he wants his life back. Kai can't change the story, "
           "but the paper can't see him, and every page has margins.", "",
           "▶ Episode 11: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: Learning to Write. Seren, Corvin, and the Witch of the Archive. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hell mode, level up, "
           "system manhwa, death flags, first draft, doppelganger, found family, web novel, crown of ash, episode 12, season 2", "",
           "## Pinned comment",
           "\"What do you want?\" Who do you think sent Kai into the book? 📜👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Kneel, copy. She wrote me first. She loved me first. You are what she settled for.", "Cold open"),
    ("When a draft meets the version that replaced it, it wants its place back.", "The Tower"),
    ("Rook. Funny. Betrays the prince. Drowns. And then in brackets. Make it sad.", "The outline"),
    ("Honestly? That's the most realistic one so far.", "Draft two"),
    ("Because with me, you were happy. And she needed a hero who was alone. Lonely heroes sell better, I'm told.", "The deleted queen"),
    ("What do you want?", "Draft One"),
    ("He sat down. He was tired. And for the first time, somebody let him rest.", "An ending"),
    ("There are two readers in this book, butler.", "Two readers"),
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
