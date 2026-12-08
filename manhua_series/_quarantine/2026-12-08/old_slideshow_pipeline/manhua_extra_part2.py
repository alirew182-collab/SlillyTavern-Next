#!/usr/bin/env python3
"""
PART 2 of "I Got Transported Into a Manhua... But I'm Not the Main Character"  (~76 s)

Continuity with Part 1: the same helpers, characters, colours, panels, fonts and caption look are
imported straight from manhua_extra.py; the same voices are reused from voices.json (+ one new
SYSTEM voice). VOICE FIRST: part2_audio.py generates/caches everything in ./audio/part2, builds the
timeline from the real clip lengths and saves word timings to timings_part2.json.

Big moments are pinned to words: DING! on "Ding", the glitch on "protagonist", the door kick, the
explosion, "MY NOODLES!", CHAPTER 3 on "three", the block on "He's", SIDEKICK on "sidekick", CH. 50 on "fifty".

Usage:
  export ELEVENLABS_API_KEY=...        # read from the environment only
  python3 manhua_extra_part2.py        # audio (cached) -> 720p preview -> 1080x1920 final
"""
import argparse
import functools
import glob
import math
import os
import subprocess
import sys
from multiprocessing import Pool

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import manhua_extra as M                       # Part 1 helpers, characters, panels, captions
import part2_audio as A2
from manhua_extra import (GOLD, HERO, INK, ME, PAPER, SKIN, WHITE, YM, Panel, bez, clamp, draw_chibi, draw_person,
                          ease, ell, focus_lines, glow, hash01, lerp, sfx_text, sparkles, speed_lines, speech_bubble,
                          spring)

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SS, BASE_W, BASE_H = 30, 2, 1080, 1920
EV = None


def mouth(spk, t):
    return M.mouth(spk, t)


def W(lid, word):
    return M.AP.word_at(M.TL, lid, word)


def compute_events():
    tl = M.TL
    L = tl["lines"]
    sc = {s["scene"]: s for s in tl["scenes"]}
    end = lambda k: L[k]["start"] + L[k]["duration"]  # noqa: E731
    ev = {"scene": sc,
          "day10": W("p02", "ten"), "happy": W("p02", "never"), "bell": sc[2]["start"] + 0.3,
          "plot": W("p04", "Plot"), "ding": W("p05", "Ding"), "finally": W("p06", "FINALLY"),
          "glitch": W("p07", "protagonist"), "forhim": L["p08"]["start"] + 0.1,
          "kick": sc[4]["start"] + 0.3, "this": W("p09", "THIS"),
          "noodles": W("p10", "NOODLES"), "ch3": W("p11", "three"),
          "block": W("p12", "He's"), "brother1": W("p12", "brother"),
          "freeze": W("p13", "survived"), "brother2": W("p13", "Brother"),
          "sidekick": W("p13", "sidekick"), "fifty": W("p13", "fifty")}
    ev["float"] = ev["glitch"] + 0.35
    ev["clash"] = end("p09") + 0.2
    ev["boom"] = ev["clash"] + 1.3
    ev["aim"] = end("p11") + 0.15
    ev["tbc"] = end("p13") + 0.6
    # Part 1 render code reads these keys for screen shake / flashes
    ev.update(blast=ev["clash"], impact=ev["boom"], shout=ev["noodles"], slap=ev["block"], fate=ev["ding"])
    return ev


# ==========================================================================
# Small Part-2 props
# ==========================================================================
def apron(p, x, y, s):
    p.poly([(x - 54 * s, y - 560 * s), (x + 54 * s, y - 560 * s), (x + 72 * s, y - 150 * s), (x - 72 * s, y - 150 * s)],
           (250, 248, 240), 4 * s)
    p.line([(x - 40 * s, y - 560 * s), (x, y - 610 * s), (x + 40 * s, y - 560 * s)], (250, 248, 240), 7 * s)
    p.rect((x - 30 * s, y - 470 * s, x + 30 * s, y - 420 * s), (230, 90, 60), 3 * s)        # little bowl print


def sweat_drops(p, x, y, s, n=3):
    for i in range(n):
        sx, sy = x + (40 + i * 26) * s, y + (-30 + i * 34) * s
        p.poly([(sx, sy - 22 * s), (sx + 12 * s, sy + 6 * s), (sx, sy + 16 * s), (sx - 12 * s, sy + 6 * s)], (140, 200, 255), 3 * s)


def bowl(p, x, y, s, spill=0.0):
    p.poly(ell(x, y, 70 * s, 46 * s, 20, 0, math.pi), (230, 90, 60), 4 * s)
    p.rect((x - 72 * s, y - 6 * s, x + 72 * s, y + 4 * s), (230, 90, 60), 4 * s)
    for i in range(5):
        p.line(bez((x - 50 * s + i * 25 * s, y - 4 * s), (x - 40 * s + i * 25 * s + spill * 60 * s, y - 60 * s * (0.4 + spill)),
                   (x - 50 * s + i * 25 * s + spill * 120 * s, y - (20 + spill * 140) * s)), (250, 225, 150), 5 * s)


def system_window(p, cx, cy, w, h, t, scale=1.0, glitch=0.0, host="?"):
    """Glowing blue game-style UI panel; text appears word by word from the SYSTEM lines."""
    if scale <= 0.02:
        return
    w, h = w * scale, h * scale
    glow(p.img, p.k, cx, cy, max(w, h) * 0.8, (40, 110, 255), 0.55 * scale)
    passes = [(0, (20, 60, 150, 225), (140, 210, 255))]
    if glitch > 0:
        dx = 18 * glitch * (1 if int(t * 30) % 2 else -1)
        passes = [(dx, (255, 40, 120, 120), (255, 80, 160)), (-dx, (40, 255, 230, 120), (80, 255, 240))] + passes
    for dx, fill, border in passes:
        jx = dx + ((hash01(int(t * 30), 7) - 0.5) * 40 * glitch if glitch else 0)
        p.rrect((cx - w / 2 + jx, cy - h / 2, cx + w / 2 + jx, cy + h / 2), 34 * scale, fill, 6, border)
    if scale < 0.6:
        return
    p.rrect((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 70), 34, (60, 140, 255, 230))
    p.poly([(cx - w / 2 + 50, cy - h / 2 + 35), (cx - w / 2 + 64, cy - h / 2 + 21), (cx - w / 2 + 78, cy - h / 2 + 35),
            (cx - w / 2 + 64, cy - h / 2 + 49)], WHITE)
    p.text((cx - w / 2 + 100, cy - h / 2 + 36), "SYSTEM", 40, WHITE, anchor="lm")
    # word-by-word text from the system's current line
    lid = "p07" if t >= M.TL["lines"]["p07"]["start"] - 0.1 else "p05"
    words = [x for x in M.TL["lines"][lid]["words"] if t >= x["start"]]
    txt = " ".join(x["word"] for x in words)
    f = M.font(46 * p.k, "bold")
    lines, cur = [], ""
    for wd in txt.split():
        test = (cur + " " + wd).strip()
        if f.getlength(test) / p.k > w - 90:
            lines.append(cur)
            cur = wd
        else:
            cur = test
    lines.append(cur)
    for i, ln in enumerate(lines[:3]):
        p.text((cx - w / 2 + 45, cy - h / 2 + 120 + i * 58), ln, 46, WHITE, anchor="lm", kind="bold")
    p.text((cx - w / 2 + 45, cy + h / 2 - 50), f"HOST: {host}", 34, (170, 220, 255), anchor="lm", kind="bold")
    fillw = (w - 90) * clamp((t - EV["ding"]) / 1.5)
    p.rrect((cx + w / 2 - 300, cy + h / 2 - 66, cx + w / 2 - 45, cy + h / 2 - 34), 12, (10, 30, 80), 3, (140, 210, 255))
    p.rrect((cx + w / 2 - 300, cy + h / 2 - 66, cx + w / 2 - 300 + 255 * clamp(fillw / (w - 90)), cy + h / 2 - 34), 12,
            (120, 220, 255))


@functools.lru_cache(maxsize=4)
def bg_mountain_shop(w, h):
    """Foot of the sect mountain: dawn sky, the sect's halls on the peak."""
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), PAPER)
    p = M.P(img, M.SD)
    p.vgrad((0, 0, w, h * 0.7), (255, 210, 170), (200, 225, 245), 30)
    p.poly([(-50, h * 0.62), (w * 0.2, h * 0.3), (w * 0.42, h * 0.12), (w * 0.62, h * 0.28), (w * 0.85, h * 0.2),
            (w + 50, h * 0.5), (w + 50, h * 0.62)], (150, 170, 195), 4)
    M.roof(p, w * 0.33, w * 0.52, h * 0.15, 40, (40, 80, 90))
    M.roof(p, w * 0.75, w * 0.92, h * 0.23, 34, (40, 80, 90))
    p.rect((0, h * 0.42, w, h * 0.5), (235, 238, 242, 150))
    p.rect((0, h * 0.62, w, h), (214, 200, 175))
    return img


@functools.lru_cache(maxsize=4)
def bg_shop_inside(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), (120, 80, 55))
    p = M.P(img, M.SD)
    for i in range(14):
        p.rect((i * 75, 0, i * 75 + 72, h * 0.72), (150 - (i % 2) * 12, 100 - (i % 2) * 8, 65), 3)
    p.rect((0, h * 0.72, w, h), (90, 62, 45))
    for i, lx in enumerate((w * 0.15, w * 0.45)):
        p.line([(lx, 0), (lx, 80)], INK, 3)
        p.el(lx, 115, 34, 42, (220, 50, 40), 4)
    p.rect((w * 0.72, h * 0.2, w * 0.97, h * 0.72), (60, 40, 30), 5)                   # doorway
    p.text((w * 0.3, h * 0.12), "NOODLES #47", 52, (250, 230, 190), 5, (90, 40, 20))
    return img


# ==========================================================================
# SCENE 0 — "PREVIOUSLY..." fast scroll through real Part 1 panels
# ==========================================================================
@functools.lru_cache(maxsize=16)
def recap_img(path, w, h):
    im = Image.open(path).convert("RGB")
    im = im.crop((0, int(im.height * 0.02), im.width, int(im.height * 0.66)))
    im = im.resize((int(w * M.SD), int(h * M.SD)), Image.LANCZOS)
    a = im.convert("L").convert("RGB")
    return Image.blend(im, Image.merge("RGB", [x.point(lambda v, m=m: min(255, int(v * m))) for x, m in
                                               zip(a.split(), (1.08, 0.98, 0.82))]), 0.55)


def scene0_panels():
    files = sorted(glob.glob(os.path.join(HERE, ".cache", "recap_*.png")), key=lambda f: float(f.split("_")[-1][:-4]))

    def mk(path):
        def draw(p, w, h, t):
            p.img.paste(recap_img(path, w, h), (0, 0))
        return draw
    panels = [Panel(1000, mk(f)) for f in files]
    dur = EV["scene"][0]["end"] - 0.4
    return panels, [(i * dur / len(panels), i) for i in range(len(panels))]


# ==========================================================================
# SCENE 1 — My noodle shop at the foot of the mountain. Day ten. Bliss.
# ==========================================================================
def scene1_panels():
    def shop(p, w, h, t):
        p.img.paste(bg_mountain_shop(w, h), (0, 0))
        M.roof(p, w * 0.08, w * 0.72, h * 0.5, 70, (150, 45, 35))
        p.rect((w * 0.1, h * 0.5, w * 0.12, h * 0.95), (110, 60, 40), 3)
        p.rect((w * 0.68, h * 0.5, w * 0.7, h * 0.95), (110, 60, 40), 3)
        p.rect((w * 0.2, h * 0.52, w * 0.6, h * 0.6), (250, 235, 200), 4)
        p.text((w * 0.4, h * 0.56), "NOODLES #47", 46, (170, 40, 30))
        draw_person(p, w * 0.4, h * 0.98, 0.72, ME, m=mouth("narrator", t), face="laugh" if mouth("narrator", t) < 0.1 else "normal",
                    blur="face", hands=[(-120, -330), (110, -380)])
        apron(p, w * 0.4, h * 0.98, 0.72)
        p.rect((w * 0.06, h * 0.78, w * 0.74, h * 0.98), (150, 95, 60), 5)                 # counter
        p.el(w * 0.55, h * 0.77, 80, 26, (60, 60, 66), 4)                                    # pot + steam
        for i in range(3):
            p.line(bez((w * 0.52 + i * 30, h * 0.75), (w * 0.5 + i * 30 + math.sin(t * 2 + i) * 20, h * 0.68),
                       (w * 0.53 + i * 30, h * 0.6)), (255, 255, 255, 150), 6)
        # the sign
        p.line([(w * 0.86, h * 0.98), (w * 0.86, h * 0.62)], (110, 70, 40), 10)
        p.rrect((w * 0.73, h * 0.5, w * 0.99, h * 0.66), 10, (240, 225, 190), 5)
        p.text((w * 0.86, h * 0.545), "NO CULTIVATORS", 30, (60, 40, 30))
        p.text((w * 0.86, h * 0.6), "ALLOWED", 38, (190, 30, 30))
        p.el(w * 0.86, h * 0.43, 46, 46, None, 8, (210, 30, 30))
        p.line([(w * 0.86 - 32, h * 0.43 - 32), (w * 0.86 + 32, h * 0.43 + 32)], (210, 30, 30), 8)
        p.text((w * 0.86, h * 0.43), "气", 34, INK) if False else p.el(w * 0.86, h * 0.43, 14, 14, (90, 150, 255))
        if t > EV["day10"]:
            sfx_text(p.img, p.k, "DAY 10", w * 0.25, h * 0.14, 90, WHITE, -0.08, spring(t - EV["day10"], 18, 6),
                     outline=(90, 40, 20), outline2=(230, 120, 60))

    def happy(p, w, h, t):
        p.rect((0, 0, w, h), (255, 236, 205))
        sparkles(p, w, h, 31, t, (255, 190, 80), 14, 30)
        for i in range(5):
            u = (t * 0.6 + i / 5) % 1
            x, y = w * (0.6 + 0.08 * i % 0.4), h * (0.8 - u * 0.6)
            p.poly([(x, y + 20), (x - 22, y - 2), (x - 12, y - 18), (x, y - 8), (x + 12, y - 18), (x + 22, y - 2)], (240, 90, 110, int(255 * (1 - u))))
        draw_chibi(p, w * 0.33, h * 0.96, 0.95, "happy", mouth("narrator", t), blush=True, hand=(w * 0.33 + 200, h * 0.96 - 250))
        bowl(p, w * 0.33 + 230, h * 0.96 - 250, 1.0)

    return [Panel(1150, shop), Panel(850, happy)], [(0, 0), (EV["happy"] - 0.4, 1)]


# ==========================================================================
# SCENE 2 — The bell rings. The protagonist walks in, glowing. Plot detected.
# ==========================================================================
def scene2_panels():
    def counter(p, w, h, t):
        p.img.paste(bg_shop_inside(w, h), (0, 0))
        u = t - EV["bell"]
        if u > 0:
            glow(p.img, p.k, w * 0.85, h * 0.5, 520, (255, 190, 60), 0.6)
            sparkles(p, w, h, 41, t, (255, 235, 160), 14, 26)
            sfx_text(p.img, p.k, "RING~", w * 0.82, h * 0.12, 64, (255, 220, 90), 0.12, spring(u))
        x = lerp(w * 1.15, w * 0.7, ease(u / 1.4)) if u > 0 else w * 1.3
        draw_person(p, x, h * 1.0, 0.9, HERO, m=mouth("protagonist", t), face="calm", wind=t)
        draw_person(p, w * 0.27, h * 1.08, 0.95, ME, face="shock" if t > M.TL["lines"]["p03"]["start"] + 0.5 else "normal",
                    blur="face")
        apron(p, w * 0.27, h * 1.08, 0.95)
        p.rect((0, h * 0.8, w * 0.55, h), (150, 95, 60), 5)
        speech_bubble(p, w * 0.62, h * 0.2, 420, "p03", t, (w * 0.68, h * 0.36))

    def alarm(p, w, h, t):
        p.rect((0, 0, w, h), (255, 225, 225))
        on = t > EV["plot"] and int(t * 6) % 2 == 0
        if t > EV["plot"]:
            focus_lines(p, w, h, w * 0.3, h * 0.55, 230, 81, 90, (220, 30, 30), 120 if on else 60)
        draw_chibi(p, w * 0.3, h * 0.96, 0.9, "whisper", mouth("narrator", t), sweat=True,
                   hand=(w * 0.3 + 60, h * 0.96 - 250))
        if t > EV["plot"]:
            g = spring(t - EV["plot"], 18, 6)
            cx, cy = w * 0.72, h * 0.4
            p.poly([(cx, cy - 130 * g), (cx + 130 * g, cy + 100 * g), (cx - 130 * g, cy + 100 * g)],
                   (255, 210, 40) if on else (255, 170, 30), 7)
            p.text((cx, cy + 20 * g), "!", 140 * g, INK)
            sfx_text(p.img, p.k, "PLOT DETECTED", w * 0.66, h * 0.82, 66, WHITE, -0.04, g, outline=(150, 10, 10),
                     outline2=(220, 30, 30))

    return [Panel(1150, counter), Panel(850, alarm)], [(0, 0), (M.TL["lines"]["p04"]["start"] - 0.2, 1)]


# ==========================================================================
# SCENE 3 — DING! System activated... for the protagonist.
# ==========================================================================
def scene3_panels():
    def ding(p, w, h, t):
        p.img.paste(bg_shop_inside(w, h), (0, 0))
        excited = EV["finally"] - 0.2 <= t < EV["glitch"]
        draw_person(p, w * 0.78, h * 1.0, 0.8, HERO, face="calm", wind=t)
        a = draw_person(p, w * 0.3, h * 1.02, 0.95, ME, m=mouth("narrator", t), face="shock" if t < EV["finally"] else "normal",
                        blur="face", hands=[(-210, -760), (210, -760)] if excited else None)
        apron(p, w * 0.3, h * 1.02, 0.95)
        if excited:
            sparkles(p, w, h, 51, t, (130, 200, 255), 16, 30)
        if t >= EV["ding"]:
            sc_ = spring(t - EV["ding"], 14, 6)
            gl = clamp(1 - abs(t - EV["glitch"] - 0.15) / 0.35) if t > EV["glitch"] - 0.2 else 0
            k = ease((t - EV["float"]) / 1.4) if t > EV["float"] else 0
            cx, cy = lerp(w * 0.42, w * 0.62, k), lerp(h * 0.25, h * 0.2, k)
            ww = lerp(760, 520, k)
            system_window(p, cx, cy, ww, 360, t, sc_, gl, "you?" if t < EV["glitch"] else "protagonist")
            if k > 0.98:                               # attached to him: a chain of light
                p.line([(cx + 120, cy + 180), (w * 0.78, h * 1.0 - 0.8 * 650)], (120, 200, 255, 200), 6)
            sfx_text(p.img, p.k, "DING!", w * 0.2, h * 0.08, 96, (120, 210, 255), -0.1, spring(t - EV["ding"]),
                     outline=(20, 40, 110))
            if EV["finally"] <= t < EV["glitch"]:
                sfx_text(p.img, p.k, "FINALLY!!", w * 0.3, h * 0.47, 80, (255, 230, 80), 0.06, spring(t - EV["finally"]))

    def gloom(p, w, h, t):
        p.rect((0, 0, w, h), (200, 205, 215))
        for i in range(40):                            # personal rain cloud
            x = (hash01(i, 1) * w * 0.5 + w * 0.08)
            y = (hash01(i, 2) * h + t * 600) % (h * 0.8) + h * 0.15
            p.line([(x, y), (x - 6, y + 40)], (120, 130, 160), 3)
        p.el(w * 0.33, h * 0.12, 220, 60, (110, 115, 130), 4)
        draw_chibi(p, w * 0.33, h * 0.96, 0.85, "deadpan", mouth("narrator", t))
        p.text((w * 0.75, h * 0.5), "(it was", 50, (90, 90, 110), kind="bold")
        p.text((w * 0.75, h * 0.58), "for him)", 50, (90, 90, 110), kind="bold")

    return [Panel(1150, ding), Panel(820, gloom)], [(0, 0), (EV["forhim"] - 0.35, 1)]


# ==========================================================================
# SCENE 4 — Door kicked in. Auras clash. My shop explodes. "MY NOODLES!"
# ==========================================================================
def scene4_panels():
    def kick(p, w, h, t):
        p.img.paste(bg_shop_inside(w, h), (0, 0))
        u = t - EV["kick"]
        if u >= 0:                                     # flying door
            dx, dy, r = -900 * u, -300 * u + 900 * u * u, -u * 4
            pts = M.rotp([(w * 0.72, h * 0.2), (w * 0.97, h * 0.2), (w * 0.97, h * 0.72), (w * 0.72, h * 0.72)], w * 0.85, h * 0.46, r)
            if u < 1.2:
                p.poly([(x + dx, y + dy) for x, y in pts], (120, 75, 45), 5)
            sfx_text(p.img, p.k, "CRASH", w * 0.5, h * 0.1, 120, (255, 140, 60), -0.1, spring(u))
            draw_person(p, w * 0.82, h * 1.0, 0.95, YM, m=mouth("young_master", t),
                        face="laugh" if t < EV["this"] else "smug", flip=-1,
                        hands=[(-110, -330), (60, -560)] if t < EV["this"] else [(-110, -330), (300, -540)])
        else:
            p.rect((w * 0.72, h * 0.2, w * 0.97, h * 0.72), (120, 75, 45), 5)
        draw_person(p, w * 0.32, h * 1.0, 0.85, HERO, face="calm", wind=t)
        draw_person(p, w * 0.08, h * 0.95, 0.55, ME, face="shock", blur="face")
        speech_bubble(p, w * 0.42, h * 0.15, 520, "p09", t, (w * 0.7, h * 0.3))

    def clash(p, w, h, t):
        p.rect((0, 0, w, h), (40, 25, 50))
        u = t - EV["clash"]
        focus_lines(p, w, h, w / 2, h * 0.5, 160, 91, 130, (255, 255, 255), 170)
        glow(p.img, p.k, w * 0.3, h * 0.5, 480, (255, 190, 60), 0.9)
        glow(p.img, p.k, w * 0.7, h * 0.5, 480, (170, 80, 255), 0.9)
        for i in range(8):                             # lightning between the auras
            y0 = h * 0.5 + (hash01(int(t * 12), i) - 0.5) * 300
            pts = [(w * 0.4, y0)] + [(w * (0.42 + j * 0.03), y0 + (hash01(int(t * 12), i, j) - 0.5) * 120) for j in range(6)]
            p.line(pts, (255, 255, 230, 220), 5)
        draw_person(p, w * 0.22, h * 1.05, 0.95, HERO, face="calm", wind=t, hands=[(-110, -330), (240, -520)])
        draw_person(p, w * 0.8, h * 1.05, 0.95, YM, face="smug", flip=-1, hands=[(-110, -330), (240, -520)])
        if t >= EV["boom"]:
            g = spring(t - EV["boom"], 20, 7)
            glow(p.img, p.k, w / 2, h / 2, 900 * g, (255, 200, 120), 1.0)
            for i in range(14):                        # shop debris
                a_ = i / 14 * 2 * math.pi
                d_ = (t - EV["boom"]) * 900
                x, y = w / 2 + math.cos(a_) * d_, h / 2 + math.sin(a_) * d_
                p.poly(M.rotp([(x - 30, y - 12), (x + 30, y - 12), (x + 30, y + 12), (x - 30, y + 12)], x, y, a_ + t * 6),
                       (150, 95, 60), 4)
            sfx_text(p.img, p.k, "BOOM", w / 2, h * 0.2, 170, (255, 120, 40), -0.1, g)
        elif u > 0:
            sfx_text(p.img, p.k, "ZZZT", w / 2, h * 0.15, 80, (255, 255, 200), 0.1, spring(u))

    def fly(p, w, h, t):
        p.vgrad((0, 0, w, h), (130, 190, 245), (220, 235, 250), 20)
        speed_lines(p, w, h, 101, t, (255, 255, 255), 40)
        u = t - EV["boom"] - 0.6
        x, y = lerp(w * 0.15, w * 0.6, clamp(u / 2.5)), h * 0.55 + math.sin(u * 2) * 40
        draw_chibi(p, x, y + 240, 0.75, "panic" if t >= EV["noodles"] - 0.2 else "shock", mouth("narrator", t),
                   hand=(x + 180, y - 30))
        bowl(p, x + 190, y - 50, 0.9, spill=clamp((t - EV["noodles"]) / 0.6))
        if t >= EV["noodles"]:
            sfx_text(p.img, p.k, "MY NOODLES!!", w * 0.5, h * 0.12, 104, (255, 230, 80), -0.06, spring(t - EV["noodles"], 20, 6))

    return [Panel(1150, kick), Panel(1000, clash), Panel(1000, fly)], [(0, 0), (EV["clash"] - 0.3, 1), (EV["boom"] + 0.6, 2)]


# ==========================================================================
# SCENE 5 — I land under "CHAPTER 3". He aims at me... the protagonist blocks.
# ==========================================================================
def scene5_panels():
    def landing(p, w, h, t):
        p.img.paste(M.bg_courtyard(w, h, "dawn"), (0, 0))
        p.el(w * 0.45, h * 0.93, 260, 50, (150, 140, 125), 5)
        draw_chibi(p, w * 0.45, h * 0.95, 0.85, "panic", mouth("narrator", t), sweat=True)
        if t >= EV["ch3"]:
            g = spring(t - EV["ch3"], 14, 6)
            yy = h * 0.2 + math.sin(t * 2) * 10
            glow(p.img, p.k, w * 0.6, yy, 360 * g, (200, 30, 30), 0.6)
            p.rrect((w * 0.6 - 300 * g, yy - 80 * g, w * 0.6 + 300 * g, yy + 80 * g), 20, (60, 10, 14, 230), 6, (230, 60, 60))
            if g > 0.5:
                p.text((w * 0.6, yy), "CHAPTER 3", 92, (255, 220, 210), 6, (120, 10, 10))

    def block(p, w, h, t):
        p.img.paste(M.bg_courtyard(w, h, "day"), (0, 0))
        u = t - EV["aim"]
        draw_person(p, w * 0.86, h * 1.0, 0.9, YM, face="smug", flip=-1, hands=[(-110, -330), (280, -520)],
                    aura=(160, 70, 220))
        if u > 0 and t < EV["block"]:
            k = clamp(u / (EV["block"] - EV["aim"]))
            bx = lerp(w * 0.68, w * 0.36, k)
            p.poly([(w * 0.68, h * 0.5), (bx, h * 0.46), (bx - 40, h * 0.52), (bx, h * 0.58), (w * 0.68, h * 0.55)],
                   (190, 110, 255, 210), 5, (90, 30, 140))
        hx = lerp(w * 1.25, w * 0.42, ease((t - (EV["block"] - 0.45)) / 0.4))
        if t >= EV["block"] - 0.45:
            draw_person(p, hx, h * 1.0, 0.9, HERO, m=mouth("protagonist", t), face="calm", wind=t,
                        hands=[(-110, -330), (250, -560)] if t >= EV["block"] else None)
        if t >= EV["block"]:
            g = spring(t - EV["block"], 20, 7)
            glow(p.img, p.k, w * 0.55, h * 0.5, 300 * g, (255, 220, 120), 0.9)
            p.el(w * 0.55, h * 0.5, 140 * g, 220 * g, (255, 230, 140, 90), 6, (255, 220, 100))
            sfx_text(p.img, p.k, "CLANG!", w * 0.62, h * 0.12, 110, (255, 230, 80), 0.08, g)
        draw_person(p, w * 0.14, h * 0.98, 0.6, ME, face="shock", blur="face")
        speech_bubble(p, w * 0.42, h * 0.16, 520, "p12", t, (w * 0.45, h * 0.32))
        if t >= EV["brother1"]:
            sfx_text(p.img, p.k, "BROTHER?!", w * 0.2, h * 0.5, 64, WHITE, -0.12, spring(t - EV["brother1"]),
                     outline=(40, 40, 60), outline2=(255, 120, 120))

    return [Panel(1000, landing), Panel(1150, block)], [(0, 0), (EV["aim"] - 0.4, 1)]


# ==========================================================================
# SCENE 6 — Freeze-frame: I survived... as the SIDEKICK. Sidekicks die in chapter fifty.
# ==========================================================================
def scene6_panels():
    def freeze(p, w, h, t):
        p.vgrad((0, 0, w, h), (230, 236, 245), (200, 210, 225), 10)
        focus_lines(p, w, h, w / 2, h * 0.5, 330, 111, 100, INK, 110)
        draw_person(p, w / 2, h * 2.05, 2.4, ME, m=mouth("narrator", t), face="shock" if t >= EV["brother2"] else "normal",
                    blur="face")
        if t >= EV["freeze"]:
            p.rect((0, 0, w, h), None, 16, WHITE)
            sfx_text(p.img, p.k, "* FREEZE FRAME *", w / 2, h * 0.08, 56, WHITE, 0, 1.0, outline=(30, 30, 40))
        if t >= EV["brother2"]:
            sfx_text(p.img, p.k, "?", w * 0.82, h * 0.3, 130, (90, 90, 110), 0.2, spring(t - EV["brother2"]))
        if t >= EV["sidekick"]:
            sfx_text(p.img, p.k, "SIDEKICK", w * 0.26, h * 0.62, 100, WHITE, -0.12, spring(t - EV["sidekick"], 18, 6),
                     outline=(110, 20, 20), outline2=(225, 50, 50))
        if t >= EV["fifty"]:
            g = spring(t - EV["fifty"])
            cx, cy = w * 0.78, h * 0.72
            p.rrect((cx - 160 * g, cy - 120 * g, cx + 160 * g, cy + 120 * g), 18, (250, 246, 236), 5)
            if g > 0.5:
                p.text((cx, cy - 70), "CH. 50", 50, (200, 30, 30))
                p.el(cx, cy + 20, 40, 36, WHITE, 5)
                p.rect((cx - 20, cy + 44, cx + 20, cy + 66), WHITE, 5)
                for ex in (-14, 14):
                    p.el(cx + ex, cy + 18, 9, 10, INK)

    def tbc(p, w, h, t):
        p.img.paste(M.bg_courtyard(w, h, "dawn"), (0, 0))
        glow(p.img, p.k, w / 2, h * 0.75, 600, (255, 190, 60), 0.35)
        draw_person(p, w * 0.7, h * 1.15, 1.0, HERO, back=True, wind=t)
        draw_person(p, w * 0.38, h * 1.4, 1.5, ME, face="shock")        # finally unblurred... and sweating
        sweat_drops(p, w * 0.38 + 30, h * 1.4 - 1.5 * 700, 1.5)
        u = t - EV["tbc"]
        sfx_text(p.img, p.k, "TO BE CONTINUED...", w / 2, h * 0.1, 92, WHITE, -0.04, spring(u), outline=(20, 20, 30), outline2=GOLD)
        sfx_text(p.img, p.k, "PART 3", w / 2, h * 0.24, 130, (255, 90, 90), -0.04, spring(u - 0.3), outline=(20, 20, 30),
                 outline2=WHITE)

    return [Panel(1150, freeze), Panel(1150, tbc)], [(0, 0), (EV["tbc"] - 0.4, 1)]


SCENES = {0: scene0_panels, 1: scene1_panels, 2: scene2_panels, 3: scene3_panels, 4: scene4_panels,
          5: scene5_panels, 6: scene6_panels}


# ==========================================================================
# Webtoon camera + compositing (same rules as Part 1)
# ==========================================================================
@functools.lru_cache(maxsize=8)
def layout(n):
    panels, cams = SCENES[n]()
    y = 0.0
    for pn in panels:
        pn.y = y
        y += pn.h + M.GAP
    return panels, cams


def camera_y(n, t):
    panels, cams = layout(n)
    sc = EV["scene"][n]

    def target(i):
        pn = panels[i]
        return pn.y + pn.h / 2 - M.FOCUS_Y if pn.h <= 1180 else pn.y - 60

    fast = n == 0
    y = target(cams[0][1]) - 1500 * (1 - ease((t - sc["start"]) / (0.3 if fast else 0.7)))
    for j in range(1, len(cams)):
        ct, idx = cams[j][0] + sc["start"] * (1 if n == 0 else 0), cams[j][1]
        if t >= ct:
            y = lerp(y, target(idx), ease((t - ct) / (0.35 if fast else 0.6)))
    y += 1500 * ease((t - (sc["end"] - 0.35)) / 0.35)
    return y


def overlay(img, t):
    p = M.P(img, M.SO)
    if t < EV["scene"][0]["end"]:                        # PREVIOUSLY... banner over the recap
        p.rect((60, 150, 1020, 300), (24, 22, 34, 235), 4, (235, 225, 200))
        p.text((540, 226), "PREVIOUSLY...", 74, GOLD, kind="black")
    elif t < EV["scene"][1]["start"] + 3.5:              # Part 2 title
        a = clamp(min((t - EV["scene"][1]["start"]) / 0.3, (EV["scene"][1]["start"] + 3.5 - t) / 0.4))
        p.rect((60, 150, 1020, 420), (24, 22, 34, int(235 * a)), 4, (235, 225, 200, int(255 * a)))
        p.text((540, 225), "I Got Transported Into a Manhua...", 50, (255, 248, 230, int(255 * a)), kind="bold")
        p.text((540, 330), "PART 2", 80, GOLD + (int(255 * a),), kind="black")


def render_frame(i):
    t = i / FPS
    n = next((s["scene"] for s in M.TL["scenes"] if s["start"] <= t < s["end"]), 6)
    panels, _ = layout(n)
    cam = camera_y(n, t)
    frame = Image.new("RGB", (M.OUT_W * SS, M.OUT_H * SS), PAPER)
    for pn in panels:
        sy = pn.y - cam
        if sy > BASE_H or sy + pn.h < 0:
            continue
        pim = Image.new("RGB", (int(pn.w * M.SD), int(pn.h * M.SD)), pn.bg)
        pp = M.P(pim, M.SD)
        pn.draw(pp, pn.w, pn.h, t)
        for x0, y0, x1, y1, r in pp.blur:
            box = tuple(int(v * M.SD) for v in (x0, y0, x1, y1))
            box = (max(0, box[0]), max(0, box[1]), min(pim.width, box[2]), min(pim.height, box[3]))
            if box[2] > box[0] and box[3] > box[1]:
                pim.paste(pim.crop(box).filter(ImageFilter.GaussianBlur(r * M.SD)), box[:2])
        frame.paste(pim, (int(pn.x * M.SD), int(sy * M.SD)))
        M.P(frame, M.SD).rect((pn.x, sy, pn.x + pn.w, sy + pn.h), None, 8)
    frame = frame.reduce(SS)
    for key, amp in (("kick", 22), ("boom", 36), ("noodles", 20), ("block", 26), ("ding", 8)):
        u = t - EV[key]
        if 0 <= u < 0.3:
            d = amp * (1 - u / 0.3) * M.SO
            frame = ImageChops.offset(frame, int((hash01(i, 1) - 0.5) * 2 * d), int((hash01(i, 2) - 0.5) * 2 * d))
    for key in ("ding", "boom", "block", "freeze"):
        u = t - EV[key]
        if 0 <= u < 0.15:
            frame = Image.blend(frame, Image.new("RGB", frame.size, WHITE), 0.6 * (1 - u / 0.15))
    overlay(frame, t)
    M.caption(frame, t)
    return frame.tobytes()


def _init(w, h, tl, ev):
    global EV
    EV = ev
    M._init(w, h, tl, ev)


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(M.TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-shortest", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(workers, initializer=_init, initargs=(w, h, M.TL, EV)) as pool:
        for k, fr in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(fr)
            if k % 300 == 0:
                print(f"  {os.path.basename(out)} {k}/{n}", flush=True)
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg failed")
    print("Wrote", out)


def ensure_recap_frames():
    """Grab real panels from Part 1 for the PREVIOUSLY... recap (cached in .cache/)."""
    os.makedirs(os.path.join(HERE, ".cache"), exist_ok=True)
    for ts in ("3.0", "12.2", "25.0", "31.0", "47.6", "61.2", "67.8", "74.5"):
        out = os.path.join(HERE, ".cache", f"recap_{ts}.png")
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ts, "-i", os.path.join(HERE, "manhua_extra.mp4"),
                            "-frames:v", "1", out], check=True)


def main():
    global EV
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage, failed = A2.generate_all()             # 1) audio first (cached)
    tl = A2.build_timeline()                      # 2) timeline from the real clip lengths
    A2.save_timings(tl)
    M.TL = tl
    EV = compute_events()                         # 3) big moments pinned to words
    wav = os.path.join(HERE, "manhua_extra_part2_mix.wav")
    A2.build_mix(tl, EV, failed, wav)
    ensure_recap_frames()
    for s in tl["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<30} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (part 2):", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "manhua_extra_part2_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "manhua_extra_part2.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
