#!/usr/bin/env python3
"""Three 1280x720 thumbnail variants → output/thumb_A|B|C.jpg (honest: every image/line is in the episode)."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render as R  # noqa: E402

TW, TH = 1280, 720


def load(key, cx=0.5, cy=0.5, z=1.0, flip=False):
    p = R.PLATES / f"{key}.jpg"
    im = Image.open(p if p.exists() else R.SHOTS / f"{key}.png").convert("RGB")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = im.size
    cw, ch = w / z, h / z
    x0 = min(max(0, cx * w - cw / 2), w - cw)
    y0 = min(max(0, cy * h - ch / 2), h - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((TW, TH), Image.LANCZOS)


def pop(im, sat=1.25, con=1.12, bri=1.04):
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(con)
    return ImageEnhance.Brightness(im).enhance(bri)


def big_text(im, lines, x, y, size=118, color=(255, 214, 120), stroke=10, align="left", font="anton"):
    d = ImageDraw.Draw(im)
    f = R.font(font, size)
    for i, (txt, col) in enumerate(lines):
        tw = d.textlength(txt, font=f)
        xx = x if align == "left" else x - tw if align == "right" else x - tw / 2
        yy = y + i * int(size * 1.02)
        glow = Image.new("RGBA", im.size)
        gd = ImageDraw.Draw(glow)
        gd.text((xx, yy), txt, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 8, stroke_fill=(0, 0, 0, 255))
        glow = glow.filter(ImageFilter.GaussianBlur(10))
        im.alpha_composite(glow)
        d = ImageDraw.Draw(im)
        d.text((xx, yy), txt, font=f, fill=(*(col or color), 255), stroke_width=stroke, stroke_fill=(15, 8, 4, 255))
    return im


def lamp_badge(im, who, oil, x, y, scale=1.0):
    arr = R.lamp_img(who, oil)
    b = Image.fromarray(arr)
    b = b.resize((int(b.width * scale), int(b.height * scale)), Image.LANCZOS)
    im.alpha_composite(b, (x, y))
    return im


def vign(im, k=0.55):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - k * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 2
    a = np.asarray(im.convert("RGB")).astype(np.float32) * np.clip(v, 0, 1)[..., None]
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")


def thumb_a():
    """Ren's face in lamplight + Lan's lamp countdown."""
    im = vign(pop(load("c_face", 0.5, 0.42, 1.25)).convert("RGBA"))
    im = lamp_badge(im, "HU LAN", "41 DAYS", 40, 40, 1.1)
    return big_text(im, [("41 DAYS", (255, 120, 80)), ("TO SAVE HER", None)], 40, 420, 120)


def thumb_b():
    """Split: Ren (left) | Lan (right), lamp over Lan."""
    left = pop(load("l_ren_frozen", 0.5, 0.42, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    right = pop(load("l_lan_smile", 0.5, 0.4, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    im = Image.new("RGB", (TW, TH))
    im.paste(left, (0, 0))
    im.paste(right, (TW // 2, 0))
    im = vign(im, 0.4)
    d = ImageDraw.Draw(im)
    d.polygon([(TW // 2 - 6, 0), (TW // 2 + 14, 0), (TW // 2 + 6, TH), (TW // 2 - 14, TH)], fill=(255, 190, 90))
    im = lamp_badge(im, "HU LAN", "41 DAYS", TW // 2 + 40, 30, 0.95)
    return big_text(im, [("HE CAME BACK", None), ("FOR HER", (255, 120, 80))], TW // 2, 450, 104, align="center")


def thumb_c():
    """Kindle: hundreds of lamp flames streaming into his hand."""
    im = vign(pop(load("w3_kindle", 0.5, 0.45, 1.1), 1.3, 1.15)).convert("RGBA")
    im = big_text(im, [("HE DIED.", None), ("HE CAME BACK.", (255, 120, 80))], TW - 40, 40, 112, align="right")
    return im


# ── Episode 2 ──
def thumb2_a():
    """The Drowned Bride, face close, black water + the question she asks."""
    im = vign(pop(load("mb_bride_close", 0.5, 0.42, 1.2), 1.15, 1.15)).convert("RGBA")
    return big_text(im, [("WHOSE OIL", None), ("ARE YOU BURNING?", (120, 200, 255))], 40, 430, 104)


def thumb2_b():
    """Split: Ren (left) | Lan (right) with one day left on her lamp — the temptation."""
    left = pop(load("r4_ren_face", 0.5, 0.42, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    right = pop(load("dl_lan_hum", 0.5, 0.4, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    im = Image.new("RGB", (TW, TH))
    im.paste(left, (0, 0))
    im.paste(right, (TW // 2, 0))
    im = vign(im, 0.4)
    d = ImageDraw.Draw(im)
    d.polygon([(TW // 2 - 6, 0), (TW // 2 + 14, 0), (TW // 2 + 6, TH), (TW // 2 - 14, TH)], fill=(255, 190, 90))
    im = lamp_badge(im, "HU LAN", "1 DAY", TW // 2 + 40, 30, 0.95)
    return big_text(im, [("STEAL A LIFE", None), ("TO SAVE HERS?", (255, 120, 80))], TW // 2, 450, 104, align="center")


def thumb2_c():
    """The arrogant heir in the mud, golden beads everywhere."""
    im = vign(pop(load("gl_mud", 0.3, 0.45, 2.0), 1.3, 1.15)).convert("RGBA")
    return big_text(im, [("HE BEAT", None), ("THE BANK.", (255, 200, 80))], TW - 40, 40, 120, align="right")


# ── Episode 3 ──
def thumb3_a():
    """Ren drinking the poisoned cup + the System warning."""
    im = vign(pop(load("bq_drink", 0.5, 0.42, 1.2), 1.2, 1.15)).convert("RGBA")
    return big_text(im, [("LETHAL OIL.", (255, 90, 70)), ("HE DRANK IT.", None)], TW - 40, 420, 112, align="right")


def thumb3_b():
    """Split: Ren with the cup (left) | Feng alarmed (right)."""
    left = pop(load("bq_ren_cup", 0.5, 0.42, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    right = pop(load("bq_feng_alarm", 0.5, 0.4, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    im = Image.new("RGB", (TW, TH))
    im.paste(left, (0, 0))
    im.paste(right, (TW // 2, 0))
    im = vign(im, 0.4)
    d = ImageDraw.Draw(im)
    d.polygon([(TW // 2 - 6, 0), (TW // 2 + 14, 0), (TW // 2 + 6, TH), (TW // 2 - 14, TH)], fill=(255, 190, 90))
    return big_text(im, [("HE KNEW", None), ("IT WAS POISON", (255, 90, 70))], TW // 2, 450, 104, align="center")


def thumb3_c():
    """The Gold heir in the koi pond."""
    im = vign(pop(load("cg_jin_pond", 0.5, 0.45, 1.15), 1.3, 1.15)).convert("RGBA")
    return big_text(im, [("BROOM FORM:", None), ("MOPPING.", (120, 200, 255))], 40, 40, 116)


# ── Episode 4 ──
def thumb4_a():
    """Tao in the frozen jade rain, holding the lamp."""
    im = vign(pop(load("jr_palm", 0.5, 0.45, 1.15), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("THE KINDEST MAN", None), ("ON THE MOUNTAIN", (120, 255, 170))], TW - 40, 450, 100, align="right")


def thumb4_b():
    """Split: Ren (left) | Tao (right) in the rain — the traitor is family."""
    left = pop(load("jr_ren", 0.5, 0.4, 1.3)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    right = pop(load("jr_tao", 0.5, 0.38, 1.4)).crop((TW // 4, 0, TW // 4 + TW // 2, TH))
    im = Image.new("RGB", (TW, TH))
    im.paste(left, (0, 0))
    im.paste(right, (TW // 2, 0))
    im = vign(im, 0.4)
    d = ImageDraw.Draw(im)
    d.polygon([(TW // 2 - 6, 0), (TW // 2 + 14, 0), (TW // 2 + 6, TH), (TW // 2 - 14, TH)], fill=(120, 255, 170))
    return big_text(im, [("THE TRAITOR", None), ("IS FAMILY", (120, 255, 170))], TW // 2, 450, 110, align="center")


def thumb4_c():
    """The Censor's nephew with his own verdict in ink."""
    im = vign(pop(load("gs_inked", 0.5, 0.42, 1.2), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("HIS OWN", None), ("VERDICT.", (150, 180, 255))], 40, 40, 120)


def thumb5_a():
    """Ah-Mei smiling, with her lamp badge — chosen by Heaven."""
    im = vign(pop(load("am_face", 0.5, 0.42, 1.15), 1.2, 1.12)).convert("RGBA")
    im = big_text(im, [("HEAVEN", None), ("CHOSE HER.", (235, 235, 255))], 40, 40, 120)
    return big_text(im, [("I SAID NO.", (255, 190, 90))], 40, 520, 110)


def thumb5_b():
    """The Ferryman rowing under the giant moon — the moon is hungry."""
    im = vign(pop(load("h5_wushen", 0.5, 0.45, 1.1), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("THE MOON", None), ("IS HUNGRY", (235, 235, 255))], TW - 40, 450, 120, align="right")


def thumb5_c():
    """The Whale Gate's young master in the harbor mud with a paper boat on his head."""
    im = vign(pop(load("pl_boats_head", 0.5, 0.42, 1.15), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("EVEN THE TIDE", None), ("PAYS RENT.", (255, 190, 90))], 40, 40, 110)


def frame6(name, cx=0.5, cy=0.5, z=1.0):
    """Ep6+: thumbnails start from clean rig-rendered frames (scene.py --thumbs → build/ep6/thumb_src_<name>.jpg)."""
    from epcfg import EPB
    im = Image.open(EPB / f"thumb_src_{name}.jpg").convert("RGB")
    w, h = im.size
    cw, ch = w / z, h / z
    x0 = min(max(0, cx * w - cw / 2), w - cw)
    y0 = min(max(0, cy * h - ch / 2), h - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((TW, TH), Image.LANCZOS)


def thumb6_a():
    """Xue Ning close-up — the sword that never existed."""
    im = vign(pop(frame6("A", 0.5, 0.45, 1.0), 1.2, 1.12)).convert("RGBA")
    im = big_text(im, [("SHE WASN'T", None), ("IN MY", (235, 235, 255))], 40, 40, 118)
    return big_text(im, [("PAST LIFE.", (255, 190, 90))], 40, 520, 118)


def thumb6_b():
    """Ren catching the third stroke between flaming palms."""
    im = vign(pop(frame6("B", 0.5, 0.5, 1.0), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("THREE", None), ("STRIKES.", (255, 190, 90))], TW - 40, 400, 140, align="right")


def thumb6_c():
    """Gu Shan dripping with registration ink."""
    im = vign(pop(frame6("C", 0.5, 0.45, 1.0), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("PAID IN", None), ("INK.", (255, 190, 90))], 40, 40, 130)


def thumb7_a():
    """Stroke nine hundred — one white cut across the frozen lantern arena."""
    im = vign(pop(frame6("A", 0.5, 0.45, 1.0), 1.2, 1.12)).convert("RGBA")
    im = big_text(im, [("STROKE", None), ("NINE", (235, 235, 255))], 40, 40, 128)
    return big_text(im, [("HUNDRED.", (255, 190, 90))], 40, 520, 128)


def thumb7_b():
    """Ren and the Collector meet in mid-air under falling lanterns."""
    im = vign(pop(frame6("B", 0.5, 0.5, 1.0), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("I OWE", None), ("61 YEARS.", (255, 190, 90))], TW - 40, 400, 132, align="right")


def thumb7_c():
    """The Collector's split coin mask."""
    im = vign(pop(frame6("C", 0.5, 0.45, 1.0), 1.25, 1.15)).convert("RGBA")
    return big_text(im, [("PAYMENT", None), ("IS DUE.", (255, 190, 90))], 40, 40, 130)


THUMBS = {1: (thumb_a, thumb_b, thumb_c), 2: (thumb2_a, thumb2_b, thumb2_c),
          3: (thumb3_a, thumb3_b, thumb3_c),
          4: (thumb4_a, thumb4_b, thumb4_c), 5: (thumb5_a, thumb5_b, thumb5_c),
          6: (thumb6_a, thumb6_b, thumb6_c), 7: (thumb7_a, thumb7_b, thumb7_c)}


def main():
    from epcfg import EP
    for k, f in zip("ABC", THUMBS[EP]):
        im = f().convert("RGB")
        im.save(R.OUT / f"thumb_{k}.jpg", quality=92)
        print("thumb", k)


if __name__ == "__main__":
    main()
