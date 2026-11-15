#!/usr/bin/env python3
"""
"I Got Trapped in a Horror Movie... But I'm the Useless One"  (~80 s, vertical, dark cinematic 2D)

VOICE FIRST: audio_pipeline.py generates every line / SFX with ElevenLabs (cached in ./audio) and
builds the timeline from the real clip lengths + word timestamps (timings.json). This file then
draws the film around that timeline:
  * subtitles appear word by word (lower third, clear of TikTok/Reels UI)
  * mouths move with each speaker's voice amplitude
  * scares are pinned to their trigger words: killer appears on "running?", scream on "AAAH!",
    the trap door slams on "floor", the closet opens on "loud?!"
  * comedy beats: freeze-frame zoom on my face + sweat drop, shaking knees
  * scary beats: flicker, camera shake, quick cuts, chromatic aberration
  * film grain, vignette, cold blue grade

Usage:
  export ELEVENLABS_API_KEY=...       # read from the environment only, never printed
  python3 horror_useless.py           # audio (cached) -> 720p preview -> 1080x1920 final
  python3 horror_useless.py --preview | --final
"""
import argparse
import functools
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
SS = 2

INK = (8, 9, 14)
WHITE = (255, 255, 255)
SKIN = (226, 196, 176)
MASK = (236, 234, 226)

OUT_W, OUT_H, SD, SO = BASE_W, BASE_H, 1.0, 1.0
TL, EV = None, None


# ==========================================================================
# Helpers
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


def rotp(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


@functools.lru_cache(maxsize=96)
def font(px, kind="black"):
    f = {"black": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
         "bold": "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf",
         "mono": "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
         "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"}[kind]
    if not os.path.exists(f):
        f = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(f, max(6, int(px)))


class P:
    def __init__(self, img, k):
        self.img, self.k = img, k
        self.d = ImageDraw.Draw(img, "RGBA")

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
    rp = max(2, int(r * k))
    y, x = np.ogrid[-rp:rp + 1, -rp:rp + 1]
    a = np.clip(1 - np.sqrt(x * x + y * y) / rp, 0, 1) ** 2 * strength
    spr = Image.fromarray((a[..., None] * np.array(color, np.float32)).clip(0, 255).astype(np.uint8))
    x0, y0 = int(cx * k) - rp, int(cy * k) - rp
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(img.width, x0 + spr.width), min(img.height, y0 + spr.height)
    if ax1 > ax0 and ay1 > ay0:
        reg = img.crop((ax0, ay0, ax1, ay1))
        img.paste(ImageChops.add(reg, spr.crop((ax0 - x0, ay0 - y0, ax1 - x0, ay1 - y0))), (ax0, ay0))


def canvas(col=(0, 0, 0)):
    return Image.new("RGB", (OUT_W * SS, OUT_H * SS), col)


def zoom(img, z, cx, cy):
    if z <= 1.001:
        return img
    cw, ch = img.width / z, img.height / z
    x0 = clamp(cx * SD - cw / 2, 0, img.width - cw)
    y0 = clamp(cy * SD - ch / 2, 0, img.height - ch)
    return img.resize(img.size, Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def beam(p, x, y, ang, length, spread, alpha=70, col=(210, 225, 255)):
    """Flashlight cone."""
    a0, a1 = ang - spread, ang + spread
    p.poly([(x, y), (x + math.cos(a0) * length, y + math.sin(a0) * length),
            (x + math.cos(a1) * length, y + math.sin(a1) * length)], col + (alpha,))
    p.poly([(x, y), (x + math.cos(ang - spread * 0.45) * length, y + math.sin(ang - spread * 0.45) * length),
            (x + math.cos(ang + spread * 0.45) * length, y + math.sin(ang + spread * 0.45) * length)], col + (alpha // 2,))


def mouth(speaker, t):
    for L in TL["lines"].values():
        if L["speaker"] == speaker and L["start"] <= t < L["start"] + L["duration"]:
            i = int((t - L["start"]) * FPS)
            return L["mouth"][i] if i < len(L["mouth"]) else 0.0
    return 0.0


def W(lid, word):
    return AP.word_at(TL, lid, word)


def compute_events():
    L = TL["lines"]
    sc = {s["scene"]: s for s in TL["scenes"]}
    ev = {"scene": sc,
          "rule": W("l01", "Rule"), "freeze1": W("l03", "Great"),
          "ritual": W("l04", "ritual"), "midnight": W("l04", "midnight"), "breaks": W("l04", "breaks"),
          "killer": W("l06", "running"),
          "scream": W("l07", "AAAH"), "freeze2": W("l07", "Sorry"), "slam": W("l07", "floor"),
          "ring": sc[4]["start"] + 2.6, "creak": W("l08", "loud"),
          "survive": W("l09", "YOU"), "strategy": W("l10", "Strategy")}
    ev["trip"] = ev["scream"] - 0.38
    ev["ring_end"] = L["l08"]["start"] - 0.15
    ev["reveal"] = ev["creak"] + 2.1
    ev["faint"] = sc[5]["start"] + 0.4
    ev["poke1"], ev["poke2"] = ev["faint"] + 2.8, ev["faint"] + 3.3
    ev["shrug"] = ev["faint"] + 4.0
    ev["leave"] = ev["faint"] + 5.0
    ev["credits"] = L["l10"]["start"] + L["l10"]["duration"] + 1.0
    return ev


# ==========================================================================
# Characters (original): me, the final girl, the genius, the masked killer
# ==========================================================================
LOOKS = {
    "me": dict(top=(62, 74, 64), top2=(48, 58, 50), pants=(48, 52, 66), hair=(52, 36, 28)),
    "girl": dict(top=(120, 34, 40), top2=(92, 24, 30), pants=(40, 42, 52), hair=(30, 22, 20)),
    "genius": dict(top=(72, 62, 112), top2=(56, 48, 90), pants=(70, 66, 58), hair=(26, 22, 20)),
    "killer": dict(top=(16, 16, 20), top2=(10, 10, 14), pants=(14, 14, 18), hair=(10, 10, 14)),
}


def sleeve(p, sx, sy, hx, hy, col, ol, s, hand=SKIN):
    dx, dy = hx - sx, hy - sy
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    p.poly([(sx + nx * 28 * s, sy + ny * 28 * s), (hx + nx * 22 * s, hy + ny * 22 * s),
            (hx - nx * 22 * s, hy - ny * 22 * s), (sx - nx * 28 * s, sy - ny * 28 * s)], col, ol)
    p.el(hx + dx / L * 14 * s, hy + dy / L * 14 * s, 17 * s, 17 * s, hand, ol * 0.7)


def draw_char(p, x, y, s, kind, m=0.0, expr="normal", hands=None, tilt=0.0, knees=0.0, dirt=False, flip=1,
              look=(0.0, 0.0), t=0.0, blush=False, sweat=False):
    """Front-facing figure. (x,y)=feet; s=1 → ~760 px. m=mouth opening from the voice."""
    lk = LOOKS[kind]
    if kind == "killer":
        s *= 1.12
    ca, sa = math.cos(tilt), math.sin(tilt)

    def T(lx, ly):
        X, Y = lx * s * flip, ly * s
        return (x + X * ca - Y * sa, y + X * sa + Y * ca)

    def TP(pts):
        return [T(a, b) for a, b in pts]

    ol = 4 * s
    # legs (knees can shake)
    for side in (-1, 1):
        kx = side * 30 + knees * math.sin(t * 55 + side) * 9
        p.poly(TP([(side * 8, -340), (side * 58, -340), (kx + side * 26, -175), (side * 50, -10), (side * 14, -10),
                   (kx - side * 4, -175)]), lk["pants"], ol)
        p.poly(TP(ell(side * 36, -10, 34, 14, 14)), (24, 22, 26), ol)
    # torso
    if kind == "killer":
        p.poly(TP([(-78, -585), (78, -585), (118, -60), (-118, -60)]), lk["top"], ol, (40, 40, 48))
    else:
        p.poly(TP([(-80, -585), (80, -585), (88, -330), (-88, -330)]), lk["top"], ol)
        if kind == "me":           # hoodie pocket + strings
            p.poly(TP([(-50, -420), (50, -420), (60, -340), (-60, -340)]), lk["top2"], ol * 0.7)
            for sx_ in (-14, 14):
                p.line(TP([(sx_, -575), (sx_, -500)]), (200, 200, 190), 3 * s)
        elif kind == "girl":       # jacket over a grey top
            p.poly(TP([(-22, -585), (22, -585), (18, -330), (-18, -330)]), (110, 112, 118))
        elif kind == "genius":     # sweater vest over a white shirt + tie
            p.poly(TP([(-30, -585), (0, -520), (30, -585)]), (235, 235, 230))
            p.poly(TP([(-6, -560), (6, -560), (10, -470), (0, -455), (-10, -470)]), (150, 40, 40))
    # arms
    hands = hands or [(-110, -330), (110, -330)]
    for i, side in enumerate((-1, 1)):
        hx, hy = T(*hands[i])
        shx, shy = T(side * 72, -565)
        sleeve(p, shx, shy, hx, hy, lk["top"] if side > 0 else lk["top2"], ol, s,
               hand=(30, 30, 34) if kind == "killer" else SKIN)
    # neck + head
    hc = T(0, -655)
    if kind == "killer":
        p.poly(TP(ell(0, -650, 70, 82, 36)), lk["top"], ol, (40, 40, 48))            # hood
        p.poly(TP(ell(0, -642, 46, 58, 36)), MASK, ol * 0.8)                         # blank white mask
        for side in (-1, 1):
            p.poly(TP(ell(side * 18, -658, 9, 7 + 2 * side, 14)), INK)              # eye holes (uneven)
        p.line(TP([(-30, -618), (-12, -612), (6, -616), (20, -626), (32, -640)]), (150, 20, 28), 4.5 * s)
        for i in range(5):                                                       # painted stitches
            xx = -24 + i * 12
            yy = -614 - (i * 5 if i > 2 else 0)
            p.line(TP([(xx, yy - 6), (xx + 2, yy + 6)]), (150, 20, 28), 2.2 * s)
    else:
        p.poly(TP([(-14, -605), (14, -605), (16, -575), (-16, -575)]), SKIN, ol * 0.6)
        if kind == "girl":          # ponytail behind
            p.poly(TP([(20, -700), (60, -690), (88, -600), (70, -540), (50, -600), (30, -660)]), lk["hair"], ol)
        p.poly(TP(ell(0, -650, 46, 56, 36)), SKIN, ol)
        ey = -652
        for side in (-1, 1):
            ex = side * 18
            if expr == "faint":
                p.line(TP([(ex - 9, ey - 9), (ex + 9, ey + 9)]), INK, 3.5 * s)
                p.line(TP([(ex + 9, ey - 9), (ex - 9, ey + 9)]), INK, 3.5 * s)
            elif expr == "proud":
                p.line(TP(bez((ex - 11, ey + 2), (ex, ey - 8), (ex + 11, ey + 2))), INK, 3.5 * s)
            else:
                big = expr in ("scared", "shocked")
                p.poly(TP(ell(ex, ey, 11 if big else 10, 9 if big else 7, 14)), WHITE, 2 * s)
                pr = 2.6 if big else 4.5
                p.poly(TP(ell(ex + look[0] * 4, ey + look[1] * 3, pr, pr, 8)), INK)
            # brows
            if expr in ("nervous", "scared", "embarrassed"):
                pts = [(ex - 11, ey - 14 + (4 if side < 0 else -4) * -1), (ex + 11, ey - 14 + (4 if side < 0 else -4))]
                pts = [(ex - 11, ey - 12 - (0 if side < 0 else 6)), (ex + 11, ey - 12 - (6 if side < 0 else 0))]
            elif expr in ("calm", "smug", "proud"):
                pts = [(ex - 11, ey - 15 + (2 if side < 0 else -2)), (ex + 11, ey - 15 - (2 if side < 0 else -2))]
            elif expr == "shocked":
                pts = [(ex - 11, ey - 22), (ex + 11, ey - 22)]
            else:
                pts = [(ex - 11, ey - 15), (ex + 11, ey - 15)]
            p.line(TP(pts), INK, 3 * s)
        my = -612
        if m > 0.08 or expr == "shocked":
            mm = max(m, 0.5 if expr == "shocked" else 0)
            p.poly(TP(ell(0, my, 7 + 6 * mm, 2 + 11 * mm, 14)), (90, 25, 32), 2 * s)
        elif expr in ("smug", "proud", "calm"):
            p.line(TP(bez((-10, my), (0, my + 5), (12, my - 3))), INK, 3 * s)
        elif expr in ("nervous", "scared", "embarrassed"):
            p.line(TP([(-10, my + 1), (-4, my - 2), (2, my + 1), (8, my - 2), (12, my)]), INK, 2.6 * s)
        else:
            p.line(TP([(-8, my), (8, my)]), INK, 3 * s)
        # hair
        if kind == "me":
            p.poly(TP(ell(0, -666, 52, 48, 20, math.pi, 2 * math.pi) +
                      [(52, -650), (36, -676), (22, -660), (8, -684), (-8, -662), (-24, -682), (-36, -660), (-52, -650)]),
                   lk["hair"], ol)
        elif kind == "girl":
            p.poly(TP(ell(0, -664, 50, 50, 20, math.pi, 2 * math.pi) + [(50, -630), (34, -670), (-20, -676), (-50, -620)]),
                   lk["hair"], ol)
        elif kind == "genius":
            p.poly(TP(ell(0, -668, 50, 46, 20, math.pi, 2 * math.pi) + [(50, -650), (-10, -678), (-50, -650)]), lk["hair"], ol)
            for side in (-1, 1):                    # round glasses
                p.poly(TP(ell(side * 18, -652, 15, 14, 18)), (180, 220, 255, 70), 3 * s)
            p.line(TP([(-4, -654), (4, -654)]), INK, 3 * s)
        if blush:
            for side in (-1, 1):
                p.poly(TP(ell(side * 26, -630, 10, 5, 10)), (230, 110, 110, 150))
        if sweat:
            sx_, sy_ = T(52, -700)
            p.poly([(sx_, sy_ - 20 * s), (sx_ + 11 * s, sy_ + 6 * s), (sx_, sy_ + 14 * s), (sx_ - 11 * s, sy_ + 6 * s)],
                   (150, 205, 255), 2.5 * s)
    if dirt:
        for i in range(16):
            dx_, dy_ = (hash01(i, 3, len(kind)) - 0.5) * 150, -60 - hash01(i, 4, len(kind)) * 640
            col = (110, 18, 20, 200) if i % 3 == 0 else (60, 44, 30, 190)
            p.poly(TP(ell(dx_, dy_, 5 + 9 * hash01(i, 5), 4 + 7 * hash01(i, 6), 8)), col)
    return dict(head=hc, hand_l=T(*hands[0]), hand_r=T(*hands[1]))


# ==========================================================================
# Backgrounds (cached)
# ==========================================================================
def pine(p, x, base, h, col):
    for i in range(5):
        w = h * (0.38 - i * 0.06)
        y = base - i * h * 0.18
        p.poly([(x - w, y), (x + w, y), (x, y - h * 0.38)], col)
    p.rect((x - h * 0.02, base, x + h * 0.02, base + h * 0.08), col)


@functools.lru_cache(maxsize=2)
def bg_cabin():
    img = canvas()
    p = P(img, SD)
    p.vgrad((0, 0, 1080, 1300), (6, 10, 24), (24, 36, 60), 40)
    p.el(800, 300, 70, 70, (225, 230, 240))
    glow(img, SD, 800, 300, 420, (60, 80, 120), 0.8)
    for layer, (base, col, n, hh) in enumerate(((1050, (22, 30, 46), 9, 560), (1150, (14, 20, 32), 7, 700))):
        for i in range(n):
            pine(p, i * 1180 / (n - 1) - 50 + (layer * 60), base + hash01(i, layer) * 40, hh * (0.8 + 0.4 * hash01(i, layer, 1)), col)
        p.rect((0, base - 120, 1080, base), (150, 170, 200, 26))                # fog band
    # cabin
    p.poly([(250, 1180), (250, 900), (830, 900), (830, 1180)], (46, 32, 26), 5)
    for i in range(9):
        p.line([(250, 920 + i * 30), (830, 920 + i * 30)], (34, 24, 20), 3)
    p.poly([(200, 910), (540, 700), (880, 910)], (28, 22, 22), 5)
    p.rect((340, 980, 460, 1080), (255, 170, 80), 5)                              # lit window
    p.line([(400, 980), (400, 1080)], (60, 40, 30), 5)
    p.line([(340, 1030), (460, 1030)], (60, 40, 30), 5)
    glow(img, SD, 400, 1030, 260, (150, 90, 30), 0.6)
    p.rect((600, 1010, 700, 1180), (30, 20, 18), 5)
    p.rect((0, 1180, 1080, 1920), (14, 18, 24))
    for i in range(6):
        p.rect((0, 1150 + i * 40, 1080, 1190 + i * 40), (160, 180, 210, 14))       # ground fog
    return img


@functools.lru_cache(maxsize=2)
def bg_basement():
    img = canvas((20, 16, 16))
    p = P(img, SD)
    for r in range(18):
        off = 0 if r % 2 == 0 else 60
        for c in range(-1, 10):
            v = int(hash01(r, c) * 14)
            p.rect((c * 120 + off + 3, r * 70 + 3, c * 120 + off + 117, r * 70 + 67), (52 + v, 34 + v // 2, 30))
    # ritual symbols (original): circle, three crescents, zigzag runes
    cx, cy = 600, 560
    p.el(cx, cy, 230, 230, None, 9, (170, 20, 24))
    p.el(cx, cy, 170, 170, None, 4, (170, 20, 24))
    for i in range(3):
        a = i * 2 * math.pi / 3 - math.pi / 2
        x, y = cx + math.cos(a) * 110, cy + math.sin(a) * 110
        p.poly(ell(x, y, 40, 40, 16, a + 0.8, a + 0.8 + math.pi * 1.3) + ell(x + math.cos(a) * 14, y + math.sin(a) * 14, 28, 28, 16,
                                                                               a + 0.8 + math.pi * 1.3, a + 0.8)[::1], (170, 20, 24))
    for i in range(10):
        a = i / 10 * 2 * math.pi
        x, y = cx + math.cos(a) * 200, cy + math.sin(a) * 200
        p.line([(x - 10, y - 10), (x + 6, y - 2), (x - 6, y + 4), (x + 10, y + 12)], (170, 20, 24), 4)
    # stairs on the left, door at the top
    for i in range(8):
        p.poly([(0, 1180 - i * 70), (260 - i * 22, 1180 - i * 70), (260 - i * 22, 1110 - i * 70), (0, 1110 - i * 70)], (40, 30, 26), 3)
    p.rect((20, 250, 200, 600), (8, 8, 10), 6, (60, 44, 36))
    p.rect((0, 1180, 1080, 1920), (24, 20, 20))
    return img


@functools.lru_cache(maxsize=2)
def bg_hall():
    img = canvas((10, 12, 18))
    p = P(img, SD)
    cx, cy = 540, 760
    near, far = (-40, 1120, -40, 1500), (420, 660, 620, 900)
    p.poly([(-40, -40), (1120, -40), (660, 620), (420, 620)], (26, 30, 40))      # ceiling
    p.poly([(-40, 1500), (1120, 1500), (660, 900), (420, 900)], (34, 30, 30))    # floor
    p.poly([(-40, -40), (420, 620), (420, 900), (-40, 1500)], (40, 44, 56))      # left wall
    p.poly([(1120, -40), (660, 620), (660, 900), (1120, 1500)], (36, 40, 52))    # right wall
    p.rect((420, 620, 660, 900), (14, 16, 22))
    p.rect((490, 650, 590, 760), (70, 90, 130))                                    # moonlit window at the end
    glow(img, SD, 540, 705, 300, (40, 60, 100), 0.7)
    for i in range(8):                                                             # floorboards
        p.line([(540 + (i - 3.5) * 30, 900), (540 + (i - 3.5) * 420, 1500)], (24, 22, 22), 4)
    # doorway on the right where the trap is set
    p.poly([(860, 260), (1010, 120), (1010, 1290), (860, 1100)], (14, 14, 18), 5, (60, 50, 44))
    p.rect((0, 1500, 1080, 1920), (20, 18, 18))
    return img


@functools.lru_cache(maxsize=2)
def bg_morning():
    img = canvas()
    p = P(img, SD)
    p.vgrad((0, 0, 1080, 1150), (120, 140, 190), (250, 190, 170), 40)
    for i in range(10):
        pine(p, i * 120 - 20, 1100 + hash01(i, 9) * 30, 420 + hash01(i, 8) * 200, (70, 80, 110))
    p.rect((0, 1080, 1080, 1140), (220, 220, 230, 60))
    p.rect((0, 1140, 1080, 1920), (70, 80, 70))
    return img


def police_car(p, x, y, t, flip=1):
    p.rrect((x - 220, y - 120, x + 220, y), 30, (235, 235, 240), 5)
    p.rrect((x - 130, y - 200, x + 110, y - 110), 26, (30, 30, 40), 5)
    p.rect((x - 220, y - 70, x + 220, y - 45), (30, 50, 120))
    for wx in (x - 140, x + 140):
        p.el(wx, y, 46, 46, (20, 20, 24), 5)
    on = int(t * 4) % 2
    p.rrect((x - 70, y - 225, x - 5, y - 200), 6, (255, 40, 40) if on else (90, 20, 20), 3)
    p.rrect((x + 5, y - 225, x + 70, y - 200), 6, (60, 90, 255) if not on else (20, 30, 90), 3)
    glow(p.img, p.k, x + (-40 if on else 40), y - 215, 260, (180, 30, 30) if on else (40, 60, 200), 0.6)


# ==========================================================================
# SCENE 1 — Night, cabin in the fog. "Rule one: never split up." "Okay, we split up." "Great."
# ==========================================================================
def scene1(t):
    s = EV["scene"][1]
    L1, L2 = TL["lines"]["l01"], TL["lines"]["l02"]
    fz = EV["freeze1"]
    tt = min(t, fz)                                    # freeze-frame holds this moment
    img = bg_cabin().copy()
    p = P(img, SD)
    prm = dict(grade=0.8, grain=18, vig=0.8, ca=0.0)
    if tt < L1["start"]:                               # establishing: slow push-in on the cabin
        return zoom(img, 1 + 0.08 * tt / L1["start"], 540, 980), prm
    # group in front of the cabin, flashlight beams
    girl_turn = tt >= L2["start"]
    beam(p, 260, 1180, -1.1 + 0.05 * math.sin(tt), 900, 0.18)
    beam(p, 840, 1170, -2.0 + 0.05 * math.sin(tt * 1.3), 900, 0.18)
    draw_char(p, 250, 1640, 0.9, "girl", mouth("final_girl", tt), "calm",
              hands=[(-110, -330), (260, -560)] if girl_turn else [(-110, -330), (120, -470)], t=tt)
    draw_char(p, 830, 1640, 0.9, "genius", 0, "smug", hands=[(-110, -330), (-60, -470)], t=tt)
    me = draw_char(p, 540, 1760, 1.05, "me", mouth("narrator", tt), "nervous", t=tt, knees=0.5, sweat=True,
                   look=(-1 if girl_turn else 0, 0))
    if tt >= EV["rule"]:                               # rule card
        g = spring(tt - EV["rule"], 14, 6)
        p.rect((140, 330 - 70 * g, 940, 330 + 70 * g), (120, 10, 14, 220), 5, (240, 220, 210))
        if g > 0.5:
            p.text((540, 330), "RULE #1: NEVER SPLIT UP", 58, (250, 240, 230), kind="black")
        if girl_turn:
            p.line([(170, 345), (910, 315)], (250, 240, 230), 9)
    img = zoom(img, 1 + 0.06 * ease((tt - L1["start"]) / 8), 540, 1200)
    if t >= fz:                                        # comedy freeze-frame on my face
        u = t - fz
        img = zoom(img, 1 + 1.6 * ease(u / 0.35), me["head"][0], me["head"][1] + 40)
        prm.update(desat=0.75, freeze=True)
        prm["sweat"] = True
    return img, prm


# ==========================================================================
# SCENE 2 — Basement ritual. The genius explains. I suggest running. The killer appears.
# ==========================================================================
def scene2(t):
    L4, L5, L6 = (TL["lines"][k] for k in ("l04", "l05", "l06"))
    img = bg_basement().copy()
    p = P(img, SD)
    swing = math.sin(t * 1.6) * 0.25                   # swinging bulb
    bx, by = 600 + math.sin(swing) * 320, 120 + math.cos(swing) * 300
    p.line([(600, 0), (bx, by)], (20, 20, 20), 4)
    p.el(bx, by, 18, 24, (255, 230, 170))
    glow(img, SD, bx, by + 300, 800, (120, 90, 50), 0.6)
    glow(img, SD, 600, 560, 340, (90, 10, 10), 0.4 + 0.15 * math.sin(t * 5))   # symbols pulse
    prm = dict(grade=0.75, grain=18, vig=0.85, ca=0.4)
    if t >= EV["killer"]:                              # QUICK CUT: killer at the top of the stairs
        u = t - EV["killer"]
        img = bg_basement().copy()
        p = P(img, SD)
        fl = hash01(int(t * 20), 3) > 0.35
        glow(img, SD, 110, 420, 420, (60, 70, 100), 0.9 if fl else 0.2)
        draw_char(p, 110, 600, 0.45, "killer", t=t)
        img = zoom(img, 1.9 + 0.3 * ease(u / 2.5), 130, 470)
        prm.update(ca=3.0, bright=1.0 if fl else 0.45, shake=max(0, 1 - u / 0.5) * 30)
        return img, prm
    g_talk = L4["start"] <= t < L4["start"] + L4["duration"]
    draw_char(p, 300, 1700, 1.0, "girl", mouth("final_girl", t), "calm", t=t,
              hands=[(-110, -330), (110, -330)] if t < L5["start"] + 0.6 else [(-110, -330), (-250, -620)])
    draw_char(p, 650, 1640, 1.0, "genius", mouth("genius", t), "smug", t=t,
              hands=[(-110, -330), (-60, -760)] if g_talk else [(-110, -330), (110, -330)])
    if g_talk and int(t * 3) % 2:                      # glasses glint
        glow(img, SD, 668, 1640 - 652, 60, (200, 220, 255), 0.9)
    me_hand = [(-110, -330), (90, -520)] if t >= L6["start"] else None
    draw_char(p, 920, 1880, 1.15, "me", mouth("narrator", t), "nervous", hands=me_hand, t=t, knees=0.4)
    z = 1.0
    for key in ("ritual", "midnight", "breaks"):       # fast-talk punch-ins
        u = t - EV[key]
        if 0 <= u < 0.9:
            z = max(z, 1 + 0.12 * (1 - u / 0.9))
    if t >= L6["start"] - 0.3:
        img = zoom(img, 1.35, 860, 1000)
    else:
        img = zoom(img, z, 650, 1000)
    return img, prm


# ==========================================================================
# SCENE 3 — Hallway. Killer breathing at the end. She sets a trap. I trip over nothing.
# ==========================================================================
def scene3(t):
    s = EV["scene"][3]
    fz0, fz1 = EV["freeze2"], EV["freeze2"] + 1.6
    tt = fz0 if fz0 <= t < fz1 else t
    img = bg_hall().copy()
    p = P(img, SD)
    prm = dict(grade=0.85, grain=20, vig=0.9, ca=0.8)
    # killer: at the end of the hall, then charges after my scream, then the door slams
    if tt < EV["scream"]:
        kd = 0.0
    else:
        kd = ease((tt - EV["scream"] - 0.6) / (EV["slam"] - EV["scream"] - 0.6))
    if tt < EV["slam"]:
        kx, ky, ks = lerp(540, 900, kd), lerp(905, 1300, kd), lerp(0.3, 0.95, kd)
        breathe = math.sin(tt * 2.2) * 0.02
        draw_char(p, kx, ky, ks * (1 + breathe), "killer", t=tt, tilt=0.06 * math.sin(tt * 0.8))
    # the trap: rope + door in the right doorway
    rope_y = 1180
    if tt < EV["slam"]:
        p.line([(860, rope_y), (1010, rope_y - 40)], (170, 150, 110), 7)
        p.poly([(1010, 120), (1080, 60), (1080, 1350), (1010, 1290)], (60, 44, 36), 4)     # door held open
    else:
        u = tt - EV["slam"]
        p.poly([(860, 260), (1010, 120), (1010, 1290), (860, 1100)], (70, 52, 42), 6)        # SLAMMED shut
        p.line([(935, 200), (935, 1180)], (45, 32, 26), 5)
        if u < 0.6:
            for i in range(6):
                p.el(860 + i * 30, 1100 + i * 20, 40 + u * 120, 20 + u * 50, (140, 130, 120, int(160 * (1 - u / 0.6))))
    # final girl, calm, holding the rope
    draw_char(p, 760, 1700, 0.95, "girl", 0, "calm", t=tt,
              hands=[(-110, -330), (130, -480)] if tt < EV["slam"] else [(-110, -330), (110, -330)], flip=-1)
    # me: walk with the flashlight, trip over nothing, fall
    trip = tt >= EV["trip"]
    if not trip:
        me = draw_char(p, 300, 1820, 1.1, "me", mouth("narrator", tt), "scared", t=tt, knees=1.0, sweat=True,
                       hands=[(-110, -330), (150, -470)])
        beam(p, me["hand_r"][0], me["hand_r"][1], -1.75 + 0.15 * math.sin(tt * 3), 1100, 0.17, 80)
        fl_pos = None
    else:
        u = clamp((tt - EV["trip"]) / 0.35)
        me = draw_char(p, lerp(300, 330, u), lerp(1820, 1900, u), 1.1, "me", mouth("narrator", tt),
                       "embarrassed" if tt >= EV["freeze2"] else "scared", t=tt, tilt=lerp(0, 1.25, ease(u)),
                       hands=[(-160, -560), (160, -560)], blush=tt >= EV["freeze2"], sweat=True)
        fl = (lerp(450, 640, ease(u)), lerp(1300, 1560, ease(u)))
        spin = (tt - EV["trip"]) * 9
        p.rrect((fl[0] - 40, fl[1] - 14, fl[0] + 40, fl[1] + 14), 8, (60, 60, 70), 3)
        beam(p, fl[0], fl[1], spin, 900, 0.16, 70)
    if tt >= EV["scream"]:
        u = tt - EV["scream"]
        if u < 0.8:
            prm.update(shake=30 * (1 - u / 0.8), ca=3.0, bright=0.5 if hash01(int(tt * 24)) < 0.4 else 1.0)
    if tt >= EV["slam"]:
        u = tt - EV["slam"]
        if u < 0.5:
            prm.update(shake=40 * (1 - u / 0.5), flash=0.5 * (1 - u / 0.5))
    if fz0 <= t < fz1:                                  # freeze: zoom on my embarrassed face
        u = t - fz0
        img = zoom(img, 1 + 1.4 * ease(u / 0.3), me["head"][0], me["head"][1] + 30)
        prm.update(desat=0.75, freeze=True, shake=0)
    return img, prm


# ==========================================================================
# SCENE 4 — Closet. Silence. The phone rings: MOM. "Why is my ringtone so loud?!" The door opens.
# ==========================================================================
def scene4(t):
    prm = dict(grade=0.9, grain=22, vig=0.92, ca=0.6)
    if EV["ring"] <= t < EV["ring_end"]:                # insert: the phone
        img = canvas((4, 4, 8))
        p = P(img, SD)
        u = t - EV["ring"]
        jx = (hash01(int(t * 40), 1) - 0.5) * 22
        jy = (hash01(int(t * 40), 2) - 0.5) * 14
        glow(img, SD, 540, 900, 700, (70, 90, 140), 0.8)
        p.rrect((320 + jx, 420 + jy, 760 + jx, 1340 + jy), 50, (18, 18, 22), 6, (60, 60, 70))
        p.vgrad((340 + jx, 450 + jy, 740 + jx, 1310 + jy), (60, 80, 140), (20, 24, 50), 30)
        p.text((540 + jx, 560 + jy), "incoming call", 34, (200, 210, 230), kind="bold")
        p.el(540 + jx, 730 + jy, 90, 90, (110, 130, 180), 5, (200, 210, 230))
        p.text((540 + jx, 732 + jy), "M", 90, WHITE)
        p.text((540 + jx, 880 + jy), "MOM", 110, WHITE)
        p.el(440 + jx, 1180 + jy, 52, 52, (220, 50, 50))
        p.el(640 + jx, 1180 + jy, 52 * (1 + 0.1 * math.sin(t * 12)), 52 * (1 + 0.1 * math.sin(t * 12)), (60, 190, 90))
        for i in range(3):                              # vibration marks
            p.line([(270 + jx - i * 20, 800 + i * 70), (240 + jx - i * 20, 820 + i * 70)], WHITE, 6)
            p.line([(810 + jx + i * 20, 800 + i * 70), (840 + jx + i * 20, 820 + i * 70)], WHITE, 6)
        prm.update(grade=0.4, shake=10)
        return img, prm
    img = canvas((6, 6, 10))
    p = P(img, SD)
    opening = clamp((t - EV["creak"]) / 2.1) if t >= EV["creak"] else 0.0
    gap = 1080 * ease(opening) * 0.55
    # light from the hallway through the door gap
    if gap > 2:
        p.rect((1080 - gap, 0, 1080, 1920), (50, 60, 90))
        glow(img, SD, 1080 - gap / 2, 900, 500, (40, 50, 80), 0.6)
    # me crouched, phone glowing
    ph = t >= EV["ring"]
    me = draw_char(p, 470, 1880, 1.45, "me", mouth("narrator", t), "scared", t=t, knees=1.0, sweat=True,
                   hands=[(-60, -560), (40, -600)] if ph else [(-110, -330), (110, -330)], look=(0.8 * opening, 0))
    glow(img, SD, me["head"][0], me["head"][1], 260, (60, 75, 110), 0.7)
    if ph:
        hx, hy = me["hand_r"]
        p.rrect((hx - 30, hy - 60, hx + 30, hy + 40), 8, (120, 150, 220))
        glow(img, SD, hx, hy - 40, 260, (50, 70, 120), 0.8)
    # louvered closet door: slats of cold light across everything
    for i in range(32):
        y = i * 62
        p.rect((0, y, 1080 - gap, y + 26), (4, 4, 8, 185))
        p.rect((0, y + 26, 1080 - gap, y + 34), (110, 130, 170, 40))
    p.rect((1080 - gap - 16, 0, 1080 - gap, 1920), (30, 26, 24), 3)
    if t >= EV["reveal"] - 0.4:                        # the mask in the gap
        u = t - (EV["reveal"] - 0.4)
        draw_char(p, 1080 - gap * 0.45, 2080, 1.6, "killer", t=t, tilt=-0.15)
        if u > 0.4:
            fl = hash01(int(t * 22), 9) < 0.35
            prm.update(shake=max(0, 1 - (u - 0.4) / 0.6) * 34, ca=3.0, bright=0.45 if fl else 1.0)
    if t < EV["ring"]:
        img = zoom(img, 1.15, 470, 1000)
    return img, prm


# ==========================================================================
# SCENE 5 — I faint. The killer pokes me, shrugs, and leaves (thinks I'm dead).
# ==========================================================================
def scene5(t):
    img = canvas((10, 10, 14))
    p = P(img, SD)
    p.rect((0, 0, 1080, 1250), (26, 28, 36))
    p.rect((0, 1250, 1080, 1920), (34, 28, 26))
    for i in range(12):
        p.line([(0, 1250 + i * 60), (1080, 1250 + i * 60)], (26, 22, 20), 3)
    glow(img, SD, 540, 400, 900, (40, 50, 80), 0.6)
    glow(img, SD, 520, 1650, 620, (70, 80, 110), 0.7)                 # pool of moonlight on the floor
    prm = dict(grade=0.85, grain=20, vig=0.85, ca=0.4)
    f = EV["faint"]
    u = clamp((t - f + 0.35) / 0.4)
    if t < f - 0.35:
        draw_char(p, 300, 1650, 1.0, "me", 0, "scared", t=t, knees=1.0, sweat=True)
    else:                                               # eyes roll... thud
        draw_char(p, lerp(300, 120, ease(u)), 1650 + 60 * ease(u), 1.0, "me", 0, "faint" if u > 0.3 else "scared",
                  t=t, tilt=1.45 * ease(u), hands=[(-150, -500), (150, -500)])
        if t - f < 0.3 and t >= f:
            prm.update(shake=20 * (1 - (t - f) / 0.3))
    # the killer
    kx = 900
    lean = 0.0
    hands = [(-110, -330), (110, -330)]
    if t < f + 1.2:
        kx = lerp(1300, 900, ease((t - f) / 1.2))
    elif t < EV["shrug"]:
        kx, lean = 900, -0.35 * ease((t - f - 1.2) / 0.6)
        poke = any(0 <= t - EV[k] < 0.25 for k in ("poke1", "poke2"))
        hands = [(-110, -330), (-260, -250 if poke else -330)]
    elif t < EV["leave"]:
        kx = 900
        g = ease((t - EV["shrug"]) / 0.3)
        hands = [(-180 * g - 110 * (1 - g), -480 * g - 330 * (1 - g)), (180 * g + 110 * (1 - g), -480 * g - 330 * (1 - g))]
    else:
        kx = lerp(900, 1400, ease((t - EV["leave"]) / 2.6))
    draw_char(p, kx, 1680, 1.0, "killer", t=t, tilt=lean, flip=1)
    if EV["shrug"] <= t < EV["leave"]:
        p.text((kx, 820), "¯\\_(ツ)_/¯" if False else "...?", 70, (220, 220, 230))
    return img, prm


# ==========================================================================
# SCENE 6 — Morning. Heroes by the police cars. "How did YOU survive?" "...Strategy." Credits.
# ==========================================================================
CREDITS = [
    ("I GOT TRAPPED IN A HORROR MOVIE...", 54, (230, 230, 235)),
    ("BUT I'M THE USELESS ONE", 54, (200, 40, 40)),
    ("", 40, WHITE),
    ("CAST", 44, (160, 160, 170)),
    ("FINAL GIRL ............ HERSELF", 40, WHITE),
    ("THE GENIUS ............ SOLVED IT", 40, WHITE),
    ("THE MASKED ONE ........ (NO LINES)", 40, WHITE),
    ("MOM ................... CALLING", 40, WHITE),
    ("", 40, WHITE),
    ("GUY WHO FAINTED ............ ME", 46, (255, 225, 90)),
]


def scene6(t):
    prm = dict(grade=0.25, grain=14, vig=0.75, ca=0.0)
    if t >= EV["credits"]:                             # end credits roll, my line stops in the centre
        img = canvas()
        p = P(img, SD)
        u = t - EV["credits"]
        total_h = sum(80 if s else 60 for s, _, _ in CREDITS)
        y0 = lerp(1950, 960 - total_h + 40, ease(u / 4.5))
        y = y0
        for s, size, col in CREDITS:
            if s:
                p.text((540, y), s, size, col, kind="mono" if "...." in s else "black")
            y += 80 if s else 60
        prm.update(grade=0.0, grain=12)
        return img, prm
    img = bg_morning().copy()
    p = P(img, SD)
    police_car(p, 250, 1300, t)
    police_car(p, 840, 1260, t + 0.25)
    for bx in range(0, 1080, 90):                       # bushes
        p.el(bx + 40, 1520, 80, 60, (40, 70, 50))
    # me waking up behind the bushes, totally fine
    wake = ease((t - (EV["scene"][6]["start"] + 1.0)) / 1.0)
    proud = t >= TL["lines"]["l10"]["start"]
    draw_char(p, 860, lerp(1900, 1640, wake), 0.85, "me", mouth("narrator", t), "proud" if proud else "normal", t=t,
              hands=[(-130, -700), (130, -700)] if 0.3 < wake < 1 and not proud else None)
    for bx in range(700, 1080, 90):
        p.el(bx + 40, 1600, 80, 60, (36, 64, 46))
    # heroes: dirty, bloody, orange shock blankets
    shocked = t >= TL["lines"]["l09"]["start"]
    for x, kind, expr in ((260, "girl", "calm"), (520, "genius", "shocked" if shocked else "calm")):
        a = draw_char(p, x, 1820, 1.05, kind, mouth(kind if kind != "girl" else "final_girl", t), expr, t=t, dirt=True,
                      flip=1, look=(1 if (shocked and kind == "genius") else 0, 0))
        hx, hy = a["head"]
        p.poly([(hx - 70, hy + 80), (hx + 70, hy + 80), (hx + 112, hy + 140), (hx + 104, hy + 380), (hx + 60, hy + 360),
                (hx, hy + 400), (hx - 60, hy + 360), (hx - 104, hy + 380), (hx - 112, hy + 140)], (235, 120, 40, 215), 4)
    if proud:
        g = spring(t - EV["strategy"])
        for i in range(5):
            a = i / 5 * 2 * math.pi + t
            sx, sy = 860 + math.cos(a) * 170, 1050 + math.sin(a) * 90
            p.poly([(sx, sy - 22 * g), (sx + 6, sy), (sx, sy + 22 * g), (sx - 6, sy)], (255, 240, 160))
    z = 1.0 if not shocked else 1 + 0.25 * ease((t - TL["lines"]["l09"]["start"]) / 0.4)
    cx = 520 if not proud else 860
    img = zoom(img, 1.25 * z if proud else z, cx, 1150)
    return img, prm


SCENE_FUNCS = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6}


# ==========================================================================
# Post: grade, flicker, shake, chromatic aberration, freeze look, subtitles, grain, vignette
# ==========================================================================
_FX = {}
COLD = np.array([0.82, 0.92, 1.12], np.float32)


def fx_init():
    if _FX.get("size") == (OUT_W, OUT_H):
        return
    rng = np.random.default_rng(3)
    bank = []
    for _ in range(10):
        g = rng.normal(0, 1, (OUT_H // 2, OUT_W // 2)).astype(np.float32)
        gi = Image.fromarray(np.clip(g * 40 + 128, 0, 255).astype(np.uint8), "L").resize((OUT_W, OUT_H), Image.BILINEAR)
        bank.append((np.asarray(gi).astype(np.int16) - 128).astype(np.int8))
    y, x = np.ogrid[0:OUT_H, 0:OUT_W]
    r = np.sqrt(((x - OUT_W / 2) / (OUT_W / 2)) ** 2 + ((y - OUT_H / 2) / (OUT_H / 2)) ** 2).astype(np.float32) / 1.414
    _FX.update(size=(OUT_W, OUT_H), grain=bank, rmap=(r ** 2).astype(np.float32))


SPEAKER_TAG = {"final_girl": ("FINAL GIRL", (255, 120, 120)), "genius": ("GENIUS", (130, 200, 255)), "narrator": (None, None)}


def subtitles(img, t):
    for L in TL["lines"].values():
        if not (L["words"][0]["start"] - 0.1 <= t < L["start"] + L["duration"] + 0.35):
            continue
        chunks, cur = [], []
        for w in L["words"]:
            cur.append(w)
            if w["word"][-1] in ".?!:" or len(" ".join(x["word"] for x in cur)) > 26:
                chunks.append(cur)
                cur = []
        if cur:
            chunks.append(cur)
        act = chunks[0]
        for c in chunks:
            if t >= c[0]["start"] - 0.1:
                act = c
        p = P(img, SO)
        size = 72
        f = font(size * SO, "black")
        sp = f.getlength(" ") / SO * 1.3
        lines, cl, cw = [], [], 0.0
        for w in act:
            ww = f.getlength(w["word"]) / SO
            if cl and cw + sp + ww > 840:
                lines.append((cl, cw))
                cl, cw = [], 0.0
            cl.append((w, ww))
            cw += (sp if len(cl) > 1 else 0) + ww
        lines.append((cl, cw))
        lh = size * 1.18
        y = 1430 - lh * (len(lines) - 1) / 2
        tag, tcol = SPEAKER_TAG[L["speaker"]]
        if tag:
            p.text((540, y - lh * 0.95), tag, 36, tcol, 6, kind="black")
        for ws, lw in lines:
            x = 540 - lw / 2
            for w, ww in ws:
                if t >= w["start"]:
                    hot = t < w["end"] + 0.05
                    p.text((x + 4, y + 5), w["word"], size, (0, 0, 0, 170), anchor="lm")
                    p.text((x, y), w["word"], size, (255, 228, 90) if hot else WHITE, 9, anchor="lm")
                x += ww + sp
            y += lh


def title_card(img, t):
    if t > 4.6:
        return
    a = clamp(min(t / 0.5, (4.6 - t) / 0.5))
    p = P(img, SO)
    p.text((540, 250), "I GOT TRAPPED IN A HORROR MOVIE...", 52, (235, 235, 240, int(255 * a)), 7, (0, 0, 0, int(255 * a)))
    p.text((540, 335), "BUT I'M THE USELESS ONE", 66, (210, 40, 40, int(255 * a)), 8, (0, 0, 0, int(255 * a)))


def render_frame(i):
    fx_init()
    t = i / FPS
    n = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), 6)
    img, prm = SCENE_FUNCS[n](t)
    img = img.reduce(SS)
    sh = prm.get("shake", 0)
    if sh:
        img = ImageChops.offset(img, int((hash01(i, 1) - 0.5) * 2 * sh * SO), int((hash01(i, 2) - 0.5) * 2 * sh * SO))
    a = np.asarray(img, dtype=np.float32)
    g = prm.get("grade", 0.8)
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    de = 0.35 * g + prm.get("desat", 0.0)
    a = a * (1 - de) + lum[..., None] * de
    a *= lerp(np.ones(3, np.float32), COLD, g) * prm.get("bright", 1.0)
    # scene fades
    sc = EV["scene"][n]
    fade = clamp((t - sc["start"]) / 0.35) * clamp((sc["end"] - t) / 0.3)
    if n == 1:
        fade = clamp(t / 1.2) * clamp((sc["end"] - t) / 0.3)
    a *= fade
    if prm.get("flash"):
        a += (255 - a) * prm["flash"]
    a = np.clip(a, 0, 255).astype(np.uint8)
    ca = int(round(prm.get("ca", 0) * 2 * SO))
    if ca:
        a[..., 0] = np.roll(a[..., 0], ca, axis=1)
        a[..., 2] = np.roll(a[..., 2], -ca, axis=1)
    img = Image.fromarray(a)
    if prm.get("freeze"):                                # freeze-frame stamp + sweat drop
        p = P(img, SO)
        p.rect((0, 0, 1080, 1920), None, 18, (240, 240, 240))
        p.poly([(800, 520), (850, 640), (800, 690), (750, 640)], (150, 205, 255), 6, (20, 40, 80))
        p.text((540, 240), "* FREEZE FRAME *", 56, WHITE, 8, kind="black")
    title_card(img, t)
    subtitles(img, t)
    a = np.asarray(img, dtype=np.float32)
    a += (_FX["grain"][(i * 7) % 10].astype(np.float32) * (prm.get("grain", 16) / 40.0))[..., None]
    a *= (1 - prm.get("vig", 0.85) * _FX["rmap"])[..., None]
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SD, SO, TL, EV
    OUT_W, OUT_H, TL, EV = w, h, tl, ev
    SD, SO = w * SS / BASE_W, w / BASE_W


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
           "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", "-shortest", out]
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
    usage, failed = AP.generate_all()           # 1) voices + SFX first (cached)
    TL = AP.build_timeline()                    # 2) timeline from the real clip lengths
    AP.save_timings(TL)
    EV = compute_events()                       # 3) scares pinned to trigger words
    wav = os.path.join(HERE, "horror_useless_mix.wav")
    AP.build_mix(TL, EV, failed, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<24} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage (this project):", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "horror_useless_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "horror_useless.mp4"), 1080, 1920, wav, "medium", 21, a.workers)


if __name__ == "__main__":
    main()
