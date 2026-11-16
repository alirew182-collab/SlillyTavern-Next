#!/usr/bin/env python3
"""
Horror Monsters After Their Shift — comedy short (68 s, 1080x1920, 30 fps, stereo).

VOICE FIRST: mas_audio.py generates/caches the voices + SFX and builds the timeline from the real clip lengths
(word timings + punchline words -> timings.json). This file draws around it:
  * bright cozy cartoon break room, thick outlines, flat colours, squash-and-stretch
  * the monsters keep their scary designs but cartoony: Gary (tall thin black silhouette, noodle arms, dot eyes),
    the faceless Mother (apron + bun), the Lost Guy (yellow hoodie + red marker), the Boss (short round shadow + tie)
  * comedy timing: quick zoom-in on the face exactly on the punchline word, freeze-frames with a slide whistle
  * bold rounded subtitles, white with black outline, punchline words in yellow, inside the Shorts safe zone
Usage:
  export ELEVENLABS_API_KEY=...             # read from the environment only, never printed
  python3 monsters_after_shift.py --sheet   # contact sheet every 2 s
  python3 monsters_after_shift.py           # audio -> 720p preview -> 1080x1920 final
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

import mas_audio as MA

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
SAFE_CX, SAFE_W = 460, 760
OUT_W, OUT_H, SO = BASE_W, BASE_H, 1.0
TL, EV = None, None
INK = (25, 22, 30)
OL = 7

# where everyone is (feet positions) in the break room
GARY_CHAIR = (300, 1420)
MOM_SPOT = (690, 1430)
LOST_SPOT = (170, 1440)
BOSS_SPOT = (520, 1440)
TABLE = (230, 1230, 720, 1290)
KITTEN = (790, 1450)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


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


@functools.lru_cache(maxsize=48)
def font(px, kind="black"):
    f = {"black": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", "bold": "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"}[kind]
    return ImageFont.truetype(f, max(6, int(px)))


def k(v):
    return v * SO


class D:
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def poly(self, pts, fill, ol=OL):
        self.d.polygon([(k(x), k(y)) for x, y in pts], fill=fill, outline=INK if ol else None, width=int(k(ol)) if ol else 0)

    def el(self, box, fill, ol=OL):
        x0, y0, x1, y1 = box
        self.d.ellipse([k(min(x0, x1)), k(min(y0, y1)), k(max(x0, x1)), k(max(y0, y1))], fill=fill, outline=INK if ol else None,
                       width=int(k(ol)) if ol else 0)

    def rect(self, box, fill, ol=OL, r=0):
        x0, y0, x1, y1 = box
        if r:
            self.d.rounded_rectangle([k(x0), k(y0), k(x1), k(y1)], radius=int(k(r)), fill=fill, outline=INK if ol else None,
                                     width=int(k(ol)) if ol else 0)
        else:
            self.d.rectangle([k(x0), k(y0), k(x1), k(y1)], fill=fill, outline=INK if ol else None, width=int(k(ol)) if ol else 0)

    def line(self, pts, fill, w):
        self.d.line([(k(x), k(y)) for x, y in pts], fill=fill, width=max(1, int(k(w))), joint="curve")
        r = k(w) / 2
        for x, y in (pts[0], pts[-1]):
            self.d.ellipse([k(x) - r, k(y) - r, k(x) + r, k(y) + r], fill=fill)

    def text_fit(self, box, lines, fill, kind="black", max_size=60):
        """Measure and fit sign / label text inside a box (never cut off)."""
        x0, y0, x1, y1 = box
        size = max_size
        while size > 8:
            f = font(k(size), kind)
            if max(f.getlength(l) for l in lines) <= k(x1 - x0 - 12) and size * 1.15 * len(lines) <= (y1 - y0 - 8):
                break
            size -= 1
        f = font(k(size), kind)
        y = (y0 + y1) / 2 - size * 1.15 * (len(lines) - 1) / 2
        for l in lines:
            self.d.text((k((x0 + x1) / 2), k(y)), l, font=f, fill=fill, anchor="mm")
            y += size * 1.15


def bez(p0, p1, p2, n=12):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


def zoom(img, z, cx, cy):
    if z <= 1.001:
        return img
    w, h = OUT_W / z, OUT_H / z
    x0 = clamp(k(cx) - w / 2, 0, OUT_W - w)
    y0 = clamp(k(cy) - h / 2, 0, OUT_H - h)
    return img.resize((OUT_W, OUT_H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


def mouth(spk, t):
    for L in TL["lines"].values():
        if L["speaker"] in (spk, "all") and L["start"] <= t < L["start"] + L["duration"]:
            i = int((t - L["start"]) * FPS)
            return L["mouth"][i] if i < len(L["mouth"]) else 0.0
    return 0.0


# ==========================================================================
# The break room
# ==========================================================================
@functools.lru_cache(maxsize=2)
def room():
    img = Image.new("RGB", (OUT_W, OUT_H), (238, 222, 188))
    d = D(img)
    d.rect((0, 0, 1080, 120), (250, 246, 232), ol=0)
    d.rect((300, 40, 620, 80), (255, 255, 240), r=12)                                   # fluorescent light
    d.rect((0, 1300, 1080, 1920), (205, 190, 160), ol=0)
    for r in range(8):
        for c in range(10):
            if (r + c) % 2:
                d.rect((c * 110, 1300 + r * 85, c * 110 + 110, 1385 + r * 85), (190, 174, 144), ol=0)
    d.rect((40, 380, 210, 1300), (110, 120, 140))                                       # the door (left)
    d.el((175, 820, 195, 840), (220, 200, 90))
    d.rect((260, 220, 470, 470), (255, 255, 255))                                       # posters
    d.text_fit((272, 240, 458, 360), ["HANG IN", "THERE"], (60, 60, 70))
    d.el((330, 370, 400, 440), (230, 160, 90))
    d.rect((500, 220, 720, 470), (255, 240, 200))
    d.text_fit((510, 235, 710, 455), ["SCARE", "WITH A", "SMILE :)"], (190, 60, 60))
    d.rect((60, 200, 220, 340), (255, 255, 255))                                         # calendar
    d.rect((60, 200, 220, 240), (220, 60, 60))
    d.text_fit((66, 240, 214, 300), ["SCARES THIS", "MONTH:"], (40, 40, 40), "bold")
    d.text_fit((66, 296, 214, 338), ["0"], (220, 40, 40))
    d.rect((560, 720, 900, 1040), (220, 225, 230))                                       # fridge
    d.line([(580, 840), (580, 900)], (150, 150, 160), 8)
    d.rect((470, 1000, 900, 1060), (170, 120, 80))                                       # counter
    d.rect((560, 880, 820, 1000), (230, 230, 235))                                       # microwave
    d.rect((580, 900, 740, 985), (60, 70, 80))
    d.rect((760, 900, 805, 985), (200, 200, 205))
    d.rect((780, 1060, 900, 1300), (140, 100, 70))                                       # cupboard
    d.el((890 - 60, 1110, 890 + 10, 1170), (120, 80, 50), ol=0)
    d.rect((730, 560, 820, 700), (170, 110, 70))                                         # sad plant
    for i in range(4):
        a = -1.9 + i * 0.25
        d.line([(775, 560), (775 + math.cos(a) * 70, 560 + 60 + math.sin(-a) * 10)], (110, 140, 70), 10)
    d.rect(TABLE, (200, 150, 100))                                                       # table
    d.rect((TABLE[0] + 20, TABLE[3], TABLE[0] + 50, 1430), (160, 110, 70))
    d.rect((TABLE[2] - 50, TABLE[3], TABLE[2] - 20, 1430), (160, 110, 70))
    return img


# ==========================================================================
# Characters
# ==========================================================================
def draw_gary(d, x, y, s=1.0, sit=False, m=0.0, eyes="tired", mug=True, badge=True, sq=0.0, lift=0.0, shake=0.0, arm_up=False):
    """Tall thin black silhouette, noodle arms, two small white dot eyes, badge, mug."""
    x += shake
    sy, sx = s * (1 - sq), s * (1 + sq * 0.6)
    H = (620 if sit else 960) * sy
    top = y - H - lift
    body = [(x - 48 * sx, y - lift), (x - 40 * sx, top + 110 * sy), (x + 40 * sx, top + 110 * sy), (x + 48 * sx, y - lift)]
    if sit:                                                                                 # bent noodle legs on the chair
        d.rect((x - 90, y - 230, x + 90, y - 200), (120, 90, 70))
        d.rect((x - 80, y - 200, x - 60, y), (120, 90, 70))
        d.line(bez((x, y - 240 - lift), (x + 160, y - 250 - lift), (x + 180, y - lift)), INK, 26 * s)
    d.poly(body, INK)
    head = (x, top + 60 * sy)
    d.el((head[0] - 62 * sx, head[1] - 75 * sy, head[0] + 62 * sx, head[1] + 75 * sy), INK)
    for side in (-1, 1):                                                                   # dot eyes (tired lids)
        ex, ey = head[0] + side * 24 * sx, head[1] - 6 * sy
        if eyes == "pop":
            d.el((ex - 18, ey - 18, ex + 18, ey + 18), (255, 255, 255), 0)
            d.el((ex - 5, ey - 5, ex + 5, ey + 5), INK, 0)
        else:
            d.el((ex - 8, ey - 8, ex + 8, ey + 8), (255, 255, 255), 0)
            if eyes == "tired":
                d.rect((ex - 12, ey - 12, ex + 12, ey - 1), INK, 0)
    if m > 0.08:
        d.el((head[0] - 10 - 8 * m, head[1] + 34 * sy, head[0] + 10 + 8 * m, head[1] + 40 * sy + 18 * m), (150, 40, 50), 0)
    hand = (x + 140 * sx, top + (130 if arm_up else 330) * sy)
    d.line(bez((x + 36 * sx, top + 140 * sy), (x + 150 * sx, top + 230 * sy), hand), INK, 18 * s)
    d.line(bez((x - 36 * sx, top + 140 * sy), (x - 140 * sx, top + 330 * sy), (x - 90 * sx, top + 520 * sy)), INK, 18 * s)
    if badge:                                                                              # HI, I'M GARY (on top of the arms)
        bx, by = x, top + 190 * sy
        d.rect((bx - 50, by, bx + 50, by + 74), (255, 255, 255), 4, r=6)
        d.rect((bx - 50, by, bx + 50, by + 24), (220, 50, 50), 0)
        d.text_fit((bx - 48, by + 1, bx + 48, by + 24), ["HI, I'M"], (255, 255, 255), "bold", 18)
        d.text_fit((bx - 48, by + 26, bx + 48, by + 72), ["GARY"], INK, "black", 32)
    if mug:                                                                                # WORLD'S OKAYEST MONSTER
        mx, my = hand
        d.rect((mx - 10, my - 70, mx + 130, my + 80), (255, 255, 255), 6, r=14)
        d.el((mx + 118, my - 30, mx + 168, my + 40), None, 10)
        d.text_fit((mx - 4, my - 64, mx + 124, my + 74), ["WORLD'S", "OKAYEST", "MONSTER"], (60, 60, 70), "black", 30)
    return head


def draw_mother(d, x, y, s=1.0, sq=0.0, hearts=0.0, t=0.0, holding=None, lift=0.0, shake=0.0, talk=0.0):
    """Smooth faceless head, hair in a bun, apron. Speaking = a little bob."""
    x += shake
    y -= lift + 6 * talk
    sy, sx = s * (1 - sq), s * (1 + sq * 0.6)
    d.poly([(x - 130 * sx, y), (x - 90 * sx, y - 520 * sy), (x + 90 * sx, y - 520 * sy), (x + 130 * sx, y)], (90, 110, 150))
    d.poly([(x - 80 * sx, y - 40), (x - 60 * sx, y - 430 * sy), (x + 60 * sx, y - 430 * sy), (x + 80 * sx, y - 40)], (255, 255, 255))
    head = (x, y - 620 * sy)
    d.el((head[0] - 34 * sx, head[1] - 150 * sy, head[0] + 34 * sx, head[1] - 90 * sy), (110, 70, 50))
    d.el((head[0] - 78 * sx, head[1] - 100 * sy, head[0] + 78 * sx, head[1] + 100 * sy), (238, 222, 205))
    d.poly([(head[0] - 78 * sx, head[1] - 20), (head[0] - 70 * sx, head[1] - 85 * sy), (head[0], head[1] - 105 * sy),
            (head[0] + 70 * sx, head[1] - 85 * sy), (head[0] + 78 * sx, head[1] - 20)], (110, 70, 50))
    if hearts > 0:
        d.el((head[0] - 60, head[1] + 10, head[0] - 25, head[1] + 30), (255, 150, 160, int(200 * hearts)), 0)
        d.el((head[0] + 25, head[1] + 10, head[0] + 60, head[1] + 30), (255, 150, 160, int(200 * hearts)), 0)
        for i in range(5):
            a = t * 2 + i * 1.25
            hx, hy = head[0] + math.cos(a) * 150, head[1] - 60 + math.sin(a) * 60
            r = 22 * hearts
            d.poly([(hx, hy + r), (hx - r, hy - r * 0.2), (hx - r * 0.5, hy - r), (hx, hy - r * 0.5), (hx + r * 0.5, hy - r),
                    (hx + r, hy - r * 0.2)], (240, 70, 100), 3)
    for side in (-1, 1):
        d.line(bez((x + side * 90 * sx, y - 500 * sy), (x + side * 150 * sx, y - 380 * sy), (x + side * 120 * sx, y - 260 * sy)),
               (90, 110, 150), 30 * s)
    if holding == "nuggets":
        bx, by = x + 130, y - 330 * sy
        d.rect((bx - 90, by - 70, bx + 90, by + 70), (230, 60, 50), 6, r=8)
        d.text_fit((bx - 84, by - 64, bx + 84, by + 64), ["NUGGETS"], (255, 220, 60), "black", 40)
    return head


def draw_lost(d, x, y, s=1.0, sq=0.0, m=0.0, sweat=False, lift=0.0, shake=0.0, run=0.0, eyes="worried"):
    """Yellow hoodie, red marker, nervous."""
    x += shake
    y -= lift
    sy, sx = s * (1 - sq), s * (1 + sq * 0.6)
    for side in (-1, 1):
        d.line([(x + side * 30, y - 260 * sy), (x + side * 40 + math.sin(run + side) * 40 * (run > 0), y)], (60, 80, 140), 34 * s)
    d.poly([(x - 110 * sx, y - 240 * sy), (x - 95 * sx, y - 560 * sy), (x + 95 * sx, y - 560 * sy), (x + 110 * sx, y - 240 * sy)],
           (255, 200, 40))
    head = (x, y - 640 * sy)
    d.el((head[0] - 95 * sx, head[1] - 110 * sy, head[0] + 95 * sx, head[1] + 90 * sy), (240, 180, 30))      # hood
    d.el((head[0] - 66 * sx, head[1] - 70 * sy, head[0] + 66 * sx, head[1] + 76 * sy), (240, 205, 170))
    for side in (-1, 1):
        ex, ey = head[0] + side * 24, head[1] - 4
        r = 16 if eyes == "pop" else 9
        d.el((ex - r, ey - r, ex + r, ey + r), (255, 255, 255), 3)
        d.el((ex - 4, ey - 4, ex + 4, ey + 4), INK, 0)
        d.line([(ex - 14, ey - 22 + side * 4), (ex + 14, ey - 22 - side * 4)], INK, 5)
    if m > 0.08:
        d.el((head[0] - 12 - 6 * m, head[1] + 34, head[0] + 12 + 6 * m, head[1] + 40 + 18 * m), (150, 40, 50), 3)
    else:
        d.line([(head[0] - 16, head[1] + 42), (head[0] - 4, head[1] + 36), (head[0] + 8, head[1] + 42), (head[0] + 18, head[1] + 36)], INK, 4)
    hand = (x + 150 * sx, y - 420 * sy)
    d.line(bez((x + 90 * sx, y - 520 * sy), (x + 160 * sx, y - 480 * sy), hand), (255, 200, 40), 30 * s)
    d.rect((hand[0] - 8, hand[1] - 70, hand[0] + 10, hand[1] + 10), (220, 40, 40), 4)                            # red marker
    d.line(bez((x - 90 * sx, y - 520 * sy), (x - 160 * sx, y - 420 * sy), (x - 130 * sx, y - 320 * sy)), (255, 200, 40), 30 * s)
    if sweat:
        sx_, sy_ = head[0] + 80, head[1] - 60
        d.poly([(sx_, sy_ - 22), (sx_ + 12, sy_ + 6), (sx_, sy_ + 16), (sx_ - 12, sy_ + 6)], (140, 200, 255), 3)
    return head


def draw_boss(d, x, y, s=1.0, sq=0.0, m=0.0, lift=0.0, shake=0.0, phone=False, eyes="happy"):
    """Short round shadow with a tie, a clipboard and a giant smile."""
    x += shake
    y -= lift
    sy, sx = s * (1 - sq), s * (1 + sq * 0.6)
    d.el((x - 140 * sx, y - 380 * sy, x + 140 * sx, y), (55, 52, 80))
    head = (x, y - 250 * sy)
    d.poly([(x - 16, y - 170 * sy), (x + 16, y - 170 * sy), (x + 24, y - 60 * sy), (x, y - 40 * sy), (x - 24, y - 60 * sy)], (220, 50, 50), 4)
    for side in (-1, 1):
        ex, ey = x + side * 40, y - 280 * sy
        if eyes == "pop":
            d.el((ex - 20, ey - 20, ex + 20, ey + 20), (255, 255, 255), 3)
            d.el((ex - 5, ey - 5, ex + 5, ey + 5), INK, 0)
        else:
            d.line(bez((ex - 16, ey + 4), (ex, ey - 12), (ex + 16, ey + 4)), (255, 255, 255), 6)
    w = 70 + 8 * m
    d.poly([(x - w, y - 220 * sy), (x + w, y - 220 * sy), (x + w * 0.7, y - 180 * sy + 24 * m), (x - w * 0.7, y - 180 * sy + 24 * m)],
           (255, 255, 255), 4)
    if phone:
        d.rect((x + 110, y - 330 * sy, x + 190, y - 190 * sy), (40, 40, 50), 5, r=10)
        d.rect((x + 118, y - 320 * sy, x + 182, y - 200 * sy), (150, 200, 255), 0)
    else:
        d.rect((x + 100, y - 300 * sy, x + 210, y - 150 * sy), (170, 120, 70), 5, r=6)
        d.rect((x + 112, y - 285 * sy, x + 198, y - 160 * sy), (255, 255, 255), 0)
        for i in range(4):
            d.line([(x + 122, y - 265 * sy + i * 26), (x + 188, y - 265 * sy + i * 26)], (150, 150, 160), 4)
    return head


def draw_kitten(d, x, y, s=1.0, t=0.0, mug=False):
    d.el((x - 60 * s, y - 90 * s, x + 60 * s, y), (255, 255, 255))
    d.el((x - 50 * s, y - 170 * s, x + 50 * s, y - 80 * s), (255, 255, 255))
    for side in (-1, 1):
        d.poly([(x + side * 20 * s, y - 160 * s), (x + side * 48 * s, y - 200 * s), (x + side * 46 * s, y - 140 * s)], (255, 255, 255), 5)
        d.el((x + side * 18 * s - 7, y - 135 * s - 7, x + side * 18 * s + 7, y - 135 * s + 7), INK, 0)
    d.poly([(x - 6, y - 118 * s), (x + 6, y - 118 * s), (x, y - 110 * s)], (255, 150, 160), 0)
    d.line(bez((x + 55 * s, y - 20 * s), (x + 110 * s, y - 40 * s + 10 * math.sin(t * 4)), (x + 100 * s, y - 100 * s)), (255, 255, 255), 16 * s)
    if mug:
        d.rect((x - 110 * s, y - 120 * s, x - 30 * s, y - 20 * s), (255, 255, 255), 5, r=10)
        d.text_fit((x - 106 * s, y - 116 * s, x - 34 * s, y - 24 * s), ["WORLD'S", "OKAYEST", "MONSTER"], (60, 60, 70), "black", 16)


# ==========================================================================
# Comedy camera: punch zoom on the punchline word, freeze-frames
# ==========================================================================
FACE = {}


def punch_zoom(img, t, targets):
    """targets: list of (time, (cx, cy), z, hold). Quick zoom-in on the word, then ease back out."""
    z, c = 1.15, (470, 1000)                                     # base framing: closer on the characters
    for tp, ctr, zz, hold in targets:
        u = t - tp
        if -0.02 <= u < hold + 0.5:
            k_ = ease(u / 0.12) if u < hold else 1 - ease((u - hold) / 0.5)
            if k_ > 0 and 1 + (zz - 1) * k_ > z:
                z, c = 1 + (zz - 1) * k_, ctr
    return zoom(img, z, c[0], c[1])


def freeze_look(img, label=True):
    g = img.convert("L").convert("RGB")
    img = Image.blend(img, g, 0.25)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, OUT_W - 1, OUT_H - 1], outline=(255, 255, 255), width=int(k(22)))
    return img


def sfx_word(img, text, cx, cy, size, fill, rot=0.0, sc=1.0):
    if sc <= 0.05:
        return
    f = font(k(size * sc), "black")
    w = int(f.getlength(text) + k(size * sc))
    h = int(k(size * sc * 1.8))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.text((w / 2, h / 2), text, font=f, fill=fill, anchor="mm", stroke_width=int(k(8 * sc)), stroke_fill=INK)
    im = im.rotate(math.degrees(rot), resample=Image.BICUBIC, expand=True)
    img.paste(im, (int(k(cx) - im.width / 2), int(k(cy) - im.height / 2)), im)


# ==========================================================================
# SCENES
# ==========================================================================
def scene_hook(t):
    """0-2 s: Gary in the doorway in the dark... the light clicks on: badge + mug. Record scratch."""
    if t < 1.0:
        img = Image.new("RGB", (OUT_W, OUT_H), (12, 12, 18))
        d = D(img)
        d.rect((240, 200, 720, 1700), (24, 26, 36), 0)
        head = draw_gary(d, 480, 1700, 1.45, eyes="dots", mug=False, badge=False)
        return zoom(img, 1.15 + 0.05 * t, 480, 700), {}
    img = room().copy()
    d = D(img)
    draw_gary(d, 330, 1440, 1.0, eyes="dots", m=0.0)
    u = t - 1.0
    img = zoom(img, 1.9 - 0.15 * ease(u / 1.0), 340, 720)
    if u > 0.45:
        sfx_word(img, "*record scratch*", SAFE_CX, 1180, 50, (255, 255, 255), -0.05, spring(u - 0.45))
    return img, dict(shake=6 if 0.45 < u < 0.6 else 0)


def base_scene(t, who, gary_sit=True):
    """Everyone in their spot, with mouths and bobs from the voices."""
    img = room().copy()
    d = D(img)
    if "gary" in who:
        sq = 0.18 * math.exp(-(t - EV["room"]) * 6) * math.cos((t - EV["room"]) * 20) if t >= EV["room"] else 0
        draw_gary(d, *GARY_CHAIR, 1.0, sit=gary_sit, m=mouth("gary", t), sq=sq)
    if "mother" in who:
        draw_mother(d, *MOM_SPOT, 0.9, talk=mouth("mother", t), t=t, **who.get("mother", {}))
    if "lost" in who:
        draw_lost(d, *LOST_SPOT, 0.85, m=mouth("lost", t), **who.get("lost", {}))
    if "boss" in who:
        draw_boss(d, *BOSS_SPOT, 1.0, m=mouth("boss", t), **who.get("boss", {}))
    return img


def P(lid):
    return TL["punch_by_line"][lid]


GARY_FACE, MOM_FACE, LOST_FACE, BOSS_FACE = (300, 870), (690, 860), (170, 900), (520, 1180)


def scene1(t):
    """Break room. Gary slumps into his chair. 'I learned how to make lasagna.' Ba-dum-tss."""
    img = base_scene(t, {"gary": {}, "mother": {}})
    if t >= EV["badum1"]:
        sfx_word(img, "ba-dum-tss", 230, 1580 - 300, 48, (255, 220, 60), 0.1, spring(t - EV["badum1"]))
    return punch_zoom(img, t, [(P("g03"), GARY_FACE, 1.9, 0.9)]), {}


def scene2(t):
    """The faceless Mother at the microwave. 'Classic.' ...nuggets."""
    hold = "nuggets" if t >= P("m06") else None
    img = base_scene(t, {"gary": {}, "mother": {"holding": hold}})
    if EV["micro"] <= t < EV["micro"] + 0.8:
        sfx_word(img, "DING!", 690, 820, 60, (255, 230, 80), -0.1, spring(t - EV["micro"]))
    return punch_zoom(img, t, [(P("g05"), GARY_FACE, 1.9, 0.6), (P("m06"), (760, 1000), 1.7, 0.9)]), {}


def scene3(t):
    """The Lost Guy bursts in. 'You're always lost.' '...It's literally my whole thing, Gary.' FREEZE."""
    tt = min(t, EV["freeze1"])
    img = room().copy()
    d = D(img)
    u = tt - EV["burst"]
    if u < 0.5:                                                                          # door bursts open
        d.rect((40, 380, 40 + 170 * (1 - ease(u / 0.2)), 1300), (110, 120, 140))
        sfx_word(img, "BAM!", 240, 520, 70, (255, 120, 60), 0.1, spring(u))
    x = lerp(60, LOST_SPOT[0], ease(u / 0.7))
    draw_gary(d, *GARY_CHAIR, 1.0, sit=True, m=mouth("gary", tt))
    draw_mother(d, *MOM_SPOT, 0.9, talk=mouth("mother", tt), t=tt)
    draw_lost(d, x, LOST_SPOT[1], 0.85, m=mouth("lost", tt), sweat=True, run=tt * 18 if u < 0.7 else 0.0,
              sq=0.15 * math.sin(tt * 30) if u < 0.7 else 0.0)
    img = punch_zoom(img, tt, [(P("g08"), GARY_FACE, 1.9, 0.6), (P("l09"), LOST_FACE, 1.9, 2.0)])
    if t >= EV["freeze1"]:
        img = freeze_look(img)
    return img, {}


def scene4(t):
    """The Boss: performance review. Zero scares. 'the mom is kinda cute.' Hearts. 'three hundred years.'"""
    u = t - EV["boss"]
    bx = lerp(-200, BOSS_SPOT[0], ease(u / 0.6))
    img = room().copy()
    d = D(img)
    draw_gary(d, *GARY_CHAIR, 1.0, sit=True, m=mouth("gary", t), eyes="tired")
    hearts = ease((t - P("b11")) / 0.4) if t >= P("b11") else 0.0
    draw_mother(d, *MOM_SPOT, 0.9, talk=mouth("mother", t), t=t, hearts=hearts)
    draw_lost(d, *LOST_SPOT, 0.85, m=0, sweat=False)
    draw_boss(d, bx, BOSS_SPOT[1], 1.0, m=mouth("boss", t), phone=t >= TL["lines"]["b11"]["start"] - 0.3,
              sq=0.12 * math.sin(t * 14) if u < 0.6 else 0.0)
    return punch_zoom(img, t, [(P("b10"), (140, 270), 2.6, 0.8), (P("b11"), MOM_FACE, 1.9, 1.2), (P("g13"), GARY_FACE, 1.9, 1.2)]), {}


def scene5(t):
    """Lights flicker. They turn. Silence. A tiny kitten. AAAAAAH! Everyone onto the table."""
    m = EV
    img = room().copy()
    d = D(img)
    scream = t >= m["table"] - 1.6
    jump = ease((t - (TL["lines"]["a14"]["start"])) / 0.35)
    sh = (hash01(int(t * 30), 3) - 0.5) * 16 if scream else 0
    eyes = "pop" if t >= m["kitten"] else "tired"
    ty = TABLE[1]
    draw_gary(d, lerp(GARY_CHAIR[0], 420, jump), lerp(GARY_CHAIR[1], ty, jump), 1.0, sit=not jump, eyes=eyes, shake=sh, m=mouth("gary", t))
    draw_mother(d, lerp(MOM_SPOT[0], 600, jump), lerp(MOM_SPOT[1], ty, jump), 0.9, t=t, shake=-sh)
    draw_lost(d, lerp(LOST_SPOT[0], 300, jump), lerp(LOST_SPOT[1], ty, jump), 0.85, shake=sh, sweat=True,
              eyes="pop" if t >= m["kitten"] else "worried", m=mouth("lost", t))
    gx, gy = lerp(GARY_CHAIR[0], 420, jump), lerp(GARY_CHAIR[1], ty, jump)
    bx, by = lerp(BOSS_SPOT[0], gx, jump), lerp(BOSS_SPOT[1], gy - 960 + 30, jump)            # the Boss on top of Gary's head
    draw_boss(d, bx, by, 0.8 if jump else 1.0, shake=-sh, eyes="pop" if t >= m["kitten"] else "happy", m=mouth("boss", t))
    if t >= m["kitten"]:
        draw_kitten(d, *KITTEN, 0.8, t)
        if t < m["kitten"] + 0.9:
            sfx_word(img, "meow", 790, 1180, 44, (255, 255, 255), 0.1, spring(t - m["kitten"]))
    if scream:
        sfx_word(img, "AAAAAAH!", SAFE_CX, 230, 96, (255, 90, 80), -0.06, spring(t - (m["table"] - 1.6)))
    flick = 0.0
    if m["flicker"] <= t < m["turn"]:
        flick = 0.55 if int((t - m["flicker"]) / 0.34) % 2 == 0 else 0.15           # <= 3 changes per second
    elif m["turn"] <= t < m["kitten"]:
        flick = 0.5
    if flick:
        img = Image.blend(img, Image.new("RGB", img.size, (10, 10, 20)), flick)
    if m["kitten"] <= t < m["kitten"] + 0.9:
        img = zoom(img, 1.8, 790, 1350)
    return img, dict(shake=sh * 0.5)


def scene6(t):
    """Freeze-frame on the table, shaking. 'I'm calling in sick tomorrow.' Ba-dum-tss. Title. Post-credit kitten."""
    m = EV
    if t >= m["post"]:                                                               # post-credit: the kitten in Gary's chair
        img = room().copy()
        d = D(img)
        d.rect((GARY_CHAIR[0] - 90, GARY_CHAIR[1] - 230, GARY_CHAIR[0] + 90, GARY_CHAIR[1] - 200), (120, 90, 70))
        d.rect((GARY_CHAIR[0] - 80, GARY_CHAIR[1] - 200, GARY_CHAIR[0] - 60, GARY_CHAIR[1]), (120, 90, 70))
        draw_kitten(d, GARY_CHAIR[0], GARY_CHAIR[1] - 230, 1.2, t, mug=True)
        return zoom(img, 1.6, GARY_CHAIR[0], GARY_CHAIR[1] - 400), {}
    img, _ = scene5(m["table"] - 0.01)
    if t >= m["title"]:
        img = Image.blend(img, Image.new("RGB", img.size, (20, 18, 28)), 0.55)
        d = D(img)
        g = spring(t - m["title"], 12, 6)
        d.rect((SAFE_CX - 400 * g, 700, SAFE_CX + 400 * g, 1060), (255, 220, 60), 10, r=40)
        if g > 0.4:
            d.text_fit((SAFE_CX - 380, 720, SAFE_CX + 380, 1040), ["MONSTERS", "ARE PEOPLE", "TOO"], INK, "black", 110)
        return img, {}
    d = D(img)
    if t >= m["badum2"]:
        sfx_word(img, "ba-dum-tss", 250, 1300, 48, (255, 220, 60), 0.1, spring(t - m["badum2"]))
    img = punch_zoom(img, t, [(P("g16"), (420, 360), 1.6, 0.5)])
    return freeze_look(img), dict(shake=(hash01(int(t * 30), 9) - 0.5) * 6)


SCENES = {"H": scene_hook, "1": scene1, "2": scene2, "3": scene3, "4": scene4, "5": scene5, "6": scene6}


# ==========================================================================
# Subtitles + output
# ==========================================================================
def subtitles(img, t):
    for L in TL["lines"].values():
        if not (L["words"][0]["start"] <= t < L["words"][-1]["end"] + 0.5):
            continue
        shown = [w for w in L["words"] if t >= w["start"]]
        size = 58
        f = font(k(size), "black")
        sp = f.getlength(" ")
        lines, cur, cw = [], [], 0.0
        for w in shown:                                                     # measure + wrap
            ww = f.getlength(w["word"])
            if cur and cw + sp + ww > k(SAFE_W):
                lines.append((cur, cw))
                cur, cw = [], 0.0
            cur.append((w, ww))
            cw += (sp if len(cur) > 1 else 0) + ww
        lines.append((cur, cw))
        d = ImageDraw.Draw(img, "RGBA")
        y = 1360 - (len(lines) - 1) * 36
        for ws, lw in lines:
            x = k(SAFE_CX) - lw / 2
            for w, ww in ws:
                col = (255, 225, 50) if w["punch"] else (255, 255, 255)
                d.text((x, k(y)), w["word"], font=f, fill=col, anchor="lm", stroke_width=int(k(7)), stroke_fill=(0, 0, 0))
                x += ww + sp
            y += 72


def render_frame(i):
    t = i / FPS
    scene = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), "6")
    img, prm = SCENES[scene](t)
    sh = prm.get("shake", 0)
    if sh:
        img = ImageChops.offset(img, int(k(sh)), int(k(sh * 0.6)))
    if scene != "H" and t < EV["title"]:
        subtitles(img, t)
    return img.tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SO, TL, EV
    OUT_W, OUT_H, SO, TL, EV = w, h, w / BASE_W, tl, ev


def compute_events():
    ev = dict(TL["marks"])
    ev["scene"] = {s["scene"]: s for s in TL["scenes"]}
    return ev


def contact_sheet(path, w=270, h=480, every=2.0):
    _init(w, h, TL, EV)
    times = [x * every for x in range(int(TL["total"] / every) + 1)] + [TL["total"] - 0.5]
    cols = 12
    sheet = Image.new("RGB", (cols * w, ((len(times) + cols - 1) // cols) * (h + 24)), (60, 60, 60))
    dd = ImageDraw.Draw(sheet)
    for kk, tt in enumerate(times):
        im = Image.frombytes("RGB", (w, h), render_frame(int(round(tt * FPS))))
        x, y = (kk % cols) * w, (kk // cols) * (h + 24)
        sheet.paste(im, (x, y + 24))
        dd.text((x + 4, y + 4), f"{tt:.0f}s", fill=(255, 255, 255))
    sheet.save(path)
    print("Wrote", path)


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", "-shortest", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(workers, initializer=_init, initargs=(w, h, TL, EV)) as pool:
        for kk, fr in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(fr)
            if kk % 600 == 0:
                print(f"  {os.path.basename(out)} {kk}/{n}", flush=True)
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg failed")
    print("Wrote", out)


def main():
    global TL, EV
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage = MA.generate_all()
    TL = MA.build_timeline()
    MA.save_timings(TL, usage["engine"])
    EV = compute_events()
    if not (60 <= TL["total"] <= 75):
        sys.exit(f"duration {TL['total']} s is outside 60-75 s")
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache_sheet.png"))
        return
    wav = os.path.join(HERE, "mas_mix.wav")
    MA.build_mix(TL, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']:<2} {s['name']:<46} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage:", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "monsters_after_shift_preview_720p.mp4"), 720, 1280, wav, "veryfast", 22, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "monsters_after_shift.mp4"), 1080, 1920, wav, "medium", 20, a.workers)


if __name__ == "__main__":
    main()
