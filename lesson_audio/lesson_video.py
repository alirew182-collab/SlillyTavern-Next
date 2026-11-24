#!/usr/bin/env python3
"""Анимированное видео к аудиоуроку «Закон всемирного тяготения».

Берёт готовые файлы из out/ (их делает make_audio.py), выравнивает текст урока
по звуку (Whisper, слова с таймкодами), рисует для каждой части свою анимацию
с формулами и субтитрами и склеивает всё с аудио в MP4.

    python lesson_video.py            # -> out/Урок_закон_всемирного_тяготения.mp4
"""
import json
import math
import os
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_audio import (FINAL_NAME, PAUSE_ANSWERS, PAUSE_PARTS,  # noqa: E402
                        decode16k, duration, norm_words, parse_lesson)

OUT = HERE / "out"
W, H, FPS = 1280, 720, 25
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
_fc = {}


def F(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(FONTS if serif else FONTB if bold else FONT, size)
    return _fc[key]


# палитра
BG1, BG2 = (10, 16, 38), (24, 34, 72)
WHITE = (240, 244, 255)
DIM = (150, 165, 205)
ACC = (255, 196, 70)      # жёлтый акцент
CYAN = (90, 210, 255)
RED = (255, 95, 95)
GREEN = (120, 225, 140)


# --------------------------------------------------------------------------
# Тайминги: части в итоговом файле + предложения внутри частей
# --------------------------------------------------------------------------
def split_sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def section_sentences(s):
    sents = []
    if s.get("intro"):
        sents.append(s["intro"])
    sents.append(s["header"])
    for line in s["body"]:
        sents += split_sentences(line)
    return sents


def align_part(model, path, sents, dur):
    segs, _ = model.transcribe(decode16k(path), language="ru", beam_size=5,
                               word_timestamps=True)
    hyp, times = [], []
    for seg in segs:
        for w in seg.words:
            for tok in norm_words(w.word):
                hyp.append(tok)
                times.append(w.start)
    ref, owner = [], []
    for i, s in enumerate(sents):
        for tok in norm_words(s):
            ref.append(tok)
            owner.append(i)
    import difflib
    sm = difflib.SequenceMatcher(a=ref, b=hyp, autojunk=False)
    ref_t = [None] * len(ref)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            ref_t[a + k] = times[b + k]
    starts = [None] * len(sents)
    for i, t in zip(owner, ref_t):
        if t is not None and starts[i] is None:
            starts[i] = t
    starts[0] = 0.0
    # дырки — интерполяция по длине текста
    for i in range(len(sents)):
        if starts[i] is None:
            j = i
            while j < len(sents) and starts[j] is None:
                j += 1
            nxt = starts[j] if j < len(sents) else dur
            prev = starts[i - 1]
            lens = [len(sents[k]) for k in range(i - 1, j)]
            tot = sum(lens)
            acc = 0
            for k in range(i, j):
                acc += lens[k - i]
                starts[k] = prev + (nxt - prev) * acc / tot
    # монотонность
    for i in range(1, len(starts)):
        starts[i] = max(starts[i], starts[i - 1] + 0.3)
    return [round(x, 2) for x in starts]


def build_timeline():
    cache = OUT / "video_timings.json"
    title, sections = parse_lesson(HERE / "lesson.txt")
    final = OUT / FINAL_NAME
    if cache.exists() and cache.stat().st_mtime > final.stat().st_mtime:
        return json.loads(cache.read_text(encoding="utf-8"))
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    parts, t = [], 0.0
    for i, s in enumerate(sections):
        if i:
            t += PAUSE_ANSWERS if s["answers"] else PAUSE_PARTS
        d = duration(OUT / s["file"])
        sents = section_sentences(s)
        starts = align_part(model, OUT / s["file"], sents, d)
        print(f"  выровнено {s['file']}: {len(sents)} предложений")
        parts.append({"num": s["num"], "header": s["header"], "start": round(t, 3),
                      "dur": d, "sents": sents, "sent_starts": starts,
                      "answers": s["answers"]})
        t += d
    total = duration(final)
    # Сдвиг из-за MP3-паддинга частей: растягиваем сетку под реальную длину.
    k = total / t
    for p in parts:
        p["start"] *= k
        p["dur"] *= k
        p["sent_starts"] = [x * k for x in p["sent_starts"]]
    tl = {"total": total, "parts": parts}
    cache.write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    return tl


# --------------------------------------------------------------------------
# Графика: фон, спрайты, утилиты
# --------------------------------------------------------------------------
def make_bg():
    y = np.linspace(0, 1, H)[:, None, None]
    x = np.linspace(0, 1, W)[None, :, None]
    c1, c2 = np.array(BG1), np.array(BG2)
    g = c1 * (1 - y) + c2 * y
    g = g + 18 * np.exp(-((x - 0.8) ** 2 + (y - 0.15) ** 2) / 0.08) * np.array([0.4, 0.5, 1])
    img = np.clip(np.broadcast_to(g, (H, W, 3)), 0, 255).astype(np.uint8).copy()
    rng = np.random.default_rng(7)
    for _ in range(220):
        sx, sy = rng.integers(0, W), rng.integers(0, H)
        b = int(rng.integers(90, 230))
        img[sy, sx] = (b, b, min(255, b + 20))
    return Image.fromarray(img)


def sphere(r, base, spots=None, glow=None, seed=1):
    """Шар с объёмным освещением (RGBA), r — радиус."""
    pad = int(r * 0.35) if glow else 2
    S = 2 * (r + pad)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    cx = cy = S / 2
    dx, dy = (xx - cx) / r, (yy - cy) / r
    d2 = dx ** 2 + dy ** 2
    inside = d2 <= 1
    z = np.sqrt(np.clip(1 - d2, 0, 1))
    light = np.clip(0.25 + 0.85 * (-0.5 * dx - 0.55 * dy + 0.67 * z), 0.12, 1.15)
    col = np.zeros((S, S, 3), np.float32) + np.array(base, np.float32)
    if spots is not None:
        rng = np.random.default_rng(seed)
        for _ in range(spots[1]):
            px, py = rng.uniform(-0.8, 0.8, 2)
            pr = rng.uniform(0.12, 0.35)
            m = ((dx - px) ** 2 + (dy - py) ** 2) < pr ** 2
            col[m] = np.array(spots[0], np.float32)
    rgb = np.clip(col * light[..., None], 0, 255)
    alpha = np.where(inside, 255, 0).astype(np.float32)
    # мягкий край
    edge = np.clip((1 - np.sqrt(d2)) * r, 0, 1)
    alpha = alpha * np.where(inside, edge, 0)
    out = np.dstack([rgb, alpha]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    if glow:
        gl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        gd.ellipse([pad * 0.6, pad * 0.6, S - pad * 0.6, S - pad * 0.6],
                   fill=glow + (110,))
        gl = gl.filter(ImageFilter.GaussianBlur(pad * 0.45))
        gl.alpha_composite(img)
        img = gl
    return img


_sprites = {}


def sprite(name, r):
    key = (name, r)
    if key not in _sprites:
        if name == "earth":
            _sprites[key] = sphere(r, (45, 110, 215), ((70, 170, 90), 9), (90, 160, 255), 3)
        elif name == "moon":
            _sprites[key] = sphere(r, (190, 190, 200), ((150, 150, 160), 7), (200, 200, 230), 5)
        elif name == "ball1":
            _sprites[key] = sphere(r, (255, 140, 70), None, (255, 150, 80))
        elif name == "ball2":
            _sprites[key] = sphere(r, (110, 200, 255), None, (110, 200, 255))
        elif name == "apple":
            _sprites[key] = sphere(r, (220, 40, 45), None, None)
        elif name == "sat":
            im = Image.new("RGBA", (4 * r, 2 * r), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rectangle([0, r * 0.7, 1.3 * r, r * 1.3], fill=(80, 130, 230))
            d.rectangle([2.7 * r, r * 0.7, 4 * r, r * 1.3], fill=(80, 130, 230))
            d.ellipse([1.3 * r, 0.4 * r, 2.7 * r, 1.6 * r], fill=(220, 220, 230))
            _sprites[key] = im
    return _sprites[key]


def paste(img, spr, cx, cy, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 1:
        spr = spr.copy()
        a = spr.getchannel("A").point(lambda v: int(v * alpha))
        spr.putalpha(a)
    img.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def fade(t, t0, d=0.5):
    return ease((t - t0) / d)


def col_a(c, a):
    return tuple(c) + (int(255 * max(0, min(1, a))),)


def text(d, xy, s, size=30, color=WHITE, a=1.0, bold=False, serif=False, anchor="la"):
    if a <= 0:
        return
    d.text(xy, s, font=F(size, bold, serif), fill=col_a(color, a), anchor=anchor)


def arrow(d, x0, y0, x1, y1, color, a=1.0, w=4, head=14):
    if a <= 0:
        return
    c = col_a(color, a)
    d.line([x0, y0, x1, y1], fill=c, width=w)
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    head = min(head, L * 0.6)
    for s in (-1, 1):
        d.line([x1, y1, x1 - head * math.cos(ang + s * 0.45),
                y1 - head * math.sin(ang + s * 0.45)], fill=c, width=w)


def dashed(d, x0, y0, x1, y1, color, a=1.0, w=2, dash=10):
    L = math.hypot(x1 - x0, y1 - y0)
    n = int(L / dash)
    for i in range(0, n, 2):
        t0, t1 = i / n, min(1, (i + 1) / n)
        d.line([x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0,
                x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1], fill=col_a(color, a), width=w)


def fraction(d, x, y, left, num, den, size=44, color=WHITE, a=1.0):
    """Формула вида «left = num / den» с настоящей дробной чертой. x,y — центр."""
    if a <= 0:
        return
    f = F(size, serif=True)
    lw = d.textlength(left, font=f)
    nw, dw = d.textlength(num, font=f), d.textlength(den, font=f)
    fw = max(nw, dw) + 20
    total = lw + fw
    x0 = x - total / 2
    c = col_a(color, a)
    d.text((x0, y), left, font=f, fill=c, anchor="lm")
    fx = x0 + lw
    d.text((fx + fw / 2, y - size * 0.22), num, font=f, fill=c, anchor="md")
    d.line([fx, y, fx + fw, y], fill=c, width=max(2, size // 16))
    d.text((fx + fw / 2, y + size * 0.16), den, font=f, fill=c, anchor="ma")


def panel(d, box, a=1.0, color=(255, 255, 255)):
    if a <= 0:
        return
    d.rounded_rectangle(box, radius=18, fill=col_a((20, 30, 66), 0.75 * a),
                        outline=col_a(color, 0.25 * a), width=2)


def wrap(s, font, maxw, d):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --------------------------------------------------------------------------
# Сцены. t — время от начала части, P — данные части, si — номер предложения,
# st(i) — время начала i-го предложения части.
# --------------------------------------------------------------------------
def scene1(img, d, t, P, si, st):
    # Земля внизу, дерево слева, Луна справа
    paste(img, sprite("earth", 520), 640, 1020)
    # дерево
    d.rectangle([250, 300, 275, 470], fill=(110, 75, 45))
    for (x, y, r) in [(262, 260, 85), (205, 300, 60), (320, 300, 60), (262, 320, 70)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(40, 120, 60))
    # яблоко падает циклически
    per = 3.2
    ph = (t % per) / per
    fall = ease(min(1, ph / 0.55))
    ay = 330 + fall * 135
    paste(img, sprite("apple", 13), 300, ay)
    if ph > 0.55:
        arrow(d, 330, 360, 330, 440, RED, a=1 - (ph - 0.55) / 0.45 * 0.5, w=3)
    # Луна парит
    my = 200 + 8 * math.sin(t * 0.8)
    paste(img, sprite("moon", 55), 960, my)
    a = fade(t, st(min(3, len(P["sents"]) - 1)))
    text(d, (960, my + 100), "не падает?", 30, DIM, a, anchor="ma")
    text(d, (640, 150), "Почему?", 64, ACC, fade(t, st(3)) if len(P["sents"]) > 3 else 0,
         bold=True, anchor="mm")
    # Ньютон: одна и та же сила
    if si >= 4:
        a = fade(t, st(4))
        text(d, (640, 520), "На яблоко и на Луну действует одна и та же сила —",
             28, WHITE, a, anchor="mm")
        text(d, (640, 560), "сила притяжения Земли", 34, ACC, a, bold=True, anchor="mm")
        arrow(d, 940, my + 140, 900, 420, CYAN, a, w=3)
        arrow(d, 300, ay + 20, 300, 500, CYAN, a * 0.9, w=3)


def scene2(img, d, t, P, si, st):
    sents = P["sents"]
    # индексы ключевых предложений
    def idx(word):
        for i, s in enumerate(sents):
            if word in s.lower():
                return i
        return 0
    i_year = idx("тысяча шестьсот")
    i_form = idx("эф равно")
    i_mass = idx("это массы")
    i_r = idx("расстояние между центрами")
    i_g = idx("гравитационная постоянная")
    text(d, (640, 110), "1687 год · Исаак Ньютон", 30, DIM,
         fade(t, st(i_year)) * (1 - fade(t, st(i_form) - 0.5)), anchor="mm")
    if si < i_form:
        a = fade(t, st(i_year))
        # все тела притягиваются: несколько тел со стрелками
        pts = [(400, 300), (880, 280), (640, 430)]
        names = ["ты", "телефон", "парта"]
        for k, (x, y) in enumerate(pts):
            paste(img, sprite("ball1" if k % 2 else "ball2", 30), x, y, a)
            text(d, (x, y + 48), names[k], 24, DIM, a, anchor="ma")
        for i in range(3):
            for j in range(3):
                if i != j:
                    (x0, y0), (x1, y1) = pts[i], pts[j]
                    k = 0.3 + 0.06 * math.sin(t * 2)
                    arrow(d, x0 + (x1 - x0) * 0.15, y0 + (y1 - y0) * 0.15,
                          x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, ACC, a, w=3, head=10)
        return
    # формула закона
    fa = fade(t, st(i_form), 0.8)
    fraction(d, 640, 170, "F = ", "G · m₁ · m₂", "r²", 56, WHITE, fa)
    # два тела с переменным расстоянием
    if si >= i_r:
        r = 170 + 120 * (0.5 + 0.5 * math.sin((t - st(i_r)) * 0.9))
    else:
        r = 240
    m_scale = 1.0
    if i_mass <= si < i_r:
        m_scale = 1.0 + 0.5 * (0.5 + 0.5 * math.sin((t - st(i_mass)) * 1.5))
    cx, cy = 640, 400
    x1, x2 = cx - r, cx + r
    r1 = int(34 * m_scale)
    paste(img, sprite("ball1", max(10, r1)), x1, cy, fa)
    paste(img, sprite("ball2", 26), x2, cy, fa)
    text(d, (x1, cy + 62), "m₁", 30, ACC, fa, serif=True, anchor="ma")
    text(d, (x2, cy + 62), "m₂", 30, CYAN, fa, serif=True, anchor="ma")
    Fm = 55 * m_scale * (240 / r) ** 2
    arrow(d, x1 + 40, cy, x1 + 40 + Fm, cy, RED, fa, w=5)
    arrow(d, x2 - 32, cy, x2 - 32 - Fm, cy, RED, fa, w=5)
    if si >= i_r:
        a = fade(t, st(i_r))
        dashed(d, x1, cy + 110, x2, cy + 110, DIM, a)
        text(d, (cx, cy + 118), "r", 30, WHITE, a, serif=True, anchor="ma")
        panel(d, (940, 250, 1230, 370), a)
        text(d, (1085, 285), "×2 дальше → ÷4", 26, ACC, a, anchor="mm")
        text(d, (1085, 330), "×3 дальше → ÷9", 26, ACC, a, anchor="mm")
    if si >= i_g:
        a = fade(t, st(i_g))
        panel(d, (300, 470, 980, 560), a)
        text(d, (640, 515), "G = 6,67 · 10⁻¹¹ Н·м²/кг²", 36, ACC, a, serif=True, anchor="mm")


def scene3(img, d, t, P, si, st):
    sents = P["sents"]
    def idx(w):
        for i, s in enumerate(sents):
            if w in s.lower():
                return i
        return 0
    i_calc = idx("посчитаем")
    i_earth = idx("заметным")
    i_conc = idx("вывод")
    text(d, (640, 110), "G = 0,0000000000667 …", 38, ACC, fade(t, st(1)), serif=True,
         anchor="mm")
    if si < i_earth:
        a = fade(t, st(i_calc))
        for x, lbl in [(400, "1000 кг"), (880, "1000 кг")]:
            d.rounded_rectangle([x - 60, 260, x + 60, 380], 10,
                                fill=col_a((90, 100, 140), a), outline=col_a(WHITE, a * 0.6), width=2)
            text(d, (x, 320), lbl, 26, WHITE, a, bold=True, anchor="mm")
        dashed(d, 460, 420, 820, 420, DIM, a)
        text(d, (640, 428), "10 м", 26, WHITE, a, anchor="ma")
        # крошечные стрелки силы
        arrow(d, 462, 320, 470, 320, RED, a, w=2, head=5)
        arrow(d, 818, 320, 810, 320, RED, a, w=2, head=5)
        steps = ["1000 · 1000 = 1 000 000", "÷ 100 = 10 000",
                 "× G ≈ 6,7 · 10⁻⁷ Н"]
        for k, s in enumerate(steps):
            ta = st(i_calc + 1) + k * 3.5 if i_calc + 1 < len(sents) else 1e9
            text(d, (640, 470 + k * 38), s, 30, ACC if k == 2 else WHITE, fade(t, ta),
                 serif=True, anchor="ma")
    else:
        a = fade(t, st(i_earth), 1.0)
        paste(img, sprite("earth", 170), 640, 330, a)
        text(d, (640, 530), "M Земли ≈ 6 · 10²⁴ кг", 36, ACC, a, serif=True, anchor="mm")
        # человечек
        d.ellipse([627, 128, 653, 154], fill=col_a(WHITE, a))
        d.line([640, 154, 640, 175], fill=col_a(WHITE, a), width=4)
        arrow(d, 690, 120, 690, 160, RED, a, w=4)
    if si >= i_conc:
        a = fade(t, st(i_conc))
        panel(d, (180, 575 - 100, 1100, 575 - 30), a)
        text(d, (640, 510), "Гравитация ощутима только рядом с гигантами", 30, GREEN, a,
             bold=True, anchor="mm")


def scene4(img, d, t, P, si, st):
    sents = P["sents"]
    def idx(w):
        for i, s in enumerate(sents):
            if w in s.lower():
                return i
        return len(sents)
    i_sub = idx("значит, эм жэ")
    i_cut = idx("сократим")
    i_first = idx("во-первых")
    i_sec = idx("во-вторых")
    i_moon = idx("в-третьих")
    if si == 0:
        a = fade(t, 0.3)
        text(d, (640, 250), "g ≈ 9,8 м/с²", 72, ACC, a, serif=True, anchor="mm")
        text(d, (640, 340), "откуда берётся это число?", 34, DIM, fade(t, 1.2), anchor="mm")
        arrow(d, 640, 390, 640, 470, RED, fade(t, 1.2), w=5)
        return
    if si < i_cut:
        text(d, (640, 140), "F = m · g", 48, WHITE, fade(t, st(1)), serif=True, anchor="mm")
        a = fade(t, st(i_sub))
        fraction(d, 640, 260, "m · g = ", "G · M · m", "R²", 50, WHITE, a)
        text(d, (640, 360), "M — масса Земли,  R — радиус Земли", 28, DIM, a, anchor="mm")
    else:
        a = fade(t, st(i_cut))
        fraction(d, 640, 150, "g = ", "G · M", "R²", 56, ACC, a)
    if si >= i_first and si < i_moon:
        a = fade(t, st(i_first))
        # вакуумная труба: молоток и перо падают вместе
        d.rounded_rectangle([340, 250, 520, 560], 20, outline=col_a(DIM, a), width=3)
        text(d, (430, 575), "без воздуха", 22, DIM, a, anchor="ma")
        ph = ((t - st(i_first)) % 2.6) / 2.6
        y = 280 + ease(min(1, ph / 0.7)) * 240
        # молоток
        d.rectangle([370, y - 6, 410, y + 6], fill=col_a((170, 170, 180), a))
        d.rectangle([386, y + 6, 394, y + 30], fill=col_a((140, 100, 60), a))
        # перо
        d.ellipse([450, y - 4, 495, y + 10], fill=col_a((240, 240, 250), a))
        d.line([450, y + 10, 497, y - 6], fill=col_a((200, 200, 210), a), width=2)
        if si >= i_sec:
            a2 = fade(t, st(i_sec))
            panel(d, (620, 300, 1060, 420), a2)
            text(d, (840, 360), "g ≈ 9,8 м/с²", 48, ACC, a2, serif=True, anchor="mm")
    if si >= i_moon:
        a = fade(t, st(i_moon))
        paste(img, sprite("earth", 110), 420, 380, a)
        paste(img, sprite("moon", 45), 860, 380, a)
        text(d, (420, 520), "9,8 м/с²", 34, ACC, a, serif=True, anchor="ma")
        text(d, (860, 520), "≈ 1,6 м/с²", 34, ACC, a, serif=True, anchor="ma")
        text(d, (640, 380), "÷ 6", 44, WHITE, a, bold=True, anchor="mm")


def scene5(img, d, t, P, si, st):
    sents = P["sents"]
    def idx(w):
        for i, s in enumerate(sents):
            if w in s.lower():
                return i
        return len(sents)
    i_ex = idx("пример")
    i_err = idx("частая ошибка")
    ex, ey, R = 330, 420, 130
    paste(img, sprite("earth", R), ex, ey)
    a0 = fade(t, st(1))
    fraction(d, 900, 150, "g = ", "G · M", "(R + h)²", 48, WHITE, a0)
    if si < i_ex:
        h = 60 + 40 * math.sin(t * 0.8)
    else:
        h = R * ease((t - st(i_ex)) / 3)
    oy = ey - R - h
    d.ellipse([ex - 10, oy - 10, ex + 10, oy + 10], fill=ACC)
    # R и h
    d.line([ex + 25, ey, ex + 25, ey - R], fill=CYAN, width=3)
    text(d, (ex + 35, ey - R / 2), "R", 30, CYAN, 1, serif=True, anchor="lm")
    if h > 8:
        d.line([ex + 25, ey - R, ex + 25, oy], fill=ACC, width=3)
        text(d, (ex + 35, ey - R - h / 2), "h", 30, ACC, 1, serif=True, anchor="lm")
    d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=WHITE)
    dashed(d, ex - 25, ey, ex - 25, oy, WHITE, a0)
    text(d, (ex - 35, (ey + oy) / 2), "R + h", 26, WHITE, a0, serif=True, anchor="rm")
    if si >= i_ex:
        a = fade(t, st(i_ex) + 3)
        panel(d, (700, 260, 1100, 400), a)
        text(d, (900, 300), "h = R  →  r = 2R", 32, WHITE, a, serif=True, anchor="mm")
        text(d, (900, 355), "сила тяжести ÷ 4", 34, ACC, a, bold=True, anchor="mm")
    if si >= i_err:
        a = fade(t, st(i_err))
        panel(d, (660, 430, 1140, 530), a, RED)
        text(d, (900, 462), "✗  подставлять только h", 28, RED, a, anchor="mm")
        text(d, (900, 502), "✓  считать от центра: R + h", 28, GREEN, a, anchor="mm")


def scene6(img, d, t, P, si, st):
    sents = P["sents"]
    def idx(w):
        for i, s in enumerate(sents):
            if w in s.lower():
                return i
        return len(sents)
    i_find = idx("найдём")
    i_eq = idx("приравняем")
    i_low = idx("у самой поверхности")
    i_v1 = idx("первая космическая")
    i_T = idx("период")
    ex, ey = 360, 380
    paste(img, sprite("earth", 95), ex, ey)
    orb = 200
    d.ellipse([ex - orb, ey - orb, ex + orb, ey + orb], outline=col_a(DIM, 0.5), width=2)
    ang = t * 0.35
    mx, my = ex + orb * math.cos(ang), ey + orb * math.sin(ang)
    paste(img, sprite("moon", 26), mx, my)
    # скорость по касательной и «падение» к центру
    tx, ty = -math.sin(ang), math.cos(ang)
    arrow(d, mx, my, mx + 80 * tx, my + 80 * ty, GREEN, 1, w=4)
    arrow(d, mx, my, mx + (ex - mx) * 0.32, my + (ey - my) * 0.32, RED, 1, w=4)
    text(d, (mx + 90 * tx, my + 90 * ty), "v", 28, GREEN, 1, serif=True, anchor="mm")
    if si < i_find:
        a = fade(t, st(1))
        text(d, (880, 200), "Луна падает…", 36, WHITE, a, anchor="mm")
        text(d, (880, 250), "но летит вбок!", 36, GREEN, fade(t, st(min(2, len(sents) - 1))),
             bold=True, anchor="mm")
        return
    a = fade(t, st(i_find))
    fraction(d, 880, 140, "a = ", "v²", "r", 46, WHITE, a)
    if si >= i_eq:
        a2 = fade(t, st(i_eq))
        text(d, (880, 235), "m·v²/r = G·M·m/r²", 32, DIM, a2, serif=True, anchor="mm")
        # корень
        y = 320
        text(d, (720, y), "v = √", 46, ACC, a2, serif=True, anchor="lm")
        fraction(d, 930, y, "", "G · M", "r", 42, ACC, a2)
        d.line([835, y - 52, 1010, y - 52], fill=col_a(ACC, a2), width=3)
    if si >= i_low:
        a3 = fade(t, st(i_low))
        text(d, (880, 420), "у Земли: v = √(g · R)", 32, WHITE, a3, serif=True, anchor="mm")
    if si >= i_v1:
        a4 = fade(t, st(i_v1))
        panel(d, (660, 460, 1100, 540), a4, GREEN)
        text(d, (880, 500), "v₁ ≈ 7,9 км/с", 42, GREEN, a4, bold=True, anchor="mm")
    if si >= i_T:
        a5 = fade(t, st(i_T))
        panel(d, (90, 110, 330, 220), a5)
        fraction(d, 210, 165, "T = ", "2πr", "v", 38, WHITE, a5)


SUMMARY = ["Все тела притягиваются: F = G·m₁·m₂ / r²",
           "Сила растёт с массой и быстро падает с расстоянием",
           "G очень мала — заметно только у огромных тел",
           "g = G·M / R² и не зависит от массы тела",
           "На высоте расстояние — от центра: R + h",
           "Первая космическая скорость ≈ 7,9 км/с"]


def find_idx(sents, word, default):
    for i, s in enumerate(sents):
        if s.lower().startswith(word):
            return i
    return default


ORDW = ["первое", "второе", "третье", "четвёртое", "пятое", "шестое"]


def scene7(img, d, t, P, si, st):
    n = len(P["sents"])
    marks = [find_idx(P["sents"], w, 1 + k) for k, w in enumerate(ORDW)]
    for k, s in enumerate(SUMMARY):
        i = marks[k]
        nxt = marks[k + 1] if k + 1 < len(marks) else n
        cur_flag = i <= si < nxt
        a = fade(t, st(i))
        y = 130 + k * 68
        cur = cur_flag
        panel(d, (150, y - 26, 1130, y + 26), a, ACC if cur else WHITE)
        text(d, (180, y), f"{k + 1}", 30, ACC, a, bold=True, anchor="lm")
        text(d, (225, y), s, 28, WHITE if cur else DIM, a, anchor="lm")


QUEST = ["Как изменится сила, если расстояние уменьшить в 3 раза?",
         "Почему тяжёлый и лёгкий шарики падают с одинаковым ускорением?",
         "Зависит ли первая космическая скорость от массы спутника?"]
ANSW = ["Увеличится в 9 раз", "Масса тела сокращается в формуле g",
        "Нет — массы спутника в формуле нет"]


def scene8(img, d, t, P, si, st):
    qw = ["вопрос первый", "вопрос второй", "вопрос третий"]
    for k, q in enumerate(QUEST):
        i = find_idx(P["sents"], qw[k], 1 + k)
        a = fade(t, st(i))
        y = 150 + k * 110
        panel(d, (120, y - 40, 1160, y + 40), a, CYAN)
        text(d, (160, y), f"?{k + 1}", 32, CYAN, a, bold=True, anchor="lm")
        for j, line in enumerate(wrap(q, F(28), 900, d)):
            text(d, (230, y - (14 if len(wrap(q, F(28), 900, d)) > 1 else 0) + j * 30),
                 line, 28, WHITE, a, anchor="lm")
    # таймер паузы (после окончания речи части)
    rest = P["dur"] - t
    pause_left = rest + PAUSE_ANSWERS
    if t > st(len(P["sents"]) - 1):
        a = fade(t, st(len(P["sents"]) - 1))
        text(d, (640, 520), "Подумай…", 34, ACC, a, bold=True, anchor="mm")


def scene_pause(img, d, t_left):
    """5 секунд перед ответами: обратный отсчёт."""
    n = max(1, math.ceil(t_left))
    frac = t_left - math.floor(t_left) if t_left > 0 else 0
    r = 70
    d.ellipse([640 - r, 330 - r, 640 + r, 330 + r], outline=col_a(DIM, 0.6), width=6)
    d.arc([640 - r, 330 - r, 640 + r, 330 + r], -90, -90 + 360 * (t_left / PAUSE_ANSWERS),
          fill=ACC, width=8)
    text(d, (640, 330), str(n), 72, WHITE, 1, bold=True, anchor="mm")
    text(d, (640, 460), "Подумай над ответами", 34, DIM, 1, anchor="mm")


def scene9(img, d, t, P, si, st):
    n = len(P["sents"])
    last = n - 2  # «Урок окончен.»
    if si < last:
        for k, (q, ans) in enumerate(zip(QUEST, ANSW)):
            i = find_idx(P["sents"], ["первый", "второй", "третий"][k], 1 + k)
            a = fade(t, st(i))
            y = 150 + k * 110
            panel(d, (120, y - 42, 1160, y + 42), a, GREEN)
            text(d, (160, y - 14), q, 22, DIM, a, anchor="lm")
            text(d, (160, y + 18), "✓ " + ans, 30, GREEN, a, bold=True, anchor="lm")
    else:
        a = fade(t, st(last))
        paste(img, sprite("earth", 90), 640, 290, a)
        ang = t * 0.6
        paste(img, sprite("moon", 22), 640 + 170 * math.cos(ang), 290 + 60 * math.sin(ang), a)
        text(d, (640, 450), "Урок окончен", 54, WHITE, a, bold=True, anchor="mm")
        text(d, (640, 515), "Молодец!", 46, ACC, fade(t, st(n - 1)), bold=True, anchor="mm")


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]


def draw_title_card(img, d, t):
    a = fade(t, 0.2, 0.8)
    paste(img, sprite("earth", 120), 640, 300, a)
    ang = t * 0.7
    paste(img, sprite("moon", 28), 640 + 230 * math.cos(ang), 300 + 70 * math.sin(ang), a)
    text(d, (640, 480), "Закон всемирного тяготения", 52, WHITE, a, bold=True, anchor="mm")
    text(d, (640, 540), "Физика · 9 класс", 30, DIM, a, anchor="mm")


def draw_part_card(img, d, P, t, t_end):
    a = min(fade(t, 0.0, 0.5), 1 - fade(t, t_end - 0.5, 0.4))
    m = re.match(r"(Часть \S+)\.\s*(.*)", P["header"])
    big, small = ((m.group(1), m.group(2)) if m else ("Ответы", "Сверь свои ответы"))
    text(d, (640, 270), big.upper(), 30, ACC, a, bold=True, anchor="mm")
    lines = wrap(small, F(46, bold=True), 1000, d)
    for k, ln in enumerate(lines):
        text(d, (640, 340 + k * 58), ln, 46, WHITE, a, bold=True, anchor="mm")
    d.line([540, 305, 740, 305], fill=col_a(ACC, a * 0.7), width=3)


# --------------------------------------------------------------------------
# Рендер
# --------------------------------------------------------------------------
def render_frame(tl, T, bg):
    img = bg.copy().convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    parts = tl["parts"]
    # какая часть
    pi = 0
    for i, p in enumerate(parts):
        if T >= p["start"]:
            pi = i
    P = parts[pi]
    t = T - P["start"]
    in_part = t <= P["dur"]
    sts = P["sent_starts"]
    si = 0
    for i, s0 in enumerate(sts):
        if t >= s0:
            si = i
    st = lambda i: sts[min(max(i, 0), len(sts) - 1)]  # noqa: E731
    # переходы: затухание в начале/конце части
    nxt = parts[pi + 1]["start"] if pi + 1 < len(parts) else tl["total"]
    vis = min(fade(t, 0, 0.6), 1 - fade(T, nxt - 0.6, 0.6))

    scene_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scene_layer)
    if pi + 1 < len(parts) and parts[pi + 1]["answers"] and not in_part:
        scene_pause(scene_layer, sd, nxt - T)
        vis = 1.0
    elif pi == 0 and t < st(2):
        draw_title_card(scene_layer, sd, t)
        if t > st(2) - 0.6:
            vis = 1 - fade(t, st(2) - 0.6, 0.6)
    elif (pi > 0 and pi != 3 and si == 0
          and len(sts) > 1 and t < sts[1] - 0.1):
        draw_part_card(scene_layer, sd, P, t, sts[1])
    else:
        if pi == 0:
            vis = min(vis, fade(t, st(2), 0.6))
        elif pi != 3:
            vis = min(vis, fade(t, sts[1] if len(sts) > 1 else 0, 0.5))
        SCENES[min(pi, len(SCENES) - 1)](scene_layer, sd, t, P, si, st)
    if vis < 1:
        a = scene_layer.getchannel("A").point(lambda v: int(v * vis))
        scene_layer.putalpha(a)
    img.alpha_composite(scene_layer)

    # шапка: номер части + прогресс
    hdr = P["header"]
    m = re.match(r"(Часть \S+)\.\s*(.*)", hdr)
    if m:
        text(d, (40, 30), m.group(1).upper(), 18, ACC, 1, bold=True)
        name = m.group(2)
        if len(name) > 70:
            name = name[:67] + "…"
        text(d, (40, 54), name, 22, WHITE, 0.9)
    elif P["answers"] and in_part:
        text(d, (40, 30), "ОТВЕТЫ", 18, GREEN, 1, bold=True)
    d.rectangle([0, 0, W, 5], fill=(255, 255, 255, 30))
    d.rectangle([0, 0, int(W * T / tl["total"]), 5], fill=col_a(ACC, 0.9))

    # субтитры
    if in_part:
        s = P["sents"][si]
        f = F(28)
        lines = wrap(s, f, 1100, d)[:3]
        sa = min(fade(t, sts[si], 0.25),
                 1 - fade(t, (sts[si + 1] if si + 1 < len(sts) else P["dur"]) - 0.2, 0.2))
        if sa > 0:
            h = 40 * len(lines) + 24
            d.rounded_rectangle([90, H - 30 - h, W - 90, H - 30], 14,
                                fill=col_a((0, 0, 0), 0.55 * sa))
            for k, ln in enumerate(lines):
                text(d, (W / 2, H - 30 - h + 12 + 40 * k), ln, 28, WHITE, sa, anchor="ma")
    img.alpha_composite(ov)
    return img.convert("RGB")


def render_chunk(args):
    k, t0, t1, tl, path = args
    bg = make_bg()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          str(path)], stdin=subprocess.PIPE)
    n0, n1 = round(t0 * FPS), round(t1 * FPS)
    for n in range(n0, n1):
        p.stdin.write(render_frame(tl, n / FPS, bg).tobytes())
    p.stdin.close()
    p.wait()
    return path


def main():
    print("== Выравнивание текста по звуку ==")
    tl = build_timeline()
    total = tl["total"]
    print(f"Длительность: {total:.1f} с")
    if "--preview" in sys.argv:
        bg = make_bg()
        prev = OUT / "preview"
        prev.mkdir(exist_ok=True)
        for p in tl["parts"]:
            for frac in (0.15, 0.5, 0.92):
                T = p["start"] + p["dur"] * frac
                render_frame(tl, T, bg).save(prev / f"p{p['num']:02d}_{int(frac*100):02d}.jpg")
        print("кадры в", prev)
        return
    tmp = OUT / ".vtmp"
    tmp.mkdir(exist_ok=True)
    nchunks = 8
    bounds = [total * i / nchunks for i in range(nchunks + 1)]
    bounds = [round(b * FPS) / FPS for b in bounds]
    jobs = [(i, bounds[i], bounds[i + 1], tl, tmp / f"c{i:02d}.mp4") for i in range(nchunks)]
    with Pool(min(4, os.cpu_count() or 2)) as pool:
        for pth in pool.imap_unordered(render_chunk, jobs):
            print("  готов кусок", pth.name)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{j[4].resolve()}'\n" for j in jobs))
    out = OUT / FINAL_NAME.replace(".mp3", ".mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", OUT / FINAL_NAME, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                    out], check=True)
    print("Готово:", out, f"{duration(out):.1f} с")


if __name__ == "__main__":
    main()
