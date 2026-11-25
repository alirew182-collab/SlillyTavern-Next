#!/usr/bin/env python3
"""Thumbnails (A/B), youtube.md and trailer_moments.json for the long video."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backgrounds as BGS  # noqa: E402
import characters as CH  # noqa: E402
import ui_system as UI  # noqa: E402
from common import AUDIO, CYAN, FIRE, GOLD, INK, OUT, WHITE, font  # noqa: E402


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def thumbnail(variant):
    W, H = 1280, 720
    far, mid, fg = BGS.layers("hall", "fire")
    bg = far.copy()
    bg.alpha_composite(mid)
    bg = bg.crop((0, 470, 2150, 470 + 1209)).resize((W, H)).convert("RGBA")
    bg = ImageEnhance.Contrast(bg.convert("RGB")).enhance(1.25).convert("RGBA")
    # Varn silhouette in the fire (right)
    v = CH.get("Varn", "angry", silhouette=True).resize((560, 684))
    BGS.glow(bg, FIRE, (760, 40, 1300, 720), 60, 200)
    bg.alpha_composite(v, (760, 60))
    # big shocked Kai (left)
    k = CH.get("Kai", "shock", 2).resize((760, 929))
    BGS.glow(bg, CYAN, (-80, 40, 640, 760), 70, 150)
    bg.alpha_composite(k, (-120, -30))
    d = ImageDraw.Draw(bg)
    if variant == "A":
        # System window with huge 0.3%
        x0, y0, x1, y1 = 470, 70, 900, 330
        d.rounded_rectangle([x0, y0, x1, y1], 16, fill=(40, 6, 12, 230), outline=FIRE, width=8)
        d.text(((x0 + x1) / 2, y0 + 50), "SURVIVAL", font=font("mono", 44), fill=(255, 210, 200), anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 165), "0.3%", font=font("anton", 150), fill=FIRE, anchor="mm",
               stroke_width=6, stroke_fill=INK)
        d.text((W * 0.5, H - 95), "3 CHAPTERS LEFT", font=font("anton", 120), fill=WHITE, anchor="mm",
               stroke_width=10, stroke_fill=INK)
    else:
        x0, y0, x1, y1 = 520, 330, 960, 560
        d.rounded_rectangle([x0, y0, x1, y1], 16, fill=(6, 26, 52, 230), outline=CYAN, width=8)
        d.text(((x0 + x1) / 2, y0 + 45), "[ SYSTEM ]", font=font("mono", 38), fill=CYAN, anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 140), "0.3%", font=font("anton", 130), fill=CYAN, anchor="mm",
               stroke_width=6, stroke_fill=INK)
        d.text((W * 0.66, 120), "I'M THE EXTRA", font=font("anton", 110), fill=GOLD, anchor="mm",
               stroke_width=10, stroke_fill=INK)
    a = np.asarray(bg.convert("RGB"), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    vig = np.clip(1 - 0.35 * (((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2), 0.5, 1)
    img = Image.fromarray(np.clip(a * vig[..., None], 0, 255).astype(np.uint8))
    img = ImageEnhance.Color(img).enhance(1.25)
    path = OUT / f"thumbnail{'' if variant == 'A' else '_B'}.png"
    img.save(path)
    img.resize((168, 94), Image.LANCZOS).save(OUT / f"thumbnail{'' if variant == 'A' else '_B'}_168.png")
    return path


def youtube_md(tl):
    titles = ["I Became the Extra Who Dies in Chapter 3",
              "0.3% Chance to Survive — So I Broke the Plot",
              "I Woke Up as Butler #2. He Dies in Chapter 3."]
    chap_names = {"s01_hook": "Chapter two. The fire.", "s02_awake": "Waking up as Butler #2",
                  "s03_escape": "Deviation denied", "s04_lucien": "Training the future emperor",
                  "s05_spy": "Who opens the door for the Duke?", "s06_attack": "The night of the fire",
                  "s07_after": "The Author has noticed you"}
    chapters = [f"{mmss(0 if i == 0 else s['start'])} {chap_names[s['scene']]}" for i, s in enumerate(tl["scenes"])]
    md = ["# YouTube upload kit — long video", "", "## Title options (≤ 60 chars)"]
    md += [f"{i}. {t} ({len(t)})" for i, t in enumerate(titles, 1)]
    md += ["", "## Description", "",
           "Kai finished the web novel *Crown of Ash* at 4 AM, left one angry comment… and woke up inside "
           "the book as Butler #2 — a nameless extra who dies in Chapter 3 when Duke Varn burns the manor.",
           "Survival chance: 0.3%. The plot won't let him leave. So he decides to break it.", "",
           "An original animated manhwa-style story (motion manhwa). All characters and the world of Crown of Ash "
           "are original.", "", "⏱ Chapters", *chapters, "",
           "What should Kai do when the Author comes for him? Part 2 is coming — subscribe so you don't miss it.", "",
           "#manhwa #animatedstory #transmigration #isekai #system", "",
           "## Tags",
           "manhwa, manhwa recap, motion manhwa, animated story, transmigration, reincarnated as an extra, "
           "isekai, system manhwa, villain, web novel, i became the extra, original story, fantasy story, "
           "crown of ash, survival chance",
           "", "## Pinned comment",
           "Kai survived by knowing the ending. If YOU woke up inside the last book you read — which book is it, "
           "and how long would you survive? 👇"]
    (OUT / "youtube.md").write_text("\n".join(md) + "\n")


MOMENTS = [   # (exact line text, why it works)
    ("Warning. Survival chance: zero point three percent.", "Cold open: red System window, 0.3% survival — instant stakes"),
    ("This is chapter two.", "Strongest hook line + impact frame on Varn's silhouette"),
    ("Skill: Polishing silverware. Level one.", "Best joke of the episode, and it pays off in the fire"),
    ("Deviation denied.", "Glitching 'Deviation denied' — the book won't let him leave"),
    ("Move!", "Chandelier impact, speed lines — first act of defiance"),
    ("Something's... burning. Inside my hands.", "Lucien's blue flame awakens — visual wow moment"),
    ("Tell me who you really work for. Before I tell the Duke.", "Elsa's interrogation — suspicion/tension"),
    ("Under it, one word. Reader.", "Creepy open loop: Tobias drew Kai's face"),
    ("Mira is alive.", "Climax line that stops the villain's blade"),
    ("The Author has noticed you.", "Red glitch cliffhanger — promise of Part 2"),
]


def trailer_moments(tl):
    out = []
    for text, why in MOMENTS:
        l = next((x for x in tl["lines"] if x["text"] == text), None)
        if l is None:
            continue
        lid = l["id"]
        out.append({"id": lid, "start": l["start"], "end": l["end"], "timecode": mmss(l["start"]),
                    "speaker": l["speaker"], "text": l["text"], "why": why})
    (OUT / "trailer_moments.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out


if __name__ == "__main__":
    tl = json.loads((AUDIO / "timeline.json").read_text())
    for v in ("A", "B"):
        print(thumbnail(v))
    youtube_md(tl)
    for m in trailer_moments(tl):
        print(m["timecode"], m["id"], m["text"])
