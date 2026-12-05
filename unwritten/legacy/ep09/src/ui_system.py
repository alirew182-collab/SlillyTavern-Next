"""The System window: holographic cyan panel, vertical 'unfold', typed text, scanlines,
animated survival counter, and a red glitching variant."""
import re
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from common import CYAN, FIRE, GOLD, font

NUM = [("one hundred percent", "100%"), ("thirty-one percent", "31%"), ("seventeen percent", "17%"),
       ("twelve percent", "12%"), ("zero point three percent", "0.3%"), ("six percent", "6%"),
       ("four percent", "4%")]


def ui_text(text):
    t = text
    for a, b in NUM:
        t = t.replace(a, b)
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", t) if p.strip()]
    out = []
    for p in parts:
        p = p.rstrip(".")
        if ":" in p and len(p) > 26:
            k, v = p.split(":", 1)
            out += [k.strip() + ":", "  " + v.strip()]
        else:
            out.append(p)
    return [l.upper() for l in out]


def parse_counter(tag):
    """'survival 0.3 to 4%' -> (0.3, 4.0); 'survival 6% red' -> (6, 6)."""
    m = re.search(r"([\d.]+)\s*to\s*([\d.]+)%", tag)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = re.search(r"([\d.]+)%", tag)
    if m:
        v = float(m.group(1))
        return v, v
    return None


@lru_cache(maxsize=32)
def _panel(w, h, color, red, gold=False, author=False):
    """Static panel with glow, frame, scanlines (RGBA)."""
    pad = 60
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle([pad - 6, pad - 6, pad + w + 6, pad + h + 6], 18,
                                         outline=color + (230,), width=10)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    fill = (40, 8, 14, 205) if red else ((40, 30, 8, 210) if gold else (8, 26, 52, 200))
    d.rounded_rectangle([pad, pad, pad + w, pad + h], 14, fill=fill, outline=color + (255,), width=3)
    # corner brackets
    L = 34
    for (x, y, sx, sy) in ((pad, pad, 1, 1), (pad + w, pad, -1, 1), (pad, pad + h, 1, -1), (pad + w, pad + h, -1, -1)):
        d.line([(x, y + sy * L), (x, y), (x + sx * L, y)], fill=color + (255,), width=7)
    # header bar
    d.rectangle([pad + 14, pad + 14, pad + w - 14, pad + 58], fill=color + (40,))
    d.text((pad + 28, pad + 36), "[ AUTHOR ]" if (gold and author) else ("[ SYSTEM ]" if not red else "[ ! WARNING ]"),
           font=font("mono", 28),
           fill=color + (255,), anchor="lm")
    # scanlines
    a = np.asarray(im).copy()
    a[pad:pad + h:3, pad:pad + w, 3] = (a[pad:pad + h:3, pad:pad + w, 3] * 0.75).astype(np.uint8)
    return Image.fromarray(a, "RGBA"), pad


def draw_window(frame, lines, t, box_center, width, red=False, counter=None, glitch=0.0,
                text_scale=1.0, gold=False, timer=None, author=False):
    """Draw the System window onto `frame` (RGBA, in place).
    t = seconds since the window appeared. counter = (from, to) survival percent."""
    color = FIRE if red else (GOLD if gold else CYAN)
    if timer is not None:
        counter = None
    fsz = int(38 * text_scale)
    f = font("mono", fsz)
    # wrap long lines to the window width
    from PIL import ImageDraw as _D
    _m = _D.Draw(Image.new("RGBA", (1, 1)))
    maxw = int(width) - 80
    wrapped = []
    for ln in lines:
        indent = ln[:len(ln) - len(ln.lstrip())]
        words, cur = ln.split(), indent
        for wd in words:
            test = (cur + (" " if cur.strip() else "") + wd)
            if _m.textlength(test, font=f) > maxw and cur.strip():
                wrapped.append(cur)
                cur = indent + wd
            else:
                cur = test
        wrapped.append(cur)
    lines = wrapped
    line_h = int(fsz * 1.35)
    extra = int(110 * text_scale) if (counter or timer is not None) else 0
    h = int(80 + line_h * len(lines) + extra + 30)
    w = int(width)
    panel, pad = _panel(w, h, color, red, gold, author)
    panel = panel.copy()
    d = ImageDraw.Draw(panel)
    # typed text: 45 chars/s
    shown = int(max(0, t - 0.18) * 45)
    y = pad + 80
    used = 0
    for ln in lines:
        k = max(0, min(len(ln), shown - used))
        used += len(ln)
        if k:
            d.text((pad + 34, y), ln[:k], font=f, fill=(235, 250, 255, 255) if not red else (255, 220, 215, 255))
        if 0 < k < len(ln) and int(t * 8) % 2 == 0:
            cx = pad + 34 + d.textlength(ln[:k], font=f)
            d.rectangle([cx + 3, y + 4, cx + fsz * 0.55, y + fsz], fill=color + (255,))
        y += line_h
    if counter:
        unit = counter[2] if len(counter) > 2 else "%"
        a, b = counter[0], counter[1]
        p = min(1.0, max(0.0, (t - 0.5) / 1.1))
        p = 1 - (1 - p) ** 3
        v = a + (b - a) * p
        txt = (f"{v:.1f}%" if v < 1 else f"{v:.0f}%") if unit == "%" else f"{v:.0f} {unit}"
        col = GOLD if (b >= 100 and unit == "%") else ((120, 255, 160) if b > a else (FIRE if b < a else color))
        if unit != "%":
            col = color
        fb = font("mono", int(92 * text_scale))
        d.text((pad + w / 2, y + extra / 2 - 6), txt, font=fb, fill=col + (255,), anchor="mm")
        # bar
        bw = w - 120
        bx, by = pad + 60, y + extra - 4
        d.rectangle([bx, by, bx + bw, by + 12], outline=color + (200,), width=2)
        d.rectangle([bx, by, bx + bw * min(1, v / 100), by + 12], fill=col + (255,)) if unit == "%" else None
    if timer is not None:
        sec = max(0, int(timer))
        txt = f"{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"
        fb = font("mono", int(92 * text_scale))
        d.text((pad + w / 2, y + extra / 2 - 6), txt, font=fb, fill=color + (255,), anchor="mm")
    # vertical unfold
    k = min(1.0, t / 0.22)
    k = 1 - (1 - k) ** 3
    if k < 1:
        ph = max(2, int(panel.height * k))
        panel = panel.resize((panel.width, ph))
    if glitch > 0:
        arr = np.asarray(panel).copy()
        rng = np.random.default_rng(int(t * 24) + 3)
        for _ in range(int(6 * glitch)):
            y0 = rng.integers(0, max(1, arr.shape[0] - 20))
            hh = rng.integers(4, 26)
            arr[y0:y0 + hh] = np.roll(arr[y0:y0 + hh], int(rng.integers(-40, 40) * glitch), axis=1)
        arr[..., 0] = np.roll(arr[..., 0], int(6 * glitch), axis=1)
        arr[..., 2] = np.roll(arr[..., 2], -int(6 * glitch), axis=1)
        panel = Image.fromarray(arr, "RGBA")
    cx, cy = box_center
    frame.alpha_composite(panel, (int(cx - panel.width / 2), int(cy - panel.height / 2)))
    return frame
