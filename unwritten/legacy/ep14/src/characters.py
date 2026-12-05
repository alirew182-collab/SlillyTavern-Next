"""Code-drawn manhwa busts: bold ink outlines, cel shading, big eyes with highlights,
4 expressions x 3 mouth shapes x blink, plus a coloured rim light. All original designs."""
import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

from common import CACHE, INK, SKIN

CW, CH = 900, 1100      # bust canvas (1x)
S = 2                   # supersampling
EXPRS = ("calm", "shock", "angry", "smirk")

DESIGN = {
    "Kai": dict(hair=(44, 38, 58), hair_hi=(84, 108, 160), eye=(70, 190, 235),
                outfit="tailcoat", cloth=(26, 28, 38), cloth2=(236, 236, 242),
                accent=(40, 44, 70), rim=(61, 232, 255), hairstyle="messy", skin=SKIN),
    "KaiCasual": dict(hair=(44, 38, 58), hair_hi=(84, 108, 160), eye=(70, 190, 235),
                      outfit="hoodie", cloth=(52, 62, 96), cloth2=(200, 205, 220),
                      accent=(61, 232, 255), rim=(61, 232, 255), hairstyle="messy", skin=SKIN),
    "Lucien": dict(hair=(238, 212, 150), hair_hi=(255, 240, 205), eye=(90, 140, 255),
                   outfit="jacket", cloth=(38, 66, 150), cloth2=(232, 184, 90),
                   accent=(232, 184, 90), rim=(232, 184, 90), hairstyle="neat", skin=SKIN),
    "Varn": dict(hair=(16, 16, 24), hair_hi=(60, 56, 80), eye=(255, 60, 50),
                 outfit="cloak", cloth=(18, 18, 28), cloth2=(140, 24, 30),
                 accent=(232, 184, 90), rim=(255, 77, 61), hairstyle="long", skin=(228, 206, 196),
                 glow_eyes=True),
    "Elsa": dict(hair=(64, 42, 38), hair_hi=(110, 80, 70), eye=(150, 162, 186),
                 outfit="maid", cloth=(22, 22, 32), cloth2=(238, 238, 244),
                 accent=(238, 238, 244), rim=(200, 220, 255), hairstyle="bun", skin=SKIN,
                 female=True),
    "Tobias": dict(hair=(186, 104, 58), hair_hi=(226, 150, 96), eye=(120, 190, 120),
                   outfit="vest", cloth=(108, 70, 46), cloth2=(236, 232, 222),
                   accent=(70, 46, 30), rim=(232, 184, 90), hairstyle="short", skin=SKIN),
    "Editor": dict(hair=(120, 50, 40), hair_hi=(170, 80, 60), eye=(255, 50, 60),
                   outfit="cloak", cloth=(26, 18, 22), cloth2=(170, 20, 30),
                   accent=(255, 77, 61), rim=(255, 77, 61), hairstyle="short", skin=(226, 204, 194),
                   glow_eyes=True),
    "Mira": dict(hair=(226, 230, 244), hair_hi=(255, 255, 255), eye=(140, 180, 255),
                 outfit="cloak", cloth=(214, 224, 244), cloth2=(110, 140, 200),
                 accent=(232, 184, 90), rim=(180, 210, 255), hairstyle="long", skin=SKIN, female=True),
    "Seren": dict(hair=(30, 34, 70), hair_hi=(232, 184, 90), eye=(232, 184, 90),
                  outfit="jacket", cloth=(30, 40, 92), cloth2=(232, 184, 90), accent=(232, 184, 90),
                  rim=(255, 214, 120), hairstyle="long", skin=SKIN, female=True),
    "Corvin": dict(hair=(170, 170, 180), hair_hi=(220, 220, 230), eye=(220, 160, 60),
                   outfit="cloak", cloth=(64, 30, 84), cloth2=(232, 184, 90), accent=(232, 184, 90),
                   rim=(190, 140, 255), hairstyle="short", skin=(230, 200, 180), beard=True),
    "CorvinEditor": dict(hair=(170, 170, 180), hair_hi=(220, 220, 230), eye=(255, 50, 60),
                         outfit="cloak", cloth=(64, 30, 84), cloth2=(170, 20, 30), accent=(255, 77, 61),
                         rim=(255, 77, 61), hairstyle="short", skin=(220, 196, 186), beard=True, glow_eyes=True),
    "Dorian": dict(hair=(170, 60, 30), hair_hi=(230, 120, 60), eye=(255, 140, 60),
                   outfit="jacket", cloth=(120, 28, 38), cloth2=(232, 184, 90), accent=(232, 184, 90),
                   rim=(255, 140, 80), hairstyle="messy", skin=SKIN),
    "Finn": dict(hair=(140, 100, 60), hair_hi=(190, 150, 100), eye=(120, 200, 130),
                 outfit="jacket", cloth=(36, 50, 100), cloth2=(200, 205, 220), accent=(200, 205, 220),
                 rim=(140, 230, 150), hairstyle="short", skin=SKIN),
    "Celia": dict(hair=(236, 210, 140), hair_hi=(255, 240, 190), eye=(110, 200, 150),
                  outfit="cloak", cloth=(240, 238, 232), cloth2=(214, 176, 80), accent=(232, 184, 90),
                  rim=(255, 230, 150), hairstyle="long", skin=SKIN, female=True),
    "Hollow": dict(hair=(30, 30, 36), hair_hi=(70, 70, 80), eye=(240, 240, 240),
                   outfit="cloak", cloth=(26, 26, 32), cloth2=(60, 60, 70), accent=(120, 120, 130),
                   rim=(200, 200, 210), hairstyle="long", skin=(190, 186, 180), scribble=True),
    "HollowKing": dict(hair=(18, 18, 24), hair_hi=(60, 60, 74), eye=(250, 250, 255),
                       outfit="cloak", cloth=(20, 20, 26), cloth2=(70, 66, 80), accent=(214, 176, 80),
                       rim=(220, 220, 235), hairstyle="long", skin=(176, 172, 168), scribble=True),
    "Aria": dict(hair=(150, 44, 40), hair_hi=(210, 90, 70), eye=(120, 160, 210),
                 outfit="armor", cloth=(150, 156, 172), cloth2=(96, 102, 120), accent=(200, 210, 230),
                 rim=(200, 215, 235), hairstyle="long", skin=SKIN, female=True),
    "Rook": dict(hair=(24, 60, 70), hair_hi=(60, 140, 150), eye=(240, 170, 60),
                 outfit="vest", cloth=(70, 44, 100), cloth2=(225, 210, 170), accent=(232, 184, 90),
                 rim=(200, 140, 255), hairstyle="messy", skin=(226, 190, 160)),
    "Cassius": dict(hair=(52, 30, 74), hair_hi=(150, 104, 200), eye=(196, 130, 255),
                    outfit="jacket", cloth=(128, 20, 40), cloth2=(232, 184, 90), accent=(232, 184, 90),
                    rim=(255, 130, 150), hairstyle="neat", skin=SKIN),
    "Bram": dict(hair=(150, 140, 130), hair_hi=(200, 192, 180), eye=(120, 150, 170),
                 outfit="armor", cloth=(70, 78, 96), cloth2=(40, 44, 56), accent=(200, 200, 210),
                 rim=(170, 200, 240), hairstyle="short", skin=(214, 180, 156), beard=True),
    "Hal": dict(hair=(226, 226, 220), hair_hi=(255, 255, 250), eye=(200, 170, 90),
                outfit="cloak", cloth=(56, 66, 52), cloth2=(150, 118, 74), accent=(200, 170, 90),
                rim=(230, 200, 120), hairstyle="long", skin=(212, 176, 150), beard=True),
    "Pip": dict(hair=(34, 84, 96), hair_hi=(90, 180, 190), eye=(240, 170, 60),
                outfit="vest", cloth=(40, 30, 34), cloth2=(236, 226, 206), accent=(200, 40, 50),
                rim=(120, 230, 230), hairstyle="bun", skin=(226, 190, 160), female=True),
    "Odile": dict(hair=(20, 18, 26), hair_hi=(190, 190, 205), eye=(170, 60, 200),
                  outfit="cloak", cloth=(96, 14, 30), cloth2=(232, 184, 90), accent=(232, 184, 90),
                  rim=(255, 90, 140), hairstyle="long", skin=(236, 214, 206), female=True),
    "Vesper": dict(hair=(214, 214, 226), hair_hi=(255, 255, 255), eye=(150, 90, 230),
                  outfit="cloak", cloth=(26, 40, 36), cloth2=(120, 200, 170), accent=(120, 200, 170),
                  rim=(140, 255, 210), hairstyle="long", skin=(232, 210, 198), female=True, age=64, streak=(20, 30, 28)),
    "DraftLucien": dict(hair=(206, 206, 212), hair_hi=(250, 250, 252), eye=(255, 50, 60),
                        outfit="jacket", cloth=(40, 40, 48), cloth2=(170, 170, 180), accent=(200, 200, 210),
                        rim=(255, 77, 61), hairstyle="neat", skin=(222, 216, 210), glow_eyes=True, scribble=True),
    "Queen": dict(hair=(238, 212, 150), hair_hi=(255, 244, 214), eye=(90, 140, 255),
                  outfit="cloak", cloth=(38, 56, 130), cloth2=(232, 184, 90), accent=(232, 184, 90),
                  rim=(200, 220, 255), hairstyle="long", skin=SKIN, female=True),
    "Guard": dict(hair=(120, 126, 140), hair_hi=(170, 176, 190), eye=(110, 100, 90),
                  outfit="armor", cloth=(110, 116, 132), cloth2=(80, 84, 98),
                  accent=(232, 184, 90), rim=(200, 210, 230), hairstyle="helmet", skin=SKIN),
}


def P(*pts):
    return [(x * S, y * S) for x, y in pts]


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def poly(d, pts, fill, outline=INK, w=5):
    d.polygon(P(*pts), fill=fill)
    if outline:
        q = P(*pts)
        d.line(q + [q[0]], fill=outline, width=w * S, joint="curve")


def ellipse(d, box, fill, outline=INK, w=4):
    x0, y0, x1, y1 = box
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
              outline=outline, width=w * S if outline else 0)


def curve(d, pts, fill=INK, w=4):
    d.line(P(*pts), fill=fill, width=w * S, joint="curve")


def bez(p0, p1, p2, n=12):
    out = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        out.append((x, y))
    return out


# ---------------------------------------------------------------------------
# body
# ---------------------------------------------------------------------------
def draw_body(d, g):
    c, c2, acc = g["cloth"], g["cloth2"], g["accent"]
    o = g["outfit"]
    # neck
    poly(d, [(395, 560), (505, 560), (512, 720), (388, 720)], g["skin"], w=4)
    poly(d, [(395, 600), (505, 600), (505, 640), (395, 660)], shade(g["skin"], 0.78), outline=None)
    if o == "hoodie":
        poly(d, [(70, 1100), (110, 800), (300, 700), (450, 730), (600, 700), (790, 800), (830, 1100)], c, w=6)
        poly(d, [(300, 700), (380, 640), (450, 700), (520, 640), (600, 700), (450, 780)], shade(c, 0.75), w=5)
        curve(d, [(420, 760), (410, 900)], c2, 5)
        curve(d, [(480, 760), (490, 900)], c2, 5)
        poly(d, [(330, 960), (570, 960), (600, 1100), (300, 1100)], shade(c, 0.85), w=4)
        poly(d, [(120, 800), (260, 730), (230, 1100), (70, 1100)], shade(c, 0.62), outline=None)
        return
    if o == "cloak":
        # tall cloak with high collar, red lining
        poly(d, [(40, 1100), (110, 760), (300, 660), (450, 700), (600, 660), (790, 760),
                 (860, 1100)], c, w=6)
        poly(d, [(300, 660), (250, 470), (340, 520), (400, 700)], g["cloth2"], w=5)
        poly(d, [(600, 660), (650, 470), (560, 520), (500, 700)], g["cloth2"], w=5)
        poly(d, [(400, 700), (450, 760), (500, 700), (500, 1100), (400, 1100)], (30, 30, 44), w=4)
        for y in (800, 880, 960):
            ellipse(d, (440, y, 460, y + 20), acc, w=2)
        poly(d, [(110, 760), (180, 1100), (40, 1100)], shade(c, 0.6), outline=None)
    elif o == "armor":
        poly(d, [(80, 1100), (130, 760), (330, 690), (570, 690), (770, 760), (820, 1100)], c, w=6)
        poly(d, [(130, 760), (330, 690), (360, 760), (160, 840)], c2, w=4)
        poly(d, [(770, 760), (570, 690), (540, 760), (740, 840)], c2, w=4)
        curve(d, [(450, 720), (450, 1100)], shade(c, 0.6), w=5)
    else:
        # shoulders / jacket
        poly(d, [(70, 1100), (120, 790), (330, 690), (450, 720), (570, 690), (780, 790),
                 (830, 1100)], c, w=6)
        # shirt / collar V
        poly(d, [(370, 700), (450, 900), (530, 700), (510, 690), (450, 760), (390, 690)], c2, w=4)
        if o == "tailcoat":
            poly(d, [(330, 690), (450, 900), (380, 1100), (250, 1100), (300, 820)], shade(c, 1.25), w=5)
            poly(d, [(570, 690), (450, 900), (520, 1100), (650, 1100), (600, 820)], shade(c, 1.25), w=5)
            poly(d, [(415, 730), (450, 745), (485, 730), (485, 770), (450, 755), (415, 770)], acc, w=3)
            for y in (930, 1000):
                ellipse(d, (440, y, 460, y + 20), (200, 200, 210), w=2)
        elif o == "jacket":
            poly(d, [(330, 690), (450, 900), (400, 1100), (260, 1100)], shade(c, 1.2), w=5)
            poly(d, [(570, 690), (450, 900), (500, 1100), (640, 1100)], shade(c, 1.2), w=5)
            curve(d, [(330, 690), (450, 900), (570, 690)], acc, w=6)
            for y in (930, 990, 1050):
                ellipse(d, (438, y, 462, y + 24), acc, w=2)
            # epaulettes
            poly(d, [(150, 780), (300, 715), (320, 760), (175, 820)], acc, w=4)
            poly(d, [(750, 780), (600, 715), (580, 760), (725, 820)], acc, w=4)
        elif o == "maid":
            poly(d, [(330, 690), (450, 760), (570, 690), (600, 760), (450, 820), (300, 760)], c2, w=5)
            poly(d, [(360, 860), (540, 860), (580, 1100), (320, 1100)], c2, w=5)
            ellipse(d, (430, 760, 470, 800), (30, 30, 40), w=3)
        elif o == "vest":
            poly(d, [(330, 690), (450, 900), (410, 1100), (290, 1100), (310, 800)], g["cloth"], w=5)
            poly(d, [(570, 690), (450, 900), (490, 1100), (610, 1100), (590, 800)], g["cloth"], w=5)
            poly(d, [(120, 790), (300, 720), (300, 1100), (70, 1100)], c2, w=5)
            poly(d, [(780, 790), (600, 720), (600, 1100), (830, 1100)], c2, w=5)
        # cel shadow on the left side of the torso
        poly(d, [(120, 790), (260, 730), (230, 1100), (70, 1100)], shade(c, 0.62), outline=None)


# ---------------------------------------------------------------------------
# hair (back layer and front layer)
# ---------------------------------------------------------------------------
def hair_back(d, g):
    hs = g["hairstyle"]
    h = g["hair"]
    if hs == "long":
        poly(d, [(250, 260), (200, 560), (230, 800), (330, 700), (450, 160), (570, 700),
                 (670, 800), (700, 560), (650, 260)], h, w=5)
    elif hs == "bun":
        ellipse(d, (380, 70, 520, 200), h, w=5)
        poly(d, [(270, 300), (280, 520), (330, 480), (450, 190), (570, 480), (620, 520),
                 (630, 300)], h, w=5)
    elif hs == "helmet":
        pass
    else:
        poly(d, [(270, 300), (262, 520), (320, 470), (450, 170), (580, 470), (638, 520),
                 (630, 300)], h, w=5)


def hair_front(d, g):
    hs = g["hairstyle"]
    h, hi = g["hair"], g["hair_hi"]
    if hs == "messy":
        pts = [(268, 380), (250, 250), (300, 170), (360, 120), (450, 100), (550, 118), (620, 170),
               (660, 260), (640, 390), (610, 300), (585, 360), (560, 280), (520, 345), (490, 270),
               (450, 350), (420, 270), (380, 345), (350, 280), (320, 370), (300, 300)]
        poly(d, pts, h, w=6)
        for a, b, c_ in (((360, 140), (420, 120), (470, 250)), ((520, 130), (570, 160), (560, 260))):
            curve(d, bez(a, b, c_), hi, w=6)
        # strands sticking up
        poly(d, [(430, 104), (400, 40), (470, 98)], h, w=5)
        poly(d, [(520, 112), (580, 60), (560, 140)], h, w=5)
    elif hs == "neat":
        pts = [(265, 400), (258, 260), (320, 160), (450, 118), (580, 160), (642, 260), (635, 400),
               (600, 320), (560, 360), (520, 300), (470, 360), (430, 300), (380, 360), (330, 310),
               (300, 380)]
        poly(d, pts, h, w=6)
        curve(d, bez((330, 170), (430, 130), (520, 220)), hi, w=7)
        curve(d, bez((560, 180), (610, 230), (610, 320)), hi, w=5)
    elif hs == "long":
        pts = [(268, 360), (262, 240), (330, 150), (450, 118), (570, 150), (638, 240), (632, 360),
               (590, 260), (470, 200), (440, 240), (380, 210), (310, 290)]
        poly(d, pts, h, w=6)
        curve(d, bez((360, 170), (450, 140), (560, 190)), hi, w=5)
        # a strand falling over the face
        poly(d, [(470, 200), (520, 380), (505, 470), (490, 360), (450, 230)], g.get("streak", h), w=4)
    elif hs == "bun":
        pts = [(272, 380), (268, 250), (340, 170), (450, 150), (560, 170), (632, 250), (628, 380),
               (590, 280), (450, 240), (310, 280)]
        poly(d, pts, h, w=6)
        curve(d, bez((330, 200), (450, 170), (570, 200)), hi, w=5)
    elif hs == "short":
        pts = [(270, 370), (262, 250), (330, 160), (450, 135), (570, 160), (638, 250), (630, 370),
               (600, 300), (540, 330), (500, 270), (440, 320), (390, 270), (330, 320), (300, 300)]
        poly(d, pts, h, w=6)
        curve(d, bez((350, 180), (440, 150), (520, 200)), hi, w=5)
    elif hs == "helmet":
        poly(d, [(250, 420), (250, 230), (330, 140), (450, 110), (570, 140), (650, 230), (650, 420),
                 (600, 420), (600, 300), (300, 300), (300, 420)], h, w=6)
        poly(d, [(280, 300), (620, 300), (620, 340), (280, 340)], g["hair_hi"], w=4)


# ---------------------------------------------------------------------------
# face
# ---------------------------------------------------------------------------
FACE = [(275, 330), (285, 450), (330, 540), (400, 600), (450, 615), (500, 600), (570, 540),
        (615, 450), (625, 330), (600, 220), (450, 170), (300, 220)]


def eye(d, cx, cy, side, expr, blink, g):
    w = 114
    hgt = {"calm": 56, "shock": 72, "angry": 42, "smirk": 38}[expr]
    if blink:
        curve(d, bez((cx - w / 2, cy), (cx, cy + 14), (cx + w / 2, cy)), INK, 6)
        return
    # sclera
    top = cy - hgt / 2
    bot = cy + hgt / 2
    inner = cx - side * w / 2
    outer = cx + side * w / 2
    if expr == "angry":
        pts = [(inner, cy - 4), (cx, top + 6), (outer, top - 4), (outer, cy + 6), (cx, bot), (inner, cy + 8)]
    elif expr == "smirk":
        pts = [(inner, cy - 2), (cx, top + 2), (outer, top + 4), (outer, cy + 8), (cx, bot + 2), (inner, cy + 8)]
    else:
        pts = [(inner, cy), (cx - side * 10, top), (outer, top + 6), (outer + side * 6, cy + 4),
               (cx, bot), (inner, cy + 6)]
    poly(d, pts, (250, 250, 255), outline=None)
    # iris + pupil
    r = {"shock": 20, "calm": 30, "angry": 26, "smirk": 26}[expr]
    ix = cx + side * 4
    iy = cy + 2
    ellipse(d, (ix - r, iy - r - 4, ix + r, iy + r + 4), g["eye"], outline=INK, w=3)
    ellipse(d, (ix - r * 0.55, iy - r * 0.6, ix + r * 0.55, iy + r * 0.6), shade(g["eye"], 0.35),
            outline=None)
    if g.get("glow_eyes"):
        ellipse(d, (ix - r * 0.35, iy - r * 0.4, ix + r * 0.35, iy + r * 0.4), (255, 150, 120), outline=None)
    # highlights
    ellipse(d, (ix - r * 0.6, iy - r * 0.8, ix - r * 0.05, iy - r * 0.2), (255, 255, 255), outline=None)
    ellipse(d, (ix + r * 0.25, iy + r * 0.2, ix + r * 0.55, iy + r * 0.5), (255, 255, 255), outline=None)
    # upper lid / lashes (thick)
    lid = pts[:3] if expr in ("angry", "smirk") else [pts[0], pts[1], pts[2], pts[3]]
    curve(d, lid, INK, 9 if g.get("female") else 7)
    if g.get("female"):
        curve(d, [lid[-1], (lid[-1][0] + side * 14, lid[-1][1] - 10)], INK, 5)
    curve(d, [pts[3], pts[4], pts[5]], shade(INK, 1), 3)
    # mask out sclera that overflows: redraw skin over the iris above the lid line
    if expr == "smirk":
        poly(d, [(inner - side * 4, cy - 4), (outer + side * 6, top + 2), (outer + side * 6, top - 30),
                 (inner - side * 4, top - 30)], g["skin"], outline=None)
        curve(d, [(inner, cy - 2), (outer, top + 4)], INK, 7)


def brows(d, expr, g, cy):
    c = shade(g["hair"], 0.8) if g["hairstyle"] != "helmet" else (60, 50, 40)
    y = cy - 62
    for side in (-1, 1):
        x0, x1 = 450 + side * 30, 450 + side * 125
        if expr == "calm":
            pts = bez((x0, y + 6), ((x0 + x1) / 2, y - 6), (x1, y + 4))
        elif expr == "shock":
            pts = bez((x0, y - 12), ((x0 + x1) / 2, y - 34), (x1, y - 14))
        elif expr == "angry":
            pts = bez((x0, y + 26), ((x0 + x1) / 2, y + 2), (x1, y - 12))
        else:  # smirk: one brow up
            if side == 1:
                pts = bez((x0, y - 4), ((x0 + x1) / 2, y - 28), (x1, y - 10))
            else:
                pts = bez((x0, y + 10), ((x0 + x1) / 2, y + 2), (x1, y + 6))
        curve(d, pts, c, 10)


def mouth(d, expr, m, g):
    cx, cy = 450, 555
    dark = (60, 20, 30)
    if m == 0:
        if expr == "shock":
            ellipse(d, (cx - 14, cy - 12, cx + 14, cy + 14), dark, w=3)
        elif expr == "angry":
            curve(d, bez((cx - 34, cy + 8), (cx, cy - 8), (cx + 34, cy + 8)), INK, 5)
        elif expr == "smirk":
            curve(d, bez((cx - 30, cy + 2), (cx + 10, cy + 10), (cx + 40, cy - 12)), INK, 5)
        else:
            curve(d, [(cx - 26, cy), (cx + 26, cy)], INK, 5)
    elif m == 1:
        ellipse(d, (cx - 22, cy - 8, cx + 22, cy + 14), dark, w=4)
    else:
        w, h = (30, 30) if expr != "shock" else (26, 40)
        ellipse(d, (cx - w, cy - h / 2, cx + w, cy + h), dark, w=4)
        ellipse(d, (cx - w * 0.6, cy + h * 0.35, cx + w * 0.6, cy + h * 0.95), (190, 80, 90), outline=None)
        d.line(P((cx - w + 6, cy - h / 2 + 8), (cx + w - 6, cy - h / 2 + 8)), fill=(250, 250, 250), width=6 * S)


def beard(d, g):
    c = shade(g["hair"], 0.95)
    poly(d, [(300, 470), (330, 560), (400, 640), (450, 700), (500, 640), (570, 560), (600, 470),
             (560, 520), (500, 590), (450, 600), (400, 590), (340, 520)], c, w=5)
    curve(d, [(410, 535), (450, 525), (490, 535)], shade(c, 0.7), 6)   # moustache


CLEAN = False      # anime-pass input: no hard face shadow plane, no rim light (the model shades itself)


def face(d, g, expr, m, blink):
    poly(d, FACE, g["skin"], w=6)
    # cel shadow: left cheek + under the hairline
    if not CLEAN:
        _face_shadow(d, g)
    # ears
    _face_rest(d, g, expr, m, blink)


def _face_shadow(d, g):
    poly(d, [(275, 330), (285, 450), (330, 540), (400, 600), (360, 470), (330, 360)],
         shade(g["skin"], 0.8), outline=None)
    poly(d, [(300, 220), (600, 220), (610, 290), (290, 290)], shade(g["skin"], 0.82), outline=None)


def _face_rest(d, g, expr, m, blink):
    for side in (-1, 1):
        ex = 450 + side * 178
        ellipse(d, (ex - 22, 380, ex + 22, 470), g["skin"], w=4)
    cy = 425
    for side in (-1, 1):
        eye(d, 450 + side * 86, cy, side, expr, blink, g)
    brows(d, expr, g, cy)
    # nose
    curve(d, [(455, 470), (462, 505), (446, 512)], shade(g["skin"], 0.55), 4)
    # blush / sweat
    if expr == "shock":
        poly(d, [(640, 300), (628, 340), (640, 360), (652, 340)], (170, 220, 255), w=3)
    if g.get("female") and g.get("age", 18) < 40:
        for side in (-1, 1):
            ellipse(d, (450 + side * 110 - 30, 495, 450 + side * 110 + 30, 515), (240, 170, 170), outline=None)
    if g.get("age", 18) >= 40:   # age lines (episode 13+): under-eye, smile lines, crow's feet, forehead
        wc = shade(g["skin"], 0.66)
        for side in (-1, 1):
            curve(d, bez((450 + side * 60, 462), (450 + side * 88, 474), (450 + side * 116, 462)), wc, 3)
            curve(d, bez((450 + side * 38, 520), (450 + side * 58, 548), (450 + side * 50, 580)), wc, 4)
            for k in (-1, 1):
                curve(d, [(450 + side * 150, 425 + k * 4), (450 + side * 168, 425 + k * 14)], wc, 3)
        curve(d, bez((400, 300), (450, 292), (500, 300)), wc, 3)
    mouth(d, expr, m, g)


# ---------------------------------------------------------------------------
def _render(name, expr, m, blink, silhouette=False):
    g = DESIGN[name]
    img = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    hair_back(d, g)
    draw_body(d, g)
    face(d, g, expr, m, blink)
    if g.get("beard"):
        beard(d, g)
    if g.get("scribble"):          # a face made of crossed-out words
        import random
        rnd = random.Random(7)
        for _ in range(70):
            x0, y0 = rnd.uniform(290, 610), rnd.uniform(250, 600)
            curve(d, [(x0, y0), (x0 + rnd.uniform(-120, 120), y0 + rnd.uniform(-30, 30))], (12, 12, 16), rnd.choice((4, 6, 8)))
        for side in (-1, 1):
            ellipse(d, (450 + side * 86 - 16, 410, 450 + side * 86 + 16, 440), (245, 245, 245), outline=None)
    hair_front(d, g)
    img = img.resize((CW, CH), Image.LANCZOS)
    a = img.getchannel("A")
    if silhouette:
        sil = Image.new("RGBA", (CW, CH), (6, 6, 14, 255))
        sil.putalpha(a)
        dd = ImageDraw.Draw(sil)
        if g.get("glow_eyes") or name == "Varn":
            for side in (-1, 1):
                x, y = 450 + side * 82, 428
                dd.ellipse([x - 22, y - 9, x + 22, y + 9], fill=(255, 60, 50, 255))
        img = sil
    # rim light: alpha minus alpha shifted toward the light (right side), coloured
    shifted = ImageChops.offset(a, -7, 0)
    rim_a = ImageChops.subtract(a, shifted)
    rim_a = rim_a.filter(ImageFilter.GaussianBlur(1.2))
    rim = Image.new("RGBA", (CW, CH), g["rim"] + (0,))
    rim.putalpha(rim_a.point(lambda v: min(255, int(v * 1.6))))
    if not CLEAN:
        img.alpha_composite(rim)
    # soft glow halo behind (for drama)
    return img


def get(name, expr="calm", m=0, blink=False, silhouette=False):
    """Cached bust image (RGBA, 900x1100)."""
    expr = expr if expr in EXPRS else "calm"
    key = f"{name}_{expr}_{m}_{int(blink)}_{int(silhouette)}"
    return _cached(key, name, expr, m, blink, silhouette)


@lru_cache(maxsize=256)
def _cached(key, name, expr, m, blink, silhouette):
    path = CACHE / "chars" / f"{key}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return Image.open(path).convert("RGBA")
    img = _render(name, expr, m, blink, silhouette)
    _tmp = str(path) + f'.{__import__("os").getpid()}.tmp.png'
    img.save(_tmp)
    __import__('os').replace(_tmp, path)
    return img


if __name__ == "__main__":
    sheet = Image.new("RGB", (CW // 2 * 6, CH // 2 * 4), (11, 16, 38))
    for i, n in enumerate(["Kai", "Lucien", "Varn", "Elsa", "Tobias", "Guard"]):
        for j, e in enumerate(EXPRS):
            im = _render(n, e, 2 if j == 1 else 0, False).resize((CW // 2, CH // 2))
            sheet.paste(im, (i * CW // 2, j * CH // 2), im)
    sheet.save(CACHE / "char_sheet.png")
    print("ok")
