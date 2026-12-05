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
        im = bg("library", "ink_red")
        BGS.glow(im, (255, 214, 120), (380, 0, 900, 720), 110, 150)
        BGS.glow(im, (255, 70, 60), (700, 0, 1300, 720), 110, 160)
        c2 = _bust("HollowKing", "smirk").resize((600, 734))
        c1 = _bust("Kai", "angry").resize((520, 636))
        im.alpha_composite(c2, (760, 20))
        im.alpha_composite(c1, (480, 130))
        d = ImageDraw.Draw(im)
        d.text((260, 240), "ZERO EXP", font=font("anton", 104), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((260, 390), "7 LEVELS", font=font("anton", 120), fill=GOLD, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((260, 520), "14 DAYS", font=font("anton", 90), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
    else:
        im = bg("library", "ink")
        BGS.glow(im, (255, 80, 70), (600, 0, 1300, 720), 110, 160)
        c = _bust("HollowKing", "angry").resize((620, 758))
        im.alpha_composite(c, (650, 20))
        d = ImageDraw.Draw(im)
        d.text((330, 240), "THE KING", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 390), "WAS A", font=font("anton", 120), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 540), "HERO?!", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 14")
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
    titles = ["Maximum — UNWRITTEN Ep. 14",
              "Zero EXP. Seven Levels. Fourteen Days.",
              "The Hollow King Was a Hero"]
    chap = {"s01_hook": "Everyone in one room", "s02_max": "Day 81: Maximum", "s03_plan": "The raid, as written",
            "s04_zero": "Grinding for nothing", "s05_elsa": "Day 84: the first co-author", "s06_rule": "The rule",
            "s07_hal": "Day 86: the last student", "s08_rook": "Day 87: the thief and the whisper",
            "s09_cassius": "Night 88: what the King is", "s10_corvin": "The headmaster and the witch",
            "s11_seren": "Hana's line", "s12_lucien": "The prince's line", "s13_raid": "Day 95: the Unwritten Chapter",
            "s14_king": "The Hollow King", "s15_after": "One sentence left", "s16_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 14", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 14 — Maximum. Arc 'Level Up', part 9 of 10.", "",
           "Days 81–95, level 42 to 49. Difficulty: Maximum. The chapters stop waiting, the Hollows come three weeks early, "
           "and Kai stops getting experience. Zero, for everything. The only way to grow now is if the people he loves write him: "
           "one true sentence each, with his own quill. Then the whole party goes down into the Unwritten Chapter, "
           "where the Hollow King waits for the prince the book says must go alone.", "",
           "▶ Episode 13: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: The Last Level. Subscribe so you don't miss the finale of the arc.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, maximum difficulty, level up, "
           "system manhwa, death flags, hollow king, raid, found family, web novel, crown of ash, episode 14, season 2", "",
           "## Pinned comment",
           "Pip's sentence counted. Which one would YOU write about Kai? ✒️👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("The chapter requires a sacrifice. It always has. Ask your prince. He's read his lines.", "Cold open"),
    ("Zero? I hit it with a broom. Into a fountain. That's at least a three.", "Zero EXP"),
    ("Lucien doesn't go alone. Everybody goes.", "The plan"),
    ("Sentence about you. Written by another hand. Co-author bonus.", "Co-author"),
    ("It counted. The book says you owe me. So you have to live long enough to pay.", "Pip's loophole"),
    ("The Author's first one. Before Lucien. Before anyone. She wrote him for a year. Then she deleted him.", "The King"),
    ("Kai comes with me. It's written. Take it up with my handwriting.", "The prince's line"),
    ("An ending. For me. Nobody has ever.", "An ending"),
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
