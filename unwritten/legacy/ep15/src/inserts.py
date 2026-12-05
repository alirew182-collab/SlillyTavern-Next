"""Full-frame 'insert' shots: book, pages, phone, evidence board, close-ups, map, north,
cliché panels, title cards. Each returns an RGBA frame for (w, h) at time t (seconds into shot)."""
import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

import backgrounds as BGS
import characters as CH
from common import BG, CYAN, FIRE, GOLD, INK, SHADOW, WHITE, ease_out, font

RNG = np.random.default_rng(3)


def _canvas(w, h, top=BG, bottom=SHADOW):
    return BGS.vgrad(top, bottom, (w, h))


def _parchment(w, h, seed=1, burn=False):
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w, 4), np.float32)
    a[..., 0], a[..., 1], a[..., 2], a[..., 3] = 232, 218, 186, 255
    n = rng.normal(0, 1, (h // 8 + 1, w // 8 + 1))
    n = np.kron(n, np.ones((8, 8)))[:h, :w]
    a[..., :3] += n[..., None] * 6
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.minimum.reduce([xx, w - xx, yy, h - yy]).astype(np.float32)
    a[..., :3] *= np.clip(0.75 + dist / 120, 0.75, 1)[..., None]
    if burn:
        edge = dist - rng.uniform(0, 1, (h, w)) * 18 - 30
        a[..., :3] *= np.clip(edge / 40, 0.1, 1)[..., None]
        a[..., 3] = np.where(edge < 0, 0, 255)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def _faux_text(d, x0, y0, w, rows, line_h=34, color=(70, 60, 50, 255), seed=4, start=0):
    rng = np.random.default_rng(seed)
    for r in range(rows):
        x = x0
        while x < x0 + w - 40:
            ww = rng.uniform(24, 110)
            if x + ww > x0 + w:
                break
            d.rounded_rectangle([x, y0 + r * line_h, x + ww, y0 + r * line_h + 12], 5, fill=color)
            x += ww + rng.uniform(12, 20)


def title_card(w, h, t, text="THREE DAYS EARLIER"):
    im = Image.new("RGBA", (w, h), (4, 5, 12, 255))
    d = ImageDraw.Draw(im)
    k = min(len(text), int(t * 18))
    f = font("anton", int(h * 0.1))
    d.text((w / 2, h / 2), text[:k], font=f, fill=WHITE + (255,), anchor="mm")
    d.line([(w / 2 - h * 0.35, h / 2 + h * 0.09), (w / 2 + h * 0.35, h / 2 + h * 0.09)],
           fill=CYAN + (int(255 * min(1, t)),), width=4)
    return im


@lru_cache(maxsize=4)
def _book_cover(w, h):
    im = _canvas(w, h, (6, 8, 20), (20, 24, 50))
    bw, bh = int(min(w, h) * 0.5), int(min(w, h) * 0.7)
    x0, y0 = (w - bw) // 2, (h - bh) // 2 - (int(h * 0.06) if w > h else 0)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0 + 18, y0 + 18, x0 + bw + 18, y0 + bh + 18], 20, fill=(0, 0, 0, 160))
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 16, fill=(70, 22, 28), outline=INK, width=8)
    d.rectangle([x0 + 30, y0 + 30, x0 + bw - 30, y0 + bh - 30], outline=GOLD, width=5)
    cx = w / 2
    # emblem: crown over ash flame
    cy = y0 + bh * 0.42
    s = bw * 0.22
    d.polygon([(cx - s, cy), (cx - s, cy - s * 0.7), (cx - s * 0.5, cy - s * 0.3), (cx, cy - s),
               (cx + s * 0.5, cy - s * 0.3), (cx + s, cy - s * 0.7), (cx + s, cy)], fill=GOLD, outline=INK)
    d.polygon([(cx, cy + s * 0.2), (cx - s * 0.4, cy + s * 0.9), (cx, cy + s * 0.7), (cx + s * 0.4, cy + s * 0.9)],
              fill=(150, 140, 140))
    d.text((cx, y0 + bh * 0.74), "CROWN OF ASH", font=font("anton", int(bw * 0.12)), fill=GOLD, anchor="mm")
    d.text((cx, y0 + bh * 0.84), "a web novel · 300 chapters", font=font("sans", int(bw * 0.04), "SemiBold"),
           fill=(230, 200, 150), anchor="mm")
    BGS.glow(im, GOLD, (cx - bw * 0.6, y0 - 60, cx + bw * 0.6, y0 + bh + 60), 90, 50)
    return im


def book_cover(w, h, t, **kw):
    return _book_cover(w, h).copy()


def book_page(w, h, t, text=None, flags=()):
    im = _canvas(w, h, (10, 10, 18), (24, 20, 30))
    land = w > h
    pw, ph = int(min(w * 0.7, h * 0.95)), int(min(h * (0.74 if land else 0.86), w * 1.3))
    page = _parchment(pw, ph, 2, burn="burning" in flags)
    d = ImageDraw.Draw(page)
    head = "CHAPTER 297" if "red_ink" in flags else ("DRAFT" if "crossed" in flags else "CHAPTER 3")
    head = next((f[5:].replace("_", " ") for f in flags if str(f).startswith("head:")), head)
    d.text((pw / 2, 60), head, font=font("anton", 54), fill=(80, 40, 40, 255), anchor="mm")
    _faux_text(d, 60, 120, pw - 120, max(4, (ph - 200) // 40), 40)
    if "red_ink" in flags:
        for r_ in range(2, 9):
            d.line([(60, 120 + r_ * 40 + 6), (pw - 60, 120 + r_ * 40 + 2)], fill=(190, 20, 30, 220), width=6)
    if "crossed" in flags:
        for r_ in range(1, 12, 2):
            d.line([(60, 120 + r_ * 40 + 6), (pw - 60, 120 + r_ * 40 + 2)], fill=(160, 30, 40, 200), width=5)
    if "highlight" in flags:
        d.rectangle([60, 120 + 40 * 6 - 8, pw - 60, 120 + 40 * 6 + 22], fill=(255, 220, 60, 140))
    if "elsa_name" in flags:
        d.text((pw / 2, ph * 0.6), "ELSA — head maid", font=font("sans", 40), fill=(60, 50, 40, 255), anchor="mm")
        k = ease_out(t / 0.8)
        d.line([(pw / 2 - 230, ph * 0.6), (pw / 2 - 230 + 460 * k, ph * 0.6)], fill=FIRE + (255,), width=8)
    if text:
        k = min(len(text), int(t * 22))
        f = font("anton", int(pw * 0.13 if len(text) < 10 else pw * 0.08))
        d.rounded_rectangle([40, ph * 0.38, pw - 40, ph * 0.62], 12, fill=(250, 244, 225, 245), outline=INK, width=4)
        d.text((pw / 2, ph * 0.5), f"“{text[:k]}”", font=f, fill=(40, 30, 30, 255), anchor="mm")
    if "glow" in flags:
        BGS.glow(im, CYAN, (w / 2 - pw * 0.7, h / 2 - ph * 0.7, w / 2 + pw * 0.7, h / 2 + ph * 0.7), 80, 90)
    im.alpha_composite(page, ((w - pw) // 2, (h - ph) // 2 - (int(h * 0.07) if land else 0)))
    if "burning" in flags:
        dd = ImageDraw.Draw(im)
        BGS.flames(dd, (w - pw) // 2, (w + pw) // 2, (h + ph) // 2 + 30, ph * 0.25, 10, int(t * 6))
    return im


def phone(w, h, t, flags=(), text=None):
    im = BGS.composite("modern").crop(((2150 - min(2150, w * 2150 // max(w, h))) // 2, 0,
                                       2150, 2150)).resize((w, h)).convert("RGBA")
    im = Image.fromarray((np.asarray(im, np.float32) * 0.45).astype(np.uint8), "RGBA")
    pw, ph = int(min(w, h) * 0.42), int(min(w, h) * 0.82)
    x0, y0 = (w - pw) // 2, (h - ph) // 2
    BGS.glow(im, (120, 200, 255), (x0 - 160, y0 - 160, x0 + pw + 160, y0 + ph + 160), 80, 110)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0 - 16, y0 - 16, x0 + pw + 16, y0 + ph + 16], 50, fill=(14, 14, 18, 255), outline=INK, width=6)
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 40, fill=(18, 22, 34, 255))
    f = font("sans", int(pw * 0.05), "SemiBold")
    fb = font("sans", int(pw * 0.055), "ExtraBold")
    ch399 = "ch399" in flags
    d.text((x0 + 30, y0 + 40), f"Crown of Ash · Ch. {next((f_[3:] for f_ in flags if f_.startswith('ch:')), None) or (399 if ch399 else (358 if 'reader' in flags else 300))} · Comments", font=f, fill=(170, 180, 200, 255))
    cy = y0 + ph * 0.25
    for i, (u, c) in enumerate((("ashfan99", "best novel ever!!"), ("lucienstan", "my king deserved better"))):
        d.ellipse([x0 + 30, cy, x0 + 90, cy + 60], fill=(80, 90, 130, 255))
        d.text((x0 + 105, cy + 4), u, font=fb, fill=(220, 225, 240, 255))
        d.text((x0 + 105, cy + 40), c, font=f, fill=(200, 205, 220, 255))
        cy += 120
    msg = "Please write chapter 400. We're still here." if ch399 else "Worst ending ever. I could write it better."
    reader = "reader" in flags and bool(text)
    if reader:
        msg = text
    k = min(len(msg), int(t * 26)) if not ("ch399" in flags and "author_reply" in flags) else len(msg)
    d.rounded_rectangle([x0 + 20, cy, x0 + pw - 20, cy + 150], 18, fill=(40, 60, 100, 255), outline=CYAN + (255,), width=3)
    d.text((x0 + 40, cy + 14), "night_reader_17" if reader else "you", font=fb, fill=CYAN + (255,))
    # wrap
    words, line, lines = msg[:k].split(" "), "", []
    for wd in words:
        if d.textlength(line + " " + wd, font=f) > pw - 90:
            lines.append(line)
            line = wd
        else:
            line = (line + " " + wd).strip()
    lines.append(line)
    for j, ln in enumerate(lines[:2]):
        col = (255, 240, 120, 255) if ((text and "write it better" in ln) or reader) else (235, 240, 250, 255)
        d.text((x0 + 40, cy + 56 + j * 42), ln, font=f, fill=col)
    if "author_reply" in flags and text:
        ny = y0 + ph * 0.5 if not ch399 else cy + 175
        k = ease_out(t / 0.4)
        d.rounded_rectangle([x0 + 20, ny + (1 - k) * 200, x0 + pw - 20, ny + (140 if ch399 else 300) + (1 - k) * 200], 18,
                            fill=(60, 44, 10, 255), outline=GOLD + (255,), width=4)
        d.text((x0 + 40, ny + 14 + (1 - k) * 200), "Author" if ch399 else "ashfan99 (Author)", font=fb, fill=GOLD + (255,))
        shown = text[:int(max(0, t - 0.3) * 34)]
        ws_, ln_, ls_ = shown.split(" "), "", []
        for wd in ws_:
            if d.textlength(ln_ + " " + wd, font=f) > pw - 90:
                ls_.append(ln_)
                ln_ = wd
            else:
                ln_ = (ln_ + " " + wd).strip()
        ls_.append(ln_)
        for j, ln in enumerate(ls_[:5]):
            d.text((x0 + 40, ny + 62 + j * 42 + (1 - k) * 200), ln, font=f, fill=(255, 240, 210, 255))
    if "flood" in flags:
        fans = ["LET KAI LIVE", "don't you dare kill the butler", "#JusticeForButler2", "I will riot",
                "the butler carried this arc", "LET HIM LIVE 😭", "dropping this novel if he dies",
                "Kai deserves a happy ending", "plot armor for the butler pls", "LET KAI LIVE"]
        n_show = min(len(fans), int(t * 5) + 1)
        for j in range(n_show):
            by = y0 + ph * 0.42 + j * 62 - max(0, n_show - 7) * 62
            if by < y0 + ph * 0.35 or by > y0 + ph - 70:
                continue
            d.rounded_rectangle([x0 + 20, by, x0 + pw - 20, by + 54], 14, fill=(40, 30, 60, 255), outline=(180, 140, 255, 255), width=2)
            d.text((x0 + 36, by + 27), fans[j], font=f, fill=(240, 230, 255, 255), anchor="lm")
    if "typing" in flags:
        d.rounded_rectangle([x0 + 20, y0 + ph * 0.8, x0 + pw - 20, y0 + ph * 0.8 + 70], 18, fill=(30, 40, 60, 255),
                            outline=CYAN + (255,), width=3)
        dots = "." * (1 + int(t * 3) % 3)
        d.text((x0 + 40, y0 + ph * 0.8 + 35), "Reply to ashfan99" + dots, font=f, fill=(180, 200, 230, 255), anchor="lm")
    if any(str(x).startswith("text:Please") for x in flags):
        d.rounded_rectangle([x0 + 20, y0 + ph * 0.72, x0 + pw - 20, y0 + ph * 0.72 + 110], 18, fill=(20, 70, 110, 255),
                            outline=CYAN + (255,), width=3)
        d.text((x0 + 40, y0 + ph * 0.72 + 14), "you → ashfan99", font=fb, fill=CYAN + (255,))
        d.text((x0 + 40, y0 + ph * 0.72 + 60), "Please don't kill me."[:int(t * 18)], font=f, fill=(235, 245, 255, 255))
    if "author_msg" in flags:
        ny = y0 + ph * 0.62
        k = ease_out(t / 0.5)
        d.rounded_rectangle([x0 + 20, ny + (1 - k) * 200, x0 + pw - 20, ny + 230 + (1 - k) * 200], 18,
                            fill=(60, 44, 10, 255), outline=GOLD + (255,), width=4)
        d.text((x0 + 40, ny + 16 + (1 - k) * 200), "ashfan99 replied to you", font=fb, fill=GOLD + (255,))
        msg2 = "You're doing great, Kai. Ch. 301 is coming. I wrote you in."
        words2, line2, lines2 = msg2[:int(max(0, t - 0.5) * 30)].split(" "), "", []
        for wd in words2:
            if d.textlength(line2 + " " + wd, font=f) > pw - 90:
                lines2.append(line2)
                line2 = wd
            else:
                line2 = (line2 + " " + wd).strip()
        lines2.append(line2)
        for j, ln in enumerate(lines2[:3]):
            d.text((x0 + 40, ny + 64 + j * 42 + (1 - k) * 200), ln, font=f, fill=(255, 240, 210, 255))
    if "glitch" in flags:
        arr = np.asarray(im).copy()
        rng = np.random.default_rng(int(t * 24))
        for _ in range(10):
            y = int(rng.integers(0, h - 30))
            k = int(rng.integers(5, 30))
            arr[y:y + k] = np.roll(arr[y:y + k], int(rng.integers(-60, 60)), axis=1)
        arr[..., 0] = np.roll(arr[..., 0], 8, axis=1)
        im = Image.fromarray(arr, "RGBA")
        BGS.glow(im, FIRE, (0, 0, w, h), 200, 60)
    return im


def uniform_tag(w, h, t, **kw):
    im = _canvas(w, h, (16, 18, 28), (8, 8, 14))
    d = ImageDraw.Draw(im)
    for y in range(0, h, 14):       # fabric weave
        d.line([(0, y), (w, y + 6)], fill=(26, 28, 40, 255), width=4)
    tw, th = int(min(w, h) * 0.75), int(min(w, h) * 0.26)
    x0, y0 = (w - tw) // 2, (h - th) // 2
    d.rounded_rectangle([x0 + 12, y0 + 16, x0 + tw + 12, y0 + th + 16], 20, fill=(0, 0, 0, 160))
    d.rounded_rectangle([x0, y0, x0 + tw, y0 + th], 20, fill=(200, 160, 80, 255), outline=INK, width=8)
    d.rounded_rectangle([x0 + 18, y0 + 18, x0 + tw - 18, y0 + th - 18], 14, outline=(140, 100, 40, 255), width=4)
    d.text((w / 2, h / 2), "BUTLER #2", font=font("anton", int(th * 0.55)), fill=(50, 30, 10, 255), anchor="mm")
    BGS.glow(im, (255, 230, 160), (x0, y0 - th, x0 + tw * 0.5, y0 + th * 0.4), 60, 70)
    return im


CLUES = [("CURTAINS", "LAMP OIL"), ("SEAL", "GREY ASH INK"), ("SONG", "NORTHERN LULLABY")]


RULES_EP2 = [("RULE 1", "A NAMED CHARACTER SAYS 'KAI' = MORE TIME"),
             ("RULE 2", "THE EDITOR CAN'T TOUCH A WATCHED SCENE")]


def rules_board(w, h, t, flags=()):
    im = _canvas(w, h, (60, 40, 30), (40, 28, 22))
    d = ImageDraw.Draw(im)
    d.text((w / 2, h * 0.1), "HOW TO NOT BE DELETED", font=font("anton", int(min(w, h) * 0.07)),
           fill=(245, 235, 210, 255), anchor="mm", stroke_width=4, stroke_fill=INK)
    show = 2 if "watched" in flags else 1
    for i, (k, v) in enumerate(RULES_EP2[:show]):
        y = h * (0.32 + i * 0.22)
        cw, ch = w * 0.7, h * 0.16
        a = ease_out((t - (0.2 if i == show - 1 else -1)) / 0.4)
        d.rectangle([w / 2 - cw / 2 + 10, y - ch / 2 + 12, w / 2 + cw / 2 + 10, y + ch / 2 + 12], fill=(0, 0, 0, 120))
        d.rectangle([w / 2 - cw / 2, y - ch / 2, w / 2 + cw / 2, y + ch / 2], fill=(240, 232, 210, int(255 * a)),
                    outline=INK, width=5)
        d.text((w / 2, y - ch * 0.18), k, font=font("anton", int(ch * 0.3)), fill=(120, 30, 30, int(255 * a)), anchor="mm")
        d.text((w / 2, y + ch * 0.2), v, font=font("sans", int(ch * 0.2)), fill=(30, 30, 40, int(255 * a)), anchor="mm")
        if i == show - 1:
            BGS.glow(im, CYAN, (w / 2 - cw * 0.6, y - ch, w / 2 + cw * 0.6, y + ch), 50, 70)
            d = ImageDraw.Draw(im)
    return im


PLANS_EP4 = [("leave", "PLAN A", "DON'T BE UNDER THE TOWER"), ("tower", "PLAN B", "NO TOWER, NO BELL"),
             ("strong", "PLAN C", "LUCIEN DOESN'T NEED SAVING"), ("author", "PLAN D", "ASK THE AUTHOR")]
FLAGS_EP4 = ["\"I'LL BE RIGHT BACK\"", "SHOWING A FAMILY PHOTO", "\"WHEN THIS IS ALL OVER...\"", "BEING TOO LOVABLE"]


def plans_board(w, h, t, flags=()):
    im = _canvas(w, h, (60, 40, 30), (40, 28, 22))
    d = ImageDraw.Draw(im)
    fl = " ".join(flags)
    if "flags" in fl:
        title, rows, active = "DEATH FLAGS TO AVOID", [("x", r) for r in FLAGS_EP4], None
    else:
        title = "HOW TO SURVIVE CHAPTER 301"
        active = next((i for i, (k, _, _) in enumerate(PLANS_EP4) if k in fl), 0)
        rows = [(f"{p}", v) for _, p, v in PLANS_EP4]
    d.text((w / 2, h * 0.1), title, font=font("anton", int(min(w, h) * 0.07)), fill=(245, 235, 210, 255),
           anchor="mm", stroke_width=4, stroke_fill=INK)
    cw, ch = w * 0.72, h * 0.13
    for i, (k, v) in enumerate(rows):
        y = h * (0.26 + i * 0.15)
        a = ease_out((t - i * 0.15) / 0.3)
        if a <= 0:
            continue
        on = active == i
        failed = active is not None and i < active
        fill = (240, 232, 210, int(255 * a)) if not on else (255, 250, 225, int(255 * a))
        d.rectangle([w / 2 - cw / 2, y - ch / 2, w / 2 + cw / 2, y + ch / 2], fill=fill, outline=INK, width=4)
        label = k if k != "x" else "[!]"
        d.text((w / 2 - cw / 2 + 30, y), label, font=font("anton", int(ch * 0.4)), fill=(120, 30, 30, int(255 * a)), anchor="lm")
        d.text((w / 2 - cw / 2 + cw * 0.22, y), v, font=font("sans", int(ch * 0.3)), fill=(30, 30, 40, int(255 * a)), anchor="lm")
        if failed:
            d.line([(w / 2 - cw / 2 + 20, y), (w / 2 + cw / 2 - 20, y)], fill=FIRE + (230,), width=8)
        if on:
            BGS.glow(im, CYAN, (w / 2 - cw * 0.6, y - ch, w / 2 + cw * 0.6, y + ch), 50, 70)
            d = ImageDraw.Draw(im)
    return im


def evidence_board(w, h, t, flags=()):
    if any(f in ("rule", "flags", "leave", "tower", "strong", "author") for f in flags):
        return plans_board(w, h, t, flags)
    if any(f in ("watch", "watched") for f in flags):
        return rules_board(w, h, t, flags)
    im = _canvas(w, h, (60, 40, 30), (40, 28, 22))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(8)
    for _ in range(1800):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        d.point((x, y), fill=(90, 64, 44, 255))
    vertical = h > w
    cw, chh = (int(w * 0.25), int(h * 0.22)) if not vertical else (int(w * 0.6), int(h * 0.15))
    pos = ([(w * 0.2, h * 0.34), (w * 0.5, h * 0.6), (w * 0.8, h * 0.34)] if not vertical else
           [(w * 0.5, h * 0.2), (w * 0.5, h * 0.42), (w * 0.5, h * 0.64)])
    hl = {"curtains": 0, "ink": 1, "music": 2}
    active = [hl[f] for f in hl if f in flags]
    tob = "tobias_card" in flags
    target = (w * 0.5, h * 0.88) if not vertical else (w * 0.5, h * 0.86)
    if tob:
        for x, y in pos:
            d.line([(x, y), target], fill=FIRE + (255,), width=6)
    for i, ((x, y), (k, v)) in enumerate(zip(pos, CLUES)):
        on = i in active or tob
        d.rectangle([x - cw / 2 + 10, y - chh / 2 + 12, x + cw / 2 + 10, y + chh / 2 + 12], fill=(0, 0, 0, 120))
        d.rectangle([x - cw / 2, y - chh / 2, x + cw / 2, y + chh / 2], fill=(240, 232, 210, 255), outline=INK, width=5)
        d.ellipse([x - 14, y - chh / 2 - 14, x + 14, y - chh / 2 + 14], fill=FIRE + (255,), outline=INK, width=3)
        d.text((x, y - chh * 0.18), f"CLUE {i + 1}", font=font("anton", int(chh * 0.2)), fill=(90, 40, 40, 255), anchor="mm")
        d.text((x, y + chh * 0.15), v, font=font("sans", int(chh * 0.15)), fill=(30, 30, 40, 255), anchor="mm")
        if on and i in active:
            BGS.glow(im, CYAN, (x - cw * 0.7, y - chh * 0.8, x + cw * 0.7, y + chh * 0.8), 40, 80)
    if tob:
        x, y = target
        k = ease_out(t / 0.5)
        f = font("anton", int(chh * 0.4 * (0.6 + 0.4 * k)))
        d.rectangle([x - cw * 0.55, y - chh * 0.45, x + cw * 0.55, y + chh * 0.45], fill=(250, 240, 230, 255), outline=FIRE + (255,), width=8)
        d.text((x, y), "TOBIAS?", font=f, fill=FIRE + (255,), anchor="mm")
    else:
        d.text((w / 2, h * 0.1 if not vertical else h * 0.06), "WHO OPENS THE EAST DOOR?", font=font("anton", int(min(w, h) * 0.07)),
               fill=(245, 235, 210, 255), anchor="mm", stroke_width=4, stroke_fill=INK)
    return im


def tobias_hands(w, h, t, flags=()):
    im = _canvas(w, h, (40, 30, 30), (16, 12, 16))
    d = ImageDraw.Draw(im)
    cx, cy = w / 2, h * 0.58
    s = min(w, h) / 1080
    # bread loaf
    d.ellipse([cx - 260 * s, cy - 90 * s, cx + 260 * s, cy + 110 * s], fill=(200, 140, 70, 255), outline=INK, width=8)
    for k in (-1, 0, 1):
        d.line([(cx + k * 110 * s - 40 * s, cy - 40 * s), (cx + k * 110 * s + 40 * s, cy + 30 * s)], fill=(150, 90, 40, 255), width=int(10 * s))
    # two hands with grey fingertips
    for side in (-1, 1):
        hx = cx + side * 300 * s
        d.rounded_rectangle([hx - 120 * s, cy - 40 * s, hx + 120 * s, cy + 230 * s], int(60 * s), fill=(236, 200, 178, 255), outline=INK, width=8)
        for f_ in range(4):
            fy = cy - 30 * s + f_ * 52 * s
            if side < 0:
                fx0, fx1 = hx + 90 * s, hx + 190 * s
                tip = (fx1 - 36 * s, fx1)
            else:
                fx0, fx1 = hx - 190 * s, hx - 90 * s
                tip = (fx0, fx0 + 36 * s)
            d.rounded_rectangle([fx0, fy, fx1, fy + 44 * s], int(22 * s), fill=(236, 200, 178, 255), outline=INK, width=6)
            d.rounded_rectangle([tip[0], fy + 5 * s, tip[1], fy + 39 * s], int(16 * s), fill=(118, 120, 132, 255))
    if "oil" in flags or "lamp" in flags:
        lx, ly = w * 0.82, h * 0.3
        d.ellipse([lx - 70 * s, ly - 40 * s, lx + 70 * s, ly + 60 * s], fill=(200, 170, 90, 255), outline=INK, width=6)
        d.ellipse([lx - 12 * s, ly - 110 * s, lx + 12 * s, ly - 50 * s], fill=(255, 210, 120, 255))
        BGS.glow(im, (255, 190, 100), (lx - 300 * s, ly - 300 * s, lx + 300 * s, ly + 200 * s), 60, 120)
    if "grey_ink" in flags:
        BGS.glow(im, (180, 190, 220), (cx - 500 * s, cy - 150 * s, cx + 500 * s, cy + 250 * s), 70, 60)
    return im


def drawing(w, h, t, flags=()):
    im = _canvas(w, h, (20, 16, 20), (10, 8, 12))
    pw, ph = int(min(w * 0.6, h * 0.8)), int(min(h * 0.9, w * 1.2))
    page = _parchment(pw, ph, 6)
    sketch = CH.get("Kai", "calm").convert("L").resize((int(pw * 0.8), int(pw * 0.8 * 1100 / 900)))
    edges = ImageOps.invert(sketch.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 30 else 0))
    alpha = ImageOps.invert(edges).point(lambda v: int(v * 0.8))
    ink = Image.new("RGBA", edges.size, (60, 60, 70, 255))
    ink.putalpha(alpha)
    page.alpha_composite(ink, ((pw - ink.width) // 2, int(ph * 0.04)))
    d = ImageDraw.Draw(page)
    if "text:READER" in flags or "READER" in " ".join(flags):
        k = min(6, int(t * 8))
        d.text((pw / 2, ph * 0.9), "READER"[:k], font=font("anton", int(pw * 0.14)), fill=(120, 30, 30, 255), anchor="mm")
    im.alpha_composite(page, ((w - pw) // 2, (h - ph) // 2))
    return im


def letter(w, h, t, flags=()):
    im = _canvas(w, h, (20, 22, 36), (10, 10, 18))
    pw, ph = int(min(w * 0.62, h * 0.9)), int(min(h * 0.88, w * 1.2))
    page = _parchment(pw, ph, 9)
    d = ImageDraw.Draw(page)
    shifted = "text_shift" in flags or any("never leave" in f for f in flags)
    f = font("sans", int(pw * 0.05), "Medium")
    custom = _flag_text(flags)
    if custom:
        lines = custom.split(" / ")
    elif not shifted:
        lines = ["To the Head Maid,", "", "I respectfully resign", "effective immediately.", "", "— Butler No. 2"]
    else:
        lines = ["To the Head Maid,", "", "Butler two is very happy", "here and will never leave.", "", "— Butler No. 2"]
    for i, ln in enumerate(lines):
        col = (40, 30, 60, 255)
        if shifted and i in (2, 3):
            jit = int(4 * math.sin(t * 30 + i)) if t < 0.8 else 0
            col = (120, 20, 30, 255)
        else:
            jit = 0
        d.text((60 + jit, 80 + i * pw * 0.1), ln, font=f, fill=col)
    im.alpha_composite(page, ((w - pw) // 2, (h - ph) // 2))
    if "quill" in flags or "letter" in flags:
        pass
    return im


def blade_closeup(w, h, t, flags=()):
    far, mid, fg = BGS.layers("hall", "fire")
    base = mid.copy()
    base = base.crop((300, 500, 300 + 1550, 500 + 1550)).resize((max(w, h), max(w, h))).crop((0, 0, w, h))
    im = Image.fromarray((np.asarray(base, np.float32) * 0.55).astype(np.uint8), "RGBA")
    kai = CH.get("Kai", "shock")
    s = h / 600
    k = kai.resize((int(kai.width * s), int(kai.height * s)))
    im.alpha_composite(k, (int(w * 0.62 - k.width / 2), int(h * 0.12 - 200 * s)))
    d = ImageDraw.Draw(im)
    # blade diagonal, stopping an inch from his throat
    p = ease_out(min(1, t / 0.18))
    x1, y1 = w * 0.55, h * 0.72
    x0, y0 = -w * 0.1, h * 0.95
    xe = x0 + (x1 - x0) * p
    ye = y0 + (y1 - y0) * p
    d.polygon([(x0, y0 - 18), (xe, ye - 10), (xe + 40, ye), (xe, ye + 10), (x0, y0 + 18)], fill=(220, 225, 235, 255), outline=INK)
    d.line([(x0, y0), (xe, ye)], fill=(255, 255, 255, 255), width=3)
    return im


def flashback_north(w, h, t, flags=()):
    im = _canvas(w, h, (150, 170, 200), (230, 235, 245))
    d = ImageDraw.Draw(im)
    for i, (x, hh) in enumerate(((0.1, 0.45), (0.35, 0.6), (0.62, 0.5), (0.9, 0.62))):
        d.polygon([(w * (x - 0.25), h * 0.8), (w * x, h * (0.8 - hh)), (w * (x + 0.25), h * 0.8)],
                  fill=(120, 130, 160, 255))
        d.polygon([(w * (x - 0.06), h * (0.8 - hh + 0.12)), (w * x, h * (0.8 - hh)), (w * (x + 0.06), h * (0.8 - hh + 0.12))],
                  fill=(245, 248, 255, 255))
    d.rectangle([0, h * 0.8, w, h], fill=(225, 230, 240, 255))
    tx = w * 0.5
    d.rectangle([tx - 60, h * 0.3, tx + 60, h * 0.8], fill=(60, 64, 90, 255), outline=INK, width=5)
    d.polygon([(tx - 90, h * 0.3), (tx, h * 0.16), (tx + 90, h * 0.3)], fill=(40, 44, 70, 255), outline=INK)
    d.rectangle([tx - 25, h * 0.38, tx + 25, h * 0.46], fill=(255, 210, 130, 255))
    d.ellipse([tx - 10, h * 0.395, tx + 10, h * 0.415], fill=(30, 30, 40, 255))      # small silhouette
    d.rectangle([tx - 8, h * 0.415, tx + 8, h * 0.46], fill=(30, 30, 40, 255))
    BGS.glow(im, (255, 210, 130), (tx - 120, h * 0.32, tx + 120, h * 0.52), 30, 120)
    a = np.asarray(im, np.float32)
    a[..., :3] = a[..., :3] * 0.6 + np.array([120, 150, 200]) * 0.4 * (a[..., :3].mean(2, keepdims=True) / 200)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def map_north(w, h, t, flags=()):
    im = _canvas(w, h, (30, 26, 24), (14, 12, 12))
    pw, ph = int(w * 0.8), int(h * 0.8)
    page = _parchment(pw, ph, 12)
    d = ImageDraw.Draw(page)
    rng = np.random.default_rng(4)
    pts = [(pw * 0.1 + rng.uniform(-30, 30), ph * y) for y in np.linspace(0.1, 0.9, 10)]
    d.line(pts, fill=(120, 90, 60, 255), width=6)
    for _ in range(14):
        x, y = rng.uniform(0.2, 0.9) * pw, rng.uniform(0.15, 0.85) * ph
        d.polygon([(x - 30, y + 20), (x, y - 30), (x + 30, y + 20)], outline=(110, 80, 60, 255), width=4)
    d.ellipse([pw * 0.45, ph * 0.7, pw * 0.45 + 30, ph * 0.7 + 30], fill=(150, 40, 40, 255))
    d.text((pw * 0.45 + 40, ph * 0.7), "Ashford", font=font("sans", 34), fill=(70, 50, 40, 255))
    k = ease_out(t / 1.2)
    d.line([(pw * 0.46, ph * 0.7), (pw * 0.46 + pw * 0.12 * k, ph * 0.7 - ph * 0.5 * k)], fill=FIRE + (255,), width=10)
    d.text((pw * 0.6, ph * 0.12), "NORTH", font=font("anton", 70), fill=(110, 30, 30, 255), anchor="mm")
    im.alpha_composite(page, ((w - pw) // 2, (h - ph) // 2))
    BGS.glow(im, CYAN, (w * 0.45, h * 0.05, w * 0.75, h * 0.35), 60, 60)
    return im


def cliche_panel(w, h, t, flags=()):
    im = _canvas(w, h, (12, 16, 40), (30, 30, 70))
    d = ImageDraw.Draw(im)
    rules = "rule_one" in flags or "rule_three" in " ".join(flags)
    if rules:
        items = ["RULE 1: DON'T TELL ANYONE", "RULE 2: AVOID THE VILLAINESS", "RULE 3: NEVER BE AN EXTRA"]
        f = font("anton", int(min(w, h) * 0.075))
        for i, it in enumerate(items):
            if t < i * 0.6:
                continue
            y = h * (0.28 + i * 0.2)
            d.text((w / 2, y), it, font=f, fill=WHITE + (255,), anchor="mm", stroke_width=5, stroke_fill=INK)
            if i == 2 and "crossed" in " ".join(flags):
                tw = d.textlength(it, font=f)
                k = ease_out((t - 1.6) / 0.4)
                if k > 0:
                    d.line([(w / 2 - tw / 2, y), (w / 2 - tw / 2 + tw * k, y)], fill=FIRE + (255,), width=12)
        return im
    labels = ["INFINITE MANA", "TALKING SWORD", "CHEAT SKILL"]
    n = 3
    for i in range(n):
        x0 = w * i / n
        x1 = w * (i + 1) / n
        sk = w * 0.04
        off = (1 - ease_out((t - i * 0.15) / 0.4)) * (h if i % 2 else -h)
        col = [(40, 60, 140), (90, 40, 110), (30, 100, 110)][i]
        d.polygon([(x0 + sk, off), (x1 + sk, off), (x1 - sk, h + off), (x0 - sk, h + off)], fill=col + (255,), outline=INK)
        cx = (x0 + x1) / 2
        BGS.glow(im, CYAN if i != 1 else GOLD, (cx - w * 0.12, h * 0.25 + off, cx + w * 0.12, h * 0.6 + off), 40, 110)
        d = ImageDraw.Draw(im)
        if i == 1:   # sword with sparkle
            d.polygon([(cx - 14, h * 0.62 + off), (cx, h * 0.2 + off), (cx + 14, h * 0.62 + off)], fill=(230, 235, 245, 255), outline=INK)
            d.rectangle([cx - 60, h * 0.62 + off, cx + 60, h * 0.65 + off], fill=GOLD + (255,), outline=INK)
        else:
            d.ellipse([cx - 80, h * 0.33 + off, cx + 80, h * 0.49 + off], fill=CYAN + (255,) if i == 0 else (120, 255, 200, 255), outline=INK, width=5)
        d.text((cx, h * (0.62 if w > h else 0.7) + off), labels[i], font=font("anton", int(min(w, h) * 0.06)), fill=WHITE + (255,),
               anchor="mm", stroke_width=4, stroke_fill=INK)
    return im


def varn_portrait(w, h, t, flags=()):
    im = _canvas(w, h, (20, 16, 24), (8, 6, 10))
    fw, fh = int(min(w, h) * 0.62), int(min(w, h) * 0.8)
    x0, y0 = (w - fw) // 2, (h - fh) // 2
    d = ImageDraw.Draw(im)
    d.rectangle([x0 - 30, y0 - 30, x0 + fw + 30, y0 + fh + 30], fill=(150, 110, 50, 255), outline=INK, width=8)
    d.rectangle([x0, y0, x0 + fw, y0 + fh], fill=(50, 30, 34, 255))
    v = CH.get("Varn", "calm")
    s = fw / 900 * 1.05
    vv = v.resize((int(900 * s), int(1100 * s)))
    im.alpha_composite(vv.crop((0, 0, min(vv.width, fw + 60), min(vv.height, fh))),
                       (int(w / 2 - vv.width / 2), y0))
    a = np.asarray(im, np.float32)
    a[..., :3] = a[..., :3] * 0.8 + np.array([60, 30, 20]) * 0.2
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([x0 - 30, y0 - 30, x0 + fw + 30, y0 + fh + 30], outline=(200, 160, 80, 255), width=14)
    return im


def fade_black(w, h, t, **kw):
    """'I closed my eyes': eyelids shut over the dim room, leaving a pulsing cyan slit (never pure black)."""
    room = BGS.composite("modern")
    side = min(room.size)
    if w >= h:
        room = room.crop((0, (side - side * h // w) // 2, side, (side + side * h // w) // 2))
    room = room.resize((w, h)).convert("RGBA")
    room = Image.fromarray((np.asarray(room, np.float32) * 0.5).astype(np.uint8), "RGBA")
    k = ease_out(min(1.0, t / 1.3))
    gap = h * (0.5 - 0.47 * k)          # eyelids stop at a thin slit
    lid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lid)
    d.ellipse([-w * 0.3, -h * 1.6 + gap + h * 0.5, w * 1.3, h * 0.5 - gap + 2], fill=(4, 5, 10, 255))
    d.rectangle([0, 0, w, max(0, h * 0.5 - gap - h * 0.6)], fill=(4, 5, 10, 255))
    d.ellipse([-w * 0.3, h * 0.5 + gap - 2, w * 1.3, h * 2.6 - gap], fill=(4, 5, 10, 255))
    room.alpha_composite(lid)
    if k > 0.9:
        pulse = 0.5 + 0.5 * math.sin(t * 4)
        BGS.glow(room, CYAN, (w * 0.2, h * 0.5 - 40, w * 0.8, h * 0.5 + 40), 40, int(90 + 110 * pulse))
    return room


def _flag_text(flags):
    for f in flags:
        if f.startswith("text:"):
            return f[5:]
    return None


def series_logo(w, h, t, flags=(), episode=None, title=None):
    """UNWRITTEN logo sting: WRITTEN types in, then a red 'UN' stamps over it."""
    from common import load_script
    if episode is None:
        sc = load_script()
        episode, title = sc.get("episode", 1), sc.get("title", "")
    im = _canvas(w, h, (4, 5, 14), (14, 18, 44))
    rng = np.random.default_rng(31)
    d = ImageDraw.Draw(im)
    for i in range(40):     # drifting manuscript pages
        x = (rng.uniform(0, 1) * w + t * rng.uniform(10, 40)) % w
        y = (rng.uniform(0, 1) * h + t * rng.uniform(20, 60)) % h
        sz = rng.uniform(18, 46) * min(w, h) / 1080
        d.rectangle([x, y, x + sz, y + sz * 1.3], fill=(200, 205, 225, int(rng.uniform(15, 45))))
    big = int(min(w, h) * (0.2 if w > h else 0.16))
    f = font("anton", big)
    full = "UNWRITTEN"
    tw = d.textlength(full, font=f)
    x0 = w / 2 - tw / 2
    un_w = d.textlength("UN", font=f)
    cy = h * 0.45
    k = min(7, int(max(0, t - 0.15) * 16))
    if k:
        BGS.glow(im, CYAN, (x0 + un_w - 40, cy - big * 0.6, x0 + tw + 40, cy + big * 0.6), 70, 90)
        d = ImageDraw.Draw(im)
        d.text((x0 + un_w, cy), "WRITTEN"[:k], font=f, fill=WHITE + (255,), anchor="lm",
               stroke_width=4, stroke_fill=INK + (255,))
    if t > 0.75:
        a = ease_out((t - 0.75) / 0.18)
        sc = 1.7 - 0.7 * a
        stamp = Image.new("RGBA", (int(un_w * 2), int(big * 2)), (0, 0, 0, 0))
        sd = ImageDraw.Draw(stamp)
        sd.text((stamp.width / 2, stamp.height / 2), "UN", font=f, fill=FIRE + (int(255 * a),), anchor="mm",
                stroke_width=4, stroke_fill=INK + (int(255 * a),))
        stamp = stamp.resize((max(1, int(stamp.width * sc)), max(1, int(stamp.height * sc))))
        stamp = stamp.rotate(-6, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(stamp, (int(x0 + un_w / 2 - stamp.width / 2), int(cy - stamp.height / 2)))
        d = ImageDraw.Draw(im)
        if t > 0.95:   # ink splatter + strike line across WRITTEN
            r2 = np.random.default_rng(5)
            for _ in range(18):
                px, py = x0 + un_w / 2 + r2.normal(0, un_w * 0.6), cy + r2.normal(0, big * 0.5)
                rr = r2.uniform(3, 12)
                d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=FIRE + (220,))
            kk = ease_out((t - 0.95) / 0.35)
            d.line([(x0 + un_w, cy + big * 0.05), (x0 + un_w + (tw - un_w) * kk, cy - big * 0.02)],
                   fill=FIRE + (230,), width=max(4, big // 18))
    if t > 1.4:
        a = ease_out((t - 1.4) / 0.5)
        sub = f"EPISODE {episode}  ·  {title.upper()}"
        fs = font("mono", int(min(w, h) * (0.035 if w > h else 0.03)))
        d.text((w / 2, cy + big * 0.75), sub, font=fs, fill=GOLD + (int(255 * a),), anchor="mm")
    if t > 3.7:
        im = Image.fromarray((np.asarray(im, np.float32) * max(0, 1 - (t - 3.7) / 0.5)).astype(np.uint8), "RGBA")
    return im


def name_tag(w, h, t, flags=()):
    im = uniform_tag(w, h, t)
    txt = _flag_text(flags) or "KAI"
    d = ImageDraw.Draw(im)
    tw_, th = int(min(w, h) * 0.75), int(min(w, h) * 0.26)
    x0, y0 = (w - tw_) // 2, (h - th) // 2
    d.rounded_rectangle([x0 + 24, y0 + 24, x0 + tw_ - 24, y0 + th - 24], 12, fill=(200, 160, 80, 255))
    d.text((w / 2, h / 2), txt, font=font("anton", int(th * 0.55)), fill=(50, 30, 10, 255), anchor="mm")
    if txt == "KA":   # the missing letter: a fading ghost of the I
        f = font("anton", int(th * 0.55))
        x = w / 2 + d.textlength("KA", font=f) / 2 + 4
        a = int(120 * max(0, 1 - t / 1.0))
        d.text((x, h / 2), "I", font=f, fill=(50, 30, 10, a), anchor="lm")
    return im


def draft_page(w, h, t, flags=()):
    im = _canvas(w, h, (10, 12, 24), (22, 20, 36))
    pw, ph = int(min(w * 0.6, h * 0.74 if w > h else h * 0.6)), int(min(h * (0.74 if w > h else 0.6), w * 1.2))
    page = _parchment(pw, ph, 15)
    d = ImageDraw.Draw(page)
    txt = _flag_text(flags)
    if txt and txt.endswith(" crossed"):
        txt = txt[:-len(" crossed")]
        flags = tuple(flags) + ("crossed",)
    title = txt if txt and txt not in ("KAI - KEEP?",) else ("BUTLER #2" if txt == "KAI - KEEP?" else "DRAFT")
    d.text((pw / 2, 64), title, font=font("anton", int(pw * 0.09)), fill=(70, 40, 40, 255), anchor="mm")
    _faux_text(d, 50, 120, pw - 100, max(4, (ph - 180) // 40), 40, seed=8)
    fl = " ".join(flags)
    if "crossed" in fl or txt in ("BUTLER #2", "KAI - KEEP?"):
        for r in range(3, 9):
            y = 120 + r * 40 + 6
            d.line([(46, y), (pw - 46, y - 4)], fill=(180, 30, 40, 230), width=5)
    if txt == "KAI - KEEP?":
        k = min(len("Kai. Keep?"), int(t * 10))
        fk = font("sans", int(pw * 0.085), "SemiBold")
        note = Image.new("RGBA", (pw, int(pw * 0.2)), (0, 0, 0, 0))
        ImageDraw.Draw(note).text((10, 10), "Kai. Keep?"[:k], font=fk, fill=(40, 70, 170, 255))
        note = note.rotate(8, expand=True, resample=Image.BICUBIC)
        page.alpha_composite(note, (int(pw * 0.35), int(ph * 0.62)))
    if "erasing" in fl:
        a = np.asarray(page).copy()
        rows = np.random.default_rng(int(t * 6)).random(a.shape[0]) < min(0.9, 0.2 + t * 0.25)
        a[rows, :, :3] = (a[rows, :, :3] * 0.15 + np.array([232, 218, 186]) * 0.85).astype(np.uint8)
        page = Image.fromarray(a, "RGBA")
    if "glow" in fl:
        BGS.glow(im, CYAN, (w / 2 - pw * 0.75, h / 2 - ph * 0.7, w / 2 + pw * 0.75, h / 2 + ph * 0.7), 80, 140)
    oy = (h - ph) // 2 - (int(h * 0.07) if w > h else 0)
    im.alpha_composite(page, ((w - pw) // 2, oy))
    return im


def kai_hands(w, h, t, flags=()):
    im = _canvas(w, h, (16, 18, 34), (8, 8, 16))
    s = min(w, h) / 1080
    hands = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(hands)
    for side in (-1, 1):
        cx, cy = w / 2 + side * 260 * s, h * 0.56
        d.rounded_rectangle([cx - 130 * s, cy + 130 * s, cx + 130 * s, cy + 420 * s], int(30 * s), fill=(24, 26, 36, 255),
                            outline=INK, width=6)
        d.rectangle([cx - 135 * s, cy + 120 * s, cx + 135 * s, cy + 160 * s], fill=(236, 236, 242, 255), outline=INK, width=4)
        d.rounded_rectangle([cx - 110 * s, cy - 60 * s, cx + 110 * s, cy + 140 * s], int(50 * s), fill=(242, 211, 188, 255),
                            outline=INK, width=6)
        for f_ in range(4):
            fx = cx - 95 * s + f_ * 50 * s
            d.rounded_rectangle([fx, cy - 210 * s + abs(f_ - 1.5) * 18 * s, fx + 42 * s, cy - 40 * s], int(20 * s),
                                fill=(242, 211, 188, 255), outline=INK, width=5)
            if "red_ink" in " ".join(flags):
                d.rounded_rectangle([fx + 4 * s, cy - 205 * s + abs(f_ - 1.5) * 18 * s, fx + 38 * s, cy - 160 * s],
                                    int(16 * s), fill=(190, 20, 30, 255))
    if "erasing" in " ".join(flags):
        a = np.asarray(hands).copy()
        rng = np.random.default_rng(int(t * 12))
        rows = rng.random(h) < 0.35 + 0.2 * math.sin(t * 9)
        a[rows, :, 3] = (a[rows, :, 3] * 0.15).astype(np.uint8)
        a[..., 3] = (a[..., 3] * (0.55 + 0.25 * math.sin(t * 7))).astype(np.uint8)
        hands = Image.fromarray(a, "RGBA")
        BGS.glow(im, CYAN, (w * 0.2, h * 0.25, w * 0.8, h * 0.9), 90, 60)
    im.alpha_composite(hands)
    return im


def red_mark(w, h, t, flags=()):
    im = _canvas(w, h, (20, 22, 36), (10, 10, 18))
    d = ImageDraw.Draw(im)
    s = min(w, h) / 1080
    d.rounded_rectangle([w * 0.15, h * 0.28, w * 0.85, h * 0.72], int(80 * s), fill=(220, 222, 232, 255), outline=INK, width=6)
    k = ease_out(t / 0.8)
    cx, cy, r = w / 2, h * 0.5, 120 * s
    pts = []
    for i in range(int(40 * k) + 2):
        a = i / 40 * 2 * math.pi
        pts.append((cx - 160 * s + math.cos(a) * r * 0.6 + i * 8 * s, cy + math.sin(a) * r))
    if len(pts) > 1:
        d.line(pts, fill=(200, 20, 30, 255), width=int(14 * s), joint="curve")
    if k > 0.9:
        d.line([(cx - 260 * s, cy + 140 * s), (cx + 260 * s, cy - 140 * s)], fill=(200, 20, 30, 255), width=int(14 * s))
    return im


def quill(w, h, t, flags=()):
    im = _canvas(w, h, (40, 28, 22), (18, 12, 10))
    d = ImageDraw.Draw(im)
    s = min(w, h) / 1080
    cx, cy = w / 2, h * 0.55
    BGS.glow(im, GOLD, (cx - 500 * s, cy - 400 * s, cx + 500 * s, cy + 300 * s), 90, int(120 + 60 * math.sin(t * 3)))
    d = ImageDraw.Draw(im)
    d.polygon([(cx - 380 * s, cy + 160 * s), (cx + 300 * s, cy - 280 * s), (cx + 360 * s, cy - 250 * s),
               (cx - 330 * s, cy + 200 * s)], fill=(245, 240, 230, 255), outline=INK)
    for i in range(14):
        u = i / 14
        x = cx - 330 * s + 640 * s * u
        y = cy + 180 * s - 440 * s * u
        d.line([(x, y), (x - 60 * s, y - 70 * s)], fill=(220, 215, 205, 255), width=int(5 * s))
    d.polygon([(cx - 380 * s, cy + 160 * s), (cx - 440 * s, cy + 230 * s), (cx - 360 * s, cy + 190 * s)], fill=(30, 30, 40, 255))
    drop = ease_out((t % 2.0) / 1.2)
    d.ellipse([cx - 455 * s, cy + (240 + 120 * drop) * s, cx - 425 * s, cy + (275 + 120 * drop) * s], fill=(20, 20, 30, 255))
    return im


HAND = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def _hand(size):
    from PIL import ImageFont
    return ImageFont.truetype(HAND, size)


def quill_write(w, h, t, flags=()):
    """Kai writing with the Author's quill: handwriting appears letter by letter, ink glows."""
    txt = _flag_text(flags) or "..."
    im = _canvas(w, h, (30, 22, 18), (12, 8, 8))
    pw, ph = int(min(w * 0.8, h * 1.1)), int(min(h * (0.6 if w > h else 0.4), w * 0.7))
    page = _parchment(pw, ph, 41)
    d = ImageDraw.Draw(page)
    size = int(pw * (0.065 if len(txt) < 30 else 0.045))
    f = _hand(size)
    k = min(len(txt), int(t * 16))
    words, lines, cur = txt[:k].split(" "), [], ""
    for wd in words:
        if d.textlength((cur + " " + wd).strip(), font=f) > pw - 120:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    y = ph * 0.3
    last = (60, y)
    for ln in lines:
        d.text((60, y), ln, font=f, fill=(20, 16, 40, 255))
        last = (60 + d.textlength(ln, font=f), y + size * 0.8)
        y += size * 1.3
    BGS.glow(im, GOLD, (w / 2 - pw * 0.6, h / 2 - ph * 0.7, w / 2 + pw * 0.6, h / 2 + ph * 0.7), 80, 110)
    ox, oy = (w - pw) // 2, (h - ph) // 2 - (int(h * 0.06) if w > h else 0)
    im.alpha_composite(page, (ox, oy))
    d2 = ImageDraw.Draw(im)
    qx, qy = ox + last[0], oy + last[1]       # quill tip follows the text
    s_ = min(w, h) / 1080
    d2.polygon([(qx, qy), (qx + 260 * s_, qy - 300 * s_), (qx + 300 * s_, qy - 270 * s_), (qx + 20 * s_, qy + 10 * s_)],
               fill=(245, 240, 230, 255), outline=INK)
    d2.ellipse([qx - 6, qy - 6, qx + 6, qy + 6], fill=GOLD + (255,))
    return im


def window_view(w, h, t, flags=()):
    clear = "window_clear" in flags or "clear" in flags
    im = _canvas(w, h, (40, 44, 70), (20, 22, 40))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = w * 0.2, h * 0.1, w * 0.8, h * (0.78 if w > h else 0.7)
    sky = BGS.vgrad((70, 80, 110) if not clear else (120, 160, 220), (110, 120, 140) if not clear else (200, 215, 235),
                    (int(x1 - x0), int(y1 - y0)))
    sd = ImageDraw.Draw(sky)
    rng = np.random.default_rng(int(t * 12) if not clear else 3)
    if not clear:
        for _ in range(160):
            x, y = rng.uniform(0, sky.width), rng.uniform(0, sky.height)
            sd.line([(x, y), (x - 6, y + 40)], fill=(200, 210, 230, 200), width=2)
    else:
        k = max(0.0, 1 - t / 1.2)        # raindrops freeze, then vanish
        for _ in range(int(160 * k)):
            x, y = rng.uniform(0, sky.width), rng.uniform(0, sky.height)
            sd.ellipse([x, y, x + 5, y + 5], fill=(230, 240, 255, int(220 * k)))
    im.paste(sky, (int(x0), int(y0)))
    d.rectangle([x0, y0, x1, y1], outline=(60, 40, 30, 255), width=24)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(60, 40, 30, 255), width=16)
    return im


def memory_photo(w, h, t, flags=()):
    im = _canvas(w, h, (24, 22, 30), (10, 10, 14))
    d = ImageDraw.Draw(im)
    s_ = min(w, h) / 1080
    fw, fh = 520 * s_, 640 * s_
    x0, y0 = w / 2 - fw / 2, h / 2 - fh / 2 - (40 * s_ if w > h else 0)
    d.rectangle([x0 - 24 * s_, y0 - 24 * s_, x0 + fw + 24 * s_, y0 + fh + 80 * s_], fill=(236, 232, 222, 255), outline=INK, width=5)
    photo = BGS.vgrad((230, 200, 160), (150, 120, 100), (int(fw), int(fh)))
    pd = ImageDraw.Draw(photo)
    # a woman's silhouette, hair and shoulders; the face is a soft blank oval
    pd.ellipse([fw * 0.3, fh * 0.15, fw * 0.7, fh * 0.55], fill=(80, 50, 40, 255))
    pd.ellipse([fw * 0.36, fh * 0.22, fw * 0.64, fh * 0.52], fill=(240, 215, 195, 255))
    pd.polygon([(fw * 0.1, fh), (fw * 0.25, fh * 0.62), (fw * 0.75, fh * 0.62), (fw * 0.9, fh)], fill=(120, 90, 140, 255))
    if "erasing" in flags:
        a = np.asarray(photo).copy()
        rows = np.random.default_rng(int(t * 8)).random(a.shape[0]) < min(0.95, 0.3 + t * 0.3)
        a[rows, :, :3] = (a[rows, :, :3] * 0.2 + 220).clip(0, 255).astype(np.uint8)
        photo = Image.fromarray(a, "RGBA")
    im.alpha_composite(photo, (int(x0), int(y0)))
    d.text((w / 2, y0 + fh + 40 * s_), "mom", font=_hand(int(40 * s_)), fill=(60, 50, 60, 255), anchor="mm")
    if "glow" in flags:
        BGS.glow(im, GOLD, (x0 - 100, y0 - 100, x0 + fw + 100, y0 + fh + 100), 70, 90)
    return im


def calendar(w, h, t, flags=()):
    im = _canvas(w, h, (40, 30, 24), (18, 12, 10))
    pw, ph = int(min(w * 0.75, h * 1.1)), int(min(h * (0.7 if w > h else 0.5), w * 0.9))
    page = _parchment(pw, ph, 52)
    d = ImageDraw.Draw(page)
    d.text((pw / 2, 50), "THE SCRIPT — YEAR 2", font=font("anton", int(pw * 0.05)), fill=(70, 40, 40, 255), anchor="mm")
    cols, rows = 7, 5
    cw, chh = (pw - 80) / cols, (ph - 120) / rows
    rng = np.random.default_rng(6)
    for r in range(rows):
        for c in range(cols):
            x, y = 40 + c * cw, 90 + r * chh
            d.rectangle([x, y, x + cw - 6, y + chh - 6], outline=(120, 100, 80, 255), width=2)
            d.text((x + 8, y + 6), str(r * 7 + c + 1), font=font("mono_r", int(chh * 0.22)), fill=(80, 70, 60, 255))
            mark = rng.random()
            if mark < 0.18:
                col = [(190, 30, 40), (40, 70, 170), (220, 170, 60)][int(rng.integers(0, 3))]
                d.ellipse([x + cw * 0.4, y + chh * 0.35, x + cw * 0.8, y + chh * 0.85], outline=col + (255,), width=5)
    im.alpha_composite(page, ((w - pw) // 2, (h - ph) // 2 - (int(h * 0.06) if w > h else 0)))
    return im


def lucien_hands(w, h, t, flags=()):
    im = kai_hands(w, h, t, flags=())
    a = np.asarray(im).copy()
    # recolour sleeves to Lucien's blue
    mask = (a[..., 0] < 40) & (a[..., 1] < 40) & (a[..., 2] < 50) & (a[..., 2] > 25)
    a[mask] = (38, 66, 150, 255)
    im = Image.fromarray(a, "RGBA")
    BGS.glow(im, (90, 110, 160), (w * 0.3, h * 0.3, w * 0.7, h * 0.6), 60, 40)
    return im


def manuscript(w, h, t, flags=()):
    im = _canvas(w, h, (16, 12, 8), (40, 30, 12))
    s_ = min(w, h) / 1080
    bw, bh = (1400 * s_, 780 * s_) if w > h else (980 * s_, 640 * s_)
    x0, y0 = w / 2 - bw / 2, h / 2 - bh / 2 - (40 * s_ if w > h else 0)
    BGS.glow(im, GOLD, (x0 - 150, y0 - 150, x0 + bw + 150, y0 + bh + 150), 90, int(150 + 50 * math.sin(t * 3)))
    d = ImageDraw.Draw(im)
    for side in (0, 1):
        px = x0 + side * bw / 2
        d.rounded_rectangle([px + 8, y0, px + bw / 2 - 8, y0 + bh], 20, fill=(250, 238, 200, 255), outline=GOLD + (255,), width=6)
    d.line([(w / 2, y0), (w / 2, y0 + bh)], fill=(200, 160, 80, 255), width=6)
    fl = " ".join(flags)
    if "list" in fl or "red_line" in fl:
        names = ["Lucien", "Elsa", "Varn", "Mira", "Seren", "Corvin", "Dorian", "Finn"]
        f = _hand(int(46 * s_))
        for i, n in enumerate(names):
            k = ease_out((t - i * 0.12) / 0.3)
            if k <= 0:
                continue
            d.text((x0 + 60 * s_, y0 + 60 * s_ + i * 64 * s_), n, font=f, fill=(40, 30, 50, int(255 * k)))
        if "red_line" in fl:
            k = min(len("Kai — to be deleted"), int(t * 14))
            d.text((x0 + bw / 2 + 50 * s_, y0 + bh * 0.75), "Kai — to be deleted"[:k], font=f, fill=(190, 20, 30, 255))
    else:
        _faux_text(d, x0 + 50 * s_, y0 + 60 * s_, bw / 2 - 110 * s_, 12, int(52 * s_), color=(120, 90, 40, 255), seed=12)
        _faux_text(d, x0 + bw / 2 + 50 * s_, y0 + 60 * s_, bw / 2 - 110 * s_, 12, int(52 * s_), color=(120, 90, 40, 255), seed=13)
        d.text((x0 + bw * 0.25, y0 + 30 * s_), "CROWN OF ASH", font=font("anton", int(40 * s_)), fill=(150, 100, 40, 255), anchor="mm")
        d.text((x0 + bw * 0.25, y0 + bh - 40 * s_), "by  ~~~~~", font=_hand(int(34 * s_)), fill=(120, 100, 80, 160), anchor="mm")
    return im


def bell_closeup(w, h, t, flags=()):
    im = _canvas(w, h, (20, 14, 10), (6, 4, 4))
    d = ImageDraw.Draw(im)
    s_ = min(w, h) / 1080
    cx, cy = w / 2, h * 0.5
    d.polygon([(cx - 520 * s_, cy + 420 * s_), (cx - 380 * s_, cy - 300 * s_), (cx, cy - 400 * s_),
               (cx + 380 * s_, cy - 300 * s_), (cx + 520 * s_, cy + 420 * s_)], fill=(170, 120, 50, 255), outline=INK)
    BGS.glow(im, (255, 200, 120), (cx - 300 * s_, cy - 300 * s_, cx + 100 * s_, cy + 100 * s_), 60, 90)
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(5)
    f = _hand(int(30 * s_))
    names = ["Aldric", "Mara", "Theo", "Ivy", "Garron", "Lisbet", "Owen", "Petra", "Bram", "Nell", "Corin", "Sela"]
    for i in range(24):
        x = cx - 300 * s_ + (i % 4) * 160 * s_ + rng.uniform(-10, 10)
        y = cy - 220 * s_ + (i // 4) * 80 * s_
        n = names[i % len(names)]
        d.text((x, y), n, font=f, fill=(90, 60, 20, 255))
        tw = d.textlength(n, font=f)
        d.line([(x - 4, y + 18 * s_), (x + tw + 4, y + 16 * s_)], fill=(60, 40, 10, 255), width=max(2, int(3 * s_)))
    if "letter_k" in flags:
        k = min(1.0, t / 1.2)
        x, y = cx - 30 * s_, cy + 270 * s_
        d.line([(x, y), (x, y + 70 * s_ * k)], fill=(40, 20, 10, 255), width=int(7 * s_))
        if k > 0.5:
            d.line([(x + 40 * s_, y), (x + 4, y + 35 * s_)], fill=(40, 20, 10, 255), width=int(7 * s_))
            d.line([(x + 4, y + 35 * s_), (x + 44 * s_, y + 70 * s_ * (k - 0.5) * 2)], fill=(40, 20, 10, 255),
                   width=int(7 * s_))
    return im


CLASSES = ["SWORDSMAN", "MAGE", "ARCHER", "HEALER", "KNIGHT", "ROGUE", "PALADIN", "DRUID", "MONK", "BERSERKER",
           "DRAGON KNIGHT", "SWORD SAINT", "SHADOW MONARCH", "PROFESSIONAL NAPPER", "SENTIENT SPOON",
           "NECROMANCER (VEGAN)", "BARD OF BAD PUNS", "TAX WIZARD", "HAUNTED TEAPOT", "STORM CALLER",
           "PIGEON WHISPERER", "SPELLBLADE", "CHEF OF WAR", "MOON DANCER", "GOBLIN DIPLOMAT", "RUNE SMITH",
           "LIBRARIAN OF DOOM", "CLOCK KNIGHT", "AMATEUR ASTRONOMER", "FROG PRINCE (UNCURSED)", "BLOOD MAGE",
           "TEA SOMMELIER", "SKY PIRATE", "BEAST TAMER", "ORACLE", "ARMORED CAT", "WIND ARCHER", "GRAVE DIGGER"]


def class_select(w, h, t, flags=()):
    """Infinite class list scrolling; 'fast' speeds it up; 'hidden' stops on a gold card."""
    im = _canvas(w, h, (4, 10, 30), (8, 30, 70))
    d = ImageDraw.Draw(im)
    fl = " ".join(flags)
    s_ = min(w, h) / 1080
    cw, ch = (w * 0.6 if w > h else w * 0.84), 90 * s_
    x0 = w / 2 - cw / 2
    speed = 900 if "fast" in fl else 260
    hidden = "hidden" in fl
    off = 0 if hidden else (t * speed * s_) % (len(CLASSES) * (ch + 16 * s_))
    f = font("mono", int(40 * s_))
    for k in range(-2, int(h / (ch + 16 * s_)) + 3):
        y = k * (ch + 16 * s_) - (off % (ch + 16 * s_))
        idx = (k + int(off // (ch + 16 * s_))) % len(CLASSES)
        name = CLASSES[idx]
        center = abs(y + ch / 2 - h / 2) < (ch + 16 * s_) / 2
        if hidden:
            name = "??????" if not center else "MARGIN WRITER"
        a = 255 if (center or not hidden) else 90
        col = GOLD if (hidden and center) else CYAN
        d.rounded_rectangle([x0, y, x0 + cw, y + ch], 14, fill=(8, 26, 52, 210), outline=col + (a,), width=3)
        d.text((x0 + 40 * s_, y + ch / 2), name, font=f, fill=(235, 245, 255, a), anchor="lm")
        d.text((x0 + cw - 30 * s_, y + ch / 2), f"#{(idx + int(off) // 7) * 37 % 99991:05d}", font=font("mono_r", int(26 * s_)),
               fill=col + (int(a * 0.7),), anchor="rm")
    if hidden:
        BGS.glow(im, GOLD, (x0 - 80, h / 2 - ch * 1.4, x0 + cw + 80, h / 2 + ch * 1.4), 60, int(150 + 60 * math.sin(t * 4)))
    if "trial" in fl:
        d.text((w / 2, h * 0.12), "TRIAL MODE: 10 SECONDS", font=font("anton", int(70 * s_)), fill=GOLD + (255,),
               anchor="mm", stroke_width=5, stroke_fill=INK)
    d.text((w / 2, h * 0.92 if w > h else h * 0.9), "CLASSES AVAILABLE: ∞", font=font("mono", int(34 * s_)),
           fill=CYAN + (220,), anchor="mm")
    return im


def class_card(w, h, t, flags=()):
    txt = _flag_text(flags) or "MARGIN WRITER"
    im = _canvas(w, h, (10, 8, 4), (40, 30, 10))
    s_ = min(w, h) / 1080
    cw, ch = 700 * s_, (800 if w > h else 980) * s_
    x0, y0 = w / 2 - cw / 2, h / 2 - ch / 2 - (90 * s_ if w > h else 0)
    k = ease_out(t / 0.5)
    BGS.glow(im, GOLD, (x0 - 160, y0 - 160, x0 + cw + 160, y0 + ch + 160), 90, int(200 * k))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], 30, fill=(40, 30, 10, int(240 * k)), outline=GOLD + (255,), width=10)
    d.text((w / 2, y0 + 90 * s_), "HIDDEN CLASS", font=font("mono", int(40 * s_)), fill=GOLD + (int(255 * k),), anchor="mm")
    d.text((w / 2, y0 + 220 * s_), txt, font=font("anton", int(96 * s_)), fill=(255, 245, 220, int(255 * k)), anchor="mm",
           stroke_width=4, stroke_fill=INK)
    # quill emblem
    cx, cy = w / 2, y0 + 460 * s_
    d.polygon([(cx - 150 * s_, cy + 140 * s_), (cx + 120 * s_, cy - 150 * s_), (cx + 150 * s_, cy - 130 * s_),
               (cx - 120 * s_, cy + 160 * s_)], fill=(250, 240, 220, int(255 * k)), outline=INK)
    rows = ["REQUIREMENT: 5 MAIN-CHARACTER BONDS", "CANNOT CHANGE THE STORY", "CAN WRITE IN ITS MARGINS"]
    for i, r in enumerate(rows):
        d.text((w / 2, y0 + (650 + i * 48) * s_), r, font=font("mono", int(30 * s_)), fill=(255, 230, 180, int(255 * k)),
               anchor="mm")
    return im


def black(w, h, t, **kw):
    return Image.new("RGBA", (w, h), (0, 0, 0, 255))


INSERTS = {
    "black": black, "series_logo": series_logo, "class_select": class_select, "class_card": class_card, "quill_write": quill_write, "window_rain": window_view,
    "window_clear": window_view, "memory_photo": memory_photo, "calendar": calendar,
    "lucien_hands": lucien_hands, "manuscript": manuscript, "bell_closeup": bell_closeup, "name_tag": name_tag, "draft_page": draft_page,
    "kai_hands": kai_hands, "red_mark": red_mark, "quill": quill,
    "book_cover": book_cover, "book_page": book_page, "phone_comment": phone, "uniform_tag": uniform_tag,
    "evidence_board": evidence_board, "tobias_hands": tobias_hands, "drawing": drawing, "letter": letter,
    "blade_closeup": blade_closeup, "flashback_north": flashback_north, "map_north": map_north,
    "cliche_panel": cliche_panel, "varn_portrait": varn_portrait, "fade_black": fade_black,
}


def render(name, w, h, t, flags=(), text=None):
    fn = INSERTS[name]
    if name == "window_clear":
        flags = tuple(flags) + ("clear",)
    if name in ("book_page",):
        return fn(w, h, t, text=text, flags=flags)
    if name in ("phone_comment",):
        return fn(w, h, t, flags=flags, text=text)
    if name in ("book_cover", "uniform_tag", "fade_black", "black"):
        return fn(w, h, t)
    return fn(w, h, t, flags=flags)


TIERS = ["EASY", "NORMAL", "HARD", "NIGHTMARE", "HELL", "MAXIMUM"]
TIER_COL = [(110, 220, 140), (110, 200, 255), (255, 200, 90), (255, 120, 60), (220, 40, 50), (170, 40, 255)]


def difficulty(w, h, t, flags=()):
    """Difficulty meter: the marker climbs from the previous tier to text:<TIER>; the top tier pulses."""
    tgt = (_flag_text(flags) or "MAXIMUM").upper()
    k_t = TIERS.index(tgt) if tgt in TIERS else len(TIERS) - 1
    k_0 = max(0, k_t - 1) if "climb" not in " ".join(flags) else 0
    col_t = TIER_COL[k_t]
    im = _canvas(w, h, (12, 6, 14), mix_c(col_t, (0, 0, 0), 0.75))
    s_ = min(w, h) / 1080
    p = min(1.0, max(0.0, (t - 0.35) / (0.9 if k_t - k_0 <= 1 else 2.2)))
    p = 1 - (1 - p) ** 3
    pos = k_0 + (k_t - k_0) * p
    cur = int(round(pos))
    portrait = h > w
    bw = (w * 0.84) if not portrait else w * 0.9
    x0 = w / 2 - bw / 2
    seg = bw / len(TIERS)
    y0 = h * 0.52
    bh = 110 * s_
    if p >= 1:
        BGS.glow(im, col_t, (x0 + k_t * seg - 60, y0 - 120, x0 + (k_t + 1) * seg + 60, y0 + bh + 120), 50,
                 int(150 + 80 * math.sin(t * 7)))
    d = ImageDraw.Draw(im)
    for i, (nm, c) in enumerate(zip(TIERS, TIER_COL)):
        lit = i <= pos + 0.001
        fc = c if lit else mix_c(c, (20, 16, 24), 0.78)
        oc = (255, 255, 255) if lit else (90, 86, 100)
        d.rectangle([x0 + i * seg + 6, y0, x0 + (i + 1) * seg - 6, y0 + bh], fill=fc + (255,), outline=oc + (255,), width=4)
        d.text((x0 + (i + 0.5) * seg, y0 + bh + 50 * s_), nm, font=font("mono", int((26 if portrait else 36) * s_)),
               fill=((235, 235, 245) if lit else (110, 106, 120)) + (255,), anchor="mm")
    mx = x0 + (pos + 0.5) * seg
    d.polygon([(mx, y0 - 10), (mx - 26 * s_, y0 - 56 * s_), (mx + 26 * s_, y0 - 56 * s_)], fill=(255, 255, 255, 255),
              outline=INK + (255,))
    d.text((w / 2, h * 0.16), "DIFFICULTY", font=font("mono", int(56 * s_)), fill=(235, 235, 245, 255), anchor="mm")
    name = TIERS[cur]
    jit = (4 * math.sin(t * 53), 3 * math.cos(t * 41)) if (p >= 1 and k_t == len(TIERS) - 1) else (0, 0)
    d.text((w / 2 + jit[0] * s_, h * 0.34 + jit[1] * s_), name, font=font("anton", int((210 if not portrait else 130) * s_)),
           fill=TIER_COL[cur] + (255,), anchor="mm", stroke_width=6, stroke_fill=INK)
    sub = {"HARD": "ENEMIES x3 · EXP x0.5", "NIGHTMARE": "ENEMIES x10 · DEATH FLAGS VISIBLE",
           "HELL": "PLOT ARMOR: OFF · MERCY: OFF", "MAXIMUM": "THE STORY IS TRYING TO END"}.get(TIERS[cur], "")
    if sub and p >= 1:
        d.text((w / 2, h * 0.78), sub, font=font("mono", int(36 * s_)), fill=TIER_COL[cur] + (255,), anchor="mm")
    return im


def mix_c(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
INSERTS["difficulty"] = difficulty


def outline_card(w, h, t, raw):
    """An author's outline index card: typed heading, a handwritten line in Kai's right-leaning hand.
    text:THE READER / (send him.)  -> '(send him' in black ink;  '(send him a friend.)' adds 'a friend.' in a second,
    blue hand that writes itself in."""
    head, hand = [x.strip() for x in raw.split(" / ", 1)]
    im = _canvas(w, h, (18, 16, 26), (40, 34, 30))
    s_ = min(w, h) / 1080
    s_ *= min(1.0, w * 0.86 / (980 * s_))
    cw, ch = int(980 * s_), int(600 * s_)
    BGS.glow(im, (255, 226, 160), (w / 2 - cw * 0.8, h / 2 - ch * 0.9, w / 2 + cw * 0.8, h / 2 + ch * 0.9), 110, 150)
    card_ = Image.new("RGBA", (cw, ch), (250, 247, 236, 255))
    d = ImageDraw.Draw(card_)
    d.line([(0, int(120 * s_)), (cw, int(120 * s_))], fill=(220, 80, 90, 255), width=max(2, int(4 * s_)))
    for k in range(1, 6):
        y = int(120 * s_ + k * 82 * s_)
        d.line([(0, y), (cw, y)], fill=(150, 190, 230, 255), width=max(1, int(3 * s_)))
    d.text((int(50 * s_), int(62 * s_)), head.upper(), font=font("mono", int(58 * s_)), fill=(40, 36, 44, 255), anchor="lm")
    d.rectangle([0, 0, cw - 1, ch - 1], outline=(120, 110, 100, 255), width=max(2, int(4 * s_)))
    base, extra = hand, ""
    if "friend" in hand:
        base, extra = "(send him", hand.replace("(send him", "").strip()
    fnt = font("sans", int(86 * s_), "Medium")
    layer = Image.new("RGBA", (cw * 2, ch), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    x0, y0 = int(80 * s_), int(120 * s_ + 2 * 82 * s_ - 70 * s_)
    ld.text((x0, y0), base, font=fnt, fill=(28, 26, 40, 255))
    if extra:
        wb = ld.textlength(base + " ", font=fnt)
        k = max(0.0, min(1.0, (t - 0.5) / 1.6))
        shown = extra[:int(round(len(extra) * k))]
        ld.text((x0 + wb, y0), shown, font=fnt, fill=(30, 70, 170, 255))
    # handwriting slant: shear so the letters lean right
    sh = 0.28
    layer = layer.transform(layer.size, Image.AFFINE, (1, sh, -sh * ch * 0.6, 0, 1, 0), Image.BICUBIC)
    card_.alpha_composite(layer.crop((0, 0, cw, ch)))
    rot = card_.rotate(-3.5, resample=Image.BICUBIC, expand=True)
    shadow = Image.new("RGBA", rot.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 140), mask=rot.split()[3])
    shadow = shadow.filter(ImageFilter.GaussianBlur(int(18 * s_)))
    pz = 1 + 0.03 * min(1.0, t / 3)
    rot = rot.resize((int(rot.width * pz), int(rot.height * pz)), Image.LANCZOS)
    cx, cy = (w - rot.width) // 2, (h - rot.height) // 2 - int((60 if w > h else 0) * s_)
    im.alpha_composite(shadow, (cx + int(16 * s_), cy + int(22 * s_)))
    im.alpha_composite(rot, (cx, cy))
    return im


def card(w, h, t, flags=()):
    """A single playing card flipping face-up: text:ACE OF HEARTS | CROWN OF ASH | FACE DOWN | TWO CARDS."""
    raw = _flag_text(flags) or "ACE OF HEARTS"
    if " / " in raw:
        return outline_card(w, h, t, raw)
    txt = raw.upper()
    ash = "ASH" in txt
    two = "TWO" in txt
    im = _canvas(w, h, (8, 20, 14), (20, 60, 40))
    d = ImageDraw.Draw(im)
    s_ = min(w, h) / 1080
    for k in range(0, w, int(60 * s_)):      # felt texture
        d.line([(k, 0), (k + h * 0.3, h)], fill=(30, 80, 56, 60), width=2)
    cw, ch = 370 * s_, 530 * s_

    def one(cx, cy, label, ashy, flip_t):
        k = min(1.0, max(0.0, flip_t))
        sx = abs(math.cos(k * math.pi))
        face = k >= 0.5 and label != "FACE DOWN"
        ww = max(4, cw * sx)
        col = (255, 90, 80) if not ashy else (232, 184, 90)
        BGS.glow(im, col if face else (200, 40, 60), (cx - cw, cy - ch, cx + cw, cy + ch), 90, 150 if face else 90)
        dd = ImageDraw.Draw(im)
        box = [cx - ww / 2, cy - ch / 2, cx + ww / 2, cy + ch / 2]
        if not face:
            dd.rounded_rectangle(box, int(26 * s_), fill=(150, 24, 40, 255), outline=INK + (255,), width=int(8 * s_))
            if ww > 60 * s_:
                dd.rounded_rectangle([box[0] + 22 * s_, box[1] + 22 * s_, box[2] - 22 * s_, box[3] - 22 * s_],
                                     int(16 * s_), outline=GOLD + (255,), width=int(5 * s_))
            return
        fill = (250, 246, 236, 255) if not ashy else (34, 30, 34, 255)
        dd.rounded_rectangle(box, int(26 * s_), fill=fill, outline=INK + (255,), width=int(8 * s_))
        if sx < 0.6:
            return
        if ashy:     # crown of ash: grey crown, gold edge, ash flecks
            pts = [(cx - 130 * s_, cy + 60 * s_), (cx - 130 * s_, cy - 80 * s_), (cx - 65 * s_, cy - 10 * s_),
                   (cx, cy - 120 * s_), (cx + 65 * s_, cy - 10 * s_), (cx + 130 * s_, cy - 80 * s_), (cx + 130 * s_, cy + 60 * s_)]
            dd.polygon(pts, fill=(150, 146, 150, 255), outline=GOLD + (255,))
            dd.line(pts + [pts[0]], fill=GOLD + (255,), width=int(6 * s_))
            for i in range(26):
                a, r = i * 2.4, 60 + (i * 37) % 160
                dd.ellipse([cx + math.cos(a) * r * s_ - 4, cy + 120 * s_ + math.sin(a) * 60 * s_ - 4,
                            cx + math.cos(a) * r * s_ + 4, cy + 120 * s_ + math.sin(a) * 60 * s_ + 4], fill=(170, 170, 170, 220))
            lab, lc = "CROWN OF ASH", GOLD
        else:        # ace of hearts
            r = 70 * s_
            dd.ellipse([cx - 2 * r + 10, cy - 1.6 * r, cx + 10, cy + 0.4 * r], fill=(220, 40, 50, 255))
            dd.ellipse([cx - 10, cy - 1.6 * r, cx + 2 * r - 10, cy + 0.4 * r], fill=(220, 40, 50, 255))
            dd.polygon([(cx - 1.95 * r, cy - 0.35 * r), (cx + 1.95 * r, cy - 0.35 * r), (cx, cy + 1.9 * r)], fill=(220, 40, 50, 255))
            for (x, y, a) in ((box[0] + 50 * s_, box[1] + 60 * s_, "lt"), (box[2] - 50 * s_, box[3] - 60 * s_, "rb")):
                dd.text((x, y), "A", font=font("anton", int(72 * s_)), fill=(220, 40, 50, 255), anchor="mm")
            lab, lc = "ACE OF HEARTS", (255, 120, 110)
        dd.text((cx, cy + ch / 2 + 56 * s_), lab, font=font("anton", int(56 * s_)), fill=lc + (255,), anchor="mm",
                stroke_width=4, stroke_fill=INK)

    cy = h / 2 - (120 if w > h else 30) * s_
    if two:
        one(w / 2 - 280 * s_, cy, "CROWN OF ASH", True, (t - 0.2) / 0.6)
        one(w / 2 + 280 * s_, cy, "ACE OF HEARTS", False, (t - 1.2) / 0.6)
    else:
        one(w / 2, cy, txt, ash, (t - 0.25) / 0.6)
    return im


INSERTS["card"] = card
