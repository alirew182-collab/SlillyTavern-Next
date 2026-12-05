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
        im = bg("library", "witch_red")
        BGS.glow(im, (140, 255, 210), (700, 0, 1300, 720), 110, 160)
        BGS.glow(im, (255, 70, 60), (380, 0, 900, 720), 110, 150)
        c1 = _bust("Kai", "shock").resize((520, 636))
        c2 = _bust("Vesper", "angry").resize((580, 710))
        im.alpha_composite(c1, (500, 130))
        im.alpha_composite(c2, (760, 40))
        d = ImageDraw.Draw(im)
        d.text((270, 250), "THE WITCH", font=font("anton", 100), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((270, 390), "WANTS", font=font("anton", 150), fill=(140, 255, 210), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((270, 520), "HER PEN BACK", font=font("anton", 72), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
    else:
        im = bg("library", "witch")
        BGS.glow(im, (255, 80, 70), (600, 0, 1300, 720), 110, 160)
        c = _bust("Kai", "shock").resize((600, 734))
        im.alpha_composite(c, (660, 60))
        d = ImageDraw.Draw(im)
        d.text((330, 240), "I SENT", font=font("anton", 130), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 390), "MYSELF", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 530), "HERE?!", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 13")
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
    titles = ["Learning to Write — UNWRITTEN Ep. 13",
              "The Witch Wants Her Pen Back",
              "I Sent Myself Into This Book"]
    chap = {"s01_hook": "The pen at my throat", "s02_sentence": "Day 71: lesson one, the sentence",
            "s03_survive": "Day 72: lesson two, surviving one", "s04_small": "Days 73–74: small true things",
            "s04b_lucien": "The prince wants homework", "s05_hana": "Night 74: Hana", "s06_hal": "Day 75: two old men",
            "s06b_cassius": "The other reader", "s07_down": "Day 76: going down", "s08_vesper": "The Witch of the Archive",
            "s09_price": "Days 77–78: the price", "s09b_old": "Two old students", "s10_ledger": "Night 79: the Ledger of Pens",
            "s11_hand": "Day 80: the date", "s12_count": "Night 80: the count", "s13_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 13", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 13 — Learning to Write. Arc 'Level Up', part 8 of 10.", "",
           "Days 71–80, level 36 to 42. Still Hell. Seren teaches Kai how a sentence works: who, does, what. "
           "Corvin teaches him how to survive one, mostly by throwing books. Then they go down past the ninth floor of the Archive, "
           "to the Witch who keeps a record of every pen that ever touched this world. She wants her quill back. "
           "And her Ledger knows whose handwriting wrote send him.", "",
           "▶ Episode 12: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: Maximum. The chapters stop waiting. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hell mode, level up, "
           "system manhwa, death flags, witch, archive, time loop, found family, web novel, crown of ash, episode 13, season 2", "",
           "## Pinned comment",
           "\"(send him.)\" What do you think Kai writes after it? ✒️👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("One year, little butler. One year that pen has been gone from my desk.", "Cold open"),
    ("Never fight a sentence, Kai. Give it somewhere better to go.", "Lesson one"),
    ("He's got my silver. He ate it.", "The goat"),
    ("Drop it! Kai, drop it! That's a hole the size of you!", "Greed"),
    ("Vesper. You didn't. It's very irritating.", "Old classmates"),
    ("Then what's that in your pocket?", "The Witch"),
    ("No. Kai. That's your hand. That's your handwriting. You wrote send him.", "The hand"),
    ("Not yet, you couldn't. Look at the date, boy.", "The date"),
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
