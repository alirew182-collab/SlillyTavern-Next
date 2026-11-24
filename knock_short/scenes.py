"""STEP 3a: procedural scene stills (PIL + numpy). No people, no copyrighted art.

Each scene is drawn as albedo (surface colour) + emissive (things that glow) +
a list of soft lights. finish() combines them into a dark, moody still at
1.15x the output size so the Ken Burns move never runs out of pixels.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BW, BH = 1242, 2208           # 1.15 x 1080x1920
CX = BW // 2
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONTB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
_fc = {}


def font(size, path=FONT):
    if (size, path) not in _fc:
        _fc[(size, path)] = ImageFont.truetype(path, size)
    return _fc[(size, path)]


class Canvas:
    def __init__(self, base=(60, 56, 52)):
        self.alb = Image.new("RGB", (BW, BH), base)
        self.emi = Image.new("RGB", (BW, BH), (0, 0, 0))
        self.a = ImageDraw.Draw(self.alb)
        self.e = ImageDraw.Draw(self.emi)
        self.lights = []
        self.ambient = 0.05

    def light(self, x, y, rx, ry, color, k):
        self.lights.append((x, y, rx, ry, np.array(color, np.float32) / 255, k))

    def finish(self, glow=30, grade=(0.0, 0.012, 0.03), seed=0, bloom_k=0.9):
        alb = np.asarray(self.alb, np.float32) / 255
        emi = np.asarray(self.emi, np.float32) / 255
        # light map on a 1/4 grid, upsampled (smooth anyway)
        gh, gw = BH // 4, BW // 4
        yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32) * 4
        lm = np.full((gh, gw, 3), self.ambient, np.float32)
        for x, y, rx, ry, c, k in self.lights:
            g = np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2))
            lm += g[..., None] * c * k
        lm = np.asarray(Image.fromarray(np.clip(lm * 80, 0, 255).astype(np.uint8))
                        .resize((BW, BH), Image.BILINEAR), np.float32) / 80
        img = alb * lm
        # emissive + bloom
        bloom = np.asarray(self.emi.filter(ImageFilter.GaussianBlur(glow)), np.float32) / 255
        img = img + emi + bloom * bloom_k
        img = img + np.array(grade, np.float32)
        # gentle filmic curve
        img = 1 - np.exp(-img * 1.6)
        return Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------------------
# building blocks
# ---------------------------------------------------------------------------
def wallpaper(c, x0, y0, x1, y1, base=(92, 84, 76), stripe=(78, 70, 64), step=46):
    c.a.rectangle([x0, y0, x1, y1], fill=base)
    for x in range(x0, x1, step):
        c.a.rectangle([x, y0, x + step // 3, y1], fill=stripe)


def floor(c, y0, color=(70, 52, 38)):
    c.a.rectangle([0, y0, BW, BH], fill=color)
    # perspective boards
    for k in range(-12, 13):
        x_far = CX + k * 40
        x_near = CX + k * 190
        c.a.line([x_far, y0, x_near, BH], fill=(48, 34, 25), width=4)
    for i in range(1, 8):
        y = y0 + (BH - y0) * (i / 8) ** 1.6
        c.a.line([0, y, BW, y], fill=(56, 40, 30), width=2)


def door(c, x0, y0, x1, y1, color=(110, 82, 60), knob=True, ajar=0.0):
    c.a.rectangle([x0 - 26, y0 - 26, x1 + 26, y1], fill=(130, 118, 104))  # frame
    c.a.rectangle([x0, y0, x1, y1], fill=color)
    w, h = x1 - x0, y1 - y0
    dark = tuple(int(v * 0.72) for v in color)
    for (px0, py0, px1, py1) in [(0.12, 0.06, 0.44, 0.42), (0.56, 0.06, 0.88, 0.42),
                                  (0.12, 0.52, 0.44, 0.94), (0.56, 0.52, 0.88, 0.94)]:
        c.a.rectangle([x0 + w * px0, y0 + h * py0, x0 + w * px1, y0 + h * py1],
                      outline=dark, width=10)
    if knob:
        kx, ky = x1 - w * 0.1, y0 + h * 0.5
        c.a.ellipse([kx - 18, ky - 18, kx + 18, ky + 18], fill=(190, 160, 90))
    if ajar > 0:
        gap = int(w * ajar)
        c.a.rectangle([x1 - gap, y0, x1, y1], fill=(0, 0, 0))


def light_under_door(c, x0, x1, y, color=(255, 200, 130), feet=False, k=1.0):
    c.e.rectangle([x0, y - 7, x1, y + 2], fill=tuple(int(v * k) for v in color))
    c.light((x0 + x1) / 2, y + 60, (x1 - x0) * 0.8, 120, color, 2.2 * k)
    if feet:
        w = x1 - x0
        for fx in (0.36, 0.58):
            c.e.rectangle([x0 + w * fx, y - 8, x0 + w * (fx + 0.09), y + 3], fill=(0, 0, 0))


def moon_window(c, x0, y0, x1, y1, rain=False, seed=1):
    c.a.rectangle([x0 - 20, y0 - 20, x1 + 20, y1 + 20], fill=(90, 84, 78))
    c.a.rectangle([x0, y0, x1, y1], fill=(8, 12, 22))
    c.e.rectangle([x0, y0, x1, y1], fill=(12, 20, 38))
    rng = np.random.default_rng(seed)
    # tree silhouettes
    for i in range(9):
        tx = x0 + rng.uniform(0, x1 - x0)
        c.e.polygon([(tx, y0 + (y1 - y0) * rng.uniform(0.2, 0.5)),
                     (tx - 70, y1), (tx + 70, y1)], fill=(4, 7, 14))
    mx, my = x0 + (x1 - x0) * 0.7, y0 + (y1 - y0) * 0.22
    c.e.ellipse([mx - 38, my - 38, mx + 38, my + 38], fill=(150, 165, 190))
    if rain:
        for _ in range(140):
            rx = rng.uniform(x0, x1)
            ry = rng.uniform(y0, y1)
            c.e.line([rx, ry, rx - 6, ry + rng.uniform(25, 60)], fill=(38, 48, 70), width=2)
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    c.a.rectangle([xm - 8, y0, xm + 8, y1], fill=(70, 64, 58))
    c.a.rectangle([x0, ym - 8, x1, ym + 8], fill=(70, 64, 58))
    c.light(xm, y1 + 300, 500, 700, (110, 140, 200), 1.2)


def hall_geometry(c, depth_box, wall=(88, 80, 72)):
    """One-point perspective corridor. depth_box = far wall rect."""
    fx0, fy0, fx1, fy1 = depth_box
    c.a.polygon([(0, 0), (fx0, fy0), (fx0, fy1), (0, BH)], fill=wall)          # left
    c.a.polygon([(BW, 0), (fx1, fy0), (fx1, fy1), (BW, BH)],
                fill=tuple(int(v * 0.85) for v in wall))                         # right
    c.a.polygon([(0, 0), (BW, 0), (fx1, fy0), (fx0, fy0)], fill=(54, 50, 46))  # ceiling
    c.a.polygon([(0, BH), (BW, BH), (fx1, fy1), (fx0, fy1)], fill=(66, 48, 36))  # floor
    for k in range(-6, 7):
        c.a.line([CX + k * (fx1 - fx0) / 12, fy1, CX + k * 210, BH], fill=(46, 33, 25), width=3)
    c.a.rectangle(depth_box, fill=tuple(int(v * 0.9) for v in wall))
    # picture frames on the left wall (in perspective)
    for t in (0.28, 0.55):
        x = fx0 * (1 - t) * 0.9 + 30
        top = fy0 * (1 - t) + 250 * (1 - t)
        h = 330 * (1 - t) + 60
        w = 210 * (1 - t) + 40
        c.a.polygon([(x, top), (x + w, top + h * 0.12), (x + w, top + h * 0.95),
                     (x, top + h)], fill=(40, 34, 30), outline=(120, 100, 70))


# ---------------------------------------------------------------------------
# scenes
# ---------------------------------------------------------------------------
def s_front_door(scale=1.0, locks=False, k=1.0):
    c = Canvas()
    wallpaper(c, 0, 0, BW, 1760)
    floor(c, 1760)
    w, h = 560 * scale, 1220 * scale
    x0, x1 = CX - w / 2, CX + w / 2
    y1 = 1760
    y0 = y1 - h
    door(c, x0, y0, x1, y1)
    light_under_door(c, x0, x1, y1, k=k)
    if locks:
        for i, yy in enumerate((y0 + h * 0.3, y0 + h * 0.38, y0 + h * 0.62)):
            c.a.rectangle([x1 - 120, yy - 16, x1 - 40, yy + 16], fill=(170, 150, 100))
        # chain
        for i in range(8):
            cx_ = x1 - 220 + i * 22
            cy_ = y0 + h * 0.3 + math.sin(i / 7 * math.pi) * 40
            c.a.ellipse([cx_ - 11, cy_ - 7, cx_ + 11, cy_ + 7], outline=(190, 170, 120), width=4)
        c.light(x1 - 120, y0 + h * 0.4, 260, 300, (150, 170, 220), 1.0)
    # faint cold moonlight from the side
    c.light(80, 700, 500, 1100, (90, 110, 160), 0.7)
    c.ambient = 0.04
    return c.finish()


def s_front_door_far():
    c = Canvas()
    hall_geometry(c, (CX - 250, 620, CX + 250, 1500))
    x0, x1, y0, y1 = CX - 170, CX + 170, 820, 1500
    door(c, x0, y0, x1, y1)
    light_under_door(c, x0, x1, y1, k=0.8)
    c.light(CX, 1100, 400, 600, (90, 110, 160), 0.5)
    c.ambient = 0.03
    return c.finish()


def s_hallway(dark=False):
    c = Canvas()
    box = (CX - 230, 640, CX + 230, 1450)
    hall_geometry(c, box)
    # door at the end
    door(c, CX - 140, 860, CX + 140, 1450, ajar=0.35 if dark else 0.0)
    # wall clock 3:00 on right wall
    if not dark:
        cx_, cy_ = 1000, 560
        c.a.ellipse([cx_ - 90, cy_ - 90, cx_ + 90, cy_ + 90], fill=(200, 190, 170),
                    outline=(60, 45, 30), width=12)
        c.a.line([cx_, cy_, cx_, cy_ - 62], fill=(20, 20, 20), width=8)   # 12
        c.a.line([cx_, cy_, cx_ + 45, cy_], fill=(20, 20, 20), width=10)  # 3
        c.light(cx_, cy_, 260, 260, (200, 190, 160), 0.9)
        # ceiling lamp
        c.e.ellipse([CX - 60, 220, CX + 60, 280], fill=(200, 160, 100))
        c.light(CX, 400, 600, 800, (255, 200, 140), 1.1)
    else:
        c.light(CX, 1150, 300, 500, (100, 120, 170), 0.6)
    c.ambient = 0.03 if dark else 0.05
    return c.finish()


def s_note(burn=False):
    c = Canvas(base=(60, 42, 30))
    # wooden table grain
    rng = np.random.default_rng(3)
    for y in range(0, BH, 9):
        c.a.line([0, y, BW, y + rng.uniform(-6, 6)],
                 fill=(int(66 + rng.uniform(-10, 10)), 46, 32), width=5)
    paper = Image.new("RGBA", (760, 980), (226, 214, 186, 255))
    pd = ImageDraw.Draw(paper)
    for y in range(120, 960, 70):
        pd.line([40, y, 720, y], fill=(170, 180, 200, 255), width=2)
    hand = font(78, SERIF)
    pd.text((70, 170), "REAL PEOPLE", font=hand, fill=(30, 26, 40, 255))
    pd.text((70, 280), "KNOCK TWICE.", font=hand, fill=(30, 26, 40, 255))
    pd.text((70, 450), "NEVER OPEN", font=hand, fill=(120, 20, 20, 255))
    pd.text((70, 560), "FOR THREE.", font=hand, fill=(120, 20, 20, 255))
    pd.text((380, 760), "— Grandma", font=font(56, SERIF), fill=(30, 26, 40, 255))
    if burn:
        # charred edges via noisy distance-to-edge mask
        a = np.asarray(paper, np.float32)
        h, w = a.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w]
        d = np.minimum.reduce([xx, w - xx, yy, h - yy]).astype(np.float32)
        n = np.asarray(Image.fromarray((rng.random((h // 20, w // 20)) * 255).astype(np.uint8))
                       .resize((w, h), Image.BICUBIC), np.float32) / 255
        edge = d - n * 90
        a[..., :3] *= np.clip(edge / 60, 0.08, 1)[..., None]
        a[..., 3] = np.where(edge < 8, 0, 255)
        ember = (edge > 8) & (edge < 22)
        paper = Image.fromarray(a.astype(np.uint8), "RGBA")
        em = np.zeros((h, w, 3), np.uint8)
        em[ember] = (255, 110, 30)
        emi_patch = Image.fromarray(em).rotate(-6, expand=True, resample=Image.BICUBIC)
    rot = paper.rotate(-6, expand=True, resample=Image.BICUBIC)
    px, py = CX - rot.width // 2, 560
    c.alb.paste(rot, (px, py), rot)
    if burn:
        c.emi.paste(emi_patch, (px, py), Image.fromarray(
            (np.asarray(emi_patch).sum(2) > 0).astype(np.uint8) * 255))
    # candle light from bottom-left
    c.e.ellipse([150, 1780, 200, 1860], fill=(255, 190, 90))
    c.light(180, 1600, 700, 900, (255, 170, 90), 2.0)
    c.ambient = 0.03
    return c.finish(glow=20)


def s_bedroom():
    c = Canvas()
    wallpaper(c, 0, 0, BW, 1500, base=(70, 70, 82), stripe=(62, 62, 74))
    c.a.rectangle([0, 1500, BW, BH], fill=(40, 38, 44))
    moon_window(c, 120, 360, 560, 1000)
    # door on the right, closed, light under it
    door(c, 760, 560, 1120, 1500)
    light_under_door(c, 760, 1120, 1500, k=0.7)
    # bed foreground: blanket silhouette
    c.a.polygon([(0, 1650), (BW, 1580), (BW, BH), (0, BH)], fill=(80, 84, 110))
    c.a.polygon([(0, 1650), (BW, 1580), (BW, 1640), (0, 1720)], fill=(110, 114, 140))
    c.ambient = 0.03
    return c.finish()


def s_door_light(close=False):
    c = Canvas()
    if close:
        # low angle, bottom half of the door fills the frame
        wallpaper(c, 0, 0, BW, 1500)
        floor(c, 1500)
        door(c, 120, -400, 1120, 1500)
        light_under_door(c, 120, 1120, 1500, feet=True, k=1.2)
    else:
        wallpaper(c, 0, 0, BW, 1760)
        floor(c, 1760)
        door(c, CX - 280, 540, CX + 280, 1760)
        light_under_door(c, CX - 280, CX + 280, 1760, feet=True)
    c.ambient = 0.025
    return c.finish()


def s_window():
    c = Canvas()
    wallpaper(c, 0, 0, BW, BH, base=(60, 62, 70), stripe=(54, 56, 64))
    moon_window(c, 170, 320, 1070, 1700, rain=True, seed=5)
    # distant road lights
    for i, x in enumerate(np.linspace(260, 980, 6)):
        c.e.ellipse([x - 5, 1500 - i * 6, x + 5, 1510 - i * 6], fill=(220, 170, 90))
    c.ambient = 0.03
    return c.finish(glow=18)


PHONE = (CX - 330, 330, CX + 330, 1800)


def phone_base():
    c = Canvas(base=(30, 30, 36))
    x0, y0, x1, y1 = PHONE
    c.a.rounded_rectangle([x0 - 26, y0 - 26, x1 + 26, y1 + 26], 70, fill=(18, 18, 20))
    c.e.rounded_rectangle([x0, y0, x1, y1], 50, fill=(14, 14, 18))
    c.light(CX, 1100, 900, 1200, (120, 150, 230), 1.4)
    # fingers silhouette
    c.a.rounded_rectangle([x0 - 90, 1500, x0 + 40, 1640], 60, fill=(28, 22, 20))
    c.a.rounded_rectangle([x1 - 40, 1380, x1 + 90, 1500], 60, fill=(28, 22, 20))
    c.a.rounded_rectangle([x0 - 140, 1720, x1 + 140, BH + 200], 200, fill=(30, 24, 22))
    return c


def phone_header(c, name, sub="", y=None):
    x0, y0, x1, y1 = PHONE
    c.e.text((x0 + 40, y0 + 30), "3:07", font=font(34, FONTB), fill=(230, 230, 235))
    c.e.text((x1 - 40, y0 + 30), "12%", font=font(30), fill=(230, 90, 90), anchor="ra")
    c.e.rectangle([x0, y0 + 90, x1, y0 + 250], fill=(26, 26, 32))
    c.e.ellipse([CX - 45, y0 + 105, CX + 45, y0 + 195], fill=(90, 90, 105))
    c.e.text((CX, y0 + 150), name[0], font=font(48, FONTB), fill=(230, 230, 235), anchor="mm")
    c.e.text((CX, y0 + 222), name, font=font(34, FONTB), fill=(235, 235, 240), anchor="mm")
    if sub:
        c.e.text((CX, y0 + 280), sub, font=font(28), fill=(230, 90, 90), anchor="mm")


def bubble(c, text, y, mine, color=None):
    x0, y0, x1, y1 = PHONE
    f = font(40)
    tw = c.e.textlength(text, font=f)
    w = tw + 60
    if mine:
        bx1 = x1 - 30
        bx0 = bx1 - w
        col = color or (40, 110, 240)
    else:
        bx0 = x0 + 30
        bx1 = bx0 + w
        col = color or (58, 58, 66)
    c.e.rounded_rectangle([bx0, y, bx1, y + 86], 40, fill=col)
    c.e.text((bx0 + 30, y + 43), text, font=f, fill=(245, 245, 250), anchor="lm")


def s_phone(stage):
    c = phone_base()
    if stage == 1:
        phone_header(c, "Mom")
        bubble(c, "Are you outside?", 1250, True)
        c.e.text((PHONE[2] - 40, 1350), "Delivered", font=font(26), fill=(150, 150, 160),
                 anchor="ra")
    elif stage == 2:
        phone_header(c, "Mom")
        bubble(c, "Are you outside?", 1050, True)
        bubble(c, "Don't open it.", 1180, False)
        bubble(c, "Check the peephole.", 1290, False)
    elif stage == 3:
        x0, y0, x1, y1 = PHONE
        c.e.rounded_rectangle([x0, y0, x1, y1], 50, fill=(20, 22, 30))
        c.e.ellipse([CX - 110, 640, CX + 110, 860], fill=(90, 90, 105))
        c.e.text((CX, 750), "M", font=font(110, FONTB), fill=(235, 235, 240), anchor="mm")
        c.e.text((CX, 960), "Mom", font=font(70, FONTB), fill=(240, 240, 245), anchor="mm")
        c.e.text((CX, 1050), "Call Failed", font=font(44), fill=(235, 80, 80), anchor="mm")
        c.e.text((CX, 1110), "Phone is switched off", font=font(32), fill=(160, 160, 170),
                 anchor="mm")
        c.e.ellipse([CX - 80, 1480, CX + 80, 1640], fill=(220, 50, 50))
        for sgn in (-1, 1):
            c.e.line([CX - 34, 1560 - 34 * sgn, CX + 34, 1560 + 34 * sgn],
                     fill=(255, 255, 255), width=12)
    elif stage == 4:
        phone_header(c, "Mom")
        bubble(c, "Don't open it.", 1000, False)
        bubble(c, "Check the peephole.", 1110, False)
        bubble(c, "• • •", 1260, False)
    elif stage == 5:
        phone_header(c, "Me", sub="(this device)")
        bubble(c, "Are you outside?", 950, True)
        bubble(c, "Don't open it.", 1080, True, color=(150, 30, 30))
        bubble(c, "Check the peephole.", 1190, True, color=(150, 30, 30))
        c.e.text((CX, 1330), "Sent from: +1 (555) 0143", font=font(32), fill=(235, 80, 80),
                 anchor="mm")
    c.ambient = 0.02
    return c.finish(glow=24, bloom_k=0.3)


def s_peephole():
    # porch scene, fisheye-distorted, inside a black circle
    S = 1100
    p = Image.new("RGB", (S, S), (20, 20, 26))
    d = ImageDraw.Draw(p)
    d.rectangle([0, 0, S, 520], fill=(10, 14, 24))                   # night sky
    d.polygon([(0, 1100), (S, 1100), (760, 640), (340, 640)], fill=(78, 62, 48))  # porch
    for k in range(-5, 6):
        d.line([550 + k * 42, 640, 550 + k * 220, 1100], fill=(55, 42, 32), width=4)
    d.rectangle([0, 360, 340, 760], fill=(44, 44, 52))                # railing posts
    d.rectangle([760, 360, S, 760], fill=(44, 44, 52))
    for x in range(0, 340, 60):
        d.rectangle([x, 520, x + 16, 760], fill=(80, 80, 90))
    for x in range(780, S, 60):
        d.rectangle([x, 520, x + 16, 760], fill=(80, 80, 90))
    d.rectangle([340, 520, 760, 650], fill=(12, 16, 22))                # steps/yard dark
    # porch light glow (top)
    arr = np.asarray(p, np.float32)
    yy, xx = np.mgrid[0:S, 0:S]
    g = np.exp(-(((xx - 550) / 420) ** 2 + ((yy - 120) / 520) ** 2))
    arr = arr * (0.35 + 1.5 * g[..., None]) + g[..., None] * np.array([60, 50, 30])
    # fisheye remap
    nx, ny = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    r = np.sqrt(nx ** 2 + ny ** 2)
    rs = np.where(r > 0, np.tan(np.clip(r, 0, 1) * 0.95) / math.tan(0.95), 0)
    sx = np.clip((nx / np.maximum(r, 1e-6) * rs * 0.82 + 1) * S / 2, 0, S - 1).astype(int)
    sy = np.clip((ny / np.maximum(r, 1e-6) * rs * 0.82 + 1) * S / 2, 0, S - 1).astype(int)
    fish = arr[sy, sx]
    fish *= (1 - np.clip((r - 0.75) / 0.25, 0, 1) ** 2)[..., None]   # lens edge falloff
    fish[r > 1] = 0
    out = np.zeros((BH, BW, 3), np.float32)
    oy, ox = (BH - S) // 2, (BW - S) // 2
    out[oy:oy + S, ox:ox + S] = fish
    out = out / 255
    out = 1 - np.exp(-out * 1.5)
    return Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8))


def s_closet(close=False, open_=False, black=False):
    c = Canvas()
    wallpaper(c, 0, 0, BW, 1800, base=(66, 66, 76), stripe=(58, 58, 68))
    c.a.rectangle([0, 1800, BW, BH], fill=(42, 40, 46))
    if close:
        x0, y0, x1, y1 = 60, -200, 1180, 2000
    else:
        x0, y0, x1, y1 = CX - 340, 420, CX + 340, 1800
    w = x1 - x0
    if open_:
        c.a.rectangle([x0 - 26, y0 - 26, x1 + 26, y1], fill=(120, 110, 100))
        c.a.rectangle([x0, y0, x1, y1], fill=(0, 0, 0))
        # door swung open (thin parallelogram on the left)
        c.a.polygon([(x0 - 26, y0 - 26), (x0 - 200, y0 + 60), (x0 - 200, y1 - 40),
                     (x0 - 26, y1)], fill=(96, 92, 100))
        # hanging clothes silhouettes, barely visible
        for i in range(5):
            hx = x0 + 80 + i * (w - 160) / 4
            c.a.polygon([(hx - 50, y0 + 160), (hx + 50, y0 + 160), (hx + 70, y0 + 700),
                         (hx - 70, y0 + 700)], fill=(14, 14, 18))
        # two faint pale eyes deep inside
        ey = y0 + (y1 - y0) * 0.36
        for ex in (CX - 55, CX + 55):
            c.e.ellipse([ex - 10, ey - 6, ex + 10, ey + 6], fill=(120, 120, 110))
    else:
        # two sliding/bifold doors, one slightly open -> black gap
        c.a.rectangle([x0 - 26, y0 - 26, x1 + 26, y1], fill=(120, 110, 100))
        c.a.rectangle([x0, y0, x1, y1], fill=(150, 146, 150))
        for k in range(1, 4):
            xx = x0 + w * k / 4
            c.a.line([xx, y0, xx, y1], fill=(110, 106, 112), width=6)
        for yy in range(int(y0) + 40, int(y1), 46):
            c.a.line([x0 + 20, yy, x1 - 20, yy], fill=(128, 124, 130), width=4)  # louvres
        if not black:
            gap = 0.11 if close else 0.08
            c.a.rectangle([CX - w * gap / 2, y0, CX + w * gap / 2, y1], fill=(0, 0, 0))
            if close:
                # fingertips at the edge of the gap (no gore, just pale shapes)
                for i in range(4):
                    fy = y0 + (y1 - y0) * 0.45 + i * 46
                    c.a.rounded_rectangle([CX - w * gap / 2 - 6, fy, CX - w * gap / 2 + 30,
                                           fy + 32], 14, fill=(170, 168, 160))
    c.light(150, 300, 600, 900, (100, 120, 180), 0.9)   # moonlight from window off-screen
    c.ambient = 0.02 if not black else 0.012
    return c.finish()


def s_scare():
    """Tasteful jump frame: a gaunt pale face, no mouth, sinking into darkness."""
    img = np.zeros((BH, BW, 3), np.float32)
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    cx, cy = CX + 40, BH * 0.43
    # long narrow head, slightly tilted
    ang = 0.12
    u = (xx - cx) * math.cos(ang) + (yy - cy) * math.sin(ang)
    v = -(xx - cx) * math.sin(ang) + (yy - cy) * math.cos(ang)
    d = (u / 230) ** 2 + (v / 470) ** 2
    shade = np.clip(1 - d, 0, 1) ** 0.35
    # side light: left half fades into black
    side = np.clip((u + 330) / 420, 0, 1) ** 0.7
    lower = np.clip(1 - (v - 170) / 330, 0, 1)        # chin dissolves into dark
    base = shade * side * lower
    img += base[..., None] * np.array([1.0, 1.0, 0.95])
    # sunken eye sockets: soft dark smears, uneven sizes
    for ex, ey, rx, ry in ((-92, -95, 80, 112), (96, -85, 70, 100)):
        ex_, ey_ = cx + ex, cy + ey
        e = np.exp(-(((xx - ex_) / rx) ** 2 + ((yy - ey_) / ry) ** 2) * 0.9)
        img *= (1 - 0.97 * e)[..., None]
    # cheek hollows
    for ex in (-120, 120):
        e = np.exp(-(((xx - cx - ex) / 70) ** 2 + ((yy - cy - 120) / 140) ** 2))
        img *= (1 - 0.45 * e)[..., None]
    n = np.random.default_rng(9).random((BH // 6, BW // 6)).astype(np.float32)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((BW, BH), Image.BICUBIC),
                   np.float32)[..., None] / 255
    img = img * (0.8 + 0.2 * n)
    img[..., 0] *= 1.05
    return Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(2))


SCENES = {
    "front_door": lambda: s_front_door(),
    "front_door_far": s_front_door_far,
    "front_door_locks": lambda: s_front_door(scale=1.25, locks=True, k=0.6),
    "hallway": lambda: s_hallway(False),
    "hallway_dark": lambda: s_hallway(True),
    "note": lambda: s_note(False),
    "note_burn": lambda: s_note(True),
    "bedroom": s_bedroom,
    "door_light": lambda: s_door_light(False),
    "door_close": lambda: s_door_light(True),
    "window": s_window,
    "phone_1": lambda: s_phone(1),
    "phone_2": lambda: s_phone(2),
    "phone_3": lambda: s_phone(3),
    "phone_4": lambda: s_phone(4),
    "phone_5": lambda: s_phone(5),
    "peephole": s_peephole,
    "closet": lambda: s_closet(),
    "closet_close": lambda: s_closet(close=True),
    "closet_open": lambda: s_closet(open_=True),
    "closet_black": lambda: s_closet(black=True),
    "scare": s_scare,
}


def build_all(out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(exist_ok=True)
    for name, fn in SCENES.items():
        fn().save(out_dir / f"{name}.png")
    return out_dir


if __name__ == "__main__":
    d = build_all(Path(__file__).resolve().parent / "shots")
    print("scenes in", d)
