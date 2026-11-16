#!/usr/bin/env python3
"""
"I Noclipped Into the Backrooms... But There's Only One Level"  (~83 s, seamless loop, found footage)

VOICE FIRST: backrooms_audio.py generates/caches the narrator (+ the ECHO made from his own audio) and the
SFX, then builds the timeline from the real clip lengths; word timings -> timings.json.
This file renders around that timeline:
  * a NumPy raycaster for the endless yellow rooms (walls, doorways, ceiling light panels, damp carpet),
    slow walking + handheld wobble
  * 2-D close-ups for the wall moments (arrow, door, note, tally marks) and the bedroom
  * camcorder overlay: REC dot, timer, ??/??/???? date, scanlines, VHS noise, colour bleed, vignette
  * small camcorder-style subtitles, measured + wrapped, word by word
  * the last second is the bedroom right before frame 0, so the video loops seamlessly
Usage:
  export ELEVENLABS_API_KEY=...       # read from the environment only, never printed
  python3 backrooms_one_level.py --sheet          # contact sheet + loop-seam check
  python3 backrooms_one_level.py                  # audio -> 720p preview -> 1080x1920 final
"""
import argparse
import functools
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import backrooms_audio as BA

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
RW, RH = 216, 384                    # raycaster resolution (upscaled = soft camcorder look)
OUT_W, OUT_H, SO = BASE_W, BASE_H, 1.0
TL, EV = None, None

WALL = np.array([206, 186, 98], np.float32)
CARPET = np.array([182, 160, 108], np.float32)
CEIL = np.array([214, 208, 168], np.float32)
FOG = np.array([70, 64, 38], np.float32)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


def lerp(a, b, k):
    return a + (b - a) * k


@functools.lru_cache(maxsize=32)
def font(px, kind="mono"):
    f = {"mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
         "monob": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
         "hand": "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf"}[kind]
    return ImageFont.truetype(f, max(6, int(px)))


def W(lid, word, nth=1):
    hits = [w for w in TL["lines"][lid]["words"] if w["word"].lower().strip(".,?!…:'").startswith(word.lower())]
    return hits[nth - 1]["start"]


def compute_events():
    m = TL["marks"]
    sc = {s["scene"]: s for s in TL["scenes"]}
    ev = dict(m)
    ev["scene"] = sc
    ev["fell"] = W("b01", "fell")
    ev["fall"] = W("b01", "through")                    # hard cut to yellow lands on "through"
    ev["arrow"] = W("b03", "arrow")
    ev["hello"] = W("b05", "Hello")
    ev["hand"] = W("b07", "handwriting")
    ev["more"] = W("b08", "more")
    ev["exit"] = W("e06", "exit")
    ev["seam"] = sc[7]["start"]
    # walking segments for footsteps: (start, end, gain)
    ev["walking"] = [(ev["fall"] + 0.8, sc[2]["end"], 0.35), (ev["h6"], ev["draw"], 0.35), (ev["h19"], ev["found"], 0.35),
                     (sc[4]["start"], ev["run"], 0.3), (ev["run"], ev["door"], 0.6)]
    return ev


# ==========================================================================
# Raycaster: an endless grid of identical yellow rooms
# ==========================================================================
G, TH = 6.0, 0.12


def _h(cx, cy, k):
    return np.modf(np.abs(np.sin(cx * 12.9898 + cy * 78.233 + k * 37.719) * 43758.5453))[0]


def is_wall(x, y):
    gx, gy = np.mod(x, G), np.mod(y, G)
    cx, cy = np.floor(x / G), np.floor(y / G)
    vert = (gx < TH) & ~((gy > 2.2) & (gy < 3.8)) & (_h(cx, cy, 1) > 0.12)
    horz = (gy < TH) & ~((gx > 2.2) & (gx < 3.8)) & (_h(cx, cy, 2) > 0.12)
    pil = (np.abs(gx - 1.5) < 0.18) & (np.abs(gy - 4.6) < 0.18) & (_h(cx, cy, 3) < 0.35)
    return vert | horz | pil, vert


@functools.lru_cache(maxsize=2)
def _rows():
    y = np.arange(RH, dtype=np.float32)[:, None]
    return y


def raycast(px, py, ang, t, horizon_shift=0.0, flicker_seed=0):
    """Render one RW x RH frame of the Backrooms from (px, py) looking along `ang`."""
    fov = math.radians(58)
    cols = (np.arange(RW, dtype=np.float32) / (RW - 1) - 0.5) * 2 * math.tan(fov / 2)
    rel = np.arctan(cols)
    dx, dy = np.cos(ang + rel), np.sin(ang + rel)
    steps = np.arange(0.06, 24.0, 0.035, dtype=np.float32)
    X = px + dx[:, None] * steps[None, :]
    Y = py + dy[:, None] * steps[None, :]
    hit, vert = is_wall(X, Y)
    first = np.argmax(hit, axis=1)
    has = hit[np.arange(RW), first]
    dist = np.where(has, steps[first], 24.0)
    hx, hy = X[np.arange(RW), first], Y[np.arange(RW), first]
    isv = vert[np.arange(RW), first]
    pd = dist * np.cos(rel)                                   # fisheye fix
    hor = RH * 0.5 + horizon_shift
    focal = (RW / 2) / math.tan(fov / 2)                     # pixels per unit at distance 1
    up, down = 0.62 * focal, 1.05 * focal                   # low ceiling: 0.62 above the eye, floor 1.05 below
    top, bot = hor - up / np.maximum(pd, 0.05), hor + down / np.maximum(pd, 0.05)
    yy = _rows()
    img = np.zeros((RH, RW, 3), np.float32)
    # walls: striped wallpaper, damp stains near the floor
    u = np.where(isv, hy, hx)
    stripe = 0.93 + 0.07 * (np.mod(u * 4.0, 1.0) < 0.5)
    stain = 1 - 0.12 * np.clip(np.sin(u * 0.7) * np.sin(u * 1.9 + 1.3), 0, 1)
    side = np.where(isv, 1.0, 0.86)
    wcol = WALL[None, :] * (stripe * side)[:, None]
    v = (yy - top[None, :]) / np.maximum(1, (bot - top)[None, :])
    wallmask = (yy >= top[None, :]) & (yy < bot[None, :])
    damp = 1 - 0.18 * np.clip((v - 0.75) / 0.25, 0, 1) * stain[None, :]
    fogw = np.exp(-pd / 10.0)
    wpix = wcol[None, :, :] * damp[..., None]
    wpix = wpix * fogw[None, :, None] + FOG * (1 - fogw[None, :, None])
    # floor + ceiling casting
    below = yy > hor
    rd = np.where(below, down / np.maximum(yy - hor, 0.5), up / np.maximum(hor - yy, 0.5))
    rd = rd / np.cos(rel)[None, :]
    wx = px + dx[None, :] * rd
    wy = py + dy[None, :] * rd
    noise = 0.94 + 0.06 * np.sin(wx * 23.1) * np.sin(wy * 19.7)
    fpix = CARPET * noise[..., None]
    lx, ly = np.mod(wx, 2.0), np.mod(wy, 2.0)
    panel = (lx > 0.75) & (lx < 1.25) & (ly > 0.55) & (ly < 1.45)
    pid = np.floor(wx / 2.0) * 7 + np.floor(wy / 2.0) * 13
    flick = np.where(np.mod(pid, 11) == flicker_seed % 11, (np.sin(t * 37 + pid) > -0.2).astype(np.float32), 1.0)
    grid = (np.abs(np.mod(wx, 1.0) - 0.5) > 0.47) | (np.abs(np.mod(wy, 1.0) - 0.5) > 0.47)
    cpix = np.where(panel[..., None], np.array([255, 255, 238], np.float32) * (0.55 + 0.45 * flick)[..., None],
                    CEIL * np.where(grid, 0.82, 1.0)[..., None])
    fogf = np.exp(-rd / 9.0)[..., None]
    fc = np.where(below[..., None], fpix, cpix) * fogf + FOG * (1 - fogf)
    img = np.where(wallmask[..., None], wpix, fc)
    return np.clip(img, 0, 255).astype(np.uint8)


def walk_pose(t, t0, speed=0.55, start=(3.0, 3.0), ang=0.0, turn=0.0):
    """Position along a corridor with handheld wobble."""
    u = t - t0
    a = ang + turn * math.sin(u * 0.15) + 0.03 * math.sin(u * 1.3) + 0.012 * math.sin(u * 3.1)
    d = speed * u
    return start[0] + math.cos(ang) * d, start[1] + math.sin(ang) * d, a, 5 * math.sin(u * 2 * math.pi * 0.9 * speed / 0.55)


def to_frame(arr):
    return Image.fromarray(arr).resize((OUT_W, OUT_H), Image.BILINEAR)


# ==========================================================================
# 2-D shots
# ==========================================================================
def zoomc(img, z, cx, cy):
    """Camera push-in around (cx, cy) in output pixels, box clamped inside the frame."""
    if z <= 1.001:
        return img
    w, h = OUT_W / z, OUT_H / z
    x0 = clamp(cx - w / 2, 0, OUT_W - w)
    y0 = clamp(cy - h / 2, 0, OUT_H - h)
    return img.resize((OUT_W, OUT_H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


def P(img):
    return ImageDraw.Draw(img, "RGBA")


def k(v):
    return v * SO


def wall_closeup(t, push=0.0, sit=0.0):
    """Facing one wall: wallpaper, ceiling panel strip, baseboard, damp carpet."""
    img = Image.new("RGB", (OUT_W, OUT_H), tuple(int(c) for c in WALL))
    d = P(img)
    for i in range(0, 1100, 54):                                   # stripes
        if (i // 54) % 2:
            d.rectangle([k(i), 0, k(i + 27), OUT_H], fill=(196, 176, 90))
    top = 180 - push * 120 + sit * 260
    d.rectangle([0, 0, OUT_W, k(top)], fill=tuple(int(c) for c in CEIL))
    d.rectangle([k(260), k(top - 60), k(820), k(top - 10)], fill=(255, 255, 238))
    floor = 1500 + push * 120 - sit * 120
    d.rectangle([0, k(floor), OUT_W, OUT_H], fill=tuple(int(c) for c in CARPET))
    d.rectangle([0, k(floor - 30), OUT_W, k(floor)], fill=(170, 150, 80))
    for i in range(14):                                            # damp stains
        x, y = (i * 263) % 1080, floor - 40 - (i * 97) % 220
        d.ellipse([k(x - 60), k(y - 20), k(x + 60), k(y + 30)], fill=(150, 130, 60, 40))
    return img


def arrow(d, cx, cy, size, prog, flip=False, col=(190, 20, 25)):
    """Hand-drawn red marker arrow, drawn progressively."""
    s = -1 if flip else 1
    pts = [(cx - s * size, cy), (cx + s * size * 0.6, cy)]
    head = [(cx + s * size * 0.6, cy), (cx + s * size * 0.15, cy - size * 0.45), (cx + s * size * 0.6, cy),
            (cx + s * size * 0.15, cy + size * 0.45)]
    seg = [pts[0], pts[1]] + head[1:2] + [head[0]] + head[3:4]
    L = len(seg) - 1
    n = prog * L
    for i in range(L):
        f = clamp(n - i)
        if f <= 0:
            break
        a, b = seg[i], seg[i + 1]
        d.line([(k(a[0]), k(a[1])), (k(lerp(a[0], b[0], f)), k(lerp(a[1], b[1], f)))], fill=col, width=int(k(26)))


def tallies(d, seed, count, area, col=(40, 30, 25)):
    """Groups of five tally marks covering an area, floor to ceiling."""
    x0, y0, x1, y1 = area
    rng = np.random.default_rng(seed)
    gx, gy = 70, 95
    i = 0
    for row in range(int((y1 - y0) / gy)):
        for c in range(int((x1 - x0) / gx)):
            if i >= count:
                return
            x, y = x0 + c * gx + rng.uniform(-6, 6), y0 + row * gy + rng.uniform(-6, 6)
            cc = (190, 20, 25) if rng.random() < 0.15 else col
            for j in range(4):
                d.line([(k(x + j * 11), k(y)), (k(x + j * 11 + rng.uniform(-3, 3)), k(y + 58))], fill=cc, width=int(k(5)))
            d.line([(k(x - 6), k(y + 44)), (k(x + 44), k(y + 10))], fill=cc, width=int(k(5)))
            i += 1


def bedroom(u):
    """Normal bedroom at night, phone light. u = seconds relative to the start of the video (can be negative)."""
    img = Image.new("RGB", (OUT_W, OUT_H), (16, 20, 36))
    d = P(img)
    d.rectangle([0, 0, OUT_W, k(1400)], fill=(28, 34, 58))                       # wall
    d.rectangle([k(640), k(240), k(980), k(700)], fill=(40, 52, 86))           # window
    d.line([(k(810), k(240)), (k(810), k(700))], fill=(20, 24, 40), width=int(k(10)))
    d.line([(k(640), k(470)), (k(980), k(470))], fill=(20, 24, 40), width=int(k(10)))
    d.rectangle([k(120), k(380), k(340), k(640)], outline=(20, 24, 40), width=int(k(8)))   # picture frame (empty)
    d.rectangle([0, k(1400), OUT_W, OUT_H], fill=(22, 18, 24))
    d.polygon([(0, k(1500)), (k(700), k(1420)), (k(1080), k(1460)), (k(1080), k(1920)), (0, k(1920))], fill=(52, 40, 60))   # bed
    glow = 0.82 + 0.05 * math.sin(2 * math.pi * u / 2.0)
    for r in range(8, 0, -1):                                                  # phone light pool on the wall
        a = int(18 * glow * (9 - r) / 8)
        d.ellipse([k(540 - r * 90), k(1000 - r * 70), k(540 + r * 90), k(1000 + r * 70)], fill=(140, 170, 230, a))
    d.rounded_rectangle([k(430), k(1560), k(650), k(1920)], radius=int(k(30)), fill=(14, 14, 18))   # hand + phone
    d.rounded_rectangle([k(450), k(1585), k(630), k(1920)], radius=int(k(18)), fill=(int(150 * glow), int(180 * glow), int(235 * glow)))
    d.ellipse([k(360), k(1700), k(500), k(1920)], fill=(60, 44, 40))
    return img


def bedroom_lean(t):
    """I lean on the wall... and fall through it (glitch), hard cut on 'through'."""
    u = clamp((t - EV["lean"]) / (EV["fall"] - EV["lean"]))
    img = bedroom(t)
    img = zoomc(img, 1 + 1.6 * ease(u), OUT_W * 0.5, OUT_H * 0.45)
    d = P(img)
    hx = 540 + 80 * math.sin(t * 2)
    d.ellipse([k(hx - 140), k(900 - 120 * u), k(hx + 140), k(1250 - 120 * u)], fill=(70, 52, 48))   # my hand on the wall
    gl = clamp((t - (EV["fell"] - 0.15)) / (EV["fall"] - EV["fell"] + 0.15))
    return img, gl


def door_shot(t):
    """The only door in the whole place. Behind it: the exact same room."""
    img = wall_closeup(t, push=0.2)
    d = P(img)
    x0, y0, x1, y1 = 340, 520, 740, 1500
    o = ease((t - EV["door"] - 0.3) / 1.3)
    if o > 0:                                                                   # behind the door: the same room
        same = to_frame(raycast(3.0, 3.0, 0.0, t, flicker_seed=3))
        inner = same.crop((k(x0), k(y0), k(x1), k(y1)))
        img.paste(inner, (int(k(x0)), int(k(y0))))
    d = P(img)
    d.rectangle([k(x0 - 22), k(y0 - 22), k(x1 + 22), k(y1)], outline=(170, 150, 90), width=int(k(22)))
    pw = (x1 - x0) * (1 - 0.85 * o)
    d.polygon([(k(x0), k(y0)), (k(x0 + pw), k(y0 + 30 * o)), (k(x0 + pw), k(y1 - 30 * o)), (k(x0), k(y1))], fill=(200, 184, 120),
              outline=(150, 130, 80))
    d.ellipse([k(x0 + pw - 50), k(1000), k(x0 + pw - 24), k(1026)], fill=(120, 110, 80))
    return img


def note_shot(t):
    """My note, in my handwriting, surrounded by thousands of tally marks."""
    z = 1 + 0.12 * ease((t - EV["note"]) / 6.0) + 0.35 * ease((t - EV["hand"]) / 1.5)
    img = wall_closeup(t)
    d = P(img)
    tallies(d, 11, 400, (30, 230, 1060, 1480))
    d.rectangle([k(210), k(560), k(870), k(1160)], fill=(244, 240, 226), outline=(200, 190, 160), width=int(k(4)))
    lines = ["DON'T FOLLOW", "THE VOICE.", "THERE IS NO EXIT.", "THERE IS NO", "LEVEL 1.", "— YOU"]
    y = 620
    for i, ln in enumerate(lines):
        size = 54
        while font(k(size), "hand").getlength(ln) > k(600):                    # measure, shrink to fit the paper
            size -= 2
        d.text((k(540 + (i % 2) * 8 - 4), k(y)), ln, font=font(k(size), "hand"), fill=(30, 25, 25), anchor="mt")
        y += 88
    img = zoomc(img, z, OUT_W * 0.5, OUT_H * (0.45 + 0.08 * ease((t - EV["hand"]) / 1.5)))
    return img


def tally_shot(t):
    """I sit down and add one more."""
    sit = ease((t - EV["scene"][6]["start"]) / 1.0)
    img = wall_closeup(t, sit=sit)
    d = P(img)
    tallies(d, 11, 400, (30, 230 + 260 * sit, 1060, 1380))
    p = clamp((t - EV["tally"]) / 0.9)                                          # the new mark
    x, y = 540, 1100
    if p > 0:
        d.line([(k(x), k(y)), (k(x), k(y + 120 * p))], fill=(190, 20, 25), width=int(k(10)))
    hx, hy = x + 30, y + 120 * p
    d.ellipse([k(hx - 60), k(hy - 20), k(hx + 120), k(hy + 160)], fill=(70, 52, 48))       # hand
    d.rectangle([k(hx - 10), k(hy - 50), k(hx + 20), k(hy + 40)], fill=(200, 30, 30))       # red marker
    return img


@functools.lru_cache(maxsize=2)
def room_tile():
    """One identical room from above (with a tiny me adding a tally mark)."""
    n = 240
    im = Image.new("RGB", (n, n), tuple(int(c) for c in CARPET))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, n, 12], fill=tuple(int(c) for c in WALL))
    d.rectangle([0, 0, 12, n], fill=tuple(int(c) for c in WALL))
    d.rectangle([90, 0, 150, 12], fill=tuple(int(c) for c in CARPET))
    d.rectangle([0, 90, 12, 150], fill=tuple(int(c) for c in CARPET))
    for i in range(2):
        for j in range(2):
            d.rectangle([40 + i * 110, 40 + j * 110, 90 + i * 110, 70 + j * 110], fill=(232, 228, 196))
    d.ellipse([20, 170, 50, 200], fill=(40, 34, 30))                            # tiny me, at the wall
    d.rectangle([14, 160, 18, 186], fill=(190, 20, 25))
    return im


def pullback(t):
    """Slow pull-back through the ceiling: an infinite grid of identical rooms, a tiny me in every one."""
    u = clamp((t - EV["pull"]) / (EV["seam"] - EV["pull"]))
    s = int(max(14, 900 * (0.05 ** u)))
    tile = room_tile().resize((s, s), Image.BILINEAR)
    nx, ny = OUT_W // s + 3, OUT_H // s + 3
    arr = np.tile(np.asarray(tile), (ny, nx, 1))
    ox = int((arr.shape[1] - OUT_W) / 2 + s * 0.14) % s
    oy = int((arr.shape[0] - OUT_H) / 2 + s * 0.3) % s
    img = Image.fromarray(np.ascontiguousarray(arr[oy:oy + OUT_H, ox:ox + OUT_W]))
    d = P(img)
    if t >= EV["forever"]:
        a = int(255 * ease((t - EV["forever"]) / 1.5))
        d.rectangle([0, k(820), OUT_W, k(1020)], fill=(0, 0, 0, int(a * 0.55)))
        d.text((OUT_W / 2, k(920)), "LEVEL 0. FOREVER.", font=font(k(86), "monob"), fill=(255, 255, 240, a), anchor="mm")
    flash = clamp(1 - (t - EV["pull"]) / 0.5)
    if flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 240)), flash)
    return img


# ==========================================================================
# SCENES (one function each); each returns (image, glitch amount, overlay label, timer string)
# ==========================================================================
def scene1(t):
    """Bedroom at night; I lean on the wall and fall through it. Hard cut to yellow on 'through'."""
    if t < EV["lean"]:
        return bedroom(t), 0.0, None, "00:00:00"
    if t < EV["fall"]:
        img, gl = bedroom_lean(t)
        return img, gl, None, "00:00:00"
    return scene2(t)


def _timer(sec, hours=0):
    sec = int(sec) + hours * 3600
    return f"{sec // 3600:02d}:{(sec // 60) % 60:02d}:{sec % 60:02d}"


def scene2(t):
    """HOUR 1: endless yellow rooms, buzzing lights. I walk slowly."""
    px, py, a, bob = walk_pose(t, EV["fall"], 0.5, (0.6, 3.0), 0.0, 0.08)
    img = to_frame(raycast(px, py, a, t, bob, 1))
    lab = "HOUR 1" if EV["fall"] + 0.5 <= t < EV["fall"] + 5.0 else None
    return img, clamp(1 - (t - EV["fall"]) / 0.25), lab, _timer(t - EV["fall"])


def scene3(t):
    """Montage: HOUR 6 / I draw an arrow / HOUR 19 / DAY 3 / ...my own arrow, from the other side."""
    if t < EV["draw"]:
        px, py, a, bob = walk_pose(t, EV["h6"], 0.55, (9.0, 0.6), math.pi / 2, 0.08)
        return to_frame(raycast(px, py, a, t, bob, 2)), 0.25 * clamp(1 - (t - EV["h6"]) / 0.2), "HOUR 6", _timer(t - EV["h6"], 6)
    if t < EV["h19"]:
        img = wall_closeup(t)
        arrow(P(img), 540, 900, 260, clamp((t - EV["draw"] - 0.3) / 1.8))
        hx = 540 + 200 * (clamp((t - EV["draw"] - 0.3) / 1.8) - 0.5)
        P(img).ellipse([k(hx - 60), k(960), k(hx + 120), k(1140)], fill=(70, 52, 48))
        return img, 0.0, "HOUR 6", _timer(t - EV["h6"], 6)
    if t < EV["d3"]:
        px, py, a, bob = walk_pose(t, EV["h19"], 0.5, (12.6, 15.0), 0.0, 0.08)
        return to_frame(raycast(px, py, a, t, bob, 4)), 0.25 * clamp(1 - (t - EV["h19"]) / 0.2), "HOUR 19", _timer(t - EV["h19"], 19)
    if t < EV["found"]:
        px, py, a, bob = walk_pose(t, EV["d3"], 0.45, (21.0, 26.0), -math.pi / 2, 0.08)
        return to_frame(raycast(px, py, a, t, bob, 5)), 0.25 * clamp(1 - (t - EV["d3"]) / 0.2), "DAY 3", _timer(t - EV["d3"], 72)
    img = wall_closeup(t)
    arrow(P(img), 540, 900, 260, 1.0, flip=True)                                 # my arrow, pointing back at me
    z = 1 + 0.25 * ease((t - EV["arrow"]) / 1.2)
    img = zoomc(img, z, OUT_W / 2, k(900))
    return img, 0.0, "DAY 3", _timer(t - EV["d3"], 72)


def scene4(t):
    """DAY ???: the voice from far away. I run. The only door. Behind it, the same room. Then: behind me."""
    s0 = EV["scene"][4]["start"]
    if t < EV["run"]:
        px, py, a, bob = walk_pose(t, s0, 0.35, (24.6, 3.0), 0.0, 0.06)
        if t >= EV["hello"] - 0.3:                                             # snapping toward the voice
            a += 0.25 * math.sin(ease((t - EV["hello"] + 0.3) / 1.0) * math.pi)
        return to_frame(raycast(px, py, a, t, bob, 6)), 0.0, "DAY ???", "??:??:??"
    if t < EV["door"]:
        px, py, a, bob = walk_pose(t, EV["run"], 1.6, (27.0, 3.0), 0.0, 0.04)
        return to_frame(raycast(px, py, a, t, bob * 2.6, 6)), 0.08, "DAY ???", "??:??:??"
    if t < EV["same"]:
        return door_shot(t), 0.0, "DAY ???", "??:??:??"
    k_ = ease((t - EV["exit"] + 0.6) / 1.6)                                     # slow turn: the voice is behind me
    px, py, a, bob = walk_pose(t, EV["same"], 0.15, (3.0, 3.0), 0.0, 0.05)
    return to_frame(raycast(px, py, a + math.pi * k_, t, bob, 3)), 0.0, "DAY ???", "??:??:??"


def scene5(t):
    """The note in my own handwriting; tally marks floor to ceiling."""
    return note_shot(t), 0.0, None, "??:??:??"


def scene6(t):
    """I add one more tally. Pull back through the ceiling: LEVEL 0. FOREVER."""
    if t < EV["pull"]:
        return tally_shot(t), 0.0, None, "??:??:??"
    return pullback(t), 0.0, None, "??:??:??"


def scene7(t):
    """Loop seam: the bedroom right before frame 0."""
    return bedroom(t - TL["total"]), 0.0, None, "00:00:00"


SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}


# ==========================================================================
# Camcorder overlay, subtitles, VHS
# ==========================================================================
_FX = {}


def fx_init():
    if _FX.get("size") == (OUT_W, OUT_H):
        return
    y, x = np.ogrid[0:OUT_H, 0:OUT_W]
    r = np.sqrt(((x - OUT_W / 2) / (OUT_W / 2)) ** 2 + ((y - OUT_H / 2) / (OUT_H / 2)) ** 2) / 1.414
    scan = np.ones((OUT_H, 1), np.float32)
    scan[::3] = 0.86
    rng = np.random.default_rng(2)
    _FX.update(size=(OUT_W, OUT_H), vig=(1 - 0.55 * r ** 2).astype(np.float32)[..., None] * scan[..., None],
               noise=[(rng.normal(0, 1, ((OUT_H + 2) // 3, (OUT_W + 2) // 3)) * 9).astype(np.int8) for _ in range(6)])


def subtitles(img, t):
    d = P(img)
    for L in TL["lines"].values():
        if not (L["words"][0]["start"] <= t < L["words"][-1]["end"] + 0.6):
            continue
        shown = [w["word"] for w in L["words"] if t >= w["start"]]
        size = 44
        f = font(k(size), "mono")
        lines, cur = [], ""
        for wd in shown:                                                      # measure + wrap
            test = (cur + " " + wd).strip()
            if f.getlength(test) > k(900):
                lines.append(cur)
                cur = wd
            else:
                cur = test
        lines.append(cur)
        col = (200, 200, 185) if L["speaker"] == "echo" else (250, 250, 240)
        y = 1400 - (len(lines) - 1) * 26
        for ln in lines:
            d.text((OUT_W / 2, k(y)), ln, font=f, fill=col, anchor="mm", stroke_width=int(k(4)), stroke_fill=(0, 0, 0))
            y += 52


def camcorder(img, t, i, glitch, label, timer):
    fx_init()
    a = np.asarray(img).astype(np.int16)
    if glitch > 0.02:                                                      # glitch: RGB split + slices
        rng = np.random.default_rng(i)
        sh = int(k(30) * glitch)
        a[..., 0] = np.roll(a[..., 0], sh, axis=1)
        a[..., 2] = np.roll(a[..., 2], -sh, axis=1)
        for _ in range(int(4 + 14 * glitch)):
            hh = int(rng.integers(4, int(k(120) * glitch) + 6))
            y0 = int(rng.integers(0, OUT_H - hh))
            a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(rng.normal(0, k(90) * glitch)), axis=1)
    a[..., 0] = np.roll(a[..., 0], max(1, int(k(3))), axis=1)              # slight colour bleed
    nz = np.kron(_FX["noise"][i % 6], np.ones((3, 3), np.int8))[:OUT_H, :OUT_W]
    a = a + nz[..., None]
    if (i * 7919) % 97 < 4:                                                 # VHS tracking line
        y0 = (i * 131) % OUT_H
        a[y0:y0 + int(k(14))] = np.roll(a[y0:y0 + int(k(14))], int(k(40)), axis=1) + 25
    a = np.clip(a.astype(np.float32) * _FX["vig"], 0, 255).astype(np.uint8)
    img = Image.fromarray(a)
    d = P(img)
    lt = t % TL["total"]
    if (lt % 1.0) < 0.6:
        d.ellipse([k(70), k(150), k(110), k(190)], fill=(230, 30, 30))
    d.text((k(130), k(170)), "REC", font=font(k(44), "monob"), fill=(240, 240, 240), anchor="lm", stroke_width=int(k(2)), stroke_fill=(0, 0, 0))
    d.text((k(1010), k(170)), timer, font=font(k(40), "mono"), fill=(240, 240, 240), anchor="rm", stroke_width=int(k(2)), stroke_fill=(0, 0, 0))
    d.text((k(1010), k(1700)), "??/??/????", font=font(k(38), "mono"), fill=(240, 240, 240), anchor="rm", stroke_width=int(k(2)), stroke_fill=(0, 0, 0))
    d.text((k(70), k(1700)), "SP", font=font(k(38), "mono"), fill=(240, 240, 240), anchor="lm", stroke_width=int(k(2)), stroke_fill=(0, 0, 0))
    if label:
        d.text((k(70), k(260)), label, font=font(k(60), "monob"), fill=(255, 250, 220), anchor="lm", stroke_width=int(k(3)), stroke_fill=(0, 0, 0))
    subtitles(img, t)
    return img


def render_frame(i):
    t = i / FPS
    n = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), 7)
    img, gl, label, timer = SCENES[n](t)
    return camcorder(img, t, i, gl, label, timer).tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SO, TL, EV
    OUT_W, OUT_H, SO, TL, EV = w, h, w / BASE_W, tl, ev


TAIL = BA.TAIL


def contact_sheet(path, w=360, h=640, every=2.0):
    _init(w, h, TL, EV)
    times = [x * every for x in range(int(TL["total"] / every) + 1)]
    seam = [TL["total"] - 1 / FPS, 0.0, TL["total"] - 0.5, 0.5]
    cols = 8
    rows = (len(times) + cols - 1) // cols + 1
    sheet = Image.new("RGB", (cols * w, rows * (h + 28)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for kk, tt in enumerate(times):
        im = Image.frombytes("RGB", (w, h), render_frame(int(round(tt * FPS))))
        x, y = (kk % cols) * w, (kk // cols) * (h + 28)
        sheet.paste(im, (x, y + 28))
        d.text((x + 6, y + 6), f"{tt:.0f}s", fill=(255, 255, 255))
    y = (rows - 1) * (h + 28)
    for kk, tt in enumerate(seam):                                         # loop seam check row
        im = Image.frombytes("RGB", (w, h), render_frame(int(round(tt * FPS)) % int(round(TL["total"] * FPS))))
        sheet.paste(im, (kk * w, y + 28))
        d.text((kk * w + 6, y + 6), f"seam {tt:.2f}s", fill=(255, 220, 120))
    sheet.save(path)
    print("Wrote", path)


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-maxrate", "8M",
           "-bufsize", "16M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", "-shortest", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(workers, initializer=_init, initargs=(w, h, TL, EV)) as pool:
        for kk, fr in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(fr)
            if kk % 300 == 0:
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
    usage = BA.generate_all()                   # 1) voice + SFX first (cached)
    TL = BA.build_timeline()                    # 2) timeline from the real clip lengths
    BA.save_timings(TL, usage["engine"])
    EV = compute_events()                       # 3) key moments pinned to words
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache_sheet.png"))
        return
    wav = os.path.join(HERE, "backrooms_mix.wav")
    BA.build_mix(TL, EV, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']} {s['name']:<34} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage:", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "backrooms_one_level_preview_720p.mp4"), 720, 1280, wav, "veryfast", 23, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "backrooms_one_level.mp4"), 1080, 1920, wav, "medium", 21, a.workers)


if __name__ == "__main__":
    main()
