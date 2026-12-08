#!/usr/bin/env python3
"""Edit an episode: timeline from shotlist + voice lengths -> 1080x1920 H.264 with overlays, burned subtitles,
voice/SFX/music mix at -14 LUFS, and an .srt.

    python3 tools/edit.py 6            # -> episodes/ep06/final/ep06.mp4 + ep06_en.srt
Shots that are not animated yet fall back to their keyframe (marked PREVIEW) so the cut can be checked early.
"""
import json
import math
import os
import re
import subprocess
import sys
import textwrap
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("EP", "5")
sys.path.insert(0, str(ROOT.parent / "lampkeeper" / "src"))
import audio as A  # noqa: E402  (synth SFX + music engine)
import voices as V  # noqa: E402

SR, FPS, W, H = 48000, 24, 1080, 1920
FONTS = ROOT / "series_bible" / "fonts"
SFXD = ROOT / "series_bible" / "sfx"
# series SFX (Season 1 ElevenLabs takes) first, then the synth library
SFX_FILE = {"stamp": "sfx_stamp", "title_sting": "sfx_dramatic_sting", "tbc_sting": "sfx_tbc_sting",
            "shine": "sfx_golden_shine", "pencil_scratch": "sfx_page_flip", "whoosh": "sfx_power_whoosh",
            "footsteps": "sfx_running_whoosh", "gasp": "sfx_crowd_gasp", "slap": "sfx_slap", "boom": "sfx_wall_boom"}
SFX_SYN = {"ding": "chime", "splash": "splash", "water_roar": "water_roar", "low_boom": "low_boom",
           "paper_tear": "paper", "silence": None}
SFX_AT = {"ding": 0.2, "stamp": 0.12}
SPK_COL = {"system": (140, 225, 255), "editor": (255, 120, 120)}


def font(name, size):
    f = {"title": "Bangers-Regular.ttf", "anton": "Anton-Regular.ttf", "sub": "Montserrat[wght].ttf"}[name]
    ft = ImageFont.truetype(str(FONTS / f), size)
    if name == "sub":
        try:
            ft.set_variation_by_axes([800])
        except Exception:
            pass
    return ft


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", t)).strip()


# ───────────────────────── timeline ─────────────────────────
def timeline(epd):
    shots = json.loads((epd / "shotlist.json").read_text())
    meta = json.loads((epd / "lines.json").read_text())
    t = 0.0
    for s in shots:
        lines, c = [], 0.25
        for i, l in enumerate(s["lines"]):
            d = meta[f"{s['id']}_{i}"]["dur"]
            lines.append({**l, "id": f"{s['id']}_{i}", "t0": t + c, "dur": d})
            c += d + 0.15
        need = c + 0.2 if lines else 0
        s["t0"], s["D"], s["L"] = t, round(max(s["dur"], need) * FPS) / FPS, lines
        t += s["D"]
    return shots, t


# ───────────────────────── overlays ─────────────────────────
def text_c(d, cx, y, txt, ft, fill, stroke=6, sfill=(0, 0, 0)):
    w = d.textlength(txt, font=ft)
    d.text((cx - w / 2, y), txt, font=ft, fill=fill, stroke_width=stroke, stroke_fill=sfill)


def sys_window(title, rows, warn=False):
    im = Image.new("RGBA", (900, 150 + 80 * len(rows)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    edge = (255, 110, 110, 255) if warn else (120, 220, 255, 255)
    d.rounded_rectangle((6, 6, im.width - 6, im.height - 6), 26, fill=(10, 30, 70, 215), outline=edge, width=5)
    d.rounded_rectangle((20, 20, im.width - 20, 100), 16, fill=edge[:3] + (60,))
    text_c(d, im.width / 2, 28, title, font("anton", 60), (255, 255, 255), 0)
    for i, r in enumerate(rows):
        text_c(d, im.width / 2, 125 + 80 * i, r, font("sub", 50), (230, 245, 255), 0)
    glow = im.filter(ImageFilter.GaussianBlur(14))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(glow)
    out.alpha_composite(im)
    return out


def stamp_img():
    im = Image.new("RGBA", (760, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    red = (225, 30, 40, 235)
    d.rounded_rectangle((10, 10, 750, 290), 20, fill=(246, 240, 226, 235), outline=red, width=14)
    text_c(d, 380, 40, "DUE:", font("anton", 90), red, 0)
    text_c(d, 380, 140, "CHAPTER 60", font("anton", 110), red, 0)
    return im.rotate(-9, resample=Image.BICUBIC, expand=True)


def title_img():
    im = Image.new("RGBA", (W, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text_c(d, W / 2, 40, "I Got Transported Into a Manhua...", font("title", 76), (255, 248, 230), 7)
    text_c(d, W / 2, 140, "But I'm Not the", font("title", 120), (255, 205, 70), 9)
    text_c(d, W / 2, 270, "Main Character", font("title", 140), (255, 205, 70), 9)
    text_c(d, W / 2, 470, "SEASON 2  ·  EPISODE 6", font("anton", 62), (255, 255, 255), 6)
    text_c(d, W / 2, 560, "UNWRITTEN", font("title", 150), (255, 90, 90), 9)
    return im


def endcard_img():
    im = Image.new("RGBA", (W, 600), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text_c(d, W / 2, 40, "TO BE CONTINUED...", font("title", 120), (255, 248, 230), 9)
    text_c(d, W / 2, 220, "PART 7", font("anton", 110), (255, 90, 90), 8)
    text_c(d, W / 2, 380, "Follow so the Editor can't delete you either", font("sub", 40), (255, 255, 255), 4)
    return im


OV = {}


def overlays():
    if not OV:
        OV["sys_warning"] = sys_window("WARNING!", ["Host has no script.", "Background budget: 0"], warn=True)
        OV["sys_quest"] = sys_window("NEW QUEST", ["Be Worth The Ink", "Failure: deletion"])
        OV["stamp"] = stamp_img()
        OV["title"] = title_img()
        OV["endcard"] = endcard_img()
    return OV


def pop(lt, a=0.0, dur=0.25, overshoot=1.12):
    k = min(1.0, max(0.0, (lt - a) / dur))
    if k <= 0:
        return 0.0
    return overshoot - (overshoot - 1) * (1 - (1 - k) ** 3) if k < 1 else 1.0


def paste_scaled(frame, img, cx, cy, sc, alpha=1.0):
    if sc <= 0:
        return
    im = img.resize((max(1, int(img.width * sc)), max(1, int(img.height * sc))), Image.BICUBIC)
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im.putalpha(a)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def draw_overlay(frame, s, lt):
    o = s.get("overlay")
    ov = overlays()
    if o in ("sys_warning", "sys_quest"):
        k = pop(lt, 0.15)
        paste_scaled(frame, ov[o], W / 2, 1180, k * (1 + 0.01 * math.sin(lt * 6)))
    elif o == "stamp":
        k = min(1.0, max(0.0, (lt - 0.1) / 0.18))
        if k > 0:
            paste_scaled(frame, ov["stamp"], W / 2, 1180, 2.4 - 1.4 * k, min(1.0, k * 1.5))
    elif o == "title":
        k = min(1.0, max(0.0, (lt - 0.2) / 0.5))
        paste_scaled(frame, ov["title"], W / 2, 640, 0.9 + 0.1 * k + 0.012 * lt, k)
    elif o == "endcard":
        k = min(1.0, max(0.0, (lt - 0.4) / 0.6))
        paste_scaled(frame, ov["endcard"], W / 2, 760, 1.0, k)


def draw_subs(frame, shots, t):
    d = ImageDraw.Draw(frame)
    ft = font("sub", 54)
    for s in shots:
        for l in s["L"]:
            if l["t0"] - 0.05 <= t < l["t0"] + l["dur"] + 0.2:
                col = SPK_COL.get(l["who"], (255, 255, 255))
                rows = textwrap.wrap(plain(l["text"]), 26)
                y = 1560 - 34 * (len(rows) - 1)
                for r in rows:
                    text_c(d, W / 2, y, r, ft, col, 6)
                    y += 70
                return


# ───────────────────────── fx ─────────────────────────
PAPER = np.array([244, 240, 230], np.float32)


def pencil(img):
    """Colour frame -> graphite sketch on paper (colour-dodge of the blurred negative)."""
    g = np.asarray(img.convert("L"), np.float32)
    blur = np.asarray(Image.fromarray((255 - g).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32)
    sk = np.clip(g * 255.0 / np.maximum(1.0, 255.0 - blur), 0, 255) / 255.0
    sk = sk ** 2.2
    return sk[..., None] * PAPER + (1 - sk[..., None]) * np.array([60, 58, 66], np.float32)


_GRID = {}


def apply_fx(frame, fx, p):
    """p = 0..1 progress through the shot. Returns RGB image with the sketch spreading."""
    if "g" not in _GRID:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _GRID["g"] = (yy / H, xx / W, np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.45) / (H / 2)) ** 2))
    yn, xn, r = _GRID["g"]
    if fx == "sketch_wipe":          # creeps down from the fingertips (top) to ~65% of the frame
        edge = 0.08 + 0.6 * min(1.0, p * 1.3)
        m = np.clip((edge - yn + 0.03 * np.sin(xn * 20)) / 0.06, 0, 1)
    elif fx == "sketch_edges":       # the room drains to pencil from the edges, he stays in colour
        edge = 1.45 - 0.75 * min(1.0, p * 1.2)
        m = np.clip((r - edge) / 0.12, 0, 1)
    else:
        return frame
    c = np.asarray(frame.convert("RGB"), np.float32)
    out = c * (1 - m[..., None]) + pencil(frame) * m[..., None]
    return Image.fromarray(out.astype(np.uint8))


# ───────────────────────── video ─────────────────────────
def clip_frames(epd, s):
    p = epd / "shots" / f"{s['id']}.mp4"
    if p.exists():
        import imageio.v2 as iio
        r = iio.get_reader(str(p))
        fr = [Image.fromarray(f) for f in r]
        r.close()
        return fr, False
    return [Image.open(epd / "keyframes" / f"{s['id']}.png").convert("RGB")], True


def render_video(epd, shots, total, out):
    n = round(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    previews = []
    for s in shots:
        frames, prev = clip_frames(epd, s)
        if prev:
            previews.append(s["id"])
        nd = round(s["D"] * FPS)
        N = len(frames)
        for i in range(nd):
            t = s["t0"] + i / FPS
            src = frames[min(N - 1, int(i * N / nd)) if nd > N else i]
            f = src.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
            if s.get("fx"):
                f = apply_fx(f, s["fx"], i / nd)
            f = f.convert("RGBA")
            draw_overlay(f, s, i / FPS)
            draw_subs(f, shots, t)
            if prev:
                ImageDraw.Draw(f).text((30, 30), "PREVIEW", font=font("anton", 50), fill=(255, 0, 0))
            ff.stdin.write(f.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    return previews


# ───────────────────────── audio ─────────────────────────
def load_sfx(name):
    if name in SFX_FILE:
        return V.decode(SFXD / f"{SFX_FILE[name]}.mp3")
    syn = SFX_SYN.get(name, name)
    return None if syn is None else A.sfx(syn)


def put(buf, x, t, g=1.0):
    a = int(t * SR)
    b = min(len(buf), a + len(x))
    if b > a:
        buf[a:b] += x[:b - a] * g


MUSIC = [("s01", "bg"), ("s13", "tension"), ("s21", "none"), ("s22", "bg_soft"), ("s25", "cliff")]


def music_bed(shots, total):
    buf = np.zeros(int((total + 1) * SR), np.float32)
    starts = {s["id"]: s["t0"] for s in shots}
    bg = V.decode(SFXD / "sfx_music_bg.mp3")
    for i, (sid, mood) in enumerate(MUSIC):
        a = starts[sid]
        b = starts[MUSIC[i + 1][0]] if i + 1 < len(MUSIC) else total
        dur = b - a
        if mood in ("bg", "bg_soft"):
            x = np.tile(bg, int(dur * SR / len(bg)) + 2)[:int(dur * SR)] * (0.5 if mood == "bg" else 0.3)
        elif mood == "none":
            x = np.zeros(int(dur * SR), np.float32)
        else:
            x = A.music_for(mood, dur, seed=6)[:int(dur * SR)] * 0.8
        f = int(0.3 * SR)
        x = x.copy()
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        put(buf, x, a)
    return buf


def mix(epd, shots, total, out):
    n = int((total + 1) * SR)
    vox, fx = np.zeros(n, np.float32), np.zeros(n, np.float32)
    for s in shots:
        for l in s["L"]:
            put(vox, V.decode(epd / "audio" / f"{l['id']}.wav"), l["t0"])
        for name in s.get("sfx", []):
            x = load_sfx(name)
            if x is not None:
                put(fx, x, s["t0"] + SFX_AT.get(name, 0.05), 0.55)
    mus = music_bed(shots, total)
    env = np.convolve(np.abs(vox), np.ones(int(0.25 * SR)) / (0.25 * SR), mode="same")
    duck = 1.0 - 0.7 * np.clip(env / 0.02, 0, 1)
    y = vox * 1.0 + fx + mus[:n] * duck
    y = y[:int(total * SR)]
    raw = out.with_suffix(".raw.wav")
    pcm = (np.clip(y / max(1.0, np.abs(y).max()), -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "pan=stereo|c0=c0|c1=c0", str(raw)], input=pcm, check=True)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af",
                           "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    j = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    gain = -14.0 - float(j["input_i"])   # plain gain to -14 LUFS, limiter catches the peaks
    ln = f"volume={gain:.2f}dB,alimiter=limit=0.84:level=false"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", ln, "-ar", str(SR), str(out)],
                   check=True)
    raw.unlink()


def srt(shots, out):
    def ts(t):
        ms = int(round(t * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows, k = [], 1
    for s in shots:
        for l in s["L"]:
            rows.append(f"{k}\n{ts(l['t0'])} --> {ts(l['t0'] + l['dur'] + 0.2)}\n{plain(l['text'])}\n")
            k += 1
    out.write_text("\n".join(rows))


def main(ep):
    epd = ROOT / "episodes" / f"ep{int(ep):02d}"
    fin = epd / "final"
    edit = epd / "edit"
    fin.mkdir(exist_ok=True)
    edit.mkdir(exist_ok=True)
    shots, total = timeline(epd)
    (edit / "timeline.json").write_text(json.dumps([{k: s[k] for k in ("id", "t0", "D")} for s in shots], indent=1))
    print(f"total {total:.1f}s, {len(shots)} shots", flush=True)
    vid, wav = edit / "video.mp4", edit / "mix.wav"
    prev = render_video(epd, shots, total, vid)
    mix(epd, shots, total, wav)
    out = fin / f"ep{int(ep):02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(wav), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    srt(shots, fin / f"ep{int(ep):02d}_en.srt")
    print("EDIT_DONE", out, "previews:", prev or "none", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
