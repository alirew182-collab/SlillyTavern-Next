"""Frame effects: grain, vignette, speed lines, impact frames, shake, chromatic aberration,
flash, onomatopoeia, particles, page-turn and whip-pan transitions."""
import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from common import CYAN, FIRE, GOLD, INK, font


@lru_cache(maxsize=4)
def grain_frames(w, h, n=8, amount=0.03):
    rng = np.random.default_rng(2)
    out = []
    for _ in range(n):
        g = rng.normal(0, 255 * amount, (h // 2, w // 2)).astype(np.float32)
        g = np.kron(g, np.ones((2, 2), np.float32))[:h, :w]
        out.append(g[..., None])
    return out


@lru_cache(maxsize=4)
def vignette(w, h, strength=0.42):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = ((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.62)) ** 2
    return np.clip(1 - strength * v, 0.35, 1)[..., None].astype(np.float32)


def post(img, n, chroma=0, invert=False, flash=0.0, tint=None):
    """Grain 3%, vignette, optional chromatic aberration / impact inversion / flash / tint."""
    a = np.asarray(img.convert("RGB"), np.float32)
    h, w = a.shape[:2]
    if tint is not None:
        col, k = tint
        a = a * (1 - k) + np.array(col, np.float32) * k * (a.mean(2, keepdims=True) / 128)
    if chroma:
        a[..., 0] = np.roll(a[..., 0], chroma, axis=1)
        a[..., 2] = np.roll(a[..., 2], -chroma, axis=1)
    if invert:   # manhwa impact frame: high-contrast inverted black & white
        lum = a.mean(2, keepdims=True)
        a = np.repeat(np.where(lum > 70, 0.0, 255.0), 3, axis=2)
    if not invert:
        a = anime_grade(a)
    a = a * vignette(w, h)
    if flash > 0:
        a = a + (255 - a) * flash
    a = a + grain_frames(w, h)[n % 8]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


@lru_cache(maxsize=8)
def speed_lines(w, h, seed=0, color=(255, 255, 255)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    cx, cy = w / 2, h / 2
    R = math.hypot(w, h)
    for _ in range(170):
        a = rng.uniform(0, 2 * math.pi)
        r0 = rng.uniform(0.32, 0.55) * min(w, h)
        wd = rng.uniform(2, 9)
        p0 = (cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        a1, a2 = a - wd / R, a + wd / R
        d.polygon([p0, (cx + math.cos(a1) * R, cy + math.sin(a1) * R),
                   (cx + math.cos(a2) * R, cy + math.sin(a2) * R)], fill=color + (int(rng.uniform(120, 230)),))
    return im


def shake_offset(t, events):
    """events: list of (time, amplitude_px, decay_s)."""
    dx = dy = 0.0
    for t0, amp, dec in events:
        k = t - t0
        if 0 <= k < dec * 3:
            a = amp * math.exp(-k / dec)
            dx += a * math.sin(k * 61.0 + t0)
            dy += a * math.cos(k * 47.0 + t0 * 2)
    return dx, dy


ONO = {"crash": "CRASH!", "impact_big": "BOOM!", "blade_ring": "CLANG!", "magic_flare": "FWOOSH!",
       "whoosh_fire": "FWOOM!", "door_slam": "SLAM!", "glass": "CRACK!", "blade_swing": "SHING!"}


def onomatopoeia(img, word, age, pos, scale=1.0, color=(255, 214, 80)):
    if age < 0 or age > 1.0:
        return
    pop = 1.35 - 0.35 * min(1, age / 0.12)
    alpha = 1.0 if age < 0.75 else max(0, 1 - (age - 0.75) / 0.25)
    f = font("bangers", int(190 * scale * pop))
    tmp = Image.new("RGBA", (int(1300 * scale), int(420 * scale)), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((tmp.width / 2, tmp.height / 2), word, font=f, fill=color + (int(255 * alpha),),
           stroke_width=int(12 * scale), stroke_fill=INK + (int(255 * alpha),), anchor="mm")
    tmp = tmp.rotate(-12, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(tmp, (int(pos[0] - tmp.width / 2), int(pos[1] - tmp.height / 2)))


# ---------------------------------------------------------------------------
# particles
# ---------------------------------------------------------------------------
@lru_cache(maxsize=8)
def _particle_seeds(kind, n=70):
    rng = np.random.default_rng(hash(kind) % 1000)
    return rng.uniform(0, 1, (n, 5))


def particles(img, kind, t, depth=1.0):
    if kind is None:
        return
    w, h = img.size
    d = ImageDraw.Draw(img)
    seeds = _particle_seeds(kind)
    for x0, y0, sp, sz, ph in seeds:
        if kind == "embers":
            y = (y0 - t * (0.08 + 0.12 * sp)) % 1.0
            x = (x0 + 0.03 * math.sin(t * 1.3 + ph * 6)) % 1.0
            r = 2 + sz * 4
            c = (255, int(120 + 100 * sp), 60, int(160 + 90 * math.sin(t * 5 + ph * 9) ** 2))
        elif kind == "ash":
            y = (y0 + t * (0.02 + 0.03 * sp)) % 1.0
            x = (x0 + 0.04 * math.sin(t * 0.7 + ph * 6)) % 1.0
            r = 2 + sz * 3
            c = (170, 160, 160, 140)
        elif kind == "snow":
            y = (y0 + t * (0.04 + 0.05 * sp)) % 1.0
            x = (x0 + 0.03 * math.sin(t + ph * 6)) % 1.0
            r = 2 + sz * 4
            c = (235, 240, 255, 200)
        elif kind == "fireflies":
            y = (y0 + 0.03 * math.sin(t * 0.5 + ph * 5)) % 1.0
            x = (x0 + 0.03 * math.cos(t * 0.4 + ph * 7)) % 1.0
            r = 2 + sz * 3
            c = (200, 255, 160, int(120 + 120 * math.sin(t * 2 + ph * 9) ** 2))
        else:  # dust motes in light
            y = (y0 - t * 0.006 * (1 + sp)) % 1.0
            x = (x0 + 0.01 * math.sin(t * 0.3 + ph * 6)) % 1.0
            r = 1.2 + sz * 2.2
            c = (255, 240, 210, int(60 + 80 * sz))
        X, Y = x * w, y * h
        d.ellipse([X - r * depth, Y - r * depth, X + r * depth, Y + r * depth], fill=c)


# ---------------------------------------------------------------------------
# transitions
# ---------------------------------------------------------------------------
def page_turn(prev, nxt, p):
    """Book page turning right->left: the old frame peels away revealing the new one."""
    w, h = prev.size
    p = max(0.0, min(1.0, p))
    edge = int(w * (1 - p))
    out = nxt.copy()
    if edge > 0:
        out.paste(prev.crop((0, 0, edge, h)), (0, 0))
        # curled back of the page
        curl = int(min(edge, w * 0.18 * math.sin(math.pi * p) + 6))
        if curl > 4:
            back = Image.new("RGB", (curl, h), (232, 222, 196))
            g = np.linspace(0.65, 1.0, curl)[None, :, None]
            back = Image.fromarray((np.asarray(back, np.float32) * g).astype(np.uint8))
            out.paste(back, (max(0, edge - curl), 0))
            sh = Image.new("RGBA", (60, h), (0, 0, 0, 0))
            sa = np.zeros((h, 60, 4), np.uint8)
            sa[..., 3] = np.linspace(140, 0, 60)[None, :].astype(np.uint8)
            out.paste(Image.fromarray(sa, "RGBA"), (edge, 0), Image.fromarray(sa, "RGBA"))
    return out


def whip_blur(img, strength):
    """Horizontal motion blur for whip-pans (strength 0..1)."""
    if strength <= 0:
        return img
    a = np.asarray(img, np.float32)
    k = int(6 + 40 * strength)
    acc = np.zeros_like(a)
    steps = 8
    for i in range(steps):
        acc += np.roll(a, int((i - steps / 2) * k / steps * 2), axis=1)
    return Image.fromarray((acc / steps).astype(np.uint8))


def fade(img, k):
    a = np.asarray(img, np.float32) * max(0.0, min(1.0, k))
    return Image.fromarray(a.astype(np.uint8))


# ===========================================================================
# ANIME FX (episode 13+): manpu symbols, bloom and an anime colour grade.
# ===========================================================================
MANPU = {"nervous": "sweat", "deadpan": "sweat", "confused": "sweat", "weak": "sweat",
         "angry": "vein", "shout": "vein", "urgent": "vein",
         "smile": "sparkle", "awe": "sparkle", "smirk": "sparkle",
         "sad": "gloom", "shock": "emanata", "panic": "emanata", "surprised": "emanata"}


def _star(d, x, y, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.28
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col)


def manpu(layer, word, X, top, size, t):
    kind = MANPU.get(word)
    if not kind:
        return
    s = size / 900
    d = ImageDraw.Draw(layer)
    if kind == "sweat":
        x, y = X + 225 * s, top + (300 + 10 * math.sin(t * 3)) * s
        r = 20 * s
        d.polygon([(x, y - r * 2.4), (x - r, y), (x + r, y)], fill=(150, 210, 255, 235))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 210, 255, 235), outline=(40, 70, 120, 255), width=max(1, int(3 * s)))
        d.ellipse([x - r * 0.4, y - r * 0.5, x - r * 0.05, y - r * 0.1], fill=(255, 255, 255, 255))
    elif kind == "vein":
        x, y = X + 205 * s, top + 165 * s
        k = 1 + 0.12 * abs(math.sin(t * 9))
        r = 30 * s * k
        for a in (45, 135, 225, 315):
            ra = math.radians(a)
            cx, cy = x + r * 0.7 * math.cos(ra), y + r * 0.7 * math.sin(ra)
            d.arc([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], a + 90, a + 270,
                  fill=(235, 40, 50, 255), width=max(2, int(9 * s)))
    elif kind == "sparkle":
        for i, (dx, dy) in enumerate(((-250, 110), (240, 60), (270, 260))):
            ph = (t * 1.6 + i * 0.37) % 1
            r = (12 + 22 * math.sin(math.pi * ph)) * s
            _star(d, X + dx * s, top + dy * s, r, (255, 246, 200, 235))
    elif kind == "gloom":
        for i in range(7):
            x = X + (-110 + i * 36) * s
            y0, y1 = top + 210 * s, top + (300 + 26 * (i % 3)) * s
            d.line([(x, y0), (x, y1)], fill=(80, 60, 140, 170), width=max(2, int(6 * s)))
    elif kind == "emanata":
        p = min(1.0, (t * 4) % 1.0 + 0.4)
        for a in (-60, -90, -120):
            ra = math.radians(a)
            x0, y0 = X + 60 * s * math.cos(ra), top + 120 * s + 60 * s * math.sin(ra)
            L = (60 + 30 * p) * s
            d.line([(x0 + 60 * s * math.cos(ra), y0 + 60 * s * math.sin(ra)),
                    (x0 + (60 * s + L) * math.cos(ra), y0 + (60 * s + L) * math.sin(ra))],
                   fill=(255, 255, 255, 240), width=max(2, int(8 * s)))


def anime_grade(a):
    """float32 HxWx3 -> bloom on highlights, saturation lift, cool shadows / warm highlights."""
    import cv2
    h, w = a.shape[:2]
    small = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    lum = small.mean(2, keepdims=True)
    bright = small * np.clip((lum - 150) / 90, 0, 1)
    bloom = cv2.GaussianBlur(bright, (0, 0), 9)
    a = a + cv2.resize(bloom, (w, h), interpolation=cv2.INTER_LINEAR) * 0.55
    g = a.mean(2, keepdims=True)
    a = g + (a - g) * 1.14
    sh = np.clip(1 - g / 110, 0, 1)
    a = a + sh * np.array([-4, 0, 10], np.float32) + (1 - sh) * np.array([4, 2, -2], np.float32)
    return a
