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


def _bust(name, expr):
    """Anime-pass bust (rig head + painted torso) with a thin outline glow; falls back to the flat drawing."""
    import rig
    from PIL import ImageFilter
    try:
        hb, hf = rig.head(name, expr, 0, False)
        t = rig.parts(name)["torso"]
    except Exception:
        return CH.get(name, expr)
    b = Image.new("RGBA", (900, 1100), (0, 0, 0, 0))
    b.alpha_composite(hb, (0, 0))
    b.alpha_composite(t.crop((rig.OX, 0, rig.OX + 900, 1100)))
    b.alpha_composite(hf, (0, 0))
    a = b.getchannel("A").filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2))
    rim = Image.new("RGBA", b.size, (255, 255, 255, 255))
    rim.putalpha(a)
    rim.alpha_composite(b)
    return rim


def thumbnail(variant):
    W, H = 1280, 720
    if variant == "A":
        im = bg("manor_ext", "tear_night")
        BGS.glow(im, (255, 230, 160), (420, 0, 1300, 720), 110, 170)
        c2 = _bust("Lucien", "smirk").resize((560, 685))
        c1 = _bust("Kai", "smirk").resize((560, 685))
        im.alpha_composite(c2, (780, 50))
        im.alpha_composite(c1, (500, 60))
        d = ImageDraw.Draw(im)
        d.text((260, 230), "THE LAST", font=font("anton", 110), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((260, 380), "LEVEL", font=font("anton", 150), fill=GOLD, anchor="mm", stroke_width=10, stroke_fill=INK)
        d.text((260, 520), "LV 50", font=font("anton", 96), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
    else:
        im = bg("manor_ext", "tear")
        BGS.glow(im, (120, 200, 255), (600, 0, 1300, 720), 110, 160)
        c = _bust("Kai", "shock").resize((620, 758))
        im.alpha_composite(c, (650, 20))
        d = ImageDraw.Draw(im)
        d.text((330, 240), "THEY'RE", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 390), "ALL A", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 540), "BOOK?!", font=font("anton", 150), fill=CYAN, anchor="mm", stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 15")
    return finish(im, OUT / f"thumbnail{'' if variant == 'A' else '_B'}.png")


def playlist_cover():
    W, H = 1280, 720
    im = bg("library", "archive")
    d = ImageDraw.Draw(im)
    for name, x, ex in (("Lucien", 120, "calm"), ("Elsa", 900, "smirk")):
        c = _bust(name, ex).resize((360, 440))
        im.alpha_composite(c, (x, 300))
    BGS.glow(im, CYAN, (330, 140, 950, 760), 80, 140)
    k = _bust("Kai", "smirk").resize((520, 636))
    im.alpha_composite(k, (380, 120))
    d = ImageDraw.Draw(im)
    w = logo(d, 640, 120, 150, anchor_left=False)
    d.text((640, 215), "THE EXTRA WHO BROKE THE PLOT", font=font("mono", 34), fill=GOLD, anchor="mm",
           stroke_width=3, stroke_fill=INK)
    return finish(im, OUT / "playlist_cover.png")


def youtube_md(tl):
    titles = ["The Last Level — UNWRITTEN Ep. 15",
              "I Told Them They're a Book",
              "One Sentence to Save the World"]
    chap = {"s01_hook": "The last page", "s02_tear": "Day 96: the sky", "s03_truth": "Where I come from",
            "s04_phone": "Two percent", "s05_cassius": "The other reader's offer", "s06_go": "Everybody says go",
            "s07_hana": "Two coffees", "s08_lucien": "The prince asks a question", "s08b_dinner": "The last dinner",
            "s09_erase": "Day 100: the white", "s10_roof": "The tear", "s11_choice": "The last sentence",
            "s12_card": "Two readers, one sentence", "s13_morning": "Seven o'clock", "s14_end": "Next season"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 15", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 15 — The Last Level. Arc 'Level Up', part 10 of 10. Season 2 finale.", "",
           "Days 96–101. The book Kai fell into was never finished, and on day one hundred it runs out of pages. "
           "The sky tears, the world starts forgetting itself, and Kai finally tells everyone the truth: in his world, "
           "they're a book. The other reader offers him a door home. One sentence left in the quill, one death flag, "
           "and one prince who still wants to know: coffee or tea?", "",
           "▶ Episode 14: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "End of season two. Subscribe so you don't miss chapter 401.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, the last level, level 50, season finale, "
           "system manhwa, death flags, isekai reader, found family, web novel, crown of ash, episode 15, season 2", "",
           "## Pinned comment",
           "Coffee or tea? Kai's answer saved the world. What's yours? ☕👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")

MOMENTS = [
    ("Last train home, butler. Midnight. Half a sentence, and you're back in your own bed. I'd take it.", "Cold open"),
    ("Kai. Kai! The goat's gone pencil!", "The goat"),
    ("I'm not from here. In the world where I'm from, all of this is a book.", "The truth"),
    ("Wait. A book. About me? Am I popular? Be honest. No. Be generous.", "Lucien's fan club"),
    ("Debt forgiven. You don't owe me silver anymore.", "Pip"),
    ("Small sentences! True ones! Everybody, write on everything you love!", "War with pencils"),
    ("Coffee or tea, Kai.", "The question"),
    ("It doesn't hurt. Being sent for somebody. It's the best job I've ever had.", "Level fifty"),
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
    shutil.copyfile(OUT.parents[1] / "ep13" / "output" / "playlist_cover.png", OUT / "playlist_cover.png")
    youtube_md(tl)
    for m in trailer_moments(tl):
        print(m["timecode"], m["text"][:50])
