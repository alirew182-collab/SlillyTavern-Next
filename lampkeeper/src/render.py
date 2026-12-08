#!/usr/bin/env python3
"""Episode renderer: 2.5D depth parallax camera moves on upscaled key frames + particles + impact FX +
animated System windows + life lamps + burned-in subtitles.  1920x1080 @ 24 fps.

    python src/render.py                 # all scenes → build/video/sNN.mp4 → output/episode1.mp4
    python src/render.py s06 s11         # only those scenes
    python src/render.py --still s06 12.5   # one frame (global time) → build/still.png
"""
import json
import math
import os
import re
import subprocess
import sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / "build"
PLATES, DEPTH, SHOTS = B / "plates", B / "depth", B / "shots"
from epcfg import EP, EPB, SCRIPT, OUT, TITLE, NEXT  # noqa: E402
VID = EPB / "video"
FONTS = ROOT / "assets" / "fonts"
W, H, FPS = 1920, 1080, 24
PW, PH = 2688, 1536
VID.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

VIEWS = json.loads((SCRIPT / "views.json").read_text())
SUB_COLOR = {"Narrator": (235, 238, 245), "System": (255, 206, 120), "SystemLan": (255, 120, 110),
             "Ren": (255, 236, 200), "OldRen": (230, 230, 230), "Lan": (255, 170, 150), "Jun": (180, 240, 170),
             "Tao": (170, 235, 215), "Feng": (215, 230, 255), "YinYu": (215, 190, 255), "YanShu": (200, 210, 230),
             "WuShen": (200, 210, 220), "Eel": (190, 220, 210), "JinHao": (255, 220, 140), "MoLing": (200, 205, 235),
             "Kid": (210, 235, 255), "Patriarch": (225, 225, 235),
             "GuShan": (170, 190, 255), "Mother": (235, 215, 200),
             "AhMei": (255, 225, 235), "PeiLang": (255, 210, 150), "Boatman": (215, 205, 185),
             "XueNing": (255, 236, 170), "Announcer": (225, 225, 210), "Collector": (230, 200, 120), "MoQiu": (255, 190, 210)}


# ───────────────────────────── fonts / helpers ─────────────────────────────
@lru_cache(maxsize=64)
def font(name, size, weight=None):
    path = {"sans": "Montserrat[wght].ttf", "title": "CinzelDeco.ttf", "serif": "Cinzel.ttf",
            "brush": "Kaushan.ttf", "mono": "JetBrainsMono-Bold.ttf", "anton": "Anton-Regular.ttf"}[name]
    f = ImageFont.truetype(str(FONTS / path), size)
    if name in ("sans", "serif"):
        try:
            f.set_variation_by_name(weight or ("ExtraBold" if name == "sans" else "Bold"))
        except Exception:
            pass
    return f


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = min(1.0, max(0.0, x))
    c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def hsh(*a):
    return int.from_bytes(str(a).encode()[:8].ljust(8, b"0"), "little") % (2 ** 31)


def rgba_over(base, over, x, y, alpha=1.0):
    """Alpha-composite an RGBA uint8 image onto float32 RGB base (0..1) at x,y (top-left)."""
    h, w = over.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(base.shape[1], x + w), min(base.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    o = over[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32) / 255
    a = o[..., 3:4] * alpha
    base[y0:y1, x0:x1] = base[y0:y1, x0:x1] * (1 - a) + o[..., :3] * a


def add_glow_img(im, radius=12, strength=1.0):
    """PIL RGBA → RGBA with soft glow of its own alpha/color."""
    g = im.filter(ImageFilter.GaussianBlur(radius))
    out = Image.alpha_composite(Image.new("RGBA", im.size), g)
    if strength > 1:
        out = Image.alpha_composite(out, g)
    return Image.alpha_composite(out, im)


# ───────────────────────────── plates ─────────────────────────────
def grade(a, g):
    if not g:
        return a
    if g == "dark":
        return np.clip(a * np.array([0.5, 0.55, 0.7]), 0, 1)
    if g == "whiteout":
        lum = a.mean(2, keepdims=True)
        return np.clip(0.35 * lum + 0.65, 0, 1) * np.array([1.0, 0.98, 0.94])
    if g == "impact":
        lum = a.mean(2, keepdims=True)
        x = np.clip((lum - 0.45) * 3.2 + 0.5, 0, 1)
        return np.clip(np.concatenate([x, x * 0.92, x * 0.9], 2), 0, 1)
    if g == "xray":
        lum = a.mean(2, keepdims=True)
        x = 1 - lum
        return np.clip(np.concatenate([x * 1.0, x * 0.75, x * 0.35], 2) ** 1.6 * 1.3, 0, 1)
    if g == "fire":
        return np.clip(a * np.array([1.15, 0.85, 0.6]) + np.array([0.05, 0.02, 0]), 0, 1)
    if g == "violet":
        return np.clip(a * np.array([0.75, 0.6, 1.0]), 0, 1)
    if g == "cold":
        lum = a.mean(2, keepdims=True)
        return np.clip((0.5 * a + 0.5 * lum) * np.array([0.7, 0.85, 1.05]), 0, 1)
    if g == "red":
        return np.clip(a * np.array([1.2, 0.55, 0.5]), 0, 1)
    if g == "dawn":
        return np.clip(a * np.array([1.08, 0.98, 0.85]) + 0.03, 0, 1)
    if g == "sepia":
        lum = a.mean(2, keepdims=True)
        x = np.concatenate([lum * 1.07, lum * 0.92, lum * 0.72], 2)
        return np.clip(x * 0.95 + 0.03, 0, 1)
    return a


_PC = {}


def plate(src, flip=False, g=None):
    key = (src, flip, g)
    if key in _PC:
        return _PC[key]
    if len(_PC) > 10:
        _PC.pop(next(iter(_PC)))
    pp = PLATES / f"{src}.jpg"
    if pp.exists():
        img = cv2.cvtColor(cv2.imread(str(pp)), cv2.COLOR_BGR2RGB)
    elif (SHOTS / f"{src}.png").exists():
        img = cv2.resize(cv2.cvtColor(cv2.imread(str(SHOTS / f"{src}.png")), cv2.COLOR_BGR2RGB), (PW, PH),
                         interpolation=cv2.INTER_LANCZOS4)
    else:      # placeholder so the pipeline can run before every frame exists
        img = np.full((PH, PW, 3), 30, np.uint8)
        cv2.putText(img, src, (100, PH // 2), cv2.FONT_HERSHEY_SIMPLEX, 4, (200, 200, 200), 8)
    dp = DEPTH / f"{src}.png"
    d = cv2.resize(cv2.imread(str(dp), 0), (PW, PH)).astype(np.float32) / 255 if dp.exists() else \
        np.tile(np.linspace(0.2, 0.8, PH, dtype=np.float32)[:, None], (1, PW))
    if flip:
        img, d = img[:, ::-1].copy(), d[:, ::-1].copy()
    a = img.astype(np.float32) / 255
    a = grade(a, g).astype(np.float32)
    _PC[key] = (a, cv2.GaussianBlur(d, (0, 0), 6))
    return _PC[key]


GX, GY = np.meshgrid(np.arange(W, dtype=np.float32) - W / 2, np.arange(H, dtype=np.float32) - H / 2)


CAM = {  # dz (zoom mult over shot), dx, dy (fraction of plate), parallax px
    "push": (1.12, 0.0, 0.0, 18), "pull": (1 / 1.12, 0.0, 0.0, 18), "panl": (1.03, -0.07, 0.0, 26),
    "panr": (1.03, 0.07, 0.0, 26), "tiltup": (1.03, 0.0, -0.07, 18), "tiltdown": (1.03, 0.0, 0.07, 18),
    "drift": (1.05, 0.025, -0.012, 22), "shake": (1.08, 0.0, 0.0, 10), "title": (1.04, 0, 0, 6),
    None: (1.06, 0.015, 0.0, 16)}


def camera_frame(view, u, cam, shake=(0.0, 0.0), ripple=0.0, t=0.0, var=0):
    """u in 0..1 over the sub-shot. var>0 = alternate framing for long shots."""
    a, d = plate(view["src"], view.get("flip", False), view.get("grade"))
    z0, cx, cy = view.get("z", 1.0), view.get("cx", 0.5), view.get("cy", 0.5)
    if var:
        z0 = z0 * (1.35 if var % 2 else 1.0) + 0.0
        cx = cx + (0.08 if var % 4 == 1 else -0.08 if var % 4 == 3 else 0) / z0
    dz, dx, dy, par = CAM.get(cam, CAM[None])
    if var % 2:
        dz, dx = 1 / dz if dz > 1.08 else dz, -dx
    e = ease(u) if cam not in ("shake",) else u
    z = max(1.0, z0 * (dz ** e)) if dz >= 1 else max(1.0, z0 * dz * (1 / dz) ** (1 - e))
    if dz < 1:
        z = max(1.0, z0 * 1.12 ** (1 - e))
    s = (PW / z) / W
    # clamp center so the crop stays inside the plate
    halfw, halfh = W * s / 2, H * s / 2
    px = np.clip((cx + dx * (e - 0.5)) * PW, halfw + 8, PW - halfw - 8)
    py = np.clip((cy + dy * (e - 0.5)) * PH, halfh + 8, PH - halfh - 8)
    mx = (GX * s + float(px) + float(shake[0])).astype(np.float32)
    my = (GY * s + float(py) + float(shake[1])).astype(np.float32)
    dd = cv2.remap(d, mx, my, cv2.INTER_LINEAR)
    k = (u - 0.5) * 2 * par * (1 if cam != "panl" else -1)
    mx = (mx + (dd - 0.5) * float(k * s)).astype(np.float32)
    my = (my + (dd - 0.5) * float(k * 0.25 * s)).astype(np.float32)
    if ripple:
        my = (my + np.sin(GX / 23 + t * 3) * ripple * (GY > 0)).astype(np.float32)
    return cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ───────────────────────────── particles & post ─────────────────────────────
def _pts(kind, n):
    r = np.random.default_rng(hsh(kind))
    return r.random((n, 6)).astype(np.float32)


def particles(img, kinds, t, intensity=1.0):
    over = np.zeros_like(img)
    for kind in kinds:
        if kind == "rain":
            p = _pts(kind, 380)
            x = (p[:, 0] * W + t * 300 * (0.5 + p[:, 2])) % W
            y = (p[:, 1] * H + t * 1900 * (0.7 + p[:, 2] * 0.6)) % H
            for i in range(len(p)):
                cv2.line(over, (int(x[i]), int(y[i])), (int(x[i] - 6), int(y[i] - 34 - p[i, 3] * 20)),
                         (0.55, 0.62, 0.75), 1, cv2.LINE_AA)
        elif kind in ("embers", "sparks"):
            p = _pts(kind, 90)
            x = (p[:, 0] * W + np.sin(t * 1.5 + p[:, 3] * 9) * 40 + t * 30) % W
            y = (p[:, 1] * H - t * 90 * (0.5 + p[:, 2])) % H
            for i in range(len(p)):
                r = 1 + int(p[i, 4] * 3)
                b = 0.6 + 0.4 * math.sin(t * 7 + p[i, 5] * 20)
                cv2.circle(over, (int(x[i]), int(y[i])), r + 3, (0.5 * b, 0.18 * b, 0.02), -1, cv2.LINE_AA)
                cv2.circle(over, (int(x[i]), int(y[i])), r, (1.0 * b, 0.62 * b, 0.25 * b), -1, cv2.LINE_AA)
        elif kind == "ash":
            p = _pts(kind, 120)
            x = (p[:, 0] * W + np.sin(t * 0.7 + p[:, 3] * 9) * 50 + t * 20) % W
            y = (p[:, 1] * H + t * 50 * (0.4 + p[:, 2])) % H
            for i in range(len(p)):
                cv2.circle(over, (int(x[i]), int(y[i])), 1 + int(p[i, 4] * 2), (0.35, 0.35, 0.36), -1, cv2.LINE_AA)
        elif kind in ("dust", "fireflies"):
            n = 70 if kind == "dust" else 45
            p = _pts(kind, n)
            x = (p[:, 0] * W + np.sin(t * 0.4 + p[:, 3] * 9) * 60 + t * 12) % W
            y = (p[:, 1] * H + np.cos(t * 0.3 + p[:, 4] * 9) * 40 - t * 8) % H
            col = (0.45, 0.4, 0.3) if kind == "dust" else (0.55, 0.9, 0.35)
            for i in range(n):
                b = 0.5 + 0.5 * math.sin(t * (2 if kind == "fireflies" else 1) + p[i, 5] * 30)
                cv2.circle(over, (int(x[i]), int(y[i])), 1 + int(p[i, 2] * 2 + (2 if kind == "fireflies" else 0)),
                           tuple(c * b for c in col), -1, cv2.LINE_AA)
        elif kind == "bubbles":
            p = _pts(kind, 60)
            x = (p[:, 0] * W + np.sin(t * 2 + p[:, 3] * 9) * 15) % W
            y = (p[:, 1] * H - t * 160 * (0.5 + p[:, 2])) % H
            for i in range(len(p)):
                cv2.circle(over, (int(x[i]), int(y[i])), 2 + int(p[i, 4] * 8), (0.35, 0.45, 0.5), 1, cv2.LINE_AA)
        elif kind == "petals":
            p = _pts(kind, 45)
            x = (p[:, 0] * W + t * 120 + np.sin(t + p[:, 3] * 9) * 40) % W
            y = (p[:, 1] * H + t * 70 * (0.5 + p[:, 2])) % H
            for i in range(len(p)):
                cv2.ellipse(over, (int(x[i]), int(y[i])), (6, 3), (t * 90 + p[i, 4] * 360) % 360, 0, 360,
                            (0.55, 0.32, 0.38), -1, cv2.LINE_AA)
        elif kind == "drips":
            p = _pts(kind, 14)
            for i in range(len(p)):
                ph = (t * 0.7 + p[i, 3]) % 1
                x, y = int(p[i, 0] * W), int(ph * H * 1.2)
                cv2.line(over, (x, y), (x, y - 18), (0.4, 0.5, 0.55), 2, cv2.LINE_AA)
        elif kind == "wind":
            p = _pts(kind, 22)
            for i in range(len(p)):
                ph = (t * 1.6 + p[i, 3]) % 1
                x, y = int(ph * W * 1.4 - 200), int(p[i, 1] * H)
                cv2.line(over, (x, y), (x + 160 + int(p[i, 2] * 200), y + 6), (0.35, 0.37, 0.4), 1, cv2.LINE_AA)
        elif kind == "debris":
            p = _pts(kind, 40)
            for i in range(len(p)):
                ang = p[i, 0] * 6.28
                rr = (t * 600 * (0.5 + p[i, 1])) % 1400
                x, y = int(W / 2 + math.cos(ang) * rr), int(H / 2 + math.sin(ang) * rr + rr * rr / 4000)
                cv2.rectangle(over, (x, y), (x + 4 + int(p[i, 2] * 10), y + 3 + int(p[i, 3] * 8)),
                              (0.18, 0.15, 0.12), -1)
    if kinds:
        img += over * intensity


@lru_cache(maxsize=1)
def mist_tex():
    r = np.random.default_rng(3)
    small = r.random((54, 96)).astype(np.float32)
    m = cv2.resize(small, (W * 2, H), interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(m, (0, 0), 40)


@lru_cache(maxsize=1)
def rays_tex():
    m = np.zeros((H, W), np.float32)
    r = np.random.default_rng(5)
    for i in range(7):
        x = int(r.uniform(0.1, 0.9) * W)
        pts = np.array([[x, -50], [x + 60, -50], [x + 700, H + 50], [x + 450, H + 50]], np.int32)
        cv2.fillPoly(m, [pts], 0.5 + r.random() * 0.5)
    return cv2.GaussianBlur(m, (0, 0), 35)


@lru_cache(maxsize=1)
def vignette():
    v = 1 - 0.55 * (((GX / (W / 2)) ** 2 + (GY / (H / 2)) ** 2) / 2) ** 1.2
    return np.clip(v, 0, 1)[..., None].astype(np.float32)


@lru_cache(maxsize=1)
def grain():
    r = np.random.default_rng(11)
    return [(r.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.006) for _ in range(6)]


@lru_cache(maxsize=4)
def speed_tex(seed=0):
    m = np.zeros((H, W), np.float32)
    r = np.random.default_rng(seed)
    for i in range(130):
        ang = r.uniform(0, 2 * np.pi)
        r0 = r.uniform(300, 520)
        x0, y0 = W / 2 + math.cos(ang) * r0, H / 2 + math.sin(ang) * r0
        x1, y1 = W / 2 + math.cos(ang) * 1400, H / 2 + math.sin(ang) * 1400
        cv2.line(m, (int(x0), int(y0)), (int(x1), int(y1)), 1.0, int(r.integers(1, 4)), cv2.LINE_AA)
    return m


def post(img, fx, t, lt, line_dur, seg_t):
    """img float32 0..1.  t = global time, lt = time since current line start."""
    if "mist" in fx or "steam" in fx or "smoke" in fx:
        m = mist_tex()
        off = int((t * (40 if "mist" in fx else 70)) % W)
        mm = m[:, off:off + W]
        if mm.shape[1] < W:
            mm = np.concatenate([mm, m[:, :W - mm.shape[1]]], 1)
        col = np.array([0.7, 0.72, 0.8]) if "smoke" not in fx else np.array([0.25, 0.25, 0.27])
        img[:] = img * (1 - 0.28 * mm[..., None]) + col * 0.28 * mm[..., None]
    if "rays" in fx:
        img += rays_tex()[..., None] * np.array([0.22, 0.17, 0.09]) * (0.8 + 0.2 * math.sin(t * 0.8))
    if "caustics" in fx or "shimmer" in fx:
        c = (np.sin(GX / 37 + t * 1.3) * np.sin(GY / 29 - t * 1.1) + np.sin((GX + GY) / 53 + t)) * 0.5
        img += np.clip(c, 0, 1)[..., None] * (np.array([0.05, 0.08, 0.07]) if "caustics" in fx else
                                              np.array([0.12, 0.09, 0.02]))
    if "flicker" in fx:
        f = 1 + 0.06 * math.sin(t * 13) * math.sin(t * 7.3 + 1) + 0.03 * math.sin(t * 29)
        img *= np.array([f * 1.02, f, f * 0.96])
    if "violet" in fx:
        img[:] = img * np.array([0.92, 0.82, 1.08])
    particles(img, [k for k in fx if k in ("rain", "embers", "sparks", "ash", "dust", "fireflies", "bubbles",
                                            "petals", "drips", "wind", "debris")], seg_t)
    if "glow" in fx:
        small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        br = np.clip(small - 0.6, 0, 1) * 2.0
        br = cv2.GaussianBlur(br, (0, 0), 9)
        img += cv2.resize(br, (W, H), interpolation=cv2.INTER_LINEAR) * np.array([1.0, 0.75, 0.45])
    if "speed" in fx and lt < max(1.2, line_dur):
        sp = speed_tex(int(t * 8) % 3)
        img[:] = img * (1 - 0.35 * sp[..., None]) + 0.9 * 0.35 * sp[..., None]
    if "afterimage" in fx:
        for k, a in ((60, 0.25), (120, 0.14)):
            sh = np.roll(img, -k if "flip" not in fx else k, axis=1)
            img[:] = img * (1 - a) + sh * a * np.array([1.2, 0.85, 0.5])
    if "flash" in fx and lt < 0.35:
        img += (1 - lt / 0.35) ** 2 * 0.9
    if "impact" in fx and lt < 0.14:
        lum = img.mean(2, keepdims=True)
        x = np.clip((0.55 - lum) * 4 + 0.5, 0, 1)
        img[:] = np.concatenate([x, x * 0.95, x * 0.92], 2)
        sp = speed_tex(1)
        img[:] = img * (1 - sp[..., None]) + sp[..., None] * 0.0
    if "glitch" in fx:
        r = np.random.default_rng(int(t * FPS))
        if r.random() < 0.55:
            img[..., 0] = np.roll(img[..., 0], int(r.integers(6, 22)), axis=1)
            img[..., 2] = np.roll(img[..., 2], -int(r.integers(6, 22)), axis=1)
            for _ in range(int(r.integers(2, 6))):
                y0 = int(r.integers(0, H - 60))
                hh = int(r.integers(8, 60))
                img[y0:y0 + hh] = np.roll(img[y0:y0 + hh], int(r.integers(-80, 80)), axis=1)
            img[..., 0] *= 1.1
    if "fadeout" in fx:
        k = max(0.0, min(1.0, (lt - (line_dur - 1.2)) / 1.2))
        img *= 1 - k
    return img


def finish(img, t):
    img *= vignette()
    g = grain()[int(t * FPS) // 3 % 6]
    img += cv2.resize(g, (W, H), interpolation=cv2.INTER_NEAREST)[..., None]
    return np.clip(img, 0, 1)


# ───────────────────────────── overlays ─────────────────────────────
WIN_STYLE = {
    "red": dict(edge=(214, 60, 48), title=(255, 110, 90), paper=(46, 18, 16), glow=(255, 60, 40)),
    "gold": dict(edge=(236, 178, 92), title=(255, 214, 140), paper=(34, 24, 14), glow=(255, 170, 70)),
    "violet": dict(edge=(170, 120, 230), title=(220, 190, 255), paper=(24, 16, 36), glow=(170, 110, 255)),
}
KIND_STYLE = {"warn": "red", "boss": "red", "penalty": "red", "glitch": "red", "hidden": "violet"}


def wrap(text, f, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


@lru_cache(maxsize=64)
def window_img(kind, title, rows):
    """System window: dark lacquered paper panel with gold ink and lamp corners. Returns RGBA uint8."""
    st = WIN_STYLE[KIND_STYLE.get(kind, "gold")]
    if kind == "redink":
        f = font("brush", 92)
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        tw = int(d0.textlength(rows[0], font=f))
        im = Image.new("RGBA", (tw + 120, 200))
        d = ImageDraw.Draw(im)
        d.text((60, 30), rows[0], font=f, fill=(200, 30, 30, 255))
        return np.asarray(add_glow_img(im, 10))
    mono = kind in ("status",)
    ft = font("serif", 40, "Bold")
    fr = font("mono", 30) if mono or kind == "glitch" else font("sans", 33, "SemiBold")
    fh = font("sans", 44, "ExtraBold")
    wmax = 1060 if kind == "status" else 900
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    body = []
    for i, r in enumerate(rows):
        big = (i == 0 and kind in ("quest", "main", "hidden", "reward", "boss", "greet", "info"))
        for ln in wrap(r, fh if big else fr, wmax - 120, d0):
            body.append((ln, big))
    lh = [58 if b else 46 for _, b in body]
    h = 120 + sum(lh) + 40
    w = wmax
    pad = 40
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    # panel
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=(*st["paper"], 232))
    # paper fibres
    arr = np.asarray(im).copy()
    r = np.random.default_rng(hsh(title))
    fib = (r.random((h, w)) * 14).astype(np.uint8)
    region = arr[y0:y1, x0:x1]
    m = region[..., 3] > 0
    for c in range(3):
        region[..., c][m] = np.clip(region[..., c][m].astype(int) + fib[m] - 7, 0, 255)
    im = Image.fromarray(arr)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 18, outline=(*st["edge"], 255), width=4)
    d.rounded_rectangle((x0 + 10, y0 + 10, x1 - 10, y1 - 10), 12, outline=(*st["edge"], 120), width=2)
    # lamp corner ornaments
    for cx_, cy_ in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        d.ellipse((cx_ - 13, cy_ - 13, cx_ + 13, cy_ + 13), fill=(*st["glow"], 255))
        d.ellipse((cx_ - 6, cy_ - 6, cx_ + 6, cy_ + 6), fill=(255, 245, 210, 255))
    # title
    tt = f"◈  {title}  ◈" if title else ""
    if tt:
        tw = d.textlength(title, font=ft)
        d.text(((x0 + x1) / 2 - tw / 2, y0 + 32), title, font=ft, fill=(*st["title"], 255))
        d.line((x0 + 60, y0 + 96, x1 - 60, y0 + 96), fill=(*st["edge"], 160), width=2)
    y = y0 + 116
    for (ln, big), hh in zip(body, lh):
        f = fh if big else fr
        col = (255, 240, 215) if not big else st["title"]
        if "█" in ln or "ERROR" in ln or "DENIED" in ln:
            col = (255, 90, 80)
        if big or kind in ("greet", "info", "reward", "rules", "quest", "main", "hidden", "boss", "warn", "penalty"):
            tw = d.textlength(ln, font=f)
            d.text(((x0 + x1) / 2 - tw / 2, y), ln, font=f, fill=(*col, 255))
        else:
            d.text((x0 + 60, y), ln, font=f, fill=(*col, 255))
        y += hh
    im = add_glow_img(im, 14)
    return np.asarray(im)


def draw_window(img, win, age, remain, t):
    if not win:
        return
    rows = tuple(win["rows"])
    wi = window_img(win["kind"], win.get("title", ""), rows)
    h, w = wi.shape[:2]
    open_k = ease_back(age / 0.28)
    close_k = ease(remain / 0.25)
    a = min(1.0, age / 0.12) * close_k
    if a <= 0.01:
        return
    sy = max(0.02, open_k)
    hh = max(2, int(h * sy))
    im = cv2.resize(wi, (w, hh), interpolation=cv2.INTER_AREA)
    if win["kind"] in ("glitch", "redink"):
        r = np.random.default_rng(int(t * FPS))
        if r.random() < 0.6:
            im = np.roll(im, int(r.integers(-25, 25)), axis=1)
            a *= r.uniform(0.6, 1.0)
    # typed reveal: mask columns left→right per row band (simple wipe)
    reveal = min(1.0, (age - 0.15) / 0.8)
    if reveal < 1 and win["kind"] != "redink":
        cut = int(w * max(0.0, reveal))
        band = im[int(hh * 0.27):].copy()
        band[:, cut:, 3] = (band[:, cut:, 3] * 0.0).astype(np.uint8)
        im = im.copy()
        im[int(hh * 0.27):] = np.where(band[..., 3:4] > 0, band, im[int(hh * 0.27):] * [1, 1, 1, 0])
    x = (W - w) // 2
    y = int(H * (0.42 if win["kind"] != "redink" else 0.38)) - hh // 2 - int((1 - close_k) * 30)
    rgba_over(img, im, x, y, a)


@lru_cache(maxsize=32)
def lamp_img(who, oil, darkcore=False):
    im = Image.new("RGBA", (560, 210))
    d = ImageDraw.Draw(im)
    # lamp bowl + flame
    d.ellipse((30, 120, 130, 165), fill=(150, 90, 40, 255))
    d.rectangle((70, 160, 90, 180), fill=(120, 70, 30, 255))
    d.ellipse((50, 172, 110, 186), fill=(110, 65, 28, 255))
    fl = Image.new("RGBA", (160, 160))
    fd = ImageDraw.Draw(fl)
    fd.polygon([(80, 10), (108, 90), (100, 118), (80, 128), (60, 118), (52, 90)], fill=(255, 170, 60, 255))
    fd.polygon([(80, 50), (96, 100), (80, 120), (64, 100)],
               fill=(40, 60, 140, 255) if darkcore else (255, 240, 190, 255))
    im.alpha_composite(add_glow_img(fl, 16, 2), (0, 5))
    f1 = font("serif", 30, "Bold")
    f2 = font("sans", 40, "ExtraBold")
    d = ImageDraw.Draw(im)
    d.text((165, 52), who, font=f1, fill=(255, 220, 160, 255), stroke_width=3, stroke_fill=(20, 10, 5, 255))
    col = (255, 120, 90, 255) if oil.startswith(("0 ", "9 ", "—")) or "0 DAYS" in oil else (255, 245, 225, 255)
    d.text((165, 98), f"OIL: {oil}", font=f2, fill=col, stroke_width=4, stroke_fill=(20, 10, 5, 255))
    return np.asarray(im)


def draw_lamp(img, lamp, age, remain, t):
    if not lamp:
        return
    oil = lamp["oil"]
    if lamp.get("roll") and age < 1.4:
        a0 = int(re.sub(r"\D", "", lamp["roll"]) or 0)
        a1 = int(re.sub(r"\D", "", oil) or 0)
        k = ease(age / 1.3)
        v = int(round(a0 + (a1 - a0) * k))
        oil = f"{v} DAYS"
    im = lamp_img(lamp["who"], oil, lamp.get("darkcore", False))
    a = min(1.0, age / 0.3) * ease(remain / 0.3)
    bob = int(math.sin(t * 2.2) * 6)
    rgba_over(img, im, int(W * 0.62), int(H * 0.08) + bob, a)


@lru_cache(maxsize=16)
def overlay_img(text, style):
    if style == "seal":
        f = font("anton", 150)
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        tw = int(d0.textlength(text, font=f))
        im = Image.new("RGBA", (tw + 120, 260))
        d = ImageDraw.Draw(im)
        d.rectangle((20, 20, tw + 100, 240), outline=(200, 30, 30, 235), width=12)
        d.text((60, 30), text, font=f, fill=(210, 30, 30, 235))
        arr = np.asarray(im).copy()
        r = np.random.default_rng(4)
        holes = r.random(arr.shape[:2]) < 0.08
        arr[..., 3][holes] = (arr[..., 3][holes] * 0.3).astype(np.uint8)
        im = Image.fromarray(arr).rotate(-12, expand=True, resample=Image.BICUBIC)
        return np.asarray(im)
    if style == "label":
        f = font("brush", 120)
        im = Image.new("RGBA", (620, 260))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, 600, 240), 14, fill=(236, 222, 190, 240), outline=(120, 90, 50, 255), width=4)
        tw = d.textlength(text, font=f)
        d.text((310 - tw / 2, 50), text, font=f, fill=(25, 18, 12, 255))
        return np.asarray(im.rotate(4, expand=True, resample=Image.BICUBIC))
    if style == "day":
        f = font("title", 96)
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        tw = int(d0.textlength(text, font=f))
        im = Image.new("RGBA", (tw + 240, 200))
        d = ImageDraw.Draw(im)
        cx = (tw + 240) // 2
        d.text((cx - tw / 2 + 3, 33), text, font=f, fill=(0, 0, 0, 200))
        d.text((cx - tw / 2, 30), text, font=f, fill=(255, 214, 150, 255))
        d.line((40, 168, cx - 24, 168), fill=(255, 170, 70, 220), width=3)
        d.line((cx + 24, 168, tw + 200, 168), fill=(255, 170, 70, 220), width=3)
        d.polygon([(cx, 156), (cx + 10, 168), (cx, 180), (cx - 10, 168)], fill=(255, 190, 90, 255))
        return np.asarray(im)
    if style == "note":
        f = font("brush", 104)
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        tw = int(d0.textlength(text, font=f))
        wpx, hpx = tw + 160, 300
        paper = np.zeros((hpx, wpx, 4), np.uint8)
        r = np.random.default_rng(7)
        base = np.array([228, 214, 182], np.float32)
        noise = r.normal(0, 7, (hpx, wpx, 1)).astype(np.float32)
        paper[..., :3] = np.clip(base + noise, 0, 255).astype(np.uint8)
        paper[..., 3] = 245
        im = Image.fromarray(paper)
        d = ImageDraw.Draw(im)
        for y in range(70, hpx - 20, 64):
            d.line((30, y + 70, wpx - 30, y + 70), fill=(150, 160, 180, 90), width=2)
        d.text((80, 80), text, font=f, fill=(30, 26, 40, 255))
        return np.asarray(im.rotate(-3, expand=True, resample=Image.BICUBIC))
    return None


def draw_overlay(img, ov, age, t):
    if not ov or ov.get("style") not in ("seal", "label", "day", "note"):
        return
    im = overlay_img(ov["text"], ov["style"])
    h, w = im.shape[:2]
    if ov["style"] == "seal":
        k = ease_out(age / 0.18)
        s = 1.8 - 0.8 * k
        im2 = cv2.resize(im, (int(w * s), int(h * s)))
        rgba_over(img, im2, W // 2 - im2.shape[1] // 2, int(H * 0.45) - im2.shape[0] // 2, min(1, age / 0.1))
    elif ov["style"] == "day":
        a = min(1, age / 0.35) * max(0.0, min(1.0, (1.35 - age) / 0.35))
        dy = int(12 * (1 - ease_out(age / 0.8)))
        if a > 0:
            rgba_over(img, im, W // 2 - w // 2, int(H * 0.14) + dy, a)
    elif ov["style"] == "note":
        k = ease_out(age / 0.7)
        rgba_over(img, im, W // 2 - w // 2, int(H * 0.42) - h // 2 + int(40 * (1 - k)), min(1, age / 0.5))
    else:
        rgba_over(img, im, W // 2 - w // 2, int(H * 0.52) - h // 2, min(1, age / 0.5))


# ───────────────────────────── subtitles ─────────────────────────────
def sub_chunks(text, maxc=78):
    parts = re.split(r"(?<=[.!?,;—])\s+", text.strip())
    chunks, cur = [], ""
    for p in parts:
        if len(cur) + len(p) + 1 <= maxc:
            cur = (cur + " " + p).strip()
        else:
            if cur:
                chunks.append(cur)
            while len(p) > maxc:
                cut = p.rfind(" ", 0, maxc)
                chunks.append(p[:cut])
                p = p[cut + 1:]
            cur = p
    if cur:
        chunks.append(cur)
    return chunks


def subs_for(tl):
    out = []
    for ln in tl["lines"]:
        if ln["speaker"] == "none" or not ln["text"]:
            continue
        ch = sub_chunks(ln["text"])
        tot = sum(len(c) for c in ch)
        t = ln["start"]
        for c in ch:
            d = ln["dur"] * len(c) / tot
            out.append({"start": t, "end": t + d, "text": c, "speaker": ln["speaker"]})
            t += d
    return out


@lru_cache(maxsize=512)
def sub_img(text, speaker):
    f = font("sans", 46, "Bold")
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(text, f, 1500, d0)
    lh = 60
    im = Image.new("RGBA", (1700, lh * len(lines) + 30))
    d = ImageDraw.Draw(im)
    col = SUB_COLOR.get(speaker, (240, 240, 240))
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((850 - tw / 2, 10 + i * lh), ln, font=f, fill=(*col, 255), stroke_width=5, stroke_fill=(8, 8, 12, 255))
    return np.asarray(im)


def draw_subs(img, subs, t):
    for s in subs:
        if s["start"] <= t < s["end"] + 0.08:
            im = sub_img(s["text"], s["speaker"])
            rgba_over(img, im, (W - im.shape[1]) // 2, H - 70 - im.shape[0], 1.0)
            return


def write_srt(subs, path):
    def ts(x):
        h, r = divmod(x, 3600)
        m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    path.write_text("\n".join(f"{i + 1}\n{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}\n"
                              for i, s in enumerate(subs)))


# ───────────────────────────── programmatic frames ─────────────────────────────
def prog_frame(view, t_local, dur, t):
    kind = view["prog"]
    img = np.zeros((H, W, 3), np.float32)
    if kind == "black":
        return img
    if kind in ("title", "endcard"):
        src = "c_flame" if kind == "title" else "w_hall"
        a, _ = plate(src, False, None)
        bg = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
        bg = cv2.GaussianBlur(bg, (0, 0), 6 if kind == "title" else 14) * (0.55 if kind == "title" else 0.35)
        s = 1.0 + 0.04 * t_local / max(dur, 1)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        img = cv2.warpAffine(bg, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        particles(img, ["embers"], t_local, 0.8)
        if kind == "title":
            ti = title_img()
            k = ease(t_local / 1.6)
            h_, w_ = ti.shape[:2]
            ti2 = ti.copy()
            cut = int(w_ * k)
            ti2[:, cut:, 3] = 0
            a = 1.0 if t_local < dur - 0.6 else ease((dur - t_local) / 0.6)
            rgba_over(img, ti2, (W - w_) // 2, (H - h_) // 2, a)
            if 0 < t_local < 0.25:
                img += (1 - t_local / 0.25) * 0.5
        else:
            ei = endcard_img()
            rgba_over(img, ei, 0, 0, min(1, t_local / 0.6))
        return img
    if kind == "talisman":
        if view.get("oar"):
            a, _ = plate("w3_jun_slap", False, "dark")
            img = cv2.GaussianBlur(cv2.resize(a, (W, H)), (0, 0), 8)
        else:
            a, _ = plate("r_jun_talisman", False, "dark")
            img = cv2.GaussianBlur(cv2.resize(a, (W, H)), (0, 0), 10)
        ta = talisman_img()
        s = 1.0 + 0.05 * t_local
        ta2 = cv2.resize(ta, (int(ta.shape[1] * s), int(ta.shape[0] * s)))
        rgba_over(img, ta2, (W - ta2.shape[1]) // 2, (H - ta2.shape[0]) // 2 + 10, 1.0)
        return img
    if kind == "burning_page":
        pg = page_img(view.get("text", ""))
        h_, w_ = pg.shape[:2]
        burn = ease(t_local / max(dur, 0.5))
        r = np.random.default_rng(2)
        nz = cv2.resize(r.random((18, 30)).astype(np.float32), (w_, h_), interpolation=cv2.INTER_CUBIC)
        yy = np.linspace(0, 1, h_)[:, None]
        field = nz * 0.5 + (1 - yy) * 0.5
        alive = field > burn * 1.1
        edge = (field > burn * 1.1) & (field < burn * 1.1 + 0.06)
        pg = pg.copy()
        pg[..., 3] = np.where(alive, pg[..., 3], 0)
        pg[edge] = [255, 140, 40, 255]
        rgba_over(img, pg, (W - w_) // 2, (H - h_) // 2, 1.0)
        particles(img, ["embers"], t_local, 1.2)
        return img
    if kind == "ember":
        particles(img, ["embers"], t_local, 1.0)
        cx, cy = int(W / 2 + math.sin(t_local) * 40), int(H / 2 - t_local * 25)
        cv2.circle(img, (cx, cy), 26, (0.5, 0.2, 0.03), -1, cv2.LINE_AA)
        img = cv2.GaussianBlur(img, (0, 0), 6)
        cv2.circle(img, (cx, cy), 7, (1.0, 0.75, 0.4), -1, cv2.LINE_AA)
        return img
    return img


@lru_cache(maxsize=1)
def title_img():
    im = Image.new("RGBA", (1700, 520))
    d = ImageDraw.Draw(im)
    f1 = font("title", 112)
    f2 = font("serif", 40, "Bold")
    t1, t2 = "THE LAMP KEEPER", "RETURNS"
    for i, (tx, f, y) in enumerate(((t1, f1, 70), (t2, font("title", 150), 200))):
        tw = d.textlength(tx, font=f)
        d.text((850 - tw / 2, y), tx, font=f, fill=(255, 214, 140, 255), stroke_width=2, stroke_fill=(90, 40, 10, 255))
    s = f"EPISODE {EP}  ·  {TITLE.upper()}"
    tw = d.textlength(s, font=f2)
    d.text((850 - tw / 2, 410), s, font=f2, fill=(240, 230, 215, 255))
    return np.asarray(add_glow_img(im, 18, 2))


@lru_cache(maxsize=1)
def endcard_img():
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    f0 = font("serif", 44, "Bold")
    f1 = font("title", 92)
    f2 = font("sans", 36, "SemiBold")
    for tx, f, y, col in (("NEXT EPISODE", f0, 120, (240, 220, 190)), (NEXT.upper(), f1 if len(NEXT) < 12 else font("title", 72), 180, (255, 200, 120)),
                          (f"Episode {EP + 1}", f2, 300, (230, 230, 230))):
        tw = d.textlength(tx, font=f)
        d.text((W / 2 - tw / 2, y), tx, font=f, fill=(*col, 255), stroke_width=2, stroke_fill=(20, 10, 5, 255))
    # end-screen element slots (YouTube video + subscribe overlays go here)
    d.rounded_rectangle((260, 470, 1000, 886), 18, outline=(255, 200, 120, 200), width=4)
    d.text((300, 650), "WATCH NEXT", font=font("serif", 54, "Bold"), fill=(255, 220, 170, 220))
    d.ellipse((1220, 520, 1540, 840), outline=(255, 200, 120, 200), width=4)
    tw = d.textlength("SUBSCRIBE", font=f2)
    d.text((1380 - tw / 2, 660), "SUBSCRIBE", font=f2, fill=(255, 220, 170, 230))
    s = "Mind the flame, Keeper."
    tw = d.textlength(s, font=font("brush", 52))
    d.text((W / 2 - tw / 2, 375), s, font=font("brush", 52), fill=(255, 190, 110, 255))
    return np.asarray(add_glow_img(im, 10))


@lru_cache(maxsize=1)
def talisman_img():
    im = Image.new("RGBA", (520, 860))
    d = ImageDraw.Draw(im)
    d.rectangle((20, 20, 500, 840), fill=(236, 200, 90, 255))
    d.rectangle((40, 40, 480, 820), outline=(190, 30, 25, 255), width=10)
    d.rectangle((62, 62, 458, 798), outline=(190, 30, 25, 255), width=3)
    ink = (25, 15, 10, 255)
    # crude duck doodle
    d.ellipse((140, 380, 380, 560), outline=ink, width=9)           # body
    d.ellipse((290, 280, 400, 380), outline=ink, width=9)           # head
    d.polygon([(395, 320), (460, 335), (395, 350)], outline=ink, fill=(230, 120, 30, 255))   # beak
    d.ellipse((345, 305, 360, 320), fill=ink)                        # eye
    d.line((180, 470, 260, 450, 320, 480), fill=ink, width=7)        # wing
    for x0 in (200, 300):                                            # feet
        d.line((x0, 560, x0, 610), fill=ink, width=7)
        d.line((x0 - 20, 615, x0 + 20, 615), fill=ink, width=7)
    # "thunder"
    for x0, y0 in ((110, 150), (330, 140), (230, 680)):
        d.line((x0, y0, x0 + 40, y0 + 50, x0 + 10, y0 + 60, x0 + 60, y0 + 120), fill=(190, 30, 25, 255), width=8)
    f = font("brush", 64)
    d.text((140, 110 + 600), "", font=f, fill=ink)
    return np.asarray(im.rotate(-6, expand=True, resample=Image.BICUBIC))


@lru_cache(maxsize=4)
def page_img(text):
    im = Image.new("RGBA", (1100, 760))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1100, 760), fill=(226, 208, 170, 255))
    f = font("title", 150)
    tw = d.textlength(text, font=f)
    d.text((550 - tw / 2, 270), text, font=f, fill=(40, 25, 15, 255))
    f2 = font("brush", 40)
    d.text((140, 120), "the year I was twenty-two...", font=f2, fill=(70, 50, 30, 255))
    return np.asarray(im)


# ───────────────────────────── shot plan ─────────────────────────────
PARTICLES = {"rain", "embers", "sparks", "ash", "dust", "fireflies", "bubbles", "petals", "drips", "wind", "mist",
             "steam", "smoke", "rays", "caustics", "shimmer", "violet", "flicker"}


def plan(tl):
    lines = tl["lines"]
    segs = []
    for i, ln in enumerate(lines):
        if not segs or ln["v"] != segs[-1]["v"] or ln["scene"] != segs[-1]["scene"]:
            segs.append({"v": ln["v"], "scene": ln["scene"], "lines": [], "cam": None})
        segs[-1]["lines"].append(ln)
    for i, s in enumerate(segs):
        s["t0"] = s["lines"][0]["start"] - (0.12 if s["lines"][0]["speaker"] != "none" else 0)
        if i == 0:
            s["t0"] = 0.0
        s["cam"] = next((l.get("cam") for l in s["lines"] if l.get("cam")), None)
        s["pfx"] = sorted({f for l in s["lines"] for f in l.get("fx", []) if f in PARTICLES})
    for a, b in zip(segs, segs[1:]):
        a["t1"] = b["t0"]
    segs[-1]["t1"] = tl["total"]
    # split long segments into sub-shots (alternate framing) so the picture changes every ~6–8 s
    out = []
    for s in segs:
        dur = s["t1"] - s["t0"]
        nsub = max(1, int(round(dur / 7.0))) if dur > 9 and "prog" not in VIEWS.get(s["v"], {}) else 1
        for k in range(nsub):
            ss = dict(s)
            ss["t0"] = s["t0"] + dur * k / nsub
            ss["t1"] = s["t0"] + dur * (k + 1) / nsub
            ss["var"] = k
            out.append(ss)
    return out


def line_at(seg, t):
    cur = seg["lines"][0]
    for l in seg["lines"]:
        if l["start"] - 0.12 <= t:
            cur = l
    return cur


def shake_at(seg, t):
    sx = sy = 0.0
    for l in seg["lines"]:
        if l.get("cam") == "shake" or any(f in l.get("fx", []) for f in ("impact", "flash")) or \
                any(x in l["sfx"] for x in ("impact_big", "crash", "fire_whoomp")):
            dt = t - l["start"]
            if 0 <= dt < 0.6:
                amp = 22 * (1 - dt / 0.6) ** 2
                sx += amp * math.sin(dt * 71)
                sy += amp * math.cos(dt * 57)
    if any("shake_soft" in l.get("fx", []) for l in seg["lines"]):
        sx += 3 * math.sin(t * 31)
        sy += 3 * math.cos(t * 27)
    return sx, sy


def render_frame(seg, t, subs, freeze_cache=None):
    view = VIEWS.get(seg["v"], {"prog": "black"})
    ln = line_at(seg, t)
    lt = t - ln["start"]
    ldur = ln["dur"]
    fx = set(ln.get("fx", [])) | set(seg["pfx"])
    u = (t - seg["t0"]) / max(0.01, seg["t1"] - seg["t0"])
    if "prog" in view:
        img = prog_frame(view, t - seg["t0"], seg["t1"] - seg["t0"], t)
    else:
        if "slowmo" in fx:
            u = 0.5 + (u - 0.5) * 0.35
        if "freeze" in ln.get("fx", []) and lt > 0.12:
            u = (ln["start"] + 0.12 - seg["t0"]) / max(0.01, seg["t1"] - seg["t0"])
        ripple = 3.0 if "ripple" in fx else 0.0
        img = camera_frame(view, min(1, max(0, u)), seg["cam"], shake_at(seg, t), ripple, t, seg.get("var", 0))
    img = post(img, fx, t, lt, ldur, t - seg["t0"])
    if "freeze" in ln.get("fx", []) and lt > 0.12:
        lum = img.mean(2, keepdims=True)
        img[:] = img * 0.4 + lum * 0.6
    if "sepia" in fx and "prog" not in view:
        lum = img.mean(2, keepdims=True)
        img[:] = np.concatenate([lum * 1.07, lum * 0.92, lum * 0.72], 2) * 0.95
    img = finish(img, t)
    # overlays: windows, lamps, text
    for l in seg["lines"]:
        a0 = l["chime_at"] if l.get("chime_at") is not None else l["start"]
        if l.get("win"):
            a1 = max(l["end"] + 0.45, a0 + 2.4)
            if a0 <= t < a1:
                draw_window(img, l["win"], t - a0, a1 - t, t)
        if l.get("lamp"):
            a1 = max(l["end"] + 0.3, a0 + 2.6)
            if a0 <= t < a1:
                draw_lamp(img, l["lamp"], t - a0, a1 - t, t)
        if l.get("overlay"):
            a1 = l["end"] + 0.2
            if a0 <= t < a1:
                draw_overlay(img, l["overlay"], t - a0, t)
    draw_subs(img, subs, t)
    return np.clip(img, 0, 1)


def encode_segment(path, frames_iter, nframes):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-tune", "animation", "-pix_fmt", "yuv420p", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in frames_iter:
        p.stdin.write((f * 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()


def render_scene(args):
    sid, segs, subs, t0, t1 = args
    path = VID / f"{sid}.mp4"
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))

    def gen():
        for fi in range(n0, n1):
            t = fi / FPS
            seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
            yield render_frame(seg, t, subs)
    encode_segment(path.with_suffix(".part.mp4"), gen(), n1 - n0)
    os.replace(path.with_suffix(".part.mp4"), path)
    print(f"  {sid} {t1 - t0:6.1f}s", flush=True)
    return path


def main():
    tl = json.loads((EPB / "audio" / "timeline.json").read_text())
    segs = plan(tl)
    subs = subs_for(tl)
    write_srt(subs, OUT / f"episode{EP}_en.srt")
    if "--still" in sys.argv:
        t = float(sys.argv[-1])
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        img = render_frame(seg, t, subs)
        Image.fromarray((img * 255).astype(np.uint8)).save(B / "still.png")
        print(seg["v"], seg["cam"], seg.get("var"))
        return
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    jobs = []
    for sc in tl["scenes"]:
        if only and sc["scene"] not in only:
            continue
        if "--resume" in sys.argv and (VID / f"{sc['scene']}.mp4").exists():
            continue
        ss = [s for s in segs if s["scene"] == sc["scene"]]
        jobs.append((sc["scene"], ss, subs, sc["start"], sc["end"]))
    workers = int(os.environ.get("RENDER_WORKERS", "3"))
    with Pool(workers) as p:
        list(p.imap_unordered(render_scene, sorted(jobs, key=lambda j: -(j[4] - j[3]))))
    if not only or "--mux" in sys.argv:
        mux(tl)


def mux(tl):
    lst = VID / "concat.txt"
    lst.write_text("\n".join(f"file '{VID / (s['scene'] + '.mp4')}'" for s in tl["scenes"]))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i",
                    str(EPB / "audio" / "mix_master.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", str(OUT / f"episode{EP}_master.mp4")], check=True)
    print("MUX_DONE")


if __name__ == "__main__":
    main()
