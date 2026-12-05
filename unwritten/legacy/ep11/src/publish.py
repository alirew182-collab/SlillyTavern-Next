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
        im = bg("hall", "casino")
        BGS.glow(im, (255, 60, 90), (560, 0, 1300, 720), 110, 190)
        c = CH.get("Odile", "smirk").resize((620, 758))
        im.alpha_composite(c, (650, 40))
        d = ImageDraw.Draw(im)
        d.text((330, 230), "BET", font=font("anton", 150), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 390), "YOUR LIFE", font=font("anton", 130), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 530), "THE HOUSE NEVER LOSES", font=font("anton", 54), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
    else:
        im = bg("garden", "lark_bridge")
        BGS.glow(im, (255, 200, 110), (500, 0, 1300, 720), 90, 160)
        c1 = CH.get("Lucien", "smirk").resize((520, 636))
        c2 = CH.get("Rook", "smirk").resize((560, 685))
        im.alpha_composite(c1, (560, 120))
        im.alpha_composite(c2, (800, 60))
        d = ImageDraw.Draw(im)
        d.text((300, 270), "BROTHERS", font=font("anton", 130), fill=(255, 200, 90), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((300, 420), "BY CHOICE", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 11")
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
    titles = ["Brothers — UNWRITTEN Ep. 11",
              "I Tied the House That Never Loses",
              "She Bet Her Life at the Last Table"]
    chap = {"s01_hook": "The Last Hand", "s02_road": "Day 51: the road to Lark",
            "s02b_story": "Three thousand gold", "s03_lark": "Night 52: the city that never sleeps",
            "s04_house": "Day 53: the House of Lark", "s05_card": "Night 54: the card under the door",
            "s06_study": "Days 55–57: the game that cannot be won", "s06b_pip": "Night 56: the dealers' gallery",
            "s07_oath": "Night 57: by choice", "s08_hell": "Day 58: Hell takes a shortcut",
            "s08b_plan": "The plan", "s09_lasthand": "Night 59: the Last Hand",
            "s10_pip": "Day 60: the bill", "s11_count": "The count", "s12_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 11", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 11 — Brothers. Arc 'Level Up', part 6 of 10.", "",
           "Days 51–60, level 27 to 31. Still Hell. Rook's little sister Pip bet her life at the Last Table in Lark, "
           "the city that never sleeps, and lost. The House has never lost a hand. Kai's luck doesn't work inside it, "
           "the book says Rook will betray Lucien to buy her back, and someone from Valdren has paid for the butler's table in advance. "
           "A goat, an oath on a bridge, and one card that was never written.", "",
           "▶ Episode 10: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: The Tower of Drafts. Lucien meets the Lucien the author wrote first. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hell mode, level up, "
           "system manhwa, death flags, gambling city, casino, found family, sworn brothers, web novel, crown of ash, episode 11, season 2", "",
           "## Pinned comment",
           "\"Not by blood. Not by name. By choice.\" Rook, Lucien or Kai — who's the best brother? 🃏👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("One hand, butler. Your life against hers. Highest card wins. The House has never lost.", "Cold open"),
    ("At the Last Table you bet your life. If you lose, you belong to the House. On day sixty, forever.", "The Last Table"),
    ("We are not taking the goat.", "Lark"),
    ("Gold doesn't buy lives in my House, Highness. A life buys a life. Or a crown does.", "Madame Odile"),
    ("Today isn't written yet.", "The card under the door"),
    ("Not by blood. Not by name. By choice. That's the oath. It's very short. Gamblers don't like long promises.", "The oath"),
    ("Rule four, Madame. The player may play any card in his hand. I play this one.", "The Last Hand"),
    ("Keep it. It was never mine. It just lived in my sock drawer, waiting for the right person.", "Pip"),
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
