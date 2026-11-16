#!/usr/bin/env python3
"""
DON'T TURN AROUND — psychological horror short that talks to the viewer (90 s, 1080x1920, 30 fps, stereo 48 kHz).

VOICE FIRST: dta_audio.py generates/caches the whisperer (+ the OTHER, made from her own voice) and the SFX,
builds the timeline from the real clip lengths (word timings -> timings.json) and the binaural mix.
This file draws around it:
  * minimal dark 2-D illustration, deep blue-black, lit only by a phone; the person is only ever seen from behind
  * the figure: a too-tall thin silhouette, slightly darker than the dark, closer on every cut (never seen moving)
  * the reflection moment is PERFECT #000000 (no grain, no vignette, no subtitles) so the phone becomes a mirror
  * very slow push-ins, no shaking; one sting at the very end (last frame: a pale empty oval face)
  * small, thin, lowercase subtitles word by word (hook letter by letter), measured + wrapped, inside the safe zone
Usage:
  export ELEVENLABS_API_KEY=...        # read from the environment only, never printed
  python3 dont_turn_around.py --sheet  # contact sheet every 2 s + checks (figure distance, true black)
  python3 dont_turn_around.py          # audio -> 720p preview -> 1080x1920 final
"""
import argparse
import functools
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

import dta_audio as DA

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
BASE_W, BASE_H = 1080, 1920
SAFE_CX, SAFE_W = 460, 740
OUT_W, OUT_H, SO = BASE_W, BASE_H, 1.0
TL, EV = None, None

BG = (8, 10, 18)
WALL = (18, 22, 36)
FIG = (3, 4, 8)              # slightly darker than the dark
PHONE = (110, 160, 255)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def ease(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


@functools.lru_cache(maxsize=32)
def font(px, kind="thin"):
    f = {"thin": "/usr/share/fonts/opentype/inter/Inter-ExtraLight.otf", "light": "/usr/share/fonts/opentype/inter/Inter-Light.otf"}[kind]
    return ImageFont.truetype(f, max(6, int(px)))


def k(v):
    return v * SO


class D:
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def poly(self, pts, fill):
        self.d.polygon([(k(x), k(y)) for x, y in pts], fill=fill)

    def el(self, box, fill):
        self.d.ellipse([k(v) for v in box], fill=fill)

    def rect(self, box, fill, ol=None, w=0):
        self.d.rectangle([k(v) for v in box], fill=fill, outline=ol, width=int(k(w)) if w else 0)

    def line(self, pts, fill, w):
        self.d.line([(k(x), k(y)) for x, y in pts], fill=fill, width=max(1, int(k(w))), joint="curve")


def glow(img, cx, cy, r, color, strength=1.0):
    rp = max(2, int(k(r)))
    y, x = np.ogrid[-rp:rp + 1, -rp:rp + 1]
    a = np.clip(1 - np.sqrt(x * x + y * y) / rp, 0, 1) ** 2.2 * strength
    spr = Image.fromarray((a[..., None] * np.array(color, np.float32)).clip(0, 255).astype(np.uint8))
    x0, y0 = int(k(cx)) - rp, int(k(cy)) - rp
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(img.width, x0 + spr.width), min(img.height, y0 + spr.height)
    if ax1 > ax0 and ay1 > ay0:
        img.paste(ImageChops.add(img.crop((ax0, ay0, ax1, ay1)), spr.crop((ax0 - x0, ay0 - y0, ax1 - x0, ay1 - y0))), (ax0, ay0))


def zoom(img, z, cx, cy):
    if z <= 1.001:
        return img
    w, h = OUT_W / z, OUT_H / z
    x0 = clamp(k(cx) - w / 2, 0, OUT_W - w)
    y0 = clamp(k(cy) - h / 2, 0, OUT_H - h)
    return img.resize((OUT_W, OUT_H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


# ==========================================================================
# The room, the person (always from behind), the figure
# ==========================================================================
DOOR = (130, 420, 360, 1080)          # back wall, behind the person's left shoulder (upper-left of frame)
PERSON = (560, 1180)                   # back of the head
FIGURE_STAGES = [                      # (x, feet_y, height) - closer on every cut
    (245, 1080, 560),                 # in the doorway
    (330, 1210, 760),                 # inside the room
    (400, 1330, 980),                 # halfway to the bed
    (470, 1450, 1180),                # at the foot of the bed
]


@functools.lru_cache(maxsize=2)
def room(open_k=0.15):
    img = Image.new("RGB", (OUT_W, OUT_H), BG)
    d = D(img)
    d.rect((0, 0, 1080, 1180), WALL)
    d.rect((0, 1180, 1080, 1920), (6, 7, 12))
    x0, y0, x1, y1 = DOOR
    d.rect((x0 - 16, y0 - 16, x1 + 16, y1), (17, 20, 32))                      # frame
    d.rect((x0, y0, x1, y1), (1, 1, 3))                                         # darkness inside
    w = (x1 - x0) * (1 - open_k)
    d.poly([(x0 + (x1 - x0 - w), y0), (x1, y0), (x1, y1), (x0 + (x1 - x0 - w), y1)], (15, 18, 29))   # door leaf
    d.poly([(380, 1300), (1080, 1240), (1080, 1920), (300, 1920)], (12, 15, 26))     # bed
    d.rect((780, 1100, 1000, 1240), (10, 12, 20))                                 # nightstand
    return img


def draw_person(img, phone_k=1.0):
    """Seen only from behind: head + shoulders, the phone glow in front of the face."""
    d = D(img)
    x, y = PERSON
    glow(img, x + 120, y - 40, 520, (30, 50, 110), 0.9 * phone_k)
    d.el((x - 210, y + 110, x + 210, y + 560), (5, 6, 10))                       # shoulders / back
    d.el((x - 95, y - 120, x + 95, y + 110), (5, 6, 10))                         # back of the head
    d.line([(x + 80, y - 100), (x + 96, y - 10), (x + 82, y + 70)], (60, 90, 170), 5)   # rim light from the phone
    d.line([(x + 150, y + 160), (x + 196, y + 300)], (50, 80, 160), 6)


def draw_figure(img, stage, lean=0.0):
    """Too tall, too thin, long arms. No face. Just slightly darker than the dark."""
    d = D(img)
    x, fy, h = FIGURE_STAGES[stage]
    s = h / 1000
    head = (x + lean * 180 * s, fy - h + 70 * s)
    d.poly([(x - 55 * s, fy), (x - 70 * s, fy - h * 0.62), (x - 45 * s, fy - h * 0.86), (x + 45 * s, fy - h * 0.86),
            (x + 70 * s, fy - h * 0.62), (x + 55 * s, fy)], FIG)
    d.el((head[0] - 48 * s, head[1] - 72 * s, head[0] + 48 * s, head[1] + 72 * s), FIG)
    for side in (-1, 1):                                                        # long arms, past the knees
        d.line([(x + side * 55 * s, fy - h * 0.82), (x + side * 92 * s, fy - h * 0.45), (x + side * 80 * s, fy - h * 0.12)], FIG, 22 * s)
    return head


def subtitle_words(img, t, letters=False):
    for L in TL["lines"].values():
        if not (L["words"][0]["start"] <= t < L["words"][-1]["end"] + 0.6):
            continue
        if letters:                                                          # hook: letter by letter
            txt = ""
            for w in L["words"]:
                if t >= w["start"]:
                    n = int(len(w["word"]) * clamp((t - w["start"]) / max(0.05, w["end"] - w["start"])))
                    txt += (" " if txt else "") + w["word"][:max(1, n)]
            shown = txt.lower().split(" ")
        else:
            shown = [w["word"].lower() for w in L["words"] if t >= w["start"]]
        size = 44
        f = font(k(size), "thin")
        lines, cur = [], ""
        for wd in shown:                                                      # measure + wrap inside the safe zone
            test = (cur + " " + wd).strip()
            if f.getlength(test) > k(SAFE_W):
                lines.append(cur)
                cur = wd
            else:
                cur = test
        lines.append(cur)
        d = ImageDraw.Draw(img, "RGBA")
        y = 1280 - (len(lines) - 1) * 30
        for ln in lines:
            d.text((k(SAFE_CX), k(y)), ln, font=f, fill=(235, 238, 245), anchor="mm")
            y += 60


# ==========================================================================
# Scenes (each returns (image, params)); params: grain, vig, black (pure #000000), subs
# ==========================================================================
def emoji_img(px):
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((70, 70), "🎧", font=f, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        return im.resize((px, int(px * im.height / im.width)), Image.LANCZOS)
    except Exception:  # noqa: BLE001
        return None


def scene_disclaimer(t):
    """0-2 s: black, thin headphones icon, 'BEST EXPERIENCED WITH HEADPHONES', 'in the dark'."""
    img = Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0))
    a = int(255 * (0.5 + 0.5 * clamp(t / 0.2)))
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = k(SAFE_CX), k(720)
    d.arc([cx - k(130), cy - k(150), cx + k(130), cy + k(110)], 180, 360, fill=(255, 255, 255, a), width=int(k(6)))
    for side in (-1, 1):
        d.rounded_rectangle([cx + side * k(130) - k(30), cy - k(20), cx + side * k(130) + k(30), cy + k(110)], radius=int(k(18)),
                            outline=(255, 255, 255, a), width=int(k(6)))
    line = "BEST EXPERIENCED WITH HEADPHONES"
    size = 42
    while font(k(size), "light").getlength(line) + k(size * 1.4) > k(SAFE_W):
        size -= 1
    em = emoji_img(int(k(size * 1.15)))
    tw = font(k(size), "light").getlength(line)
    x0 = cx - (tw + (em.width + k(14) if em else 0)) / 2
    if em:
        e = em.copy()
        e.putalpha(e.getchannel("A").point(lambda v: v * a // 255))
        img.paste(e, (int(x0), int(k(960) - e.height / 2)), e)
        x0 += em.width + k(14)
    d.text((x0, k(960)), line, font=font(k(size), "light"), fill=(255, 255, 255, a), anchor="lm")
    d.text((cx, k(1030)), "in the dark", font=font(k(32), "thin"), fill=(200, 200, 205, a), anchor="mm")
    return img, dict(grain=0, vig=0, subs=False)


def scene_hook(t):
    """2-4 s: black; a whisper in the right ear only; the subtitle appears letter by letter."""
    img = Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0))
    subtitle_words(img, t, letters=True)
    return img, dict(grain=3, vig=0, subs=False)


def scene1(t):
    """The bedroom from behind, lit only by your phone. The door is slightly open."""
    img = room(0.15).copy()
    draw_person(img)
    z = 1 + 0.06 * ease((t - EV["bed"]) / (EV["door"] - EV["bed"]))
    return zoom(img, z, 540, 1000), {}


def scene2(t):
    """Slow push-in on the open door. Darkness inside. (The creak lands on 'behind you'.)"""
    u = ease((t - EV["door"]) / (EV["fig1"] - EV["door"]))
    img = room(0.15).copy()
    draw_person(img)
    return zoom(img, 1.06 + 1.1 * u, lerp(540, 245, u), lerp(1000, 760, u)), {}


def scene3(t):
    """Cut back: the door is wider. A tall thin shape stands in the doorway."""
    img = room(0.55).copy()
    draw_figure(img, 0)
    draw_person(img)
    z = 1 + 0.04 * ease((t - EV["fig1"]) / 8)
    return zoom(img, z, 540, 1000), {}


def scene4(t):
    """Each cut, it's closer. We never see it move. 1 s of black between cuts."""
    if EV["blk1"] <= t < EV["fig3"] or EV["blk2"] <= t < EV["fig4"]:
        return Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0)), dict(grain=4, vig=0)
    stage = 1 if t < EV["blk1"] else (2 if t < EV["blk2"] else 3)
    img = room(0.55).copy()
    draw_figure(img, stage)
    draw_person(img)
    start = {1: EV["fig2"], 2: EV["fig3"], 3: EV["fig4"]}[stage]
    return zoom(img, 1 + 0.03 * (t - start), 540, 1000), {}


def scene5(t):
    """THE REFLECTION: perfect #000000 - the viewer's phone becomes a black mirror."""
    if t < EV["black"]:                                                     # 1.5 s of silence on the last image first
        img = room(0.55).copy()
        draw_figure(img, 3)
        draw_person(img)
        return zoom(img, 1.08, 540, 1000), dict(subs=True)
    return Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0)), dict(black=True)


def scene6(t):
    """It stands right behind the person, bent over the shoulder, its head next to theirs, lit by the phone."""
    img = room(0.55).copy()
    d = D(img)
    x, y = PERSON
    d.poly([(x - 330, 1920), (x - 300, y - 40), (x - 170, y - 330), (x - 60, y - 300), (x - 120, y + 60), (x - 140, 1920)], FIG)
    d.el((x - 210, y - 150, x - 50, y + 20), FIG)                            # its head, next to theirs
    d.line([(x - 240, y - 60), (x - 120, y + 260), (x + 40, y + 240)], FIG, 26)   # a long arm around the shoulder
    glow(img, x - 130, y - 70, 260, (14, 22, 48), 0.9)                       # faint phone spill behind its head
    d.d.arc([k(x - 210), k(y - 150), k(x - 50), k(y + 20)], 300, 420, fill=(50, 75, 150), width=int(k(4)))   # rim light on its head
    d.line([(x - 120, y + 260), (x + 40, y + 240)], (35, 55, 115), 3)                                    # and on its fingers
    draw_person(img)
    d.line([(x - 60, y - 110), (x - 50, y - 30)], (40, 60, 120), 4)        # phone light catches its cheek
    u = ease((t - EV["behind"]) / 3.0)
    return zoom(img, 1.15 + 0.12 * u, x - 60, y), {}


def scene7(t):
    """'It just wanted to see your face.' Slow fade to black. 'it saw you.' Last frame: the empty pale face."""
    if t >= EV["face"]:
        img = Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0))
        d = D(img)
        d.poly([(SAFE_CX - 260, 1920), (SAFE_CX - 200, 1150), (SAFE_CX + 200, 1150), (SAFE_CX + 260, 1920)], (10, 12, 20))
        d.el((SAFE_CX - 150, 640, SAFE_CX + 150, 1060), (196, 200, 210))     # a pale, empty oval
        return img, dict(grain=6, subs=False)
    if t >= EV["fade"]:
        img = Image.new("RGB", (OUT_W, OUT_H), (0, 0, 0))
        if t >= EV["saw"]:
            a = int(255 * ease((t - EV["saw"]) / 1.4))
            ImageDraw.Draw(img, "RGBA").text((k(SAFE_CX), k(900)), "it saw you.", font=font(k(46), "thin"), fill=(235, 235, 240, a),
                                              anchor="mm")
        return img, dict(grain=3, subs=False)
    img, prm = scene6(t)
    f = ease((t - (EV["fade"] - 4.0)) / 4.0)
    if f > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), f)
    return img, prm


SCENES = {"D": scene_disclaimer, "H": scene_hook, "1": scene1, "2": scene2, "3": scene3, "4": scene4, "5": scene5,
          "6": scene6, "7": scene7}


# ==========================================================================
# Post: grain + vignette everywhere EXCEPT the pure-black reflection
# ==========================================================================
_FX = {}


def fx_init():
    if _FX.get("size") == (OUT_W, OUT_H):
        return
    rng = np.random.default_rng(6)
    y, x = np.ogrid[0:OUT_H, 0:OUT_W]
    r = np.sqrt(((x - OUT_W / 2) / (OUT_W / 2)) ** 2 + ((y - OUT_H / 2) / (OUT_H / 2)) ** 2) / 1.414
    _FX.update(size=(OUT_W, OUT_H), vig=(1 - 0.65 * r ** 1.6).astype(np.float32)[..., None],
               grain=[(rng.normal(0, 1, ((OUT_H + 1) // 2, (OUT_W + 1) // 2)) * 10).astype(np.int8) for _ in range(8)])


def render_frame(i):
    t = i / FPS
    fx_init()
    scene = next((s["scene"] for s in TL["scenes"] if s["start"] <= t < s["end"]), "7")
    img, prm = SCENES[scene](t)
    if prm.get("black"):
        return bytes(OUT_W * OUT_H * 3)                                      # perfect #000000: nothing else at all
    if prm.get("subs", True) and scene not in ("D", "H"):
        subtitle_words(img, t)
    a = np.asarray(img, dtype=np.float32)
    if prm.get("vig", 1):
        a *= _FX["vig"]
    g = prm.get("grain", 8)
    if g:
        n = np.kron(_FX["grain"][i % 8], np.ones((2, 2), np.int8))[:OUT_H, :OUT_W].astype(np.float32)
        a += n[..., None] * (g / 10.0) * (a.mean(axis=2, keepdims=True) > 1.5)   # keep pure blacks pure
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def _init(w, h, tl, ev):
    global OUT_W, OUT_H, SO, TL, EV
    OUT_W, OUT_H, SO, TL, EV = w, h, w / BASE_W, tl, ev


def compute_events():
    ev = dict(TL["marks"])
    ev["scene"] = {s["scene"]: s for s in TL["scenes"]}
    return ev


def contact_sheet(path, w=270, h=480, every=2.0):
    _init(w, h, TL, EV)
    times = [x * every for x in range(int(TL["total"] / every) + 1)] + [EV["face"] + 0.5]
    cols = 12
    sheet = Image.new("RGB", (cols * w, ((len(times) + cols - 1) // cols) * (h + 24)), (60, 60, 60))
    dd = ImageDraw.Draw(sheet)
    for kk, tt in enumerate(times):
        im = Image.frombytes("RGB", (w, h), render_frame(int(round(tt * FPS))))
        x, y = (kk % cols) * w, (kk // cols) * (h + 24)
        sheet.paste(im, (x, y + 24))
        dd.text((x + 4, y + 4), f"{tt:.0f}s", fill=(255, 255, 255))
    sheet.save(path)
    blk = [np.frombuffer(render_frame(int(round(tt * FPS))), np.uint8).max() for tt in np.arange(EV["black"] + 0.05, EV["behind"], 0.5)]
    sizes = [FIGURE_STAGES[s][2] for s in range(4)]
    print("Wrote", path, "| reflection max pixel value:", max(blk), "| figure heights per cut:", sizes,
          "| closer each cut:", all(a < b for a, b in zip(sizes, sizes[1:])))


def render(out, w, h, wav, preset, crf, workers):
    n = int(round(TL["total"] * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-maxrate", "6M",
           "-bufsize", "12M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", "-shortest", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(workers, initializer=_init, initargs=(w, h, TL, EV)) as pool:
        for kk, fr in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(fr)
            if kk % 600 == 0:
                print(f"  {os.path.basename(out)} {kk}/{n}", flush=True)
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg failed")
    print("Wrote", out)


def main():
    global TL, EV
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    a = ap.parse_args()
    usage = DA.generate_all()
    TL = DA.build_timeline()
    DA.save_timings(TL, usage["engine"])
    EV = compute_events()
    if not (75 <= TL["total"] <= 95):
        sys.exit(f"duration {TL['total']} s is outside 75-95 s")
    if a.sheet:
        contact_sheet(os.path.join(HERE, ".cache_sheet.png"))
        return
    wav = os.path.join(HERE, "dta_mix.wav")
    DA.build_mix(TL, wav)
    for s in TL["scenes"]:
        print(f"  scene {s['scene']:<2} {s['name']:<38} {s['start']:6.2f} - {s['end']:6.2f}")
    print("ElevenLabs usage:", usage)
    if a.preview or not a.final:
        render(os.path.join(HERE, "dont_turn_around_preview_720p.mp4"), 720, 1280, wav, "veryfast", 23, a.workers)
    if a.final or not a.preview:
        render(os.path.join(HERE, "dont_turn_around.mp4"), 1080, 1920, wav, "medium", 21, a.workers)


if __name__ == "__main__":
    main()
