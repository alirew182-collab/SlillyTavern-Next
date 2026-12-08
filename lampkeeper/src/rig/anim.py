"""Cut-out puppet animation (no generative video): a fixed drawing per character/pose, deformed every frame by a
skeleton (linear-blend skinning of a dense warp field) + replacement drawings for eyes and mouth.

Motion channels per frame (all deterministic, from the timeline):
  breath   – chest/shoulders rise, torso stretch (sine, ~0.25 Hz)
  head     – rotation (deg) + nod/offset around the neck pivot
  sway     – whole-body weight shift around the feet / hips
  wind     – secondary motion of hair, sleeves, hems (weighted by distance from the skeleton, phase by height)
  arm      – optional shoulder rotation of either arm (small gestures)
  eyes     – open / half / closed (blinks are timed like hand-drawn anime: 1-2-1 frames on twos)
  mouth    – closed / mid / open from the voice envelope (lip flap on twos, like TV anime)
"""
import json
import math
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PUP = ROOT / "build" / "puppets"


def _feather(m, s):
    return cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), s)


def _seg_dist(px, py, a, b):
    ax, ay = a; bx, by = b
    vx, vy = bx - ax, by - ay
    L = vx * vx + vy * vy + 1e-6
    t = np.clip(((px - ax) * vx + (py - ay) * vy) / L, 0, 1)
    return np.hypot(px - (ax + t * vx), py - (ay + t * vy))


class Puppet:
    def __init__(self, name, scale=1.0, flip=False):
        d = PUP / name
        self.name, self.dir = name, d
        rig = json.loads((d / "rig.json").read_text())
        rd = lambda f: cv2.cvtColor(cv2.imread(str(d / f)), cv2.COLOR_BGR2RGB)
        self.layers = {"base": rd("base.png")}
        for p in rig["parts"]:
            if (d / f"{p}.png").exists():
                self.layers[p] = rd(f"{p}.png")
        a = cv2.imread(str(d / "alpha.png"), 0).astype(np.float32) / 255.0
        if not name.endswith("_talk"):   # full-body drawings: drop pale painted swirls, soften canvas-edge cuts
            from rig.whitekey import refine
            a = refine(self.layers["base"], a)
        kp = np.array(rig["kp"], np.float32)
        self.score = np.array(rig["score"], np.float32)
        me = cv2.imread(str(d / "mask_eyes.png"), 0)
        mm = cv2.imread(str(d / "mask_mouth.png"), 0)
        H, W = a.shape
        # crop to the character with a margin (keeps warps cheap)
        ys, xs = np.where(a > 0.02)
        m = int(0.06 * max(H, W))
        x0, y0 = max(0, xs.min() - m), max(0, ys.min() - m)
        x1, y1 = min(W, xs.max() + m), min(H, ys.max() + m)
        crop = lambda im: im[y0:y1, x0:x1]
        self.layers = {k: crop(v) for k, v in self.layers.items()}
        a, me, mm = crop(a), crop(me), crop(mm)
        kp = kp - [x0, y0]
        if flip:
            self.layers = {k: v[:, ::-1].copy() for k, v in self.layers.items()}
            a, me, mm = a[:, ::-1].copy(), me[:, ::-1].copy(), mm[:, ::-1].copy()
            kp[:, 0] = a.shape[1] - 1 - kp[:, 0]
            sw = [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12), (13, 14), (15, 16)]
            for i, j in sw:
                kp[[i, j]] = kp[[j, i]]
        if scale != 1.0:
            sz = (int(a.shape[1] * scale), int(a.shape[0] * scale))
            self.layers = {k: cv2.resize(v, sz, interpolation=cv2.INTER_AREA) for k, v in self.layers.items()}
            a = cv2.resize(a, sz, interpolation=cv2.INTER_AREA)
            me = cv2.resize(me, sz); mm = cv2.resize(mm, sz)
            kp = kp * scale
        self.alpha, self.kp = a, kp
        h, w = a.shape
        self.h, self.w = h, w
        unit = max(8.0, float(np.linalg.norm(kp[5] - kp[6])))  # shoulder width
        self.unit = unit
        self.m_eyes = _feather(me, max(1.5, unit * 0.02))[..., None]
        self.m_mouth = _feather(mm, max(1.5, unit * 0.02))[..., None]
        self._fields()
        self._cache = {}

    # ── skinning weights (computed once, at a quarter resolution) ──
    def _fields(self):
        k, u = self.kp, self.unit
        s = 4
        gh, gw = self.h // s + 2, self.w // s + 2
        yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32) * s
        self.grid = (xx, yy, s)
        neck = (k[5] + k[6]) / 2
        chin = k[23 + 8] if self.score[23 + 8] > 0.3 else (k[0] + [0, u * 0.35])
        hip = (k[11] + k[12]) / 2 if self.score[11:13].min() > 0.3 else neck + [0, u * 1.8]
        self.neck, self.hip = neck, hip
        self.pivot = neck * 0.55 + chin * 0.45
        # head weight: above the neck line, near the face, smooth falloff
        face_c = k[0]
        dy = (self.pivot[1] - yy) / (u * 0.18)
        wh = 1 / (1 + np.exp(-dy))
        near = np.exp(-(np.hypot(xx - face_c[0], yy - face_c[1]) / (u * 1.25)) ** 4)
        self.w_head = (wh * near).astype(np.float32)
        # torso weight for breathing (between hips and neck)
        t = np.clip((hip[1] - yy) / max(1.0, hip[1] - neck[1]), 0, 1.25)
        self.w_breath = (t * (1 - self.w_head)).astype(np.float32)
        # arms: distance to upper arm + forearm
        self.w_arm = []
        for sh, el, wr in ((5, 7, 9), (6, 8, 10)):
            if self.score[[sh, el, wr]].min() < 0.25:
                self.w_arm.append(None); continue
            d = np.minimum(_seg_dist(xx, yy, k[sh], k[el]), _seg_dist(xx, yy, k[el], k[wr]))
            ds = _seg_dist(xx, yy, neck, hip)
            w = np.clip((ds - d) / (u * 0.25) + 0.5, 0, 1) * np.clip(np.hypot(xx - k[sh][0], yy - k[sh][1]) / (u * 0.25), 0, 1)
            self.w_arm.append(w.astype(np.float32))
        # secondary motion: far from the skeleton = loose hair / sleeves / hems
        sk = np.zeros((gh, gw), np.uint8)
        bones = [(0, None), (5, 6), (5, 7), (7, 9), (6, 8), (8, 10), (11, 12), (11, 13), (12, 14), (13, 15), (14, 16)]
        P = lambda i: (int(k[i][0] / s), int(k[i][1] / s))
        cv2.line(sk, P(0), (int(neck[0] / s), int(neck[1] / s)), 255, max(1, int(u * 0.22 / s)))
        cv2.line(sk, (int(neck[0] / s), int(neck[1] / s)), (int(hip[0] / s), int(hip[1] / s)), 255, max(1, int(u * 0.3 / s)))
        for i, j in bones[1:]:
            if self.score[i] > 0.3 and self.score[j] > 0.3:
                cv2.line(sk, P(i), P(j), 255, max(1, int(u * 0.12 / s)))
        cv2.circle(sk, P(0), max(1, int(u * 0.3 / s)), 255, -1)
        dist = cv2.distanceTransform(255 - sk, cv2.DIST_L2, 5) * s
        self.w_loose = np.clip((dist - u * 0.12) / (u * 0.9), 0, 1).astype(np.float32) ** 1.4
        self.feet_y = float(max(k[15][1], k[16][1])) if self.score[15:17].min() > 0.3 else float(self.h)

    def pose(self, t, st):
        """Displacement field (dx, dy) on the coarse grid for channel state st."""
        xx, yy, s = self.grid
        u = self.unit
        dx = np.zeros_like(xx); dy = np.zeros_like(xx)
        # breath
        br = st.get("breath", 1.0) * math.sin(2 * math.pi * 0.27 * t + st.get("phase", 0))
        dy -= self.w_breath * br * u * 0.022
        # head rotate / nod
        ang = math.radians(st.get("head", 0.0)); nod = st.get("nod", 0.0) * u * 0.05
        if ang or nod:
            px, py = self.pivot
            rx = (xx - px) * math.cos(ang) - (yy - py) * math.sin(ang) + px
            ry = (xx - px) * math.sin(ang) + (yy - py) * math.cos(ang) + py
            dx += self.w_head * (rx - xx)
            dy += self.w_head * (ry - yy + nod)
        # arms (rotation about the shoulder)
        for side, w in enumerate(self.w_arm):
            a = st.get(("armL", "armR")[side], 0.0)
            if w is None or not a:
                continue
            sx, sy = self.kp[5 + side]
            a = math.radians(a)
            rx = (xx - sx) * math.cos(a) - (yy - sy) * math.sin(a) + sx
            ry = (xx - sx) * math.sin(a) + (yy - sy) * math.cos(a) + sy
            dx += w * (rx - xx); dy += w * (ry - yy)
        # body sway around the feet
        sw = math.radians(st.get("sway", 0.0))
        if sw:
            fy = self.feet_y; cx = self.hip[0]
            lever = np.clip((fy - yy) / max(1.0, fy - self.kp[0][1]), 0, 1)
            dx += lever * (fy - yy) * math.sin(sw) * 0.6
        # wind / secondary motion (lags the head)
        wd = st.get("wind", 0.6)
        if wd:
            ph = yy / (u * 0.9)
            g = math.sin(2 * math.pi * 0.6 * t)
            dx += self.w_loose * wd * u * 0.035 * (np.sin(2 * math.pi * 0.55 * t - ph) + 0.4 * np.sin(2 * math.pi * 1.3 * t - 1.7 * ph))
            dy += self.w_loose * wd * u * 0.012 * np.cos(2 * math.pi * 0.7 * t - ph) * g
            if ang:
                dx += self.w_loose * self.w_head.mean() * 0
        return dx, dy

    def draw(self, t, st):
        """Return (rgb float32 HxWx3, alpha HxW) for time t."""
        img = self.layers["base"].astype(np.float32) * (1 / 255.0)
        e = st.get("eyes", "open"); m = st.get("mouth", "closed")
        if e != "open" and f"eyes_{e}" in self.layers:
            img = img * (1 - self.m_eyes) + self.layers[f"eyes_{e}"] * (self.m_eyes / 255.0)
        if m != "closed" and f"mouth_{m}" in self.layers:
            img = img * (1 - self.m_mouth) + self.layers[f"mouth_{m}"] * (self.m_mouth / 255.0)
        dx, dy = self.pose(t, st)
        s = self.grid[2]
        DX = cv2.resize(dx, (self.w + 2 * s, self.h + 2 * s), interpolation=cv2.INTER_CUBIC)[:self.h, :self.w]
        DY = cv2.resize(dy, (self.w + 2 * s, self.h + 2 * s), interpolation=cv2.INTER_CUBIC)[:self.h, :self.w]
        if not hasattr(self, "_g"):
            self._g = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
        gy, gx = self._g
        mx, my = gx - DX, gy - DY
        rgb = cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        al = cv2.remap(self.alpha, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        return rgb, al


# ── timing helpers (anime-style "on twos") ──
def blink_track(dur, fps=24, seed=0, every=(2.2, 5.0)):
    rng = np.random.default_rng(seed)
    n = int(dur * fps) + 1
    out = ["open"] * n
    t = rng.uniform(0.4, 1.5)
    while t < dur:
        f = int(t * fps)
        for i, s in enumerate(["half", "half", "closed", "closed", "closed", "half", "half"]):
            if f + i < n:
                out[f + i] = s
        if rng.random() < 0.15:  # double blink
            t += 0.45
        else:
            t += rng.uniform(*every)
    return out


def lip_track(wav, sr, dur, fps=24, start=0.0):
    """closed / mid / open per frame from the voice envelope, held on twos."""
    n = int(dur * fps) + 1
    out = ["closed"] * n
    if wav is None or len(wav) == 0:
        return out
    hop = sr // 12
    env = np.array([np.sqrt(np.mean(wav[i:i + hop] ** 2)) for i in range(0, len(wav), hop)])
    if env.max() <= 0:
        return out
    env = env / (np.percentile(env, 95) + 1e-6)
    prev = "closed"
    for j, v in enumerate(env):
        s = "open" if v > 0.62 else "mid" if v > 0.22 else "closed"
        if s == prev == "open" and j % 3 == 2:
            s = "mid"  # flap, don't hold a gaping mouth
        prev = s
        f0 = int((start + j / 12) * fps)
        for f in (f0, f0 + 1):
            if 0 <= f < n:
                out[f] = s
    return out
