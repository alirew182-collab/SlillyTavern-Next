#!/usr/bin/env python3
"""STEPS 3–6: animate stills, build sound design, burn captions, render, QA.

    python voice.py        # voiceover + word timings + script.md
    python make_short.py   # -> final_short.mp4, contact_sheet.jpg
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
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from story import LINES, RED_ONLY_IN_TWIST, RED_WORDS, TWIST_LINE  # noqa: E402

W, H, FPS = 1080, 1920, 30
SR = 48000
CAP_FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SHOTS = HERE / "shots"
IMAGES = HERE / "images"


# ---------------------------------------------------------------------------
# timeline
# ---------------------------------------------------------------------------
def load_timeline():
    d = json.loads((HERE / "words.json").read_text())
    words = d["words"]
    line_start = {}
    for w in words:
        line_start.setdefault(w["line"], w["start"])
    starts = [0.0] + [line_start[i] - 0.08 for i in range(1, len(LINES))]
    # key moments
    twist_words = [w for w in words if w["line"] == TWIST_LINE]
    t_twist = twist_words[-1]["start"]                        # "...keeping it IN."
    knock_words = [w["start"] for w in words if w["line"] == 13]
    last_end = words[-1]["end"]
    final_knocks = [last_end + 0.35, last_end + 0.72, last_end + 1.09]
    total = round((final_knocks[-1] + 0.55) * FPS) / FPS
    return {"words": words, "starts": starts, "t_twist": t_twist,
            "knocks": knock_words, "final_knocks": final_knocks,
            "hook_knocks": [], "total": total, "voice_dur": d["duration"]}


# ---------------------------------------------------------------------------
# captions: 2–3 words, key words red, safe zone (centre-left, above bottom 20%)
# ---------------------------------------------------------------------------
def attach_punct(words):
    """Edge word boundaries carry no punctuation — borrow it from the script."""
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower().replace("’", "'"))
    by_line = {}
    for w in words:
        by_line.setdefault(w["line"], []).append(w)
    for li, ws in by_line.items():
        toks = LINES[li][0].split()
        j = 0
        for w in ws:
            target, acc, last = norm(w["text"]), "", None
            while j < len(toks) and len(acc) < len(target):
                acc += norm(toks[j])
                last = toks[j]
                j += 1
            m = re.search(r"[.,?!]+$", last or "")
            w["punct"] = m.group(0) if m else ""
    return words


def caption_chunks(words):
    attach_punct(words)
    # sentences first, then balanced groups of <=3 words (no lonely orphans)
    sents, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if w.get("punct") or nxt is None or nxt["line"] != w["line"]:
            sents.append(cur)
            cur = []
    chunks = []
    # hook: first caption is just two big words, readable at a glance at 0:00
    if len(sents[0]) > 3:
        chunks.append(sents[0][:2])
        sents[0] = sents[0][2:]
    for sw in sents:
        n = len(sw)
        k = math.ceil(n / 3)
        sizes = [n // k + (1 if j < n % k else 0) for j in range(k)]
        p = 0
        for sz in sizes:
            chunks.append(sw[p:p + sz])
            p += sz
    out = []
    for i, ch in enumerate(chunks):
        t0 = 0.0 if i == 0 else ch[0]["start"] - 0.04
        t1 = chunks[i + 1][0]["start"] - 0.04 if i + 1 < len(chunks) else ch[-1]["end"] + 0.4
        t1 = min(t1, ch[-1]["end"] + 0.6)
        out.append({"t0": t0, "t1": t1, "words": ch})
    return out


def is_red(w):
    k = re.sub(r"[^a-z0-9]", "", w["text"].lower())
    if k in RED_ONLY_IN_TWIST:
        return k != "it" and w["line"] >= TWIST_LINE
    return k in RED_WORDS or k == "3am"


CAP_Y = int(H * 0.60)          # slightly below the middle
CAP_CX = 500                   # nudged left of the Shorts action buttons
CAP_MAXW = 820                 # stays within x≈90..910 (right UI column ≈ 940+)


def draw_caption(img, chunk, t):
    d = ImageDraw.Draw(img)
    words = chunk["words"]
    texts = [(w["text"] + ("?" if "?" in w.get("punct", "") else "")).upper()
             .replace("’", "'") for w in words]
    size = 96
    f = ImageFont.truetype(CAP_FONT, size)
    space = d.textlength(" ", font=f)
    widths = [d.textlength(s, font=f) for s in texts]
    while sum(widths) + space * (len(texts) - 1) > CAP_MAXW and size > 60:
        size -= 4
        f = ImageFont.truetype(CAP_FONT, size)
        space = d.textlength(" ", font=f)
        widths = [d.textlength(s, font=f) for s in texts]
    # pop-in: scale 1.12 -> 1 over 0.12 s
    age = t - chunk["t0"]
    pop = 1 + 0.12 * max(0.0, 1 - age / 0.12) if chunk["t0"] > 0 else 1.0
    if pop > 1.001:
        base_w = sum(widths) + space * (len(texts) - 1)
        pop = min(pop, CAP_MAXW / max(base_w, 1))      # never leave the safe zone
    if pop > 1.001:
        size2 = int(size * pop)
        f = ImageFont.truetype(CAP_FONT, size2)
        space = d.textlength(" ", font=f)
        widths = [d.textlength(s, font=f) for s in texts]
    total = sum(widths) + space * (len(texts) - 1)
    x = CAP_CX - total / 2
    stroke = max(6, int(f.size * 0.09))
    for s, wd, w in zip(texts, widths, words):
        spoken = t >= w["start"] - 0.05
        col = (235, 30, 35) if is_red(w) else (255, 255, 255)
        if not spoken and chunk["t0"] > 0:
            col = tuple(int(c * 0.78) for c in col)   # upcoming words slightly dimmer
        d.text((x, CAP_Y), s, font=f, fill=col, stroke_width=stroke,
               stroke_fill=(0, 0, 0), anchor="lm")
        x += wd + space


# ---------------------------------------------------------------------------
# frame effects
# ---------------------------------------------------------------------------
def load_stills():
    stills = []
    imgs = sorted(IMAGES.glob("*.*")) if IMAGES.is_dir() else []
    for i, (_, shot) in enumerate(LINES):
        if imgs:   # user-supplied images, in script order (cycled if fewer)
            im = Image.open(imgs[i % len(imgs)]).convert("RGB")
            # cover-crop to 1.15x frame
            tw, th = int(W * 1.15), int(H * 1.15)
            s = max(tw / im.width, th / im.height)
            im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
            l, t = (im.width - tw) // 2, (im.height - th) // 2
            stills.append(im.crop((l, t, l + tw, t + th)))
        else:
            stills.append(Image.open(SHOTS / f"{shot}.png").convert("RGB"))
    scare = Image.open(SHOTS / "scare.png").convert("RGB")
    return stills, scare


def precompute():
    rng = np.random.default_rng(1)
    grains = [(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)) for _ in range(6)]
    grains = [np.kron(g, np.ones((2, 2), np.float32))[..., None] * 11 for g in grains]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = ((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2
    vign = np.clip(1 - 0.75 * v, 0.18, 1)[..., None]
    scan = (1 - 0.06 * ((np.arange(H) // 2) % 2)).astype(np.float32)[:, None, None]
    return grains, vign * scan


def flicker_schedule(total, protected):
    """Random 1–2 frame flickers, never on the first second or the twist frames."""
    rng = np.random.default_rng(42)
    n = int(total * FPS)
    kinds = {}
    f = int(1.2 * FPS)
    while f < n:
        f += int(rng.integers(40, 95))
        if any(abs(f / FPS - p) < 0.4 for p in protected):
            continue
        kind = rng.choice(["dark", "bright", "tear"], p=[0.5, 0.2, 0.3])
        for k in range(int(rng.integers(1, 3))):
            kinds[f + k] = kind
    return kinds


def shot_index(tl, t):
    i = 0
    for k, s in enumerate(tl["starts"]):
        if t >= s:
            i = k
    return i


def render_frame(n, tl, stills, scare, grains, vign, flick, chunks):
    t = n / FPS
    i = shot_index(tl, t)
    t0 = tl["starts"][i]
    t1 = tl["starts"][i + 1] if i + 1 < len(tl["starts"]) else tl["total"]
    p = (t - t0) / max(0.1, t1 - t0)
    is_scare = 0 <= t - tl["t_twist"] < 0.2
    src = scare if is_scare else stills[i]
    sw, sh = src.size

    # Ken Burns: alternate push-in / pull-out, slight diagonal pan
    z0, z1 = (1.0, 1.09) if i % 2 == 0 else (1.09, 1.0)
    z = z0 + (z1 - z0) * p
    if is_scare:
        z = 1.0 + 0.25 * ((t - tl["t_twist"]) / 0.2)
    cw, ch = sw / z, sh / z
    panx = (sw - cw) * (0.5 + 0.25 * math.sin(i * 1.7) * (p - 0.5) * 2)
    pany = (sh - ch) * (0.5 + 0.25 * math.cos(i * 1.3) * (p - 0.5) * 2)

    # camera shake: handheld drift + bumps on knocks + violent on scare
    amp = 3.0
    for kt in tl["knocks"] + tl["final_knocks"] + tl["hook_knocks"]:
        if 0 <= t - kt < 0.25:
            amp += 22 * (1 - (t - kt) / 0.25)
    if 0 <= t - tl["t_twist"] < 0.6:
        amp += 40 * (1 - (t - tl["t_twist"]) / 0.6)
    sx = amp * (math.sin(t * 13.1) + 0.6 * math.sin(t * 29.7 + 1)) / 1.6 + \
        2.5 * math.sin(t * 0.9)
    sy = amp * (math.sin(t * 11.3 + 2) + 0.6 * math.sin(t * 31.1)) / 1.6 + \
        2.5 * math.cos(t * 0.7)
    box = (panx + sx, pany + sy, panx + sx + cw, pany + sy + ch)
    frame = src.transform((W, H), Image.EXTENT, box, Image.BILINEAR)

    a = np.asarray(frame, np.float32)
    kind = flick.get(n)
    gain = 1.3 + 0.045 * math.sin(t * 17) * math.sin(t * 2.3)      # lamp flicker
    # heartbeat brightness pulse in the last third
    hb = heartbeat_times(tl)
    for b in hb:
        if 0 <= t - b < 0.18:
            gain *= 1 + 0.10 * (1 - (t - b) / 0.18)
    if kind == "dark":
        gain *= 0.35
    elif kind == "bright":
        gain *= 1.6
    a *= gain
    if is_scare:
        a[..., 0] *= 1.35
        a[..., 1:] *= 0.8
    if kind == "tear":
        y0 = int((n * 7919) % (H - 200))
        a[y0:y0 + 120] = np.roll(a[y0:y0 + 120], 28, axis=1)
    # VHS chroma offset
    a[..., 0] = np.roll(a[..., 0], 3, axis=1)
    a[..., 2] = np.roll(a[..., 2], -3, axis=1)
    a = a * vign + grains[n % len(grains)]
    # final black after the last knock -> clean loop back to the hook
    if t > tl["total"] - 0.12:
        a *= 0.0
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

    # VHS overlay text (top-left, below the Shorts top bar)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(CAP_FONT, 40)
    if int(t * 2) % 2 == 0:
        d.ellipse([70, 268, 98, 296], fill=(230, 30, 30))
    d.text((112, 282), "REC", font=f, fill=(240, 240, 240), anchor="lm")
    clock = 3 * 3600 + int(t)
    d.text((70, 340), f"{clock // 3600:02d}:{clock % 3600 // 60:02d}:{clock % 60:02d} AM",
           font=ImageFont.truetype(CAP_FONT, 34), fill=(225, 225, 225), anchor="lm")

    if not is_scare and t < tl["total"] - 0.12:
        for c in chunks:
            if c["t0"] <= t < c["t1"]:
                draw_caption(img, c, t)
                break
    return img


# ---------------------------------------------------------------------------
# audio
# ---------------------------------------------------------------------------
def heartbeat_times(tl):
    if "_hb" in tl:
        return tl["_hb"]
    times, t = [], 18.0
    end = tl["t_twist"]
    while t < end - 0.1:
        prog = (t - 18.0) / (end - 18.0)
        bpm = 60 + 75 * prog ** 1.4
        times.append(t)
        t += 60 / bpm
    tl["_hb"] = times
    return times


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


def knock(rng):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    body = (np.sin(2 * np.pi * 115 * t) * 0.9 + np.sin(2 * np.pi * 240 * t) * 0.45 +
            np.sin(2 * np.pi * 410 * t) * 0.2) * env(n, 0.002, 0.05)
    click = rng.normal(0, 1, n) * env(n, 0.0005, 0.008) * 0.6
    room = np.convolve(body + click, np.exp(-np.arange(int(0.08 * SR)) / (0.02 * SR)) * 0.02,
                       mode="full")[:n]
    return (body + click + room) * 0.9


def thump(freq, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1 + 0.6 * np.exp(-t / 0.02))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, dur / 3) * amp


def lowpass(x, cutoff):
    a = math.exp(-2 * math.pi * cutoff / SR)
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)


def build_audio(tl):
    rng = np.random.default_rng(7)
    N = int(tl["total"] * SR)
    t = np.arange(N) / SR
    # --- drone: low sines + filtered noise + slow LFO, rising toward the twist
    rise = np.clip(t / tl["t_twist"], 0, 1)
    lfo = 0.7 + 0.3 * np.sin(2 * np.pi * 0.08 * t)
    drone = (np.sin(2 * np.pi * 41.2 * t) + 0.7 * np.sin(2 * np.pi * 55.0 * t + 1) +
             0.35 * np.sin(2 * np.pi * 61.7 * t * (1 + 0.002 * np.sin(2 * np.pi * 0.2 * t))))
    noise = lowpass(lowpass(rng.normal(0, 1, N), 300), 300) * 6
    eerie = np.sin(2 * np.pi * (880 + 6 * np.sin(2 * np.pi * 5 * t)) * t) * 0.05 * rise ** 3
    music = (drone * 0.25 + noise * 0.12) * lfo * (0.6 + 0.6 * rise) + eerie
    # riser into the twist
    r0 = tl["t_twist"] - 2.6
    m = (t > r0) & (t < tl["t_twist"])
    pr = np.clip((t - r0) / 2.6, 0, 1)
    hiss = rng.normal(0, 1, N) * pr ** 3 * m * 0.25
    music += hiss - lowpass(hiss, 1500)
    # after the sting: only a thin, cold tone
    post = t > tl["t_twist"]
    music[post] *= 0.45
    # ducking under the voice
    voice = decode(HERE / "voice_norm.wav")
    v = np.zeros(N, np.float32)
    v[:min(N, len(voice))] = voice[:N]
    ve = np.sqrt(lowpass(v.astype(np.float64) ** 2, 8))
    ve = ve / (ve.max() + 1e-9)
    duck = 1 - 0.65 * np.clip(ve * 6, 0, 1)
    duck = lowpass(duck, 3)
    music *= duck
    music = music / (np.abs(music).max() + 1e-9) * 10 ** (-18 / 20)

    sfx = np.zeros(N)
    # heartbeat (lub-dub) speeding up
    for b in heartbeat_times(tl):
        for off, amp in ((0, 0.55), (0.16, 0.38)):
            s = thump(52, 0.25, amp)
            i0 = int((b + off) * SR)
            sfx[i0:i0 + len(s)] += s[:max(0, N - i0)]
    # knocks
    for kt in tl["knocks"] + tl["final_knocks"]:
        s = knock(rng)
        i0 = int(kt * SR)
        sfx[i0:i0 + len(s)] += s[:max(0, N - i0)]
    # hook: three quieter knocks under the first line (instant audio hook)
    for kt in (0.0, 0.33, 0.66):
        s = knock(rng) * 0.45
        i0 = int(kt * SR)
        sfx[i0:i0 + len(s)] += s
    # sting at the twist: sub boom + dissonant cluster + noise hit
    i0 = int(tl["t_twist"] * SR)
    n = int(2.4 * SR)
    ts = np.arange(n) / SR
    cluster = sum(np.sign(np.sin(2 * np.pi * f * ts)) * 0.12 for f in (233, 247, 330, 466, 698))
    cluster = lowpass(cluster, 2500) * env(n, 0.003, 0.5)
    boom = thump(38, 2.0, 1.2)
    hit = rng.normal(0, 1, n) * env(n, 0.001, 0.12) * 0.5
    sting = np.zeros(n)
    sting[:len(boom)] += boom
    sting += cluster + hit
    sfx[i0:i0 + n] += sting[:max(0, N - i0)]
    sfx = sfx / (np.abs(sfx).max() + 1e-9) * 10 ** (-3 / 20)

    # a little stereo width: the music bed is delayed 12 ms on the right channel
    delay = int(0.012 * SR)
    music_r = np.concatenate([np.zeros(delay), music[:-delay]])
    L = v + music + sfx * 0.85
    R = v + music_r + sfx * 0.85
    out = np.stack([L, R], 1).astype(np.float32)
    raw = HERE / "build" / "mix_raw.wav"
    write_wav(raw, out)
    return raw


def decode(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(pcm, np.float32)


def write_wav(path, arr):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac",
                    str(arr.shape[1]), "-i", "-", "-c:a", "pcm_s16le", str(path)],
                   input=arr.tobytes(), check=True)


def loudnorm(inp, out, target, extra="", linear=True):
    flt = f"loudnorm=I={target}:TP=-1.0:LRA=9"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(inp), "-af",
                        flt + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    flt2 = (f"{flt}:measured_I={js['input_i']}:measured_TP={js['input_tp']}"
            f":measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}"
            f":offset={js['target_offset']}:linear={'true' if linear else 'false'}")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), "-af", flt2 + extra,
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(out)], check=True)


def norm_with_limiter(inp, out, target):
    gain = target - lufs(inp)
    for _ in range(3):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), "-af",
                        f"volume={gain:.2f}dB,alimiter=limit=0.89:level=false:attack=3:release=60",
                        "-ar", str(SR), "-c:a", "pcm_s16le", str(out)], check=True)
        err = target - lufs(out)
        if abs(err) < 0.15:
            break
        gain += err


def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128",
                        "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


# ---------------------------------------------------------------------------
# render
# ---------------------------------------------------------------------------
_G = {}


def _init(tl):
    _G["tl"] = tl
    _G["stills"], _G["scare"] = load_stills()
    _G["grains"], _G["vign"] = precompute()
    _G["flick"] = flicker_schedule(tl["total"], [tl["t_twist"]] + tl["final_knocks"])
    _G["chunks"] = caption_chunks(tl["words"])


def _render_chunk(args):
    k, n0, n1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "21", "-maxrate", "12M",
                          "-bufsize", "24M", "-pix_fmt", "yuv420p",
                          str(path)], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        im = render_frame(n, _G["tl"], _G["stills"], _G["scare"], _G["grains"], _G["vign"],
                          _G["flick"], _G["chunks"])
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    return path


def contact_sheet(video, out, every=3.0):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", str(video)], capture_output=True,
                               text=True).stdout)
    times = [0.0] + [k * every for k in range(1, int(dur / every) + 1)]
    tw, th = 270, 480
    cols = 5
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + 34)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(CAP_FONT, 24)
    for i, t in enumerate(times):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{min(t, dur - 0.05):.2f}", "-i",
                              str(video), "-frames:v", "1", "-f", "image2pipe", "-vcodec",
                              "png", "-"], capture_output=True).stdout
        from io import BytesIO
        im = Image.open(BytesIO(png)).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 34)
        sheet.paste(im, (x, y + 34))
        d.text((x + 8, y + 4), f"{int(t // 60)}:{t % 60:04.1f}", font=f, fill=(255, 220, 80))
    sheet.save(out, quality=88)
    return times


def main():
    (HERE / "build").mkdir(exist_ok=True)
    if not SHOTS.exists() or not (SHOTS / "scare.png").exists():
        import scenes
        scenes.build_all(SHOTS)
    tl = load_timeline()
    print(f"timeline: {tl['total']:.2f}s, twist at {tl['t_twist']:.2f}s")

    # audio
    # speech: gain to -14 LUFS + peak limiter (loudnorm alone is held back by TP)
    norm_with_limiter(HERE / "voice.mp3", HERE / "voice_norm.wav", -14)
    print(f"voice: {lufs(HERE / 'voice_norm.wav'):.1f} LUFS")
    raw = build_audio(tl)
    final_wav = HERE / "build" / "mix.wav"
    loudnorm(raw, final_wav, -14)
    print(f"mix:   {lufs(final_wav):.1f} LUFS")

    # video
    nframes = int(round(tl["total"] * FPS))
    parts = 4
    bounds = [nframes * k // parts for k in range(parts + 1)]
    jobs = [(k, bounds[k], bounds[k + 1], HERE / "build" / f"v{k}.mp4") for k in range(parts)]
    with Pool(parts, initializer=_init, initargs=(tl,)) as pool:
        for pth in pool.imap_unordered(_render_chunk, jobs):
            print("  rendered", pth.name)
    lst = HERE / "build" / "list.txt"
    lst.write_text("".join(f"file '{j[3]}'\n" for j in jobs))
    out = HERE / "final_short.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", final_wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    out], check=True)
    times = contact_sheet(out, HERE / "contact_sheet.jpg")
    print(f"final: {out}  frames={nframes}  sheet={len(times)} thumbs")


if __name__ == "__main__":
    main()
