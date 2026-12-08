"""Procedural fight VFX added for Episode 7 (coin chains, coin storms, falling lanterns, Folded Flame,
stroke nine hundred, the red account thread). All functions draw in place on a float32 RGB frame (0..1)."""
import math

import cv2
import numpy as np

GOLD = (1.0, 0.8, 0.32)
GOLD_D = (0.45, 0.3, 0.08)


def _add(img, over):
    np.add(img, over, out=img)


def coin(img, x, y, r, phase, bright=1.0, shade=None):
    """A square-holed gold coin seen at an angle (phase = spin)."""
    w = max(1, int(r * abs(math.cos(phase))))
    h = max(1, int(r))
    c = (int(x), int(y))
    tilt = math.degrees(phase * 0.3) % 360
    edge = GOLD_D if shade is None else shade
    cv2.ellipse(img, c, (w + 1, h + 1), tilt, 0, 360, edge, -1, cv2.LINE_AA)
    b = bright * (0.75 + 0.25 * math.sin(phase * 2.0))
    cv2.ellipse(img, c, (w, h), tilt, 0, 360, (GOLD[0] * b, GOLD[1] * b, GOLD[2] * b), -1, cv2.LINE_AA)
    if w > 3 and h > 3:
        hs = max(1, int(h * 0.28)); ws = max(1, int(w * 0.28))
        cv2.rectangle(img, (c[0] - ws, c[1] - hs), (c[0] + ws, c[1] + hs), edge, -1)
        cv2.ellipse(img, (c[0] - w // 3, c[1] - h // 3), (max(1, w // 4), max(1, h // 6)), tilt, 0, 360,
                    (1.0, 0.97, 0.85), -1, cv2.LINE_AA)


def _glow(img, mask, col, k=1.0, sigma=14):
    g = cv2.GaussianBlur(mask, (0, 0), sigma)
    _add(img, g[..., None] * np.array(col, np.float32) * k)


def chain(img, p0, p1, t, wave=1.0, coins=9, heat=0.0, seed=0, width=11):
    """A whipping coin chain from p0 to p1. heat 0..1 turns it orange-white (Folded Flame melt)."""
    x0, y0 = p0; x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0) + 1e-3
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = []
    for i in range(41):
        s = i / 40
        amp = wave * 60 * math.sin(math.pi * s) * math.sin(s * 9 - t * 14 + seed)
        sag = 40 * math.sin(math.pi * s)
        pts.append((x0 + (x1 - x0) * s + nx * amp, y0 + (y1 - y0) * s + ny * amp + sag))
    arr = np.array(pts, np.int32)
    hc = np.array(GOLD_D) * (1 - heat) + np.array((1.0, 0.55, 0.15)) * heat
    mask = np.zeros(img.shape[:2], np.float32)
    cv2.polylines(mask, [arr], False, 1.0, width + 6, cv2.LINE_AA)
    _glow(img, mask, (1.0, 0.7, 0.25) if heat < 0.5 else (1.0, 0.55, 0.2), 0.35 + 0.6 * heat, 10)
    cv2.polylines(img, [arr], False, tuple(float(v) for v in hc), width, cv2.LINE_AA)
    cv2.polylines(img, [arr], False, (1.0, 0.9, 0.55) if heat < 0.5 else (1.0, 0.95, 0.8), max(1, width // 3), cv2.LINE_AA)
    for k in range(coins):
        s = (k + 0.5) / coins
        i = int(s * 40)
        px, py = pts[i]
        coin(img, px, py, 18 + 4 * math.sin(k * 1.7), t * 9 + k * 1.3, 1.0 + heat * 0.4)
    if heat > 0.3:   # molten drips
        r = np.random.default_rng(seed + 7)
        for k in range(14):
            s = r.uniform(0.1, 0.9); i = int(s * 40)
            px, py = pts[i]
            dy = ((t * 1.6 + r.uniform(0, 1)) % 1.0) * 220
            cv2.circle(img, (int(px), int(py + dy)), int(3 + 4 * r.uniform()), (1.0, 0.75, 0.35), -1, cv2.LINE_AA)


def chain_loops(img, kp_screen, t, heat=0.0, to_edge=True, W=1920):
    """Chains wrapped around a bound figure: loops around the chest/arms + one leading off to the right."""
    k = kp_screen
    sh_c = (k[5] + k[6]) / 2
    hip_c = (k[11] + k[12]) / 2 if np.isfinite(k[11]).all() else sh_c + np.array([0, 300])
    width = max(60.0, float(np.linalg.norm(k[5] - k[6])) * 0.75)
    for j, f in enumerate((0.15, 0.4, 0.62)):
        c = sh_c * (1 - f) + hip_c * f
        ax = (int(width * (1.05 + 0.1 * j)), int(width * 0.22))
        hc = (1.0, 0.55 + 0.25 * (1 - heat), 0.18) if heat > 0 else GOLD_D
        cv2.ellipse(img, (int(c[0]), int(c[1])), ax, -6 + 5 * j, 0, 180, tuple(float(v) for v in hc), 8, cv2.LINE_AA)
        cv2.ellipse(img, (int(c[0]), int(c[1])), ax, -6 + 5 * j, 0, 180, (1.0, 0.9, 0.55), 2, cv2.LINE_AA)
        for q in range(5):
            ang = math.radians(20 + q * 35)
            coin(img, c[0] + ax[0] * math.cos(ang), c[1] + ax[1] * math.sin(ang), 11, t * 3 + q + j, 1.0 + heat * 0.5)
    if to_edge:
        chain(img, (sh_c[0] + width, sh_c[1] + 40), (W + 60, sh_c[1] - 120), t, wave=0.15, coins=7, heat=heat, seed=5)


def coin_storm(img, t, intensity=1.0, seed=3, dirn=-1):
    """A blizzard of gold coins with motion streaks (Ledger Art: Compound Interest)."""
    H, W = img.shape[:2]
    r = np.random.default_rng(seed)
    n = int(110 * intensity)
    over = np.zeros_like(img)
    for i in range(n):
        z = r.uniform(0.3, 1.0)
        sp = (900 + 1400 * z)
        x = (r.uniform(0, W * 1.4) + dirn * t * sp) % (W * 1.4) - W * 0.2
        y = (r.uniform(-0.2, 1.1) * H + t * 260 * z + 80 * math.sin(t * 3 + i)) % (H * 1.2) - H * 0.1
        rr = 6 + 16 * z
        L = 60 * z
        cv2.line(over, (int(x), int(y)), (int(x - dirn * L), int(y - L * 0.18)), (0.45 * z, 0.32 * z, 0.08 * z), max(1, int(rr * 0.6)), cv2.LINE_AA)
        coin(img, x, y, rr, t * 12 + i, 0.8 + 0.4 * z)
    _add(img, cv2.GaussianBlur(over, (0, 0), 4))


def coin_burst(img, age, cx, cy, seed=4, n=70):
    """Coins exploding outward from a hit (the Collector's mask / chains breaking)."""
    if age < 0 or age > 1.6:
        return
    r = np.random.default_rng(seed)
    for i in range(n):
        ang = r.uniform(-math.pi, 0.2); v = r.uniform(400, 1500)
        x = cx + math.cos(ang) * v * age
        y = cy + math.sin(ang) * v * age + 1500 * age * age
        if y > img.shape[0] + 30:
            continue
        coin(img, x, y, r.uniform(8, 18), age * 20 + i, 1.1)
    if age < 0.25:
        m = np.zeros(img.shape[:2], np.float32)
        cv2.circle(m, (int(cx), int(cy)), int(60 + 500 * age), 1.0, -1)
        _glow(img, m, GOLD, 0.6 * (1 - age / 0.25), 30)


def lantern(img, x, y, s, t, burn=0.0, seed=0):
    """One paper lantern (s = height in px); burn 0..1 adds flame, char and embers."""
    c = (int(x), int(y))
    sway = 8 * math.sin(t * 2 + seed)
    m = np.zeros(img.shape[:2], np.float32)
    cv2.ellipse(m, c, (int(s * 0.42), int(s * 0.5)), sway, 0, 360, 1.0, -1, cv2.LINE_AA)
    _glow(img, m, (1.0, 0.45, 0.12), 0.9, max(6, s * 0.35))
    body = (0.95, 0.25 + 0.2 * (1 - burn), 0.1)
    cv2.ellipse(img, c, (int(s * 0.42), int(s * 0.5)), sway, 0, 360, body, -1, cv2.LINE_AA)
    cv2.ellipse(img, c, (int(s * 0.32), int(s * 0.4)), sway, 0, 360, (1.0, 0.75, 0.35), -1, cv2.LINE_AA)
    for k in (-1, 0, 1):
        cv2.ellipse(img, c, (max(1, int(s * 0.14 * abs(k) + 1)), int(s * 0.5)), sway, 0, 360, (0.6, 0.12, 0.05), 1, cv2.LINE_AA)
    cv2.rectangle(img, (c[0] - int(s * 0.2), c[1] - int(s * 0.56)), (c[0] + int(s * 0.2), c[1] - int(s * 0.47)), (0.15, 0.08, 0.05), -1)
    cv2.rectangle(img, (c[0] - int(s * 0.2), c[1] + int(s * 0.47)), (c[0] + int(s * 0.2), c[1] + int(s * 0.56)), (0.15, 0.08, 0.05), -1)
    if burn > 0:
        fl = s * (0.18 + 0.2 * burn) * (0.75 + 0.25 * math.sin(t * 23 + seed))
        tip = (c[0] + int(0.12 * s * math.sin(t * 9 + seed)), c[1] - int(s * 0.45 + fl))
        bw = s * 0.13
        poly = np.array([(c[0] - int(bw), c[1] - int(s * 0.42)), (c[0] - int(bw * 0.6), c[1] - int(s * 0.42 + fl * 0.5)), tip,
                         (c[0] + int(bw * 0.6), c[1] - int(s * 0.42 + fl * 0.55)), (c[0] + int(bw), c[1] - int(s * 0.42))], np.int32)
        fm = np.zeros(img.shape[:2], np.float32)
        cv2.fillPoly(fm, [poly], 1.0, cv2.LINE_AA)
        _glow(img, fm, (1.0, 0.5, 0.1), 1.3, max(4, s * 0.2))
        cv2.fillPoly(img, [poly], (1.0, 0.78, 0.32), cv2.LINE_AA)
        cv2.ellipse(img, (c[0], c[1] - int(s * 0.32)), (int(s * 0.3 * burn), int(s * 0.12 * burn)), sway, 0, 360, (0.12, 0.05, 0.03), -1,
                    cv2.LINE_AA)


def lanterns_fall(img, t, seed=11, n=16, burning=0.75):
    """Paper lanterns coming down from the arena ropes, burning, at three depths."""
    H, W = img.shape[:2]
    r = np.random.default_rng(seed)
    items = []
    for i in range(n):
        z = r.uniform(0.25, 1.0)
        x0 = r.uniform(0.02, 0.98) * W
        speed = 90 + 260 * z
        y = (r.uniform(-1.2, 1.0) * H + t * speed) % (H * 1.5) - H * 0.3
        x = x0 + 50 * math.sin(t * 0.9 + i)
        items.append((z, x, y, i, r.uniform() < burning))
    for z, x, y, i, b in sorted(items):
        lantern(img, x, y, 30 + 120 * z, t, burn=0.4 + 0.6 * z if b else 0.0, seed=i)
        if b:   # trailing embers
            for k in range(5):
                ey = y - 40 - k * 30 * z - (t * 120 + k * 17) % 60
                ex = x + 14 * math.sin(t * 5 + k + i)
                cv2.circle(img, (int(ex), int(ey)), max(1, int(3 * z)), (1.0, 0.6, 0.2), -1, cv2.LINE_AA)


def lantern_bokeh(img, t, seed=21, n=10):
    """Soft out-of-focus sky lanterns drifting up in the foreground (for 'lanterns' fx)."""
    H, W = img.shape[:2]
    r = np.random.default_rng(seed)
    over = np.zeros_like(img)
    for i in range(n):
        x = (r.uniform(0, W) + 25 * math.sin(t * 0.5 + i)) % W
        y = (r.uniform(0, H) - t * r.uniform(15, 40)) % (H + 200) - 100
        s = r.uniform(18, 46)
        cv2.ellipse(over, (int(x), int(y)), (int(s * 0.8), int(s)), 0, 0, 360, (1.0, 0.5, 0.15), -1, cv2.LINE_AA)
    _add(img, cv2.GaussianBlur(over, (0, 0), 9) * 0.55)


def seed_flame(img, x, y, t, k=1.0):
    """Folded Flame: a tiny white-hot seed with a tight gold halo, flicker rays and a heat ring."""
    H, W = img.shape[:2]
    m = np.zeros((H, W), np.float32)
    rr = 9 + 3 * math.sin(t * 31)
    cv2.circle(m, (int(x), int(y)), int(rr * 3), 1.0, -1, cv2.LINE_AA)
    _glow(img, m, (1.0, 0.62, 0.22), 1.1 * k, 26)
    _glow(img, m, (1.0, 0.85, 0.5), 0.9 * k, 8)
    for i in range(10):
        ang = i * math.pi / 5 + t * 1.7
        L = (40 + 30 * math.sin(t * 13 + i * 2.1)) * k
        cv2.line(img, (int(x), int(y)), (int(x + math.cos(ang) * L), int(y + math.sin(ang) * L)), (1.0, 0.8, 0.45), 1, cv2.LINE_AA)
    ring = (t * 1.4) % 1.0
    cv2.circle(img, (int(x), int(y)), int(30 + 160 * ring), (0.9 * (1 - ring) * 0.5, 0.6 * (1 - ring) * 0.5, 0.2 * (1 - ring) * 0.5), 2,
               cv2.LINE_AA)
    cv2.circle(img, (int(x), int(y)), int(rr), (1.0, 1.0, 0.95), -1, cv2.LINE_AA)


def red_thread(img, p0, p1, t, cut_age=None, k=1.0):
    """The account: a thin glowing red thread from the debtor (p0) to the source (p1); beads of light flow p1→p0.
    cut_age ≥ 0 splits it in the middle and the halves recoil."""
    H, W = img.shape[:2]
    x0, y0 = p0; x1, y1 = p1
    pts = []
    for i in range(61):
        s = i / 60
        sag = -90 * math.sin(math.pi * s)
        wob = 6 * math.sin(s * 20 + t * 4)
        pts.append((x0 + (x1 - x0) * s + wob, y0 + (y1 - y0) * s + sag))
    segs = [pts]
    if cut_age is not None and cut_age >= 0:
        rec = min(1.0, cut_age / 0.6)
        a = [(px + (pts[30][0] - px) * 0 - 0, py) for px, py in pts[:30]]
        b = pts[31:]
        a = [(px, py + rec * 200 * (i / 30) ** 2) for i, (px, py) in enumerate(a)]
        b = [(px, py + rec * 200 * (1 - i / len(b)) ** 2) for i, (px, py) in enumerate(b)]
        segs = [a, b]
        k *= max(0.0, 1 - cut_age / 1.4)
    m = np.zeros((H, W), np.float32)
    for sg in segs:
        cv2.polylines(m, [np.array(sg, np.int32)], False, 1.0, 3, cv2.LINE_AA)
    _glow(img, m, (1.0, 0.1, 0.12), 1.2 * k, 9)
    for sg in segs:
        cv2.polylines(img, [np.array(sg, np.int32)], False, (1.0 * k + 0.0, 0.35 * k, 0.35 * k), 2, cv2.LINE_AA)
    if cut_age is None:
        for j in range(6):
            s = 1 - ((t * 0.5 + j / 6) % 1.0)
            px, py = pts[int(s * 60)]
            cv2.circle(img, (int(px), int(py)), 5, (1.0, 0.75, 0.7), -1, cv2.LINE_AA)


def stroke900(img, u, lt):
    """Stroke nine hundred: time stops (grey-blue), one perfectly straight white cut crosses the frame,
    the image splits along it, then colour floods back in gold."""
    H, W = img.shape[:2]
    y = int(H * 0.46)
    if u < 0.62:
        g = img.mean(2, keepdims=True)
        stop = min(1.0, u / 0.12)
        img[:] = img * (1 - 0.85 * stop) + g * np.array([0.72, 0.78, 0.95], np.float32) * 0.85 * stop
    if 0.28 <= u < 0.62:
        p = min(1.0, (u - 0.28) / 0.08)
        xe = int(W * p)
        m = np.zeros((H, W), np.float32)
        cv2.line(m, (0, y), (xe, y - 6), 1.0, 3, cv2.LINE_AA)
        _glow(img, m, (1.0, 0.95, 0.8), 2.2, 10)
        cv2.line(img, (0, y), (xe, y - 6), (1.0, 1.0, 1.0), 2, cv2.LINE_AA)
    if 0.42 <= u < 0.62:
        s = int(14 * min(1.0, (u - 0.42) / 0.05))
        top = img[:y].copy()
        img[:y] = np.roll(top, s, axis=1)
    if 0.62 <= u < 0.68:
        img[:] = img * 0.2 + 0.8
    if u >= 0.62:
        k = max(0.0, 1 - (u - 0.62) / 0.38)
        m = np.zeros((H, W), np.float32)
        cv2.line(m, (0, y), (W, y - 6), 1.0, 2, cv2.LINE_AA)
        _glow(img, m, GOLD, 1.4 * k, 22)


def mask_crack(im, kp, unit):
    """Paint a split down the coin mask (decal on the puppet layers)."""
    cx, cy = int(kp[0][0]), int(kp[0][1])
    pts = [(cx + int(unit * 0.02), cy - int(unit * 0.55))]
    r = np.random.default_rng(6)
    for i in range(1, 9):
        pts.append((cx + int(r.uniform(-0.06, 0.06) * unit), cy - int(unit * 0.55) + int(i * unit * 0.13)))
    arr = np.array(pts, np.int32)
    cv2.polylines(im, [arr], False, (30, 18, 8), max(2, int(unit * 0.025)), cv2.LINE_AA)
    cv2.polylines(im, [arr + [2, 0]], False, (255, 220, 140), max(1, int(unit * 0.008)), cv2.LINE_AA)
    return im


def water_plane(img, t, level=0.78):
    """A pond surface across the bottom of the frame with ripples (Mo Qiu in the lotus pond)."""
    H, W = img.shape[:2]
    y0 = int(H * level)
    band = img[y0:]
    band[:] = band * 0.45 + np.array([0.18, 0.32, 0.4], np.float32) * 0.55
    for i in range(7):
        rr = ((t * 0.6 + i / 7) % 1.0)
        cv2.ellipse(img, (W // 2, y0 + 30), (int(120 + 700 * rr), int(14 + 60 * rr)), 0, 180, 360,
                    (0.75 * (1 - rr), 0.85 * (1 - rr), 0.95 * (1 - rr)), 2, cv2.LINE_AA)
    cv2.line(img, (0, y0), (W, y0), (0.75, 0.85, 0.9), 2, cv2.LINE_AA)


def water_splash(img, age, cx, cy, seed=2):
    if age < 0 or age > 1.2:
        return
    r = np.random.default_rng(seed)
    for i in range(90):
        ang = r.uniform(-math.pi * 0.95, -math.pi * 0.05); v = r.uniform(400, 1700)
        x = cx + math.cos(ang) * v * age; y = cy + math.sin(ang) * v * age + 1600 * age * age
        rad = max(1, int(r.uniform(4, 14) * (1 - age * 0.6)))
        cv2.circle(img, (int(x), int(y)), rad, (0.75, 0.86, 0.97), -1, cv2.LINE_AA)
    rr = min(1.0, age / 0.8)
    cv2.ellipse(img, (int(cx), int(cy)), (int(80 + 600 * rr), int(20 + 90 * rr)), 0, 0, 360, (0.8 * (1 - rr), 0.9 * (1 - rr), 1.0 * (1 - rr)),
                4, cv2.LINE_AA)


def steam(img, t, cx, cy, k=1.0, seed=8):
    H, W = img.shape[:2]
    over = np.zeros((H, W), np.float32)
    r = np.random.default_rng(seed)
    for i in range(22):
        ph = (t * 0.7 + r.uniform()) % 1.0
        x = cx + r.uniform(-260, 260) + 60 * math.sin(t * 2 + i)
        y = cy - ph * 520
        cv2.circle(over, (int(x), int(y)), int(40 + 120 * ph), float(1 - ph), -1, cv2.LINE_AA)
    over = cv2.GaussianBlur(over, (0, 0), 25)
    img[:] = img * (1 - 0.5 * k * over[..., None]) + 0.92 * 0.5 * k * over[..., None]


def petals_arc(img, t, cx, cy, seed=12):
    """Hundred Petal Fan: a sweeping crescent of pink petals."""
    r = np.random.default_rng(seed)
    for i in range(60):
        s = r.uniform(); ang = math.pi * (0.9 + 1.2 * s) + t * 6
        R = 160 + 260 * r.uniform()
        x = cx + math.cos(ang) * R; y = cy + math.sin(ang) * R * 0.55
        cv2.ellipse(img, (int(x), int(y)), (int(9 + 6 * r.uniform()), 4), math.degrees(ang) + 90, 0, 360,
                    (1.0, 0.62 + 0.2 * r.uniform(), 0.78), -1, cv2.LINE_AA)


def held_lantern(img, x, y, t, s=110):
    """Ah-Mei's crooked lantern, held up over her head."""
    lantern(img, x + 6 * math.sin(t * 1.3), y, s, t, burn=0.0, seed=3)
    cv2.line(img, (int(x - s * 0.45), int(y - s * 0.6)), (int(x + s * 0.4), int(y - s * 0.52)), (0.15, 0.08, 0.05), 3, cv2.LINE_AA)
