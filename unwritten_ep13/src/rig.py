"""FULL-BODY RIG (episode 13+).

The original head art (hair, face, eyes, mouth shapes, blink) from characters.py sits on a
cut-out body: torso + articulated arms (shoulder, elbow, wrist) with hand shapes (open, fist,
point, holding a quill or a sword) and legs. Poses are joint angles; acting picks a pose from
the line (who speaks, emotion, sfx) and animates it (gestures, punches, sword swings, writing).

Coordinates are the bust's 1x space (head centre x=450, face anchor y=425) shifted right by OX
so arms have room. Angles are degrees from "hanging straight down", positive = away from the
body's centre line (outward), negative = across the body.
"""
import math
import numpy as np
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter

import characters as C
from characters import INK, bez, curve, ellipse, poly, shade

OX = 300                     # bust x -> rig x
RW, RH = 1500, 3200          # rig canvas (1x)
SS = 2                       # supersampling for part art
SH_L, SH_R = (OX + 268, 800), (OX + 632, 800)     # shoulder pivots
HIP_L, HIP_R = (OX + 380, 1500), (OX + 520, 1500)
UA, FA = 350, 320            # upper arm / forearm length
TH, SN = 640, 620            # thigh / shin length


# ------------------------------------------------------------------ part art
def _canvas(w, h):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def _P(pts):
    return [(x * SS, y * SS) for x, y in pts]


def _poly(d, pts, fill, w=5):
    d.polygon(_P(pts), fill=fill)
    if w:
        q = _P(pts)
        d.line(q + [q[0]], fill=INK, width=w * SS, joint="curve")


def _ell(d, box, fill, w=4):
    d.ellipse([box[0] * SS, box[1] * SS, box[2] * SS, box[3] * SS], fill=fill, outline=INK if w else None, width=w * SS)


def _down(im):
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def _cr(pts, n=6):
    """Closed Catmull-Rom smoothing."""
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 +
                                    (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in (0, 1)))
    return out


def _limb(length, w0, w1, col, cuff=None, pad=40, bulge=0.0, skin_from=None, skin=None):
    """Vertical tapered limb with a muscle bulge; pivot = (W/2, pad). skin_from: rolled sleeve (0..1)."""
    W = int(max(w0, w1) * (1 + bulge) + pad * 2)
    H = int(length + pad * 2)
    im, d = _canvas(W, H)
    cx = W / 2
    wm = (w0 + w1) / 2 * (1 + bulge)
    L = length
    right = [(cx + w0 / 2, pad), (cx + wm / 2, pad + L * 0.33), (cx + (wm + w1) / 4 + 2, pad + L * 0.7), (cx + w1 / 2, pad + L)]
    left = [(cx - w1 / 2, pad + L), (cx - (wm + w1) / 4 - 2, pad + L * 0.7), (cx - wm / 2 * 0.96, pad + L * 0.38), (cx - w0 / 2, pad)]
    cap_t = [(cx - w0 * 0.35, pad - w0 * 0.42), (cx + w0 * 0.35, pad - w0 * 0.42)]
    cap_b = [(cx + w1 * 0.3, pad + L + w1 * 0.4), (cx - w1 * 0.3, pad + L + w1 * 0.4)]
    shape = _cr(cap_t + right + cap_b + left, 5)
    _poly(d, shape, col, 5)
    if skin_from is not None:   # rolled sleeve: bare forearm below skin_from
        y0 = pad + L * skin_from
        sk = [p for p in shape if p[1] >= y0]
        if len(sk) > 3:
            _poly(d, sk, skin, 0)
            d.line(_P([(cx - wm / 2, y0), (cx + wm / 2, y0)]), fill=INK, width=4 * SS)
            _poly(d, [(cx - wm / 2 - 3, y0 - 30), (cx + wm / 2 + 3, y0 - 30), (cx + wm / 2 + 3, y0), (cx - wm / 2 - 3, y0)], col, 4)
            # muscle line
            d.line(_P(bez((cx + wm * 0.18, y0 + 40), (cx + wm * 0.05, y0 + L * 0.25), (cx + w1 * 0.1, pad + L - 20))),
                   fill=shade(skin, 0.7), width=3 * SS)
    # cel shadow: one side, follows the bulge
    sh = [(x, y) for (x, y) in shape if x < cx - 2]
    _poly(d, [(cx - w0 * 0.12, pad)] + sh + [(cx - w1 * 0.16, pad + L)], shade(col if skin_from is None else col, 0.72), 0)
    # soft highlight on the other side
    d.line(_P(bez((cx + w0 * 0.28, pad + 14), (cx + wm * 0.36, pad + L * 0.4), (cx + w1 * 0.26, pad + L * 0.85))),
           fill=shade(col, 1.35) if sum(col) < 600 else shade(col, 1.08), width=5 * SS)
    if bulge > 0.22 and skin_from is None:  # muscle crease through the sleeve
        d.line(_P(bez((cx - wm * 0.15, pad + L * 0.28), (cx + wm * 0.05, pad + L * 0.5), (cx - wm * 0.05, pad + L * 0.66))),
               fill=shade(col, 0.6), width=3 * SS)
    if skin_from is None:   # fabric folds near the joint
        for j, (fy, fl) in enumerate(((0.78, 0.5), (0.86, 0.36))):
            d.line(_P(bez((cx - wm * fl, pad + L * fy), (cx, pad + L * fy + 12), (cx + wm * fl * 0.6, pad + L * fy - 6))),
                   fill=shade(col, 0.62), width=3 * SS)
    if cuff:
        _poly(d, [(cx - w1 / 2 - 3, pad + L - 34), (cx + w1 / 2 + 3, pad + L - 34),
                  (cx + w1 / 2 + 3, pad + L), (cx - w1 / 2 - 3, pad + L)], cuff, 4)
    return _down(im), (W / 2, pad)


# per-character build: height & body type for age and character
#   tl torso length, ll leg length, sw shoulder width, ww waist, hip hips, al arm length, aw arm thickness,
#   mus muscle bulge, sc overall scale (child), stoop (deg, elders), rolled (bare forearms)
BUILD_DEF_M = dict(tl=0.92, ll=1.0, sw=0.96, ww=0.86, hip=0.9, al=1.0, aw=1.0, mus=0.06, sc=1.0, stoop=0, rolled=False)
BUILD_DEF_F = dict(tl=0.9, ll=1.07, sw=0.8, ww=0.62, hip=1.16, al=0.95, aw=0.82, mus=0.0, sc=0.98, stoop=0, rolled=False, bust=1.0)
BUILD = {
    "Kai": dict(sw=1.02, aw=1.0, mus=0.1, ll=1.0),                          # 19, 178 cm, lean athletic butler
    "KaiCasual": dict(sw=1.02, aw=1.0, mus=0.1, ll=1.0),
    "Lucien": dict(sw=1.08, aw=1.02, mus=0.12, ll=1.04, sc=1.03),               # 19, 185 cm, trained prince
    "Rook": dict(sw=0.98, aw=0.98, mus=0.14, ww=0.8, ll=0.98, rolled=True),     # 20, wiry rogue, bare forearms
    "Cassius": dict(sw=0.94, aw=0.92, mus=0.08, ll=1.05, sc=1.03),             # tall, thin, elegant
    "Dorian": dict(sw=1.06, aw=1.0, mus=0.12, ll=1.0),
    "Finn": dict(sw=0.96, aw=0.96, mus=0.06, ll=0.98, sc=0.98),
    "Tobias": dict(sw=1.0, aw=1.0, mus=0.1, rolled=True),
    "Hal": dict(sw=1.08, aw=1.12, mus=0.2, ww=1.0, ll=0.98, sc=1.0, stoop=3),   # 70, old swordmaster, still huge arms
    "Bram": dict(sw=1.14, aw=1.16, mus=0.24, ww=1.08, tl=1.0, ll=1.0, sc=1.06),   # 45, soldier, 190 cm
    "Corvin": dict(sw=0.92, aw=0.9, mus=0.0, ww=0.9, ll=1.03, sc=1.02, stoop=4),  # 62, tall thin headmaster
    "CorvinEditor": dict(sw=0.92, aw=0.9, mus=0.0, ww=0.9, ll=1.03, sc=1.02, stoop=4),
    "Varn": dict(sw=1.1, aw=1.04, mus=0.14, ll=1.04, sc=1.05),
    "Editor": dict(sw=1.0, aw=0.96, ll=1.1),
    "Guard": dict(sw=1.08, aw=1.1, mus=0.18, ww=1.0, sc=1.04),
    "Seren": dict(ll=1.05, sc=0.97, bust=0.3, ww=0.7, hip=1.02),   # 17: age-appropriate, no emphasis                                           # 17, 163 cm, slender
    "Elsa": dict(ww=0.62, hip=1.16, sc=0.98, aw=0.84, mus=0.0, bust=1.1),                         # head maid, strong from work
    "Pip": dict(tl=0.74, ll=0.78, sw=0.7, ww=0.76, hip=0.74, al=0.8, aw=0.7, sc=0.84, bust=0),   # 12-year-old
    "Vesper": dict(sw=0.82, ww=0.66, hip=1.12, ll=1.06, sc=1.0, stoop=2, bust=0.95),               # 64, tall thin witch
    "Odile": dict(sw=0.84, ww=0.66, ll=1.07, bust=1.1, sc=0.99),
    "Mira": dict(), "Celia": dict(), "Queen": dict(sc=0.98),
    "Aria": dict(sw=0.92, aw=0.9, mus=0.08, ww=0.74, sc=0.98),                 # knight
    "DraftLucien": dict(sw=1.08, aw=1.02, mus=0.12, ll=1.04, sc=1.03),
    "Hollow": dict(sw=1.0, aw=0.86, ll=1.1, sc=1.06),
}


def build_of(name):
    g = C.DESIGN[name]
    b = dict(BUILD_DEF_F if g.get("female") else BUILD_DEF_M)
    b.update(BUILD.get(name, {}))
    return b


def figure_height(name):
    b = build_of(name)
    return (730 + 770 * b["tl"] + (TH + SN) * b["ll"] + 80) * b["sc"]


def foot_offset(name):
    """Rig units * scale from the face anchor down to the soles."""
    G = geom(name)
    return (G["foot"] + 40 - 425) * G["b"]["sc"]


def _finger(d, x, y, ln, w, ang, col):
    """Capsule finger from (x, y) pointing down, rotated by ang degrees (+ outward to the right)."""
    a = math.radians(ang)
    ex, ey = x + math.sin(a) * ln, y + math.cos(a) * ln
    nx, ny = math.cos(a) * w / 2, -math.sin(a) * w / 2
    _poly(d, [(x - nx, y - ny), (x + nx, y + ny), (ex + nx * 0.8, ey + ny * 0.8), (ex - nx * 0.8, ey - ny * 0.8)], col, 3)
    _ell(d, (ex - w * 0.4, ey - w * 0.4, ex + w * 0.4, ey + w * 0.4), col, 0)
    d.arc([(ex - w * 0.42) * SS, (ey - w * 0.42) * SS, (ex + w * 0.42) * SS, (ey + w * 0.42) * SS],
          -math.degrees(a) - 10, -math.degrees(a) + 190, fill=INK, width=3 * SS)


def _hand(kind, skin, prop_col=None, slim=1.0):
    """Slender anime hand pointing down from the wrist; pivot at the wrist."""
    W, H = 220, 320 if kind not in ("sword", "quill") else 760
    im, d = _canvas(W, H)
    cx, top = W / 2, 30
    sk2 = shade(skin, 0.82)
    pw = 74 * slim                       # palm width
    if kind == "fist":
        _poly(d, _cr([(cx - pw / 2, top), (cx + pw / 2, top), (cx + pw / 2 + 6, top + 60), (cx + pw / 2 - 4, top + 100),
                      (cx - pw / 2 + 4, top + 104), (cx - pw / 2 - 6, top + 60)], 4), skin, 4)
        for k in range(3):
            x = cx - pw / 2 + 14 + k * (pw - 28) / 2
            d.arc([(x - 14) * SS, (top + 70) * SS, (x + 14) * SS, (top + 102) * SS], 20, 160, fill=INK, width=3 * SS)
        _poly(d, _cr([(cx + pw / 2 - 6, top + 26), (cx + pw / 2 + 14, top + 44), (cx + pw / 2 - 2, top + 76),
                      (cx + pw / 2 - 18, top + 60)], 3), sk2, 3)                                    # thumb over fingers
    elif kind == "point":
        _poly(d, _cr([(cx - pw / 2, top), (cx + pw / 2, top), (cx + pw / 2 + 4, top + 70), (cx - pw / 2 - 4, top + 76)], 4), skin, 4)
        _finger(d, cx - 8, top + 64, 92, 20 * slim, 0, skin)                                         # index
        for k in range(3):
            d.arc([(cx - 4 + k * 16 - 10) * SS, (top + 62) * SS, (cx - 4 + k * 16 + 10) * SS, (top + 90) * SS], 0, 180,
                  fill=INK, width=3 * SS)
        _finger(d, cx + pw / 2 - 6, top + 24, 46, 20 * slim, -38, sk2)                               # thumb
    elif kind in ("sword", "quill"):
        _poly(d, _cr([(cx - pw / 2, top), (cx + pw / 2, top), (cx + pw / 2 + 6, top + 80), (cx - pw / 2 - 6, top + 84)], 4), skin, 4)
        if kind == "sword":
            _poly(d, [(cx - 70, top + 52), (cx + 70, top + 52), (cx + 70, top + 70), (cx - 70, top + 70)], (190, 160, 70), 4)
            _poly(d, [(cx - 18, top + 70), (cx + 18, top + 70), (cx + 14, top + 640), (cx, top + 700), (cx - 14, top + 640)],
                  prop_col or (215, 222, 236), 4)
            d.line(_P([(cx, top + 90), (cx, top + 630)]), fill=(255, 255, 255), width=3 * SS)
            _poly(d, [(cx - 10, top - 26), (cx + 10, top - 26), (cx + 10, top + 52), (cx - 10, top + 52)], (70, 40, 30), 3)
        else:
            _poly(d, [(cx - 5, top + 60), (cx + 5, top + 60), (cx + 3, top + 330), (cx - 3, top + 330)], (40, 30, 30), 2)
            _poly(d, [(cx, top + 120), (cx + 46, top + 250), (cx + 6, top + 420), (cx - 10, top + 260)], (240, 236, 226), 4)
            d.line(_P([(cx, top + 130), (cx + 4, top + 410)]), fill=(150, 140, 130), width=2 * SS)
        for k in range(3):
            d.arc([(cx - pw / 2 + 10 + k * 20) * SS, (top + 60) * SS, (cx - pw / 2 + 34 + k * 20) * SS, (top + 92) * SS], 0, 180,
                  fill=INK, width=3 * SS)
        _finger(d, cx + pw / 2 - 4, top + 26, 44, 20 * slim, -40, sk2)
    else:   # open hand: palm + four tapered fingers + thumb
        _poly(d, _cr([(cx - pw / 2, top), (cx + pw / 2, top), (cx + pw / 2 + 4, top + 74), (cx - pw / 2 - 2, top + 78)], 4), skin, 4)
        lens = (74, 86, 82, 66)
        for k in range(4):
            x = cx - pw / 2 + 10 + k * (pw - 20) / 3
            _finger(d, x, top + 70, lens[k] * slim ** 0.5, 19 * slim, (k - 1.5) * 4, skin)
        _finger(d, cx - pw / 2 + 2, top + 22, 54, 21 * slim, 34, skin)                               # thumb
        d.line(_P(bez((cx - pw * 0.3, top + 30), (cx, top + 52), (cx + pw * 0.3, top + 36))), fill=sk2, width=3 * SS)
    return _down(im), (W / 2, top)


def _colors(g):
    c, c2, acc = g["cloth"], g["cloth2"], g["accent"]
    o = g["outfit"]
    sleeve = {"vest": c2, "maid": c, "armor": c2}.get(o, c)
    cuff = {"tailcoat": (235, 235, 240), "jacket": acc, "maid": (240, 240, 245), "cloak": c2, "armor": acc}.get(o)
    pants = shade(c, 0.55) if o not in ("vest", "armor") else (52, 46, 44)
    return sleeve, cuff, pants


def geom(name):
    """Joint positions for a character's build (rig units, before overall scale)."""
    b = build_of(name)
    cx = OX + 450
    y0 = 730
    T = 770 * b["tl"]
    cw = 290 * b["sw"]
    hipy = y0 + T
    L = (TH + SN) * b["ll"]
    return dict(b=b, cx=cx, y0=y0, T=T, cw=cw, hipy=hipy, L=L,
                sh_l=(cx - cw + 50 * b["aw"], y0 + 104), sh_r=(cx + cw - 50 * b["aw"], y0 + 104),
                ua=UA * b["al"], fa=FA * b["al"], foot=hipy + L)


def _torso(name):
    """Neck, torso, outfit and legs (static stance), shaped by the character's build."""
    g = C.DESIGN[name]
    G = geom(name)
    b, cx, y0, T, cw, hipy, L = G["b"], G["cx"], G["y0"], G["T"], G["cw"], G["hipy"], G["L"]
    im, d = _canvas(RW, int(G["foot"] + 140))
    c, c2, acc = g["cloth"], g["cloth2"], g["accent"]
    o = g["outfit"]
    skin = g["skin"]
    female = g.get("female")
    sleeve, cuff, pants = _colors(g)
    ww = 200 * b["ww"]
    hw = 190 * b["hip"]
    wy = y0 + T * 0.62
    long_robe = o in ("cloak", "maid")
    shoe = (40, 30, 30)
    knee = hipy + L * 0.51
    lx = hw * 0.48
    # ---- legs (anime: long, tapered, knee shape)
    if not long_robe:
        leg = (44, 38, 48) if female else pants
        boot = (64, 42, 38)
        for sd in (-1, 1):
            hx = cx + sd * lx * (0.92 if female else 1.0)
            tw = hw * (0.44 if female else 0.5)
            kw = (46 if female else 62) * b["aw"] ** 0.5
            cw_ = kw * (1.04 if female else 0.98)          # calf
            aw_ = 28 if female else 40
            foot = hipy + L - 50
            pts = _cr([(hx - tw * 1.1, hipy - 40), (hx + tw * 0.9, hipy - 40), (hx + kw, knee),
                       (hx + cw_, knee + L * 0.14), (hx + aw_, foot), (hx - aw_, foot),
                       (hx - cw_ * 0.95, knee + L * 0.12), (hx - kw, knee)], 6)
            _poly(d, pts, leg, 5)
            _poly(d, [(hx - tw, hipy - 30), (hx - tw * 0.5, hipy - 30), (hx - aw_ * 0.4, foot - 10), (hx - aw_ * 0.95, foot - 10)],
                  shade(leg, 0.7), 0)
            d.line(_P(bez((hx + tw * 0.35, hipy + 40), (hx + kw * 0.6, knee - 80), (hx + kw * 0.45, knee + 40))),
                   fill=shade(leg, 1.6) if sum(leg) < 400 else shade(leg, 1.1), width=4 * SS)
            d.arc([(hx - kw * 0.5) * SS, (knee - 30) * SS, (hx + kw * 0.5) * SS, (knee + 20) * SS], 200, 340,
                  fill=shade(leg, 0.6), width=3 * SS)                                         # knee
            fx = hx + sd * 10
            if female:   # knee boots with a small heel
                bt = knee + L * 0.08
                _poly(d, _cr([(hx - cw_ * 1.02, bt), (hx + cw_ * 1.02, bt), (hx + aw_ + 6, foot), (fx + 44 + sd * 18, foot + 50),
                              (fx - 40 + sd * 18, foot + 56), (hx - aw_ - 6, foot)], 4), boot, 4)
                _poly(d, [(hx - cw_ * 1.04, bt - 6), (hx + cw_ * 1.04, bt - 6), (hx + cw_ * 1.04, bt + 18), (hx - cw_ * 1.04, bt + 18)],
                      shade(boot, 1.25), 3)
                d.line(_P([(hx + cw_ * 0.4, bt + 30), (hx + aw_ * 0.5, foot - 20)]), fill=shade(boot, 1.5), width=4 * SS)
                _poly(d, [(fx - 30 - sd * 10, foot + 40), (fx - 6 - sd * 10, foot + 40), (fx - 8 - sd * 10, foot + 78), (fx - 28 - sd * 10, foot + 78)],
                      shade(boot, 0.7), 3)
            else:        # pointed dress shoes with a shine
                _poly(d, _cr([(fx - 44, foot - 10), (fx + 44, foot - 10), (fx + 52 + sd * 40, foot + 58), (fx - 48 + sd * 26, foot + 66)], 4), shoe, 4)
                d.line(_P([(fx - 10 + sd * 10, foot + 22), (fx + 22 + sd * 22, foot + 40)]), fill=(150, 140, 150), width=4 * SS)
    else:
        for sd in (-1, 1):
            fx = cx + sd * 62
            _poly(d, _cr([(fx - 56, hipy + L - 50), (fx + 56, hipy + L - 50), (fx + 70, hipy + L + 30), (fx - 70, hipy + L + 30)], 4),
                  shoe, 4)
    # ---- coat tails / robes / skirt behind the torso
    if o == "tailcoat":
        _poly(d, _cr([(cx - ww, wy), (cx + ww, wy), (cx + hw + 30, hipy + L * 0.42), (cx, hipy + L * 0.3),
                      (cx - hw - 30, hipy + L * 0.42)], 3), c, 5)
    if long_robe and female:
        # fitted dress: cape (cloak) or long skirt (maid) that follows the waist and flares from the hips
        floor = hipy + L - 30
        if o == "cloak":
            cape = shade(c, 0.78)
            _poly(d, _cr([(cx - cw + 20, y0 + 40), (cx + cw - 20, y0 + 40), (cx + cw + 60, hipy), (cx + cw + 190, floor),
                          (cx - cw - 190, floor), (cx - cw - 60, hipy)], 3), cape, 6)
            for sd in (-1, 1):
                d.line(_P([(cx + sd * (cw + 150), floor - 10), (cx + sd * (cw + 40), hipy - 40)]), fill=c2, width=6 * SS)
        skirt = _cr([(cx - ww, wy), (cx + ww, wy), (cx + hw * 1.12, hipy), (cx + hw + 130, floor), (cx, floor + 18),
                     (cx - hw - 130, floor), (cx - hw * 1.12, hipy)], 4)
        _poly(d, skirt, c, 6)
        _poly(d, [p for p in skirt if p[0] < cx - hw * 0.5] + [(cx - hw * 0.5, floor), (cx - hw * 0.5, hipy)], shade(c, 0.68), 0)
        for k in range(5):
            x0 = cx - hw * 0.7 + k * hw * 0.35
            d.line(_P(bez((x0, hipy + 40), (x0 + (k - 2) * 20, hipy + L * 0.45), (cx - hw - 90 + k * (hw + 90) / 2, floor - 10))),
                   fill=shade(c, 0.72), width=4 * SS)
        if o == "maid":
            _poly(d, _cr([(cx - ww * 0.9, wy + 30), (cx + ww * 0.9, wy + 30), (cx + hw * 0.95, hipy + 40), (cx + hw + 40, hipy + L * 0.72),
                          (cx - hw - 40, hipy + L * 0.72), (cx - hw * 0.95, hipy + 40)], 3), c2, 5)
        else:
            d.line(_P([(cx, wy + 40), (cx, floor)]), fill=shade(c, 0.6), width=4 * SS)
    elif long_robe:
        top = y0 + 80
        _poly(d, [(cx - cw + 10, top), (cx + cw - 10, top), (cx + cw + 40, hipy), (cx + cw + 150, hipy + L - 30),
                  (cx - cw - 150, hipy + L - 30), (cx - cw - 40, hipy)], c, 6)
        _poly(d, [(cx - cw + 10, top), (cx - cw + 80, top), (cx - cw + 20, hipy), (cx - cw - 60, hipy + L - 30),
                  (cx - cw - 150, hipy + L - 30), (cx - cw - 40, hipy)], shade(c, 0.65), 0)
        for k in range(3):
            d.line(_P([(cx - 120 + k * 120, hipy + 80), (cx - 170 + k * 170, hipy + L - 40)]), fill=shade(c, 0.75), width=4 * SS)
        if o == "maid":
            _poly(d, [(cx - ww - 20, wy + 60), (cx + ww + 20, wy + 60), (cx + hw + 70, hipy + L * 0.75), (cx - hw - 70, hipy + L * 0.75)], c2, 5)
        else:
            _poly(d, [(cx - 50, y0 + 270), (cx + 50, y0 + 270), (cx + 60, hipy + L - 30), (cx - 60, hipy + L - 30)], (30, 30, 44), 4)
    elif female and o not in ("armor",):
        sk_b = hipy + L * 0.3
        # shadow the skirt casts on the thighs
        _poly(d, _cr([(cx - hw - 40, sk_b - 20), (cx + hw + 40, sk_b - 20), (cx + hw + 10, sk_b + 50), (cx - hw - 10, sk_b + 50)], 3),
              shade((44, 38, 48), 0.6), 0)
        # pleated skirt: alternating light/dark panels, hem trim
        n = 8
        top_l, top_r = cx - ww, cx + ww
        bot_l, bot_r = cx - hw - 70, cx + hw + 70
        for k in range(n):
            t0, t1 = k / n, (k + 1) / n
            pan = [(top_l + (top_r - top_l) * t0, wy), (top_l + (top_r - top_l) * t1, wy),
                   (bot_l + (bot_r - bot_l) * t1, sk_b + 8 * math.sin(math.pi * t1)), (bot_l + (bot_r - bot_l) * t0, sk_b + 8 * math.sin(math.pi * t0))]
            _poly(d, pan, c if k % 2 == 0 else shade(c, 0.8), 3)
        _poly(d, [p for p in [(cx - ww, wy), (cx - ww * 0.4, wy), (cx - hw * 0.5, sk_b), (bot_l, sk_b)]], shade(c, 0.66), 0)
        hem = [(bot_l + (bot_r - bot_l) * t / 20, sk_b + 8 * math.sin(math.pi * t / 20)) for t in range(21)]
        d.line(_P(hem), fill=acc, width=8 * SS)
        d.line(_P([(x, y - 14) for x, y in hem]), fill=shade(acc, 0.8), width=3 * SS)
    # ---- neck
    nw = 56 * (1.25 if b["mus"] > 0.3 else 1.0) * (0.85 if female else 1.0)
    _poly(d, [(cx - nw, 560), (cx + nw, 560), (cx + nw + 8, y0 + 12), (cx - nw - 8, y0 + 12)], skin, 4)
    _poly(d, [(cx - nw, 600), (cx + nw, 600), (cx + nw, 650), (cx - nw, 668)], shade(skin, 0.78), 0)
    if b["mus"] > 0.3:   # strong neck: sternocleidomastoid lines
        for sd in (-1, 1):
            d.line(_P([(cx + sd * nw * 0.7, 610), (cx + sd * 12, y0)]), fill=shade(skin, 0.68), width=3 * SS)
    # ---- torso: V-shape for men, waist for women
    chest_w = cw - 10
    tc = c if o != "vest" else c2
    bw = (cw + 40 * b.get("bust", 0)) if female else chest_w - 6
    body = _cr([(cx - nw - 10, y0 - 8), (cx - cw + 30, y0 + 6), (cx - cw, y0 + 80), (cx - bw, y0 + T * 0.3),
                (cx - ww, wy), (cx - hw * (1.1 if female else 0.94), hipy), (cx + hw * (1.1 if female else 0.94), hipy),
                (cx + ww, wy), (cx + bw, y0 + T * 0.3), (cx + cw, y0 + 80), (cx + cw - 30, y0 + 6),
                (cx + nw + 10, y0 - 8)], 4)
    _poly(d, body, tc, 6)
    shadow = [p for p in body if p[0] < cx - cw * 0.45] + [(cx - cw * 0.45, hipy), (cx - cw * 0.45, y0 + 10)]
    _poly(d, shadow, shade(tc, 0.66), 0)
    # anime cel touches: cast shadow from the head on the upper chest, rim light on the lit side
    d.chord([(cx - nw * 2.2) * SS, (y0 - 70) * SS, (cx + nw * 2.2) * SS, (y0 + 70) * SS], 0, 180, fill=shade(tc, 0.7))
    rim = [p for p in body if p[0] > cx + cw * 0.55]
    if len(rim) > 2 and not C.CLEAN:
        d.line(_P(rim), fill=shade(tc, 1.6) if sum(tc) < 400 else shade(tc, 1.15), width=5 * SS)
    if female and b.get("bust", 0) > 0:
        bs = b.get("bust", 1.0)
        for sd in (-1, 1):   # chest: rounded form with a cel shadow underneath and a soft highlight
            bx = cx + sd * cw * 0.4
            r = 86 * bs
            top_ = y0 + T * 0.14
            d.chord([(bx - r) * SS, top_ * SS, (bx + r) * SS, (top_ + r * 1.9) * SS], 20, 160, fill=shade(tc, 0.62))
            d.arc([(bx - r) * SS, top_ * SS, (bx + r) * SS, (top_ + r * 1.9) * SS], 10, 170, fill=INK, width=3 * SS)
            d.chord([(bx - r * 0.82) * SS, (top_ + r * 0.1) * SS, (bx + r * 0.82) * SS, (top_ + r * 1.6) * SS], 10, 170,
                    fill=tc)
            hx = bx - sd * r * 0.1
            d.ellipse([(hx - r * 0.42) * SS, (top_ + r * 0.42) * SS, (hx + r * 0.1) * SS, (top_ + r * 0.75) * SS],
                      fill=shade(tc, 1.3) if sum(tc) < 500 else shade(tc, 1.08))
        for sd in (-1, 1):   # hip line
            d.line(_P(bez((cx + sd * ww, wy + 20), (cx + sd * hw * 1.08, wy + (hipy - wy) * 0.6), (cx + sd * hw, hipy))),
                   fill=shade(tc, 0.7), width=3 * SS)
    X = lambda x: cx + (x - 450) * (cw / 182)
    Yt = lambda y: y0 + (y - 730) * (T / 770)
    if o == "hoodie":
        _poly(d, [(X(330), y0 - 18), (X(390), y0 - 70), (X(450), y0 - 18), (X(510), y0 - 70), (X(570), y0 - 18), (cx, y0 + 60)],
              shade(c, 0.75), 5)
        d.line(_P([(cx - 25, y0 + 50), (cx - 32, y0 + 200)]), fill=c2, width=5 * SS)
        d.line(_P([(cx + 25, y0 + 50), (cx + 32, y0 + 200)]), fill=c2, width=5 * SS)
        _poly(d, [(cx - 110, Yt(1200)), (cx + 110, Yt(1200)), (cx + 130, Yt(1380)), (cx - 130, Yt(1380))], shade(c, 0.85), 4)
    elif o == "armor":
        _poly(d, _cr([(cx - cw * 0.66, y0 + 40), (cx + cw * 0.66, y0 + 40), (cx + ww * 0.9, wy), (cx - ww * 0.9, wy)], 3), c2, 5)
        d.line(_P([(cx, y0 + 40), (cx, wy)]), fill=shade(c2, 0.6), width=5 * SS)
        for sd in (-1, 1):
            d.arc([(cx + sd * 60 - 60) * SS, (y0 + 90) * SS, (cx + sd * 60 + 60) * SS, (y0 + 230) * SS], 20, 160,
                  fill=shade(c2, 0.6), width=4 * SS)
        _poly(d, [(cx - hw, hipy - 70), (cx + hw, hipy - 70), (cx + hw, hipy - 10), (cx - hw, hipy - 10)], acc, 4)
    elif o == "cloak":
        _poly(d, [(cx - 150, y0 - 30), (cx - 200, 470), (cx - 110, 520), (cx - 50, y0 - 10)], c2, 5)
        _poly(d, [(cx + 150, y0 - 30), (cx + 200, 470), (cx + 110, 520), (cx + 50, y0 - 10)], c2, 5)
        _poly(d, [(cx - 50, y0 - 10), (cx, y0 + 50), (cx + 50, y0 - 10), (cx + 50, hipy), (cx - 50, hipy)], (30, 30, 44), 4)
        for k in range(5):
            y = y0 + 90 + k * T * 0.15
            _ell(d, (cx - 10, y, cx + 10, y + 20), acc, 2)
    else:
        _poly(d, [(cx - 80, y0 - 14), (cx, y0 + 190), (cx + 80, y0 - 14), (cx + 60, y0 - 24), (cx, y0 + 46), (cx - 60, y0 - 24)], c2, 4)
        if female and o in ("jacket", "vest", "tailcoat"):
            bowc = (200, 50, 60) if o != "vest" else acc
            for sd in (-1, 1):
                _poly(d, _cr([(cx, y0 + 40), (cx + sd * 70, y0 + 10), (cx + sd * 78, y0 + 74), (cx + sd * 20, y0 + 56)], 3), bowc, 4)
                _poly(d, [(cx + sd * 6, y0 + 60), (cx + sd * 30, y0 + 150), (cx + sd * 50, y0 + 140), (cx + sd * 18, y0 + 56)], shade(bowc, 0.85), 3)
            _ell(d, (cx - 16, y0 + 30, cx + 16, y0 + 66), shade(bowc, 0.9), 3)
        if o == "tailcoat":
            for sd in (-1, 1):
                _poly(d, _cr([(cx + sd * 120, y0 - 18), (cx, y0 + 190), (cx + sd * 50, wy + 40), (cx + sd * ww, wy + 30),
                              (cx + sd * (cw - 20), y0 + 110)], 3), shade(c, 1.3), 5)
            _poly(d, [(cx - 35, y0 + 14), (cx, y0 + 29), (cx + 35, y0 + 14), (cx + 35, y0 + 54), (cx, y0 + 39), (cx - 35, y0 + 54)], acc, 3)
            for k in range(3):
                y = y0 + 230 + k * 70 * b["tl"]
                _ell(d, (cx - 10, y, cx + 10, y + 20), (200, 200, 210), 2)
        elif o == "jacket":
            for sd in (-1, 1):
                _poly(d, _cr([(cx + sd * 120, y0 - 18), (cx, y0 + 190), (cx + sd * 40, hipy), (cx + sd * hw * 0.94, hipy),
                              (cx + sd * ww, wy), (cx + sd * (cw - 20), y0 + 110)], 3), shade(c, 1.2), 5)
                # epaulette
                _poly(d, _cr([(cx + sd * (cw - 80), y0 - 6), (cx + sd * (cw + 20), y0 + 40), (cx + sd * (cw + 10), y0 + 90),
                              (cx + sd * (cw - 90), y0 + 40)], 3), acc, 4)
            d.line(_P([(cx - 120, y0 - 18), (cx, y0 + 190), (cx + 120, y0 - 18)]), fill=acc, width=6 * SS)
            for k in range(4):
                y = y0 + 230 + k * 80 * b["tl"]
                _ell(d, (cx - 12, y, cx + 12, y + 24), acc, 2)
        elif o == "maid":
            _poly(d, [(cx - 120, y0 - 18), (cx, y0 + 50), (cx + 120, y0 - 18), (cx + 150, y0 + 50), (cx, y0 + 110), (cx - 150, y0 + 50)], c2, 5)
            _ell(d, (cx - 20, y0 + 50, cx + 20, y0 + 90), (30, 30, 40), 3)
        elif o == "vest":
            for sd in (-1, 1):
                _poly(d, _cr([(cx + sd * 120, y0 - 18), (cx, y0 + 190), (cx + sd * 30, hipy), (cx + sd * hw * 0.94, hipy),
                              (cx + sd * ww, wy), (cx + sd * (cw - 40), y0 + 90)], 3), c, 5)
            if b["mus"] > 0.3:   # chest lines under the shirt
                for sd in (-1, 1):
                    d.arc([(cx + sd * 70 - 70) * SS, (y0 + 80) * SS, (cx + sd * 70 + 70) * SS, (y0 + 220) * SS], 30, 150,
                          fill=shade(c2, 0.7), width=3 * SS)
        if not long_robe:
            _poly(d, [(cx - hw * 0.95, hipy - 60), (cx + hw * 0.95, hipy - 60), (cx + hw * 0.95, hipy), (cx - hw * 0.95, hipy)],
                  (40, 34, 34), 4)
            _poly(d, [(cx - 22, hipy - 60), (cx + 22, hipy - 60), (cx + 22, hipy), (cx - 22, hipy)], acc, 3)
    return _down(im)


def _head(name, expr, m, blink):
    """(back hair, face + front hair) on the bust canvas, from the original art."""
    g = C.DESIGN[name]
    size = (C.CW * C.S, C.CH * C.S)

    def layer(fn, *a):
        im = Image.new("RGBA", size, (0, 0, 0, 0))
        fn(ImageDraw.Draw(im), *a)
        return im.resize((C.CW, C.CH), Image.LANCZOS)

    back = layer(C.hair_back, g)
    front = layer(lambda d: (C.face(d, g, expr, m, blink), C.beard(d, g) if g.get("beard") else None, C.hair_front(d, g)))
    # cut away the bust's neck area below the jaw so it doesn't double up with the rig neck
    return back, front


AI_DIR = C.CACHE / "rig_ai"


def _crisp(im):
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    out = rgb.convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


@lru_cache(maxsize=96)
def head(name, expr, m, blink):
    # anime pass (generated at 512x640: crisp it up for close-ups); a character with an anime pass but without
    # this expression borrows the nearest generated one, so the style never drops back to the flat drawing
    near = {"shock": ("shock", "angry", "calm", "smirk"), "angry": ("angry", "shock", "calm", "smirk"),
            "smirk": ("smirk", "calm", "angry", "shock")}.get(expr, (expr, "calm", "smirk", "shock", "angry"))
    for e in near:
        fb, ff = AI_DIR / f"{name}_{e}_{m}_{int(blink)}_back.png", AI_DIR / f"{name}_{e}_{m}_{int(blink)}_front.png"
        if fb.exists() and ff.exists():
            return tuple(_crisp(Image.open(f).convert("RGBA")) for f in (fb, ff))
    return _head(name, expr, m, blink)


@lru_cache(maxsize=48)
def parts(name):
    g = C.DESIGN[name]
    G = geom(name)
    bd = G["b"]
    sleeve, cuff, _ = _colors(g)
    skin = g["skin"]
    aw = bd["aw"]
    out = dict(parts_code(name))
    if (AI_DIR / f"{name}_torso.png").exists():      # anime pass: same shapes/pivots, repainted
        out["torso"] = Image.open(AI_DIR / f"{name}_torso.png").convert("RGBA")
        for k in ("upper", "fore"):
            out[k] = (Image.open(AI_DIR / f"{name}_{k}.png").convert("RGBA"), out[k][1])
        # painted shoulder lives on the torso: fade the sleeve's top cap into it (no square block at the joint)
        im, piv = out["upper"]
        a = np.asarray(im.getchannel("A"), np.float32)
        y = np.arange(im.height, dtype=np.float32)[:, None]
        y0, y1 = piv[1] - 30, piv[1] + G["ua"] * 0.14
        a = a * np.clip((y - y0) / (y1 - y0), 0, 1) ** 0.8
        im.putalpha(Image.fromarray(a.astype(np.uint8)))
        out["hands"] = {h: (Image.open(AI_DIR / f"{name}_hand_{h}.png").convert("RGBA"), v[1]) for h, v in out["hands"].items()}
    return out


@lru_cache(maxsize=48)
def parts_code(name):
    g = C.DESIGN[name]
    G = geom(name)
    bd = G["b"]
    sleeve, cuff, _ = _colors(g)
    return _parts_code(name, g, G, bd, sleeve, cuff, g["skin"], bd["aw"])


def layout(name, expr="calm", arms=None, m=0, blink=False):
    """Code-drawn figure at k=1 (no stoop) as placed parts, for the anime pass.
    Returns (size, items); item = dict(key, im, piv, ang, at). Composite order = list order."""
    G = geom(name)
    p = parts_code(name)
    hb, hf = _head(name, expr, m, blink)
    torso = p["torso"]
    items = [dict(key="head_back", im=hb, piv=(0, 0), ang=0, at=(OX, 0)),
             dict(key="torso", im=torso, piv=(0, 0), ang=0, at=(0, 0)),
             dict(key="head_front", im=hf, piv=(0, 0), ang=0, at=(OX, 0))]
    for side, sh, (ua, fa, hand) in ((-1, G["sh_l"], arms[0]), (1, G["sh_r"], arms[1])) if arms else ():
        a_u, a_f = side * ua, side * fa
        e = (sh[0] + math.sin(math.radians(a_u)) * G["ua"], sh[1] + math.cos(math.radians(a_u)) * G["ua"])
        w = (e[0] + math.sin(math.radians(a_f)) * G["fa"], e[1] + math.cos(math.radians(a_f)) * G["fa"])
        hi, hpv = p["hands"][hand]
        if side == -1 and hand in ("open", "point", "quill", "sword"):
            hi = hi.transpose(Image.FLIP_LEFT_RIGHT)
            hpv = (hi.width - hpv[0], hpv[1])
        sd = "L" if side < 0 else "R"
        items += [dict(key="upper_" + sd, im=p["upper"][0], piv=p["upper"][1], ang=a_u, at=sh),
                  dict(key="fore_" + sd, im=p["fore"][0], piv=p["fore"][1], ang=a_f, at=e),
                  dict(key=f"hand_{hand}_" + sd, im=hi, piv=hpv, ang=a_f, at=w)]
    return (RW, torso.height), items


def compose(size, items, keys=None):
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    for it in items:
        if keys is None or it["key"] in keys:
            _paste_rot(out, it["im"], it["piv"], it["ang"], it["at"])
    return out


def extract(painted, it):
    """Inverse of _paste_rot: cut part `it` back out of a painted full-figure canvas (alpha from the code part)."""
    at, piv, im = it["at"], it["piv"], it["im"]
    src = painted.rotate(-it["ang"], resample=Image.BICUBIC, center=at) if abs(it["ang"]) > 0.3 else painted
    x0, y0 = int(round(at[0] - piv[0])), int(round(at[1] - piv[1]))
    crop = src.crop((x0, y0, x0 + im.width, y0 + im.height)).convert("RGBA")
    crop.putalpha(im.getchannel("A"))
    return crop


def _parts_code(name, g, G, bd, sleeve, cuff, skin, aw):
    return {
        "torso": _torso(name),
        "upper": _limb(G["ua"], 122 * aw, 104 * aw, sleeve, bulge=bd["mus"]),
        "fore": _limb(G["fa"], 104 * aw, 80 * aw, sleeve, None if bd["rolled"] else cuff, bulge=bd["mus"] * 0.7,
                      skin_from=0.12 if bd["rolled"] else None, skin=skin),
        "hands": {k: _hand(k, skin, (225, 230, 240), 0.86 if g.get("female") else (0.8 if bd["sc"] < 0.9 else 1.0))
                  for k in ("open", "fist", "point", "sword", "quill")},
    }


@lru_cache(maxsize=512)
def _scaled(name, key, k_bucket):
    k = k_bucket / 64
    p = parts(name)
    if key == "torso":
        im = p["torso"]
        return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BILINEAR), (0, 0)
    if key.startswith("hand_"):
        im, piv = p["hands"][key[5:]]
    else:
        im, piv = p[key]
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BILINEAR), (piv[0] * k, piv[1] * k)


@lru_cache(maxsize=256)
def _scaled_head(name, expr, m, blink, k_bucket):
    k = k_bucket / 64
    b, f = head(name, expr, m, blink)
    sz = (max(1, int(C.CW * k)), max(1, int(C.CH * k)))
    return b.resize(sz, Image.BILINEAR), f.resize(sz, Image.BILINEAR)


def _paste_rot(dst, im, piv, ang, at):
    """Paste `im` rotated by `ang` (deg, CCW on screen) so its pivot lands on `at`."""
    if abs(ang) > 0.3:
        w, h = im.size
        r = im.rotate(ang, resample=Image.BICUBIC, expand=True)
        vx, vy = piv[0] - w / 2, piv[1] - h / 2
        a = math.radians(ang)
        rx = vx * math.cos(a) + vy * math.sin(a)
        ry = -vx * math.sin(a) + vy * math.cos(a)
        px, py = r.width / 2 + rx, r.height / 2 + ry
        im = r
    else:
        px, py = piv
    dst.alpha_composite(im, (int(at[0] - px), int(at[1] - py)))


# ------------------------------------------------------------------ poses
# arm = (upper, fore, hand); angles outward-from-down. Legs = (spread) extra.
POSES = {
    "idle": ((7, 3, "open"), (7, 3, "open")),
    "talk": ((7, 3, "open"), (28, 118, "open")),
    "talk2": ((26, 112, "open"), (7, 3, "open")),
    "cross": ((10, -96, "fist"), (12, -86, "fist")),
    "hips": ((38, -38, "fist"), (38, -38, "fist")),
    "chest": ((4, -128, "open"), (7, 3, "open")),
    "shock": ((62, 150, "open"), (62, 150, "open")),
    "angry": ((10, 6, "fist"), (42, 172, "fist")),
    "fists": ((18, -112, "fist"), (18, -112, "fist")),
    "sad": ((2, -24, "open"), (2, -24, "open")),
    "write": ((7, 3, "open"), (14, -102, "quill")),
    "write_air": ((7, 3, "open"), (58, 132, "point")),
    "point": ((7, 3, "open"), (-82, -86, "point")),
    "guard": ((24, -150, "fist"), (24, -140, "fist")),
    "punch": ((24, -150, "fist"), (-88, -90, "fist")),
    "sword_up": ((10, -40, "open"), (150, 176, "sword")),
    "sword_down": ((10, -40, "open"), (-38, -70, "sword")),
    "sword_guard": ((10, -60, "fist"), (24, -60, "sword")),
    "dodge": ((60, 140, "open"), (50, 130, "open")),
}
FIGHT = {"punch", "guard", "sword_up", "sword_down", "sword_guard", "dodge"}


def _lerp_pose(a, b, k):
    out = []
    for (u0, f0, h0), (u1, f1, h1) in zip(POSES[a] if isinstance(a, str) else a, POSES[b] if isinstance(b, str) else b):
        out.append((u0 + (u1 - u0) * k, f0 + (f1 - f0) * k, h1 if k > 0.5 else h0))
    return tuple(out)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


SWORD_USERS = {"Hal", "Aria", "Bram", "Lucien", "Guard"}


def choose(name, words, line, speaking, t_rel, on_right):
    """-> (arms, body_dx, body_dy, wide) for this character at t_rel seconds into the line."""
    emo = line.get("emotion", "")
    sfx = line.get("sfx", [])
    explicit = next((w[5:] for w in words if w.startswith("pose:")), None)
    expr_word = next((w for w in words if w in ("shock", "panic", "nervous", "angry", "shout", "smile", "smirk", "sad",
                                                  "determined", "deadpan", "thoughtful", "warm", "pain", "awe", "serious",
                                                  "dry", "suspicious", "sleep")), "")
    dx = dy = 0.0
    wide = False
    ph = (hash(name) % 7) * 0.4
    if explicit:
        pose = explicit
    elif expr_word == "sleep":
        pose = "idle"
    elif any(s in sfx for s in ("blade_swing", "blade_draw")) and name in SWORD_USERS:
        k = t_rel / 0.42
        if k < 1:
            arms = _lerp_pose("sword_up", "sword_down", ease(k))
            return _mirror(arms, on_right), (1 - k) * 0 + 30 * math.sin(math.pi * min(1, k)) * (-1 if on_right else 1), 0, True
        pose = "sword_guard"
        wide = True
    elif speaking and "quill" in sfx and name == "Corvin" or (speaking and "magic_flare" in sfx and name == "Corvin"):
        pose = "write_air"
    elif "quill" in sfx and name in ("Kai", "Vesper", "Seren", "Lucien"):
        pose = "write"
    elif any(s in sfx for s in ("impact", "impact_big", "whoosh")) and expr_word in ("pain", "shock", "panic"):
        k = t_rel / 0.35
        arms = _lerp_pose("dodge", "guard", ease(k))
        dx = (1 - ease(k)) * 60 * (1 if on_right else -1)
        return _mirror(arms, on_right), dx, 0, False
    elif speaking and any(s in sfx for s in ("impact", "impact_big", "whoosh")) and expr_word in ("angry", "shout", "determined"):
        k = t_rel / 0.22
        arms = _lerp_pose("guard", "punch", ease(k)) if k < 1 else _lerp_pose("punch", "guard", ease((t_rel - 0.22) / 0.5))
        dx = 50 * math.sin(math.pi * min(1, t_rel / 0.6)) * (-1 if on_right else 1)
        return _mirror(arms, on_right), dx, 0, False
    elif expr_word in ("shock", "panic"):
        pose = "shock"
    elif expr_word in ("angry", "shout") and speaking:
        pose = "angry"
    elif expr_word == "determined":
        pose = "fists"
    elif expr_word in ("deadpan", "dry", "suspicious") or (expr_word == "smirk" and not speaking):
        pose = "cross"
    elif expr_word == "smirk":
        pose = "hips"
    elif expr_word in ("sad",):
        pose = "sad"
    elif expr_word in ("warm", "thoughtful"):
        pose = "chest"
    elif speaking:
        pose = "talk" if (hash(line.get("text", "")) % 2) else "talk2"
    else:
        pose = "idle"
    arms = POSES[pose]
    # settle in from idle at the start of the line, then live motion
    k = ease(t_rel / 0.3)
    arms = _lerp_pose("idle", pose, k)
    live = []
    for j, (u, f, h) in enumerate(arms):
        if pose in ("talk", "talk2") and speaking and f > 60:
            f += 14 * math.sin(2 * math.pi * (t_rel / 1.3) + ph)
            u += 5 * math.sin(2 * math.pi * (t_rel / 1.3) + ph + 0.6)
        elif pose == "angry" and f > 100:
            f += 7 * math.sin(t_rel * 22)
        elif pose == "shock":
            f += 4 * math.sin(t_rel * 30 + j)
        elif pose == "write" and h == "quill":
            f += 6 * math.sin(t_rel * 9) + 3 * math.sin(t_rel * 23)
            u += 3 * math.sin(t_rel * 5)
        elif pose == "write_air" and h == "point":
            f += 22 * math.sin(t_rel * 5.5)
            u += 10 * math.sin(t_rel * 5.5 + 1)
        else:
            u += 2.2 * math.sin(2 * math.pi * t_rel / 3.1 + ph + j)
            f += 3 * math.sin(2 * math.pi * t_rel / 3.1 + ph + j + 0.5)
        live.append((u, f, h))
    return _mirror(tuple(live), on_right), dx, dy, wide or pose in FIGHT


def _mirror(arms, on_right):
    """Poses are authored with the 'acting' arm on screen-right; characters on the right side of the
    frame act with their screen-left arm (towards the centre)."""
    if on_right:
        return (arms[1], arms[0])
    return arms


# ------------------------------------------------------------------ draw
def draw(layer, name, expr, m, blink, arms, k, X, Y, tilt=0.0, body_dx=0.0, body_dy=0.0, trail=None):
    """Composite the full figure onto `layer`. (X, Y) = where the bust face anchor (450, 425) lands;
    k = output pixels per rig unit."""
    G = geom(name)
    bd = G["b"]
    k = k * bd["sc"]
    kb = max(4, int(round(k * 64)))
    k = kb / 64
    tilt = tilt + bd["stoop"] * 0.0
    ox = X + body_dx * k - (450 + OX) * k
    oy = Y + body_dy * k - 425 * k + bd["stoop"] * 6 * k
    to = lambda p: (ox + p[0] * k, oy + p[1] * k)
    hb, hf = _scaled_head(name, expr, m, blink, kb)
    neck = to((OX + 450, 640 + bd["stoop"] * 4))
    hpiv = (450 * k, 640 * k)
    _paste_rot(layer, hb, hpiv, tilt, neck)
    torso, _ = _scaled(name, "torso", kb)
    layer.alpha_composite(torso, (int(ox), int(oy + bd["stoop"] * 4 * k)))
    _paste_rot(layer, hf, hpiv, tilt, neck)
    up, up_piv = _scaled(name, "upper", kb)
    fo, fo_piv = _scaled(name, "fore", kb)
    UAk, FAk = G["ua"], G["fa"]
    for side, sh, (ua, fa, hand) in ((-1, G["sh_l"], arms[0]), (1, G["sh_r"], arms[1])):
        a_u = side * ua
        a_f = side * fa
        s = to((sh[0], sh[1] + bd["stoop"] * 4))
        e = (s[0] + math.sin(math.radians(a_u)) * UAk * k, s[1] + math.cos(math.radians(a_u)) * UAk * k)
        w = (e[0] + math.sin(math.radians(a_f)) * FAk * k, e[1] + math.cos(math.radians(a_f)) * FAk * k)
        _paste_rot(layer, up, up_piv, a_u, s)
        _paste_rot(layer, fo, fo_piv, a_f, e)
        hi, hpv = _scaled(name, "hand_" + hand, kb)
        if side == -1 and hand in ("open", "point", "quill", "sword"):
            hi = hi.transpose(Image.FLIP_LEFT_RIGHT)
            hpv = (hi.width - hpv[0], hpv[1])
        _paste_rot(layer, hi, hpv, a_f, w)
        if trail is not None and hand in ("point", "quill"):
            trail.append(w)
