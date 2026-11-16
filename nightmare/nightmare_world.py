#!/usr/bin/env python3
"""
THE NIGHTMARE WORLD — psychological horror short (2:22, 1080x1920, 30 fps, stereo).

VOICE FIRST: nightmare_audio.py generates/caches every line and sound, then builds the timeline (flex dread
pauses stretched to the target length); word timings -> timings.json. This file draws around it:
  * one function per scene, dark 2-D illustration, desaturated cold colours: the ONLY strong colour is blood red
    (a global "keep only red" grade enforces it)
  * uncanny details: breathing wallpaper, eyes in photos following you, room tilt, lagging reflection
  * 3-4 subliminal single frames of the bloody smile in calm moments (never during the disclaimer)
  * only TWO jump scares (on the sting sound), 1 s of silence before each; no strobing (<= 3 flashes/s,
    no white full-screen flashes)
  * thin, slightly shaking subtitles, word by word, measured + wrapped, inside the Shorts safe zone
    (nothing important in the bottom 20 % or the right 15 %)
Usage:
  export ELEVENLABS_API_KEY=...       # read from the environment only, never printed
  python3 nightmare_world.py --sheet  # contact sheet (every 2 s) + flash check
  python3 nightmare_world.py          # audio -> 720p preview -> 1080x1920 final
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

import nightmare_audio as NA

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
SAFE_CX, SAFE_W = 460, 760          # centre and width of the Shorts safe zone (right 15 % excluded)
OUT_W, OUT_H, SO = BASE_W, BASE_H, 1.0
TL, EV = None, None

DARK = (14, 15, 19)
MID = (44, 48, 56)
PALE = (150, 154, 160)
BLOOD = (118, 6, 10)
BLOOD2 = (165, 14, 20)
SUBLIMINAL = (11.0, 30.0, 61.5, 116.0)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def ease(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


def hash01(*v):
    h = 0
    for x in v:
        h = (h * 1000003 + int(x) * 2654435761 + 11) & 0xFFFFFFFF
    h ^= h >> 15
    h = (h * 2246822519) & 0xFFFFFFFF
    h ^= h >> 13
    return (h & 0xFFFFFF) / float(0x1000000)


@functools.lru_cache(maxsize=48)
def font(px, kind="light"):
    f = {"light": "/usr/share/fonts/opentype/inter/Inter-Light.otf", "thin": "/usr/share/fonts/opentype/inter/Inter-ExtraLight.otf",
         "reg": "/usr/share/fonts/opentype/inter/Inter-Regular.otf"}[kind]
    if not os.path.exists(f):
        f = "/usr/share/fonts/opentype/inter/Inter-Light.otf"
    return ImageFont.truetype(f, max(6, int(px)))


def k(v):
    return v * SO


class D:
    """Scaled RGBA drawing on an image (coordinates in 1080x1920 space)."""

    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def poly(self, pts, fill, ol=None, w=0):
        self.d.polygon([(k(x), k(y)) for x, y in pts], fill=fill, outline=ol, width=int(k(w)) if w else 0)

    def el(self, box, fill, ol=None, w=0):
        x0, y0, x1, y1 = box
        self.d.ellipse([k(x0), k(y0), k(x1), k(y1)], fill=fill, outline=ol, width=int(k(w)) if w else 0)

    def rect(self, box, fill, ol=None, w=0):
        x0, y0, x1, y1 = box
        self.d.rectangle([k(x0), k(y0), k(x1), k(y1)], fill=fill, outline=ol, width=int(k(w)) if w else 0)

    def line(self, pts, fill, w):
        self.d.line([(k(x), k(y)) for x, y in pts], fill=fill, width=max(1, int(k(w))), joint="curve")

    def text(self, xy, s, size, fill, kind="light", anchor="mm"):
        self.d.text((k(xy[0]), k(xy[1])), s, font=font(k(size), kind), fill=fill, anchor=anchor)


def canvas(col=DARK):
    return Image.new("RGB", (OUT_W, OUT_H), col)


def glow(img, cx, cy, r, color, strength=1.0):
    rp = max(2, int(k(r)))
    y, x = np.ogrid[-rp:rp + 1, -rp:rp + 1]
    a = np.clip(1 - np.sqrt(x * x + y * y) / rp, 0, 1) ** 2 * strength
    spr = Image.fromarray((a[..., None] * np.array(color, np.float32)).clip(0, 255).astype(np.uint8))
    x0, y0 = int(k(cx)) - rp, int(k(cy)) - rp
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(img.width, x0 + spr.width), min(img.height, y0 + spr.height)
    if ax1 > ax0 and ay1 > ay0:
        img.paste(ImageChops.add(img.crop((ax0, ay0, ax1, ay1)), spr.crop((ax0 - x0, ay0 - y0, ax1 - x0, ay1 - y0))), (ax0, ay0))


def zoom(img, z, cx, cy):
    if z <= 1.001:
        return img
    w, h = OUT_W / z, OUT_H / z
    x0 = clamp(k(cx) - w / 2, 0, OUT_W - w)
    y0 = clamp(k(cy) - h / 2, 0, OUT_H - h)
    return img.resize((OUT_W, OUT_H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


def drips(d, x, y0, length, t, seed, w=6):
    """Blood dripping down from (x, y0)."""
    L = length * (0.6 + 0.4 * math.sin(t * 0.7 + seed))
    d.line([(x, y0), (x, y0 + L)], BLOOD, w)
    dy = (t * 140 + seed * 37) % 260
    d.el((x - w, y0 + L + dy - w * 1.4, x + w, y0 + L + dy + w * 1.4), BLOOD2)


def bloody_smile(img, cx, cy, s, t, open_k=1.0):
    """The too-wide bloody smile on a dark silhouette (hook, mirror, ending). No eyes, no wounds."""
    d = D(img)
    d.el((cx - 330 * s, cy - 420 * s, cx + 330 * s, cy + 400 * s), (10, 10, 13))                     # head
    d.poly([(cx - 520 * s, cy + 1400 * s), (cx - 420 * s, cy + 520 * s), (cx + 420 * s, cy + 520 * s),
            (cx + 520 * s, cy + 1400 * s)], (10, 10, 13))                                            # shoulders
    glow(img, cx, cy - 120 * s, 520 * s, (40, 44, 52), 0.35)
    w = 290 * s * (0.6 + 0.4 * open_k)
    top = [(cx + w * math.cos(a), cy + 70 * s + 26 * s * math.sin(a)) for a in np.linspace(0.05, math.pi - 0.05, 22)]
    bot = [(cx + w * math.cos(a), cy + 70 * s + (40 + 150 * open_k) * s * math.sin(a)) for a in np.linspace(math.pi - 0.05, 0.05, 22)]
    d.poly(top + bot, (60, 0, 4))
    for i in range(-8, 9):                                                                          # teeth
        tx = cx + i * w / 9.5
        th = (34 + 18 * (1 - abs(i) / 9)) * s
        ty = cy + 70 * s + 26 * s * math.sin(math.acos(clamp(i / 9.6, -1, 1)))
        d.poly([(tx - 13 * s, ty), (tx + 13 * s, ty), (tx + 10 * s, ty + th), (tx - 10 * s, ty + th)], (196, 188, 168))
    for i in range(7):                                                                              # blood from the lips
        x = cx + (i - 3) * w / 3.6
        drips(d, x, cy + 70 * s + 120 * s * open_k, 160 * s, t, i, max(3, 10 * s))


# ==========================================================================
# DISCLAIMER (0-2 s) and HOOK (2-4 s)
# ==========================================================================
@functools.lru_cache(maxsize=2)
def emoji_img(px):
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((70, 70), "🎧", font=f, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        return im.resize((px, int(px * im.height / im.width)), Image.LANCZOS)
    except Exception:  # noqa: BLE001
        return None


def scene_disclaimer(t):
    img = canvas((0, 0, 0))
    a = int(255 * (0.45 + 0.55 * clamp(t / 0.2)))          # quick 0.2 s fade, readable from the very first frame
    d = D(img)
    cx, cy = SAFE_CX, 740
    d.d.arc([k(cx - 150), k(cy - 170), k(cx + 150), k(cy + 130)], 180, 360, fill=(255, 255, 255, a), width=int(k(18)))   # headphones icon
    for side in (-1, 1):
        d.d.rounded_rectangle([k(cx + side * 150 - 40), k(cy - 30), k(cx + side * 150 + 40), k(cy + 130)], radius=int(k(24)),
                              fill=(255, 255, 255, a))
    line = "BEST EXPERIENCED WITH HEADPHONES"
    size = 44
    while font(k(size), "light").getlength(line) + k(size * 1.4) > k(SAFE_W):              # measure; fit the safe zone
        size -= 1
    em = emoji_img(int(k(size * 1.15)))
    tw = font(k(size), "light").getlength(line)
    total = tw + (em.width + k(14) if em else 0)
    x0 = k(cx) - total / 2
    if em:
        e = em.copy()
        e.putalpha(e.getchannel("A").point(lambda v: v * a // 255))
        img.paste(e, (int(x0), int(k(990) - e.height / 2)), e)
        x0 += em.width + k(14)
    d.d.text((x0, k(990)), line, font=font(k(size), "light"), fill=(255, 255, 255, a), anchor="lm")
    d.text((cx, 1062), "turn the sound up", 34, (200, 200, 200, a), "thin")
    return img, dict(grade=False, grain=4)


def scene_hook(t):
    u = t - EV["hook"]
    if u < 1.35:                                    # one flash of the ending, slow push, dim flicker (<= 2 changes)
        img = canvas((6, 6, 8))
        bloody_smile(img, SAFE_CX, 820, 1.0 + 0.08 * u, t)
        dim = 0.7 if 0.55 < u < 0.7 else 1.0
        return img, dict(bright=dim, ca=3, shake=4)
    return canvas((0, 0, 0)), dict(grain=6)


# ==========================================================================
# 1. Bedroom at night, 3:33. I fall asleep.
# ==========================================================================
@functools.lru_cache(maxsize=2)
def bedroom_bg(day=False):
    img = canvas((24, 26, 32) if not day else (120, 118, 112))
    d = D(img)
    d.rect((0, 0, 1080, 1250), (30, 33, 40) if not day else (140, 138, 130))
    d.rect((560, 230, 900, 690), (22, 30, 46) if not day else (220, 222, 215))                 # window
    d.line([(730, 230), (730, 690)], (12, 14, 18), 10)
    d.line([(560, 460), (900, 460)], (12, 14, 18), 10)
    d.rect((0, 1250, 1080, 1920), (18, 18, 22) if not day else (96, 92, 86))
    d.poly([(0, 1300), (860, 1240), (1080, 1300), (1080, 1920), (0, 1920)], (36, 38, 46) if not day else (170, 168, 160))   # bed
    d.el((90, 1260, 430, 1420), (60, 62, 70) if not day else (210, 208, 200))                  # pillow
    d.rect((80, 1060, 300, 1250), (26, 24, 26) if not day else (110, 100, 90))                # nightstand
    if day:
        for i in range(6):                                                                  # sunlight rays
            d.poly([(560 + i * 50, 230), (600 + i * 50, 230), (200 + i * 120, 1920), (120 + i * 120, 1920)], (255, 250, 230, 22))
    return img


def eyelids(img, closed):
    if closed <= 0:
        return img
    d = D(img)
    h = 960 * ease(closed)
    d.rect((0, 0, 1080, h), (0, 0, 0))
    d.rect((0, 1920 - h, 1080, 1920), (0, 0, 0))
    return img


def scene1(t):
    img = bedroom_bg().copy()
    d = D(img)
    d.el((130, 1250, 330, 1400), (90, 92, 98))                                              # my head on the pillow
    d.poly([(100, 1380), (980, 1330), (1080, 1600), (60, 1640)], (52, 56, 66))             # blanket
    d.rect((120, 1090, 270, 1160), (5, 5, 6))                                               # clock: 3:33
    d.text((195, 1125), "3:33", 54, (200, 10, 14), "reg")
    glow(img, 195, 1125, 160, (70, 4, 6), 0.6)
    s0 = EV["scene"]["1"]["start"]
    z = 1 + 0.05 * (t - s0) / 14
    cz = 1 + 0.9 * ease((t - (EV["sleep"] - 4.5)) / 2.0) * (1 - ease((t - EV["sleep"] + 0.5) / 1.5))   # look at the clock
    img = zoom(img, z * cz, lerp(540, 195, ease((t - (EV["sleep"] - 4.5)) / 2.0)), lerp(1000, 1125, ease((t - (EV["sleep"] - 4.5)) / 2.0)))
    img = eyelids(img, (t - EV["sleep"]) / (EV["wake1"] - EV["sleep"]))
    return img, dict(drift=1, bright=1.45)


# ==========================================================================
# 2. The wrong house: breathing wallpaper, scratched-out faces, blood from the ceiling
# ==========================================================================
def wallpaper(d, t, breathe):
    for r in range(0, 2000, 120):
        for c in range(0, 1200, 120):
            cx, cy = c + (60 if (r // 120) % 2 else 0), r
            s = 1 + breathe * math.sin(t * 1.1 + (cx + cy) * 0.002)
            d.poly([(cx, cy - 34 * s), (cx + 22 * s, cy), (cx, cy + 34 * s), (cx - 22 * s, cy)], (52, 56, 60))


def scene2(t):
    img = canvas((34, 37, 42))
    d = D(img)
    wallpaper(d, t, 0.12)                                                                   # the wallpaper breathes
    d.rect((0, 0, 1080, 120), (20, 21, 25))
    d.rect((0, 1450, 1080, 1920), (20, 20, 23))
    for i, (x, y) in enumerate(((150, 520), (420, 470), (690, 560))):                      # family photos, faces scratched out
        d.rect((x, y, x + 210, y + 270), (70, 66, 60), (20, 18, 16), 10)
        d.el((x + 60, y + 50, x + 150, y + 150), (120, 116, 108))
        d.poly([(x + 40, y + 270), (x + 60, y + 165), (x + 150, y + 165), (x + 170, y + 270)], (100, 96, 90))
        for j in range(14):
            a = hash01(i, j) * 6.28
            d.line([(x + 105 + math.cos(a) * 40, y + 100 + math.sin(a) * 40), (x + 105 - math.cos(a) * 45, y + 100 - math.sin(a) * 45)],
                   (55, 6, 8) if j % 3 else (20, 18, 18), 4)
    look = clamp((t - EV["photos"] - 2.0) / 1.5)                                            # one portrait's eyes follow you
    ex = 420 + 105 + lerp(-10, 12, look) * math.sin(t * 0.4)
    for side in (-1, 1):
        d.el((ex + side * 18 - 8, 560 - 6, ex + side * 18 + 8, 560 + 6), (230, 230, 225))
        d.el((ex + side * 18 - 4 + 4 * look, 560 - 3, ex + side * 18 + 4 + 4 * look, 560 + 3), (0, 0, 0))
    s0 = EV["scene"]["2"]["start"]
    pud = ease((t - s0) / 14)                                                              # blood from the ceiling into a puddle
    for i, x in enumerate((300, 560, 760)):
        drips(d, x, 120, 120 + 40 * i, t, i, 7)
    d.el((540 - 360 * pud, 1560 - 50 * pud, 540 + 360 * pud, 1560 + 50 * pud), BLOOD)
    img = img.rotate(1.6 * math.sin(t * 0.35), resample=Image.BILINEAR, fillcolor=(14, 15, 19))   # the room tilts
    focus = ease((t - EV["photos"]) / 2.0) * (1 - ease((t - EV["photos"] - 6.0) / 1.5))
    img = zoom(img, 1.05 + 0.6 * focus, lerp(540, 525, focus), lerp(900, 620, focus))
    img = eyelids(img, 1 - (t - EV["wake1"]) / 1.6)
    return img, dict(drift=1, ca=0.6, bright=1.25)


# ==========================================================================
# 3. Kitchen: my mother, chopping. "Your favorite." JUMP SCARE #1
# ==========================================================================
def mother_back(d, x, y, t, chop):
    d.poly([(x - 130, y), (x - 90, y - 620), (x + 90, y - 620), (x + 130, y)], (26, 26, 30))           # dress
    d.el((x - 70, y - 780, x + 70, y - 610), (34, 30, 30))                                             # head (back)
    d.el((x - 38, y - 820, x + 38, y - 750), (28, 24, 24))                                             # bun
    ay = y - 520 + 70 * chop
    d.line([(x + 80, y - 580), (x + 190, ay)], (26, 26, 30), 34)                                      # arm
    d.line([(x + 190, ay), (x + 260, ay - 20)], (190, 190, 195), 8)                                   # knife


def scene3(t):
    m = EV
    img = canvas((30, 31, 36))
    d = D(img)
    d.rect((0, 0, 1080, 1100), (62, 64, 70))                                                     # lit wall: she reads as a silhouette
    for i in range(6):
        d.rect((60 + i * 170, 300, 200 + i * 170, 520), (40, 42, 46), (20, 20, 22), 4)               # cabinets
    d.rect((0, 1000, 1080, 1120), (40, 40, 44))                                                       # counter
    d.rect((520, 975, 860, 1010), (90, 10, 14))                                                       # cutting board, red
    for i in range(8):
        d.el((520 + hash01(i, 1) * 340, 1000 + hash01(i, 2) * 90, 560 + hash01(i, 1) * 340, 1030 + hash01(i, 2) * 90), BLOOD)
    d.poly([(80, 1400), (1000, 1400), (1080, 1920), (0, 1920)], (30, 30, 34))                          # table
    for i in range(6):
        d.el((150 + i * 140, 1500 + (i % 2) * 80, 300 + i * 140, 1560 + (i % 2) * 80), (90, 6, 10, 200))
    d.line([(540, 0), (540, 180)], (10, 10, 10), 4)
    d.el((515, 180, 565, 230), (210, 200, 170))
    glow(img, 540, 260, 700, (60, 56, 48), 0.6)
    turn = ease((t - m["turn"]) / 1.8)
    if t < m["scare1"]:
        chop = abs(math.sin((t - m["kitchen"] - 0.3) / 0.62 * math.pi)) if t < m["turn"] else 0.3
        if turn < 0.5:
            mother_back(d, 600, 1300, t, chop)
        else:                                                                                      # she is turning...
            d.poly([(600 - 130, 1300), (600 - 90, 680), (600 + 90, 680), (600 + 130, 1300)], (26, 26, 30))
            d.el((600 - 70 + 20 * turn, 520, 600 + 70, 690), (120, 116, 112))
            d.el((600 - 70, 520, 600 + 70 - 90 * turn, 690), (34, 30, 30))
        z = 1 + 0.03 * (t - m["kitchen"]) + 0.35 * ease((t - m["turn"]) / 2.8)
        return zoom(img, z, 600, 700), dict(drift=1, ca=0.4, bright=1.3)
    # JUMP SCARE #1: no face, smooth skin, a red smile slowly cut into it
    u = t - m["scare1"]
    img = canvas((8, 8, 10))
    d = D(img)
    s = 1.0 + 1.2 * ease(u / 0.18)
    cx, cy = SAFE_CX, 820
    d.poly([(cx - 520 * s, 1920), (cx - 260 * s, cy + 420 * s), (cx + 260 * s, cy + 420 * s), (cx + 520 * s, 1920)], (24, 24, 28))
    d.el((cx - 300 * s, cy - 380 * s, cx + 300 * s, cy + 420 * s), (176, 172, 168))                 # smooth, faceless skin
    glow(img, cx, cy - 150 * s, 300 * s, (40, 40, 40), 0.3)
    cut = ease((u - 0.1) / 2.2)
    w = 260 * s * cut
    if w > 2:
        pts = [(cx + w * math.cos(a), cy + 120 * s + 40 * s * math.sin(a)) for a in np.linspace(0.1, math.pi - 0.1, 24)]
        d.line(pts, BLOOD2, 12 * s)
        for i in range(5):
            drips(d, cx + (i - 2) * w / 2.6, cy + 140 * s + 30 * s, 120 * s, t, i, 6 * s)
    return img, dict(shake=34 * max(0, 1 - u / 0.6), ca=4 * max(0.2, 1 - u), flash=(0.35 if u < 0.1 else 0.0))


# ==========================================================================
# 4. The hallway stretches; bloody handprints keep pace with me
# ==========================================================================
def handprint(d, x, y, s, rot=0.0):
    pts = [(-30, 0), (30, 0), (34, -60), (-34, -60)]
    c = BLOOD
    d.poly([(x + a * s, y + b * s) for a, b in pts], c)
    for i, (fx, L) in enumerate(((-26, 70), (-9, 86), (9, 84), (26, 70))):
        d.line([(x + fx * s, y - 58 * s), (x + fx * s + rot * 6, y - (58 + L) * s)], c, 15 * s)
    d.line([(x - 32 * s, y - 20 * s), (x - 70 * s, y - 60 * s)], c, 14 * s)
    d.line([(x, y + 4 * s), (x + 3 * s, y + 60 * s)], (90, 4, 8, 160), 5 * s)                             # smear


def scene4(t):
    s0 = EV["hall"]
    u = t - s0
    img = canvas((12, 13, 16))
    d = D(img)
    vp = (SAFE_CX, 760 - 40 * math.sin(u * 7))                                          # running bob
    depth = 1 + 0.35 * u                                                                 # the hallway stretches
    far = 120 / depth
    fx0, fx1, fy0, fy1 = vp[0] - far, vp[0] + far, vp[1] - far * 1.4, vp[1] + far * 1.4
    d.poly([(0, 0), (1080, 0), (fx1, fy0), (fx0, fy0)], (26, 27, 31))
    d.poly([(0, 1920), (1080, 1920), (fx1, fy1), (fx0, fy1)], (22, 20, 22))
    d.poly([(0, 0), (fx0, fy0), (fx0, fy1), (0, 1920)], (40, 42, 47))
    d.poly([(1080, 0), (fx1, fy0), (fx1, fy1), (1080, 1920)], (36, 38, 43))
    d.rect((fx0, fy0, fx1, fy1), (4, 4, 5))
    for i in range(12):                                                                   # doors / stairs rhythm
        z = ((i * 0.6 - u * 1.4) % 7.2) + 0.3
        q = 1 / z
        xL = lerp(fx0, 0, q)
        d.line([(xL, lerp(fy0, 0, q)), (xL, lerp(fy1, 1920, q))], (20, 20, 24), 6 * q + 1)
    n = int(u * 2.2)                                                                       # handprints appear, keeping pace
    for i in range(n):
        z = (u * 1.4 - i * 0.62) % 7.0 + 0.4
        if z < 0.4:
            continue
        q = 1 / z
        side = -1 if i % 2 else 1
        x = lerp(vp[0] + side * far, 0 if side < 0 else 1080, q) * 0.9 + (0 if side < 0 else 60) * q
        y = lerp(vp[1], 900, q)
        handprint(d, x, y, 1.6 * q, side)
    if EV["hall"] + 9.0 < t < EV["hall"] + 9.4:                                           # one light flicker
        return img, dict(bright=0.45, ca=1)
    return img, dict(ca=0.8, shake=3, bright=1.5)


# ==========================================================================
# 5. The mirror: my reflection is late... then it stops copying me
# ==========================================================================
def pale_face(d, cx, cy, s, smile=0.0, t=0.0, tilt=0.0):
    d.el((cx - 120 * s, cy - 150 * s, cx + 120 * s, cy + 150 * s), (128, 128, 130))
    d.el((cx - 125 * s, cy - 165 * s, cx + 125 * s, cy - 40 * s), (22, 22, 26))                     # hair
    for side in (-1, 1):
        d.el((cx + side * 45 * s - 16 * s, cy - 10 * s, cx + side * 45 * s + 16 * s, cy + 14 * s), (12, 12, 14))
    if smile <= 0:
        d.line([(cx - 40 * s, cy + 80 * s), (cx + 40 * s, cy + 80 * s)], (40, 30, 30), 5 * s)
        return
    w = 50 * s + 70 * s * smile
    pts = [(cx + w * math.cos(a), cy + 70 * s + 30 * s * smile * math.sin(a)) for a in np.linspace(0.1, math.pi - 0.1, 18)]
    d.poly(pts + [(cx - w * 0.95, cy + 66 * s), (cx + w * 0.95, cy + 66 * s)], (70, 0, 4))
    for i in range(-5, 6):
        d.rect((cx + i * w / 6 - 6 * s, cy + 68 * s, cx + i * w / 6 + 6 * s, cy + 82 * s), (190, 180, 160))
    for i in range(3):
        drips(d, cx + (i - 1) * w / 2, cy + 90 * s, 60 * s, t, i, 4 * s)


def scene5(t):
    m = EV
    img = canvas((20, 22, 25))
    d = D(img)
    for r in range(0, 1300, 90):
        for c in range(0, 1080, 90):
            d.rect((c, r, c + 88, r + 88), (34, 37, 40), (24, 26, 28), 2)                            # tiles
    d.rect((180, 300, 760, 1050), (8, 9, 11), (60, 62, 66), 14)                                       # mirror
    d.rect((150, 1120, 790, 1250), (60, 62, 66))                                                      # sink
    d.el((330, 1150, 610, 1230), (30, 30, 34))
    sway = math.sin(t * 1.3) * 40
    late = math.sin((t - 0.5) * 1.3) * 40                                                             # reflection, half a second late
    stopped = t >= m["stopcopy"]
    rx = SAFE_CX + 10 + (late if not stopped else 0)
    mirror = Image.new("RGB", (OUT_W, OUT_H), (8, 9, 11))
    md = D(mirror)
    md.poly([(rx - 200, 1050), (rx - 150, 860), (rx + 150, 860), (rx + 200, 1050)], (30, 32, 36))
    sm = ease((t - m["stopcopy"] - 0.4) / 1.4) if stopped else 0.0
    pale_face(md, rx, 700, 1.0, sm, t)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rectangle([k(194), k(314), k(746), k(1036)], fill=255)
    img.paste(mirror, (0, 0), mask)
    d = D(img)
    if stopped:
        drips(d, 300, 1036, 80, t, 1, 5)
        drips(d, 640, 1036, 60, t, 2, 5)
    hx = SAFE_CX + 10 + sway                                                                           # me, from behind
    d.el((hx - 160, 1180, hx + 160, 1520), (6, 6, 8))
    d.poly([(hx - 330, 1920), (hx - 260, 1420), (hx + 260, 1420), (hx + 330, 1920)], (6, 6, 8))
    z = 1 + 0.25 * ease((t - m["mirror"]) / 6) + 0.25 * ease((t - m["stopcopy"]) / 3)
    return zoom(img, z, SAFE_CX, 760), dict(drift=1, ca=0.8 if stopped else 0.2, bright=1.25)


# ==========================================================================
# 6. The phone: caller "ME". Then my nightmares, one after another.
# ==========================================================================
def montage(t):
    i = int((t - EV["montage"]) / 1.7)
    u = (t - EV["montage"]) % 1.7
    img = canvas((6, 6, 8))
    d = D(img)
    if i == 0:                                                       # teeth falling into a sink of blood
        d.el((140, 1000, 780, 1300), (40, 40, 44))
        d.el((180, 1030, 740, 1270), BLOOD)
        for j in range(6):
            y = 500 + ((u * 600 + j * 120) % 600)
            x = 300 + j * 60
            d.poly([(x - 14, y), (x + 14, y), (x + 10, y + 34), (x - 10, y + 34)], (205, 198, 180))
    elif i == 1:                                                     # a classroom, everyone staring with black eyes
        for r in range(4):
            for c in range(4):
                x, y = 140 + c * 200, 520 + r * 230
                d.el((x - 55, y - 70, x + 55, y + 60), (110, 110, 112))
                for side in (-1, 1):
                    d.el((x + side * 22 - 12, y - 18, x + side * 22 + 12, y + 8), (0, 0, 0))
                d.rect((x - 80, y + 70, x + 80, y + 150), (30, 30, 34))
    elif i == 2:                                                     # drowning in a red bathtub (looking up)
        img = canvas((50, 2, 6))
        d = D(img)
        glow(img, SAFE_CX, 300, 520, (90, 30, 30), 0.8)
        for j in range(18):
            y = 1600 - ((u * 500 + j * 90) % 1300)
            d.el((300 + hash01(j, 3) * 320, y, 316 + hash01(j, 3) * 320, y + 16), (140, 60, 60))
    else:                                                            # endless dark water
        img = canvas((4, 5, 8))
        d = D(img)
        for j in range(30):
            y = 900 + j * 34
            d.line([(0, y + 10 * math.sin(u * 2 + j)), (1080, y + 10 * math.sin(u * 2 + j + 1))], (20, 24, 30), 3)
    return img


def scene6(t):
    m = EV
    if t >= m["montage"]:
        return montage(t), dict(ca=1.5)
    img = canvas((14, 15, 18))
    d = D(img)
    d.rect((0, 1150, 1080, 1920), (20, 18, 18))
    d.rect((120, 1150, 900, 1210), (34, 30, 28))                                                      # table
    ringing = t < m["answer"]
    jx = (hash01(int(t * 30), 1) - 0.5) * 10 if ringing else 0
    if ringing:
        x0 = SAFE_CX - 150 + jx
        d.d.rounded_rectangle([k(x0), k(560), k(x0 + 300), k(1140)], radius=int(k(30)), fill=(10, 10, 12), outline=(60, 60, 64),
                              width=int(k(6)))
        d.rect((x0 + 18, 590, x0 + 282, 1110), (30, 34, 44))
        glow(img, x0 + 150, 850, 420, (40, 50, 70), 0.7)
        d.text((x0 + 150, 700), "incoming call", 30, (180, 180, 190), "thin")
        d.text((x0 + 150, 820), "ME", 120, (230, 230, 235), "light")
        d.el((x0 + 60, 1000, x0 + 120, 1060), BLOOD2)
        d.el((x0 + 180, 1000, x0 + 240, 1060), (60, 120, 70))
    else:                                                                                              # answered: the call screen, breathing
        glow(img, SAFE_CX, 860, 520, (30, 36, 48), 0.6)
        d.text((SAFE_CX, 760), "ME", 110, (220, 220, 225), "light")
        sec = int(t - m["answer"])
        d.text((SAFE_CX, 880), f"00:{sec:02d}", 46, (160, 160, 170), "thin")
        for j in range(24):
            h = 20 + 60 * abs(math.sin(t * 3 + j * 0.6))
            d.rect((SAFE_CX - 240 + j * 20, 1000 - h / 2, SAFE_CX - 232 + j * 20, 1000 + h / 2), (120, 20, 24))
    return zoom(img, 1 + 0.04 * (t - m["ring"]), SAFE_CX, 860), dict(drift=1)


# ==========================================================================
# 7. The bathtub fills with blood; pale hands pull me under
# ==========================================================================
def scene7(t):
    m = EV
    if t >= m["under"]:                                                                                # underwater, heartbeat slowing
        u = t - m["under"]
        img = canvas((40, 1, 4))
        d = D(img)
        glow(img, SAFE_CX, 200, 600 * (1 - 0.6 * ease(u / 3.4)), (90, 20, 20), 0.9)
        for j in range(26):
            y = 1700 - ((u * 420 + j * 80) % 1600)
            d.el((260 + hash01(j, 7) * 420, y, 276 + hash01(j, 7) * 420, y + 16), (140, 50, 50))
        return img, dict(bright=1 - 0.6 * ease(u / 3.4), ca=1)
    img = canvas((18, 19, 22))
    d = D(img)
    for r in range(0, 1100, 90):
        for c in range(0, 1080, 90):
            d.rect((c, r, c + 88, r + 88), (32, 34, 38), (22, 24, 26), 2)
    d.d.rounded_rectangle([k(70), k(900), k(860), k(1520)], radius=int(k(80)), fill=(150, 150, 152))  # tub
    d.d.rounded_rectangle([k(110), k(940), k(820), k(1480)], radius=int(k(60)), fill=(60, 60, 64))
    lvl = ease((t - m["tub"]) / 5.0)
    d.d.rounded_rectangle([k(110), k(lerp(1480, 960, lvl)), k(820), k(1480)], radius=int(k(60)), fill=BLOOD)
    drips(d, 700, 860, 60, t, 3, 10)
    rise = ease((t - m["tub"] - 3.5) / 3.0)                                                           # pale hands rise
    for i, x in enumerate((260, 420, 600)):
        top = lerp(1000, 640 - 60 * i % 120, rise)
        d.line([(x, 1000), (x + 20 * math.sin(t + i), top)], (170, 172, 176), 34)
        for f in range(4):
            d.line([(x + 20 * math.sin(t + i) - 18 + f * 12, top), (x + 20 * math.sin(t + i) - 22 + f * 15, top - 60)],
                   (170, 172, 176), 10)
    z = 1 + 0.4 * ease((t - m["tub"]) / 8)
    return zoom(img, z, SAFE_CX, 1100), dict(drift=1, ca=0.5, shake=4 * rise)


# ==========================================================================
# 8. Morning. Relief. "Breakfast is ready." 3:33. The reflection. JUMP SCARE #2. SLEEP WELL.
# ==========================================================================
def scene8(t):
    m = EV
    if t >= m["black"]:
        img = canvas((0, 0, 0))
        if t >= m["sleepwell"]:
            a = int(255 * ease((t - m["sleepwell"]) / 1.2))
            D(img).text((SAFE_CX, 900), "SLEEP WELL.", 52, (235, 235, 235, a), "thin")
        return img, dict(grain=5)
    if t >= m["scare2"]:                                                                              # JUMP SCARE #2
        u = t - m["scare2"]
        img = canvas((4, 4, 6))
        bloody_smile(img, SAFE_CX, 800, 0.7 + 1.0 * ease(u / 0.16), t)
        d = D(img)
        for i in range(14):                                                                          # the glass cracks
            a = i / 14 * 6.28 + 0.2
            L = 900 * ease((u - 0.1) / 0.3)
            pts = [(SAFE_CX, 820)] + [(SAFE_CX + math.cos(a + (hash01(i, j) - 0.5) * 0.3) * L * j / 4,
                                       820 + math.sin(a + (hash01(i, j) - 0.5) * 0.3) * L * j / 4) for j in range(1, 5)]
            d.line(pts, (210, 210, 215), 4)
        return img, dict(shake=40 * max(0, 1 - u / 0.7), ca=5, flash=(0.3 if u < 0.1 else 0.0))
    if t < m["walk"]:                                                                                 # bedroom, morning
        img = bedroom_bg(True).copy()
        d = D(img)
        sit = ease((t - m["morning"]) / 0.8)
        d.el((140, lerp(1260, 980, sit), 320, lerp(1400, 1140, sit)), (150, 140, 132))
        d.poly([(100, 1380), (980, 1330), (1080, 1600), (60, 1640)], (180, 178, 170))
        img = eyelids(img, 1 - (t - m["morning"]) / 0.6)
        gasp = 10 * max(0, 1 - (t - m["morning"]) / 1.2)
        return zoom(img, 1.04 + 0.02 * math.sin(t * 0.3), 540, 900), dict(drift=1, shake=gasp, grade_day=True)
    if t < m["turn2"]:                                                                                # kitchen, daylight; clock 3:33
        img = canvas((120, 118, 112))
        d = D(img)
        d.rect((0, 1000, 1080, 1120), (150, 146, 138))
        d.poly([(80, 1400), (1000, 1400), (1080, 1920), (0, 1920)], (130, 126, 118))
        d.el((330, 300, 590, 560), (230, 228, 222), (40, 40, 40), 8)                                      # wall clock
        for hh, L, w in ((3 + 33 / 60, 70, 10), (33, 105, 6)):
            a = (hh / 12 if L == 70 else hh / 60) * 2 * math.pi - math.pi / 2
            d.line([(460, 430), (460 + math.cos(a) * L, 430 + math.sin(a) * L)], (30, 30, 30), w)
        d.text((460, 610), "3:33", 40, (150, 10, 14), "reg")
        cz = ease((t - m["clock333"]) / 1.6)
        return zoom(img, 1 + 1.3 * cz, 460, 450), dict(drift=1, grade_day=True)
    img = canvas((10, 11, 14))                                                                       # the dark window
    d = D(img)
    d.rect((140, 260, 780, 1300), (4, 5, 7), (60, 60, 64), 16)
    d.line([(460, 260), (460, 1300)], (60, 60, 64), 10)
    still = SAFE_CX                                                                                  # my reflection does NOT move
    d.el((still - 110, 560, still + 110, 800), (24, 25, 30))
    d.poly([(still - 230, 1300), (still - 170, 820), (still + 170, 820), (still + 230, 1300)], (24, 25, 30))
    me = math.sin(t * 1.2) * 60                                                                      # ...while I do (foreground)
    d.el((SAFE_CX - 180 + me, 1380, SAFE_CX + 180 + me, 1760), (8, 8, 10))
    z = 1 + 0.4 * ease((t - m["turn2"]) / 4.0)
    params = dict(drift=1, ca=0.6)
    if t >= m["silence2"]:
        params = dict(ca=0.4)                                                                        # frozen
        z = 1.4
    return zoom(img, z, SAFE_CX, 700), params


SCENE_FUNCS = {"D": scene_disclaimer, "H": scene_hook, "1": scene1, "2": scene2, "3": scene3, "4": scene4,
               "5": scene5, "6": scene6, "7": scene7, "8": scene8}


# ==========================================================================
# Post: blood-only colour grade, drift, shake, CA, grain, vignette, subtitles
# ==========================================================================
_FX = {}


def fx_init():
    if _FX.get("size") == (OUT_W, OUT_H):
        return
    rng = np.random.default_rng(4)
    y, x = np.ogrid[0:OUT_H, 0:OUT_W]
    r = np.sqrt(((x - OUT_W / 2) / (OUT_W / 2)) ** 2 + ((y - OUT_H / 2) / (OUT_H / 2)) ** 2) / 1.414
    _FX.update(size=(OUT_W, OUT_H), vig=(1 - 0.7 * r ** 1.8).astype(np.float32)[..., None],
               grain=[(rng.normal(0, 1, ((OUT_H + 1) // 2, (OUT_W + 1) // 2)) * 14).astype(np.int8) for _ in range(8)])


def subtitles(img, t):
    for L in TL["lines"].values():
        if L["id"] == "h00":
            pass
        if not (L["words"][0]["start"] <= t < L["words"][-1]["end"] + 0.7):
            continue
        shown = [w["word"] for w in L["words"] if t >= w["start"]]
        size = 54
        f = font(k(size), "light")
        lines, cur = [], ""
        for wd in shown:                                                       # measure + wrap
            test = (cur + " " + wd).strip()
            if f.getlength(test) > k(SAFE_W):
                lines.append(cur)
                cur = wd
            else:
                cur = test
        lines.append(cur)
        d = ImageDraw.Draw(img, "RGBA")
        y = 1300 - (len(lines) - 1) * 34
        col = (235, 235, 235) if L["speaker"] != "double" else (215, 180, 180)
        for ln in lines:
            jx, jy = (hash01(int(t * 24), 1) - 0.5) * k(3), (hash01(int(t * 24), 2) - 0.5) * k(3)      # slight shake
            d.text((k(SAFE_CX) + jx + k(2), k(y) + jy + k(3)), ln, font=f, fill=(0, 0, 0, 200), anchor="mm")
            d.text((k(SAFE_CX) + jx, k(y) + jy), ln, font=f, fill=col, anchor="mm")
            y += 68


def post(img, prm, t, i):
    fx_init()
    if prm.get("drift"):
        img = zoom(img, 1.03, 540 + 12 * math.sin(t * 0.21), 960 + 16 * math.sin(t * 0.17))
    a = np.asarray(img, dtype=np.float32)
    if prm.get("grade", True):                                                  # desaturate everything except blood red
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        red = np.clip((r - np.maximum(g, b) * 1.5) / 40.0, 0, 1)[..., None]
        cold = np.stack([lum * 0.92, lum * 0.97, lum * 1.06], -1)
        if prm.get("grade_day"):
            cold = np.stack([lum * 1.02, lum * 1.0, lum * 0.95], -1)
        a = a * red + cold * (1 - red)
    a *= prm.get("bright", 1.0)
    if prm.get("flash"):                                                        # dark-red flash (never white)
        a = a * (1 - prm["flash"]) + np.array([120, 0, 0], np.float32) * prm["flash"]
    a = np.clip(a, 0, 255).astype(np.uint8)
    ca = int(round(prm.get("ca", 0) * 2 * SO))
    if ca:
        a[..., 0] = np.roll(a[..., 0], ca, axis=1)
        a[..., 2] = np.roll(a[..., 2], -ca, axis=1)
    img = Image.fromarray(a)
    sh = prm.get("shake", 0)
    if sh:
        img = ImageChops.offset(img, int((hash01(i, 1) - 0.5) * 2 * sh * SO), int((hash01(i, 2) - 0.5) * 2 * sh * SO))
    subtitles(img, t)
    a = np.asarray(img, dtype=np.float32)
    g = np.kron(_FX["grain"][i % 8], np.ones((2, 2), np.int8))[:OUT_H, :OUT_W].astype(np.float32)
    a += g[..., None] * (prm.get("grain", 10) / 10.0)
    a *= _FX["vig"]
    return np.clip(a, 0, 255).astype(np.uint8)


def render_frame(i):
    t = i / FPS
    scene = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), "8")
    if scene not in ("D", "H") and any(abs(t - s) < 0.5 / FPS for s in SUBLIMINAL):     # one hidden frame of the smile
        img = canvas((6, 6, 8))
        bloody_smile(img, SAFE_CX, 820, 0.9, t)
        return post(img, dict(), t, i).tobytes()
    img, prm = SCENE_FUNCS[scene](t)
    return post(img, prm, t, i).tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SO, TL, EV
    OUT_W, OUT_H, SO, TL, EV = w, h, w / BASE_W, tl, ev


def compute_events():
    ev = dict(TL["marks"])
    ev["scene"] = {s["scene"]: s for s in TL["scenes"]}
    return ev


def contact_sheet(path, w=270, h=480, every=2.0):
    _init(w, h, TL, EV)
    times = [x * every for x in range(int(TL["total"] / every) + 1)]
    cols = 12
    sheet = Image.new("RGB", (cols * w, ((len(times) + cols - 1) // cols) * (h + 24)), (40, 40, 40))
    dd = ImageDraw.Draw(sheet)
    for kk, tt in enumerate(times):
        im = Image.frombytes("RGB", (w, h), render_frame(int(round(tt * FPS))))
        x, y = (kk % cols) * w, (kk // cols) * (h + 24)
        sheet.paste(im, (x, y + 24))
        dd.text((x + 4, y + 4), f"{tt:.0f}s", fill=(255, 255, 255))
    sheet.save(path)
    # flash safety: count large luminance jumps per second
    lum = []
    for fi in range(int(TL["total"] * FPS)):
        if fi % 1 == 0:
            a = np.frombuffer(render_frame(fi), np.uint8).reshape(h, w, 3)
            lum.append(a.mean())
    lum = np.array(lum)
    jumps = np.where(np.abs(np.diff(lum)) > 25)[0] / FPS
    worst = max((np.sum((jumps >= s) & (jumps < s + 1)) for s in np.arange(0, TL["total"], 0.5)), default=0)
    print("Wrote", path, "| first frame mean lum %.1f" % lum[0], "| big luminance jumps:", len(jumps),
          "| max per second:", worst, "| at:", [round(x, 2) for x in jumps])


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-maxrate", "8M",
           "-bufsize", "16M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
           "-movflags", "+faststart", "-shortest", out]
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
    usage = NA.generate_all()
    TL = NA.build_timeline()
    NA.save_timings(TL, usage["engine"])
    EV = compute_events()
    if not (132 <= TL["total"] <= 175):
        sys.exit(f"duration {TL['total']} s is outside 2:12-2:55")
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache_sheet.png"))
        return
    wav = os.path.join(HERE, "nightmare_mix.wav")
    NA.build_mix(TL, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']:<2} {s['name']:<34} {s['start']:7.2f} - {s['end']:7.2f}")
    print("ElevenLabs usage:", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "nightmare_world_preview_720p.mp4"), 720, 1280, wav, "veryfast", 23, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "nightmare_world.mp4"), 1080, 1920, wav, "medium", 21, a.workers)


if __name__ == "__main__":
    main()
