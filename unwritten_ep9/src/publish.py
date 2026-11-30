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
        im = bg("garden", "snow")
        BGS.glow(im, (255, 80, 60), (580, 0, 1300, 720), 100, 170)
        c = CH.get("Mira", "calm").resize((620, 759))
        im.alpha_composite(c, (640, 100))
        d = ImageDraw.Draw(im)
        flags_over(d, 950, 30, 9, 36)
        d.text((330, 270), "NINE", font=font("anton", 130), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
        d.text((330, 410), "DEATH", font=font("anton", 112), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 540), "FLAGS", font=font("anton", 112), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    else:
        im = bg("garden", "snow")
        BGS.glow(im, (255, 150, 90), (600, 0, 1300, 720), 90, 150)
        c = CH.get("Varn", "calm").resize((640, 783))
        im.alpha_composite(c, (630, 40))
        d = ImageDraw.Draw(im)
        d.text((330, 260), "THE VILLAIN", font=font("anton", 104), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 390), "SAID", font=font("anton", 104), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
        d.text((330, 540), "PLEASE", font=font("anton", 150), fill=(255, 80, 70), anchor="mm", stroke_width=9, stroke_fill=INK)
    d = ImageDraw.Draw(im)
    logo(d, 28, 52, 64)
    badge(d, 28, 620, "EP 9")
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
    titles = ["The North — UNWRITTEN Ep. 9",
              "The Villain Said Please",
              "A Girl With Nine Death Flags"]
    chap = {"s01_hook": "The winter siege", "s02_pack": "Day 31: who goes north",
            "s03_road": "The road and the first Hollow", "s04_ashford": "Day 33: Ashford",
            "s05_seventh": "The Seventh Guard", "s06_soup": "The duke's soup",
            "s06b_sword": "The teacup grip", "s06c_snow": "The war on the wall",
            "s07_pardon": "Day 35: a pardon for the future", "s07b_letters": "Letters from the south",
            "s07c_names": "Names on wrists", "s08_mira": "The girl who reads pages",
            "s08b_world": "The other world", "s09_elsa": "The captain's story",
            "s09b_eve": "Night 39: the wall", "s10_siege": "Day 40: the winter siege",
            "s11_after": "Please", "s12_home": "The count", "s13_end": "Next time"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap.get(s['scene'], s['title'])}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — UNWRITTEN · Episode 9", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "UNWRITTEN · Episode 9 — The North. Arc 'Level Up', part 4 of 10.", "",
           "Days 31–40, level 19 to 23. Difficulty: Nightmare. A raven calls the party to Ashford, the last fortress "
           "before the end of the map, where an army of faceless Hollows waits in the snow. Duke Varn learns to let someone "
           "else make the soup, Lucien pardons a man for the future, and Elsa returns to the Seventh Guard she left ten years ago. "
           "Chapter 297 is coming early, and Mira, sixteen, dreams the sentence that kills her every night. Nobody waits outside.", "",
           "▶ Episode 8: https://youtu.be/XXXXXXXXXXX",
           "▶ Full series playlist: https://youtube.com/playlist?list=XXXX", "",
           "An original animated manhwa-style series. All characters and the world of Crown of Ash are original.", "",
           "⏱ Chapters", *chapters, "",
           "Next: Hell. Broken ribs, a long night on the roof with Lucien, and the sword master who taught Aria. Subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #unwritten #isekai #system", "",
           "## Tags",
           "unwritten, unwritten series, manhwa, motion manhwa, animated story, hard mode, level up, "
           "system manhwa, death flags, nightmare mode, winter siege, villain redemption, found family, web novel, crown of ash, episode 9, season 2", "",
           "## Pinned comment",
           "Varn said please. Screenshot it, it will never happen again. ❄️👇",
           "", "## Playlist", "Title: UNWRITTEN | The Extra Who Broke the Plot (Full Series)",
           "Cover: playlist_cover.png"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [
    ("Fire on the wall. Nobody steps back. Nobody.", "Cold open"),
    ("You're counting them. I know that face. I see pages too, Kai. Mine are all the same page.", "Mira's nine flags"),
    ("Then keep the house, Captain. The North is our house. And something is trying to get in.", "The Seventh Guard"),
    ("Level up. Level twenty. For soup.", "The duke's soup"),
    ("A pardon. For everything you haven't done yet. It's a strange document. I had to invent the wording.", "The pardon"),
    ("When I opened the door in the morning, she was asleep. She never woke up.", "Elsa's past"),
    ("Nobody waits outside.", "The door"),
    ("...Please.", "Varn says please"),
    ("I can see them. I tried to count. I got to twenty. Then I stopped. They're still going up.", "Kai's flags"),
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
