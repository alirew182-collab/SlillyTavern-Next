#!/usr/bin/env python3
"""
"I Got Transported Into a Manhua... But I'm Not the Main Character"  (~80 s, vertical webtoon)

VOICE FIRST:  audio_pipeline.py generates every voice line / SFX with ElevenLabs (cached in ./audio),
then the timeline is built from the real clip lengths and word timestamps (timings.json).
This file draws the webtoon around that timeline:
  * panels with borders scroll down like a real webtoon (camera follows the story beats)
  * subtitles appear word by word (narration = dark caption boxes, dialogue = speech bubbles)
  * mouths open/close from each speaker's voice amplitude
  * big moments (aura blast, scream, slap ...) are pinned to the exact trigger word

Usage:
  export ELEVENLABS_API_KEY=...         # read from the environment only
  python3 manhua_extra.py               # audio (cached) -> 720p preview -> 1080x1920 final
  python3 manhua_extra.py --preview | --final
"""
import argparse
import functools
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
SS = 2                      # supersampling for clean line art

PAPER = (244, 240, 230)
INK = (22, 20, 26)
WHITE = (255, 255, 255)
SKIN = (255, 222, 196)
GOLD = (255, 205, 70)

# runtime
OUT_W, OUT_H, SD, SO = BASE_W, BASE_H, 1.0, 1.0
TL, EV = None, None


# ==========================================================================
# Generic helpers
# ==========================================================================
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def lerpc(c1, c2, k):
    return tuple(int(lerp(c1[i], c2[i], k)) for i in range(3))


def ease(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


def spring(u, f=16.0, d=6.0):
    return 0.0 if u <= 0 else 1 - math.exp(-d * u) * math.cos(f * u)


def hash01(*v):
    h = 0
    for x in v:
        h = (h * 1000003 + int(x) * 2654435761 + 11) & 0xFFFFFFFF
    h ^= h >> 15
    h = (h * 2246822519) & 0xFFFFFFFF
    h ^= h >> 13
    return (h & 0xFFFFFF) / float(0x1000000)


def ell(cx, cy, rx, ry, n=36, a0=0.0, a1=2 * math.pi):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def bez(p0, p1, p2, n=14):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


def star(cx, cy, r1, r2, n=4, rot=0.0):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(rot + i * math.pi / n),
             cy + (r1 if i % 2 == 0 else r2) * math.sin(rot + i * math.pi / n)) for i in range(2 * n)]


def rotp(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


@functools.lru_cache(maxsize=96)
def font(px, kind="black"):
    f = {"black": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
         "bold": "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf",
         "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"}[kind]
    if not os.path.exists(f):
        f = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(f, max(6, int(px)))


class P:
    """Scaled drawing wrapper. Shapes take an optional ink outline (manhua line art)."""

    def __init__(self, img, k):
        self.img, self.k = img, k
        self.d = ImageDraw.Draw(img, "RGBA")
        self.blur = []            # regions to blur (Disciple 47's face)

    def _p(self, pts):
        return [(x * self.k, y * self.k) for x, y in pts]

    def _w(self, w):
        return max(1, int(round(w * self.k)))

    def poly(self, pts, fill=None, ol=0.0, oc=INK):
        if ol > 0.3:
            self.d.polygon(self._p(pts), fill=fill, outline=oc, width=self._w(ol))
        else:
            self.d.polygon(self._p(pts), fill=fill)

    def el(self, cx, cy, rx, ry, fill=None, ol=0.0, oc=INK):
        self.poly(ell(cx, cy, rx, ry, 40), fill, ol, oc)

    def rect(self, box, fill=None, ol=0.0, oc=INK):
        x0, y0, x1, y1 = box
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, ol, oc)

    def rrect(self, box, r, fill=None, ol=0.0, oc=INK):
        x0, y0, x1, y1 = [v * self.k for v in box]
        self.d.rounded_rectangle([min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)], radius=r * self.k, fill=fill,
                                 outline=oc if ol > 0.3 else None, width=self._w(ol) if ol > 0.3 else 0)

    def line(self, pts, fill, w, cap=True):
        pp = self._p(pts)
        self.d.line(pp, fill=fill, width=self._w(w), joint="curve")
        if cap and w * self.k > 3:
            r = w * self.k / 2
            for x, y in (pp[0], pp[-1]):
                self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def text(self, xy, s, size, fill, stroke=0, sfill=INK, anchor="mm", kind="black"):
        self.d.text((xy[0] * self.k, xy[1] * self.k), s, fill=fill, font=font(size * self.k, kind), anchor=anchor,
                    stroke_width=int(round(stroke * self.k)), stroke_fill=sfill)

    def vgrad(self, box, top, bot, steps=40):
        x0, y0, x1, y1 = box
        for i in range(steps):
            k = i / (steps - 1)
            self.rect((x0, y0 + (y1 - y0) * i / steps, x1, y0 + (y1 - y0) * (i + 1) / steps + 1), lerpc(top, bot, k))


def glow(img, k, cx, cy, r, color, strength=1.0):
    """Additive radial glow (auras, light)."""
    rp = max(2, int(r * k))
    y, x = np.ogrid[-rp:rp + 1, -rp:rp + 1]
    a = np.clip(1 - np.sqrt(x * x + y * y) / rp, 0, 1) ** 2 * strength
    spr = Image.fromarray((a[..., None] * np.array(color, np.float32)).clip(0, 255).astype(np.uint8))
    x0, y0 = int(cx * k) - rp, int(cy * k) - rp
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(img.width, x0 + spr.width), min(img.height, y0 + spr.height)
    if ax1 > ax0 and ay1 > ay0:
        reg = img.crop((ax0, ay0, ax1, ay1))
        img.paste(ImageChops.add(reg, spr.crop((ax0 - x0, ay0 - y0, ax1 - x0, ay1 - y0))), (ax0, ay0))


def sfx_text(img, k, text, cx, cy, size, fill, rot=0.0, scale=1.0, outline=INK, outline2=WHITE):
    """Manhua sound-effect lettering: double outline, rotated, springy scale."""
    if scale <= 0.02:
        return
    f = font(size * k * scale, "black")
    w = int(f.getlength(text) + size * k * scale * 0.8)
    h = int(size * k * scale * 1.8)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2), text, font=f, anchor="mm", fill=outline2, stroke_width=int(size * k * scale * 0.16),
           stroke_fill=outline2)
    d.text((w / 2, h / 2), text, font=f, anchor="mm", fill=fill, stroke_width=int(size * k * scale * 0.08),
           stroke_fill=outline)
    im = im.rotate(math.degrees(rot), resample=Image.BICUBIC, expand=True)
    img.paste(im, (int(cx * k - im.width / 2), int(cy * k - im.height / 2)), im)


def focus_lines(p, w, h, cx, cy, inner, seed, n=110, col=INK, alpha=255):
    """Radial manhua focus lines from the panel edge toward (cx, cy)."""
    for i in range(n):
        a = (i + hash01(seed, i)) / n * 2 * math.pi
        r0 = inner * (1 + 0.35 * hash01(seed, i, 2))
        wid = 0.006 + 0.012 * hash01(seed, i, 3)
        R = 2200
        p.poly([(cx + math.cos(a) * r0, cy + math.sin(a) * r0),
                (cx + math.cos(a - wid) * R, cy + math.sin(a - wid) * R),
                (cx + math.cos(a + wid) * R, cy + math.sin(a + wid) * R)], col + (alpha,))


def speed_lines(p, w, h, seed, t, col=INK, n=40, vertical=False):
    for i in range(n):
        y = (hash01(seed, i) * h + t * 900 * (0.5 + hash01(seed, i, 1))) % h
        L = 120 + 380 * hash01(seed, i, 2)
        x = hash01(seed, i, 3) * w
        wd = 2 + 5 * hash01(seed, i, 4)
        if vertical:
            p.line([(x, y), (x, y - L)], col + (170,), wd, cap=False)
        else:
            p.line([(y * w / h, x * h / w), (y * w / h - L, x * h / w)], col + (170,), wd, cap=False)


def sparkles(p, w, h, seed, t, col=(255, 240, 160), n=16, size=26):
    for i in range(n):
        ph = (t * 0.9 + hash01(seed, i)) % 1.0
        x, y = hash01(seed, i, 1) * w, hash01(seed, i, 2) * h
        r = size * math.sin(ph * math.pi)
        if r > 2:
            p.poly(star(x, y - ph * 60, r, r * 0.22, 4, 0), col)


# ==========================================================================
# Lip sync + timing helpers (from timings.json data)
# ==========================================================================
def mouth(speaker, t):
    """Mouth opening 0..1 from the speaker's voice amplitude at absolute time t."""
    for L in TL["lines"].values():
        if L["speaker"] == speaker and L["start"] <= t < L["start"] + L["duration"]:
            i = int((t - L["start"]) * FPS)
            env = L["mouth"]
            return env[i] if i < len(env) else 0.0
    return 0.0


def W(lid, word, which="start"):
    return AP.word_at(TL, lid, word, which)


def compute_events():
    L = TL["lines"]
    sc = {s["scene"]: s for s in TL["scenes"]}
    ev = {
        "cool": W("l01", "Cool"),
        "system": W("l02", "System"), "status": W("l02", "Status"), "grandpa": W("l02", "Grandpa"),
        "crow": L["l02"]["start"] + L["l02"]["duration"] + 0.5,
        "x1": W("l03", "system"), "x2": W("l03", "cheat"), "x3": W("l03", "bloodline"),
        "fate": W("l04", "fate"), "main": W("l05", "main"), "guy": W("l05", "guy"), "tag47": W("l05", "Forty"),
        "laugh": L["l06"]["start"], "blast": W("l06", "offend"),
        "shout": W("l08", "Impossible"), "slap": W("l09", "say"),
        "chapter3": W("l10", "three"), "ch2": W("l10", "two"),
        "run": L["l11"]["start"] - 0.6, "noodle": W("l11", "noodle"),
    }
    ev["impact"] = ev["blast"] + 0.55
    ev["tbc"] = L["l11"]["start"] + L["l11"]["duration"] + 0.6
    ev["scene"] = sc
    return ev


# ==========================================================================
# Characters
# ==========================================================================
ME = dict(robe=(150, 160, 175), robe2=(120, 130, 148), trim=(90, 100, 120), hair="bun", eye=(90, 70, 50))
HERO = dict(robe=(250, 250, 245), robe2=(225, 222, 210), trim=GOLD, hair="ponytail", eye=(230, 170, 40))
YM = dict(robe=(140, 60, 170), robe2=(105, 40, 135), trim=(255, 200, 80), hair="crown", eye=(150, 60, 190))
EXTRA = [dict(robe=(150, 160, 175), robe2=(120, 130, 148), trim=(90, 100, 120), hair="bun", eye=(60, 50, 40)),
         dict(robe=(170, 180, 160), robe2=(140, 150, 130), trim=(100, 110, 90), hair="bun", eye=(60, 50, 40))]


def sleeve(p, sx, sy, hx, hy, col, ol, s):
    dx, dy = hx - sx, hy - sy
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    w0, w1 = 26 * s, 46 * s
    p.poly([(sx + nx * w0, sy + ny * w0), (hx + nx * w1, hy + ny * w1), (hx - nx * w1, hy - ny * w1),
            (sx - nx * w0, sy - ny * w0)], col, ol)
    p.el(hx + dx / L * 16 * s, hy + dy / L * 16 * s, 17 * s, 17 * s, SKIN, ol * 0.8)


def draw_person(p, x, y, s, look, m=0.0, face="normal", hands=None, tilt=0.0, blur=None, flip=1, wind=0.0,
                aura=None, back=False):
    """Manhua-style cultivator. (x,y)=feet, s=1 → ~760 px tall. m = mouth opening (lip sync).
    face: normal/smug/laugh/shock/calm/determined/sleepy. blur: None|'face'|'body'."""
    sx = s * flip
    ca, sa = math.cos(tilt), math.sin(tilt)

    def T(lx, ly):
        X, Y = lx * sx, ly * s
        return (x + X * ca - Y * sa, y + X * sa + Y * ca)

    def TP(pts):
        return [T(a, b) for a, b in pts]

    ol = 4.5 * s
    hair_col = (30, 26, 34)
    # long hair behind (hero ponytail streams in the wind)
    if look["hair"] == "ponytail":
        sw = math.sin(wind * 3) * 30
        p.poly(TP([(-10, -720), (12, -720), (60 + sw, -560), (90 + sw * 1.5, -380), (40 + sw, -420), (0, -600)]), hair_col, ol)
    if look["hair"] == "crown":
        p.poly(TP([(-52, -650), (52, -650), (60, -520), (-60, -520)]), hair_col, ol)
    # robe
    hem = math.sin(wind * 4) * 18
    p.poly(TP([(-72, -575), (72, -575), (108 + hem, -15), (122 + hem, 0), (-122 + hem, 0), (-108 + hem, -15)]), look["robe"], ol)
    p.poly(TP([(-72, -575), (-14, -575), (-8 + hem * 0.5, 0), (-122 + hem, 0), (-108 + hem, -15)]), look["robe2"], ol)
    p.poly(TP([(-16, -575), (16, -575), (14, -380), (-14, -380)]), WHITE)
    p.poly(TP([(-30, -585), (0, -500), (30, -585), (16, -585), (0, -530), (-16, -585)]), look["trim"], ol * 0.6)
    p.poly(TP([(-86, -395), (86, -395), (84, -355), (-84, -355)]), look["trim"], ol)
    p.poly(TP([(10, -360), (30, -360), (40 + hem, -250), (22 + hem, -255)]), look["trim"], ol * 0.7)
    for i in (-1, 1):
        p.el(*T(i * 40, -4), 30 * s, 12 * s, INK)
    # arms
    hands = hands or [(-120, -330), (120, -330)]
    for i, side in enumerate((-1, 1)):
        shx, shy = T(side * 66, -555)
        hx, hy = T(*hands[i])
        sleeve(p, shx, shy, hx, hy, look["robe"] if side > 0 else look["robe2"], ol, s)
    # head
    p.poly(TP([(-14, -610), (14, -610), (16, -570), (-16, -570)]), SKIN, ol * 0.6)
    hc = T(0, -650)
    p.poly(TP(ell(0, -650, 46, 56, 36)), SKIN, ol)
    p.poly(TP(ell(-46, -648, 8, 13, 10)), SKIN, ol * 0.6)
    p.poly(TP(ell(46, -648, 8, 13, 10)), SKIN, ol * 0.6)
    if back:
        p.poly(TP(ell(0, -656, 50, 58, 36)), hair_col, ol)
    else:
        # face
        ey = -652
        for side in (-1, 1):
            ex = side * 19
            if face in ("laugh", "sleepy"):
                p.line(TP(bez((ex - 12, ey + 2), (ex, ey - 8 if face == "laugh" else ey + 6), (ex + 12, ey + 2))), INK, 3.5 * s)
            elif face == "shock":
                p.poly(TP(ell(ex, ey, 11, 13, 16)), WHITE, 3 * s)
                p.poly(TP(ell(ex, ey, 3, 3, 8)), INK)
            else:
                p.poly(TP([(ex - 14, ey), (ex - 4, ey - 7), (ex + 13, ey - 3), (ex + 6, ey + 6), (ex - 8, ey + 6)]), WHITE, 2.5 * s)
                p.poly(TP(ell(ex + 1, ey, 6, 7, 12)), look["eye"])
                p.poly(TP(ell(ex + 1, ey, 3, 3.5, 8)), INK)
                p.poly(TP(ell(ex + 3, ey - 3, 1.6, 1.6, 6)), WHITE)
            by = ey - 18
            if face in ("determined", "calm") or (face == "smug" and side > 0):
                pts = [(ex - 12, by - 4), (ex + 12, by + 4)] if side < 0 else [(ex - 12, by + 4), (ex + 12, by - 4)]
            elif face == "smug":
                pts = [(ex - 12, by - 2), (ex + 12, by - 11)]
            else:
                pts = [(ex - 12, by), (ex + 12, by - 2)]
            p.line(TP(pts), INK, 3.5 * s)
        p.line(TP([(0, -640), (-3, -625), (2, -622)]), (200, 150, 130), 2 * s)
        # mouth (lip sync)
        my = -606
        if face == "laugh":
            mm = max(m, 0.55)
            p.poly(TP(ell(0, my, 16 + 6 * mm, 4 + 16 * mm, 20, 0, math.pi) + [(16 + 6 * mm, my - 2), (-16 - 6 * mm, my - 2)]),
                   (120, 30, 40), 2.5 * s)
            p.poly(TP([(-12, my - 2), (12, my - 2), (12, my + 4), (-12, my + 4)]), WHITE)
        elif m > 0.08:
            p.poly(TP(ell(0, my, 7 + 6 * m, 2 + 10 * m, 16)), (120, 30, 40), 2.5 * s)
        elif face == "smug":
            p.line(TP(bez((-12, my + 2), (2, my + 4), (14, my - 5))), INK, 3 * s)
        elif face == "shock":
            p.poly(TP(ell(0, my, 6, 9, 12)), (120, 30, 40), 2.5 * s)
        else:
            p.line(TP([(-9, my), (9, my)]), INK, 3 * s)
        # hair front
        if look["hair"] == "bun":
            p.poly(TP(ell(0, -662, 50, 50, 24, math.pi, 2 * math.pi) + [(48, -640), (30, -662), (0, -672), (-30, -662), (-48, -640)]),
                   hair_col, ol)
            p.poly(TP(ell(0, -720, 22, 18, 16)), hair_col, ol)
        elif look["hair"] == "ponytail":
            p.poly(TP(ell(0, -664, 52, 52, 24, math.pi, 2 * math.pi) + [(52, -600), (40, -640), (18, -650), (24, -615),
                                                                        (2, -660), (-18, -620), (-26, -655), (-44, -630), (-52, -600)]),
                   hair_col, ol)
            p.poly(TP([(-8, -722), (8, -722), (10, -705), (-10, -705)]), GOLD, ol * 0.6)
        elif look["hair"] == "crown":
            p.poly(TP(ell(0, -664, 50, 50, 24, math.pi, 2 * math.pi) + [(50, -630), (20, -662), (-20, -662), (-50, -630)]),
                   hair_col, ol)
            p.poly(TP([(-22, -712), (-14, -745), (0, -725), (14, -745), (22, -712)]), GOLD, ol * 0.7)
            p.poly(TP(ell(0, -722, 6, 6, 8)), (90, 220, 170))
    if aura:
        glow(p.img, p.k, hc[0], hc[1] + 250 * s, 420 * s, aura, 0.5)
    if blur == "face":
        p.blur.append((hc[0] - 70 * s, hc[1] - 90 * s, hc[0] + 70 * s, hc[1] + 80 * s, 9 * s))
    elif blur == "body":
        p.blur.append((x - 160 * s, y - 800 * s, x + 160 * s, y + 20 * s, 14 * s))
    return dict(head=hc, hand_l=T(*hands[0]), hand_r=T(*hands[1]))


def draw_chibi(p, x, y, s, expr="normal", m=0.0, look=ME, hand=None, blush=False, sweat=False):
    """Comedic chibi reaction: huge head, tiny body. expr: smug/deadpan/sigh/panic/whisper/shock/determined/happy."""
    ol = 6 * s
    hc = (x, y - 330 * s)
    # body
    p.poly([(x - 80 * s, y - 170 * s), (x + 80 * s, y - 170 * s), (x + 110 * s, y), (x - 110 * s, y)], look["robe"], ol)
    p.poly([(x - 20 * s, y - 170 * s), (x + 20 * s, y - 170 * s), (x + 14 * s, y - 60 * s), (x - 14 * s, y - 60 * s)], WHITE)
    p.rect((x - 90 * s, y - 95 * s, x + 90 * s, y - 70 * s), look["trim"], ol * 0.7)
    for side in (-1, 1):
        hx, hy = (x + side * 120 * s, y - 70 * s) if not (hand and side == 1) else hand
        sleeve(p, x + side * 70 * s, y - 160 * s, hx, hy, look["robe"], ol * 0.8, s * 0.9)
    # head
    p.el(hc[0], hc[1], 165 * s, 150 * s, SKIN, ol)
    hair = (30, 26, 34)
    p.poly(ell(hc[0], hc[1] - 10 * s, 170 * s, 150 * s, 24, math.pi, 2 * math.pi) +
           [(hc[0] + 168 * s, hc[1] + 10 * s), (hc[0] + 110 * s, hc[1] - 60 * s), (hc[0] + 50 * s, hc[1] - 30 * s),
            (hc[0] - 10 * s, hc[1] - 75 * s), (hc[0] - 70 * s, hc[1] - 35 * s), (hc[0] - 168 * s, hc[1] + 10 * s)], hair, ol)
    p.el(hc[0], hc[1] - 170 * s, 50 * s, 40 * s, hair, ol)
    ex, ey = 62 * s, hc[1] + 25 * s
    for side in (-1, 1):
        cx = hc[0] + side * ex
        if expr in ("smug", "happy"):
            p.line(bez((cx - 30 * s, ey + 8 * s), (cx, ey - 22 * s), (cx + 30 * s, ey + 8 * s)), INK, 9 * s)
        elif expr in ("deadpan", "sigh"):
            p.line([(cx - 32 * s, ey), (cx + 32 * s, ey)], INK, 9 * s)
            if expr == "sigh":
                p.line([(cx - 30 * s, ey + 12 * s), (cx + 30 * s, ey + 12 * s)], INK, 4 * s)
        elif expr == "panic":
            pts = [(cx + math.cos(a) * a * 3.2 * s, ey + math.sin(a) * a * 3.2 * s) for a in np.linspace(0, 4 * math.pi, 40)]
            p.line(pts, INK, 5 * s)
        elif expr == "whisper":
            p.el(cx, ey, 22 * s, 30 * s, WHITE, 5 * s)
            p.el(cx + 12 * s, ey, 10 * s, 13 * s, INK)
        elif expr == "shock":
            p.el(cx, ey, 30 * s, 34 * s, WHITE, 6 * s)
            p.el(cx, ey, 6 * s, 6 * s, INK)
        elif expr == "determined":
            p.poly([(cx - 30 * s, ey - 10 * s), (cx + 30 * s, ey), (cx + 20 * s, ey + 22 * s), (cx - 24 * s, ey + 18 * s)], INK)
            p.el(cx - 6 * s, ey + 4 * s, 6 * s, 6 * s, WHITE)
            p.line([(cx - 34 * s, ey - 48 * s), (cx + 34 * s, ey - 32 * s)] if side < 0 else
                   [(cx - 34 * s, ey - 32 * s), (cx + 34 * s, ey - 48 * s)], INK, 9 * s)
        else:
            p.el(cx, ey, 20 * s, 26 * s, INK)
            p.el(cx + 7 * s, ey - 9 * s, 7 * s, 7 * s, WHITE)
    my = hc[1] + 95 * s
    if expr == "panic":
        mm = 0.5 + 0.5 * m
        p.poly([(hc[0] - 60 * s, my), (hc[0] - 30 * s, my - 14 * s * mm), (hc[0], my + 6 * s), (hc[0] + 30 * s, my - 14 * s * mm),
                (hc[0] + 60 * s, my), (hc[0] + 40 * s, my + 50 * s * mm), (hc[0] - 40 * s, my + 50 * s * mm)], (120, 30, 40), 5 * s)
    elif m > 0.08:
        p.el(hc[0], my + 10 * s, (16 + 14 * m) * s, (6 + 30 * m) * s, (120, 30, 40), 5 * s)
    elif expr == "smug":
        p.line(bez((hc[0] - 30 * s, my), (hc[0], my + 25 * s), (hc[0] + 34 * s, my - 10 * s)), INK, 7 * s)
    elif expr == "happy":
        p.poly(ell(hc[0], my, 34 * s, 30 * s, 16, 0, math.pi), (120, 30, 40), 5 * s)
    else:
        p.line([(hc[0] - 22 * s, my + 6 * s), (hc[0] + 22 * s, my + 6 * s)], INK, 7 * s)
    if blush:
        for side in (-1, 1):
            p.el(hc[0] + side * 105 * s, hc[1] + 70 * s, 26 * s, 12 * s, (255, 150, 150, 160))
    if sweat:
        sx_, sy_ = hc[0] + 150 * s, hc[1] - 60 * s
        p.poly([(sx_, sy_ - 40 * s), (sx_ + 22 * s, sy_ + 10 * s), (sx_, sy_ + 26 * s), (sx_ - 22 * s, sy_ + 10 * s)], (140, 200, 255), 5 * s)
    return dict(head=hc)


# ==========================================================================
# Backgrounds (cached per panel size)
# ==========================================================================
def roof(p, x0, x1, y, h, col=(40, 80, 90)):
    """Chinese curved roof with upturned eaves."""
    mid = (x0 + x1) / 2
    top = [(mid - (x1 - x0) * 0.3, y - h), (mid + (x1 - x0) * 0.3, y - h)]
    pts = bez((x0 - 50, y - 40), (x0 + 60, y + 10), (mid - (x1 - x0) * 0.32, y - h * 0.9), 10) + top[::-1][::-1][1:] + \
        bez((mid + (x1 - x0) * 0.32, y - h * 0.9), (x1 - 60, y + 10), (x1 + 50, y - 40), 10)[::-1][::-1]
    p.poly(pts + [(x1 + 20, y + 4), (x0 - 20, y + 4)], col, 5)
    for i in range(1, 12):
        xx = lerp(x0, x1, i / 12)
        p.line([(xx, y - h * 0.85 * (1 - abs(i / 12 - 0.5) * 0.6)), (xx, y)], (25, 55, 65), 3)
    p.rect((mid - (x1 - x0) * 0.32, y - h - 14, mid + (x1 - x0) * 0.32, y - h + 6), (30, 60, 70), 5)


@functools.lru_cache(maxsize=16)
def bg_courtyard(w, h, mood="dawn"):
    img = Image.new("RGB", (int(w * SD), int(h * SD)), PAPER)
    p = P(img, SD)
    p.vgrad((0, 0, w, h * 0.6), (255, 214, 170) if mood == "dawn" else (150, 205, 245), (190, 225, 245), 30)
    for i, (yy, col) in enumerate(((0.30, (170, 190, 210)), (0.38, (140, 165, 190)))):
        pts = [(-20, h * 0.6)] + [(x, h * yy + 60 * math.sin(x * 0.011 + i * 2) + 40 * math.sin(x * 0.027 + i))
                                   for x in range(-20, int(w) + 40, 40)] + [(w + 20, h * 0.6)]
        p.poly(pts, col)
    p.rect((0, h * 0.5, w, h * 0.55), (230, 235, 240, 140))
    # hall
    hx0, hx1, hy = w * 0.08, w * 0.92, h * 0.58
    p.rect((hx0, hy - h * 0.18, hx1, hy), (245, 238, 225), 5)
    for i in range(6):
        px = lerp(hx0 + 30, hx1 - 30, i / 5)
        p.rect((px - 14, hy - h * 0.18, px + 14, hy), (190, 40, 40), 4)
    for i in range(5):
        dx = lerp(hx0 + 70, hx1 - 70, (i + 0.5) / 5)
        p.rect((dx - 40, hy - h * 0.13, dx + 40, hy - 6), (120, 60, 45), 4)
        for j in range(3):
            p.line([(dx - 40, hy - h * 0.13 + j * 30 + 20), (dx + 40, hy - h * 0.13 + j * 30 + 20)], (90, 40, 30), 2)
    roof(p, hx0, hx1, hy - h * 0.18, h * 0.12)
    p.rect((hx0 - 40, hy, hx1 + 40, hy + 30), (200, 195, 185), 4)
    # stone courtyard with perspective
    p.rect((0, hy + 30, w, h), (214, 206, 192), 0)
    for i in range(9):
        yy = hy + 30 + (h - hy - 30) * (i / 8) ** 1.6
        p.line([(0, yy), (w, yy)], (175, 165, 150), 3)
    for i in range(-6, 13):
        p.line([(w / 2 + i * 70, hy + 30), (w / 2 + i * 260 - 1500 * 0, h)], (175, 165, 150), 3)
    for lx in (w * 0.12, w * 0.88):
        p.line([(lx, hy - h * 0.18), (lx, hy - h * 0.13)], INK, 3)
        p.el(lx, hy - h * 0.11, 26, 34, (220, 50, 40), 4)
    return img


@functools.lru_cache(maxsize=4)
def bg_arena(w, h):
    img = Image.new("RGB", (int(w * SD), int(h * SD)), (200, 225, 245))
    p = P(img, SD)
    p.vgrad((0, 0, w, h * 0.35), (150, 200, 240), (215, 230, 245), 20)
    for i in range(5):                                     # banners
        bx = lerp(60, w - 60, i / 4)
        p.line([(bx, 40), (bx, h * 0.33)], (90, 60, 40), 6)
        p.poly([(bx, 60), (bx + 70, 60), (bx + 70, 230), (bx + 35, 205), (bx, 230)], (200, 40, 40) if i % 2 else (230, 180, 50), 4)
    for r in range(4):                                     # crowd stands
        yy = h * 0.33 + r * 55
        p.rect((0, yy, w, yy + 55), lerpc((120, 100, 90), (160, 140, 120), r / 3), 3)
        for c in range(26):
            cx = c * (w / 25) + (r % 2) * 18
            col = [(150, 160, 175), (170, 180, 160), (200, 190, 170), (160, 120, 120)][int(hash01(r, c) * 4)]
            p.el(cx, yy + 4, 16, 18, (40, 34, 40), 3)
            p.el(cx, yy + 34, 22, 16, col, 3)
    p.rect((0, h * 0.33 + 220, w, h), (205, 195, 175))
    p.el(w / 2, h * 0.78, w * 0.48, h * 0.16, (180, 175, 165), 6)
    p.el(w / 2, h * 0.76, w * 0.46, h * 0.145, (225, 220, 205), 5)
    p.el(w / 2, h * 0.76, w * 0.16, h * 0.05, (200, 60, 50, 120), 3)
    return img


@functools.lru_cache(maxsize=4)
def bg_wall(w, h):
    img = Image.new("RGB", (int(w * SD), int(h * SD)), (185, 180, 170))
    p = P(img, SD)
    for r in range(int(h / 70) + 1):
        off = 0 if r % 2 == 0 else 80
        for c in range(-1, int(w / 160) + 2):
            v = int(hash01(r, c) * 25)
            p.rrect((c * 160 + off + 4, r * 70 + 4, c * 160 + off + 156, r * 70 + 66), 6, (200 - v, 195 - v, 185 - v), 3)
    return img


# ==========================================================================
# Panels: each has a height and a draw function draw(p, w, h, t_abs)
# ==========================================================================
class Panel:
    def __init__(self, h, draw, w=980, x=50, bg=PAPER):
        self.h, self.draw, self.w, self.x, self.bg = h, draw, w, x, bg
        self.y = 0.0


def speech_bubble(p, cx, cy, maxw, lid, t, tail, size=50):
    """Word-by-word speech bubble for dialogue (positions in panel coords)."""
    L = TL["lines"][lid]
    if t < L["words"][0]["start"] - 0.1:
        return
    words = [w for w in L["words"]]
    f = font(size * p.k, "bold")
    sp = f.getlength(" ") / p.k
    lines, cur, cw = [], [], 0.0
    for w in words:
        ww = f.getlength(w["word"]) / p.k
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw))
            cur, cw = [], 0.0
        cur.append((w, ww))
        cw += (sp if len(cur) > 1 else 0) + ww
    lines.append((cur, cw))
    bw = max(lw for _, lw in lines) + 80
    bh = len(lines) * size * 1.2 + 60
    k = spring(t - (L["words"][0]["start"] - 0.1), 14, 7)
    p.poly([(cx - 30, cy + bh / 2 - 20), (cx + 30, cy + bh / 2 - 20), tail], WHITE, 5)
    p.el(cx, cy, bw / 2 * (0.6 + 0.4 * k), bh / 2 * (0.6 + 0.4 * k), WHITE, 5)
    p.poly([(cx - 26, cy + bh / 2 - 26), (cx + 26, cy + bh / 2 - 26), (cx, cy + bh / 2 + 4)], WHITE)
    y = cy - bh / 2 + 30 + size * 0.6
    for ws, lw in lines:
        x = cx - lw / 2
        for w, ww in ws:
            if t >= w["start"]:
                p.text((x, y), w["word"], size, INK, anchor="lm", kind="bold")
            x += ww + sp
        y += size * 1.2


# ---------------------------------------------------------------------------
# SCENE 1 — I wake up inside a manhua (courtyard, confused, then smug chibi)
# ---------------------------------------------------------------------------
def scene1_panels():
    def wide(p, w, h, t):
        p.img.paste(bg_courtyard(w, h), (0, 0))
        k = ease((t - 1.6) / 0.8)                         # sits up as the line starts
        draw_person(p, w * 0.5, h * 0.93, 0.62, ME, m=mouth("narrator", t) * 0.5, face="sleepy" if k < 0.5 else "normal",
                    tilt=lerp(-1.45, 0.0, k), blur="face", hands=[(-110, -300), (110, -300)])
        if t > 2.1:
            for i, (dx, dy) in enumerate(((80, -560), (140, -620))):
                g = spring(t - 2.1 - i * 0.15)
                sfx_text(p.img, p.k, "?", w * 0.5 + dx, h * 0.93 + dy * 0.62 - 40, 80, (40, 40, 45), 0.2 * (i - 0.5), g)

    def sit(p, w, h, t):
        p.img.paste(bg_courtyard(w, h).crop((0, int(h * 0.35 * SD), int(w * SD), int(h * SD))).resize(
            (int(w * SD), int(h * SD))), (0, 0))
        focus_lines(p, w, h, w / 2, h * 0.42, 260, 3, 70, INK, 120)
        draw_person(p, w / 2, h * 1.55, 1.6, ME, m=mouth("narrator", t), face="shock", blur="face",
                    hands=[(-150, -480), (150, -480)])
        sfx_text(p.img, p.k, "WAIT... MANHUA?!", w / 2, h * 0.12, 70, (255, 255, 255), -0.06, spring(t - (EV["cool"] - 2.4)))

    def chibi(p, w, h, t):
        p.rect((0, 0, w, h), (255, 236, 200))
        for i in range(10):                                # stack of 200 manhua
            p.rrect((w * 0.72 - 90, h * 0.86 - i * 38, w * 0.72 + 90, h * 0.86 - i * 38 + 34), 6,
                    [(220, 80, 80), (80, 150, 220), (240, 190, 60), (110, 190, 120)][i % 4], 4)
        sfx_text(p.img, p.k, "x200", w * 0.72, h * 0.86 - 430, 64, (220, 60, 60), 0.1, spring(t - EV["cool"] - 0.5))
        sparkles(p, w, h, 7, t, (255, 200, 60), 12, 30)
        draw_chibi(p, w * 0.33, h * 0.95, 1.05, "smug", mouth("narrator", t), hand=(w * 0.33 + 150, h * 0.95 - 330), blush=True)

    return [Panel(1050, wide), Panel(800, sit), Panel(900, chibi)], [(0, 0), (EV["cool"] - 2.6, 1), (EV["cool"] - 0.25, 2)]


# ---------------------------------------------------------------------------
# SCENE 2 — "System! Status window! ...Grandpa in a ring?" — nothing. A crow.
# ---------------------------------------------------------------------------
def scene2_panels():
    def pose(p, w, h, t):
        p.rect((0, 0, w, h), (235, 240, 250))
        k = clamp((t - EV["system"]) / 0.35)
        fade = 1 - ease((t - EV["status"] - 1.3) / 0.6)
        focus_lines(p, w, h, w * 0.62, h * 0.4, 220, 11, 90, INK, int(220 * k * fade) if k > 0 else 0)
        if k > 0 and fade > 0:
            glow(p.img, p.k, w * 0.8, h * 0.4, 320, (120, 170, 255), 0.6 * fade * (1 - 0.5 * clamp((t - EV["system"] - 0.6) / 0.6)))
        draw_person(p, w * 0.38, h * 1.18, 1.25, ME, m=mouth("narrator", t), face="determined", blur="face",
                    hands=[(-120, -330), (lerp(140, 380, ease(k)), lerp(-330, -560, ease(k)))])
        if t > EV["system"]:
            sfx_text(p.img, p.k, "SYSTEM!", w * 0.62, h * 0.13, 96, (90, 150, 255), -0.08, spring(t - EV["system"]) * fade)
        if t > EV["status"]:                               # an empty status window...
            u = spring(t - EV["status"])
            x0, y0, x1, y1 = w * 0.55, h * 0.25, w * 0.95, h * 0.55
            for i in range(28):
                a = i / 28
                xa = lerp(x0, x1, a) if i % 7 < 3 else None
                if xa:
                    p.line([(xa, y0), (xa + 14, y0)], (90, 150, 255, int(255 * u * fade)), 6, False)
                    p.line([(xa, y1), (xa + 14, y1)], (90, 150, 255, int(255 * u * fade)), 6, False)
            p.text(((x0 + x1) / 2, (y0 + y1) / 2), "...", 90, (90, 150, 255, int(255 * u * fade)))

    def ring(p, w, h, t):
        p.rect((0, 0, w, h), (250, 245, 235))
        p.line([(w * 0.6, h * 0.25), (w * 0.95, h * 0.15)], INK, 3)
        draw_chibi(p, w * 0.3, h * 0.97, 0.95, "whisper", mouth("narrator", t), hand=(w * 0.3 + 230, h * 0.97 - 380), sweat=True)
        p.el(w * 0.3 + 250, h * 0.97 - 400, 24, 24, SKIN, 5)                     # bare finger. no ring.
        g = spring(t - EV["grandpa"] - 0.3)
        p.el(w * 0.75, h * 0.32, 150 * g, 110 * g, WHITE, 5)
        if g > 0.4:
            p.text((w * 0.75, h * 0.30), "grandpa?", 44, (110, 110, 120), kind="bold")
            p.text((w * 0.75, h * 0.37), "(no ring)", 30, (160, 160, 170), kind="bold")

    def crow(p, w, h, t):
        p.vgrad((0, 0, w, h), (255, 190, 150), (250, 230, 210), 20)
        p.img.paste(bg_courtyard(w, h).crop((0, int(h * 0.42 * SD), int(w * SD), int(h * SD))), (0, int(h * 0.42 * SD)))
        u = (t - EV["crow"]) / 1.8
        if 0 <= u <= 1.2:
            cx, cy = lerp(-120, w + 120, u), h * 0.28 + math.sin(u * 8) * 20
            fl = math.sin(t * 18) * 40
            p.poly([(cx - 40, cy), (cx + 40, cy - 6), (cx + 65, cy - 12), (cx + 42, cy + 10), (cx - 30, cy + 14)], INK)
            p.poly([(cx - 10, cy), (cx - 70, cy - 30 - fl), (cx + 20, cy - 4)], INK)
            p.poly([(cx + 60, cy - 12), (cx + 85, cy - 6), (cx + 62, cy - 4)], (230, 170, 40))
            sfx_text(p.img, p.k, "CAW", cx - 30, cy - 110, 70, INK, 0.15, spring(t - EV["crow"] - 0.2))
        draw_person(p, w * 0.5, h * 1.02, 0.55, ME, face="normal", blur="face")
        p.text((w * 0.5 + 90, h * 0.55), ". . .", 60, INK)

    def deadpan(p, w, h, t):
        p.rect((0, 0, w, h), (232, 232, 236))
        draw_chibi(p, w * 0.28, h * 0.96, 0.85, "deadpan", mouth("narrator", t))
        for i, (key, word) in enumerate((("x1", "SYSTEM"), ("x2", "CHEAT"), ("x3", "HIDDEN BLOODLINE"))):
            y = h * 0.22 + i * 150
            p.text((w * 0.48, y), word, 50, (70, 70, 80), anchor="lm")
            if t > EV[key]:
                g = spring(t - EV[key], 18, 7)
                cx_, r_ = w * 0.45 - 10, 44 * min(1.3, g)             # big red stamped X
                p.line([(cx_ - r_, y - r_), (cx_ + r_, y + r_)], (220, 40, 40), 16)
                p.line([(cx_ + r_, y - r_), (cx_ - r_, y + r_)], (220, 40, 40), 16)
                p.line([(w * 0.48, y), (w * 0.48 + font(50, "black").getlength(word), y)], (220, 40, 40, int(220 * clamp(g))), 7)

    return ([Panel(1000, pose), Panel(800, ring), Panel(950, crow), Panel(900, deadpan)],
            [(0, 0), (EV["grandpa"] - 0.4, 1), (EV["crow"] - 0.5, 2), (EV["x1"] - 0.5, 3)])


# ---------------------------------------------------------------------------
# SCENE 3 — The real protagonist arrives (golden light). I'm Disciple #47.
# ---------------------------------------------------------------------------
def scene3_panels():
    s0 = EV["scene"][3]["start"]

    def entrance(p, w, h, t):
        p.img.paste(bg_courtyard(w, h, "day"), (0, 0))
        u = t - s0
        for i in range(14):                                # golden god-rays
            a = -math.pi / 2 + (i - 7) * 0.13 + math.sin(u + i) * 0.02
            p.poly([(w / 2, h * 0.35), (w / 2 + math.cos(a - 0.04) * 1600, h * 0.35 + math.sin(a - 0.04) * 1600),
                    (w / 2 + math.cos(a + 0.04) * 1600, h * 0.35 + math.sin(a + 0.04) * 1600)], (255, 225, 120, 60))
        glow(p.img, p.k, w / 2, h * 0.55, 520, (255, 190, 60), 0.55)
        speed_lines(p, w, h, 21, u, (255, 255, 255), 26)
        sparkles(p, w, h, 9, u, (255, 240, 170), 18, 30)
        # me: blurry background guy in the corner
        draw_person(p, w * 0.13, h * 0.98, 0.5, ME, blur="body")
        walk = ease(u / 2.6)
        draw_person(p, w * 0.52, lerp(h * 0.9, h * 1.0, walk), lerp(0.85, 1.12, walk), HERO, m=mouth("protagonist", t),
                    face="calm", wind=u, hands=[(-110, -300), (105, -330)])
        speech_bubble(p, w * 0.68, h * 0.16, 520, "l04", t, (w * 0.6, h * 0.29))

    def eyes(p, w, h, t):
        p.rect((0, 0, w, h), (30, 26, 34))
        g = clamp(1 - (t - EV["fate"]) / 0.8) if t > EV["fate"] else 0
        p.vgrad((0, 0, w, h), (255, 225, 196), (240, 200, 170), 10)
        for side in (-1, 1):
            cx = w / 2 + side * 230
            p.poly([(cx - 170, h * 0.55), (cx - 60, h * 0.3), (cx + 160, h * 0.42), (cx + 110, h * 0.68), (cx - 90, h * 0.72)], WHITE, 7)
            p.el(cx + 10, h * 0.52, 80, 95, (230, 170, 40), 6)
            p.el(cx + 10, h * 0.52, 34, 50, INK)
            p.el(cx + 32, h * 0.43, 16, 16, WHITE)
            p.line([(cx - 170, h * 0.2 + side * 0), (cx + 170, h * 0.12)] if side > 0 else [(cx - 170, h * 0.12), (cx + 170, h * 0.2)], INK, 14)
        if g > 0:
            glow(p.img, p.k, w / 2, h / 2, 700, (255, 220, 120), g)
        sfx_text(p.img, p.k, "SHING", w * 0.8, h * 0.85, 64, GOLD, -0.1, spring(t - EV["fate"]))

    def sigh(p, w, h, t):
        p.rect((0, 0, w, h), (225, 230, 240))
        draw_chibi(p, w * 0.32, h * 0.96, 0.9, "sigh", mouth("narrator", t), sweat=True)
        u = (t - TL["lines"]["l05"]["start"]) % 2.5
        p.el(w * 0.55 + u * 40, h * 0.35 - u * 50, 40 + u * 20, 26 + u * 10, (255, 255, 255, int(200 * (1 - u / 2.5))), 3)
        p.text((w * 0.75, h * 0.55), "main\ncharacter", 54, (200, 150, 40), kind="black")
        p.line([(w * 0.62, h * 0.7), (w * 0.9, h * 0.7)], GOLD, 6)

    def behind(p, w, h, t):
        p.img.paste(bg_courtyard(w, h, "day"), (0, 0))
        glow(p.img, p.k, w * 0.62, h * 0.6, 500, (255, 190, 60), 0.4)
        draw_person(p, w * 0.3, h * 0.82, 0.62, ME, m=mouth("narrator", t), blur="face")
        draw_person(p, w * 0.62, h * 1.25, 1.55, HERO, back=True, wind=t)
        if t > EV["guy"]:                                  # red circle around me
            g = ease((t - EV["guy"]) / 0.4)
            pts = ell(w * 0.3, h * 0.82 - 250, 150, 300, 40, -math.pi / 2, -math.pi / 2 + 2 * math.pi * g)
            p.line(pts, (225, 40, 40), 8)
            sfx_text(p.img, p.k, "ME →", w * 0.11, h * 0.2, 56, (225, 40, 40), 0.15, spring(t - EV["guy"] - 0.3))
        if t > EV["tag47"]:
            g = spring(t - EV["tag47"], 18, 6)
            sfx_text(p.img, p.k, "DISCIPLE #47", w * 0.32, h * 0.93, 70, WHITE, -0.07, g, outline=(160, 20, 20), outline2=(225, 40, 40))

    return ([Panel(1150, entrance), Panel(430, eyes), Panel(760, sigh), Panel(1100, behind)],
            [(0, 0), (EV["fate"] - 0.3, 1), (TL["lines"]["l05"]["start"] + 0.2, 2), (EV["guy"] - 0.6, 3)])


# ---------------------------------------------------------------------------
# SCENE 4 — The Young Master's aura blast misses... and launches ME into a wall
# ---------------------------------------------------------------------------
def scene4_panels():
    s0 = EV["scene"][4]["start"]

    def arrive(p, w, h, t):
        p.img.paste(bg_courtyard(w, h, "day"), (0, 0))
        u = t - s0
        x = lerp(w + 200, w * 0.7, ease(u / 1.2))
        draw_person(p, w * 0.18, h * 0.97, 0.75, HERO, face="calm", wind=t)
        draw_person(p, w * 0.06, h * 0.9, 0.45, ME, blur="face")
        fan = t > s0 + 0.5
        a = draw_person(p, x, h * 0.98, 0.95, YM, m=mouth("young_master", t),
                        face="laugh" if EV["laugh"] <= t < EV["blast"] - 0.3 else "smug",
                        flip=-1, hands=[(-110, -330), (60, -560)] if fan else None)
        if fan:                                            # silk fan
            fx, fy = a["hand_r"] if True else (0, 0)
            g = spring(t - s0 - 0.5)
            p.poly([(fx, fy)] + ell(fx, fy, 120 * g, 120 * g, 10, -math.pi * 0.95, -math.pi * 0.45), (250, 235, 200), 4)
            for i in range(6):
                aa = lerp(-math.pi * 0.95, -math.pi * 0.45, i / 5)
                p.line([(fx, fy), (fx + math.cos(aa) * 118 * g, fy + math.sin(aa) * 118 * g)], (160, 120, 80), 2)
        if EV["laugh"] <= t < EV["blast"] - 0.2:
            for i in range(3):
                g = spring(t - EV["laugh"] - i * 0.35)
                sfx_text(p.img, p.k, "HA", x - 280 + i * 120, h * 0.18 + i * 60, 64, (140, 60, 170), 0.2 - i * 0.15, g)
        speech_bubble(p, w * 0.42, h * 0.2, 470, "l06", t, (w * 0.62, h * 0.33))

    def blast(p, w, h, t):
        p.rect((0, 0, w, h), (40, 20, 50))
        u = t - EV["blast"]
        focus_lines(p, w, h, w * 0.35, h * 0.55, 200, 41, 120, (255, 255, 255), 160)
        draw_person(p, w * 0.85, h * 0.92, 0.9, YM, m=mouth("young_master", t), face="smug", flip=-1,
                    hands=[(-110, -330), (260, -520)], aura=(160, 70, 220))
        # hero dodges with an afterimage
        dodge = ease(u / 0.25) if u > 0 else 0
        draw_person(p, w * 0.45, lerp(h * 0.9, h * 0.9, 0) , 0.75, dict(HERO, robe=(255, 255, 255)), face="calm",
                    tilt=-0.2 * dodge)
        if u > 0:
            # the beam: from his palm to the left, flying past the hero
            bx = lerp(w * 0.75, -200, clamp(u / 0.55))
            p.poly([(w * 0.75, h * 0.42), (bx, h * 0.38), (bx - 60, h * 0.47), (bx, h * 0.56), (w * 0.75, h * 0.5)],
                   (190, 110, 255, 200), 5, (90, 30, 140))
            glow(p.img, p.k, bx, h * 0.47, 260, (170, 90, 255), 0.9)
            sfx_text(p.img, p.k, "WHOOSH", w * 0.55, h * 0.18, 80, (200, 140, 255), -0.1, spring(u))
        # me: hit by the stray blast, flying left
        if u < 0.4:
            draw_person(p, w * 0.12, h * 0.9, 0.6, ME, blur="face", face="shock")
        else:
            k = clamp((u - 0.4) / 0.25)
            draw_person(p, lerp(w * 0.12, -40, k), h * 0.9 - 200 * k, 0.6, ME, blur="face", tilt=-1.2 * k, face="shock")

    def wall(p, w, h, t):
        p.img.paste(bg_wall(w, h), (0, 0))
        u = t - EV["impact"]
        if u >= 0:
            g = spring(u, 20, 7)
            cx, cy = w * 0.45, h * 0.5
            for i in range(12):                            # cracks
                a = i / 12 * 2 * math.pi
                p.line([(cx + math.cos(a) * 120, cy + math.sin(a) * 140),
                        (cx + math.cos(a + 0.2) * 300 * g, cy + math.sin(a + 0.2) * 320 * g)], INK, 5)
            p.el(cx, cy, 190, 230, (120, 115, 105), 6)
            sfx_text(p.img, p.k, "BOOM", w * 0.62, h * 0.15, 140, (255, 120, 40), -0.12, g)
            draw_chibi(p, cx, cy + 210, 0.8, "panic", mouth("narrator", t), sweat=True)
            for i in range(8):                             # debris
                v = u * 400
                p.rect((cx + math.cos(i) * (200 + v), cy + math.sin(i * 1.7) * 200 + v * 0.3,
                        cx + math.cos(i) * (200 + v) + 30, cy + math.sin(i * 1.7) * 200 + v * 0.3 + 26), (150, 145, 135), 4)
        else:
            focus_lines(p, w, h, w * 0.45, h * 0.5, 150, 51, 80, INK, 150)

    return ([Panel(1050, arrive), Panel(1000, blast), Panel(1050, wall)],
            [(0, 0), (EV["blast"] - 0.5, 1), (EV["impact"] - 0.15, 2)])


# ---------------------------------------------------------------------------
# SCENE 5 — Tournament: everyone gasps, I shout the extra's line... then SLAP
# ---------------------------------------------------------------------------
def scene5_panels():
    s0 = EV["scene"][5]["start"]

    def arena(p, w, h, t):
        p.img.paste(bg_arena(w, h), (0, 0))
        u = t - s0
        draw_person(p, w * 0.32, h * 0.86, 0.5, HERO, face="calm", wind=t, aura=(255, 200, 80) if u > 0.3 else None)
        draw_person(p, w * 0.7, h * 0.86, 0.5, YM, face="shock", flip=-1)
        if u > 0.4:
            g = spring(u - 0.4)
            sfx_text(p.img, p.k, "GASP!", w * 0.5, h * 0.12, 110, (255, 255, 255), 0.05, g, outline=(40, 40, 60))
            for i in range(9):
                sfx_text(p.img, p.k, "!", 60 + i * 110, h * 0.33 - 30 + (i % 2) * 30, 50, (230, 40, 40), 0.2, spring(u - 0.4 - i * 0.04))

    def shout(p, w, h, t):
        p.img.paste(bg_arena(w, h).crop((0, int(h * 0.25 * SD), int(w * SD), int(h * SD))).resize((int(w * SD), int(h * SD))), (0, 0))
        k = ease((t - EV["shout"] + 0.5) / 0.4)             # stands up just before the word
        for i, ex in enumerate((0.12, 0.88)):
            draw_person(p, w * ex, h * 1.05, 0.9, EXTRA[i], face="shock", flip=-1 if ex > 0.5 else 1)
        if t > EV["shout"]:
            focus_lines(p, w, h, w * 0.5, h * 0.35, 260, 61, 120, INK, 230)
        draw_person(p, w * 0.5, h * lerp(1.35, 1.12, k), 1.3, ME, m=mouth("narrator", t), face="shock", blur="face",
                    hands=[(-120, -330), (300, -640)] if t > EV["shout"] else None)
        if t > EV["shout"]:
            sfx_text(p.img, p.k, "IMPOSSIBLE!!", w * 0.5, h * 0.12, 104, (255, 230, 60), -0.05, spring(t - EV["shout"], 20, 6))

    def slap(p, w, h, t):
        p.rect((0, 0, w, h), (255, 238, 225))
        hit = t >= EV["slap"]
        hand = (w * 0.3 + 120, h * 0.96 - 360) if hit else (w * 0.3 + 60, h * 0.96 - 260)
        draw_chibi(p, w * 0.3, h * 0.96, 0.9, "whisper" if not hit else "deadpan", mouth("narrator", t) * 0.5, hand=hand,
                   blush=hit, sweat=True)
        if hit:
            g = spring(t - EV["slap"], 22, 7)
            sfx_text(p.img, p.k, "SLAP!", w * 0.68, h * 0.25, 130, (255, 80, 80), 0.12, g)
            for i in range(6):
                a = -0.6 + i * 0.25
                p.line([(w * 0.47 + math.cos(a) * 60, h * 0.5 + math.sin(a) * 60),
                        (w * 0.47 + math.cos(a) * 140 * g, h * 0.5 + math.sin(a) * 140 * g)], INK, 6)
        for i in range(3):
            sfx_text(p.img, p.k, "?", w * (0.62 + i * 0.1), h * (0.6 + (i % 2) * 0.08), 70, (120, 120, 140), 0.2 * (i - 1),
                     spring(t - EV["slap"] - 0.5 - i * 0.15))

    return ([Panel(1000, arena), Panel(1000, shout), Panel(850, slap)],
            [(0, 0), (EV["shout"] - 0.9, 1), (TL["lines"]["l09"]["start"] - 0.2, 2)])


# ---------------------------------------------------------------------------
# SCENE 6 — Twist: the floating manhua says I die in chapter 3. Noodle shop.
# ---------------------------------------------------------------------------
def scene6_panels():
    s0 = EV["scene"][6]["start"]

    def book(p, w, h, t):
        p.vgrad((0, 0, w, h), (40, 30, 70), (20, 15, 35), 20)
        sparkles(p, w, h, 13, t, (190, 170, 255), 22, 18)
        bx, by = w / 2, h * 0.42 + math.sin(t * 2) * 12
        glow(p.img, p.k, bx, by, 520, (130, 100, 255), 0.7)
        p.poly([(bx - 380, by - 260), (bx, by - 230), (bx, by + 260), (bx - 380, by + 230)], (250, 246, 236), 6)
        p.poly([(bx + 380, by - 260), (bx, by - 230), (bx, by + 260), (bx + 380, by + 230)], (250, 246, 236), 6)
        flipping = t < EV["chapter3"] - 0.3
        if flipping:                                       # pages flipping
            ph = (t * 6) % 1
            x = bx + math.cos(ph * math.pi) * 380
            p.poly([(bx, by - 230), (x, by - 240 - 30 * math.sin(ph * math.pi)), (x, by + 240), (bx, by + 260)], (235, 230, 215), 4)
            for i in range(4):
                p.rect((bx - 340, by - 180 + i * 100, bx - 50, by - 110 + i * 100), (210, 205, 195), 3)
        else:                                              # my page: chapter 3
            p.text((bx - 190, by - 190), "CHAPTER 3", 44, (200, 30, 30))
            p.rect((bx - 350, by - 150, bx - 30, by + 200), (230, 225, 215), 4)
            draw_person(p, bx - 190, by + 180, 0.32, YM, face="laugh", flip=-1)
            p.line([(bx - 340, by + 150), (bx - 220, by + 190)], ME["robe"], 22)       # me, lying down
            p.el(bx - 330, by + 145, 16, 16, SKIN, 3)
            p.text((bx + 190, by - 120), "Disciple #47", 40, INK, kind="bold")
            p.text((bx + 190, by - 60), "dies to show", 36, (90, 90, 90), kind="bold")
            p.text((bx + 190, by - 15), "the villain", 36, (90, 90, 90), kind="bold")
            p.text((bx + 190, by + 30), "is evil.", 36, (90, 90, 90), kind="bold")
            g = spring(t - EV["chapter3"])
            if g > 0.05:                                   # little skull
                sx_, sy_ = bx + 190, by + 140
                p.el(sx_, sy_, 46 * g, 42 * g, WHITE, 5)
                p.rect((sx_ - 24 * g, sy_ + 26 * g, sx_ + 24 * g, sy_ + 52 * g), WHITE, 5)
                for ex_ in (-17, 17):
                    p.el(sx_ + ex_ * g, sy_ - 2 * g, 11 * g, 12 * g, INK)
                p.text((sx_, sy_ + 80 * g), "DEAD", 36 * g, (200, 30, 30))
        draw_person(p, w * 0.5, h * 1.42, 1.25, ME, back=True)
        if t > EV["ch2"]:
            sfx_text(p.img, p.k, "NOW: CHAPTER 2", w / 2, h * 0.9, 74, WHITE, -0.05, spring(t - EV["ch2"], 18, 6),
                     outline=(160, 20, 20), outline2=(225, 40, 40))

    def run(p, w, h, t):
        p.img.paste(bg_courtyard(w, h, "day"), (0, 0))
        speed_lines(p, w, h, 71, t, INK, 50)
        u = t - EV["run"]
        x = lerp(w * 0.7, w * 0.35, ease(u / 2.5))
        bob = abs(math.sin(t * 16)) * 20
        p.rrect((x + 40, h * 0.62 - bob, x + 230, h * 0.86 - bob), 30, (160, 110, 60), 6)          # big backpack
        p.rrect((x + 70, h * 0.66 - bob, x + 200, h * 0.74 - bob), 14, (190, 140, 80), 4)
        draw_chibi(p, x, h * 0.98 - bob, 0.8, "determined", mouth("narrator", t))
        for i in range(4):
            p.el(x + 200 + i * 70, h * 0.95 - i * 8, 40 + i * 12, 26 + i * 6, (230, 225, 210, 200 - i * 40), 3)
        sfx_text(p.img, p.k, "WHOOSH", w * 0.72, h * 0.12, 90, WHITE, 0.08, spring(u))
        if t > EV["noodle"]:                               # noodle-shop dream bubble
            g = spring(t - EV["noodle"])
            cx, cy = w * 0.7, h * 0.32
            p.el(cx, cy, 190 * g, 150 * g, WHITE, 5)
            p.el(x + 120, h * 0.48, 22 * g, 18 * g, WHITE, 4)
            if g > 0.5:
                p.poly(ell(cx, cy + 10, 90, 60, 20, 0, math.pi), (230, 90, 60), 5)
                p.rect((cx - 92, cy + 4, cx + 92, cy + 14), (230, 90, 60), 4)
                for i in range(3):
                    p.line(bez((cx - 40 + i * 40, cy - 10), (cx - 20 + i * 40, cy - 50), (cx - 40 + i * 40, cy - 90)), (180, 180, 190), 4)
                p.line([(cx + 30, cy - 70), (cx + 110, cy + 10)], (150, 100, 50), 6)

    def tbc(p, w, h, t):
        p.img.paste(bg_courtyard(w, h, "dawn"), (0, 0))
        p.rect((w * 0.15, h * 0.45, w * 0.85, h * 0.75), (170, 60, 40), 6)       # noodle stall
        roof(p, w * 0.12, w * 0.88, h * 0.45, 80, (150, 40, 30))
        p.rect((w * 0.3, h * 0.48, w * 0.7, h * 0.56), (250, 230, 190), 5)
        p.text((w * 0.5, h * 0.52), "NOODLES #47", 48, (170, 40, 30))
        draw_person(p, w * 0.5, h * 0.98, 0.75, ME, face="normal", blur="face", hands=[(-120, -330), (90, -420)])
        u = t - EV["tbc"]
        sfx_text(p.img, p.k, "TO BE", w * 0.5, h * 0.12, 100, WHITE, -0.04, spring(u), outline=(20, 20, 30), outline2=GOLD)
        sfx_text(p.img, p.k, "CONTINUED...", w * 0.5, h * 0.27, 110, WHITE, -0.04, spring(u - 0.25), outline=(20, 20, 30), outline2=GOLD)

    return ([Panel(1150, book), Panel(1000, run), Panel(1150, tbc)],
            [(0, 0), (EV["run"], 1, "cut"), (EV["tbc"] - 0.4, 2)])


SCENES = {1: scene1_panels, 2: scene2_panels, 3: scene3_panels, 4: scene4_panels, 5: scene5_panels, 6: scene6_panels}

# ==========================================================================
# Webtoon camera + compositing
# ==========================================================================
GAP, FOCUS_Y = 60, 640


@functools.lru_cache(maxsize=8)
def scene_layout(n):
    panels, cams = SCENES[n]()
    y = 0.0
    for pn in panels:
        pn.y = y
        y += pn.h + GAP
    return panels, cams


def camera_y(n, t):
    panels, cams = scene_layout(n)
    sc = EV["scene"][n]

    def target(i):
        pn = panels[i]
        return pn.y + pn.h / 2 - FOCUS_Y if pn.h <= 1180 else pn.y - 60

    y = target(cams[0][1]) - 1500 * (1 - ease((t - sc["start"]) / 0.7))     # scroll in
    for j in range(1, len(cams)):
        ct, idx = cams[j][0], cams[j][1]
        if t >= ct:
            prev = y
            k = 1.0 if (len(cams[j]) > 2 and cams[j][2] == "cut") else ease((t - ct) / 0.6)
            y = lerp(prev, target(idx), k)
    y += 1500 * ease((t - (sc["end"] - 0.35)) / 0.35)                         # scroll out
    return y


def caption(img, t):
    """Narration: dark rectangular caption box, words appear as they're spoken."""
    for L in TL["lines"].values():
        if L["speaker"] != "narrator":
            continue
        if not (L["words"][0]["start"] - 0.15 <= t < L["start"] + L["duration"] + 0.45):
            continue
        # chunk into sentences so the box stays short
        chunks, cur = [], []
        for w in L["words"]:
            cur.append(w)
            if w["word"][-1] in ".?!" or len(" ".join(x["word"] for x in cur)) > 30:
                chunks.append(cur)
                cur = []
        if cur:
            chunks.append(cur)
        active = chunks[0]
        for c in chunks:
            if t >= c[0]["start"] - 0.15:
                active = c
        p = P(img, SO)
        size = 62
        f = font(size * SO, "bold")
        sp = f.getlength(" ") / SO
        lines, cl, cw = [], [], 0.0
        for w in active:
            ww = f.getlength(w["word"]) / SO
            if cl and cw + sp + ww > 860:
                lines.append((cl, cw))
                cl, cw = [], 0.0
            cl.append((w, ww))
            cw += (sp if len(cl) > 1 else 0) + ww
        lines.append((cl, cw))
        bw = max(lw for _, lw in lines) + 70
        bh = len(lines) * size * 1.22 + 46
        cy = 1400
        p.rect((540 - bw / 2 + 8, cy - bh / 2 + 8, 540 + bw / 2 + 8, cy + bh / 2 + 8), (0, 0, 0, 120))
        p.rect((540 - bw / 2, cy - bh / 2, 540 + bw / 2, cy + bh / 2), (24, 22, 34, 240), 4, (235, 225, 200))
        y = cy - bh / 2 + 23 + size * 0.61
        for ws, lw in lines:
            x = 540 - lw / 2
            for w, ww in ws:
                if t >= w["start"]:
                    p.text((x, y), w["word"], size, (255, 248, 230), anchor="lm", kind="bold")
                x += ww + sp
            y += size * 1.22


def title_card(img, t):
    if t > 5.0:
        return
    p = P(img, SO)
    a = clamp(min(t / 0.3, (5.0 - t) / 0.4))
    p.rect((60, 150, 1020, 420), (24, 22, 34, int(235 * a)), 4, (235, 225, 200, int(255 * a)))
    p.text((540, 225), "I Got Transported Into a Manhua...", 50, (255, 248, 230, int(255 * a)), kind="bold")
    p.text((540, 330), "But I'm Not the Main Character", 58, GOLD + (int(255 * a),), kind="black")


def render_frame(i):
    t = i / FPS
    n = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), 6)
    panels, _ = scene_layout(n)
    cam = camera_y(n, t)
    frame = Image.new("RGB", (OUT_W * SS, OUT_H * SS), PAPER)
    for pn in panels:
        sy = pn.y - cam
        if sy > BASE_H or sy + pn.h < 0:
            continue
        pim = Image.new("RGB", (int(pn.w * SD), int(pn.h * SD)), pn.bg)
        pp = P(pim, SD)
        pn.draw(pp, pn.w, pn.h, t)
        for x0, y0, x1, y1, r in pp.blur:                  # Disciple 47's face stays blurred
            box = tuple(int(v * SD) for v in (x0, y0, x1, y1))
            box = (max(0, box[0]), max(0, box[1]), min(pim.width, box[2]), min(pim.height, box[3]))
            if box[2] > box[0] and box[3] > box[1]:
                pim.paste(pim.crop(box).filter(ImageFilter.GaussianBlur(r * SD)), box[:2])
        frame.paste(pim, (int(pn.x * SD), int(sy * SD)))
        P(frame, SD).rect((pn.x, sy, pn.x + pn.w, sy + pn.h), None, 8)
    frame = frame.reduce(SS)
    # screen shake / flash on the big moments
    for key, amp in (("blast", 26), ("impact", 34), ("shout", 22), ("slap", 18)):
        u = t - EV[key]
        if 0 <= u < 0.3:
            d = amp * (1 - u / 0.3) * SO
            frame = ImageChops.offset(frame, int((hash01(i, 1) - 0.5) * 2 * d), int((hash01(i, 2) - 0.5) * 2 * d))
    for key in ("blast", "impact", "fate"):
        u = t - EV[key]
        if 0 <= u < 0.15:
            frame = Image.blend(frame, Image.new("RGB", frame.size, WHITE), 0.6 * (1 - u / 0.15))
    title_card(frame, t)
    caption(frame, t)
    return frame.tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SD, SO, TL, EV
    OUT_W, OUT_H, TL, EV = w, h, tl, ev
    SD, SO = w * SS / BASE_W, w / BASE_W


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-shortest", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(workers, initializer=_init, initargs=(w, h, TL, EV)) as pool:
        for k, fr in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(fr)
            if k % 300 == 0:
                print(f"  {os.path.basename(out)} {k}/{n}", flush=True)
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg failed")
    print("Wrote", out)


def main():
    global TL, EV
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage, failed = AP.generate_all()            # 1) voice + SFX first (cached)
    TL = AP.build_timeline()                     # 2) timeline from real clip lengths
    AP.save_timings(TL)
    EV = compute_events()                        # 3) big moments pinned to trigger words
    wav = os.path.join(HERE, "manhua_extra_mix.wav")
    AP.build_mix(TL, EV, failed, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<28} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (this project):", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "manhua_extra_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "manhua_extra.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
