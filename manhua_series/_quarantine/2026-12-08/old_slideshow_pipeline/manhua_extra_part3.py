#!/usr/bin/env python3
"""
PART 3 of "I Got Transported Into a Manhua... But I'm Not the Main Character"  (~83 s)

Continuity: same helpers / characters / colours / panels / fonts as Parts 1-2 (imported from
manhua_extra.py and manhua_extra_part2.py), same voices from voices.json (+ ancient_spirit and
stranger_girl). VOICE FIRST: part3_audio.py generates everything into ./audio/part3 and builds the
timeline from the real clip lengths; word timings -> timings_part3.json.

Fixes vs Part 2:
  * speech bubbles + caption boxes measure text with the font, wrap, and grow to fit (never crop),
    and stay inside their panel / the screen
  * manhua SFX lettering is placed with collision checks so it never covers dialogue
  * no face blur anymore (my face was revealed at the end of Part 2)
  * scene changes crossfade between full panels - no empty frames
  * --sheet exports a contact sheet (one frame every 2 s) for checking before the final render

Usage:
  export ELEVENLABS_API_KEY=...        # read from the environment only
  python3 manhua_extra_part3.py --sheet       # contact sheet
  python3 manhua_extra_part3.py               # audio (cached) -> 720p preview -> 1080x1920 final
"""
import argparse
import functools
import glob
import math
import os
import subprocess
import sys
from multiprocessing import Pool

from PIL import Image, ImageChops, ImageDraw

import manhua_extra as M
import manhua_extra_part2 as Q
import part3_audio as A3
from manhua_extra import (GOLD, HERO, INK, ME, PAPER, SKIN, WHITE, YM, Panel, bez, clamp, draw_chibi, draw_person,
                          ease, ell, focus_lines, glow, hash01, lerp, sparkles, speed_lines, spring)

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SS, BASE_W, BASE_H = 30, 2, 1080, 1920
EV = None
MAID = dict(robe=(46, 44, 60), robe2=(36, 34, 50), trim=(250, 250, 250), hair="none", eye=(110, 70, 50))
SPIRIT = dict(robe=(190, 235, 245), robe2=(160, 215, 230), trim=(120, 220, 240), hair="bun", eye=(80, 220, 255))
CYAN = (90, 240, 255)


# ==========================================================================
# Timing helpers
# ==========================================================================
def mouth(spk, t):
    return M.mouth(spk, t)


def W(lid, word, nth=1):
    hits = [w for w in M.TL["lines"][lid]["words"] if w["word"].lower().strip(".,?!…:").startswith(word.lower())]
    return hits[nth - 1]["start"]


def compute_events():
    tl = M.TL
    L = tl["lines"]
    sc = {s["scene"]: s for s in tl["scenes"]}
    end = lambda k: L[k]["start"] + L[k]["duration"]  # noqa: E731
    ev = {"scene": sc, "ch47": sc[1]["start"] + 0.3, "three": W("q03", "Three"),
          "inherit": W("q04", "inheritance"), "this": W("q05", "this"),
          "ding": W("q06", "Ding"), "stone": W("q06", "Stone"), "rarity": W("q06", "Rarity"), "stone2": W("q06", "Stone", 2),
          "thanks": W("q07", "Thanks"), "roar": sc[3]["start"] + 0.3, "aim": W("q08", "AIM"),
          "impressed": L["q09"]["start"], "ch50": sc[4]["start"] + 0.2, "kill": W("q11", "kill"),
          "course2": W("q12", "COURSE", 2), "freeze": sc[5]["start"] + 0.2, "earth": W("q14", "Earth"),
          "twelve": W("q15", "twelve"), "sequel": W("q15", "sequel"), "hand": L["q16"]["start"] + 0.2,
          "yeah": W("q17", "Yeah")}
    ev["throw"] = ev["aim"] - 1.15
    ev["bonk1"], ev["bonk2"], ev["bonk3"] = ev["throw"] + 0.28, ev["throw"] + 0.58, ev["throw"] + 0.88
    ev["crack"] = end("q17") + 0.4
    ev["tbc"] = ev["crack"] + 1.2
    return ev


# ==========================================================================
# Layout-aware text: speech bubbles, caption boxes, SFX lettering (FIXES)
# ==========================================================================
def _overlap(a, b, pad=12):
    return not (a[2] + pad < b[0] or b[2] + pad < a[0] or a[3] + pad < b[1] or b[3] + pad < a[1])


def _wrap(words, f, k, maxw, sp):
    lines, cur, cw = [], [], 0.0
    for w in words:
        ww = f.getlength(w["word"]) / k
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw))
            cur, cw = [], 0.0
        cur.append((w, ww))
        cw += (sp if len(cur) > 1 else 0) + ww
    lines.append((cur, cw))
    return lines


def _chunks(words):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if w["word"][-1] in ".?!" and len(" ".join(x["word"] for x in cur)) > 12:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def bubble(p, pw, ph, lid, t, anchor, pref=(None, None), maxw=560, size=50):
    """White speech bubble. The current sentence is measured with the font and wrapped; the bubble
    grows to fit it and is clamped inside the panel. Its rectangle is registered so SFX avoid it."""
    L = M.TL["lines"][lid]
    if not (L["words"][0]["start"] <= t < L["start"] + L["duration"] + 0.5):
        return None
    chunk = _chunks(L["words"])[0]
    for c in _chunks(L["words"]):
        if t >= c[0]["start"]:
            chunk = c
    f = M.font(size * p.k, "bold")
    sp = f.getlength(" ") / p.k
    lines = _wrap(chunk, f, p.k, maxw, sp)
    lh = size * 1.22
    bw = max(lw for _, lw in lines) + 76
    bh = len(lines) * lh + 52
    cx = pref[0] if pref[0] is not None else anchor[0]
    cy = pref[1] if pref[1] is not None else anchor[1] - 160 - bh / 2
    x0 = clamp(cx - bw / 2, 16, pw - 16 - bw)
    y0 = clamp(cy - bh / 2, 16, ph - 16 - bh)
    rect = (x0, y0, x0 + bw, y0 + bh)
    p.occupied.append(rect)
    k = spring(t - (chunk[0]["start"] - 0.1), 14, 7)
    tx = clamp(anchor[0], x0 + 40, x0 + bw - 40)
    ty = y0 + bh if anchor[1] > y0 + bh else y0
    p.poly([(tx - 26, ty), (tx + 26, ty), anchor], WHITE, 5)
    sc_ = 0.85 + 0.15 * k
    mx, my = x0 + bw / 2, y0 + bh / 2
    p.rrect((mx - bw / 2 * sc_, my - bh / 2 * sc_, mx + bw / 2 * sc_, my + bh / 2 * sc_), min(bh / 2, 46), WHITE, 5)
    p.poly([(tx - 22, ty + (-6 if ty == y0 + bh else 6)), (tx + 22, ty + (-6 if ty == y0 + bh else 6)),
            (tx, ty + (3 if ty == y0 + bh else -3))], WHITE)
    y = y0 + 26 + lh * 0.5
    for ws, lw in lines:
        x = x0 + (bw - lw) / 2
        for w, ww in ws:
            if t >= w["start"]:
                p.text((x, y), w["word"], size, INK, anchor="lm", kind="bold")
            x += ww + sp
        y += lh
    return rect


def sfx(p, pw, ph, text, x, y, size, fill, rot=0.0, scale=1.0, **kw):
    """Manhua SFX lettering placed so it never covers a registered speech bubble."""
    if scale <= 0.02:
        return
    w = M.font(size * p.k, "black").getlength(text) / p.k + size * 0.6
    h = size * 1.5
    cands = [(x, y)]
    for d in (1, 2, 3, 4, 5, 6):
        cands += [(x, y + d * h * 0.8), (x, y - d * h * 0.8), (x - d * 120, y), (x + d * 120, y)]
    for cx, cy in cands:
        cx = clamp(cx, w / 2 + 10, pw - w / 2 - 10)
        cy = clamp(cy, h / 2 + 10, ph - h / 2 - 10)
        r = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        if not any(_overlap(r, o) for o in p.occupied):
            break
    p.occupied.append(r)                     # later SFX avoid this one too
    M.sfx_text(p.img, p.k, text, cx, cy, size, fill, rot, scale, **kw)


def caption(img, t):
    """Narration box (same dark look). Text is measured and wrapped; the box grows to fit."""
    for L in M.TL["lines"].values():
        if L["speaker"] != "narrator" or not (L["words"][0]["start"] <= t < L["start"] + L["duration"] + 0.45):
            continue
        chunk = _chunks(L["words"])[0]
        for c in _chunks(L["words"]):
            if t >= c[0]["start"]:
                chunk = c
        p = M.P(img, M.SO)
        size = 60
        f = M.font(size * M.SO, "bold")
        sp = f.getlength(" ") / M.SO
        lines = _wrap(chunk, f, M.SO, 880, sp)
        lh = size * 1.24
        bw = max(lw for _, lw in lines) + 80
        bh = len(lines) * lh + 50
        cy = 1400
        x0 = 540 - bw / 2
        p.rect((x0 + 8, cy - bh / 2 + 8, x0 + bw + 8, cy + bh / 2 + 8), (0, 0, 0, 120))
        p.rect((x0, cy - bh / 2, x0 + bw, cy + bh / 2), (24, 22, 34, 240), 4, (235, 225, 200))
        y = cy - bh / 2 + 25 + lh * 0.5
        for ws, lw in lines:
            x = 540 - lw / 2
            for w, ww in ws:
                if t >= w["start"]:
                    p.text((x, y), w["word"], size, (255, 248, 230), anchor="lm", kind="bold")
                x += ww + sp
            y += lh


# ==========================================================================
# Characters / props for Part 3
# ==========================================================================
def chibi_me(p, x, y, s, expr, m=0.0, **kw):
    """Me as a chibi: black bun, grey robe, white apron (same look as Part 2)."""
    a = draw_chibi(p, x, y, s, expr, m, **kw)
    p.poly([(x - 60 * s, y - 165 * s), (x + 60 * s, y - 165 * s), (x + 82 * s, y - 8 * s), (x - 82 * s, y - 8 * s)],
           (250, 248, 240), 5 * s)
    p.rect((x - 22 * s, y - 120 * s, x + 22 * s, y - 86 * s), (230, 90, 60), 3 * s)
    return a


def me_full(p, x, y, s, m=0.0, face="normal", hands=None, tilt=0.0, sweat=False):
    a = draw_person(p, x, y, s, ME, m=m, face=face, hands=hands, tilt=tilt)
    if abs(tilt) < 0.05:
        Q.apron(p, x, y, s)
    if sweat:
        Q.sweat_drops(p, a["head"][0], a["head"][1] - 40 * s, s)
    return a


def rock(p, x, y, r=26):
    p.poly([(x - r, y), (x - r * 0.6, y - r * 0.8), (x + r * 0.5, y - r * 0.9), (x + r, y - r * 0.1), (x + r * 0.6, y + r * 0.7),
            (x - r * 0.5, y + r * 0.75)], (150, 150, 150), 4)
    p.line([(x - r * 0.3, y - r * 0.3), (x + r * 0.2, y - r * 0.1)], (110, 110, 110), 3)


def mop(p, x, y, s=1.0, ang=-0.15):
    tx, ty = x + math.sin(ang) * 520 * s, y - math.cos(ang) * 520 * s
    p.line([(x, y), (tx, ty)], (170, 120, 70), 12 * s)
    for i in range(9):
        p.line([(x, y), (x - 50 * s + i * 12 * s, y + 70 * s)], (225, 225, 215), 9 * s)


def draw_maid(p, x, y, s, m=0.0, face="normal", hands=None, flip=1, with_mop=True):
    """The stranger girl: maid outfit (dark dress, white apron + headband), brown bob, mop."""
    a = draw_person(p, x, y, s, MAID, m=m, face=face, hands=hands, flip=flip)
    hx, hy = a["head"]
    p.poly([(x - 56 * s, y - 540 * s), (x + 56 * s, y - 540 * s), (x + 84 * s, y - 120 * s), (x - 84 * s, y - 120 * s)],
           (250, 250, 250), 4 * s)
    for i in range(6):                                                  # apron frill
        p.el(x - 70 * s + i * 28 * s, y - 120 * s, 15 * s, 10 * s, (250, 250, 250), 3 * s)
    hair = (110, 70, 45)
    p.poly(ell(hx, hy - 8 * s, 56 * s, 56 * s, 24, math.pi, 2 * math.pi) +
           [(hx + 58 * s, hy + 34 * s), (hx + 34 * s, hy + 40 * s), (hx + 30 * s, hy - 12 * s), (hx - 10 * s, hy - 24 * s),
            (hx - 30 * s, hy - 12 * s), (hx - 34 * s, hy + 40 * s), (hx - 58 * s, hy + 34 * s)], hair, 4.5 * s)
    p.poly(ell(hx, hy - 50 * s, 48 * s, 14 * s, 16, math.pi, 2 * math.pi), (250, 250, 250), 3 * s)   # headband
    for side in (-1, 1):                                                # lashes
        ex = hx + side * 19 * s * flip
        p.line([(ex - 13 * s, hy - 8 * s), (ex + 13 * s, hy - 12 * s)], INK, 4 * s)
    if with_mop:
        hx2, hy2 = a["hand_r"]
        mop(p, hx2, hy2 + 300 * s, s * 0.9, 0.12)
    return a


def draw_spirit(p, x, y, s, t, m=0.0):
    """Translucent ancient spirit with a long white beard, glowing."""
    lay = Image.new("RGBA", p.img.size, (0, 0, 0, 0))
    lp = M.P(lay, p.k)
    a = draw_person(lp, x, y + math.sin(t * 1.5) * 12, s, SPIRIT, m=m, face="sleepy" if m < 0.1 else "calm")
    hx, hy = a["head"]
    lp.poly([(hx - 38 * s, hy + 20 * s), (hx + 38 * s, hy + 20 * s), (hx + 20 * s, hy + 200 * s), (hx, hy + 240 * s),
             (hx - 20 * s, hy + 200 * s)], (245, 250, 250), 4 * s)
    lp.poly(ell(hx, hy - 30 * s, 54 * s, 36 * s, 20, math.pi, 2 * math.pi), (245, 250, 250), 4 * s)
    alpha = lay.getchannel("A").point(lambda v: int(v * 0.72))
    lay.putalpha(alpha)
    glow(p.img, p.k, hx, hy + 200 * s, 420 * s, (60, 180, 220), 0.6)
    p.img.paste(lay, (0, 0), lay)
    return a


def draw_beast(p, x, y, s, t, fall=0.0, eye_hit=False):
    """Giant original spirit beast: horned wolf-like head, glowing cyan eyes."""
    rot = -0.9 * ease(fall)
    def R(pts):
        return M.rotp(pts, x, y + 300 * s, rot)
    body = (40, 50, 80)
    p.poly(R([(x - 420 * s, y + 320 * s), (x - 300 * s, y - 120 * s), (x + 300 * s, y - 120 * s), (x + 420 * s, y + 320 * s)]), body, 6)
    for side in (-1, 1):                                                  # horns + ears
        p.poly(R([(x + side * 120 * s, y - 220 * s), (x + side * 260 * s, y - 520 * s), (x + side * 190 * s, y - 210 * s)]),
               (220, 220, 200), 5)
    p.poly(R(ell(x, y - 100 * s, 280 * s, 220 * s, 30)), (55, 66, 104), 6)
    p.poly(R([(x - 150 * s, y), (x + 150 * s, y), (x + 90 * s, y + 150 * s), (x - 90 * s, y + 150 * s)]), (45, 55, 90), 6)
    for i in range(6):                                                    # fangs
        fx = x - 110 * s + i * 44 * s
        p.poly(R([(fx - 12 * s, y + 20 * s), (fx + 12 * s, y + 20 * s), (fx, y + 70 * s)]), WHITE, 3)
    for side in (-1, 1):
        ex, ey = x + side * 110 * s, y - 140 * s
        if eye_hit and side == 1:
            p.line(R([(ex - 30 * s, ey - 20 * s), (ex + 30 * s, ey + 20 * s)]), INK, 9)
            p.line(R([(ex + 30 * s, ey - 20 * s), (ex - 30 * s, ey + 20 * s)]), INK, 9)
        else:
            p.poly(R(ell(ex, ey, 46 * s, 26 * s, 16)), CYAN, 5)
            p.poly(R(ell(ex, ey, 10 * s, 22 * s, 10)), INK)
    if not fall:
        glow(p.img, p.k, x, y - 140 * s, 300 * s, (40, 160, 200), 0.5)


def system_window(p, cx, cy, w, h, t, lid, scale=1.0, host="protagonist"):
    """Same blue 'DING!' System panel as Part 2; text from the given SYSTEM line, measured + wrapped."""
    if scale <= 0.02:
        return
    w, h = w * scale, h * scale
    glow(p.img, p.k, cx, cy, max(w, h) * 0.8, (40, 110, 255), 0.55 * scale)
    p.rrect((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 34 * scale, (20, 60, 150, 225), 6, (140, 210, 255))
    p.occupied.append((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
    if scale < 0.6:
        return
    p.rrect((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 70), 34, (60, 140, 255, 230))
    p.text((cx - w / 2 + 40, cy - h / 2 + 36), "◆ SYSTEM" if False else "SYSTEM", 40, WHITE, anchor="lm")
    words = [x for x in M.TL["lines"][lid]["words"] if t >= x["start"]]
    f = M.font(44 * p.k, "bold")
    lines = _wrap(words, f, p.k, w - 80, f.getlength(" ") / p.k) if words else []
    for i, (ws, _) in enumerate(lines[:4]):
        col = (200, 200, 200) if any(x["word"].startswith("Stone") for x, _ in ws[-1:]) else WHITE
        p.text((cx - w / 2 + 40, cy - h / 2 + 115 + i * 54), " ".join(x["word"] for x, _ in ws), 44, col, anchor="lm",
               kind="bold")
    p.text((cx - w / 2 + 40, cy + h / 2 - 40), f"HOST: {host}", 32, (170, 220, 255), anchor="lm", kind="bold")


def chapter_title(p, pw, ph, text, t, t0, y=None):
    if t < t0:
        return
    g = spring(t - t0, 14, 6)
    y = y if y is not None else ph * 0.1
    w = 560 * g
    p.rrect((pw / 2 - w / 2, y - 70 * g, pw / 2 + w / 2, y + 70 * g), 18, (24, 22, 34, 235), 5, (235, 225, 200))
    if g > 0.5:
        p.text((pw / 2, y), text, 80, GOLD, kind="black")
    p.occupied.append((pw / 2 - 280, y - 70, pw / 2 + 280, y + 70))


# ==========================================================================
# Backgrounds
# ==========================================================================
@functools.lru_cache(maxsize=4)
def bg_realm(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), PAPER)
    p = M.P(img, M.SD)
    p.vgrad((0, 0, w, h), (40, 50, 90), (120, 150, 190), 30)
    p.poly([(-50, h * 0.75), (w * 0.15, h * 0.25), (w * 0.38, h * 0.55), (w * 0.6, h * 0.18), (w * 0.85, h * 0.45),
            (w + 50, h * 0.3), (w + 50, h * 0.75)], (70, 80, 120), 5)
    p.rect((0, h * 0.72, w, h), (90, 100, 130))
    for i in range(5):
        p.rect((0, h * (0.4 + i * 0.08), w, h * (0.44 + i * 0.08)), (220, 235, 255, 40))
    return img


@functools.lru_cache(maxsize=4)
def bg_cave(w, h):
    img = Image.new("RGB", (int(w * M.SD), int(h * M.SD)), (14, 22, 40))
    p = M.P(img, M.SD)
    p.vgrad((0, 0, w, h), (12, 18, 36), (26, 40, 70), 20)
    for i in range(18):                                                   # crystals
        x = hash01(i, 1) * w
        top = i % 2 == 0
        y = 0 if top else h
        L = 160 + hash01(i, 2) * 320
        wd = 40 + hash01(i, 3) * 60
        tip = (x + (hash01(i, 4) - 0.5) * 60, y + L if top else y - L)
        p.poly([(x - wd, y), (x + wd, y), tip], (60, 200, 230), 4, (20, 80, 110))
        p.poly([(x - wd * 0.3, y), (x + wd * 0.2, y), tip], (170, 250, 255))
        glow(img, M.SD, tip[0], tip[1], 160, (30, 140, 170), 0.5)
    for i in range(10):                                                   # runes
        rx, ry = w * 0.1 + i * w * 0.09, h * 0.5 + math.sin(i) * 40
        p.line([(rx - 12, ry - 14), (rx + 8, ry - 2), (rx - 8, ry + 6), (rx + 12, ry + 16)], (120, 240, 255, 160), 4)
    return img


def grey_out(p):
    """Freeze effect: turn everything drawn so far grey (the two of us are drawn after, in colour)."""
    g = p.img.convert("L").convert("RGB")
    p.img.paste(Image.blend(g, Image.new("RGB", g.size, (150, 150, 155)), 0.15))


# ==========================================================================
# SCENE 0 — PREVIOUSLY... (real panels from Part 2, fast scroll)
# ==========================================================================
RECAP_TIMES = ("11.0", "33.9", "45.5", "52.2", "56.6", "66.5")


def scene0_panels():
    files = [os.path.join(HERE, ".cache", f"p2recap_{ts}.png") for ts in RECAP_TIMES]

    def mk(path):
        def draw(p, w, h, t):
            p.img.paste(Q.recap_img(path, w, h), (0, 0))
        return draw
    panels = [Panel(1000, mk(f)) for f in files]
    dur = EV["scene"][0]["end"] - EV["scene"][0]["start"] - 0.3
    return panels, [(i * dur / len(panels), i) for i in range(len(panels))]


# ==========================================================================
# SCENE 1 — Secret Realm entrance. CHAPTER 47. "Three chapters to live."
# ==========================================================================
def scene1_panels():
    def realm(p, w, h, t):
        p.img.paste(bg_realm(w, h), (0, 0))
        cx, cy = w * 0.5, h * 0.48
        glow(p.img, p.k, cx, cy, 520, (40, 200, 230), 0.9)
        for i in range(4):                                                # portal rings
            r = 170 + i * 50 + math.sin(t * 2 + i) * 8
            p.el(cx, cy, r * 0.75, r, None, 6, (120, 240, 255))
        for i in range(12):
            a = i / 12 * 2 * math.pi + t * 0.4
            rx, ry = cx + math.cos(a) * 330, cy + math.sin(a) * 420
            p.line([(rx - 10, ry - 12), (rx + 8, ry), (rx - 8, ry + 10)], (150, 245, 255), 4)
        sparkles(p, w, h, 61, t, (180, 250, 255), 16, 22)
        draw_person(p, w * 0.62, h * 1.0, 0.82, HERO, m=mouth("protagonist", t), face="calm", wind=t,
                    hands=[(-110, -330), (-260, -560)] if t >= M.TL["lines"]["q02"]["start"] else None)
        me_full(p, w * 0.24, h * 1.02, 0.7, face="normal", sweat=True)
        chapter_title(p, w, h, "CHAPTER 47", t, EV["ch47"])
        bubble(p, w, h, "q02", t, anchor=(w * 0.64, h * 0.43), pref=(w * 0.62, h * 0.26), maxw=560)

    def countdown(p, w, h, t):
        p.rect((0, 0, w, h), (232, 232, 238))
        chibi_me(p, w * 0.3, h * 0.96, 0.85, "deadpan", mouth("narrator", t))
        if t >= EV["three"]:
            g = spring(t - EV["three"], 18, 6)
            p.rrect((w * 0.58, h * 0.25, w * 0.95, h * 0.72), 20, (250, 246, 236), 6)
            p.text((w * 0.765, h * 0.33), "CH. 47", 50, INK)
            p.line([(w * 0.765, h * 0.38), (w * 0.765, h * 0.5)], (200, 30, 30), 8)
            p.poly([(w * 0.735, h * 0.48), (w * 0.795, h * 0.48), (w * 0.765, h * 0.53)], (200, 30, 30))
            p.text((w * 0.765, h * 0.6), "CH. 50", 64 * g, (200, 30, 30))
            p.occupied.append((w * 0.58, h * 0.25, w * 0.95, h * 0.72))
            sfx(p, w, h, "3 LEFT", w * 0.76, h * 0.15, 70, WHITE, -0.06, g, outline=(110, 20, 20), outline2=(225, 50, 50))

    return [Panel(1150, realm), Panel(820, countdown)], [(0, 0), (M.TL["lines"]["q03"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 2 — Crystal cave: a legendary sword for him... a rock for me. Ding! Rarity: Stone.
# ==========================================================================
def scene2_panels():
    def inherit(p, w, h, t):
        p.img.paste(bg_cave(w, h), (0, 0))
        draw_spirit(p, w * 0.58, h * 0.86, 0.9, t, mouth("ancient_spirit", t))
        draw_person(p, w * 0.22, h * 1.02, 0.78, HERO, face="calm", wind=t * 0.3,
                    hands=[(-110, -330), (120, -560)] if t >= EV["inherit"] else None)
        if t >= EV["inherit"] - 0.3:                                      # legendary sword
            k = ease((t - EV["inherit"] + 0.3) / 0.8)
            sx, sy = lerp(w * 0.5, w * 0.22 + 95, k), lerp(h * 0.42, h * 1.02 - 0.78 * 560, k)
            glow(p.img, p.k, sx, sy - 120, 260, (120, 230, 255), 0.9)
            p.poly([(sx - 10, sy), (sx + 10, sy), (sx + 8, sy - 300), (sx, sy - 340), (sx - 8, sy - 300)], (230, 250, 255), 4)
            p.rect((sx - 50, sy - 6, sx + 50, sy + 10), GOLD, 4)
            p.rect((sx - 9, sy + 10, sx + 9, sy + 80), (120, 60, 40), 3)
        bubble(p, w, h, "q04", t, anchor=(w * 0.6, h * 0.3), pref=(w * 0.62, h * 0.1), maxw=600)
        if t >= EV["inherit"]:
            sfx(p, w, h, "SHING", w * 0.2, h * 0.3, 80, (180, 245, 255), -0.1, spring(t - EV["inherit"]), outline=(20, 60, 90))

    def the_rock(p, w, h, t):
        p.img.paste(bg_cave(w, h), (0, 0))
        draw_spirit(p, w * 0.5, h * 0.9, 0.75, t, mouth("ancient_spirit", t))
        draw_person(p, w * 0.15, h * 1.02, 0.7, HERO, face="calm", hands=[(-110, -330), (120, -560)])
        got = t >= EV["this"]
        a = me_full(p, w * 0.82, h * 1.02, 0.72, face="shock" if got else "normal",
                    hands=[(-110, -330), (-180, -420)] if got else None, sweat=got)
        if got:
            rock(p, a["hand_r"][0], a["hand_r"][1] - 30)
        if t >= EV["ding"]:
            system_window(p, w * 0.3, h * 0.2, 560, 320, t, "q06", spring(t - EV["ding"], 14, 6))
        else:
            bubble(p, w, h, "q05", t, anchor=(w * 0.55, h * 0.4), pref=(w * 0.5, h * 0.12), maxw=520)
        if t >= EV["this"]:
            sfx(p, w, h, "PLOP", w * 0.82, h * 0.42, 64, (200, 200, 200), 0.1, spring(t - EV["this"]))
        if t >= EV["ding"]:
            sfx(p, w, h, "DING!", w * 0.78, h * 0.1, 96, (120, 210, 255), -0.1, spring(t - EV["ding"]), outline=(20, 40, 110))
        if t >= EV["stone2"]:
            sfx(p, w, h, "RARITY: STONE", w * 0.62, h * 0.55, 54, (210, 210, 210), 0.05, spring(t - EV["stone2"]),
                outline=(40, 40, 40))

    def thanks(p, w, h, t):
        p.rect((0, 0, w, h), (236, 236, 236))
        a = chibi_me(p, w * 0.34, h * 0.96, 0.88, "deadpan", mouth("narrator", t), hand=(w * 0.34 + 190, h * 0.96 - 230))
        rock(p, w * 0.34 + 200, h * 0.96 - 270, 40)
        p.rrect((w * 0.6, h * 0.3, w * 0.95, h * 0.55), 16, (250, 250, 250), 5)
        p.text((w * 0.775, h * 0.37), "ITEM: Stone", 38, INK, kind="bold")
        p.text((w * 0.775, h * 0.46), "★☆☆☆☆" if False else "Rarity: Stone", 34, (120, 120, 120), kind="bold")
        p.occupied.append((w * 0.6, h * 0.3, w * 0.95, h * 0.55))

    return ([Panel(1150, inherit), Panel(1150, the_rock), Panel(780, thanks)],
            [(0, 0), (M.TL["lines"]["q05"]["start"] - 0.4, 1), (M.TL["lines"]["q07"]["start"] - 0.2, 2)])


# ==========================================================================
# SCENE 3 — Spirit beast. Slow-mo hero. I panic-throw the rock: BONK BONK BONK... in the eye.
# ==========================================================================
def scene3_panels():
    def beast(p, w, h, t):
        p.img.paste(bg_cave(w, h), (0, 0))
        u = t - EV["roar"]
        draw_beast(p, w * 0.55, h * 0.55, 0.95, t)
        focus_lines(p, w, h, w * 0.55, h * 0.45, 330, 121, 90, INK, 120)
        k = clamp(u / 2.6)                                               # slow-motion leap
        hx, hy = lerp(w * 0.12, w * 0.3, k), h * 1.02 - math.sin(k * math.pi) * 260
        for j in range(3):                                               # afterimages
            draw_person(p, hx - (j + 1) * 30, hy + j * 10, 0.7, dict(HERO, robe=(255, 255, 255)), face="calm",
                        tilt=-0.25, hands=[(-110, -330), (250, -620)]) if j == 2 else None
        draw_person(p, hx, hy, 0.7, HERO, face="determined", tilt=-0.25, hands=[(-110, -330), (250, -620)], wind=t)
        if u > 0:
            sfx(p, w, h, "ROAAAR", w * 0.5, h * 0.08, 110, (120, 240, 255), -0.06, spring(u), outline=(10, 30, 50))
        if u > 0.8:
            sfx(p, w, h, "slow-mo...", w * 0.8, h * 0.93, 44, WHITE, 0.0, 1.0, outline=(30, 30, 40))

    def bonk(p, w, h, t):
        p.img.paste(bg_cave(w, h), (0, 0))
        hit = t >= EV["aim"]
        fall = clamp((t - EV["aim"] - 0.3) / 0.9) if hit else 0
        draw_beast(p, w * 0.72, h * 0.42, 0.62, t, fall=fall, eye_hit=hit)
        thrown = t >= EV["throw"]
        a = me_full(p, w * 0.2, h * 1.02, 0.72, m=mouth("narrator", t), face="shock",
                    hands=[(-110, -330), (150, -650)] if thrown else [(-110, -330), (100, -420)], sweat=True)
        path = [a["hand_r"], (w * 0.05, h * 0.25), (w * 0.95, h * 0.15), (w * 0.4, h * 0.05), (w * 0.72 + 41, h * 0.42 - 87)]
        times = [EV["throw"], EV["bonk1"], EV["bonk2"], EV["bonk3"], EV["aim"]]
        if thrown and not hit:
            j = max(i for i in range(4) if t >= times[i])
            u = (t - times[j]) / (times[j + 1] - times[j])
            rx, ry = lerp(path[j][0], path[j + 1][0], u), lerp(path[j][1], path[j + 1][1], u)
            for q in range(1, 4):                                          # motion trail
                rq = max(0.0, u - q * 0.08)
                p.el(lerp(path[j][0], path[j + 1][0], rq), lerp(path[j][1], path[j + 1][1], rq), 10, 10, (200, 200, 200, 90))
            rock(p, rx, ry, 24)
        elif not thrown:
            rock(p, a["hand_r"][0], a["hand_r"][1] - 24, 24)
        for i, key in enumerate(("bonk1", "bonk2", "bonk3")):
            if t >= EV[key]:
                bx, by = path[i + 1]
                sfx(p, w, h, "BONK!", bx, by + 60, 70, (255, 230, 80), 0.2 * (i - 1), spring(t - EV[key], 20, 7))
        if hit:
            g = spring(t - EV["aim"], 20, 7)
            M.P(p.img, p.k).poly(M.star(path[-1][0], path[-1][1], 90 * g, 40 * g, 8), (255, 240, 120), 5)
            sfx(p, w, h, "BONK!!", w * 0.6, h * 0.75, 130, (255, 120, 60), -0.1, g)

    def impressed(p, w, h, t):
        p.img.paste(M.bg_courtyard(w, h, "day").resize(p.img.size), (0, 0)) if False else p.rect((0, 0, w, h), (255, 240, 205))
        sparkles(p, w, h, 131, t, (255, 210, 90), 18, 30)
        draw_person(p, w * 0.62, h * 1.25, 1.35, HERO, m=mouth("protagonist", t), face="calm", wind=t)
        chibi_me(p, w * 0.2, h * 0.97, 0.6, "whisper" if t >= M.TL["lines"]["q10"]["start"] else "shock",
                 mouth("narrator", t), sweat=True)
        bubble(p, w, h, "q09", t, anchor=(w * 0.6, h * 0.36), pref=(w * 0.55, h * 0.13), maxw=620)

    return ([Panel(1150, beast), Panel(1150, bonk), Panel(1000, impressed)],
            [(0, 0), (EV["throw"] - 0.5, 1), (EV["impressed"] - 0.3, 2)])


# ==========================================================================
# SCENE 4 — CHAPTER 50. The Young Master's dark aura. "Of course. Of COURSE."
# ==========================================================================
def scene4_panels():
    def villain(p, w, h, t):
        p.vgrad((0, 0, w, h), (40, 20, 50), (90, 60, 110), 20)
        flare = 1 + (0.8 * max(0, 1 - (t - EV["kill"]) / 0.8) if t >= EV["kill"] else 0)
        for i in range(10):                                               # dark flames
            a = i / 10 * 2 * math.pi + t
            fx, fy = w * 0.62 + math.cos(a) * 200 * flare, h * 0.6 + math.sin(a) * 300
            p.poly([(fx - 40, fy + 60), (fx + 40, fy + 60), (fx + math.sin(t * 6 + i) * 30, fy - 160 * flare)], (40, 0, 60, 160))
        glow(p.img, p.k, w * 0.62, h * 0.6, 420 * flare, (110, 30, 160), 0.8)
        if t >= EV["kill"]:
            focus_lines(p, w, h, w * 0.62, h * 0.45, 260, 141, 110, (0, 0, 0), 200)
        draw_person(p, w * 0.62, h * 1.0, 0.95, YM, m=mouth("young_master", t), face="laugh" if mouth("young_master", t) > 0.3 else "smug",
                    flip=-1, hands=[(-110, -330), (280, -560)], aura=(120, 40, 170))
        me_full(p, w * 0.14, h * 1.0, 0.55, face="shock", sweat=True)
        chapter_title(p, w, h, "CHAPTER 50", t, EV["ch50"])
        bubble(p, w, h, "q11", t, anchor=(w * 0.5, h * 0.42), pref=(w * 0.42, h * 0.27), maxw=620)
        if t >= EV["kill"]:
            sfx(p, w, h, "KILL", w * 0.85, h * 0.3, 100, (200, 40, 60), 0.12, spring(t - EV["kill"]))

    def ofcourse(p, w, h, t):
        p.rect((0, 0, w, h), (232, 232, 238) if t < EV["course2"] else (255, 220, 220))
        panic = t >= EV["course2"]
        if panic:
            focus_lines(p, w, h, w * 0.32, h * 0.55, 220, 151, 90, (220, 30, 30), 120)
        chibi_me(p, w * 0.32, h * 0.96, 0.9, "panic" if panic else "deadpan", mouth("narrator", t), sweat=panic)
        if panic:
            sfx(p, w, h, "OF COURSE!!", w * 0.7, h * 0.2, 80, WHITE, -0.08, spring(t - EV["course2"], 18, 6),
                outline=(140, 10, 10), outline2=(220, 30, 30))

    return [Panel(1150, villain), Panel(820, ofcourse)], [(0, 0), (M.TL["lines"]["q12"]["start"] - 0.2, 1)]


# ==========================================================================
# SCENE 5 — Time freezes. Everything grey... except me and a maid with a mop.
# ==========================================================================
def scene5_panels():
    def frozen(p, w, h, t):
        p.vgrad((0, 0, w, h), (40, 20, 50), (90, 60, 110), 20)
        glow(p.img, p.k, w * 0.7, h * 0.6, 420, (110, 30, 160), 0.8)
        draw_person(p, w * 0.78, h * 1.0, 0.8, YM, face="laugh", flip=-1, hands=[(-110, -330), (280, -560)])
        draw_person(p, w * 0.5, h * 1.0, 0.7, HERO, face="determined")
        if t >= EV["freeze"]:
            grey_out(p)
        me_full(p, w * 0.2, h * 1.0, 0.6, m=mouth("narrator", t), face="shock", sweat=True)
        u = t - EV["freeze"] - 0.5
        gx = lerp(-150, w * 0.42, ease(u / 1.4))
        if u > 0:
            draw_maid(p, gx, h * 1.0, 0.68, m=mouth("stranger_girl", t), face="sleepy" if mouth("stranger_girl", t) < 0.1 else "normal")
        if t >= EV["freeze"]:
            sfx(p, w, h, "TIME STOPPED", w * 0.5, h * 0.08, 74, (220, 220, 230), 0.0, spring(t - EV["freeze"]), outline=(40, 40, 50))
        bubble(p, w, h, "q13", t, anchor=(gx + 20, h * 0.45), pref=(w * 0.5, h * 0.25), maxw=560)

    def earth(p, w, h, t):
        p.vgrad((0, 0, w, h), (150, 150, 155), (110, 110, 115), 10)
        me_full(p, w * 0.24, h * 1.06, 0.95, m=mouth("narrator", t), face="shock", sweat=True)
        draw_maid(p, w * 0.72, h * 1.06, 0.95, m=mouth("stranger_girl", t), face="sleepy", flip=-1)
        bubble(p, w, h, "q15", t, anchor=(w * 0.7, h * 0.36), pref=(w * 0.62, h * 0.13), maxw=560)
        if t >= EV["earth"]:
            sfx(p, w, h, "EARTH?!", w * 0.25, h * 0.15, 80, (120, 200, 255), -0.08, spring(t - EV["earth"]), outline=(20, 40, 90))
        if t >= EV["twelve"]:
            sfx(p, w, h, "CH. 12", w * 0.8, h * 0.62, 70, WHITE, 0.1, spring(t - EV["twelve"]), outline=(110, 20, 20),
                outline2=(225, 50, 50))
        if t >= EV["sequel"]:
            sfx(p, w, h, "(OF THE SEQUEL)", w * 0.62, h * 0.72, 46, (240, 240, 240), 0.06, spring(t - EV["sequel"]),
                outline=(40, 40, 50))

    return [Panel(1150, frozen), Panel(1100, earth)], [(0, 0), (M.TL["lines"]["q14"]["start"] - 0.3, 1)]


# ==========================================================================
# SCENE 6 — "Want to survive this story together?" "...Yeah." CRACK. Part 4.
# ==========================================================================
def scene6_panels():
    def deal(p, w, h, t):
        p.vgrad((0, 0, w, h), (150, 150, 155), (110, 110, 115), 10)
        shake_hand = t >= EV["yeah"]
        a = me_full(p, w * 0.28, h * 1.04, 0.92, m=mouth("narrator", t), face="normal",
                    hands=[(-110, -330), (200, -420)] if shake_hand else None, sweat=not shake_hand)
        draw_maid(p, w * 0.72, h * 1.04, 0.92, m=mouth("stranger_girl", t), face="calm", flip=-1,
                  hands=[(-110, -330), (200 if t >= EV["hand"] else 110, -420 if t >= EV["hand"] else -330)])
        bubble(p, w, h, "q16", t, anchor=(w * 0.72, h * 0.33), pref=(w * 0.6, h * 0.12), maxw=560)
        if t >= EV["crack"]:                                              # the frozen world cracks like glass
            u = t - EV["crack"]
            cx, cy = w * 0.5, h * 0.45
            for i in range(16):
                ang = i / 16 * 2 * math.pi + hash01(i, 5)
                L = min(1.0, u / 0.6) * (500 + 300 * hash01(i, 6))
                pts = [(cx, cy)]
                for j in range(1, 5):
                    pts.append((cx + math.cos(ang + (hash01(i, j) - 0.5) * 0.3) * L * j / 4,
                                cy + math.sin(ang + (hash01(i, j) - 0.5) * 0.3) * L * j / 4))
                p.line(pts, (250, 250, 255), 5)
                p.line(pts, INK, 2)
            sfx(p, w, h, "CRACK", w * 0.5, h * 0.08, 120, (230, 240, 255), -0.06, spring(u), outline=(30, 40, 60))

    def tbc(p, w, h, t):
        p.img.paste(bg_cave(w, h), (0, 0))
        for i in range(14):                                               # shards
            x, y = hash01(i, 1) * w, (hash01(i, 2) * h + t * 80) % h
            p.poly([(x, y), (x + 40, y + 10), (x + 10, y + 60)], (220, 240, 255, 150), 2)
        u = t - EV["tbc"]
        a = me_full(p, w * 0.36, h * 1.06, 1.0, face="shock", hands=[(-110, -330), (-170, -560)], sweat=True)
        rock(p, a["hand_r"][0], a["hand_r"][1] - 30, 30)
        draw_maid(p, w * 0.66, h * 1.06, 1.0, face="sleepy", flip=-1, hands=[(-110, -330), (-60, -540)])
        sfx(p, w, h, "TO BE CONTINUED...", w / 2, h * 0.1, 92, WHITE, -0.04, spring(u), outline=(20, 20, 30), outline2=GOLD)
        sfx(p, w, h, "PART 4", w / 2, h * 0.24, 130, (255, 90, 90), -0.04, spring(u - 0.3), outline=(20, 20, 30), outline2=WHITE)

    return [Panel(1150, deal), Panel(1150, tbc)], [(0, 0), (EV["tbc"] - 0.5, 1)]


SCENES = {0: scene0_panels, 1: scene1_panels, 2: scene2_panels, 3: scene3_panels, 4: scene4_panels,
          5: scene5_panels, 6: scene6_panels}


# ==========================================================================
# Camera + compositing: full panels always on screen, crossfades between scenes (no empty frames)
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
        return pn.y + pn.h - 1250          # panel bottom sits just above the caption; the previous panel fills the top

    y = target(cams[0][1])
    for j in range(1, len(cams)):
        ct = cams[j][0] + (sc["start"] if n == 0 else 0)
        if t >= ct:
            y = lerp(y, target(cams[j][1]), ease((t - ct) / (0.35 if n == 0 else 0.6)))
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
        p.text((540, 1640), "I Got Transported Into a Manhua... PART 3", 40, GOLD + (int(255 * a),), kind="black")


def render_frame(i):
    t = i / FPS
    scenes = M.TL["scenes"]
    n = next((s["scene"] for s in scenes if s["start"] <= t < s["end"]), scenes[-1]["scene"])
    img = render_scene(n, t)
    # crossfade into the next scene during the last 0.35 s (both are full panels)
    nxt = n + 1
    if nxt in EV["scene"]:
        b = EV["scene"][nxt]["start"]
        if b - 0.35 <= t < b:
            img = Image.blend(img, render_scene(nxt, b), ease((t - (b - 0.35)) / 0.35))
    for key, amp in (("aim", 26), ("kill", 22), ("crack", 30), ("course2", 14), ("roar", 18)):
        u = t - EV[key]
        if 0 <= u < 0.3:
            d = amp * (1 - u / 0.3) * M.SO
            img = ImageChops.offset(img, int((hash01(i, 1) - 0.5) * 2 * d), int((hash01(i, 2) - 0.5) * 2 * d))
    for key in ("ding", "aim", "freeze", "crack", "inherit"):
        u = t - EV[key]
        if 0 <= u < 0.15:
            img = Image.blend(img, Image.new("RGB", img.size, WHITE), 0.6 * (1 - u / 0.15))
    overlay(img, t)
    caption(img, t)
    return img.tobytes()


def _init(w, h, tl, ev):
    global EV
    EV = ev
    Q.EV = ev
    M._init(w, h, tl, ev)


def ensure_recap_frames():
    os.makedirs(os.path.join(HERE, ".cache"), exist_ok=True)
    for ts in RECAP_TIMES:
        out = os.path.join(HERE, ".cache", f"p2recap_{ts}.png")
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ts, "-i", os.path.join(HERE, "manhua_extra_part2.mp4"),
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
    ap.add_argument("--sheet", action="store_true", help="contact sheet (one frame every 2 s) and exit")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage, failed = A3.generate_all()
    tl = A3.build_timeline()
    A3.save_timings(tl)
    M.TL = tl
    EV = compute_events()
    ensure_recap_frames()
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache", "part3_contact_sheet.png"))
        return
    wav = os.path.join(HERE, "manhua_extra_part3_mix.wav")
    A3.build_mix(tl, EV, failed, wav)
    for s in tl["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<30} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (part 3):", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "manhua_extra_part3_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "manhua_extra_part3.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
