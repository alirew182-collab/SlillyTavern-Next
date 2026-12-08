#!/usr/bin/env python3
"""Trailer as a YouTube Short (1080x1920, 9:16, ~80 s) built from episode assets: quiet open → death → return + System → fight montage with rising
music and text cards → cut at the peak → hook line → title.  No spoilers past the midpoint.

    [EP=n] python src/trailer.py      → output[/epN]/trailer.mp4   (EP>1: spec from script/epN/trailer_spec.py)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio as A  # noqa: E402
import render as R  # noqa: E402

from epcfg import EP as EPN, EPB, SCRIPT  # noqa: E402

TB = EPB / "trailer"
TB.mkdir(parents=True, exist_ok=True)

EP = json.loads((EPB / "audio" / "timeline.json").read_text())
BY_TEXT = {}
for l in EP["lines"]:
    BY_TEXT.setdefault((l["speaker"], l["text"]), l)


def ep(speaker, text_start):
    for (sp, tx), l in BY_TEXT.items():
        if sp == speaker and tx.startswith(text_start):
            return l
    raise KeyError(text_start)


# (view, dur, cam, fx, voice-line or None, sfx, extras)
def S(v, dur, cam="push", fx=(), voice=None, sfx=(), **kw):
    return {"v": v, "dur": dur, "cam": cam, "fx": list(fx), "voice": voice, "sfx": list(sfx), **kw}


def card(text, dur=1.6, sfx=("impact_big",)):
    return S("black", dur, None, (), None, sfx, card=text)


def spec1():
    return [
        # quiet start
        S("w_hall", 4.2, "push", ["dust", "flicker"], ep("Narrator", "Four hundred and eleven lamps."), ["chime_soft"]),
        S("n_lamp_close", 3.6, "push", ["flicker"], ep("Narrator", "I tended every one of them"), []),
        # death
        S("h_altar", 3.2, "pull", ["rain"], None, ["thunder"]),
        S("h_yanshu", 5.6, "push", ["rain"], ep("YanShu", "You never had a lamp"), []),
        S("h_oldren", 1.8, "push", ["rain", "embers", "glow"], ep("OldRen", "Last Light."), ["riser"]),
        S("h_nova", 1.4, "shake", ["flash", "speed"], None, ["nova"]),
        S("black", 1.0, None, [], None, []),
        # return + System
        S("w_ren_look", 1.6, "push", ["dust"], None, ["heartbeat"], var=0, mark="ret"),
        S("w_ren_window", 5.0, "drift", ["glow"], ep("System", "Good morning, Keeper!"), [],
          win={"kind": "greet", "title": "THE LAMP", "rows": ["Good morning, Keeper!", "Welcome back."]}),
        S("l_lan_door", 2.6, "push", ["dust", "rays"], None, ["lamp_chime"], lamp={"who": "HU LAN", "oil": "41 DAYS"}),
        S("l_cup", 4.6, "push", ["slowmo"], ep("Narrator", "In forty-one days"), []),
        S("l_ren_frozen", 2.4, "push", ["dust"], ep("Ren", "Something like that."), []),
        # montage
        card("HE REMEMBERS EVERY MOVE", 1.5),
        S("x_feng_wings", 1.8, "pull", ["wind", "glow"], ep("Feng", "Iron Crane Descends."), ["wind_burst"]),
        S("x_wickstep", 1.0, "panr", ["speed", "afterimage"], None, ["whoosh"]),
        S("x_trough", 1.2, "shake", ["flash"], None, ["splash", "impact_big"]),
        card("EVERY DEATH", 1.3),
        S("e_undertow", 1.1, "shake", ["speed"], None, ["water_surge"]),
        S("e_fire", 1.4, "shake", ["flash", "embers"], None, ["fire_whoomp"]),
        S("d_lan_dive", 1.8, "push", ["speed", "embers"], ep("Lan", "Red Kite Sword."), ["sword_ring"]),
        S("d_lan_slash", 1.0, "shake", ["flash", "embers"], None, ["impact_big"]),
        card("THE FUTURE IS CHANGING", 1.5),
        S("w3_enter", 4.6, "push", ["drips"], ep("System", "Realm difference: five."), [],
          win={"kind": "boss", "title": "WARNING — ENEMY", "rows": ["WU SHEN · THE FERRYMAN", "Estimated survival: 3%"]}),
        S("w3_jun_slap", 2.0, "shake", ["speed"], ep("Jun", "NINE HEAVENS THUNDER"), ["slap"]),
        S("w3_lastcross", 1.2, "shake", ["flash", "speed"], None, ["impact_big"]),
        S("w3_kindle", 1.4, "pull", ["embers", "glow"], ep("Ren", "Kindle."), ["fire_roar"]),
        S("w3_arm", 1.1, "push", ["embers", "glow"], None, []),
        S("w3_strike", 0.9, "shake", ["speed", "glow", "flash"], ep("Ren", "Three."), ["impact_big"]),
        # cut at the peak
        S("black", 1.3, None, [], None, []),
        S("c_flame", 4.0, "push", ["glow"], ep("System", "Your flame is very important to us"), []),
        S("title", 6.0, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]

SPEC = None
if EPN == 1:
    SPEC = spec1()
else:  # episode-specific trailer lives next to the episode script
    import importlib.util
    _sp = importlib.util.spec_from_file_location("trailer_spec", SCRIPT / "trailer_spec.py")
    _m = importlib.util.module_from_spec(_sp)
    _sp.loader.exec_module(_m)
    SPEC = _m.spec(S, card, ep)


def build():
    t = 0.0
    lines = []
    for i, s in enumerate(SPEC):
        v = s["voice"]
        if v:
            dur = max(s["dur"], v["dur"] + 0.35)
        else:
            dur = s["dur"]
        ln = {"id": f"T{i:03d}", "scene": f"t{i:02d}", "speaker": v["speaker"] if v else "none",
              "text": v["text"] if v else "", "emotion": "", "sfx": s["sfx"], "v": s["v"], "cam": s["cam"],
              "fx": s["fx"], "start": round(t + (0.15 if v else 0), 3), "dur": round(v["dur"] if v else dur, 3),
              "chime_at": None, "vid": v["id"] if v else None, "slot": round(dur, 3)}
        ln["end"] = round(ln["start"] + ln["dur"], 3)
        for k in ("win", "lamp", "card", "mark", "overlay"):
            if k in s:
                ln[k] = s[k]
        if s.get("win"):
            ln["chime_at"] = t + 0.05
        lines.append(ln)
        t += dur
    return {"lines": lines, "total": round(t, 3)}


def segments(tl):
    segs = []
    t = 0.0
    for ln in tl["lines"]:
        segs.append({"v": ln["v"], "scene": ln["scene"], "lines": [ln], "cam": ln["cam"], "t0": t,
                     "t1": t + ln["slot"], "pfx": [f for f in ln["fx"] if f in R.PARTICLES], "var": 0})
        t += ln["slot"]
    return segs


# ───────── YouTube Shorts layout (1080x1920): blurred fill, 8:9 crop of the frame, series header, big subs ─────────
VW, VH = 1080, 1920
MAIN_Y, MAIN_H = 300, 1215          # 960x1080 centre crop of the 16:9 frame scaled ×1.125
SUB_CY = 1395                        # subtitle centre (inside the picture, above the Shorts caption area)


def _txt(text, f, fill, stroke=6, glow=False):
    from PIL import Image, ImageDraw
    d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    tw = int(d0.textlength(text, font=f)) + 2 * stroke + 40
    im = Image.new("RGBA", (tw, int(f.size * 1.45) + 2 * stroke))
    ImageDraw.Draw(im).text((20 + stroke, stroke), text, font=f, fill=fill, stroke_width=stroke,
                            stroke_fill=(8, 6, 10, 255))
    return np.asarray(R.add_glow_img(im, 12, 1.5) if glow else im)


def _fit(text, name, size, maxw, weight=None):
    from PIL import Image, ImageDraw
    d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    while size > 30 and d0.textlength(text, font=R.font(name, size, weight)) > maxw:
        size -= 4
    return R.font(name, size, weight)


_HEAD = {}


def header():
    if "h" not in _HEAD:
        t1 = _txt("THE LAMP KEEPER RETURNS", _fit("THE LAMP KEEPER RETURNS", "title", 64, 1000), (255, 214, 140, 255),
                  4, True)
        s2 = f"EPISODE {EPN}  ·  {R.TITLE.upper()}"
        t2 = _txt(s2, _fit(s2, "serif", 46, 980, "Bold"), (240, 232, 220, 255), 4)
        _HEAD["h"] = (t1, t2)
    return _HEAD["h"]


def vsub(text, speaker):
    from PIL import Image, ImageDraw
    f = R.font("sans", 58, "Bold")
    d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    lines = R.wrap(text, f, 940, d0)
    lh = 74
    im = Image.new("RGBA", (1060, lh * len(lines) + 30))
    d = ImageDraw.Draw(im)
    col = R.SUB_COLOR.get(speaker, (240, 240, 240))
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((530 - tw / 2, 10 + i * lh), ln, font=f, fill=(*col, 255), stroke_width=6, stroke_fill=(8, 8, 12, 255))
    return np.asarray(im)


def vertical(img, head=True):
    """16:9 float frame → 9:16 Shorts canvas."""
    import cv2
    small = cv2.resize(img, (192, 108), interpolation=cv2.INTER_AREA)[:, 66:127]
    small = cv2.GaussianBlur(small, (0, 0), 2.5)
    can = cv2.resize(small, (VW, VH), interpolation=cv2.INTER_LINEAR) * 0.42
    main = cv2.resize(img[:, 480:1440], (VW, MAIN_H), interpolation=cv2.INTER_CUBIC)
    feather = np.ones((MAIN_H, 1, 1), np.float32)
    ramp = np.linspace(0, 1, 60, dtype=np.float32)[:, None, None]
    feather[:60] = ramp
    feather[-60:] = ramp[::-1]
    can[MAIN_Y:MAIN_Y + MAIN_H] = can[MAIN_Y:MAIN_Y + MAIN_H] * (1 - feather) + main * feather
    if head:
        t1, t2 = header()
        R.rgba_over(can, t1, (VW - t1.shape[1]) // 2, 70)
        R.rgba_over(can, t2, (VW - t2.shape[1]) // 2, 175)
    return can


def draw_card(img, text, age):
    import cv2
    f = _fit(text, "title", 104, 980)
    words = text.split()
    if R.font("title", 104).size - f.size > 30 and len(words) > 2:   # too small on one line → two lines
        h = len(words) // 2
        parts = [" ".join(words[:h]), " ".join(words[h:])]
    else:
        parts = [text]
    y = VH // 2 - 140 * len(parts) // 2 - 60
    for ptxt in parts:
        arr = _txt(ptxt, _fit(ptxt, "title", 104, 980), (255, 214, 140, 255), 5, True)
        s = 1.15 - 0.15 * R.ease_out(age / 0.3)
        arr = cv2.resize(arr, (int(arr.shape[1] * s), int(arr.shape[0] * s)))
        R.rgba_over(img, arr, (VW - arr.shape[1]) // 2, y, min(1, age / 0.08))
        y += 150


def _lamp(img, lamp, age, remain, t):
    import math
    im = R.lamp_img(lamp["who"], lamp["oil"], lamp.get("darkcore", False))
    a = min(1.0, age / 0.3) * R.ease(remain / 0.3)
    R.rgba_over(img, im, (VW - im.shape[1]) // 2 + 40, MAIN_Y + 40 + int(math.sin(t * 2.2) * 6), a)


def frames(tl, f0=0):
    segs = segments(tl)
    subs = [{"start": l["start"], "end": l["end"], "text": l["text"], "speaker": l["speaker"]}
            for l in tl["lines"] if l["text"]]
    n = int(tl["total"] * R.FPS)
    for fi in range(f0, n):
        t = fi / R.FPS
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        ln = seg["lines"][0]
        is_title = R.VIEWS.get(seg["v"], {}).get("prog") == "title"
        if is_title:   # vertical title card: flame plate behind, our own two-line title (the 16:9 one would be cut)
            fl = next((k for k in ("cf_flame", "c_flame", "r4_rule") if k in R.VIEWS), None)
            bare = dict(seg, v=fl, lines=[{k: v for k, v in l.items() if k not in ("win", "lamp")}
                                          for l in seg["lines"]])
            base = R.render_frame(bare, t, []) * 0.55 if fl else np.zeros((R.H, R.W, 3), np.float32)
        elif EPN >= 6:   # rig animation (src/rig/scene.py)
            from rig import scene as SC
            l0 = {k: v for k, v in ln.items() if k not in ("win", "lamp", "overlay")}
            if ln.get("vid"):
                l0["id"] = ln["vid"]
            sg = dict(seg, line=l0, olines=[], idx=segs.index(seg))
            base = SC.render_frame(sg, t, [], tl["total"])
        else:
            bare = dict(seg, lines=[{k: v for k, v in l.items() if k not in ("win", "lamp")} for l in seg["lines"]])
            base = R.render_frame(bare, t, [])
        img = vertical(np.clip(base, 0, 1), head=not is_title)
        a0 = ln["chime_at"] if ln.get("chime_at") is not None else ln["start"]
        if ln.get("win"):
            a1 = max(ln["end"] + 0.45, a0 + 2.4)
            if a0 <= t < a1:
                ow, oh = R.W, R.H
                R.W, R.H = VW, VH
                try:
                    R.draw_window(img, ln["win"], t - a0, a1 - t, t)
                finally:
                    R.W, R.H = ow, oh
        if ln.get("lamp"):
            a1 = max(ln["end"] + 0.3, a0 + 2.6)
            if a0 <= t < a1:
                _lamp(img, ln["lamp"], t - a0, a1 - t, t)
        for s in subs:
            if s["start"] <= t < s["end"] + 0.08:
                im = vsub(s["text"], s["speaker"])
                R.rgba_over(img, im, (VW - im.shape[1]) // 2, SUB_CY - im.shape[0] // 2)
                break
        if is_title:
            import cv2
            age = t - seg["t0"]
            k = R.ease_out(age / 0.9)
            y = 640
            for i, part in enumerate(("THE LAMP KEEPER", "RETURNS")):
                arr = _txt(part, _fit(part, "title", 120, 1000), (255, 214, 140, 255), 6, True)
                sc = 1.12 - 0.12 * k
                arr = cv2.resize(arr, (int(arr.shape[1] * sc), int(arr.shape[0] * sc)))
                R.rgba_over(img, arr, (VW - arr.shape[1]) // 2, y, min(1, age / 0.6))
                y += 170
            s3 = f"EPISODE {EPN}  ·  {R.TITLE.upper()}"
            im3 = _txt(s3, _fit(s3, "serif", 54, 980, "Bold"), (240, 232, 220, 255), 4)
            R.rgba_over(img, im3, (VW - im3.shape[1]) // 2, y + 30, min(1, max(0, age - 0.6) / 0.5))
        if is_title and t - seg["t0"] > 2.0:
            s2 = f"EPISODE {EPN} — NOW ON THE CHANNEL"
            im = _txt(s2, _fit(s2, "serif", 50, 980, "Bold"), (240, 230, 215, 255), 4)
            R.rgba_over(img, im, (VW - im.shape[1]) // 2, 1560, min(1, (t - seg["t0"] - 2.0) / 0.5))
        if ln.get("card"):
            draw_card(img, ln["card"], t - seg["t0"])
        yield np.clip(img, 0, 1)


def encode_vertical(path, it, nframes):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(R.FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-tune", "animation", "-pix_fmt",
           "yuv420p", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in it:
        p.stdin.write((f * 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()


def mix(tl):
    total = tl["total"]
    n = int((total + 1) * A.SR)
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    for ln in tl["lines"]:
        if ln["vid"]:
            A.put(voice, A.read_wav(A.VOX / f"{ln['vid']}.wav"), ln["start"])
        if ln.get("chime_at") is not None:
            A.put(fx, A.sfx_chime(0.5), ln["chime_at"], 0.8)
        for s in ln["sfx"]:
            x = A.sfx(s)
            if x is not None:
                A.put(fx, x, max(0, ln["start"] - A.SFX_BEFORE.get(s, 0) - 0.05), A.SFX_GAIN.get(s, 0.85))
    # music: hook pad → battle build → silence at the peak → endcard sting
    starts = {}
    t = 0.0
    for ln in tl["lines"]:
        starts.setdefault(ln["v"], t)
        ln["_t"] = t
        t += ln["slot"]
    t_ret = next(l["_t"] for l in tl["lines"] if l.get("mark") == "ret")
    t_mont = next(l["_t"] for l in tl["lines"] if l.get("card"))
    t_cut = [l["_t"] for l in tl["lines"] if l["v"] == "black"][-2]
    t_title = next(l["_t"] for l in tl["lines"] if l["v"] == "title")
    mus = np.zeros(n, np.float32)
    A.put(mus, A.music_for("hook", t_ret + 1), 0)
    A.put(mus, A.music_for("system", t_mont - t_ret + 1) * 0.8, t_ret)
    b = A.music_for("battle_final", t_cut - t_mont + 0.2)
    b *= np.linspace(0.55, 1.25, len(b)).astype(np.float32)
    A.put(mus, b, t_mont)
    A.put(mus, A.music_for("cliff", t_title - t_cut) * 0.7, t_cut + 1.2)
    A.put(mus, A.music_for("endcard", total - t_title + 0.5), t_title)
    g = np.ones(n, np.float32)
    g[int(t_cut * A.SR):int((t_cut + 1.2) * A.SR)] = 0.0
    hop = int(0.02 * A.SR)
    venv = np.sqrt(A.movavg(voice ** 2, hop))
    duck = 1 - 0.55 * np.clip(venv / 0.08, 0, 1)
    duck = A.movavg(duck, int(0.2 * A.SR))
    mus = mus * duck * g
    st = voice + fx * 0.75 + mus * 0.7
    st = np.stack([st, st], 1)
    A.write_wav(TB / "mix_raw.wav", st)
    A.master(TB / "mix_raw.wav", TB / "mix_master.wav")


def main():
    tl = build()
    (TB / "timeline.json").write_text(json.dumps(tl, indent=1))
    print(f"trailer {tl['total']:.1f}s")
    if "--still" not in sys.argv:
        mix(tl)
    if "--still" in sys.argv:          # quick layout check: python src/trailer.py --still 12.5
        t = float(sys.argv[-1])
        from PIL import Image
        for img in frames(tl, int(t * R.FPS)):
            Image.fromarray((img * 255).astype(np.uint8)).save(TB / "still.png")
            return
    encode_vertical(TB / "video.mp4", frames(tl), int(tl["total"] * R.FPS))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(TB / "video.mp4"), "-i", str(TB / "mix_master.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    str(R.OUT / "trailer_shorts.mp4")], check=True)
    print("TRAILER_DONE")


if __name__ == "__main__":
    main()
