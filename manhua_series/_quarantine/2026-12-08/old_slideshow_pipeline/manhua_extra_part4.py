#!/usr/bin/env python3
"""
PART 4 of "I Got Transported Into a Manhua... But I'm Not the Main Character"  (second-to-last part)

Continuity: same helpers / characters / panels / fonts / caption + bubble look as Part 3 (imported from
manhua_extra.py, manhua_extra_part2.py and manhua_extra_part3.py), same voices from voices.json (+ AUTHOR).
VOICE FIRST: part4_audio.py builds the timeline from the clip lengths; word timings -> timings_part4.json.
If ElevenLabs credits are insufficient, part4_audio.py runs in DRAFT MODE (guide tracks, no voice);
re-running this script later generates the real voices and re-times everything automatically.

Quality rules (from Part 3): text measured + wrapped (bubbles/captions grow to fit), SFX lettering
avoids dialogue, crossfades between scenes, --sheet exports a 2-second contact sheet for checking.

Usage:
  export ELEVENLABS_API_KEY=...       # read from the environment only, never printed
  python3 manhua_extra_part4.py --sheet
  python3 manhua_extra_part4.py       # audio -> 720p preview -> 1080x1920 final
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
import part4_audio as A4
from manhua_extra import (GOLD, HERO, INK, ME, PAPER, WHITE, YM, Panel, bez, clamp, draw_chibi, draw_person, ease, ell,
                          focus_lines, glow, hash01, lerp, sparkles, speed_lines, spring)
from manhua_extra_part3 import bubble, caption, chibi_me, draw_maid, grey_out, me_full, rock, sfx

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SS, BASE_W, BASE_H = 30, 2, 1080, 1920
EV = None
PENCIL = (120, 120, 128)


def mouth(spk, t):
    return M.mouth(spk, t)


def W(lid, word, nth=1):
    hits = [w for w in M.TL["lines"][lid]["words"] if w["word"].lower().strip(".,?!…:'").startswith(word.lower())]
    return hits[nth - 1]["start"]


def compute_events():
    L = M.TL["lines"]
    sc = {s["scene"]: s for s in M.TL["scenes"]}
    end = lambda k: L[k]["start"] + L[k]["duration"]  # noqa: E731
    ev = {"scene": sc, "freeze": sc[1]["start"], "breaks": W("r04", "breaks"), "week": W("r05", "week"),
          "year": W("r05", "year"), "climb": sc[2]["start"] + 0.2, "page": sc[2]["start"] + 3.0,
          "death": W("r06", "death"), "pencil": W("r06", "pencil"),
          "scribble1": sc[3]["start"] + 0.3, "slide1": sc[3]["start"] + 1.0,
          "scribble2": sc[3]["start"] + 1.3, "slide2": sc[3]["start"] + 2.0, "point": W("r08", "point"),
          "glow": sc[4]["start"] + 0.3, "reason2": W("r09", "reason", 2), "myitem": W("r11", "MY"),
          "rumble": sc[5]["start"] + 0.2, "typing": L["r12"]["start"] + 0.2, "run": W("r13", "RUN"),
          "unfreeze": sc[6]["start"] + 0.3}
    ev["color"] = end("r13") + 0.5
    ev["raise"] = ev["unfreeze"] + 0.8
    ev["crack"] = ev["unfreeze"] + 1.5
    ev["black"] = end("r14") + 0.15
    ev["final"] = ev["black"] + 0.5
    return ev


# ==========================================================================
# Part 4 props: the author's sky, pages, the shadow hand with a coffee cup
# ==========================================================================
def sketch_page(p, x, y, w, h, rot, lines=7, glow_k=0.0):
    pts = M.rotp([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], x, y, rot)
    if glow_k > 0:
        glow(p.img, p.k, x, y, max(w, h) * 0.7, (255, 230, 150), 0.5 * glow_k)
    p.poly(pts, (252, 252, 250), 3, PENCIL)
    p.poly([(a + 4, b + 3) for a, b in pts], None, 2, (170, 170, 176))       # rough double pencil outline
    for i in range(lines):
        yy = y - h / 2 + 40 + i * (h - 70) / max(1, lines - 1)
        a = M.rotp([(x - w / 2 + 30, yy), (x + w / 2 - 30 - (i % 3) * 40, yy)], x, y, rot)
        p.line(a, (200, 200, 205), 3, cap=False)


def crumbs(p, w, h, t, seed=5, n=24):
    for i in range(n):
        x = (hash01(seed, i) * w + t * 30 * (hash01(seed, i, 1) - 0.5)) % w
        y = (hash01(seed, i, 2) * h + t * 40 * (0.5 + hash01(seed, i, 3))) % h
        p.el(x, y, 7, 4, (235, 160, 170))


def shadow_hand(p, x, y, s, alpha=150):
    """The author: only ever a giant shadow hand (never a face)."""
    c = (30, 30, 40, alpha)
    p.el(x, y, 230 * s, 260 * s, c)
    for i, (dx, L) in enumerate(((-150, 330), (-55, 400), (40, 390), (130, 330))):
        p.rrect((x + dx * s - 48 * s, y - 200 * s - L * s, x + dx * s + 48 * s, y - 120 * s), 46 * s, c)
    p.rrect((x + 170 * s, y - 40 * s, x + 330 * s, y + 50 * s), 44 * s, c)


def coffee_cup(p, x, y, s, t, alpha=170):
    c = (30, 30, 40, alpha)
    p.rrect((x - 110 * s, y - 150 * s, x + 110 * s, y + 130 * s), 30 * s, c)
    p.el(x + 140 * s, y - 10 * s, 60 * s, 70 * s, None, 22 * s, c)
    for i in range(3):
        p.line(bez((x - 50 * s + i * 50 * s, y - 170 * s), (x - 20 * s + i * 50 * s + math.sin(t * 2 + i) * 30, y - 280 * s),
                   (x - 50 * s + i * 50 * s, y - 380 * s)), (140, 140, 150, 120), 10 * s)


def beam(p, x0, y0, x1, y1):
    p.poly([(x0, y0 - 40), (x1, y1 - 14), (x1 - 40, y1), (x1, y1 + 14), (x0, y0 + 40)], (190, 110, 255, 220), 5, (90, 30, 140))
    glow(p.img, p.k, x1, y1, 170, (170, 90, 255), 0.8)


@functools.lru_cache(maxsize=4)
def bg_sky(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), (255, 255, 255))
    p = M.P(img, M.SD)
    for i in range(30):                                   # rough sketch lines in the sky
        x, y = hash01(i, 1) * w, hash01(i, 2) * h
        p.line(bez((x, y), (x + 60, y - 30 + hash01(i, 3) * 60), (x + 160, y + 10)), (225, 225, 230), 3)
    return img


@functools.lru_cache(maxsize=4)
def bg_battlefield(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), PAPER)
    p = M.P(img, M.SD)
    p.vgrad((0, 0, w, h), (40, 20, 50), (90, 60, 110), 20)
    p.rect((0, h * 0.82, w, h), (60, 45, 70))
    return img


def frozen_battle(p, w, h, t, colored=False):
    """The chapter-50 battlefield with the Young Master's attack hanging inches from my face."""
    p.img.paste(bg_battlefield(w, h), (0, 0))
    draw_person(p, w * 0.86, h * 1.0, 0.8, YM, face="laugh", flip=-1, hands=[(-110, -330), (280, -560)])
    draw_person(p, w * 0.6, h * 1.0, 0.65, HERO, face="determined")
    beam(p, w * 0.86 - 0.8 * 280, h * 1.0 - 0.8 * 560, w * 0.3, h * 1.0 - 0.75 * 650)
    if not colored:
        grey_out(p)


# ==========================================================================
# SCENE 0 — PREVIOUSLY... (real panels from Part 3)
# ==========================================================================
RECAP_TIMES = ("31.0", "51.5", "61.2", "64.5", "70.0")


def scene0_panels():
    files = [os.path.join(HERE, ".cache", f"p3recap_{ts}.png") for ts in RECAP_TIMES]

    def mk(path):
        def draw(p, w, h, t):
            p.img.paste(Q.recap_img(path, w, h), (0, 0))
        return draw
    dur = EV["scene"][0]["end"] - EV["scene"][0]["start"] - 0.3
    return [Panel(1000, mk(f)) for f in files], [(i * dur / len(files), i) for i in range(len(files))]


# ==========================================================================
# SCENE 1 — Frozen battlefield. "The author's on break." "How long are his breaks?"
# ==========================================================================
def scene1_panels():
    def frozen(p, w, h, t):
        frozen_battle(p, w, h, t)
        a = me_full(p, w * 0.2, h * 1.0, 0.75, m=mouth("narrator", t), face="shock", sweat=True)
        draw_maid(p, w * 0.42, h * 1.0, 0.72, m=mouth("stranger_girl", t), face="sleepy" if mouth("stranger_girl", t) < 0.1 else "normal")
        sfx(p, w, h, "FROZEN", w * 0.75, h * 0.08, 70, (220, 220, 230), 0.0, 1.0, outline=(40, 40, 50))
        bubble(p, w, h, "r03", t, anchor=(w * 0.44, h * 0.42), pref=(w * 0.5, h * 0.2), maxw=600)

    def breaks(p, w, h, t):
        p.vgrad((0, 0, w, h), (150, 150, 155), (115, 115, 120), 10)
        panic = t >= EV["breaks"]
        chibi_me(p, w * 0.28, h * 0.96, 0.8, "panic" if panic else "shock", mouth("narrator", t), sweat=True)
        draw_maid(p, w * 0.75, h * 1.05, 0.75, m=mouth("stranger_girl", t), face="sleepy", flip=-1)
        bubble(p, w, h, "r05", t, anchor=(w * 0.74, h * 0.38), pref=(w * 0.6, h * 0.14), maxw=520)
        if t >= EV["week"]:
            sfx(p, w, h, "1 WEEK?", w * 0.3, h * 0.2, 64, WHITE, -0.08, spring(t - EV["week"]), outline=(40, 40, 60),
                outline2=(120, 170, 255))
        if t >= EV["year"]:
            sfx(p, w, h, "1 YEAR?!", w * 0.32, h * 0.33, 74, WHITE, 0.08, spring(t - EV["year"]), outline=(110, 20, 20),
                outline2=(225, 50, 50))

    return [Panel(1150, frozen), Panel(900, breaks)], [(0, 0), (M.TL["lines"]["r04"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 2 — A staircase of floating panels into the author's white sky. My death, in pencil.
# ==========================================================================
DRAFT_TEXT = ("CHAPTER 50 (DRAFT):", "The sidekick dies heroically.", "Hero cries.", "Power-up.")


def draw_draft_page(p, cx, cy, w, h, t, glow_k=1.0, strike=0.0, slide=0.0, highlight=False):
    sketch_page(p, cx, cy, w, h, 0.0, lines=0, glow_k=glow_k)
    f = M.font(44 * p.k, "serif")
    y = cy - h / 2 + 70
    for i, line in enumerate(DRAFT_TEXT):
        size = 48 if i == 0 else 44
        while M.font(size * p.k, "serif").getlength(line) / p.k > w - 80:   # measure, shrink to fit the page
            size -= 2
        col = (200, 40, 40) if (highlight and i == 1) else (70, 70, 80)
        p.text((cx, y), line, size, col, anchor="mm", kind="serif")
        if i == 1 and strike > 0:                                          # the cross-out that won't stick
            lw = M.font(size * p.k, "serif").getlength(line) / p.k
            x0 = cx - lw / 2
            p.line([(x0, y), (x0 + lw * strike, y + 4)], (40, 40, 40), 8)
            p.line([(x0, y + 10), (x0 + lw * strike, y - 8)], (40, 40, 40), 6)
        y += size * 1.6 + (12 if i == 0 else 0)


def scene2_panels():
    def stairs(p, w, h, t):
        p.img.paste(bg_sky(w, h), (0, 0))
        crumbs(p, w, h, t)
        u = t - EV["climb"]
        steps = [(w * 0.15 + i * 170, h * 0.92 - i * 190) for i in range(5)]
        for i, (sx, sy) in enumerate(steps):                                # floating manhua panels as steps
            bob = math.sin(t * 1.5 + i) * 8
            p.rect((sx - 110, sy - 70 + bob, sx + 110, sy + bob), (240, 238, 230), 6)
            p.rect((sx - 100, sy - 62 + bob, sx - 10, sy - 8 + bob), (210, 220, 235))
        k = clamp(u / 2.8)
        idx = min(4.0, k * 4)
        i0 = int(idx)
        f = idx - i0
        a = steps[i0]
        b = steps[min(4, i0 + 1)]
        mx, my = lerp(a[0], b[0], f), lerp(a[1], b[1], f) - 70 - math.sin(f * math.pi) * 50
        chibi_me(p, mx - 40, my, 0.42, "shock")
        draw_maid(p, mx - 170, my + 190, 0.32, face="sleepy", with_mop=True)
        sfx(p, w, h, "UP UP UP", w * 0.7, h * 0.88, 60, (150, 150, 160), 0.1, spring(u), outline=(40, 40, 50))
        for i in range(3):
            sketch_page(p, w * (0.2 + 0.3 * i), h * 0.12 + math.sin(t + i) * 12, 180, 240, 0.1 * (i - 1), 5)

    def pages(p, w, h, t):
        p.img.paste(bg_sky(w, h), (0, 0))
        crumbs(p, w, h, t, 9)
        for i in range(5):                                                 # drifting giant pages
            x = (w * (0.1 + 0.22 * i) + t * 20) % (w + 300) - 150
            sketch_page(p, x, h * (0.15 + 0.15 * (i % 2)), 220, 300, 0.15 * (i - 2), 6)
        g = ease((t - EV["page"]) / 0.6) if t >= EV["page"] else 0.0
        if g > 0:
            draw_draft_page(p, w * 0.5, h * 0.55, 820, 480, t, glow_k=g, highlight=t >= EV["death"])
        me_full(p, w * 0.18, h * 1.08, 0.6, m=mouth("narrator", t), face="shock", sweat=True)
        draw_maid(p, w * 0.85, h * 1.08, 0.58, face="sleepy", flip=-1)
        if t >= EV["pencil"]:
            sfx(p, w, h, "(in pencil)", w * 0.75, h * 0.86, 48, (120, 120, 128), 0.05, spring(t - EV["pencil"]),
                outline=(60, 60, 70))

    return [Panel(1150, stairs), Panel(1150, pages)], [(0, 0), (EV["page"] - 0.6, 1)]


# ==========================================================================
# SCENE 3 — Crossing it out (rock, then mop). The words slide back. "Our edits don't count."
# ==========================================================================
def scene3_panels():
    def edit(p, w, h, t):
        p.img.paste(bg_sky(w, h), (0, 0))
        crumbs(p, w, h, t, 13)
        strike = 0.0
        if EV["scribble1"] <= t < EV["slide1"]:
            strike = ease((t - EV["scribble1"]) / 0.6)
        elif EV["scribble2"] <= t < EV["slide2"]:
            strike = ease((t - EV["scribble2"]) / 0.6)
        sl = 0.0
        for k in ("slide1", "slide2"):
            if 0 <= t - EV[k] < 0.3:
                sl = 1 - (t - EV[k]) / 0.3
        draw_draft_page(p, w * 0.5 + sl * 40 * math.sin(t * 60), h * 0.36, 860, 500, t, glow_k=0.6, strike=strike)
        # me with the rock (first try), then her with the mop
        scrub = math.sin(t * 25) * 40
        a = me_full(p, w * 0.24, h * 1.04, 0.72, face="determined" if t < EV["slide1"] else "shock",
                    hands=[(-110, -330), (170 + (scrub if EV["scribble1"] <= t < EV["slide1"] else 0), -720)])
        rock(p, a["hand_r"][0], a["hand_r"][1] - 24, 24)
        draw_maid(p, w * 0.78, h * 1.04, 0.72, m=mouth("stranger_girl", t), face="sleepy", flip=-1,
                  hands=[(-110, -330), (-160 - (scrub if EV["scribble2"] <= t < EV["slide2"] else 0), -720)])
        for k, word in (("scribble1", "SCRIBBLE"), ("scribble2", "SCRUB SCRUB")):
            if EV[k] <= t < EV[k] + 0.7:
                sfx(p, w, h, word, w * 0.5, h * 0.66, 64, (60, 60, 70), 0.06, spring(t - EV[k]), outline=(250, 250, 250),
                    outline2=(60, 60, 70))
        for k in ("slide1", "slide2"):
            if EV[k] <= t < EV[k] + 0.8:
                sfx(p, w, h, "SWIP!", w * 0.84, h * 0.08, 70, (120, 120, 130), -0.1, spring(t - EV[k]), outline=(40, 40, 50))
        bubble(p, w, h, "r07", t, anchor=(w * 0.78, h * 0.6), pref=(w * 0.5, h * 0.7), maxw=620)

    def pointless(p, w, h, t):
        p.rect((0, 0, w, h), (250, 225, 225))
        hit = t >= EV["point"]
        if hit:
            focus_lines(p, w, h, w * 0.33, h * 0.55, 220, 171, 90, (220, 30, 30), 110)
        chibi_me(p, w * 0.33, h * 0.96, 0.9, "panic" if hit else "deadpan", mouth("narrator", t), sweat=hit)
        if hit:
            sfx(p, w, h, "?!", w * 0.75, h * 0.3, 140, (220, 30, 30), 0.1, spring(t - EV["point"], 18, 6))

    return [Panel(1150, edit), Panel(850, pointless)], [(0, 0), (M.TL["lines"]["r08"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 4 — The rock glows for the first time. "Then it's MY plot item."
# ==========================================================================
def scene4_panels():
    def glowrock(p, w, h, t):
        p.img.paste(bg_sky(w, h), (0, 0))
        crumbs(p, w, h, t, 17)
        g = clamp((t - EV["glow"]) / 1.0) * (0.55 + 0.25 * math.sin(t * 4))
        if t >= EV["reason2"]:
            g = min(1.0, g + 0.4 * ease((t - EV["reason2"]) / 0.5))
        a = me_full(p, w * 0.32, h * 1.05, 0.95, m=mouth("narrator", t), face="shock",
                    hands=[(-110, -330), (40, -560)])
        rx, ry = a["hand_r"][0], a["hand_r"][1] - 34
        glow(p.img, p.k, rx, ry, 200 + 160 * g, (120, 230, 255), 0.4 + 0.6 * g)
        rock(p, rx, ry, 34)
        draw_maid(p, w * 0.8, h * 1.05, 0.85, m=mouth("stranger_girl", t), face="shock" if t >= M.TL["lines"]["r10"]["start"] else "sleepy",
                  flip=-1)
        if t >= EV["glow"]:
            sfx(p, w, h, "glow...", rx + 150, ry - 120, 50, (140, 230, 255), 0.1, spring(t - EV["glow"]), outline=(20, 60, 90))
        bubble(p, w, h, "r10", t, anchor=(w * 0.8, h * 0.4), pref=(w * 0.65, h * 0.14), maxw=520)

    def mine(p, w, h, t):
        p.rect((0, 0, w, h), (225, 240, 250))
        hit = t >= EV["myitem"]
        if hit:
            focus_lines(p, w, h, w * 0.33, h * 0.55, 230, 181, 90, (40, 120, 200), 120)
        chibi_me(p, w * 0.33, h * 0.96, 0.9, "determined", mouth("narrator", t), hand=(w * 0.33 + 210, h * 0.96 - 380))
        glow(p.img, p.k, w * 0.33 + 220, h * 0.96 - 420, 220, (120, 230, 255), 0.8)
        rock(p, w * 0.33 + 220, h * 0.96 - 420, 40)
        if hit:
            sfx(p, w, h, "MY PLOT ITEM", w * 0.62, h * 0.15, 80, WHITE, -0.06, spring(t - EV["myitem"], 18, 6),
                outline=(20, 50, 110), outline2=(120, 200, 255))

    return [Panel(1150, glowrock), Panel(900, mine)], [(0, 0), (M.TL["lines"]["r11"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 5 — RUMBLE. The author's shadow hand + coffee cup. "The sidekick's death scene." RUN!
# ==========================================================================
def scene5_panels():
    def author(p, w, h, t):
        p.img.paste(bg_sky(w, h), (0, 0))
        dim = clamp((t - EV["rumble"]) / 0.8)
        p.rect((0, 0, w, h), (80, 80, 95, int(70 * dim)))
        shake = (math.sin(t * 40) * 6) if t >= EV["rumble"] else 0
        for i in range(4):
            sketch_page(p, w * (0.15 + 0.25 * i) + shake, h * 0.62 + math.sin(t + i) * 10, 200, 260, 0.1 * (i - 1.5), 5)
        hy = lerp(-400, h * 0.3, ease((t - EV["rumble"] - 0.3) / 1.0))
        shadow_hand(p, w * 0.32, hy, 1.0)
        coffee_cup(p, w * 0.78, hy + 80, 0.9, t)
        me_full(p, w * 0.3, h * 1.05, 0.55, face="shock", sweat=True)
        draw_maid(p, w * 0.7, h * 1.05, 0.55, face="shock", flip=-1)
        if t >= EV["rumble"]:
            sfx(p, w, h, "RUMBLE", w * 0.5, h * 0.88, 90, (90, 90, 110), 0.04, spring(t - EV["rumble"]), outline=(30, 30, 40))
        if EV["typing"] <= t < EV["typing"] + 3.0:
            sfx(p, w, h, "TAP TAP", w * 0.82, h * 0.5, 62, (60, 60, 70), -0.1 if int(t * 4) % 2 else 0.1, 1.0,
                outline=(250, 250, 250), outline2=(60, 60, 70))
        bubble(p, w, h, "r12", t, anchor=(w * 0.5, h * 0.12), pref=(w * 0.5, h * 0.06 + 140), maxw=700)

    def jump(p, w, h, t):
        k = clamp((t - EV["run"]) / (EV["color"] - EV["run"] + 0.8))
        p.vgrad((0, 0, w, h), lerpc_((250, 250, 250), (120, 190, 245), k), lerpc_((230, 230, 235), (90, 60, 110), k), 20)
        speed_lines(p, w, h, 191, t, (160, 160, 170), 50, vertical=True)
        for i in range(4):
            yy = (h * 0.25 * i - t * 900) % (h + 300) - 150
            p.rect((w * 0.1 + (i % 2) * w * 0.45, yy, w * 0.45 + (i % 2) * w * 0.45, yy + 120), (240, 238, 230), 5)
        fy = lerp(h * 0.25, h * 0.7, clamp((t - EV["run"]) / 2.0))
        chibi_me(p, w * 0.35, fy + 250, 0.6, "panic", mouth("narrator", t))
        draw_maid(p, w * 0.7, fy + 330, 0.42, face="shock", flip=-1)
        if t >= EV["run"]:
            sfx(p, w, h, "RUN!!", w * 0.5, h * 0.1, 140, (255, 90, 60), -0.08, spring(t - EV["run"], 20, 7))

    return [Panel(1150, author), Panel(1100, jump)], [(0, 0), (EV["run"] - 0.25, 1)]


def lerpc_(a, b, k):
    return tuple(int(lerp(a[i], b[i], k)) for i in range(3))


# ==========================================================================
# SCENE 6 — Back in my spot. The world unfreezes. The rock cracks: white light. Cut to black. PART 5.
# ==========================================================================
def scene6_panels():
    def crack(p, w, h, t):
        p.img.paste(bg_battlefield(w, h), (0, 0))
        draw_person(p, w * 0.86, h * 1.0, 0.8, YM, face="laugh", flip=-1, hands=[(-110, -330), (280, -560)])
        draw_person(p, w * 0.6, h * 1.0, 0.65, HERO, face="shock")
        u = clamp((t - EV["unfreeze"]) / 1.2)
        bx = lerp(w * 0.3, w * 0.22, u)
        if t < EV["crack"]:
            beam(p, w * 0.86 - 0.8 * 280, h * 1.0 - 0.8 * 560, bx, h * 1.0 - 0.75 * 650)
        raised = t >= EV["raise"]
        a = me_full(p, w * 0.14, h * 1.0, 0.75, face="determined" if raised else "shock",
                    hands=[(-110, -330), (200, -640)] if raised else None, sweat=not raised)
        if raised:
            rock(p, a["hand_r"][0], a["hand_r"][1] - 30, 30)
        draw_maid(p, w * 0.42, h * 0.9, 0.35, m=mouth("stranger_girl", t), face="shock")   # far away
        if t >= EV["crack"]:
            g = clamp((t - EV["crack"]) / 0.5)
            glow(p.img, p.k, a["hand_r"][0], a["hand_r"][1], 300 + 1400 * g, (255, 255, 255), 1.0)
            p.rect((0, 0, w, h), (255, 255, 255, int(200 * g)))
            sfx(p, w, h, "CRACK", w * 0.5, h * 0.25, 140, (120, 200, 255), -0.06, spring(t - EV["crack"], 20, 7),
                outline=(20, 50, 90))
        else:
            sfx(p, w, h, "UNFREEZE", w * 0.5, h * 0.08, 70, (230, 200, 255), 0.0, spring(t - EV["unfreeze"]), outline=(60, 20, 80))
        bubble(p, w, h, "r14", t, anchor=(w * 0.42, h * 0.62), pref=(w * 0.5, h * 0.45), maxw=640)

    def final(p, w, h, t):
        p.rect((0, 0, w, h), (12, 12, 18))
        if t < EV["final"]:                      # stays dark until the cut, so the ending isn't spoiled
            return
        u = t - EV["final"]
        cx, cy = w / 2, h * 0.7
        glow(p.img, p.k, cx, cy, 420, (120, 220, 255), 0.9)
        rock(p, cx, cy, 110)
        for i in range(6):                                                  # crack with light leaking out
            ang = -math.pi / 2 + (i - 2.5) * 0.35
            p.line([(cx, cy - 20), (cx + math.cos(ang) * 120, cy + math.sin(ang) * 120)], (230, 250, 255), 6)
        sfx(p, w, h, "THE FINAL CHAPTER", w / 2, h * 0.12, 80, WHITE, -0.03, spring(u), outline=(20, 20, 30), outline2=GOLD)
        sfx(p, w, h, "PART 5", w / 2, h * 0.33, 140, (255, 90, 90), -0.03, spring(u - 0.3), outline=(20, 20, 30), outline2=WHITE)

    return [Panel(1150, crack), Panel(1150, final)], [(0, 0), (EV["final"], 1, "cut")]


SCENES = {0: scene0_panels, 1: scene1_panels, 2: scene2_panels, 3: scene3_panels, 4: scene4_panels,
          5: scene5_panels, 6: scene6_panels}


# ==========================================================================
# Camera + compositing (same rules as Part 3: panel bottom above the caption, crossfades)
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
    for j in range(1, len(cams)):
        ct = cams[j][0] + (sc["start"] if n == 0 else 0)
        if t >= ct:
            cut = len(cams[j]) > 2 and cams[j][2] == "cut"
            y = lerp(y, target(cams[j][1]), 1.0 if cut else ease((t - ct) / (0.35 if n == 0 else 0.6)))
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
        p.text((540, 1640), "I Got Transported Into a Manhua... PART 4", 40, GOLD + (int(255 * a),), kind="black")
    if M.TL.get("draft"):
        p.text((1040, 60), "DRAFT - no voice yet", 26, (200, 60, 60), 3, WHITE, anchor="rm", kind="bold")


def render_frame(i):
    t = i / FPS
    scenes = M.TL["scenes"]
    n = next((s["scene"] for s in scenes if s["start"] <= t < s["end"]), scenes[-1]["scene"])
    if EV["black"] <= t < EV["final"]:                  # the story's deliberate cut to black
        img = Image.new("RGB", (M.OUT_W, M.OUT_H), (0, 0, 0))
        caption(img, t)
        return img.tobytes()
    img = render_scene(n, t)
    nxt = n + 1
    if nxt in EV["scene"]:
        b = EV["scene"][nxt]["start"]
        if b - 0.35 <= t < b:
            img = Image.blend(img, render_scene(nxt, b), ease((t - (b - 0.35)) / 0.35))
    for key, amp in (("rumble", 18), ("run", 16), ("crack", 30), ("point", 12), ("unfreeze", 14)):
        u = t - EV[key]
        if 0 <= u < (0.9 if key == "rumble" else 0.3):
            d = amp * (1 - u / (0.9 if key == "rumble" else 0.3)) * M.SO
            img = ImageChops.offset(img, int((hash01(i, 1) - 0.5) * 2 * d), int((hash01(i, 2) - 0.5) * 2 * d))
    for key in ("page", "color", "unfreeze", "myitem"):
        u = t - EV[key]
        if 0 <= u < 0.15:
            img = Image.blend(img, Image.new("RGB", img.size, WHITE), 0.5 * (1 - u / 0.15))
    overlay(img, t)
    caption(img, t)
    return img.tobytes()


def _init(w, h, tl, ev):
    global EV
    EV = ev
    R._init(w, h, tl, ev)


def ensure_recap_frames():
    os.makedirs(os.path.join(HERE, ".cache"), exist_ok=True)
    for ts in RECAP_TIMES:
        out = os.path.join(HERE, ".cache", f"p3recap_{ts}.png")
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ts, "-i", os.path.join(HERE, "manhua_extra_part3.mp4"),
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
    ap.add_argument("--draft-only", action="store_true", help="old path: all ElevenLabs or draft guide tracks")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    if a.draft_only:
        usage, _, draft = A4.generate_all()          # all-ElevenLabs path (or draft guide tracks)
    else:
        usage = A4.generate_mixed()                  # ElevenLabs subset + Piper for the rest
    tl = A4.build_timeline(False)
    A4.save_timings(tl)
    M.TL = tl
    EV = compute_events()
    ensure_recap_frames()
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache", "part4_contact_sheet.png"))
        return
    wav = os.path.join(HERE, "manhua_extra_part4_mix.wav")
    A4.build_mix(tl, EV, wav)
    for s in tl["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<40} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (part 4):", usage, "| draft:", tl["draft"])
    if a.preview or not a.final:
        render(os.path.join(HERE, "manhua_extra_part4_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "manhua_extra_part4.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
