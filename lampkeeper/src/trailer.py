#!/usr/bin/env python3
"""Trailer (~80 s) built from episode assets: quiet open → death → return + System → fight montage with rising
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


SPEC = [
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

if EPN > 1:  # episode-specific trailer lives next to the episode script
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


def draw_card(img, text, age):
    from PIL import Image, ImageDraw
    f = R.font("title", 96)
    im = Image.new("RGBA", (1900, 260))
    d = ImageDraw.Draw(im)
    tw = d.textlength(text, font=f)
    d.text((950 - tw / 2, 60), text, font=f, fill=(255, 214, 140, 255))
    arr = np.asarray(R.add_glow_img(im, 14, 2))
    s = 1.15 - 0.15 * R.ease_out(age / 0.3)
    import cv2
    arr = cv2.resize(arr, (int(arr.shape[1] * s), int(arr.shape[0] * s)))
    R.rgba_over(img, arr, (R.W - arr.shape[1]) // 2, (R.H - arr.shape[0]) // 2, min(1, age / 0.08))


def frames(tl):
    segs = segments(tl)
    subs = [{"start": l["start"], "end": l["end"], "text": l["text"], "speaker": l["speaker"]}
            for l in tl["lines"] if l["text"]]
    n = int(tl["total"] * R.FPS)
    for fi in range(n):
        t = fi / R.FPS
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        ln = seg["lines"][0]
        if R.VIEWS.get(seg["v"], {}).get("prog") == "title":
            img = R.prog_frame(R.VIEWS["title"], t - seg["t0"], seg["t1"] - seg["t0"], t)
            img = R.finish(img, t)
            from PIL import Image, ImageDraw
            if t - seg["t0"] > 2.0:
                im = Image.new("RGBA", (R.W, 120))
                d = ImageDraw.Draw(im)
                f = R.font("serif", 44, "Bold")
                s = f"EPISODE {EPN} — NOW ON THE CHANNEL"
                tw = d.textlength(s, font=f)
                d.text((R.W / 2 - tw / 2, 20), s, font=f, fill=(240, 230, 215, 255))
                R.rgba_over(img, np.asarray(im), 0, 900, min(1, (t - seg["t0"] - 2.0) / 0.5))
        else:
            img = R.render_frame(seg, t, subs)
        if ln.get("card"):
            draw_card(img, ln["card"], t - seg["t0"])
        yield np.clip(img, 0, 1)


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
    mix(tl)
    R.encode_segment(TB / "video.mp4", frames(tl), int(tl["total"] * R.FPS))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(TB / "video.mp4"), "-i", str(TB / "mix_master.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    str(R.OUT / "trailer.mp4")], check=True)
    print("TRAILER_DONE")


if __name__ == "__main__":
    main()
