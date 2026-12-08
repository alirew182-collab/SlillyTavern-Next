#!/usr/bin/env python3
"""Rig renderer: stages puppets on backgrounds and animates them frame by frame (no generative video).

    EP=6 RENDER_WORKERS=3 python3 src/rig/scene.py [scene ids] [--resume] [--still T] [--mux]

Per line of the timeline (= one shot): background plate + puppets from script/epN/stage_src.py, camera framed on
the speaker (wide / two / close / push / pull / pan / tiltup), lip flap from that line's voice, blinks, breathing,
head motion, hair/cloth secondary motion, acts. Action beats (MOVE) are key-pose animation with smears,
afterimages, speed lines, impact frames, sparks and qi. Overlays/subtitles/post FX are shared with src/render.py.
"""
import importlib.util
import json
import math
import zlib
import os
import subprocess
import sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render as R  # noqa: E402
from epcfg import EP, EPB, OUT, SCRIPT  # noqa: E402
from rig.anim import Puppet, blink_track, lip_track  # noqa: E402
from rig import vfx7 as V  # noqa: E402

cv2.setNumThreads(1)
ROOT = Path(__file__).resolve().parents[2]
W, H, FPS = R.W, R.H, R.FPS
PW, PH = 2688, 1536
PLATES = ROOT / "build" / "plates"
RAW = EPB / "raw"
VID = EPB / "video"
VID.mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location("stage_src", SCRIPT / "stage_src.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

SPEAKER_CHAR = {"Ren": "ren", "Lan": "lan", "Jun": "jun", "Tao": "tao", "AhMei": "ahmei", "YinYu": "yinyu",
                "XueNing": "xuening", "JinHao": "jinhao", "GuShan": "gushan", "Eel": "eel", "Announcer": "elder"}
OUTDOOR = {"road", "gate", "market", "arena", "arena_dusk", "roof", "steps", "well", "inn_ext", "board", "vip"}
SPEAKER_CHAR.update(getattr(S, "SPEAKER_CHAR", {}))
OUTDOOR |= set(getattr(S, "OUTDOOR", ()))


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_in(x):
    x = min(1.0, max(0.0, x))
    return x ** 2.2


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 2.5


# ───────────────────────── assets ─────────────────────────
@lru_cache(maxsize=4)
def plate(key):
    for p in (PLATES / f"e{EP}_{key}.jpg", RAW / f"{key}.png"):
        if p.exists():
            im = cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2RGB)
            if im.shape[1] != PW:
                im = cv2.resize(im, (PW, PH), interpolation=cv2.INTER_LANCZOS4)
            return im.astype(np.float32) / 255.0
    return np.full((PH, PW, 3), 0.08, np.float32)


_PUP = {}


def puppet(name, flip=False, decal=None):
    k = (name, flip, decal)
    if k not in _PUP:
        if len(_PUP) > 18:
            _PUP.pop(next(iter(_PUP)))
        p = Puppet(name, flip=flip)
        if decal:
            add_decal(p, decal)
        _PUP[k] = p
    return _PUP[k]


def add_decal(p, decal):
    """Paint onto every layer of the puppet so it moves with the rig (cut cheek, ink bath)."""
    kp = p.kp
    for name, im in p.layers.items():
        im = im.copy()
        if decal == "cheek":
            a, b = kp[23 + 2], kp[23 + 30]
            c = a * 0.55 + b * 0.45
            u = p.unit
            p0 = (int(c[0] - u * 0.09), int(c[1] - u * 0.015))
            p1 = (int(c[0] + u * 0.07), int(c[1] + u * 0.02))
            cv2.line(im, p0, p1, (150, 20, 25), max(1, int(u * 0.012)), cv2.LINE_AA)
            cv2.line(im, (p0[0] + 2, p0[1] - 1), (p1[0] + 2, p1[1] - 1), (235, 120, 120), 1, cv2.LINE_AA)
        if decal == "crack":
            im = V.mask_crack(im, kp, p.unit)
        if decal == "ink":
            h, w = im.shape[:2]
            r = np.random.default_rng(4)
            m = np.zeros((h, w), np.float32)
            top = int(kp[0][1] - p.unit * 0.7)
            m[:max(0, top + int(p.unit * 0.5))] = 1
            for _ in range(60):
                x = int(r.uniform(0, w)); ln = int(r.uniform(0.2, 1.0) * h)
                cv2.line(m, (x, 0), (x, ln), 1.0, int(r.uniform(4, 18)))
            m = cv2.GaussianBlur(m, (0, 0), 3)
            face = np.zeros((h, w), np.float32)
            cv2.ellipse(face, (int(kp[0][0]), int(kp[0][1])), (int(p.unit * 0.22), int(p.unit * 0.3)), 0, 0, 360, 1, -1)
            m = np.clip(m - cv2.GaussianBlur(face, (0, 0), 6) * 0.75, 0, 1)
            im = (im * (1 - 0.88 * m[..., None]) + np.array([12, 12, 18]) * 0.88 * m[..., None]).astype(np.uint8)
        p.layers[name] = im


@lru_cache(maxsize=6)
def cutout(key):
    """Insert image with alpha from anime-seg (for the duck)."""
    from rig import detect
    im = cv2.cvtColor(cv2.imread(str(RAW / f"{key}.png")), cv2.COLOR_BGR2RGB)
    a = detect.alpha(im)
    return im.astype(np.float32) / 255.0, a.astype(np.float32)


# ───────────────────────── voice envelopes ─────────────────────────
@lru_cache(maxsize=64)
def lips(line_id, dur):
    f = EPB / "audio" / "vox" / f"{line_id}.wav"
    if not f.exists():
        return ["closed"] * (int(dur * FPS) + 2)
    import soundfile as sf
    y, sr = sf.read(str(f), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    return lip_track(y, sr, dur + 0.2, FPS)


@lru_cache(maxsize=256)
def blinks(name, total):
    return blink_track(total + 5, FPS, seed=abs(hash(name)) % 10000)


# ───────────────────────── compositing ─────────────────────────
def world_to_screen(cam):
    cx, cy, vw = cam
    vh = vw * H / W
    k = W / vw
    return k, cx - vw / 2, cy - vh / 2


def draw_bg(key, cam, blur=0.0, shake=(0, 0), parallax=0.85):
    cx, cy, vw = cam
    # background moves a little less than the actors (parallax)
    cx = PW / 2 + (cx - PW / 2) * parallax
    cy = PH / 2 + (cy - PH / 2) * parallax
    vw = min(PW, vw * (1 + (1 - parallax) * 0.6))
    k, x0, y0 = world_to_screen((cx, cy, vw))
    M = np.float32([[k, 0, -x0 * k + shake[0]], [0, k, -y0 * k + shake[1]]])
    img = cv2.warpAffine(plate(key), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur > 0.3:
        img = cv2.GaussianBlur(img, (0, 0), blur)
    return img


def light_layer(rgb, al, light):
    L = S.LIGHT[light]
    out = rgb * np.array(L["tint"], np.float32)
    rim = np.clip(al - np.roll(al, 4, axis=1), 0, 1) + 0.5 * np.clip(al - np.roll(al, 3, axis=0), 0, 1)
    out += rim[..., None] * np.array(L["rim"], np.float32) * L["rim_k"] * 0.9
    return out


def blit(img, rgb, al, M, alpha_mul=1.0):
    """Affine-warp a layer (rgb float, al float) into img using M (2x3), touching only its screen bbox."""
    h, w = al.shape
    pts = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    x0, y0 = np.floor(pts.min(0)).astype(int)
    x1, y1 = np.ceil(pts.max(0)).astype(int)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0:
        return None
    M2 = M.copy()
    M2[:, 2] -= (x0, y0)
    sz = (x1 - x0, y1 - y0)
    r = cv2.warpAffine(rgb, M2, sz, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    a = cv2.warpAffine(al, M2, sz, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[..., None] * alpha_mul
    roi = img[y0:y1, x0:x1]
    roi[:] = roi * (1 - a) + r * a
    return (x0, y0, x1, y1)


def actor_M(p, act, cam, dx=0.0, dy=0.0, rot=0.0, sc=1.0, shake=(0, 0), sx=1.0, sy=1.0):
    """Matrix puppet-pixels → screen for an actor spec (x, y = bottom-centre in plate fractions, h = height fraction)."""
    k, x0, y0 = world_to_screen(cam)
    s = act["h"] * PH / p.h * sc
    bx, by = (act["x"] + dx) * PW, (act["y"] + dy) * PH
    A = k * s
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    # rotate around the puppet centre
    pcx, pcy = p.w / 2, p.h / 2
    M = np.float32([[A * c * sx, -A * sn * sy, 0], [A * sn * sx, A * c * sy, 0]])
    centre_world = (bx, by - p.h * s * sy / 2)
    M[0, 2] = (centre_world[0] - x0) * k - (M[0, 0] * pcx + M[0, 1] * pcy) + shake[0]
    M[1, 2] = (centre_world[1] - y0) * k - (M[1, 0] * pcx + M[1, 1] * pcy) + shake[1]
    return M


def face_world(p, act):
    s = act["h"] * PH / p.h
    nose = p.kp[0]
    return (act["x"] * PW - p.w * s / 2 + nose[0] * s, act["y"] * PH - p.h * s + nose[1] * s, p.h * s, s)


def head_top(act):
    """World y of the top of the hair (first opaque row of the drawing)."""
    p = puppet(act["p"], act["flip"])
    if not hasattr(p, "_top"):
        rows = np.where(p.alpha.max(1) > 0.3)[0]
        p._top = int(rows[0]) if len(rows) else 0
    s = act["h"] * PH / p.h
    return act["y"] * PH - p.h * s + p._top * s


def shadow(img, M, p, strength=0.45):
    """Soft contact shadow under a full-body drawing."""
    feet = np.array([p.w / 2, p.h * 0.97, 1], np.float32) @ M.T
    wpx = abs(M[0, 0]) * p.w * 0.38
    if wpx < 4:
        return
    sh = np.zeros((H // 4, W // 4), np.float32)
    cv2.ellipse(sh, (int(feet[0] / 4), int(feet[1] / 4)), (max(1, int(wpx / 4)), max(1, int(wpx / 16))), 0, 0, 360, 1, -1)
    sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 3), (W, H))
    img *= 1 - strength * sh[..., None]


# ───────────────────────── VFX ─────────────────────────
def speedlines(img, t, horizontal=True, seed=0, strength=0.55):
    r = np.random.default_rng(seed + int(t * 12))
    over = np.zeros((H, W), np.float32)
    for _ in range(46):
        y = int(r.uniform(0, H)); x = int(r.uniform(-W * 0.3, W)); ln = int(r.uniform(W * 0.2, W * 0.7))
        if horizontal:
            cv2.line(over, (x, y), (x + ln, y), 1.0, int(r.integers(1, 4)), cv2.LINE_AA)
        else:
            cv2.line(over, (y * W // H, x), (y * W // H, x + ln), 1.0, int(r.integers(1, 4)), cv2.LINE_AA)
    img[:] = img * (1 - strength * over[..., None]) + strength * over[..., None] * 0.95


def radial_lines(img, t, cx, cy, strength=0.5):
    r = np.random.default_rng(int(t * 12))
    over = np.zeros((H, W), np.float32)
    for _ in range(110):
        ang = r.uniform(0, 2 * np.pi); r0 = r.uniform(260, 520)
        cv2.line(over, (int(cx + math.cos(ang) * r0), int(cy + math.sin(ang) * r0)),
                 (int(cx + math.cos(ang) * 1800), int(cy + math.sin(ang) * 1800)), 1.0, int(r.integers(1, 4)), cv2.LINE_AA)
    img[:] = img * (1 - strength * over[..., None]) + strength * over[..., None] * 0.05


def impact_frame(img, age, cx, cy):
    """Classic anime impact frame: 2 frames inverted ink, then a white flash that decays."""
    if age < 0 or age > 0.5:
        return
    if age < 2.2 / FPS:
        lum = img.mean(2, keepdims=True)
        x = np.clip((0.5 - lum) * 4 + 0.5, 0, 1)
        img[:] = np.concatenate([x, x * 0.93, x * 0.9], 2)
        radial_lines(img, age, cx, cy, 0.9)
    else:
        img += max(0.0, 1 - age / 0.3) ** 2 * 0.55


def sparks(img, age, cx, cy, col=(1.0, 0.85, 0.5), n=34, seed=0, spread=1.0):
    if age < 0 or age > 0.7:
        return
    r = np.random.default_rng(seed)
    over = np.zeros_like(img)
    for i in range(n):
        ang = r.uniform(0, 2 * np.pi); v = r.uniform(500, 1600) * spread
        x = cx + math.cos(ang) * v * age; y = cy + math.sin(ang) * v * age + 900 * age * age
        tail = 0.025 + 0.02 * r.random()
        x2 = cx + math.cos(ang) * v * max(0, age - tail); y2 = cy + math.sin(ang) * v * max(0, age - tail) + 900 * max(0, age - tail) ** 2
        b = max(0.0, 1 - age / 0.7)
        cv2.line(over, (int(x2), int(y2)), (int(x), int(y)), tuple(float(c) * b for c in col), 2 + int(r.integers(0, 2)), cv2.LINE_AA)
    img += cv2.GaussianBlur(over, (0, 0), 2) * 1.2 + over


def glow_layer(img, al_screen, col, strength=1.0):
    # outer glow only: the fighter stays readable, the qi sits around the silhouette
    g = cv2.GaussianBlur(al_screen, (0, 0), 22)
    g = np.clip(g * 1.6 - al_screen * 1.2, 0, 1)
    img += g[..., None] * np.array(col, np.float32) * 0.55 * strength


def ink_burst(img, age, cx, cy, col=(0.03, 0.03, 0.05), seed=1):
    if age < 0 or age > 1.0:
        return
    r = np.random.default_rng(seed)
    for i in range(40):
        ang = r.uniform(-np.pi, 0); v = r.uniform(300, 1200)
        x = cx + math.cos(ang) * v * age; y = cy + math.sin(ang) * v * age + 1400 * age * age
        rad = int(r.uniform(6, 22) * (1 - age * 0.5))
        cv2.circle(img, (int(x), int(y)), max(1, rad), col, -1, cv2.LINE_AA)


def beads(img, age, cx, cy):
    r = np.random.default_rng(9)
    for i in range(160):
        ang = r.uniform(0, 2 * np.pi); v = r.uniform(200, 1100)
        x = cx + math.cos(ang) * v * age; y = cy + math.sin(ang) * v * age + 1300 * age * age
        if y > H + 20:
            continue
        rad = int(r.uniform(5, 11))
        col = (0.95, 0.75, 0.3) if i % 9 else (0.05, 0.05, 0.05)
        cv2.circle(img, (int(x), int(y)), rad, col, -1, cv2.LINE_AA)
        cv2.circle(img, (int(x - rad / 3), int(y - rad / 3)), max(1, rad // 3), (1, 1, 0.9), -1, cv2.LINE_AA)


def qi_stream(img, t, tx, ty, col, n=60):
    r = np.random.default_rng(3)
    for i in range(n):
        sx, sy = r.uniform(0, W), r.uniform(0, H * 0.6)
        ph = (t * 0.9 + r.random()) % 1.0
        x = sx + (tx - sx) * ph ** 1.5; y = sy + (ty - sy) * ph ** 1.5
        cv2.circle(img, (int(x), int(y)), 3, col, -1, cv2.LINE_AA)


CHAR_COL = {"ren": (1.0, 0.78, 0.42), "xn": (1.0, 0.9, 0.55), "xuening": (1.0, 0.9, 0.55), "tao": (0.45, 1.0, 0.7),
            "lan": (1.0, 0.32, 0.28), "gushan": (0.75, 0.85, 1.0), "eel": (0.35, 0.6, 1.0), "diver": (0.35, 0.6, 1.0),
            "hong": (1.0, 0.55, 0.25), "jun": (1.0, 0.95, 0.45), "shibao": (0.9, 0.9, 0.9), "zhaopin": (0.8, 0.7, 1.0)}


CHAR_COL.update(getattr(S, "CHAR_COL", {}))


def screen_kp(p, M):
    """Puppet keypoints (drawing px) → screen px through the actor's affine."""
    return p.kp[:, :2] @ M[:, :2].T + M[:, 2]


def hand_pt(k, forward=1):
    """The wrist that is further toward +forward (x), falling back to the raised one."""
    a, b = k[9], k[10]
    return a if (a[0] - b[0]) * forward > 0 else b


def chest_pt(k):
    return (k[5] + k[6]) / 2 * 0.7 + (k[11] + k[12]) / 2 * 0.3


def char_col(pname):
    return CHAR_COL.get(pname.split("_")[0], (1.0, 0.85, 0.5))


def sword_arc(img, age, cx, cy, col, dirn=1, r=260, seed=0):
    """Crescent sword trail sweeping through the contact point (anime 'slash arc'), additive with glow."""
    if age < -0.14 or age > 0.16:
        return
    k = (age + 0.14) / 0.3                      # 0..1 over the swing
    rng = np.random.default_rng(seed)
    tilt = rng.uniform(-35, 35)
    a0 = 200 if dirn > 0 else -20
    sweep = 150 * min(1.0, k * 1.6)
    fade = 1.0 if age < 0.02 else max(0.0, 1 - (age - 0.02) / 0.14)
    over = np.zeros_like(img)
    c = (int(cx - dirn * r * 0.35), int(cy))
    for i, (th, br) in enumerate(((34, 0.35), (20, 0.7), (9, 1.0), (3, 1.0))):
        lo = a0 + (sweep * 0.35 if i < 2 else sweep * 0.15) * dirn
        hi = a0 + sweep * dirn
        cv2.ellipse(over, c, (int(r), int(r * 0.55)), tilt, min(lo, hi), max(lo, hi),
                    tuple(float(v) * br if i < 3 else 1.0 for v in col), th, cv2.LINE_AA)
    img += cv2.GaussianBlur(over, (0, 0), 7) * 1.2 * fade + over * 0.8 * fade


def shockwave(img, age, cx, cy, col=(1.0, 0.95, 0.85), ground=True, big=1.0):
    if age < 0 or age > 0.38:
        return
    k = age / 0.38
    over = np.zeros_like(img)
    rad = int((40 + 420 * ease_out(k)) * big)
    th = max(2, int(14 * (1 - k) * big))
    cv2.ellipse(over, (int(cx), int(cy)), (rad, int(rad * (0.32 if ground else 0.9))), 0, 0, 360, col, th, cv2.LINE_AA)
    img += cv2.GaussianBlur(over, (0, 0), 6) * (1 - k) * 1.0 + over * (1 - k) * 0.35


def debris(img, age, cx, gy, seed=0, n=22, col=(0.16, 0.13, 0.11)):
    """Stone chips with gravity + a dust cloud rolling out at ground level."""
    if age < 0 or age > 1.1:
        return
    r = np.random.default_rng(seed)
    dust = np.zeros((H // 4, W // 4), np.float32)
    for i in range(14):
        dxs = r.uniform(-1, 1)
        x = cx + dxs * (120 + 520 * ease_out(min(1, age / 0.8)))
        cv2.circle(dust, (int(x / 4), int((gy - r.uniform(0, 60) * age) / 4)), int((20 + 70 * age) * r.uniform(0.6, 1.2) / 4) + 1,
                   float(r.uniform(0.25, 0.5)), -1, cv2.LINE_AA)
    d = cv2.resize(cv2.GaussianBlur(dust, (0, 0), 4), (W, H))[..., None] * max(0.0, 1 - age / 1.1)
    img[:] = img * (1 - d * 0.6) + np.array([0.62, 0.56, 0.5], np.float32) * d * 0.6
    for i in range(n):
        ang = r.uniform(-np.pi * 0.95, -np.pi * 0.05); v = r.uniform(400, 1300)
        x = cx + math.cos(ang) * v * age; y = gy + math.sin(ang) * v * age + 2400 * age * age
        if y > gy + 40:
            continue
        s_ = r.uniform(5, 15)
        pts = np.array([[x + s_ * math.cos(a_ + age * 9), y + s_ * math.sin(a_ + age * 9)]
                        for a_ in (0, 2.1, 4.0)], np.int32)
        cv2.fillConvexPoly(img, pts, col, cv2.LINE_AA)


def dutch(img, deg, zoom=1.04):
    if abs(deg) < 0.05 and zoom == 1.0:
        return img
    Mr = cv2.getRotationMatrix2D((W / 2, H / 2), deg, zoom)
    return cv2.warpAffine(img, Mr, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def slash_line(img, age, col=(1, 1, 1)):
    if age < 0 or age > 0.35:
        return
    k = age / 0.35
    over = np.zeros_like(img)
    cv2.line(over, (int(-100 + 2200 * min(1, k * 2)), int(H * 0.8)), (-100, int(H * 0.2)), col, 10, cv2.LINE_AA)
    img += cv2.GaussianBlur(over, (0, 0), 6) * (1 - k) * 1.5 + over * (1 - k)


# ───────────────────────── stage rendering ─────────────────────────
def actor_state(name, t, total, speaking_line=None, line_t0=0.0, act=None, act_t=0.0, listening=False):
    """Channel values for one actor at time t (drawings change on twos)."""
    tq = math.floor(t * 12) / 12
    ph = (abs(hash(name)) % 628) / 100
    st = {"breath": 1.0, "phase": ph, "wind": 0.5,
          "head": 1.6 * math.sin(0.31 * tq + ph) + 0.6 * math.sin(0.83 * tq + 2 * ph),
          "nod": 0.25 * math.sin(0.5 * tq + ph)}
    fi = int(t * FPS)
    bl = blinks(name, total)
    st["eyes"] = bl[min(fi, len(bl) - 1)]
    if speaking_line is not None:
        lp = lips(speaking_line["id"], speaking_line["dur"])
        j = int((t - speaking_line["start"]) * FPS)
        if 0 <= j < len(lp):
            st["mouth"] = lp[j]
        st["nod"] += 0.6 * math.sin(2.3 * tq + ph) * (1 if st.get("mouth", "closed") != "closed" else 0.3)
        st["head"] += 1.2 * math.sin(1.1 * tq + ph)
    if listening:
        st["head"] += 1.5
    if act:
        a = act_t
        if act == "smile":
            st["head"] += 3 * ease(a / 0.5); st["nod"] += 0.6 * ease(a / 0.4)
            if 0.2 < a < 1.6 and st["eyes"] == "open":
                st["eyes"] = "half"
        elif act == "laugh":
            st["nod"] += 1.2 * abs(math.sin(a * 9)); st["head"] += 2.5
            st["eyes"] = "closed" if 0.1 < a < 1.6 else st["eyes"]
            st["mouth"] = "open" if int(a * 12) % 2 == 0 and a < 1.6 else "mid"
        elif act == "talk":
            st["armR"] = -10 * (0.5 + 0.5 * math.sin(a * 3.1))
        elif act == "click":
            st["armR"] = -6 * (1 if int(a * 3) % 2 == 0 else 0)
        elif act == "give":
            st["armR"] = -18 * ease(a / 0.6)
        elif act == "turn":
            st["head"] += -6 * ease(a / 0.8)
        elif act in ("shock", "freeze"):
            st["breath"] = 0.15; st["wind"] = 0.25
            st["head"] = 0.3 * st["head"] - (2.5 if act == "shock" else 0)
            if act == "shock" and a < 0.3:
                st["eyes"] = "open"
        elif act == "bow":
            st["nod"] += 2.2 * ease(a / 0.8) * (1 - ease((a - 1.6) / 0.6))
        elif act == "lean":
            st["sway"] = 2.0 * ease(a / 0.8)
        elif act == "hum":
            st["head"] += 3 * math.sin(a * 2.4)
        elif act == "look_up":
            st["head"] += -2; st["nod"] += -2.5 * ease(a / 0.6)
        elif act == "breathe":
            st["breath"] = 2.2
    return tq, st


def frame_actor_cam(stage, actors, speaker_idx, cam, u, line_idx):
    """Return camera (cx, cy, vw) for a dialogue stage."""
    if not actors:
        base = (PW / 2, PH / 2, PW * 0.98)
        if cam == "pan":
            return (PW * (0.42 + 0.16 * ease(u)), PH / 2, PW * 0.8)
        if cam == "tiltup":
            return (PW / 2, PH * (0.62 - 0.22 * ease(u)), PW * 0.78)
        if cam == "pull":
            return (PW / 2, PH / 2, PW * (0.82 + 0.16 * ease(u)))
        return (PW / 2, PH / 2, PW * (0.98 - 0.12 * ease(u)))
    infos = []
    for a in actors:
        p = puppet(a["p"], a["flip"])
        infos.append(face_world(p, a))
    xs = [a["x"] * PW for a in actors]
    foc = speaker_idx if speaker_idx is not None else (0 if len(actors) == 1 else None)
    if cam is None:
        cam = "close" if (len(actors) == 1 or (foc is not None and line_idx % 2 == 0)) else "two"
    if cam in ("close", "push") and foc is not None:
        fx, fy, ah, s = infos[foc]
        vw_min = W * s / 1.55
        vw = max(vw_min, ah * 0.52 * W / H)
        if cam == "push":
            vw *= 1.12 - 0.12 * ease(u)
        vw = min(vw, PW)
        return (fx, fy + vw * H / W * 0.16, vw)
    if cam == "two" and len(actors) >= 2:
        if foc is None:
            i, j = 0, 1
        else:
            others = sorted((abs(xs[k] - xs[foc]), k) for k in range(len(actors)) if k != foc)
            i, j = foc, others[0][1]
        cx = (xs[i] + xs[j]) / 2
        vw = max(abs(xs[i] - xs[j]) * 1.9, PW * 0.6)
        # both heads inside the frame with headroom (a tall adult beside a child must not lose the forehead)
        ytop = min(head_top(actors[k]) for k in (i, j))
        ybot = max(infos[k][1] for k in (i, j))
        vw = max(vw, (ybot - ytop) / 0.5 * W / H)
        vw = min(vw * (1.02 - 0.03 * u), PW)
        vh = vw * H / W
        return (cx, ytop - vh * 0.04 + vh / 2, vw)
    # wide / pull / pan / tiltup / shake / title
    cx = (min(xs) + max(xs)) / 2
    vw = PW * 0.98
    if cam == "pull":
        vw = PW * (0.84 + 0.14 * ease(u))
    elif cam == "push":
        vw = PW * (0.98 - 0.14 * ease(u))
    elif cam == "pan":
        cx = PW * (0.42 + 0.16 * ease(u)); vw = PW * 0.82
    else:
        vw = PW * (0.98 - 0.04 * u)
    return (cx, PH / 2, vw)


def clamp_cam(cam):
    cx, cy, vw = cam
    vw = min(vw, PW)
    vh = vw * H / W
    cx = min(max(cx, vw / 2), PW - vw / 2)
    cy = min(max(cy, vh / 2), PH - vh / 2)
    return (cx, cy, vw)


def render_stage(key, st, seg, t, total):
    ln = seg["line"]
    lt = t - seg["t0"]
    u = lt / max(0.01, seg["t1"] - seg["t0"])
    actors = sorted(st["actors"], key=lambda a: a["z"])
    sp_char = SPEAKER_CHAR.get(ln["speaker"])
    sp_idx = None
    for i, a in enumerate(st["actors"]):
        if sp_char and S.PUP[a["p"]][0] == sp_char:
            sp_idx = i
            break
    cam_mode = seg["cam"]
    focus = sp_idx if sp_idx is not None else (0 if len(st["actors"]) == 1 else None)
    cam = frame_actor_cam(key, st["actors"], focus, cam_mode, u, seg["idx"])
    sh = shake_at(seg, t) if (cam_mode == "shake" or st.get("shake")) else (0.0, 0.0)
    cam = clamp_cam(cam)
    close = cam[2] < PW * 0.7
    img = draw_bg(st["bg"], cam, blur=2.2 if close else 0.6, shake=sh)
    light = st.get("light", "day")
    wind = 0.75 if st["bg"] in OUTDOOR else 0.3
    act = ln.get("act") or st.get("act")
    kps = {}
    if st.get("dark"):
        img *= np.array([0.22, 0.24, 0.34], np.float32)
    for i, a in enumerate(actors):
        decal = "cheek" if st.get("cheek") and a["p"] == "ren_talk" else ("ink" if st.get("ink") and a["p"] == "gushan_talk" else None)
        if st.get("crack") and a["p"].startswith("collector"):
            decal = "crack"
        p = puppet(a["p"], a["flip"], decal)
        idx = st["actors"].index(a)
        speaking = ln if (idx == sp_idx and ln["speaker"] != "none") else None
        a_act = act if (idx == focus or len(st["actors"]) == 1) else None
        tq, chan = actor_state(a["p"], t, total, speaking, ln["start"], a_act, max(0.0, t - ln["start"]),
                               listening=(sp_idx is not None and idx != sp_idx))
        chan["wind"] = wind * chan.get("wind", 0.5) / 0.5
        if "slowmo" in ln.get("fx", []):
            tq = seg["t0"] + (tq - seg["t0"]) * 0.3
        dx = 0.0
        if st.get("act") == "leave" and idx == 0:
            dx = 0.25 * ease(u)
        rgb, al = p.draw(tq, chan)
        rgb = light_layer(rgb, al, light)
        if st.get("dark"):
            rgb = rgb * np.array([0.3, 0.32, 0.45], np.float32)
        M = actor_M(p, a, cam, dx=dx, shake=sh)
        if a["p"].split("_")[1] in ("guard", "still", "stance", "stand") or "fall" in a["p"]:
            shadow(img, M, p)
        blit(img, rgb, al, M, 1.0 if st.get("act") != "leave" else 1 - ease((u - 0.6) / 0.4))
        kps[a["p"]] = screen_kp(p, M)
    stage_fx(img, st, kps, t, t - seg["t0"])
    if st.get("slash"):
        slash_line(img, t - ln["start"])
    if st.get("lampsight"):
        g = img.mean(2, keepdims=True)
        img[:] = img * 0.55 + g * np.array([0.5, 0.55, 0.75]) * 0.45
    return img


def stage_fx(img, st, kps, t, lt):
    """Ep7 stage flags drawn over the actors: Folded Flame seed, account thread, bound chains, pond, held lantern."""
    if not kps:
        if st.get("thread"):
            V.red_thread(img, (W * 0.3, H * 0.6), (W * 1.05, -H * 0.1), t)
        return
    ren = next((k for n, k in kps.items() if n.startswith("ren")), None)
    if st.get("wet"):
        V.water_plane(img, t, 0.8)
        R.particles(img, ["drips"], t, 1.0)
    if st.get("chains_bind") and ren is not None:
        V.chain_loops(img, ren, t, W=W)
    if st.get("seed") and ren is not None:
        hp = hand_pt(ren, 1)
        V.seed_flame(img, hp[0], hp[1], t, 1.0 + 0.2 * math.sin(t * 5))
    if st.get("thread") and ren is not None:
        src = next((chest_pt(k) for n, k in kps.items() if n.startswith("ahmei")), np.array([W * 1.05, -H * 0.1]))
        V.red_thread(img, tuple(chest_pt(ren)), tuple(src), t)
    if st.get("lantern_held"):
        am = next((k for n, k in kps.items() if n.startswith("ahmei")), None)
        if am is not None:
            V.held_lantern(img, float(am[0][0]), float(am[0][1]) - float(np.linalg.norm(am[6] - am[5])) * 1.4 - 60, t)


def shake_at(seg, t, amp=24):
    ln = seg["line"]
    dt = t - ln["start"]
    if 0 <= dt < 0.6:
        a = amp * (1 - dt / 0.6) ** 2
        return (a * math.sin(dt * 71), a * math.cos(dt * 57))
    return (0.0, 0.0)


def move_fx(img, mv, mkps, t, lt, u, age_imp, contact, kind):
    """Ep7 move flags: coin chains, bound chains (and their melt), Folded Flame seed, the thread cut, coin storm,
    steam, petal arcs, foreground lanterns."""
    if mv.get("coins_storm"):
        V.coin_storm(img, t, 0.9)
    A_ = mkps.get("a"); B_ = mkps.get("b")
    if mv.get("chains") and A_:
        a, k = A_
        fwd = 1 if a["flip"] else -1          # Collector drawings face left unless flipped
        hp = hand_pt(k, fwd)
        if B_ and not B_[0]["p"].startswith("coll"):
            tgt = chest_pt(B_[1])
        elif kind == "clash":
            tgt = np.array(contact)
        else:
            tgt = np.array([hp[0] + fwd * W * 0.55, hp[1] + H * 0.12])
        wave = 1.0 if kind in ("dash", "clash") else 0.5
        for j in range(2):
            V.chain(img, tuple(hp), (tgt[0], tgt[1] + j * 70 - 35), t + j * 0.21, wave=wave, coins=8, seed=j * 3)
    if mv.get("chains_idle"):
        for n_, (a, k) in mkps.items():
            if a["p"].startswith("coll"):
                for w in (9, 10):
                    V.chain(img, tuple(k[w]), (k[w][0] + 50, H * 0.93), t, wave=0.12, coins=6, seed=w, width=6)
    ren = next((k for a, k in mkps.values() if a["p"].startswith("ren")), None)
    if (mv.get("chains_bind") or mv.get("melt")) and ren is not None:
        heat = min(1.0, lt / 0.45) if mv.get("melt") else 0.0
        V.chain_loops(img, ren, t, heat=heat, to_edge=not mv.get("melt"), W=W)
    if mv.get("seed") and ren is not None:
        hp = hand_pt(ren, -1 if mkps["a"][0]["flip"] else 1) if mkps.get("a") else ren[10]
        V.seed_flame(img, hp[0], hp[1], t, 1.15 + 0.25 * math.sin(t * 6))
    if mv.get("thread_cut") and ren is not None:
        V.red_thread(img, tuple(chest_pt(ren)), (W * 1.05, -H * 0.1), t, cut_age=lt - 0.18)
        if 0.18 <= lt < 0.5:
            sparks(img, lt - 0.18, W * 0.62, H * 0.18, col=(1.0, 0.4, 0.35), n=40, seed=9)
    if mv.get("steam"):
        V.steam(img, t, contact[0], contact[1] + 120, k=1.0 if age_imp is None or age_imp > 0 else 0.0)
    if mv.get("petals") and A_:
        a, k = A_
        hp = hand_pt(k, -1 if not a["flip"] else 1)
        V.petals_arc(img, t, hp[0], hp[1])
        R.particles(img, ["petals"], t, 1.2)
    if mv.get("lanterns_fall"):
        V.lanterns_fall(img, t + 3.7, seed=29, n=3, burning=1.0)


def render_move(key, mv, seg, t):
    ln = seg["line"]
    lt = t - seg["t0"]
    dur = max(0.2, seg["t1"] - seg["t0"])
    u = min(1.0, lt / dur)
    kind = mv["kind"]
    light = mv.get("light", "day" if mv["bg"] not in ("arena_dusk",) else "dusk")
    zoom = mv.get("zoom", 1.0)
    cam = (PW / 2, PH * 0.5, PW * 0.92 / zoom * (1 - 0.05 * u))
    if mv.get("sky"):
        cam = (PW / 2, PH * 0.38, PW * 0.8)
    fxs = set(ln.get("fx", []))
    t_imp = None
    if kind == "clash":
        t_imp = mv.get("stop", 0.45) * dur
    elif kind == "hit":
        t_imp = 0.06
    elif kind == "pose" and mv.get("land"):
        t_imp = 0.0
    sh = (0.0, 0.0)
    if t_imp is not None and 0 <= lt - t_imp < 0.5:
        a_ = 26 * (1 - (lt - t_imp) / 0.5) ** 2
        sh = (a_ * math.sin((lt - t_imp) * 71), a_ * math.cos((lt - t_imp) * 57))
    if ln.get("cam") == "shake" and t_imp is None:
        sh = shake_at(seg, t)
    # hit-stop: on contact the world holds for three frames (the impact flash keeps playing), camera punches in
    age_imp = (lt - t_imp) if (t_imp is not None and not mv.get("miss")) else None
    if age_imp is not None and age_imp >= 0:
        HS = 3 / FPS
        lt = t_imp if age_imp < HS else lt - HS
        u = min(1.0, lt / dur)
        cam = (cam[0], cam[1], cam[2] / (1 + 0.085 * math.exp(-age_imp * 9)))
    moving = kind == "dash" and u < 0.75
    img = draw_bg(mv["bg"], cam, blur=0.0, shake=sh)
    if moving or "speedlines" in fxs:
        img = cv2.blur(img, (41, 1)) if moving else img
        speedlines(img, t, True, seed=hash(key) % 100, strength=0.45 if moving else 0.3)
    if mv.get("lamps"):
        img *= 1 - 0.55 * ease(lt / 0.5)
    specs = [(n, mv[n]) for n in ("a", "b", "c") if mv.get(n)]
    contact = (W / 2, H * 0.5)
    mkps = {}
    if mv.get("lanterns_fall"):
        V.lanterns_fall(img, t, n=12)
    if mv.get("splash") == "water":
        V.water_plane(img, t, 0.8)
    for n, a in specs:
        p = puppet(a["p"], a["flip"])
        dx = dy = rot = 0.0
        tq = math.floor((seg["t0"] + lt) * 12) / 12
        chan = {"breath": 0.6, "wind": 1.0, "head": 0.0, "nod": 0.0, "eyes": "open", "phase": 0}
        ghost = []
        sx = sy = 1.0
        flash = 0.0
        if kind == "dash" and n == "a":
            # anticipation (crouch + lean back) → stretched travel (lean in) → squash on arrival
            x0, x1 = a["x"], mv["x1"]
            dirn = 1 if x1 >= x0 else -1
            UA = 0.0 if mv.get("slide") else 0.12
            if u < UA:
                e = ease(u / UA)
                dx = -0.022 * dirn * e; sx, sy = 1 + 0.05 * e, 1 - 0.07 * e; rot = -5 * dirn * e
                k = 0.0
            else:
                uu = min(1.0, (u - UA) / (0.75 - UA))
                k = ease_in(uu) if not mv.get("slide") else ease_out(uu)
                dx = (x1 - x0) * k - 0.022 * dirn * (1 - ease_out(min(1, uu * 4)))
                if uu < 1:
                    sx, sy = 1.13, 0.94; rot = 7 * dirn
                else:
                    e = max(0.0, 1 - (u - 0.75) / 0.12)
                    sx, sy = 1 - 0.07 * e, 1 + 0.05 * e; rot = 3 * dirn * e
            if "y1" in mv:
                dy = (mv["y1"] - a["y"]) * math.sin(min(1, u / 0.75) * math.pi / 2)
            rot += mv.get("spin", 0) * k
            if moving and u >= UA:
                for g, al_ in ((0.05, 0.38), (0.1, 0.24), (0.15, 0.14), (0.2, 0.07)):
                    kk = ease_in(max(0, (u - g / dur) - UA) / (0.75 - UA))
                    ghost.append(((x1 - x0) * kk, al_))
        elif kind == "clash":
            side = -1 if n == "a" else 1
            meet = mv.get("stop", 0.45)
            target = 0.5 + side * 0.12
            dirn = 1 if target >= a["x"] else -1
            UA = min(0.1, meet * 0.3)
            if u < UA:
                e = ease(u / UA)
                dx = -0.02 * dirn * e; sx, sy = 1 + 0.05 * e, 1 - 0.06 * e; rot = -5 * dirn * e
            else:
                k = ease_in(min(1, (u - UA) / (meet - UA)))
                dx = (target - a["x"]) * k
                if u < meet:
                    sx, sy = 1.1, 0.95; rot = 6 * dirn
                    ghost = [((target - a["x"]) * ease_in(max(0, u - g / dur - UA) / (meet - UA)), al_)
                             for g, al_ in ((0.05, 0.34), (0.1, 0.2), (0.15, 0.1))]
                else:
                    e = max(0.0, 1 - (u - meet) / 0.15)
                    dx += side * 0.05 * ease_out((u - meet) / 0.3)
                    sx, sy = 1 - 0.08 * e, 1 + 0.05 * e; rot = -4 * dirn * e
        elif kind == "hit" and n == "b":
            push = mv.get("push", 0.3)
            k = ease_out(max(0, lt - 0.05) / max(0.2, dur * 0.8))
            dx = push * k
            rot = mv.get("spin", 0) * k
            dy = -0.03 * math.sin(min(1, k) * math.pi) if abs(push) > 0.1 else 0
            if age_imp is not None and 0 <= age_imp < 0.16:      # body crumples on the hit, white hit-flash
                e = 1 - age_imp / 0.16
                sx, sy = 1 - 0.12 * e, 1 + 0.06 * e
                flash = 1.0 if age_imp < 2.5 / FPS else 0.0
        elif kind == "hit" and n == "a":
            dirn = -1 if a["flip"] else 1
            if lt < 0.06:
                e = lt / 0.06; sx, sy = 1.1 * e + (1 - e), 0.95 * e + (1 - e); rot = 6 * dirn * e
            else:
                dx = 0.02 * dirn * ease_out(lt / 0.1)
                e = max(0.0, 1 - (lt - 0.06) / 0.2); sx, sy = 1 + 0.08 * e, 1 - 0.04 * e; rot = 6 * dirn * e
        elif kind == "pose" and mv.get("drop") and n == "a":
            dy = -0.6 * (1 - ease_out(lt / 0.35))
        if "slowmo" in fxs:
            tq = seg["t0"] + (tq - seg["t0"]) * 0.3
        rgb, al = p.draw(tq, chan)
        rgb = light_layer(rgb, al, light)
        if flash:
            rgb = rgb * 0.25 + 0.75
        gcol = np.array(char_col(a["p"]), np.float32) * 1.1
        for gdx, galpha in ghost:
            Mg = actor_M(p, a, cam, dx=gdx, dy=dy, rot=rot, shake=sh, sx=sx, sy=sy)
            blit(img, rgb * 0.35 + gcol * 0.65, al, Mg, galpha)
        M = actor_M(p, a, cam, dx=dx, dy=dy, rot=rot, shake=sh, sx=sx, sy=sy)
        if not mv.get("sky") and not (kind == "hit" and n == "b") and kind != "dash":
            shadow(img, M, p, 0.35)
        if moving and n == "a" and "smear" in fxs:
            rgb_s = cv2.blur(rgb, (31, 1)); al_s = cv2.blur(al, (31, 1))
            blit(img, rgb_s, al_s, M, 0.85)
        else:
            bb = blit(img, rgb, al, M)
        mkps[n] = (a, screen_kp(p, M))
        if mv.get("qi") and n == "a":
            al_scr = np.zeros((H, W), np.float32)
            Mq = M.copy()
            cv2.warpAffine(al, Mq, (W, H), dst=al_scr, borderMode=cv2.BORDER_CONSTANT)
            glow_layer(img, al_scr, mv["qi"], 0.9 + 0.3 * math.sin(t * 9))
        if mv.get("water") and n == "a":
            ctr = np.array([p.w / 2, p.h / 2, 1], np.float32) @ M.T
            r = np.random.default_rng(int(t * 12))
            for i in range(24):
                ang = r.uniform(0, 2 * np.pi); rad = r.uniform(80, 260)
                cv2.ellipse(img, (int(ctr[0] + math.cos(ang) * rad), int(ctr[1] + math.sin(ang) * rad * 0.6)),
                            (int(r.uniform(20, 60)), int(r.uniform(4, 10))), math.degrees(ang) + 90, 0, 360,
                            (0.08, 0.12, 0.2), -1, cv2.LINE_AA)
                cv2.ellipse(img, (int(ctr[0] + math.cos(ang) * rad), int(ctr[1] + math.sin(ang) * rad * 0.6)),
                            (int(r.uniform(10, 30)), 2), math.degrees(ang) + 90, 0, 360, (0.8, 0.85, 0.9), -1, cv2.LINE_AA)
        if n == "b" or (n == "a" and kind == "pose"):
            ctr = np.array([p.w * 0.5, p.h * 0.4, 1], np.float32) @ M.T
            contact = (float(ctr[0]), float(ctr[1]))
    if kind == "clash":
        contact = (W / 2, H * (0.42 if not mv.get("sky") else 0.5))
    move_fx(img, mv, mkps, t, lt, u, age_imp, contact, kind)
    if age_imp is not None:
        age = age_imp
        seed = zlib.crc32(key.encode()) % 1000
        ca = char_col(mv["a"]["p"]) if mv.get("a") else (1.0, 0.85, 0.5)
        if kind in ("clash", "hit"):
            da = (-1 if mv["a"]["flip"] else 1) if mv.get("a") else (1 if mv["b"]["x"] > 0.5 else -1)
            if kind == "clash":
                da = 1 if mv["a"]["x"] < 0.5 else -1
            sword_arc(img, age, contact[0], contact[1], ca, da, seed=seed)
            if kind == "clash" and mv.get("b"):
                sword_arc(img, age - 0.03, contact[0], contact[1] + 30, char_col(mv["b"]["p"]), -da, r=220, seed=seed + 1)
        shockwave(img, age, contact[0], contact[1], col=tuple(min(1.0, v * 0.5 + 0.55) for v in ca),
                  ground=False, big=1.2 if kind == "clash" else 0.9)
        heavy = kind == "clash" or abs(mv.get("push", 0)) > 0.2 or mv.get("land") or mv.get("drop")
        if heavy and not mv.get("sky"):
            gy = H * 0.9
            shockwave(img, age - 0.02, contact[0], gy, ground=True, big=0.8)
            debris(img, age, contact[0], gy, seed=seed)
        impact_frame(img, age, *contact)
        sparks(img, age, *contact, col=mv.get("qi", ca), seed=seed)
        if mv.get("splash") == "ink":
            ink_burst(img, age, contact[0], H * 0.75)
        if mv.get("splash") == "water":
            V.water_splash(img, age, contact[0], H * 0.8)
        if mv.get("coins_burst"):
            V.coin_burst(img, age, *contact, seed=zlib.crc32(key.encode()) % 97)
    if mv.get("miss") and 0 <= lt < 0.6:
        sparks(img, lt, *contact, col=(0.7, 0.8, 1.0), n=12, seed=3, spread=0.3)
    if mv.get("land"):
        R.particles(img, ["dust"], lt, 1.6)
    if mv.get("coins_burst") and kind == "pose":
        V.coin_burst(img, lt, W * mv["a"]["x"], H * 0.5, seed=5)
    if mv.get("stroke"):
        V.stroke900(img, u, lt)
    if mv.get("lamps"):
        p = puppet(mv["a"]["p"], mv["a"]["flip"])
        Mh = actor_M(p, mv["a"], cam)
        hand = np.array([p.w * 0.55, p.h * 0.35, 1], np.float32) @ Mh.T
        qi_stream(img, t, hand[0], hand[1], (1.0, 0.75, 0.35))
    # fight atmosphere: drifting embers in the arena, dust motes indoors
    R.particles(img, ["embers"] if mv["bg"].startswith("arena") else ["dust"], t, 0.55)
    if kind in ("clash", "hit", "dash"):
        # dutch angle for fight shots; a twist of the frame on impact
        base = mv.get("tilt", 2.2 if zlib.crc32(key.encode()) % 2 else -2.2)
        kick = 0.0
        if age_imp is not None and 0 <= age_imp < 0.4:
            kick = 2.5 * (1 - age_imp / 0.4) ** 2 * math.sin(age_imp * 40)
        img = dutch(img, base * (0.6 + 0.4 * u) + kick, 1.045)
    return img


def render_insert(key, mv, seg, t):
    lt = t - seg["t0"]
    dur = max(0.2, seg["t1"] - seg["t0"])
    u = lt / dur
    src = (mv or {}).get("img", key if key in S.INS else None)
    if key == "j_duck" or (mv and mv.get("kind") == "duck"):
        bgk = (mv or {}).get("bg", "arena")
        img = draw_bg(bgk, (PW / 2, PH / 2, PW * 0.9), blur=1.5)
        if (mv or {}).get("light") == "lamp":
            img *= np.array(S.LIGHT["lamp"]["tint"], np.float32)
        rgb, al = cutout("j_duck")
        sc = (mv or {}).get("scale", 1.0) * (0.25 + 0.75 * ease_out(lt / 0.35)) * 0.95
        rot = 6 * math.sin(lt * 7)
        M = cv2.getRotationMatrix2D((512, 512), rot, sc * H / 1024)
        M[0, 2] += W / 2 - 512; M[1, 2] += H / 2 - 512 + 40 * math.sin(lt * 5)
        al_scr = cv2.warpAffine(al, M.astype(np.float32), (W, H))
        glow_layer(img, al_scr, (1.0, 0.9, 0.4), 1.3)
        blit(img, rgb, al, M.astype(np.float32))
        return img
    if key in S.LEDGER:
        return ledger(S.LEDGER[key], lt, dur)
    pk = src or "ins_letter"
    if mv and mv.get("kind") == "insert" and not mv.get("img"):
        pk = mv["bg"]
    s = 1.0 + 0.08 * u
    cam = (PW / 2 + 40 * u, PH / 2, PW * 0.95 / s)
    img = draw_bg(pk, cam, blur=0.0)
    if mv and mv.get("light"):
        img *= np.array(S.LIGHT[mv["light"]]["tint"], np.float32)
    if mv and mv.get("beads"):
        beads(img, lt, W / 2, H * 0.5)
    if mv and mv.get("lanterns_fall"):
        V.lanterns_fall(img, t, n=24)
    return img


@lru_cache(maxsize=4)
def ledger_base(mode):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (W, H), (32, 22, 12))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 360, 40, 1560, 1040
    d.rectangle((x0, y0, x1, y1), fill=(226, 196, 120))
    r = np.random.default_rng(2)
    arr = np.asarray(im).astype(np.float32)
    nz = cv2.resize(r.random((40, 70)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    arr[y0:y1, x0:x1] *= (0.88 + 0.12 * nz[y0:y1, x0:x1])[..., None]
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    ink, red = (40, 26, 14), (170, 28, 22)
    d.text((x0 + 60, y0 + 40), "THE MOON ACCOUNT", font=R.font("title", 64), fill=ink)
    d.text((x0 + 60, y0 + 130), "MOONWELL", font=R.font("serif", 50, "Bold"), fill=ink)
    d.text((x1 - 420, y0 + 120), "DEFICIT", font=R.font("title", 72), fill=red)
    for yy in range(y0 + 220, y1 - 40, 78):
        d.line((x0 + 40, yy, x1 - 40, yy), fill=(150, 120, 70), width=2)
    d.line((x0 + 610, y0 + 220, x0 + 610, y1 - 40), fill=(150, 120, 70), width=2)
    rows = [("Hu Lan", "saved", "1 yr 32 days", "withdrawn"), ("Lu Jun", "saved", "Lamp Hall", "withdrawn"),
            ("Lamp Hall", "31 lives", "—", "withdrawn"), ("Tao Mei-Lin", "returned", "14 years", "withdrawn"),
            ("", "", "", ""), ("Ah-Mei", "COLLECTION", "61 years", "Debtor: Bai Ren")]
    f = R.font("brush", 46)
    for i, (a, b, c, e) in enumerate(rows):
        yy = y0 + 236 + i * 78
        col = red if a == "Ah-Mei" else ink
        d.text((x0 + 70, yy), a, font=f, fill=col)
        d.text((x0 + 360, yy + (6 if a == "Ah-Mei" else 0)), b, font=R.font("brush", 36) if a == "Ah-Mei" else f, fill=col)
        d.text((x0 + 640, yy), c, font=f, fill=col)
        d.text((x1 - 300 if a != "Ah-Mei" else x1 - 330, yy), e, font=R.font("brush", 38), fill=col)
    d.text((x0 + 70, y0 + 700), "Deficit to be settled by collection.", font=R.font("brush", 42), fill=red)
    return np.asarray(im).astype(np.float32) / 255.0


def ledger(mode, lt, dur):
    base = ledger_base(0)
    u = lt / max(dur, 0.1)
    if mode == "page":
        cam = (W / 2, H / 2, W * (1.0 - 0.06 * u))
    elif mode == "rows":
        cam = (W / 2 - 60, H * 0.45 + 60 * u, W * 0.7)
    else:
        cam = (W * 0.62, H * 0.66, W * (0.5 - 0.08 * ease(u)))
    k = W / cam[2]
    M = np.float32([[k, 0, -(cam[0] - cam[2] / 2) * k], [0, k, -(cam[1] - cam[2] * H / W / 2) * k]])
    img = cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    img *= 0.9 + 0.1 * math.sin(lt * 3.1)  # lamp flicker
    if mode == "debtor":
        c = (int(W * 0.62 * 0 + W / 2), int(H / 2))
        pr = ease(lt / 1.2)
        cv2.ellipse(img, (int(W * 0.5), int(H * 0.52)), (int(W * 0.42), int(H * 0.16)), -3, -90, -90 + 360 * pr, (0.7, 0.1, 0.08), 6,
                    cv2.LINE_AA)
    return img


# ───────────────────────── frame + shots ─────────────────────────
def plan(tl):
    lines = tl["lines"]
    segs = []
    for i, ln in enumerate(lines):
        t0 = ln["start"] - (0.12 if ln["speaker"] != "none" else 0)
        segs.append({"v": ln["v"], "scene": ln["scene"], "line": ln, "lines": [ln], "cam": ln.get("cam"), "t0": t0, "idx": i})
    segs[0]["t0"] = 0.0
    for a, b in zip(segs, segs[1:]):
        a["t1"] = b["t0"]
    segs[-1]["t1"] = tl["total"]
    # a line's overlays (windows, lamps) must stay visible after it ends: attach previous lines of the same view
    for i, s in enumerate(segs):
        s["olines"] = [l for l in lines[max(0, i - 3):i + 1] if l["scene"] == s["scene"]]
    return segs


def render_frame(seg, t, subs, total):
    v = seg["v"]
    ln = seg["line"]
    lt = t - ln["start"]
    fx = set(ln.get("fx", []))
    if v in R.VIEWS:
        img = R.prog_frame(R.VIEWS[v], t - seg["t0"], seg["t1"] - seg["t0"], t)
    elif v in S.STAGE:
        img = render_stage(v, S.STAGE[v], seg, t, total)
    elif v in S.MOVE and S.MOVE[v]["kind"] in ("pose", "dash", "clash", "hit"):
        img = render_move(v, S.MOVE[v], seg, t)
    else:
        img = render_insert(v, S.MOVE.get(v), seg, t)
    pfx = {"mist" if f in ("clouds",) else "embers" if f in ("lanterns",) else f for f in fx}
    pfx -= {"afterimage", "speedlines", "smear", "impact", "sparks", "slowmo", "splash", "beads", "lamps_dim", "banners",
            "jade_rain", "crimson", "blood_drop", "glint", "coins"}
    if "lanterns" in fx and EP >= 7:
        V.lantern_bokeh(img, t)
    if "coins" in fx and not (S.MOVE.get(v) or {}).get("coins_storm"):
        V.coin_storm(img, t, 0.5)
    img = R.post(img, pfx, t, lt, ln["dur"], t - seg["t0"])
    if "jade_rain" in fx:
        sparks(img, lt % 0.7, W * 0.4, H * 0.45, (0.4, 1.0, 0.6), 40, seed=7)
    if "crimson" in fx:
        slash_line(img, lt, (1.0, 0.3, 0.2))
    if "glint" in fx and lt < 0.4:
        c = (int(W * 0.55), int(H * 0.45)); k = 1 - lt / 0.4
        cv2.line(img, (c[0] - int(200 * k), c[1]), (c[0] + int(200 * k), c[1]), (1, 1, 1), 3, cv2.LINE_AA)
        cv2.line(img, (c[0], c[1] - int(120 * k)), (c[0], c[1] + int(120 * k)), (1, 1, 1), 3, cv2.LINE_AA)
    if "splash" in fx and lt < 0.8:
        r = np.random.default_rng(5)
        for i in range(60):
            ang = r.uniform(-np.pi, 0); vv = r.uniform(300, 1300)
            x = W / 2 + math.cos(ang) * vv * lt; y = H * 0.6 + math.sin(ang) * vv * lt + 1500 * lt * lt
            cv2.circle(img, (int(x), int(y)), int(r.uniform(3, 10)), (0.7, 0.8, 0.95), -1, cv2.LINE_AA)
    if "blood_drop" in fx and lt < 1.2:
        cv2.circle(img, (int(W * 0.47), int(H * 0.55 + 300 * lt * lt)), 7, (0.55, 0.05, 0.05), -1, cv2.LINE_AA)
    img = R.finish(img, t)
    for l in seg["olines"]:
        a0 = l["chime_at"] if l.get("chime_at") is not None else l["start"]
        if l.get("win"):
            a1 = max(l["end"] + 0.45, a0 + 2.4)
            if a0 <= t < a1:
                R.draw_window(img, l["win"], t - a0, a1 - t, t)
        if l.get("lamp"):
            a1 = max(l["end"] + 0.3, a0 + 2.6)
            if a0 <= t < a1:
                R.draw_lamp(img, l["lamp"], t - a0, a1 - t, t)
        if l.get("overlay"):
            a1 = l["end"] + 0.2
            if a0 <= t < a1:
                R.draw_overlay(img, l["overlay"], t - a0, t)
    R.draw_subs(img, subs, t)
    return np.clip(img, 0, 1)


def render_scene(args):
    sid, segs, subs, t0, t1, total = args
    path = VID / f"{sid}.mp4"
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))

    def gen():
        for fi in range(n0, n1):
            t = fi / FPS
            seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
            yield render_frame(seg, t, subs, total)
    R.encode_segment(path.with_suffix(".part.mp4"), gen(), n1 - n0)
    os.replace(path.with_suffix(".part.mp4"), path)
    print(f"  {sid} {t1 - t0:6.1f}s", flush=True)
    return path


def main():
    tl = json.loads((EPB / "audio" / "timeline.json").read_text())
    segs = plan(tl)
    subs = R.subs_for(tl)
    R.write_srt(subs, OUT / f"episode{EP}_en.srt")
    total = tl["total"]
    if "--still" in sys.argv:
        for tt in sys.argv[sys.argv.index("--still") + 1:]:
            t = float(tt)
            seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
            img = render_frame(seg, t, subs, total)
            cv2.imwrite(str(EPB / f"still_{t:07.2f}.jpg"), cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
            print(t, seg["v"], seg["cam"])
        return
    if "--thumbs" in sys.argv:   # clean frames (no subs / windows) for thumbs.py
        for name, v, frac in getattr(S, "THUMBS", (("A", "xn_close", 0.5), ("B", "f3_catch_hold", 0.6), ("C", "sk_gushan_ink", 0.5))):
            seg = next(s for s in segs if s["v"] == v)
            seg = dict(seg, olines=[])
            t = seg["t0"] + (seg["t1"] - seg["t0"]) * frac
            img = render_frame(seg, t, [], total)
            cv2.imwrite(str(EPB / f"thumb_src_{name}.jpg"), cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR),
                        [cv2.IMWRITE_JPEG_QUALITY, 95])
            print("thumb src", name, v)
        return
    if "--clip" in sys.argv:
        a, b = float(sys.argv[sys.argv.index("--clip") + 1]), float(sys.argv[sys.argv.index("--clip") + 2])
        render_scene(("clip", [s for s in segs if s["t1"] > a and s["t0"] < b], subs, a, b, total))
        return
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    jobs = []
    for sc in tl["scenes"]:
        if only and sc["scene"] not in only:
            continue
        if "--resume" in sys.argv and (VID / f"{sc['scene']}.mp4").exists():
            continue
        ss = [s for s in segs if s["t1"] > sc["start"] and s["t0"] < sc["end"]]
        jobs.append((sc["scene"], ss, subs, sc["start"], sc["end"], total))
    workers = int(os.environ.get("RENDER_WORKERS", "3"))
    with Pool(workers) as p:
        list(p.imap_unordered(render_scene, sorted(jobs, key=lambda j: -(j[4] - j[3]))))
    if not only or "--mux" in sys.argv:
        R.mux(tl)


if __name__ == "__main__":
    main()
