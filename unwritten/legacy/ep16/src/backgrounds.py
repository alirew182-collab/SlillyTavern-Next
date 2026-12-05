"""Painted-in-code locations as parallax layers (far / mid / fg), drawn once on a square
2150x2150 canvas and cropped to 16:9 or 9:16. Flat manhwa colours, fog gradients, light pools."""
import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from common import BG, CACHE, CYAN, FIRE, GOLD, INK, SHADOW

SQ = 2150
RNG = np.random.default_rng(5)


def rgba(c, a=255):
    return tuple(int(v) for v in c) + (a,)


def mix(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


def vgrad(top, bottom, size=(SQ, SQ)):
    w, h = size
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top, np.float32) * (1 - t) + np.array(bottom, np.float32) * t
    a = np.broadcast_to(a, (h, w, 3)).astype(np.uint8)
    return Image.fromarray(a).convert("RGBA")


def light_map(img, lights, ambient=0.55):
    """Multiply RGB by soft light pools: lights = [(x, y, r, (r,g,b), k)]."""
    a = np.asarray(img, np.float32)
    h, w = a.shape[:2]
    gh, gw = h // 8, w // 8
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32) * 8
    lm = np.full((gh, gw, 3), ambient, np.float32)
    for x, y, r, c, k in lights:
        g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (r * r))
        lm += g[..., None] * (np.array(c, np.float32) / 255) * k
    lm = np.asarray(Image.fromarray(np.clip(lm * 100, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR),
                    np.float32) / 100
    a[..., :3] = np.clip(a[..., :3] * lm, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def glow(layer, color, box, blur=40, alpha=170):
    """Soft glow, blurred only inside its own bounding box (fast)."""
    x0, y0, x1, y1 = [int(v) for v in box]
    pad = int(blur * 2.5)
    W, H = layer.size
    gx0, gy0 = max(0, x0 - pad), max(0, y0 - pad)
    gx1, gy1 = min(W, x1 + pad), min(H, y1 + pad)
    if gx1 <= gx0 or gy1 <= gy0:
        return
    ds = 4 if blur >= 30 else 2
    gw, gh = max(1, (gx1 - gx0) // ds), max(1, (gy1 - gy0) // ds)
    g = Image.new("RGBA", (gw, gh), color + (0,) if len(color) == 3 else (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([(x0 - gx0) / ds, (y0 - gy0) / ds, (x1 - gx0) / ds, (y1 - gy0) / ds],
                              fill=rgba(color, alpha))
    g = g.filter(ImageFilter.GaussianBlur(blur / ds)).resize((gx1 - gx0, gy1 - gy0), Image.BILINEAR)
    layer.alpha_composite(g, (gx0, gy0))


def fog(layer, color, y0, y1, alpha=120):
    w, h = layer.size
    a = np.zeros((h, w, 4), np.uint8)
    a[..., :3] = color
    ramp = np.zeros(h, np.float32)
    ramp[y0:y1] = np.sin(np.linspace(0, math.pi, y1 - y0)) * alpha
    a[..., 3] = ramp[:, None].astype(np.uint8)
    layer.alpha_composite(Image.fromarray(a, "RGBA"))


def gothic_window(d, x, y, w, h, frame=(30, 34, 60), hole=True):
    """Pointed-arch window; hole=True punches transparency (sky shows through)."""
    pts = [(x, y + h), (x, y + w * 0.6)]
    for i in range(21):
        t = i / 20
        ang = math.pi * (1 - t)
        pts.append((x + w / 2 + math.cos(ang) * w / 2, y + w * 0.6 - math.sin(ang) * w * 0.75))
    pts.append((x + w, y + h))
    d.polygon(pts, fill=(0, 0, 0, 0) if hole else rgba(frame))
    d.line(pts + [pts[0]], fill=rgba(INK), width=10)
    d.line([(x + w / 2, y), (x + w / 2, y + h)], fill=rgba(frame), width=10)
    d.line([(x, y + h * 0.55), (x + w, y + h * 0.55)], fill=rgba(frame), width=10)


def candle(d, x, y, scale=1.0, emi=None):
    w, h = 16 * scale, 70 * scale
    d.rectangle([x - w / 2, y - h, x + w / 2, y], fill=rgba((230, 220, 200)), outline=rgba(INK), width=3)
    if emi is not None:
        emi.ellipse([x - 9 * scale, y - h - 34 * scale, x + 9 * scale, y - h + 2], fill=rgba((255, 210, 120)))


def flames(d, x0, x1, base, height, n=14, seed=0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        cx = x0 + (x1 - x0) * (i + rng.uniform(0, 1)) / n
        w = (x1 - x0) / n * rng.uniform(1.0, 1.8)
        h = height * rng.uniform(0.5, 1.2)
        for k, col in enumerate(((255, 77, 61), (255, 140, 60), (255, 210, 110))):
            s = 1 - k * 0.3
            d.polygon([(cx - w / 2 * s, base), (cx - w / 4 * s, base - h * s * 0.6),
                       (cx + rng.uniform(-10, 10), base - h * s), (cx + w / 4 * s, base - h * s * 0.5),
                       (cx + w / 2 * s, base)], fill=rgba(col, 235))


# ---------------------------------------------------------------------------
def sky(variant):
    if variant == "day":
        far = vgrad((120, 160, 220), (200, 215, 235))
    elif variant == "dawn":
        far = vgrad((60, 60, 120), (240, 170, 120))
    elif variant == "fire":
        far = vgrad((40, 10, 20), (160, 40, 30))
    else:
        far = vgrad(BG, (30, 40, 90))
        d = ImageDraw.Draw(far)
        for _ in range(260):
            x, y = RNG.uniform(0, SQ), RNG.uniform(0, SQ * 0.6)
            b = int(RNG.uniform(120, 240))
            d.ellipse([x, y, x + 3, y + 3], fill=(b, b, 255, 255))
    d = ImageDraw.Draw(far)
    if variant in ("night", "fire"):
        mx, my = SQ * 0.72, SQ * 0.22
        glow(far, (180, 200, 255) if variant == "night" else (255, 120, 80), (mx - 260, my - 260, mx + 260, my + 260), 60, 140)
        d.ellipse([mx - 90, my - 90, mx + 90, my + 90], fill=(235, 238, 255, 255) if variant == "night" else (255, 160, 120, 255))
    elif variant == "dawn":
        sx, sy = SQ * 0.3, SQ * 0.55
        glow(far, (255, 200, 140), (sx - 400, sy - 400, sx + 400, sy + 400), 80, 200)
    return far


def bg_room(variant="servant"):
    night = variant not in ("kitchen_day",)
    far = sky("night")
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    wall = {"servant": (44, 48, 78), "kitchen": (70, 52, 46), "office": (40, 46, 74), "north": (70, 80, 110),
            "tavern": (80, 56, 40), "infirmary": (170, 175, 190),
            "cellar": (34, 30, 40), "laundry": (52, 60, 86), "tobias": (52, 44, 50)}.get(variant, (44, 48, 78))
    d.rectangle([0, 0, SQ, SQ], fill=rgba(wall))
    # stone blocks
    for y in range(0, SQ, 110):
        off = 0 if (y // 110) % 2 else 90
        for x in range(-off, SQ, 180):
            d.rectangle([x + 4, y + 4, x + 176, y + 106], outline=rgba(mix(wall, INK, 0.35)), width=4)
    # beams
    for x in (150, 1000, 1850):
        d.rectangle([x, 0, x + 120, SQ], fill=rgba((58, 40, 32)), outline=rgba(INK), width=6)
    d.rectangle([0, 380, SQ, 470], fill=rgba((58, 40, 32)), outline=rgba(INK), width=6)
    # floor
    d.rectangle([0, 1550, SQ, SQ], fill=rgba((40, 30, 30)))
    for x in range(-400, SQ + 400, 160):
        d.line([(SQ / 2 + (x - SQ / 2) * 0.4, 1550), (x, SQ)], fill=rgba((28, 20, 22)), width=5)
    gothic_window(d, 1350, 560, 360, 640)
    emi = ImageDraw.Draw(mid)
    props = []
    if variant == "kitchen":
        for i, x in enumerate(range(300, 900, 130)):
            d.ellipse([x, 600 + (i % 2) * 40, x + 100, 700 + (i % 2) * 40], fill=rgba((90, 80, 80)), outline=rgba(INK), width=5)
            d.line([(x + 50, 470), (x + 50, 600 + (i % 2) * 40)], fill=rgba(INK), width=4)
        d.rectangle([250, 1250, 1100, 1550], fill=rgba((80, 56, 40)), outline=rgba(INK), width=6)
    elif variant == "office":
        for row in range(5):
            y = 560 + row * 170
            d.rectangle([250, y, 1050, y + 18], fill=rgba((70, 50, 40)), outline=rgba(INK), width=3)
            for k in range(14):
                c = [(120, 40, 40), (40, 70, 120), (80, 90, 50), (140, 110, 60)][k % 4]
                d.rectangle([270 + k * 54, y - 130 + (k % 3) * 10, 310 + k * 54, y], fill=rgba(c), outline=rgba(INK), width=3)
        d.rectangle([600, 1300, 1700, 1420], fill=rgba((80, 56, 40)), outline=rgba(INK), width=6)
    elif variant == "tavern":
        for x in (250, 700, 1150):
            d.ellipse([x, 1300, x + 360, 1420], fill=rgba((110, 76, 50)), outline=rgba(INK), width=6)
            d.rectangle([x + 160, 1420, x + 200, 1550], fill=rgba((80, 56, 36)))
        for x in (1500, 1750):
            d.ellipse([x, 1150, x + 220, 1550], fill=rgba((90, 60, 36)), outline=rgba(INK), width=6)
    elif variant == "infirmary":
        for x in (200, 760, 1320):
            d.rectangle([x, 1250, x + 480, 1420], fill=rgba((235, 238, 245)), outline=rgba(INK), width=6)
            d.rectangle([x, 1200, x + 140, 1280], fill=rgba((250, 250, 255)), outline=rgba(INK), width=5)
            d.rectangle([x + 20, 1420, x + 40, 1550], fill=rgba((120, 120, 130)))
            d.rectangle([x + 440, 1420, x + 460, 1550], fill=rgba((120, 120, 130)))
    elif variant == "cellar":
        for x in (300, 620, 1500, 1820):
            d.ellipse([x, 1150, x + 300, 1550], fill=rgba((80, 56, 36)), outline=rgba(INK), width=6)
            for k in (0.25, 0.75):
                d.line([(x, 1150 + 400 * k), (x + 300, 1150 + 400 * k)], fill=rgba(INK), width=6)
    elif variant == "laundry":
        for i, x in enumerate(range(250, 1300, 260)):
            d.line([(x - 40, 520), (x + 240, 520)], fill=rgba(INK), width=4)
            d.polygon([(x, 520), (x + 200, 520), (x + 220, 1100 + (i % 2) * 80), (x - 20, 1060)],
                      fill=rgba((200, 205, 220)), outline=rgba(INK))
    else:
        # bed + small table
        d.rectangle([200, 1250, 1000, 1450], fill=rgba((110, 90, 80)), outline=rgba(INK), width=6)
        d.rectangle([200, 1200, 420, 1300], fill=rgba((220, 220, 230)), outline=rgba(INK), width=5)
        d.rectangle([1200, 1320, 1500, 1360], fill=rgba((80, 56, 40)), outline=rgba(INK), width=5)
    lights = [(1525, 900, 700, (120, 150, 230), 0.9)]
    cx, cy = (1350, 1320) if variant != "kitchen" else (700, 1250)
    candle(d, cx, cy, 1.4, emi)
    lights.append((cx, cy - 120, 650, (255, 190, 110), 1.3 if variant != "cellar" else 0.9))
    if variant == "kitchen":
        lights.append((600, 1450, 700, (255, 120, 60), 1.0))
    mid = light_map(mid, lights, ambient=0.35)
    glow(mid, (255, 200, 120), (cx - 120, cy - 260, cx + 120, cy - 40), 40, 160)
    fog(mid, (20, 24, 50), 1300, SQ, 120)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    # moonlight shaft from the window
    shaft = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    ImageDraw.Draw(shaft).polygon([(1350, 600), (1710, 600), (1500, SQ), (700, SQ)], fill=(150, 180, 255, 40))
    fg.alpha_composite(shaft.filter(ImageFilter.GaussianBlur(30)))
    fd.rectangle([-50, 0, 90, SQ], fill=rgba((14, 14, 24)))       # near beam edge (parallax)
    return far, mid, fg


def bg_corridor(variant="night"):
    far = sky("night" if variant != "day" else "day")
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    vx, vy = SQ / 2, SQ * 0.47
    dungeon = variant == "dungeon"
    wall = (48, 52, 88) if variant != "fire" else (70, 40, 44)
    if dungeon:
        wall = (56, 54, 52)
    d.rectangle([0, 0, SQ, SQ], fill=rgba(wall))
    fw, fh = 380, 560
    fx0, fy0 = vx - fw / 2, vy - fh / 2
    d.polygon([(0, 0), (SQ, 0), (fx0 + fw, fy0), (fx0, fy0)], fill=rgba(mix(wall, INK, 0.4)))
    d.polygon([(0, SQ), (SQ, SQ), (fx0 + fw, fy0 + fh), (fx0, fy0 + fh)], fill=rgba((44, 30, 34)))
    # red carpet runner
    if not dungeon:
        d.polygon([(SQ * 0.33, SQ), (SQ * 0.67, SQ), (vx + 60, fy0 + fh), (vx - 60, fy0 + fh)], fill=rgba((110, 24, 34)))
    d.polygon([(0, 0), (fx0, fy0), (fx0, fy0 + fh), (0, SQ)], fill=rgba(mix(wall, (255, 255, 255), 0.05)))
    d.polygon([(SQ, 0), (fx0 + fw, fy0), (fx0 + fw, fy0 + fh), (SQ, SQ)], fill=rgba(mix(wall, INK, 0.15)))
    d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], fill=rgba(mix(wall, INK, 0.5)))
    # door at the end
    d.rectangle([vx - 90, fy0 + 200, vx + 90, fy0 + fh], fill=rgba((60, 40, 30)), outline=rgba(INK), width=5)
    # windows on the left wall (perspective quads, holes)
    for t in (() if dungeon else (0.12, 0.42, 0.66)):
        x0 = fx0 * t
        x1 = fx0 * (t + 0.16)
        top0 = fy0 * t + 250 * (1 - t)
        top1 = fy0 * (t + 0.16) + 250 * (1 - t - 0.16)
        bot0 = SQ - (SQ - fy0 - fh) * t - 420 * (1 - t)
        bot1 = SQ - (SQ - fy0 - fh) * (t + 0.16) - 420 * (1 - t - 0.16)
        d.polygon([(x0, top0), (x1, top1), (x1, bot1), (x0, bot0)], fill=(0, 0, 0, 0))
        d.line([(x0, top0), (x1, top1), (x1, bot1), (x0, bot0), (x0, top0)], fill=rgba(INK), width=8)
        d.line([((x0 + x1) / 2, (top0 + top1) / 2), ((x0 + x1) / 2, (bot0 + bot1) / 2)], fill=rgba((30, 34, 60)), width=8)
    if dungeon:     # stone blocks on the side walls + iron gate at the end
        for k in range(1, 12):
            t = k / 12
            d.line([(0, SQ * t), (fx0, fy0 + fh * t)], fill=rgba(mix(wall, INK, 0.5)), width=4)
            d.line([(SQ, SQ * t), (fx0 + fw, fy0 + fh * t)], fill=rgba(mix(wall, INK, 0.5)), width=4)
        for x in range(int(vx - 90), int(vx + 91), 30):
            d.line([(x, fy0 + 200), (x, fy0 + fh)], fill=rgba((20, 20, 24)), width=8)
    # sconces on the right wall
    lights = []
    for t in (0.15, 0.45, 0.7):
        x = SQ - (SQ - fx0 - fw) * t
        y = 900 * (1 - t) + (fy0 + 260) * t
        s = 1.6 * (1 - t) + 0.5
        candle(d, x - 30 * s, y, s, d)
        lights.append((x, y - 80 * s, 380 * s, (255, 190, 110), 1.2 if variant != "day" else 0.4))
    for t in (0.12, 0.42, 0.66):
        lights.append((fx0 * (t + 0.08), 900, 420, (120, 150, 240), 0.7 if variant == "night" else (0.0 if dungeon else 0.3)))
    if variant == "day":
        lights.append((SQ / 2, SQ / 2, 1600, (255, 240, 220), 0.9))
    if variant == "fire":
        lights += [(SQ * 0.2, SQ * 0.7, 900, (255, 90, 50), 1.6), (SQ * 0.8, SQ * 0.6, 800, (255, 120, 60), 1.3)]
    mid = light_map(mid, lights, ambient=(0.5 if dungeon else 0.35) if variant != "day" else 0.7)
    if variant == "fire":
        dd = ImageDraw.Draw(mid)
        flames(dd, 0, fx0, SQ * 0.95, 700, 8, 1)
        flames(dd, fx0 + fw, SQ, SQ * 0.95, 650, 8, 2)
        glow(mid, FIRE, (-300, SQ * 0.5, SQ + 300, SQ * 1.2), 120, 140)
    fog(mid, (16, 18, 40) if variant != "fire" else (90, 30, 30), int(fy0), int(fy0 + fh + 200), 110)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.rectangle([SQ - 120, 0, SQ + 40, SQ], fill=rgba((12, 12, 22)))     # door frame edge
    if variant == "fire":
        flames(fd, -100, SQ + 100, SQ + 40, 260, 18, 7)
    return far, mid, fg


def bg_hall(variant="night"):
    if variant == "casino":
        return bg_casino()
    cath = variant == "cathedral"
    if cath:
        variant = "academy"
    fire = variant == "fire"
    far = sky("fire" if fire else ("day" if variant in ("day", "academy") else "night"))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    wall = (42, 46, 84) if not fire else (64, 34, 40)
    d.rectangle([0, 0, SQ, SQ], fill=rgba(wall))
    for x in (120, 760, 1400):
        gothic_window(d, x + 120, 280, 400, 900)
    for x in (80, 700, 1340, 1980):
        d.rectangle([x, 0, x + 110, 1500], fill=rgba(mix(wall, INK, 0.35)), outline=rgba(INK), width=6)
    d.rectangle([0, 1500, SQ, SQ], fill=rgba((54, 40, 44)))
    for i in range(0, SQ, 200):
        for j in range(1500, SQ, 140):
            if (i // 200 + j // 140) % 2:
                d.rectangle([i, j, i + 200, j + 140], fill=rgba((44, 32, 36)))
    # grand staircase on the right
    for k in (range(0) if cath else range(9)):
        y = 1500 - k * 60
        d.rectangle([1500 + k * 40, y - 60, SQ, y], fill=rgba(mix((80, 60, 56), INK, k * 0.04)), outline=rgba(INK), width=4)
    # chandelier
    cx, cy = SQ / 2, 640
    if cath:      # altar + the First Page + pews
        d.rectangle([cx - 360, 1380, cx + 360, 1500], fill=rgba((200, 190, 170)), outline=rgba(INK), width=6)
        d.polygon([(cx - 230, 620), (cx + 230, 620), (cx + 250, 1370), (cx - 250, 1370)], fill=rgba((236, 222, 186)),
                  outline=rgba(INK), width=8)
        for k in range(9):
            y = 720 + k * 70
            d.line([(cx - 170, y), (cx + 170 - (k % 3) * 40, y)], fill=rgba((120, 100, 80)), width=10)
        for r in range(3):
            y = 1600 + r * 150
            for x0, x1 in ((140, 820), (1220, 1900)):
                d.rectangle([x0, y, x1, y + 70], fill=rgba((96, 64, 44)), outline=rgba(INK), width=5)
        cy = -9999
    d.line([(cx, 0), (cx, cy - 80)], fill=rgba(INK), width=8)
    d.ellipse([cx - 260, cy - 60, cx + 260, cy + 60], outline=rgba(GOLD), width=12)
    for k in range(9):
        a = k / 9 * math.pi * 2
        candle(d, cx + math.cos(a) * 240, cy + math.sin(a) * 50, 0.8, d)
    # long table
    if not cath:
      d.rectangle([300, 1600, 1700, 1700], fill=rgba((90, 60, 44)), outline=rgba(INK), width=6)
    lights = [(cx, cy, 900, (255, 200, 130), 1.0 if not fire else 0.4)]
    if cath:
        lights = [(cx, 1000, 1000, (255, 225, 150), 1.4)]
    for x in (320, 960, 1600):
        lights.append((x, 800, 520, (120, 150, 240) if not fire else (255, 110, 60), 0.8))
    if fire:
        lights += [(SQ * 0.25, SQ * 0.85, 1000, (255, 90, 50), 1.8), (SQ * 0.8, SQ * 0.8, 900, (255, 140, 60), 1.5)]
    if variant in ("day", "academy"):
        lights.append((SQ / 2, SQ / 2, 1800, (255, 240, 220), 0.9))
    if variant == "academy":
        for i, x in enumerate((240, 880, 1520)):
            if cath and i == 1:
                continue
            c = [(40, 60, 150), (150, 30, 40), (232, 184, 90)][i % 3]
            d.polygon([(x, 200), (x + 140, 200), (x + 140, 1100), (x + 70, 1020), (x, 1100)], fill=rgba(c), outline=rgba(INK))
            d.ellipse([x + 35, 420, x + 105, 490], fill=rgba(GOLD), outline=rgba(INK), width=4)
    mid = light_map(mid, lights, ambient=0.33 if variant not in ("day", "academy") else 0.7)
    if fire:
        dd = ImageDraw.Draw(mid)
        flames(dd, -50, SQ * 0.45, 1560, 800, 10, 3)
        flames(dd, SQ * 0.6, SQ + 50, 1560, 700, 9, 4)
        glow(mid, FIRE, (-400, 900, SQ + 400, SQ + 400), 140, 150)
        fog(mid, (60, 20, 20), 300, 1400, 120)
    else:
        fog(mid, (18, 20, 46), 1100, 1800, 90)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.rectangle([-60, 0, 130, SQ], fill=rgba((10, 10, 20)))
    fd.rectangle([SQ - 130, 0, SQ + 60, SQ], fill=rgba((10, 10, 20)))
    if fire:
        flames(fd, -100, SQ + 100, SQ + 60, 300, 20, 9)
    return far, mid, fg


def bg_lark(variant="lark"):
    """Lark, the city that never sleeps: tall crooked houses, lit signs, lantern strings; bridge variant adds the river."""
    bridge = variant == "lark_bridge"
    far = sky("night")
    dfar = ImageDraw.Draw(far)
    glow(far, (255, 120, 170), (0, SQ * 0.35, SQ, SQ * 0.75), 160, 120)
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    base = 1180 if not bridge else 1050
    sign_cols = [(255, 90, 140), (255, 200, 90), (110, 230, 230), (190, 120, 255)]
    signs = []
    for row, (yb, sc_) in enumerate(((base - 260, 0.62), (base - 120, 0.8), (base, 1.0))):
        x = -60 + row * 70
        while x < SQ:
            w = RNG.uniform(200, 300) * sc_
            h = RNG.uniform(520, 820) * sc_
            wall = mix((58, 40, 70), INK, 0.18 * (2 - row))
            d.rectangle([x, yb - h, x + w, yb], fill=rgba(wall), outline=rgba(INK), width=5)
            d.polygon([(x - 14, yb - h), (x + w / 2, yb - h - 110 * sc_), (x + w + 14, yb - h)],
                      fill=rgba(mix((40, 26, 50), INK, 0.2)), outline=rgba(INK))
            for wy in range(int(yb - h + 50 * sc_), int(yb - 90 * sc_), int(110 * sc_)):
                for wx in (x + w * 0.18, x + w * 0.6):
                    lit = RNG.uniform() < 0.75
                    d.rectangle([wx, wy, wx + w * 0.22, wy + 60 * sc_],
                                fill=rgba((255, 200, 120) if lit else (30, 24, 40)), outline=rgba(INK), width=3)
            if RNG.uniform() < 0.55:
                c = sign_cols[int(RNG.uniform(0, 4))]
                sy = yb - h * RNG.uniform(0.35, 0.7)
                signs.append((x + w * 0.1, sy, x + w * 0.9, sy + 70 * sc_, c))
            x += w + RNG.uniform(8, 30)
    if bridge:
        d.rectangle([0, base, SQ, SQ], fill=rgba((16, 18, 40)))
        for k in range(40):   # light reflections on the river
            c = sign_cols[k % 4]
            x0 = RNG.uniform(0, SQ)
            y0 = RNG.uniform(base + 40, SQ)
            d.line([(x0, y0), (x0 + RNG.uniform(40, 140), y0)], fill=rgba(c, 150), width=6)
        # stone bridge + railing in the foreground band
        d.rectangle([0, 1520, SQ, 1700], fill=rgba((92, 84, 96)), outline=rgba(INK), width=6)
        for x in range(40, SQ, 150):
            d.rectangle([x, 1400, x + 34, 1520], fill=rgba((110, 102, 116)), outline=rgba(INK), width=4)
        d.rectangle([0, 1380, SQ, 1410], fill=rgba((120, 112, 126)), outline=rgba(INK), width=4)
        d.rectangle([0, 1700, SQ, SQ], fill=rgba((24, 24, 44)))
    else:
        d.rectangle([0, base, SQ, SQ], fill=rgba((44, 36, 52)))
        for i in range(0, SQ, 180):
            for j in range(base, SQ, 110):
                if (i // 180 + j // 110) % 2:
                    d.rectangle([i, j, i + 180, j + 110], fill=rgba((38, 30, 46)))
    lights = [(SQ / 2, base, 1400, (255, 150, 190), 1.0), (SQ * 0.2, base - 300, 700, (255, 200, 110), 0.9),
              (SQ * 0.8, base - 300, 700, (120, 220, 255), 0.8)]
    mid = light_map(mid, lights, ambient=0.5)
    dl = ImageDraw.Draw(mid)
    for (x0, y0, x1, y1, c) in signs:
        glow(mid, c, (x0 - 40, y0 - 40, x1 + 40, y1 + 40), 30, 200)
        dl.rounded_rectangle([x0, y0, x1, y1], 12, fill=rgba(mix(c, (255, 255, 255), 0.35)), outline=rgba(INK), width=4)
        for k in range(3):
            xx = x0 + (x1 - x0) * (0.2 + 0.25 * k)
            dl.ellipse([xx - 12, (y0 + y1) / 2 - 12, xx + 12, (y0 + y1) / 2 + 12], fill=rgba(INK))
    for row in range(2):     # lantern strings over the street
        y0 = 260 + row * 190
        pts = [(x, y0 + 70 * math.sin(x / SQ * math.pi * 2 + row)) for x in range(0, SQ + 1, 60)]
        dl.line(pts, fill=rgba((30, 20, 30)), width=4)
        for k, (x, y) in enumerate(pts[::2]):
            c = sign_cols[(k + row) % 4]
            glow(mid, c, (x - 40, y - 20, x + 40, y + 70), 20, 170)
            dl.ellipse([x - 18, y + 5, x + 18, y + 50], fill=rgba(c), outline=rgba(INK), width=3)
    fog(mid, (60, 20, 60), base - 200, base + 260, 70)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


def bg_casino():
    """The House of Lark: crimson walls, gold pillars, a long green card table under a chandelier."""
    far = vgrad((30, 6, 14), (60, 12, 24))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    wall = (92, 18, 34)
    d.rectangle([0, 0, SQ, SQ], fill=rgba(wall))
    for x in range(0, SQ, 120):      # damask stripes
        d.rectangle([x, 0, x + 50, 1450], fill=rgba(mix(wall, INK, 0.18)))
    for x in (150, 820, 1490):        # tall arched mirrors
        d.rounded_rectangle([x + 60, 260, x + 450, 1250], 180, fill=rgba((60, 50, 90)), outline=rgba(GOLD), width=14)
        d.line([(x + 140, 400), (x + 260, 1100)], fill=rgba((140, 130, 190)), width=10)
    for x in (60, 700, 1370, 2010):
        d.rectangle([x, 0, x + 100, 1450], fill=rgba(mix(GOLD, INK, 0.3)), outline=rgba(INK), width=6)
    d.rectangle([0, 1450, SQ, SQ], fill=rgba((40, 14, 22)))
    for i in range(0, SQ, 160):
        for j in range(1450, SQ, 120):
            if (i // 160 + j // 120) % 2:
                d.rectangle([i, j, i + 160, j + 120], fill=rgba((54, 20, 30)))
    # the card table: green felt oval with a gold rim, chips and two face-down cards
    d.ellipse([250, 1500, SQ - 250, 1900], fill=rgba((150, 110, 50)), outline=rgba(INK), width=8)
    d.ellipse([290, 1530, SQ - 290, 1870], fill=rgba((24, 96, 64)), outline=rgba(INK), width=6)
    for k, (cx, cy) in enumerate(((760, 1700), (1390, 1700))):
        d.rounded_rectangle([cx - 70, cy - 100, cx + 70, cy + 100], 14, fill=rgba((150, 24, 40)), outline=rgba(INK), width=6)
        d.rounded_rectangle([cx - 52, cy - 82, cx + 52, cy + 82], 10, outline=rgba(GOLD), width=4)
    for k in range(14):
        cx, cy = 520 + (k % 7) * 32 + (k // 7) * 600, 1640 + (k % 3) * 22
        c = [(220, 40, 50), (240, 240, 240), (40, 60, 160)][k % 3]
        d.ellipse([cx - 34, cy - 14, cx + 34, cy + 14], fill=rgba(c), outline=rgba(INK), width=4)
    cx, cy = SQ / 2, 520
    d.line([(cx, 0), (cx, cy - 80)], fill=rgba(INK), width=8)
    d.ellipse([cx - 320, cy - 70, cx + 320, cy + 70], outline=rgba(GOLD), width=14)
    for k in range(11):
        a = k / 11 * math.pi * 2
        candle(d, cx + math.cos(a) * 300, cy + math.sin(a) * 60, 0.8, d)
    lights = [(cx, cy, 900, (255, 200, 130), 1.1), (SQ / 2, 1700, 900, (120, 255, 170), 0.6)]
    mid = light_map(mid, lights, ambient=0.38)
    glow(mid, (255, 190, 110), (cx - 500, cy - 300, cx + 500, cy + 300), 120, 120)
    fog(mid, (50, 10, 20), 1100, 1600, 70)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.rectangle([-60, 0, 120, SQ], fill=rgba((14, 4, 8)))
    fd.rectangle([SQ - 120, 0, SQ + 60, SQ], fill=rgba((14, 4, 8)))
    return far, mid, fg


def bg_draft(variant="sketch"):
    """Inside the Tower of Drafts: a world still on paper.
    outline = index cards and bullet notes pinned on a paper wall; sketch = a pencil-drawn manor;
    cut = deleted scenes: paper with red strike-throughs, torn edges, ash."""
    paper = (236, 226, 202) if variant != "cut" else (196, 176, 160)
    far = vgrad(paper, mix(paper, (170, 150, 120), 0.45))
    df = ImageDraw.Draw(far)
    for y in range(80, SQ, 64):           # ruled lines
        df.line([(0, y), (SQ, y)], fill=(150, 170, 210, 90), width=3)
    df.line([(240, 0), (240, SQ)], fill=(220, 90, 90, 120), width=4)
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    pencil = (70, 66, 74)

    def sketch_line(p0, p1, w=5, wob=6):
        for k in range(2):
            o = RNG.uniform(-wob, wob, 4)
            d.line([(p0[0] + o[0], p0[1] + o[1]), (p1[0] + o[2], p1[1] + o[3])], fill=rgba(pencil, 200 - k * 70), width=w - k * 2)

    def scribble(x0, y0, x1, rows, col=pencil, a=180):
        for r in range(rows):
            y = y0 + r * 46
            x = x0
            while x < x1 - 40:
                ww = RNG.uniform(40, 140)
                d.line([(x, y), (min(x + ww, x1), y + RNG.uniform(-3, 3))], fill=rgba(col, a), width=7)
                x += ww + RNG.uniform(16, 30)

    if variant == "outline":
        cards = [(160, 260, 700, 640, "ROOK"), (820, 200, 1360, 600, "LUCIEN"), (1480, 300, 2000, 680, "ELSA"),
                 (300, 820, 840, 1200, "CH 320"), (980, 760, 1520, 1140, "CH 400"), (1620, 900, 2060, 1260, "THE END?")]
        for x0, y0, x1, y1, title in cards:
            d.rectangle([x0 + 14, y0 + 14, x1 + 14, y1 + 14], fill=rgba((0, 0, 0), 50))
            d.rectangle([x0, y0, x1, y1], fill=rgba((252, 248, 236)), outline=rgba(pencil), width=5)
            d.line([(x0, y0 + 90), (x1, y0 + 90)], fill=rgba((220, 90, 90), 200), width=4)
            d.text((x0 + 30, y0 + 22), title, font=FONT_H(70), fill=rgba(pencil))
            scribble(x0 + 30, y0 + 130, x1 - 20, int((y1 - y0 - 150) / 46))
            d.ellipse([(x0 + x1) / 2 - 18, y0 - 18, (x0 + x1) / 2 + 18, y0 + 18], fill=rgba((200, 40, 50)), outline=rgba(INK), width=3)
        for (a, b) in ((0, 3), (1, 4), (3, 4), (2, 5)):      # red string
            ax, ay = (cards[a][0] + cards[a][2]) / 2, cards[a][1]
            bx, by = (cards[b][0] + cards[b][2]) / 2, cards[b][1]
            d.line([(ax, ay), ((ax + bx) / 2, max(ay, by) + 80), (bx, by)], fill=rgba((200, 40, 50), 200), width=5, joint="curve")
        d.rectangle([0, 1450, SQ, SQ], fill=rgba((120, 92, 66)), outline=rgba(INK), width=6)
    else:   # pencil manor / hall, unfinished on the right
        base = 1350
        sketch_line((0, base), (SQ, base), 6)
        for x in range(0, SQ, 120):        # floor perspective lines
            sketch_line((SQ / 2 + (x - SQ / 2) * 0.35, base), (x, SQ), 3, 3)
        for i, x in enumerate((220, 760, 1300)):
            fin = 1 - i * 0.33
            sketch_line((x, base), (x, base - 900), 6)
            sketch_line((x + 420, base), (x + 420, base - 900 * fin), 6)
            sketch_line((x - 30, base - 900), (x + 210, base - 1150), 6)
            if fin > 0.5:
                sketch_line((x + 210, base - 1150), (x + 450, base - 900), 6)
            for wy in range(int(base - 780), int(base - 120), 220):
                if RNG.uniform() < fin:
                    d.rectangle([x + 90, wy, x + 190, wy + 140], outline=rgba(pencil, 170), width=4)
                    d.rectangle([x + 240, wy, x + 340, wy + 140], outline=rgba(pencil, 170), width=4)
        scribble(1780, 500, 2100, 12, (90, 90, 120), 120)     # notes where the world isn't drawn yet
        d.text((1790, 400), "TODO", font=FONT_H(80), fill=rgba((200, 40, 50), 200))
        if variant == "cut":
            for k in range(14):
                y = RNG.uniform(200, 1800)
                d.line([(RNG.uniform(-100, 600), y), (RNG.uniform(1500, SQ + 100), y + RNG.uniform(-60, 60))],
                       fill=rgba((190, 30, 40), 200), width=14)
            for _ in range(400):
                x, y = RNG.uniform(0, SQ), RNG.uniform(0, SQ)
                r = RNG.uniform(2, 7)
                d.ellipse([x - r, y - r, x + r, y + r], fill=rgba((60, 50, 50), 170))
    lights = [(SQ / 2, SQ * 0.45, 1500, (255, 244, 220), 0.9)]
    if variant == "cut":
        lights = [(SQ / 2, SQ * 0.5, 1300, (255, 150, 120), 1.0)]
    mid = light_map(mid, lights, ambient=0.85)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    for _ in range(30):     # loose pages drifting at the edges
        x = RNG.choice([RNG.uniform(-80, 260), RNG.uniform(SQ - 260, SQ + 80)])
        y = RNG.uniform(0, SQ)
        a = RNG.uniform(0, math.pi)
        pts = [(x + math.cos(a + q) * 90, y + math.sin(a + q) * 60) for q in (0, 1.57, 3.14, 4.71)]
        fd.polygon(pts, fill=rgba((248, 242, 226), 230), outline=rgba(pencil))
    return far, mid, fg


def FONT_H(size):
    from common import font
    return font("anton", size)


def bg_garden(variant="day"):
    if variant in ("lark", "lark_bridge"):
        return bg_lark(variant)
    if variant in ("forest", "yard", "festival", "snow", "town", "town_night", "town_snow"):
        return bg_garden_extra(variant)
    far = sky(variant)
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    manor = (30, 34, 66) if variant != "day" else (110, 110, 140)
    # manor silhouette on the horizon
    base = 1180
    d.rectangle([300, 760, 1850, base], fill=rgba(manor))
    for x, w, h in ((300, 220, 600), (1630, 220, 640), (950, 260, 720)):
        d.rectangle([x, base - h, x + w, base], fill=rgba(manor))
        d.polygon([(x - 20, base - h), (x + w / 2, base - h - 220), (x + w + 20, base - h)], fill=rgba(mix(manor, INK, 0.3)))
    for x in range(380, 1800, 120):
        for y in (860, 1000):
            win = (255, 210, 130) if variant != "day" else (60, 70, 110)
            d.rectangle([x, y, x + 40, y + 70], fill=rgba(win))
    grass = {"day": (70, 120, 80), "night": (22, 40, 44), "dawn": (60, 70, 70)}[variant]
    d.rectangle([0, base, SQ, SQ], fill=rgba(grass))
    # path
    d.polygon([(SQ * 0.42, base), (SQ * 0.58, base), (SQ * 0.85, SQ), (SQ * 0.15, SQ)], fill=rgba(mix(grass, (200, 190, 170), 0.35)))
    # hedges
    hedge = mix(grass, INK, 0.35)
    for x in range(-100, SQ, 260):
        if abs(x + 130 - SQ / 2) < 330:
            continue
        d.ellipse([x, base + 40, x + 300, base + 300], fill=rgba(hedge), outline=rgba(INK), width=6)
    # fountain
    d.ellipse([SQ / 2 - 260, 1400, SQ / 2 + 260, 1560], fill=rgba((150, 160, 180)), outline=rgba(INK), width=6)
    d.ellipse([SQ / 2 - 200, 1420, SQ / 2 + 200, 1530], fill=rgba((80, 120, 170) if variant == "day" else (30, 50, 90)))
    lights = []
    if variant == "day":
        lights.append((SQ * 0.3, SQ * 0.2, 1600, (255, 240, 210), 0.8))
    elif variant == "dawn":
        lights.append((SQ * 0.3, SQ * 0.55, 1300, (255, 170, 110), 1.0))
    else:
        lights.append((SQ * 0.72, SQ * 0.22, 1400, (120, 150, 240), 0.8))
    mid = light_map(mid, lights, ambient=0.75 if variant == "day" else 0.45)
    fog(mid, (200, 210, 230) if variant == "day" else (20, 26, 60), 1050, 1450, 90)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    leaf = mix(grass, INK, 0.6)
    for x, y, r in ((-60, 1700, 380), (1950, 1650, 420), (200, 1950, 300), (1800, 2000, 300)):
        fd.ellipse([x - r, y - r, x + r, y + r], fill=rgba(leaf))
    # branches over the top
    fd.polygon([(0, 0), (700, 0), (500, 90), (200, 160), (0, 240)], fill=rgba(leaf))
    return far, mid, fg


def bg_garden_extra(variant):
    night = variant in ("festival", "snow", "town_night", "town_snow")
    far = sky("night" if night else "day")
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    grass = (40, 70, 50) if not night else ((120, 134, 166) if variant == "snow" else (24, 40, 44))
    base = 1250
    if variant == "forest":
        for i in range(14):
            x = RNG.uniform(-100, SQ)
            w = RNG.uniform(60, 140)
            d.rectangle([x, 300, x + w, base + 60], fill=rgba((70, 50, 40)), outline=rgba(INK), width=5)
            d.ellipse([x - 220, 80 + RNG.uniform(0, 200), x + w + 220, 600 + RNG.uniform(0, 200)],
                      fill=rgba((50, 110, 70)), outline=rgba(INK), width=6)
    elif variant == "yard":
        d.rectangle([0, 700, SQ, base], fill=rgba((150, 140, 130)))
        for x in range(0, SQ, 200):
            d.rectangle([x, 800, x + 30, base], fill=rgba((110, 90, 70)), outline=rgba(INK), width=4)
        d.rectangle([0, 850, SQ, 880], fill=rgba((110, 90, 70)))
        for x in (500, 900, 1300, 1700):        # training dummies
            d.rectangle([x - 10, 950, x + 10, base + 80], fill=rgba((110, 80, 50)))
            d.ellipse([x - 60, 880, x + 60, 1000], fill=rgba((200, 170, 120)), outline=rgba(INK), width=5)
            d.rectangle([x - 70, 1000, x + 70, 1150], fill=rgba((190, 160, 110)), outline=rgba(INK), width=5)
    elif variant == "snow":     # northern war camp: pines, tents, campfire
        for i in range(16):
            x = RNG.uniform(-100, SQ)
            hgt = RNG.uniform(500, 800)
            d.polygon([(x, base - hgt), (x - 170, base + 20), (x + 170, base + 20)], fill=rgba((26, 50, 52)),
                      outline=rgba(INK))
            d.polygon([(x, base - hgt), (x - 60, base - hgt + 160), (x + 60, base - hgt + 160)], fill=rgba((220, 230, 245)))
        for x in (380, 1500, 1800):
            d.polygon([(x - 220, base + 40), (x, base - 300), (x + 220, base + 40)], fill=rgba((120, 70, 50)),
                      outline=rgba(INK))
            d.polygon([(x - 50, base + 40), (x, base - 120), (x + 50, base + 40)], fill=rgba((40, 24, 20)))
        d.rectangle([0, base - 10, SQ, SQ], fill=rgba((120, 134, 166)))
        for k_ in range(3):
            d.line([(SQ / 2 - 120, base - 14 - k_ * 14), (SQ / 2 + 120, base - 40 + k_ * 14)], fill=rgba((80, 50, 30)), width=26)
        flames(d, SQ / 2 - 110, SQ / 2 + 110, base - 30, 230, 6, 3)
        for _ in range(500):
            x, y = RNG.uniform(0, SQ), RNG.uniform(0, SQ)
            r = RNG.uniform(2, 6)
            d.ellipse([x - r, y - r, x + r, y + r], fill=rgba((240, 245, 255), 200))
    elif variant.startswith("town"):   # lower town: grey roofs, smoke, the old well
        snow = variant == "town_snow"
        for row, (yb, sc_) in enumerate(((1000, 0.7), (1150, 0.85), (base + 20, 1.0))):
            x = -80 + row * 90
            while x < SQ:
                w = RNG.uniform(230, 330) * sc_
                h = RNG.uniform(260, 380) * sc_
                wall = mix((150, 140, 128) if not night else (70, 70, 86), INK, 0.12 * (2 - row))
                d.rectangle([x, yb - h, x + w, yb], fill=rgba(wall), outline=rgba(INK), width=5)
                roof = (220, 228, 240) if snow else (96, 98, 108)
                d.polygon([(x - 18, yb - h), (x + w / 2, yb - h - 130 * sc_), (x + w + 18, yb - h)], fill=rgba(roof),
                          outline=rgba(INK))
                wc = (255, 200, 120) if night else (60, 66, 90)
                d.rectangle([x + w * 0.2, yb - h * 0.62, x + w * 0.38, yb - h * 0.35], fill=rgba(wc), outline=rgba(INK), width=3)
                d.rectangle([x + w * 0.6, yb - h * 0.45, x + w * 0.8, yb], fill=rgba((80, 56, 40)), outline=rgba(INK), width=3)
                x += w + RNG.uniform(10, 40)
        grass = (200, 208, 224) if snow else ((92, 88, 84) if not night else (40, 40, 50))
        d.rectangle([0, base, SQ, SQ], fill=rgba(grass))
        # the well
        wx = SQ * 0.5
        d.ellipse([wx - 150, base + 60, wx + 150, base + 150], fill=rgba((120, 116, 110)), outline=rgba(INK), width=6)
        d.rectangle([wx - 150, base + 105, wx + 150, base + 230], fill=rgba((120, 116, 110)), outline=rgba(INK), width=6)
        for xx in (wx - 130, wx + 110):
            d.rectangle([xx, base - 120, xx + 20, base + 110], fill=rgba((90, 64, 44)), outline=rgba(INK), width=3)
        d.polygon([(wx - 190, base - 110), (wx, base - 220), (wx + 190, base - 110)], fill=rgba((90, 64, 44)), outline=rgba(INK))
        if snow:
            for _ in range(500):
                x, y = RNG.uniform(0, SQ), RNG.uniform(0, SQ)
                r = RNG.uniform(2, 6)
                d.ellipse([x - r, y - r, x + r, y + r], fill=rgba((240, 245, 255), 200))
    else:   # festival: stalls + lantern strings
        for i, x in enumerate(range(80, SQ, 360)):
            c = [(170, 50, 50), (50, 90, 170), (200, 160, 60)][i % 3]
            d.rectangle([x, 900, x + 300, base], fill=rgba((90, 60, 40)), outline=rgba(INK), width=5)
            d.polygon([(x - 20, 900), (x + 150, 760), (x + 320, 900)], fill=rgba(c), outline=rgba(INK))
    if not variant.startswith("town"):
        d.rectangle([0, base, SQ, SQ], fill=rgba(grass))
    lights = [(SQ / 2, SQ * 0.3, 1600, (255, 240, 220), 0.8)] if not night else [(SQ / 2, 900, 1300, (255, 190, 110), 1.1)]
    if variant in ("town_night", "town_snow"):
        lights = [(SQ / 2, base, 1300, (255, 180, 110), 0.9), (SQ / 2, 300, 1800, (150, 170, 230), 0.5)]
    if variant == "snow":
        lights = [(SQ / 2, base, 1100, (255, 170, 90), 1.3), (SQ / 2, 300, 1800, (160, 190, 255), 0.5)]
    mid = light_map(mid, lights, ambient=0.75 if not night else 0.45)
    if variant == "festival":
        dl = ImageDraw.Draw(mid)
        for row in range(3):
            y0 = 300 + row * 160
            pts = [(x, y0 + 60 * math.sin(x / SQ * math.pi * 3)) for x in range(0, SQ + 1, 60)]
            dl.line(pts, fill=rgba((40, 30, 30)), width=4)
            for k, (x, y) in enumerate(pts[::2]):
                c = [(255, 120, 80), (255, 210, 110), (120, 220, 255)][(k + row) % 3]
                glow(mid, c, (x - 40, y - 20, x + 40, y + 70), 20, 170)
                dl.ellipse([x - 18, y + 5, x + 18, y + 50], fill=rgba(c), outline=rgba(INK), width=3)
    fog(mid, (220, 228, 245) if not night else ((60, 70, 110) if variant == "snow" else (20, 26, 60)), 1050, 1450, 60)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


def bg_manor_ext(variant="night"):
    v = {"dawn": "dawn", "day": "day", "fire": "fire", "academy": "day", "gate_day": "day"}.get(variant, "night")
    far = sky(v)
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    manor = (24, 26, 52) if v != "day" else (100, 104, 136)
    base = 1450
    d.rectangle([200, 820, 1950, base], fill=rgba(manor))
    for x, w, h in ((200, 300, 900), (1650, 300, 950), (930, 290, 1100)):
        d.rectangle([x, base - h, x + w, base], fill=rgba(manor))
        d.polygon([(x - 30, base - h), (x + w / 2, base - h - 320), (x + w + 30, base - h)], fill=rgba(mix(manor, INK, 0.3)))
    for x in range(290, 1900, 150):
        for y in (930, 1120, 1300):
            c = (255, 210, 130) if v in ("night",) else ((255, 110, 60) if v == "fire" else (70, 80, 120))
            gothic_window(d, x, y, 50, 120, hole=False, frame=c)
    d.rectangle([0, base, SQ, SQ], fill=rgba((20, 30, 34) if v != "day" else (70, 110, 80)))
    lights = [(SQ / 2, 1100, 1300, (255, 200, 130) if v == "night" else (255, 90, 50), 0.6 if v != "day" else 0.2)]
    mid = light_map(mid, lights, ambient=0.55 if v != "day" else 0.85)
    if v == "fire":
        dd = ImageDraw.Draw(mid)
        flames(dd, 1500, 2000, 1000, 600, 6, 5)
        glow(mid, FIRE, (1300, 500, 2200, 1500), 120, 170)
    fog(mid, (18, 20, 50), 1250, 1650, 120)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    if variant == "academy":
        dd = ImageDraw.Draw(mid)
        for i, x in enumerate((260, 520, 1000, 1240, 1700, 1900)):
            c = [(40, 60, 150), (150, 30, 40), (232, 184, 90)][i % 3]
            dd.polygon([(x, 560), (x + 70, 560), (x + 70, 900), (x + 35, 860), (x, 900)], fill=rgba(c), outline=rgba(INK))
    if variant in ("gate_day", "gate_night", "night", "dawn"):
        for x in range(0, SQ, 140):          # iron gate bars in the foreground
            fd.rectangle([x, 900, x + 22, SQ], fill=rgba((8, 8, 14)))
            fd.polygon([(x - 14, 900), (x + 11, 840), (x + 36, 900)], fill=rgba((8, 8, 14)))
        fd.rectangle([0, 1080, SQ, 1110], fill=rgba((8, 8, 14)))
    return far, mid, fg


def bg_modern():
    far = vgrad((8, 10, 24), (30, 30, 60))
    d0 = ImageDraw.Draw(far)
    for _ in range(140):     # city lights through the window
        x, y = RNG.uniform(1200, 1900), RNG.uniform(700, 1200)
        d0.rectangle([x, y, x + 8, y + 12], fill=rgba((255, 210, 120), 230))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    d.rectangle([0, 0, SQ, SQ], fill=rgba((34, 36, 60)))
    d.rectangle([1200, 650, 1900, 1250], fill=(0, 0, 0, 0), outline=rgba(INK), width=10)
    d.line([(1550, 650), (1550, 1250)], fill=rgba((30, 30, 50)), width=10)
    for row in range(4):     # bookshelf full of novels
        y = 500 + row * 200
        d.rectangle([200, y, 900, y + 16], fill=rgba((70, 50, 40)))
        for k in range(16):
            c = [(120, 40, 60), (40, 90, 150), (61, 232, 255), (232, 184, 90)][k % 4]
            d.rectangle([215 + k * 42, y - 150 + (k % 3) * 12, 248 + k * 42, y], fill=rgba(mix(c, INK, 0.4)), outline=rgba(INK), width=2)
    d.rectangle([0, 1500, SQ, SQ], fill=rgba((26, 24, 36)))
    d.rectangle([300, 1380, 1300, 1560], fill=rgba((60, 64, 100)), outline=rgba(INK), width=6)   # bed
    mid = light_map(mid, [(1100, 1350, 600, (120, 200, 255), 1.4), (1550, 950, 600, (120, 140, 220), 0.6)], 0.4)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


def bg_library(variant="night"):
    """Manor library (night) / the impossible Archive of Drafts (archive, archive_red)."""
    arch = variant.startswith("archive")
    red = variant == "archive_red"
    goldv = variant == "archive_gold"
    restricted = variant == "restricted"
    far = vgrad((8, 10, 26), (24, 30, 70)) if not red else vgrad((30, 6, 12), (90, 16, 24))
    if goldv:
        far = vgrad((30, 22, 8), (90, 70, 30))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    wall = (36, 30, 44) if not red else (54, 22, 30)
    d.rectangle([0, 0, SQ, SQ], fill=rgba(wall))
    cols = [(120, 40, 50), (40, 70, 130), (90, 100, 60), (150, 120, 70), (70, 50, 110)]
    rng = np.random.default_rng(21)
    if arch:
        # endless shelves converging to a bright vanishing point
        vx, vy = SQ / 2, SQ * 0.42
        d.polygon([(SQ * 0.4, 0), (SQ * 0.6, 0), (vx + 40, vy), (vx - 40, vy)], fill=(0, 0, 0, 0))
        for side in (-1, 1):
            for k in range(18):
                y0 = k * 120
                x_near = SQ / 2 + side * SQ * 0.5
                x_far = vx + side * 60
                t0, t1 = k / 18, (k + 1) / 18
                ya, yb = y0 * 0.6 + vy * 0.4 * 0, y0 + 110
                d.polygon([(x_near, y0), (x_far, vy - 300 + y0 * 0.3), (x_far, vy - 300 + (y0 + 100) * 0.3),
                           (x_near, y0 + 100)], fill=rgba(mix(wall, INK, 0.3)))
                for j in range(26):
                    u = j / 26
                    xa = x_near + (x_far - x_near) * u
                    xb = x_near + (x_far - x_near) * (u + 0.03)
                    ya_ = y0 + (vy - 300 + y0 * 0.3 - y0) * u
                    c = cols[(j + k) % len(cols)]
                    if red:
                        c = mix(c, (200, 30, 40), 0.45)
                    if goldv:
                        c = mix(c, (232, 184, 90), 0.5)
                    d.polygon([(xa, ya_ + 10 * (1 - u)), (xb, ya_ + 10 * (1 - u)), (xb, ya_ + 95 * (1 - u * 0.7)),
                               (xa, ya_ + 95 * (1 - u * 0.7))], fill=rgba(c))
        d.rectangle([0, SQ * 0.78, SQ, SQ], fill=rgba(mix(wall, INK, 0.5)))
        lc = (255, 60, 60) if red else ((255, 210, 120) if goldv else (120, 200, 255))
        lights = [(vx, vy, 700, lc, 1.8),
                  (vx, SQ * 0.9, 1000, (90, 120, 220) if not (red or goldv) else mix(lc, (0, 0, 0), 0.3), 0.7)]
        mid = light_map(mid, lights, ambient=0.4)
        glow(mid, FIRE if red else (GOLD if goldv else CYAN), (vx - 380, vy - 300, vx + 380, vy + 300), 90, 200)
        fog(mid, (120, 20, 30) if red else ((120, 90, 30) if goldv else (40, 60, 120)), int(vy - 200), int(vy + 500), 130)
    else:
        for row in range(8):
            y = 260 + row * 190
            d.rectangle([60, y, SQ - 60, y + 22], fill=rgba((70, 48, 36)), outline=rgba(INK), width=3)
            x = 80
            while x < SQ - 100:
                w = rng.integers(30, 60)
                h = rng.integers(110, 165)
                d.rectangle([x, y - h, x + w, y], fill=rgba(cols[rng.integers(0, len(cols))]), outline=rgba(INK), width=2)
                x += w + rng.integers(2, 8)
        for x in (40, 700, 1380, 2040):
            d.rectangle([x, 0, x + 70, SQ], fill=rgba((58, 40, 32)), outline=rgba(INK), width=5)
        d.rectangle([0, 1750, SQ, SQ], fill=rgba((40, 28, 26)))
        d.rectangle([700, 1500, 1450, 1580], fill=rgba((80, 56, 40)), outline=rgba(INK), width=6)
        candle(d, 1000, 1500, 1.3, d)
        if restricted:   # chained shelves, colder, darker
            dch = ImageDraw.Draw(mid)
            for row in range(8):
                y = 260 + row * 190 - 70
                dch.line([(60, y), (SQ - 60, y + 20)], fill=rgba((150, 150, 160)), width=10)
                for k in range(0, SQ, 60):
                    dch.ellipse([k, y + k * 20 / SQ - 8, k + 30, y + k * 20 / SQ + 8], outline=rgba((120, 120, 130)), width=4)
        mid = light_map(mid, [(1000, 1380, 800, (255, 190, 110), 1.5 if not restricted else 0.6),
                              (SQ / 2, 600, 1200, (100, 120, 220), 0.4 if not restricted else 0.9)],
                        ambient=0.3 if not restricted else 0.22)
        glow(mid, (255, 200, 120), (880, 1250, 1120, 1460), 40, 160)
        fog(mid, (16, 14, 30), 1400, SQ, 120)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.rectangle([-40, 0, 110, SQ], fill=rgba((10, 8, 14)))
    fd.rectangle([SQ - 110, 0, SQ + 40, SQ], fill=rgba((10, 8, 14)))
    return far, mid, fg


def bg_tower(variant="day"):
    """Windy tower roof: sky, distant academy spires, stone parapet in the foreground."""
    night = variant == "night"
    far = sky("night" if night else "day")
    d0 = ImageDraw.Draw(far)
    for i in range(0 if night else 7):     # clouds
        x, y = RNG.uniform(0, SQ), RNG.uniform(150, 900)
        for k in range(5):
            r = RNG.uniform(80, 160)
            d0.ellipse([x + k * 90 - r, y - r * 0.5, x + k * 90 + r, y + r * 0.5], fill=(240, 244, 252, 210))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    for x, h in ((200, 600), (520, 820), (1500, 760), (1850, 640)):     # distant spires
        d.rectangle([x, 1500 - h, x + 120, 1500], fill=rgba((150, 160, 190)))
        d.polygon([(x - 20, 1500 - h), (x + 60, 1500 - h - 220), (x + 140, 1500 - h)], fill=rgba((90, 110, 170)))
    d.rectangle([0, 1500, SQ, SQ], fill=rgba((120, 118, 130)))          # roof floor
    for i in range(0, SQ, 160):
        d.line([(i, 1500), (SQ / 2 + (i - SQ / 2) * 2.4, SQ)], fill=rgba((96, 94, 106)), width=5)
    if night:
        mid = light_map(mid, [(SQ * 0.72, SQ * 0.22, 1600, (120, 150, 240), 0.8)], ambient=0.4)
        fog(mid, (20, 26, 60), 1000, 1550, 110)
    else:
        mid = light_map(mid, [(SQ * 0.3, SQ * 0.2, 1800, (255, 240, 220), 0.9)], ambient=0.75)
        fog(mid, (220, 228, 245), 1000, 1550, 120)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.rectangle([0, 1440, SQ, 1510], fill=rgba((150, 146, 156)), outline=rgba(INK), width=8)    # parapet
    for x in range(0, SQ, 220):
        fd.rectangle([x, 1510, x + 120, SQ], fill=rgba((136, 132, 144)), outline=rgba(INK), width=6)
    return far, mid, fg


def bg_carriage(variant="day"):
    far = sky("day")
    d0 = ImageDraw.Draw(far)
    for x in range(0, SQ, 90):       # passing trees (motion streaks in the window)
        d0.rectangle([x, 900, x + 40, 1300], fill=(60, 110, 70, 255))
    d0.rectangle([0, 1250, SQ, SQ], fill=(90, 140, 90, 255))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    d.rectangle([0, 0, SQ, SQ], fill=rgba((90, 40, 44)))                 # velvet interior
    for x in range(0, SQ, 140):
        d.line([(x, 0), (x, SQ)], fill=rgba((76, 32, 36)), width=6)
    d.rounded_rectangle([500, 520, 1650, 1250], 60, fill=(0, 0, 0, 0), outline=rgba(GOLD), width=18)
    d.rectangle([0, 1500, SQ, SQ], fill=rgba((60, 26, 30)))
    mid = light_map(mid, [(1075, 880, 1100, (255, 240, 220), 1.0)], ambient=0.55)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


def bg_belltower(variant="day"):
    sunset = "sunset" in variant
    broken = "broken" in variant
    far = vgrad((70, 30, 60), (255, 120, 60)) if sunset else sky("day")
    if sunset:
        glow(far, (255, 170, 90), (SQ * 0.55, SQ * 0.35, SQ * 1.05, SQ * 0.85), 120, 220)
        dd = ImageDraw.Draw(far)
        dd.ellipse([SQ * 0.68, SQ * 0.5, SQ * 0.88, SQ * 0.7], fill=(255, 200, 120, 255))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    stone = (110, 96, 100) if not sunset else (70, 46, 60)
    tx0, tx1 = SQ * 0.36, SQ * 0.64
    top = 470 if not broken else 760
    d.rectangle([tx0, top + 260, tx1, SQ], fill=rgba(stone), outline=rgba(INK), width=8)
    for y in range(top + 300, SQ, 120):
        d.line([(tx0, y), (tx1, y)], fill=rgba(mix(stone, INK, 0.3)), width=4)
    if not broken:
        d.rectangle([tx0 - 30, top + 170, tx1 + 30, top + 260], fill=rgba(mix(stone, INK, 0.2)), outline=rgba(INK), width=8)
        d.polygon([(tx0 - 60, top + 170), (SQ / 2, top - 160), (tx1 + 60, top + 170)], fill=rgba(mix(stone, INK, 0.45)),
                  outline=rgba(INK))
        bx, by = SQ / 2, top + 450
        d.rectangle([bx - 190, by - 160, bx + 190, by + 230], fill=rgba((20, 16, 24)))      # bell chamber
        d.polygon([(bx - 110, by + 160), (bx - 70, by - 90), (bx, by - 120), (bx + 70, by - 90), (bx + 110, by + 160)],
                  fill=rgba((190, 140, 60)), outline=rgba(INK))
        d.ellipse([bx - 20, by + 140, bx + 20, by + 185], fill=rgba((120, 80, 30)))
    else:
        for k in range(12):
            x = tx0 + RNG.uniform(-200, 600)
            y = top + 200 + RNG.uniform(0, 200)
            d.polygon([(x, y), (x + 90, y - 40), (x + 160, y + 30), (x + 50, y + 70)], fill=rgba(stone), outline=rgba(INK))
    # vines
    for k in range(9):
        x = tx0 + RNG.uniform(0, tx1 - tx0)
        pts = [(x + 30 * math.sin(i * 0.8), top + 300 + i * 90) for i in range(12)]
        d.line(pts, fill=rgba((40, 90, 50) if not sunset else (30, 50, 30)), width=8)
    d.rectangle([0, SQ * 0.72, SQ, SQ], fill=rgba((60, 90, 60) if not sunset else (40, 26, 30)))
    lights = [(SQ * 0.75, SQ * 0.6, 1400, (255, 150, 80), 1.4)] if sunset else [(SQ * 0.3, SQ * 0.2, 1600, (255, 240, 220), 0.8)]
    mid = light_map(mid, lights, ambient=0.5 if sunset else 0.75)
    fog(mid, (120, 50, 60) if sunset else (220, 228, 245), int(SQ * 0.65), int(SQ * 0.9), 110)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    leaf = (30, 30, 40) if sunset else (40, 70, 50)
    fd.ellipse([-300, SQ * 0.7, 420, SQ * 1.1], fill=rgba(leaf))
    fd.ellipse([SQ - 420, SQ * 0.72, SQ + 300, SQ * 1.1], fill=rgba(leaf))
    return far, mid, fg


def bg_system(variant=""):
    far = vgrad((2, 8, 30), (6, 40, 90))
    d0 = ImageDraw.Draw(far)
    for _ in range(300):
        x, y = RNG.uniform(0, SQ), RNG.uniform(0, SQ * 0.6)
        d0.rectangle([x, y, x + 3, y + 3], fill=rgba(CYAN, int(RNG.uniform(80, 220))))
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    hy = SQ * 0.62
    for k in range(-20, 21):
        d.line([(SQ / 2 + k * 40, hy), (SQ / 2 + k * 260, SQ)], fill=rgba(CYAN, 160), width=3)
    for i in range(1, 14):
        y = hy + (SQ - hy) * (i / 14) ** 1.7
        d.line([(0, y), (SQ, y)], fill=rgba(CYAN, 140), width=3)
    glow(mid, CYAN, (SQ * 0.2, hy - 300, SQ * 0.8, hy + 200), 120, 160)
    # floating panels
    for x, y, w, h in ((260, 520, 360, 220), (1540, 460, 380, 240), (420, 1000, 260, 160), (1500, 980, 300, 180)):
        d.rounded_rectangle([x, y, x + w, y + h], 16, fill=(8, 30, 60, 180), outline=rgba(CYAN), width=4)
        for j in range(4):
            d.rectangle([x + 24, y + 30 + j * 40, x + w * (0.4 + 0.12 * j), y + 44 + j * 40], fill=rgba(CYAN, 150))
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


BUILDERS = {
    "belltower": bg_belltower, "system": bg_system,
    "tower": bg_tower, "carriage": bg_carriage,
    "library": bg_library,
    "room": bg_room, "corridor": bg_corridor, "hall": bg_hall, "garden": bg_garden,
    "manor_ext": bg_manor_ext, "modern": bg_modern, "draft": bg_draft,
}


@lru_cache(maxsize=32)
def layers(kind, variant=""):
    """(far, mid, fg) RGBA SQxSQ, cached on disk."""
    base = CACHE / "bg"
    base.mkdir(parents=True, exist_ok=True)
    names = [base / f"{kind}_{variant}_{k}.png" for k in ("far", "mid", "fg")]
    ai = CACHE / "bg_ai" / f"{kind}_{variant}.png"
    if ai.exists():          # anime pass (episode 13+): AI-painted background as the far plate
        return ai_layers(str(ai))
    if all(p.exists() for p in names):
        return tuple(Image.open(p).convert("RGBA") for p in names)
    fn = BUILDERS[kind]
    res = fn(variant) if variant else fn()
    for im, p in zip(res, names):
        _tmp = str(p) + f'.{__import__("os").getpid()}.tmp.png'
        im.save(_tmp)
        __import__('os').replace(_tmp, p)
    return res


from functools import lru_cache as _lru


@_lru(maxsize=6)
def ai_layers(path):
    """AI plate (16:9) -> SQxSQ far layer; edges extended with a blurred mirror. Mid gets soft light
    shafts + floor haze for depth, fg stays empty so characters sit in the painting."""
    src = Image.open(path).convert("RGB")
    W = SQ
    H = int(SQ * src.height / src.width)
    plate = src.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    far = plate.resize((W, SQ), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    far.paste(plate, (0, (SQ - H) // 2))
    far = far.convert("RGBA")
    mid = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    fog(mid, (255, 240, 220), (SQ + H) // 2 - 160, (SQ + H) // 2 + 40, 40)
    fg = Image.new("RGBA", (SQ, SQ), (0, 0, 0, 0))
    return far, mid, fg


def composite(kind, variant=""):
    far, mid, fg = layers(kind, variant)
    out = far.copy()
    out.alpha_composite(mid)
    out.alpha_composite(fg)
    return out


if __name__ == "__main__":
    combos = [("room", "servant"), ("room", "kitchen"), ("room", "office"), ("corridor", "night"),
              ("corridor", "day"), ("corridor", "fire"), ("hall", "night"), ("hall", "fire"),
              ("garden", "day"), ("garden", "night"), ("manor_ext", "night"), ("modern", "")]
    sheet = Image.new("RGB", (480 * 4, 270 * 3))
    for i, (k, v) in enumerate(combos):
        im = composite(k, v).crop((0, (SQ - 1210) // 2, SQ, (SQ + 1210) // 2)).resize((480, 270))
        sheet.paste(im.convert("RGB"), ((i % 4) * 480, (i // 4) * 270))
    sheet.save(CACHE / "bg_sheet.png")
    print("ok")
