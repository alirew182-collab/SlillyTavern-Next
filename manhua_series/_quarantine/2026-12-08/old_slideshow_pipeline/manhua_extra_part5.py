#!/usr/bin/env python3
"""
PART 5 — THE FINALE of "I Got Transported Into a Manhua... But I'm Not the Main Character"  (~86 s)

Continuity: same characters / panels / fonts / caption + bubble look (helpers imported from Parts 1-4),
same voice IDs from voices.json (no new voices). VOICE FIRST: part5_audio.py builds the timeline from
the real clip lengths and word timings (timings_part5.json); this file draws around it.

Quality rules: text measured + wrapped (bubbles/captions/credits grow or shrink to fit), SFX lettering
avoids dialogue and other SFX, crossfades between scenes, --sheet exports a 2-second contact sheet.

Usage:
  export ELEVENLABS_API_KEY=...       # read from the environment only, never printed
  python3 manhua_extra_part5.py --sheet
  python3 manhua_extra_part5.py       # audio (cached) -> 720p preview -> 1080x1920 final
"""
import argparse
import functools
import math
import os
import subprocess
import sys
from multiprocessing import Pool

from PIL import Image, ImageChops, ImageDraw

import manhua_extra as M
import manhua_extra_part2 as Q
import manhua_extra_part3 as R
import manhua_extra_part4 as F
import part5_audio as A5
from manhua_extra import (GOLD, HERO, INK, ME, PAPER, WHITE, YM, Panel, bez, clamp, draw_person, ease, ell, focus_lines,
                          glow, hash01, lerp, sparkles, speed_lines, spring)
from manhua_extra_part3 import bubble, caption, chibi_me, draw_maid, draw_spirit, me_full, rock, sfx, system_window

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SS, BASE_W, BASE_H = 30, 2, 1080, 1920
EV = None
PINK = (255, 150, 175)


def mouth(spk, t):
    return M.mouth(spk, t)


def W(lid, word, nth=1):
    hits = [w for w in M.TL["lines"][lid]["words"] if w["word"].lower().strip(".,?!…:'").startswith(word.lower())]
    return hits[nth - 1]["start"]


def compute_events():
    L = M.TL["lines"]
    sc = {s["scene"]: s for s in M.TL["scenes"]}
    end = lambda k: L[k]["start"] + L[k]["duration"]  # noqa: E731
    ev = {"scene": sc, "shell": sc[1]["start"] + 0.5, "eraser": sc[1]["start"] + 1.6, "one": W("s03", "One"),
          "ding1": W("s04", "Ding"), "hero": W("s05", "hero"), "girl": L["s06"]["start"] - 0.6,
          "forever": W("s06", "Forever"), "no": W("s07", "No"),
          "erase": sc[3]["start"] + 0.5, "write": sc[3]["start"] + 2.0, "there": W("s08", "There"),
          "snap": sc[4]["start"] + 0.2, "onion": W("s09", "green"), "go": W("s10", "Go"),
          "stoptype": sc[5]["start"] + 1.1, "like": W("s11", "like"), "keep": W("s11", "Keeping"),
          "ding2": W("s14", "Ding"), "nah": W("s15", "Nah"), "credits": sc[7]["start"]}
    ev["splash"] = ev["snap"] + 0.6
    ev["strike"] = end("s09") + 0.8
    ev["close"] = end("s14") + 0.45
    ev["theend"] = end("s15") + 0.4
    ev["post"] = L["s16"]["start"] - 0.8
    return ev


# ==========================================================================
# Props
# ==========================================================================
def eraser_gem(p, x, y, s, t, k=1.0):
    """The author's eraser: small pink eraser glowing like a gem."""
    glow(p.img, p.k, x, y, 260 * s * k, (255, 170, 200), 0.9 * k)
    pts = M.rotp([(x - 70 * s, y - 34 * s), (x + 70 * s, y - 34 * s), (x + 70 * s, y + 34 * s), (x - 70 * s, y + 34 * s)], x, y,
                 0.15 * math.sin(t * 1.5))
    p.poly(pts, PINK, 5 * s)
    p.poly(M.rotp([(x - 60 * s, y - 26 * s), (x + 10 * s, y - 26 * s), (x - 5 * s, y - 10 * s), (x - 60 * s, y - 10 * s)], x, y,
                  0.15 * math.sin(t * 1.5)), (255, 210, 225))
    for i in range(4):
        a = t * 2 + i * math.pi / 2
        sx, sy = x + math.cos(a) * 110 * s, y + math.sin(a) * 70 * s
        p.poly(M.star(sx, sy, 16 * s, 4 * s, 4, 0), WHITE)


def noodle_bowl_big(p, x, y, s, t, steam=True):
    Q.bowl(p, x, y, s)
    if steam:
        for i in range(3):
            p.line(bez((x - 40 * s + i * 40 * s, y - 40 * s), (x - 20 * s + i * 40 * s + math.sin(t * 2 + i) * 20 * s, y - 120 * s),
                       (x - 40 * s + i * 40 * s, y - 200 * s)), (255, 255, 255, 150), 7 * s)


def rewritten_page(p, cx, cy, w, h, t, write_k, glow_k):
    """The page after my one line: 'dies heroically' erased, my messy handwriting written in."""
    F.sketch_page(p, cx, cy, w, h, 0.0, lines=0, glow_k=glow_k)
    p.text((cx, cy - h / 2 + 70), "CHAPTER 50 (DRAFT):", 46, (70, 70, 80), kind="serif")
    line = "The sidekick retires and opens a noodle shop."
    words = line.split()
    shown = words[:max(0, int(round(len(words) * write_k)))]
    size = 50
    f = M.font(size * p.k, "bold")
    lines, cur = [], ""
    for wd in shown:                                             # measure + wrap the handwriting
        test = (cur + " " + wd).strip()
        if f.getlength(test) / p.k > w - 100:
            lines.append(cur)
            cur = wd
        else:
            cur = test
    if cur:
        lines.append(cur)
    for i, ln in enumerate(lines):
        x0 = cx - (w - 100) / 2
        for j, ch_word in enumerate(ln.split()):
            pass
        p.text((cx + math.sin(i * 1.7) * 6, cy - 40 + i * 70), ln, size, (40, 30, 90), kind="bold")
    if glow_k > 0.6:
        p.text((cx, cy + h / 2 - 60), "Hero cries. Power-up.", 36, (180, 180, 185), kind="serif")
        p.line([(cx - 190, cy + h / 2 - 60), (cx + 190, cy + h / 2 - 60)], (180, 180, 185), 4)


@functools.lru_cache(maxsize=4)
def bg_sunset(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), PAPER)
    p = M.P(img, M.SD)
    p.vgrad((0, 0, w, h * 0.68), (255, 170, 110), (255, 225, 170), 30)
    glow(img, M.SD, w * 0.75, h * 0.4, 360, (255, 160, 60), 0.7)
    p.poly([(-50, h * 0.62), (w * 0.2, h * 0.3), (w * 0.42, h * 0.14), (w * 0.62, h * 0.3), (w * 0.85, h * 0.22),
            (w + 50, h * 0.5), (w + 50, h * 0.62)], (190, 140, 140), 4)
    M.roof(p, w * 0.33, w * 0.52, h * 0.17, 40, (110, 70, 80))
    p.rect((0, h * 0.62, w, h), (200, 160, 120))
    return img


def warm(p, k=0.25):
    """Golden-hour wash over a panel."""
    p.rect((0, 0, 4000, 4000), (255, 170, 80, int(255 * k * 0.35)))


# ==========================================================================
# SCENE 0 — PREVIOUSLY... (real panels from Part 4)
# ==========================================================================
RECAP_TIMES = ("12.0", "31.0", "61.0", "70.5")


def scene0_panels():
    files = [os.path.join(HERE, ".cache", f"p4recap5_{ts}.png") for ts in RECAP_TIMES]

    def mk(path):
        def draw(p, w, h, t):
            p.img.paste(Q.recap_img(path, w, h), (0, 0))
        return draw
    dur = EV["scene"][0]["end"] - EV["scene"][0]["start"] - 0.3
    return [Panel(1000, mk(f)) for f in files], [(i * dur / len(files), i) for i in range(len(files))]


# ==========================================================================
# SCENE 1 — Inside the white light, slow motion: the shell falls away... the author's eraser.
# ==========================================================================
def scene1_panels():
    def light(p, w, h, t):
        p.rect((0, 0, w, h), (255, 255, 255))
        glow(p.img, p.k, w / 2, h * 0.5, 700, (255, 240, 220), 0.6)
        for i in range(40):                                      # slow glowing particles
            x = (hash01(i, 1) * w + t * 12 * (hash01(i, 2) - 0.5)) % w
            y = (hash01(i, 3) * h - t * 25 * hash01(i, 4)) % h
            p.el(x, y, 6, 6, (255, 200, 120, 160))
        F.crumbs(p, w, h, t * 0.3, 21, 14)
        draw_spirit(p, w * 0.82, h * 0.7, 0.42, t, mouth("ancient_spirit", t))
        u = clamp((t - EV["shell"]) / 2.5)                       # rock shell halves drift apart
        cx, cy = w * 0.45, h * 0.5
        for side in (-1, 1):
            ox = side * 160 * ease(u)
            p.poly(M.rotp([(cx + ox - side * 0, cy - 90), (cx + ox + side * 100, cy - 70), (cx + ox + side * 110, cy + 60),
                           (cx + ox, cy + 90)], cx + ox, cy, side * 0.6 * u), (150, 150, 150), 5)
        if t >= EV["eraser"]:
            eraser_gem(p, cx, cy, 1.0, t, ease((t - EV["eraser"]) / 0.8))
            sfx(p, w, h, "slow motion...", w * 0.3, h * 0.92, 44, (200, 190, 170), 0.0, 1.0, outline=(90, 80, 70))
        bubble(p, w, h, "s02", t, anchor=(w * 0.8, h * 0.45), pref=(w * 0.55, h * 0.15), maxw=600)

    def oneline(p, w, h, t):
        p.rect((0, 0, w, h), (255, 240, 245))
        chibi_me(p, w * 0.32, h * 0.96, 0.85, "whisper", mouth("narrator", t))
        eraser_gem(p, w * 0.72, h * 0.5, 0.8, t)
        if t >= EV["one"]:
            sfx(p, w, h, "ONE LINE", w * 0.7, h * 0.18, 76, WHITE, -0.05, spring(t - EV["one"]), outline=(140, 40, 80), outline2=PINK)

    return [Panel(1150, light), Panel(850, oneline)], [(0, 0), (M.TL["lines"]["s03"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 2 — The page with my death. DING! "be the main character"? ... "No. I really don't."
# ==========================================================================
def scene2_panels():
    def tempt(p, w, h, t):
        p.img.paste(F.bg_sky(w, h), (0, 0))
        F.crumbs(p, w, h, t, 23)
        F.draw_draft_page(p, w * 0.5, h * 0.24, 820, 420, t, glow_k=0.5, highlight=True)
        a = me_full(p, w * 0.3, h * 1.05, 0.9, m=mouth("narrator", t), face="smug" if t >= EV["hero"] else "shock",
                    hands=[(-110, -330), (40, -560)])
        eraser_gem(p, a["hand_r"][0], a["hand_r"][1] - 30, 0.45, t)
        if t >= EV["hero"]:
            sparkles(p, w, h, 61, t, (255, 220, 100), 14, 26)
        if t >= EV["ding1"]:
            system_window(p, w * 0.6, h * 0.62, 640, 330, t, "s04", spring(t - EV["ding1"], 14, 6), host="you?")
            sfx(p, w, h, "DING!", w * 0.84, h * 0.46, 90, (120, 210, 255), -0.1, spring(t - EV["ding1"]), outline=(20, 40, 110))

    def choice(p, w, h, t):
        p.img.paste(F.bg_sky(w, h), (0, 0))
        k = ease((t - EV["girl"]) / 0.7)
        draw_maid(p, lerp(w * 1.2, w * 0.72, k), h * 1.05, 0.85, m=mouth("stranger_girl", t), face="calm", flip=-1)
        a = me_full(p, w * 0.28, h * 1.05, 0.85, m=mouth("narrator", t), face="sleepy" if t >= EV["no"] else "shock",
                    hands=[(-110, -330), (40, -560)])
        eraser_gem(p, a["hand_r"][0], a["hand_r"][1] - 30, 0.4, t)
        if t < EV["girl"] + 0.8 and t >= EV["girl"]:
            sfx(p, w, h, "HUFF HUFF", w * 0.8, h * 0.42, 52, (150, 150, 160), 0.1, 1.0, outline=(40, 40, 50))
        bubble(p, w, h, "s06", t, anchor=(w * 0.72, h * 0.36), pref=(w * 0.55, h * 0.13), maxw=620)
        if t >= EV["forever"]:
            sfx(p, w, h, "FOREVER.", w * 0.25, h * 0.4, 60, WHITE, -0.08, spring(t - EV["forever"]), outline=(110, 20, 20),
                outline2=(225, 50, 50))

    return [Panel(1150, tempt), Panel(1150, choice)], [(0, 0), (EV["girl"] - 0.1, 1)]


# ==========================================================================
# SCENE 3 — I erase "dies heroically" and write my one line. Golden ink.
# ==========================================================================
def scene3_panels():
    def edit(p, w, h, t):
        p.img.paste(F.bg_sky(w, h), (0, 0))
        F.crumbs(p, w, h, t, 29, 30)
        ek = clamp((t - EV["erase"]) / 1.3)
        wk = clamp((t - EV["write"]) / 1.4)
        gk = clamp((t - EV["there"]) / 0.6) if t >= EV["there"] else 0.0
        me_full(p, w * 0.3, h * 1.06, 0.8, face="determined", hands=[(-110, -330), (140, -620)])
        draw_maid(p, w * 0.8, h * 1.06, 0.7, face="calm", flip=-1)
        if t < EV["write"]:
            F.draw_draft_page(p, w * 0.5, h * 0.36, 860, 520, t, glow_k=0.4, strike=0.0, highlight=True)
            if ek > 0:                                          # rubbed-out area
                p.rrect((w * 0.5 - 360 * ek, h * 0.36 - 120, w * 0.5 + 360 * ek, h * 0.36 - 40), 20, (252, 252, 250))
        else:
            rewritten_page(p, w * 0.5, h * 0.36, 860, 520, t, wk, 0.4 + 0.6 * gk)
        if gk > 0:
            glow(p.img, p.k, w * 0.5, h * 0.36, 600, (255, 210, 90), 0.8 * gk)
        hx = w * 0.5 + (math.sin(t * 22) * 220 if t < EV["write"] else -330 + 660 * wk)
        hy = h * 0.36 - 80 + (0 if t < EV["write"] else 40 * math.sin(t * 9))
        if t >= EV["write"] + 1.4:                              # line finished: the hand moves off the text
            hy += 420 * ease((t - EV["write"] - 1.4) / 0.4)
        p.poly([(hx - 30, hy + 20), (hx + 30, hy + 20), (hx + 46, hy + 140), (hx - 46, hy + 140)], ME["robe"], 4)   # sleeve stub
        p.el(hx, hy + 14, 22, 22, M.SKIN, 4)
        a = {"hand_r": (hx, hy)}
        if t < EV["write"]:
            eraser_gem(p, a["hand_r"][0], a["hand_r"][1], 0.4, t, 0.6)
            if ek > 0:
                sfx(p, w, h, "SCRUB SCRUB", w * 0.75, h * 0.72, 56, (200, 120, 150), 0.08, spring(t - EV["erase"]), outline=(80, 30, 50))
        else:
            p.line([(a["hand_r"][0], a["hand_r"][1]), (a["hand_r"][0] + 30, a["hand_r"][1] - 90)], (60, 50, 120), 10)
            sfx(p, w, h, "SCRIBBLE", w * 0.75, h * 0.72, 60, (90, 80, 160), -0.06, spring(t - EV["write"]), outline=(30, 20, 70))
        if t >= EV["there"]:
            sfx(p, w, h, "MY ONE LINE", w * 0.5, h * 0.06, 76, (255, 220, 90), -0.04, spring(t - EV["there"]), outline=(90, 60, 10))

    return [Panel(1150, edit)], [(0, 0)]


# ==========================================================================
# SCENE 4 — The world snaps back. SPLASH: a bowl of noodles. "Is that green onion?" One cool strike.
# ==========================================================================
def scene4_panels():
    def splash(p, w, h, t):
        p.img.paste(F.bg_battlefield(w, h), (0, 0))
        hit = t >= EV["splash"]
        a = draw_person(p, w * 0.82, h * 1.0, 0.85, YM, m=mouth("young_master", t), face="shock" if hit else "laugh", flip=-1,
                        hands=[(-110, -330), (280, -560)])
        if hit:                                                    # noodles on his face
            hx, hy = a["head"]
            for i in range(7):
                p.line(bez((hx - 45 + i * 15, hy + 10), (hx - 35 + i * 15, hy + 50), (hx - 50 + i * 16, hy + 100 + (i % 3) * 20)),
                       (250, 225, 150), 6)
            p.el(hx + 18, hy + 20, 9, 5, (90, 180, 80))
            p.el(hx - 22, hy + 45, 8, 5, (90, 180, 80))
        u = clamp((t - EV["snap"]) / 0.6)
        if not hit:
            F.beam(p, w * 0.82 - 0.85 * 280, h * 1.0 - 0.85 * 560, lerp(w * 0.55, w * 0.33, u), h * 0.5)
        me_full(p, w * 0.14, h * 1.0, 0.75, face="shock", sweat=True)
        bx, by = w * 0.32, h * 0.5
        if t >= EV["snap"] + 0.3:
            noodle_bowl_big(p, bx, by, 1.3, t, steam=not hit)
        if hit:
            for i in range(12):
                a_ = i / 12 * 2 * math.pi
                d_ = (t - EV["splash"]) * 500
                p.el(bx + math.cos(a_) * d_, by + math.sin(a_) * d_ * 0.6, 12, 8, (240, 200, 120))
            sfx(p, w, h, "SPLASH!", w * 0.5, h * 0.12, 120, (255, 220, 120), -0.08, spring(t - EV["splash"], 20, 7), outline=(110, 60, 10))
        bubble(p, w, h, "s09", t, anchor=(w * 0.8, h * 0.4), pref=(w * 0.6, h * 0.28), maxw=520)

    def strike(p, w, h, t):
        p.vgrad((0, 0, w, h), (255, 240, 200), (255, 215, 150), 10)
        u = t - EV["strike"]
        focus_lines(p, w, h, w * 0.5, h * 0.45, 260, 211, 110, INK, 140)
        k = clamp(u / 1.2)
        draw_person(p, lerp(w * 0.2, w * 0.55, ease(k)), h * 1.02 - math.sin(k * math.pi) * 200, 0.85, HERO,
                    m=mouth("protagonist", t), face="calm", tilt=-0.2 * (1 - k), hands=[(-110, -330), (260, -640)], wind=t * 0.3)
        if u > 0.5:
            p.line(bez((w * 0.2, h * 0.6), (w * 0.55, h * 0.1), (w * 0.95, h * 0.5)), (255, 255, 255, 220), 16)
            draw_person(p, w * 0.86, h * 1.02, 0.6, YM, face="shock", flip=-1, tilt=0.9 * clamp((u - 0.6) / 0.5))
            sfx(p, w, h, "SHING", w * 0.8, h * 0.12, 100, (255, 240, 180), -0.08, spring(u - 0.5), outline=(90, 60, 10))
        if u > 0:
            sfx(p, w, h, "slow-mo", w * 0.15, h * 0.08, 44, (150, 120, 80), 0.0, 1.0, outline=(250, 250, 250), outline2=(150, 120, 80))
        bubble(p, w, h, "s10", t, anchor=(w * 0.55, h * 0.42), pref=(w * 0.45, h * 0.24), maxw=560)

    return [Panel(1150, splash), Panel(1150, strike)], [(0, 0), (EV["strike"] - 0.3, 1)]


# ==========================================================================
# SCENE 5 — The author's shadow hand stops typing. "...I kind of like it. Keeping it."
# ==========================================================================
def scene5_panels():
    def author(p, w, h, t):
        p.img.paste(F.bg_sky(w, h), (0, 0))
        for i in range(4):
            F.sketch_page(p, w * (0.15 + 0.25 * i), h * 0.7 + math.sin(t + i) * 8, 200, 260, 0.1 * (i - 1.5), 5)
        typing = t < EV["stoptype"]
        hy = h * 0.32 + (math.sin(t * 30) * 8 if typing else 0)
        F.shadow_hand(p, w * 0.33, hy, 1.0)
        F.coffee_cup(p, w * 0.78, h * 0.4, 0.9, t)
        if typing:
            sfx(p, w, h, "TAP TAP", w * 0.8, h * 0.6, 60, (60, 60, 70), 0.1, 1.0, outline=(250, 250, 250), outline2=(60, 60, 70))
        elif t < EV["like"]:
            sfx(p, w, h, "...", w * 0.6, h * 0.62, 90, (90, 90, 100), 0.0, spring(t - EV["stoptype"]), outline=(250, 250, 250))
        if t >= EV["keep"]:                                     # a shadow thumbs-up
            g = spring(t - EV["keep"], 14, 6)
            c = (30, 30, 40, 160)
            p.rrect((w * 0.62, h * 0.58 - 60 * g, w * 0.82, h * 0.58 + 90), 40, c)
            p.rrect((w * 0.68, h * 0.58 - 230 * g, w * 0.76, h * 0.58 - 40 * g), 30, c)
            sfx(p, w, h, "KEEPING IT", w * 0.5, h * 0.92, 64, (255, 220, 90), -0.04, g, outline=(90, 60, 10))
        bubble(p, w, h, "s11", t, anchor=(w * 0.4, h * 0.12), pref=(w * 0.5, h * 0.06 + 120), maxw=720)

    return [Panel(1150, author)], [(0, 0)]


# ==========================================================================
# SCENE 6 — Some time later: NOODLES #47 & MOP at sunset. "Ding! Host: you." "Nah. I'm good." THE END
# ==========================================================================
def scene6_panels():
    def shop(p, w, h, t):
        p.img.paste(bg_sunset(w, h), (0, 0))
        M.roof(p, w * 0.06, w * 0.94, h * 0.42, 70, (150, 60, 40))
        p.rect((w * 0.25, h * 0.44, w * 0.75, h * 0.52), (250, 235, 200), 4)
        f = M.font(46 * p.k, "black")
        size = 46
        while M.font(size * p.k, "black").getlength("NOODLES #47 & MOP") / p.k > w * 0.48:
            size -= 2
        p.text((w * 0.5, h * 0.48), "NOODLES #47 & MOP", size, (170, 40, 30))
        a = me_full(p, w * 0.42, h * 0.97, 0.72, m=mouth("narrator", t), face="laugh" if mouth("narrator", t) > 0.2 else "normal",
                    hands=[(-110, -330), (130, -420)])
        draw_maid(p, w * 0.15, h * 1.0, 0.68, face="sleepy", hands=[(-110, -330), (60 + math.sin(t * 3) * 30, -360)])
        p.rect((w * 0.3, h * 0.8, w * 0.98, h * 0.98), (150, 95, 60), 5)                       # counter
        draw_person(p, w * 0.82, h * 1.12, 0.75, HERO, m=mouth("protagonist", t), face="calm")   # regular customer
        p.rect((w * 0.3, h * 0.9, w * 0.98, h * 1.0), (130, 80, 50), 5)
        noodle_bowl_big(p, w * 0.72, h * 0.8, 0.8, t)
        noodle_bowl_big(p, w * 0.5, h * 0.8, 0.7, t + 1)
        warm(p, 0.4)
        bubble(p, w, h, "s12", t, anchor=(w * 0.82, h * 0.5), pref=(w * 0.72, h * 0.2), maxw=480)

    def nah(p, w, h, t):
        p.img.paste(bg_sunset(w, h), (0, 0))
        warm(p, 0.4)
        a = me_full(p, w * 0.32, h * 1.08, 1.0, m=mouth("narrator", t), face="calm" if t >= EV["nah"] - 0.4 else "shock",
                    hands=[(-110, -330), (120, -640)] if EV["close"] - 0.3 <= t < EV["close"] + 0.4 else None)
        if t >= EV["ding2"]:
            close_k = ease((t - EV["close"]) / 0.35) if t >= EV["close"] else 0.0
            sc_ = spring(t - EV["ding2"], 14, 6) * (1 - close_k)
            system_window(p, w * 0.62, h * 0.3, 620, 320, t, "s14", sc_, host="you")
            if t < EV["close"]:
                sfx(p, w, h, "DING!", w * 0.84, h * 0.08, 80, (120, 210, 255), -0.1, spring(t - EV["ding2"]), outline=(20, 40, 110))
            elif close_k < 1:
                sfx(p, w, h, "tap.", w * 0.5, h * 0.48, 56, (120, 120, 130), 0.0, 1.0, outline=(250, 250, 250))
        if t >= EV["nah"]:
            sparkles(p, w, h, 71, t, (255, 230, 150), 10, 22)

    def the_end(p, w, h, t):
        p.img.paste(bg_sunset(w, h), (0, 0))
        M.roof(p, w * 0.15, w * 0.85, h * 0.5, 60, (150, 60, 40))
        p.rect((w * 0.18, h * 0.5, w * 0.82, h * 0.82), (170, 70, 45), 5)
        p.rect((w * 0.3, h * 0.53, w * 0.7, h * 0.6), (250, 235, 200), 4)
        p.text((w * 0.5, h * 0.565), "NOODLES #47 & MOP", 34, (170, 40, 30))
        for i in range(4):
            p.line(bez((w * 0.4 + i * 40, h * 0.5), (w * 0.38 + i * 40 + math.sin(t * 1.5 + i) * 20, h * 0.42),
                       (w * 0.4 + i * 40, h * 0.34)), (255, 255, 255, 120), 6)
        warm(p, 0.5)
        u = t - EV["theend"]
        sfx(p, w, h, "THE END", w / 2, h * 0.16, 150, WHITE, -0.03, spring(u, 10, 5), outline=(90, 40, 20), outline2=GOLD)

    return ([Panel(1150, shop), Panel(1150, nah), Panel(1150, the_end)],
            [(0, 0), (M.TL["lines"]["s14"]["start"] - 0.4, 1), (EV["theend"] - 0.2, 2)])


# ==========================================================================
# SCENE 7 — Credits (manhua style) + post-credits: the Young Master washing dishes
# ==========================================================================
CREDITS = [("Disciple #47", "Main character of his own life"), ("The Maid", "Survived the sequel"),
           ("The Hero", "Still a regular customer"), ("The Young Master", "?")]


def scene7_panels():
    def credits(p, w, h, t):
        p.vgrad((0, 0, w, h), (30, 22, 30), (60, 36, 40), 10)
        u = t - EV["credits"]
        p.text((w / 2, h * 0.1), "CAST", 60, GOLD)
        y0 = lerp(h * 1.05, h * 0.24, ease(u / 3.0))
        for i, (who, what) in enumerate(CREDITS):          # measure each line; shrink until it fits
            y = y0 + i * 190
            for size in range(46, 18, -2):
                fw = M.font(size * p.k, "bold").getlength(who) / p.k
                fd = M.font(size * p.k, "bold").getlength(what) / p.k
                if fw + fd + 120 <= w - 80:
                    break
            p.text((60, y), who, size, (255, 240, 220), anchor="lm", kind="bold")
            p.text((w - 60, y), what, size, (255, 210, 120), anchor="rm", kind="bold")
            x0, x1 = 60 + fw + 20, w - 60 - fd - 20
            dots = max(3, int((x1 - x0) / 18))
            for d in range(dots):
                p.el(x0 + d * (x1 - x0) / max(1, dots - 1), y + size * 0.25, 3, 3, (200, 180, 160))

    def post(p, w, h, t):
        p.img.paste(Q.bg_shop_inside(w, h), (0, 0))
        p.rect((w * 0.08, h * 0.72, w * 0.92, h * 0.8), (170, 175, 185), 5)                     # sink
        a = draw_person(p, w * 0.5, h * 1.05, 0.95, YM, m=mouth("young_master", t), face="sleepy",
                        hands=[(-160, -380 + math.sin(t * 6) * 20), (160, -380 - math.sin(t * 6) * 20)])
        Q.apron(p, w * 0.5, h * 1.05, 0.95)
        for i in range(5):
            p.el(w * 0.3 + i * 30, h * 0.7 - (i % 2) * 10, 40, 14, (250, 250, 250), 3)          # dishes
        for i in range(6):
            p.el(w * 0.5 + math.sin(t * 2 + i) * 150, h * 0.66 - ((t * 60 + i * 40) % 200), 10, 10, (220, 240, 255, 180), 2)
        sfx(p, w, h, "POST-CREDITS", w * 0.5, h * 0.05, 44, (230, 220, 200), 0.0, 1.0, outline=(40, 30, 30))
        bubble(p, w, h, "s16", t, anchor=(w * 0.5, h * 0.36), pref=(w * 0.5, h * 0.18), maxw=560)

    return [Panel(1150, credits), Panel(1150, post)], [(0, 0), (EV["post"], 1, "cut")]


SCENES = {0: scene0_panels, 1: scene1_panels, 2: scene2_panels, 3: scene3_panels, 4: scene4_panels,
          5: scene5_panels, 6: scene6_panels, 7: scene7_panels}


# ==========================================================================
# Camera + compositing (same rules as Parts 3-4)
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
        return panels[i].y + panels[i].h - 1250

    y = target(cams[0][1])
    if n == 6:                                              # slow, gentle drift in the ending
        y += 30 * math.sin((t - sc["start"]) * 0.4)
    for j in range(1, len(cams)):
        ct = cams[j][0] + (sc["start"] if n == 0 else 0)
        if t >= ct:
            cut = len(cams[j]) > 2 and cams[j][2] == "cut"
            dur = 0.35 if n == 0 else (1.2 if n == 6 else 0.6)
            y = lerp(y, target(cams[j][1]), 1.0 if cut else ease((t - ct) / dur))
    return y


def render_scene(n, t):
    panels, _ = layout(n)
    cam = camera_y(n, t)
    frame = Image.new("RGB", (M.OUT_W * SS, M.OUT_H * SS), PAPER)
    for pn in panels:
        sy = pn.y - cam
        if sy > BASE_H or sy + pn.h < 0:
            continue
        pim = Image.new("RGB", (int(pn.w * M.SD), int(pn.h * M.SD)), pn.bg)
        pp = M.P(pim, M.SD)
        pp.occupied = []
        pn.draw(pp, pn.w, pn.h, t)
        frame.paste(pim, (int(pn.x * M.SD), int(sy * M.SD)))
        M.P(frame, M.SD).rect((pn.x, sy, pn.x + pn.w, sy + pn.h), None, 8)
    return frame.reduce(SS)


def overlay(img, t):
    p = M.P(img, M.SO)
    if t < EV["scene"][0]["end"]:
        p.rect((60, 150, 1020, 300), (24, 22, 34, 235), 4, (235, 225, 200))
        p.text((540, 226), "PREVIOUSLY...", 74, GOLD, kind="black")
    elif t < EV["scene"][1]["start"] + 3.0:
        a = clamp(min((t - EV["scene"][1]["start"]) / 0.3, (EV["scene"][1]["start"] + 3.0 - t) / 0.4))
        p.rect((60, 1580, 1020, 1700), (24, 22, 34, int(235 * a)), 4, (235, 225, 200, int(255 * a)))
        p.text((540, 1640), "PART 5 — THE FINALE", 46, GOLD + (int(255 * a),), kind="black")


def render_frame(i):
    t = i / FPS
    scenes = M.TL["scenes"]
    n = next((s["scene"] for s in scenes if s["start"] <= t < s["end"]), scenes[-1]["scene"])
    img = render_scene(n, t)
    nxt = n + 1
    if nxt in EV["scene"]:
        b = EV["scene"][nxt]["start"]
        fade = 0.8 if n >= 5 else 0.35                       # gentler transitions toward the ending
        if b - fade <= t < b:
            img = Image.blend(img, render_scene(nxt, b), ease((t - (b - fade)) / fade))
    for key, amp in (("snap", 20), ("splash", 18), ("strike", 16)):
        u = t - EV[key]
        if 0 <= u < 0.3:
            d = amp * (1 - u / 0.3) * M.SO
            img = ImageChops.offset(img, int((hash01(i, 1) - 0.5) * 2 * d), int((hash01(i, 2) - 0.5) * 2 * d))
    for key in ("eraser", "ding1", "there", "snap", "ding2"):
        u = t - EV[key]
        if 0 <= u < 0.15:
            img = Image.blend(img, Image.new("RGB", img.size, WHITE), 0.5 * (1 - u / 0.15))
    overlay(img, t)
    caption(img, t)
    return img.tobytes()


def _init(w, h, tl, ev):
    global EV
    EV = ev
    F.EV = ev
    R._init(w, h, tl, ev)


def ensure_recap_frames():
    os.makedirs(os.path.join(HERE, ".cache"), exist_ok=True)
    for ts in RECAP_TIMES:
        out = os.path.join(HERE, ".cache", f"p4recap5_{ts}.png")
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ts, "-i", os.path.join(HERE, "manhua_extra_part4.mp4"),
                            "-frames:v", "1", out], check=True)


def contact_sheet(path, w=360, h=640, every=2.0):
    _init(w, h, M.TL, EV)
    times = [x * every for x in range(int(M.TL["total"] / every) + 1)]
    cols = 8
    sheet = Image.new("RGB", (cols * w, ((len(times) + cols - 1) // cols) * (h + 28)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for k, tt in enumerate(times):
        im = Image.frombytes("RGB", (w, h), render_frame(int(tt * FPS)))
        x, y = (k % cols) * w, (k // cols) * (h + 28)
        sheet.paste(im, (x, y + 28))
        d.text((x + 6, y + 6), f"{tt:.0f}s", fill=(255, 255, 255))
    sheet.save(path)
    print("Wrote", path)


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


def main():
    global EV
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage = A5.generate_all()
    tl = A5.build_timeline()
    A5.save_timings(tl)
    M.TL = tl
    EV = compute_events()
    ensure_recap_frames()
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache", "part5_contact_sheet.png"))
        return
    wav = os.path.join(HERE, "manhua_extra_part5_mix.wav")
    A5.build_mix(tl, EV, wav)
    for s in tl["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<28} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (part 5):", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "manhua_extra_part5_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "manhua_extra_part5.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
