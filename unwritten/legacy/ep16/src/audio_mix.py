"""Voices -> timeline -> SFX + ambience + music -> ducked, mastered mix.

    python src/audio_mix.py          # builds build/audio/timeline.json + mix_master.wav
"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voices as V  # noqa: E402
from common import AUDIO, SR, load_script, read_wav, write_wav  # noqa: E402

V.CAST["System"] = ("af_sky", 0.95, "en-us")
VOX = AUDIO / "vox"
VOX.mkdir(parents=True, exist_ok=True)
RNG = np.random.default_rng(11)

GAP_SAME, GAP_CHANGE, GAP_DRAMA = 0.25, 0.40, 1.0
SCENE_GAP = 1.1
ENDSCREEN = 20.0
DRAMATIC = {"dread", "threat", "shaken", "quiet"}


# ---------------------------------------------------------------------------
# 1. voices
# ---------------------------------------------------------------------------
def synth_lines(lines, force=False):
    meta = {}
    mf = AUDIO / "vox_meta.json"
    if mf.exists() and not force:
        meta = json.loads(mf.read_text())
    import hashlib
    import shutil
    cache = AUDIO / "vox_cache"
    cache.mkdir(exist_ok=True)
    for ln in lines:
        lid = ln["id"]
        out = VOX / f"{lid}.wav"
        if ln["speaker"] == "none":                      # silent beat (e.g. series logo)
            write_wav(out, np.zeros(int(ln.get("dur", 1.0) * SR), np.float32))
            meta[lid] = {"text": "", "dur": ln.get("dur", 1.0), "wps": 0, "src": "silent", "retries": 0}
            continue
        key = hashlib.md5(f"{ln['speaker']}|{ln['emotion']}|{ln['text']}|{ln['scene']}".encode()).hexdigest()[:16]
        cached = cache / f"{key}.wav"
        if cached.exists() and key in meta.get("_by_key", {}):
            shutil.copyfile(cached, out)
            meta[lid] = dict(meta["_by_key"][key])
            continue
        if out.exists() and lid in meta and meta[lid]["text"] == ln["text"] and "_by_key" not in meta:
            shutil.copyfile(out, cached)
            meta.setdefault("_by_key", {})[key] = meta[lid]
            continue
        words = len(re.findall(r"[A-Za-z0-9']+", ln["text"]))
        speed_fix = 1.0
        for attempt in range(3):
            if speed_fix != 1.0:
                sp = V.CAST[ln["speaker"]]
                V.CAST[ln["speaker"]] = (sp[0], sp[1] * speed_fix, sp[2])
            raw, src = V.synth_raw(lid, ln["speaker"], ln["text"], ln["emotion"])
            if speed_fix != 1.0:
                V.CAST[ln["speaker"]] = sp
            dur = len(raw) / SR
            wps = words / max(dur, 0.1)
            bad = (not np.isfinite(raw).all()) or dur < 0.25 or np.abs(raw).max() < 0.02
            if src == "override" or (not bad and wps <= 3.9):
                break
            speed_fix *= 0.9    # too fast -> regenerate slower
        y = V.process(raw, ln["speaker"])
        if ln["emotion"] == "glitch" and ln["scene"] in ("s01_hook", "s06_archive", "s07_named"):
            y = V.stutter(y, slices=5 if "Author" in ln["text"] else 3)
        write_wav(out, y)
        meta[lid] = {"text": ln["text"], "dur": len(y) / SR, "wps": round(wps, 2),
                     "src": src, "retries": attempt}
        shutil.copyfile(out, cached)
        meta.setdefault("_by_key", {})[key] = meta[lid]
        print(f"  {lid} {ln['speaker']:<9} {len(y)/SR:5.2f}s {wps:4.1f} w/s {src}")
    mf.write_text(json.dumps(meta, indent=1))
    return meta


# ---------------------------------------------------------------------------
# 2. timeline
# ---------------------------------------------------------------------------
def build_timeline(data, meta):
    lines = data["lines"]
    scenes = {s["scene"]: dict(s) for s in data["scenes"]}
    t = 0.6
    out, prev = [], None
    for ln in lines:
        if prev and prev["scene"] != ln["scene"]:
            scenes[prev["scene"]]["end"] = t + 0.2
            t += SCENE_GAP + (1.2 if prev["scene"] == "s01_hook" else 0)
        if ln["scene"] not in [s for s in scenes if "start" in scenes[s]]:
            scenes[ln["scene"]]["start"] = t - (0.5 if prev else 0.6)
        if prev and prev["scene"] == ln["scene"]:
            if "silence" in ln["sfx"] or ln["emotion"] in DRAMATIC and prev["speaker"] != ln["speaker"]:
                t += GAP_DRAMA
            elif "silence" in ln["sfx"]:
                t += GAP_DRAMA
            else:
                t += GAP_SAME if prev["speaker"] == ln["speaker"] else GAP_CHANGE
        chime_at = None
        if ln["speaker"] == "System":
            chime_at = t
            t += 0.34
        d = meta[ln["id"]]["dur"]
        out.append({**ln, "start": round(t, 3), "end": round(t + d, 3), "dur": round(d, 3),
                    "chime_at": chime_at})
        t += d
        prev = ln
    scenes[prev["scene"]]["end"] = t + 1.0
    end_story = t + 1.0
    total = end_story + ENDSCREEN
    return {"lines": out, "scenes": [scenes[s["scene"]] for s in data["scenes"]],
            "story_end": round(end_story, 3), "endscreen": [round(end_story, 3), round(total, 3)],
            "total": round(total, 3)}


# ---------------------------------------------------------------------------
# 3. SFX (synthesized)
# ---------------------------------------------------------------------------
def _sos(kind, f, order=4):
    return butter(order, f, btype=kind, fs=SR, output="sos")


def lp(x, f):
    return sosfilt(_sos("low", f), x).astype(np.float32)


def hp(x, f):
    return sosfilt(_sos("high", f), x).astype(np.float32)


def bpf(x, lo, hi):
    return sosfilt(_sos("band", [lo, hi]), x).astype(np.float32)


def env(n, a, d, sustain=0.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * (sustain + (1 - sustain) * np.exp(-t / max(d, 1e-4)))
    return e.astype(np.float32)


def noise(n):
    return RNG.normal(0, 1, n).astype(np.float32)


def sine_sweep(f0, f1, dur, curve=1.0):
    n = int(dur * SR)
    tt = np.linspace(0, 1, n) ** curve
    f = f0 + (f1 - f0) * tt
    return np.sin(2 * np.pi * np.cumsum(f) / SR).astype(np.float32)


def norm(x, peak=0.9):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def sfx_whoosh(dur=0.6):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    x = noise(n)
    e = np.sin(np.pi * t) ** 2
    lo = bpf(x, 300, 1200) * (1 - t) + bpf(x, 1200, 5000) * t
    return norm(lo * e, 0.7)


def sfx_sub_drop(dur=1.6):
    x = sine_sweep(90, 32, dur, 0.5) * env(int(dur * SR), 0.005, dur / 2.5)
    return norm(x + 0.15 * lp(noise(len(x)), 200) * env(len(x), 0.001, 0.08), 1.0)


def sfx_impact(big=False):
    d = 2.2 if big else 1.2
    n = int(d * SR)
    body = sine_sweep(120, 38, d, 0.35) * env(n, 0.002, d / 3)
    crack = hp(noise(n), 1500) * env(n, 0.0005, 0.04) * (0.8 if big else 0.5)
    rev = lp(noise(n), 900) * env(n, 0.01, d / 2.5) * 0.25
    x = body + crack + rev
    if big:   # metallic braam layer
        tt = np.arange(n) / SR
        br = sum(np.sign(np.sin(2 * np.pi * f * tt)) for f in (55, 55.4, 82.4, 110.3))
        x = x + lp(br, 700) * env(n, 0.01, 1.0) * 0.35
    return norm(x, 1.0)


def sfx_impact_soft():
    n = int(0.5 * SR)
    return norm(sine_sweep(160, 60, 0.5, 0.4) * env(n, 0.002, 0.09) +
                lp(noise(n), 2000) * env(n, 0.001, 0.02) * 0.4, 0.6)


def sfx_chime():
    return V.system_chime(0.6)


def sfx_page_turn():
    n = int(0.7 * SR)
    t = np.linspace(0, 1, n)
    x = bpf(noise(n), 1500, 7000) * (np.sin(np.pi * t) ** 3) * (0.6 + 0.4 * np.sin(40 * t))
    return norm(x + sfx_whoosh(0.7)[:n] * 0.4, 0.6)


def sfx_fire_crackle(dur=2.0):
    n = int(dur * SR)
    base = lp(noise(n), 900) * 0.3
    pops = np.zeros(n, np.float32)
    for _ in range(int(dur * 22)):
        i = RNG.integers(0, n - 2000)
        k = RNG.integers(80, 600)
        pops[i:i + k] += hp(noise(k), 2000) * env(k, 0.0002, 0.004) * RNG.uniform(0.3, 1)
    return norm(base + pops, 0.6)


def sfx_heartbeat(bpm=70, beats=3):
    per = 60 / bpm
    n = int(per * beats * SR)
    x = np.zeros(n, np.float32)
    for b in range(beats):
        for off, a in ((0, 1.0), (0.17, 0.7)):
            i = int((b * per + off) * SR)
            k = int(0.22 * SR)
            if i + k < n:
                x[i:i + k] += sine_sweep(70, 40, 0.22, 0.5) * env(k, 0.004, 0.06) * a
    return norm(x, 0.9)


def sfx_footsteps(count=4, rate=0.55, heavy=False):
    n = int((count * rate + 0.3) * SR)
    x = np.zeros(n, np.float32)
    for i in range(count):
        s = int(i * rate * SR)
        k = int(0.12 * SR)
        st = lp(noise(k), 900 if heavy else 1800) * env(k, 0.001, 0.025) + \
            sine_sweep(110 if heavy else 160, 60, 0.12) * env(k, 0.001, 0.03) * 0.6
        x[s:s + k] += st * (1 if i % 2 else 0.8)
    return norm(x, 0.55)


def sfx_crash():
    n = int(2.0 * SR)
    shards = np.zeros(n, np.float32)
    for _ in range(60):
        i = int(RNG.uniform(0, 1.2) * SR)
        k = int(RNG.uniform(0.02, 0.12) * SR)
        f = RNG.uniform(2500, 7000)
        tt = np.arange(k) / SR
        shards[i:i + k] += np.sin(2 * np.pi * f * tt) * env(k, 0.0005, 0.03) * RNG.uniform(.2, .6)
    imp = np.zeros(n, np.float32)
    im = sfx_impact(False)[:n]
    imp[:len(im)] = im
    return norm(imp * 0.9 + shards + hp(noise(n), 3000) * env(n, 0.001, 0.3) * .3)


def sfx_comedic():
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for k, f in enumerate((392, 370, 349)):          # descending "womp" plucks
        i = int(k * 0.12 * SR)
        m = n - i
        x[i:] += np.sin(2 * np.pi * f * t[:m]) * env(m, 0.002, 0.08)
    return norm(x, 0.45)


def sfx_riser(dur=3.5):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    nz = noise(n)
    x = bpf(nz, 400, 6000) * t ** 2.2
    tone = sine_sweep(110, 880, dur, 2.0) * t ** 2 * 0.35
    return norm(x + tone, 0.8)


def sfx_magic(flare=False):
    d = 1.4 if flare else 2.5
    n = int(d * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((220, 0), (330.5, 1), (441, 2), (662, 3)))
    x = x * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t)) * env(n, 0.3 if not flare else 0.01, d)
    if flare:
        x = x + sfx_whoosh(d)[:n] * 0.8
    return norm(x, 0.5)


def sfx_glitch(dur=0.5):
    n = int(dur * SR)
    x = np.zeros(n, np.float32)
    i = 0
    while i < n:
        k = int(RNG.uniform(0.01, 0.05) * SR)
        kind = RNG.integers(0, 3)
        seg = (np.sign(np.sin(2 * np.pi * RNG.uniform(200, 2000) * np.arange(k) / SR)) if kind == 0
               else hp(noise(k), 2000) if kind == 1 else np.zeros(k))
        x[i:i + k] = seg[:n - i] * RNG.uniform(.3, .8)
        i += k
    return norm(x, 0.5)


def sfx_ui_tick(down=False, count=6):
    n = int(count * 0.07 * SR + 0.1 * SR)
    x = np.zeros(n, np.float32)
    for i in range(count):
        s = int(i * 0.07 * SR)
        k = int(0.03 * SR)
        f = (1800 - i * 120) if down else (1200 + i * 120)
        x[s:s + k] += np.sin(2 * np.pi * f * np.arange(k) / SR) * env(k, 0.0005, 0.01)
    return norm(x, 0.35)


def sfx_hum():
    """Tobias humming a slow northern lullaby (formant-ish hummed tone)."""
    melody = [(293.7, .5), (349.2, .5), (440, .7), (392, .4), (349.2, .5), (293.7, .9)]
    out = []
    for f, d in melody:
        n = int(d * SR)
        t = np.arange(n) / SR
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5 * t)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        tone = sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 8))
        out.append(lp(tone, 900) * env(n, 0.05, 2, 0.8) * np.linspace(1, 0.7, n))
    return norm(np.concatenate(out), 0.35)


def sfx_blade(kind):
    d = {"draw": 1.0, "swing": 0.5, "ring": 2.0, "lower": 0.9}[kind]
    n = int(d * SR)
    t = np.arange(n) / SR
    if kind == "swing":
        return norm(sfx_whoosh(d) * 1.0, 0.8)
    ring = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((2630, 1), (3950, .5), (5270, .3)))
    scrape = hp(noise(n), 3000) * (env(n, 0.05, 0.4) if kind == "draw" else env(n, 0.001, .03))
    return norm(ring * env(n, 0.002, 0.6 if kind == "ring" else 0.2) * 0.5 + scrape * 0.6, 0.6)


def sfx_simple(name):
    n1 = int(0.4 * SR)
    if name == "keyboard":
        x = np.zeros(int(1.2 * SR), np.float32)
        for i in range(9):
            s = int((i * 0.11 + RNG.uniform(0, .04)) * SR)
            k = int(0.02 * SR)
            x[s:s + k] += hp(noise(k), 2500) * env(k, 0.0002, 0.006)
        return norm(x, 0.35)
    if name == "bell_distant":
        n = int(3 * SR)
        t = np.arange(n) / SR
        return norm(sum(np.sin(2 * np.pi * f * t) * a for f, a in ((440, 1), (1100, .4), (1660, .2)))
                    * env(n, 0.003, 1.2), 0.25)
    if name == "cutlery":
        x = np.zeros(int(0.8 * SR), np.float32)
        for i in range(4):
            s = int(i * 0.17 * SR)
            k = int(0.15 * SR)
            x[s:s + k] += np.sin(2 * np.pi * RNG.uniform(3000, 4500) * np.arange(k) / SR) * env(k, 0.0005, 0.02)
        return norm(x, 0.35)
    if name == "glass":
        return norm(sfx_crash()[int(0.15 * SR):], 0.6)
    if name == "door_slam":
        im = sfx_impact_soft()
        return norm(im + lp(noise(len(im)), 400) * env(len(im), 0.001, 0.05) * 0.5, 0.8)
    if name == "clock":
        x = np.zeros(int(3 * SR), np.float32)
        for i in range(6):
            s0 = int(i * 0.5 * SR)
            k = int(0.03 * SR)
            x[s0:s0 + k] += hp(noise(k), 2500) * env(k, 0.0002, 0.006) * (1 if i % 2 else 0.7)
        return norm(x, 0.35)
    if name == "door_creak":
        n = int(1.2 * SR)
        tt = np.arange(n) / SR
        f = 180 + 120 * np.sin(2 * np.pi * 0.7 * tt) + 40 * np.sin(2 * np.pi * 13 * tt)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * tt))
        return norm(bpf(x.astype(np.float32), 300, 2500) * np.sin(np.pi * tt / 1.2), 0.3)
    if name == "censor_beep":
        n = int(0.5 * SR)
        return norm(np.sin(2 * np.pi * 1000 * np.arange(n) / SR) * env(n, 0.005, 10, 1), 0.4)
    if name in ("quill", "paper_rustle"):
        n = int(1.0 * SR)
        return norm(bpf(noise(n), 2000, 8000) * (0.5 + 0.5 * np.sin(np.linspace(0, 30, n))) *
                    env(n, 0.05, 0.5), 0.3)
    if name == "wind":
        n = int(4 * SR)
        return norm(bpf(noise(n), 200, 900) * (0.6 + 0.4 * np.sin(np.linspace(0, 6, n))) *
                    np.sin(np.linspace(0, np.pi, n)), 0.35)
    if name == "birds":
        x = np.zeros(int(3 * SR), np.float32)
        for i in range(6):
            s = int(RNG.uniform(0, 2.5) * SR)
            k = int(0.12 * SR)
            x[s:s + k] += sine_sweep(RNG.uniform(3000, 4000), RNG.uniform(4500, 6000), 0.12) * env(k, .005, .04)
        return norm(x, 0.25)
    if name == "raven":
        n = int(0.6 * SR)
        tt = np.arange(n) / SR
        caw = np.sign(np.sin(2 * np.pi * (600 + 200 * np.sin(2 * np.pi * 3 * tt)) * tt))
        return norm(bpf(caw, 500, 2500) * env(n, 0.02, 0.2), 0.4)
    if name == "wolf_howl":
        n = int(2.6 * SR)
        tt = np.arange(n) / SR
        f = 380 + 260 * np.sin(np.pi * tt / 2.6) ** 0.6 - 60 * (tt / 2.6)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return norm(x * env(n, 0.25, 0.9) * (0.85 + 0.15 * np.sin(2 * np.pi * 5 * tt)), 0.3)
    if name == "war_horn":
        n = int(3.0 * SR)
        tt = np.arange(n) / SR
        x = sum(np.sign(np.sin(2 * np.pi * f * tt)) * a for f, a in ((110, 1), (110.6, .7), (165, .35)))
        return norm(lp(x.astype(np.float32), 900) * env(n, 0.3, 1.0), 0.5)
    if name == "cards":       # riffle shuffle + a snap
        n = int(1.1 * SR)
        x = np.zeros(n, np.float32)
        for i in range(34):
            s0 = int((0.05 + i * 0.022 + RNG.uniform(0, .006)) * SR)
            k = int(0.012 * SR)
            x[s0:s0 + k] += bpf(noise(k), 1800, 7000) * env(k, 0.0003, 0.004)
        k = int(0.05 * SR)
        s0 = int(0.95 * SR)
        x[s0:s0 + k] += bpf(noise(k), 600, 4000) * env(k, 0.0005, 0.01) * 2
        return norm(x, 0.4)
    if name == "dice":
        x = np.zeros(int(0.9 * SR), np.float32)
        for i in range(7):
            s0 = int((i * 0.09 + i * i * 0.008) * SR)
            k = int(0.03 * SR)
            x[s0:s0 + k] += bpf(noise(k), 900, 5000) * env(k, 0.0003, 0.008) * (1 - i * 0.1)
        return norm(x, 0.4)
    if name == "chips":
        x = np.zeros(int(0.7 * SR), np.float32)
        for i in range(6):
            s0 = int((i * 0.07 + RNG.uniform(0, .02)) * SR)
            k = int(0.08 * SR)
            x[s0:s0 + k] += np.sin(2 * np.pi * RNG.uniform(2200, 3200) * np.arange(k) / SR) * env(k, 0.0005, 0.012)
        return norm(x, 0.35)
    if name == "bell_win":
        n = int(1.6 * SR)
        t = np.arange(n) / SR
        return norm(sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1320, 1), (1980, .5), (2640, .25)))
                    * env(n, 0.002, 0.4), 0.3)
    if name == "crowd_panic":
        n = int(3 * SR)
        x = sum(bpf(noise(n), RNG.uniform(400, 700), RNG.uniform(1200, 2200)) *
                (0.5 + 0.5 * np.sin(np.linspace(0, RNG.uniform(10, 30), n))) for _ in range(5))
        return norm(x * np.sin(np.linspace(0, np.pi, n)), 0.35)
    return None


def sfx(name):
    lib = {
        "system_chime": sfx_chime, "sub_drop": sfx_sub_drop, "impact": lambda: sfx_impact(False),
        "impact_big": lambda: sfx_impact(True), "impact_soft": sfx_impact_soft,
        "whoosh": sfx_whoosh, "whoosh_fire": lambda: norm(sfx_whoosh(1.0) + sfx_fire_crackle(1.0), .8),
        "page_turn": sfx_page_turn, "fire_crackle": sfx_fire_crackle,
        "fire_roar": lambda: norm(lp(noise(int(3 * SR)), 500) + sfx_fire_crackle(3) * .6, .7),
        "heartbeat": lambda: sfx_heartbeat(70, 3), "heartbeat_fast": lambda: sfx_heartbeat(120, 5),
        "footsteps": lambda: sfx_footsteps(4), "footsteps_run": lambda: sfx_footsteps(7, 0.28),
        "footsteps_slow": lambda: sfx_footsteps(3, 0.9, True), "crash": sfx_crash,
        "comedic_sting": sfx_comedic, "riser_short": lambda: sfx_riser(2.0),
        "riser_long": lambda: sfx_riser(3.8), "magic_hum": lambda: sfx_magic(False),
        "magic_flare": lambda: sfx_magic(True), "glitch": sfx_glitch,
        "ui_tick": lambda: sfx_ui_tick(False), "ui_tick_down": lambda: sfx_ui_tick(True),
        "humming": sfx_hum, "blade_draw": lambda: sfx_blade("draw"),
        "blade_swing": lambda: sfx_blade("swing"), "blade_ring": lambda: sfx_blade("ring"),
        "blade_lower": lambda: sfx_blade("lower"),
    }
    if name in lib:
        return lib[name]()
    return sfx_simple(name)


# where an effect lands relative to its line, and how loud
SFX_PLACE = {"riser_short": ("before", 2.0, 0.6), "riser_long": ("before", 3.8, 0.65),
             "whoosh": ("start", -0.15, 0.55), "page_turn": ("end", 0.1, 0.6),
             "sub_drop": ("start", -0.05, 0.9), "impact": ("start", -0.03, 0.85),
             "impact_big": ("start", -0.02, 1.0), "system_chime": ("chime", 0, 0.6)}


# ---------------------------------------------------------------------------
# 4. music (synthesized, D minor)
# ---------------------------------------------------------------------------
NOTE = {"D2": 73.42, "F2": 87.31, "G2": 98.0, "A2": 110.0, "Bb2": 116.54, "C3": 130.81,
        "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.0, "A3": 220.0, "Bb3": 233.08,
        "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0,
        "Bb4": 466.16, "C5": 523.25, "D5": 587.33, "F#3": 185.0, "B3": 246.94, "F#4": 369.99}
PROG_MINOR = [("D3", "F3", "A3"), ("Bb2", "D3", "F3"), ("G2", "Bb2", "D3"), ("A2", "C3", "E3")]
PROG_RESOLVE = [("D3", "F#3", "A3"), ("G2", "B3", "D3"), ("B3", "D3", "F#3"), ("A2", "C3", "E3")]


def saw(f, n, detune=0.0):
    t = np.arange(n) / SR
    ph = (f * (1 + detune) * t) % 1.0
    return (2 * ph - 1).astype(np.float32)


def pad(dur, prog, bar=4.0, cutoff=900, level=0.25):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    nb = int(bar * SR)
    for i in range(0, n, nb):
        ch = prog[(i // nb) % len(prog)]
        m = min(nb + int(0.6 * SR), n - i)
        seg = np.zeros(m, np.float32)
        for nm in ch:
            f = NOTE[nm]
            seg += saw(f, m, -0.004) + saw(f, m, 0.004) + 0.5 * saw(f / 2, m)
        e = np.minimum(1, np.arange(m) / (0.8 * SR)) * np.minimum(1, (m - np.arange(m)) / (0.6 * SR))
        out[i:i + m] += seg * e
    out = lp(out, cutoff)
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * 0.12 * np.arange(n) / SR)
    return norm(out * lfo, level)


def pluck(f, n, decay=0.25):
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.2 * saw(f, n)) * env(n, 0.002, decay)
    return x.astype(np.float32)


def ostinato(dur, bpm, notes, level=0.22, decay=0.18, cutoff=2500):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    step = 60 / bpm / 2
    k = int(step * SR)
    i = 0
    j = 0
    while i < n:
        f = NOTE[notes[j % len(notes)]]
        m = min(int(0.6 * SR), n - i)
        out[i:i + m] += pluck(f, m, decay) * (1.0 if j % 4 == 0 else 0.7)
        i += k
        j += 1
    return norm(lp(out, cutoff), level)


def drums(dur, bpm, pattern="taiko", level=0.5):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    beat = 60 / bpm
    hits = {"taiko": [0, 1.5, 2, 3, 3.5], "pulse": [0, 2], "march": [0, 1, 2, 2.5, 3]}[pattern]
    bar = 4 * beat
    t0 = 0.0
    while t0 < dur:
        for h in hits:
            s = int((t0 + h * beat) * SR)
            k = int(0.9 * SR)
            if s + k > n:
                continue
            hit = sine_sweep(95, 45, 0.9, 0.4) * env(k, 0.002, 0.22) + \
                lp(noise(k), 1200) * env(k, 0.001, 0.05) * 0.5
            out[s:s + k] += hit * (1.0 if h == 0 else 0.75)
        t0 += bar
    return norm(out, level)


def strings_trem(dur, prog, level=0.18):
    n = int(dur * SR)
    base = pad(dur, prog, bar=2.0, cutoff=3500, level=1.0)
    t = np.arange(n) / SR
    trem = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 8 * t))
    return norm(base * trem, level)


def music_for(mood, dur):
    if mood == "tension_pulse":
        return pad(dur, PROG_MINOR, 4, 700, 0.22) + ostinato(dur, 100, ["D2", "D2", "D3", "D2"], 0.25, 0.12, 900)
    if mood == "dark_pad":
        return pad(dur, PROG_MINOR, 6, 650, 0.24)
    if mood == "light_ostinato":
        return pad(dur, PROG_MINOR, 4, 1200, 0.15) + ostinato(dur, 96, ["D4", "F4", "A4", "F4", "C5", "A4", "G4", "F4"], 0.16, 0.25, 3000)
    if mood == "investigation":
        return pad(dur, PROG_MINOR, 8, 500, 0.18) + ostinato(dur, 72, ["D3", "A3", "F3", "E3"], 0.18, 0.35, 1500)
    if mood == "climax":
        return (strings_trem(dur, PROG_MINOR, 0.2) + drums(dur, 100, "taiko", 0.55) +
                ostinato(dur, 100, ["D2", "D3", "D2", "A2"], 0.2, 0.1, 800))
    if mood == "resolve":
        return pad(dur, PROG_RESOLVE, 5, 1400, 0.2)
    if mood == "endscreen":
        return pad(dur, PROG_MINOR, 4, 900, 0.22) + ostinato(dur, 100, ["D3", "F3", "A3", "D4"], 0.14, 0.3, 2500)
    return pad(dur, PROG_MINOR, 6, 650, 0.2)


def ambience(kind, dur):
    n = int(dur * SR)
    if kind == "fire":
        x = sfx_fire_crackle(dur) * 0.8 + lp(noise(n), 300) * 0.25
    elif kind in ("manor_day", "manor_dawn"):
        x = lp(noise(n), 400) * 0.25
        if kind == "manor_dawn":
            for i in range(int(dur / 4)):
                b = sfx("birds")
                s = int(i * 4 * SR)
                x[s:s + len(b)] += b[:n - s] * 0.5
    elif kind == "garden_day":
        x = bpf(noise(n), 300, 1200) * 0.15 * (0.7 + 0.3 * np.sin(np.linspace(0, dur / 3, n)))
        for i in range(int(dur / 3)):
            b = sfx("birds")
            s = int(i * 3 * SR)
            x[s:s + len(b)] += b[:n - s] * 0.6
    elif kind == "archive":   # huge hollow room: low wind, paper, distant hum
        x = bpf(noise(n), 120, 600) * 0.35 * (0.6 + 0.4 * np.sin(np.linspace(0, dur / 6, n)))
        t_ = np.arange(n) / SR
        x += (np.sin(2 * np.pi * 55 * t_) + 0.5 * np.sin(2 * np.pi * 82.4 * t_)) * 0.05
        for i in range(int(dur / 1.7)):
            p_ = sfx_simple("paper_rustle")
            s0 = int((i * 1.7 + RNG.uniform(0, 1)) * SR)
            x[s0:s0 + len(p_)] += p_[:max(0, n - s0)] * 0.35
    elif kind == "snow":   # northern blizzard: layered wind, gusts, distant wolves
        x = bpf(noise(n), 180, 1100) * 0.45 * (0.55 + 0.45 * np.sin(np.linspace(0, dur / 4, n)) ** 2)
        x += lp(noise(n), 160) * 0.3
        for i in range(int(dur / 23)):
            w_ = sfx_simple("wolf_howl")
            s0 = int((i * 23 + 9 + RNG.uniform(0, 6)) * SR)
            if s0 < n:
                x[s0:s0 + len(w_)] += w_[:n - s0] * 0.25
    elif kind == "casino":   # murmur, chips, a far roulette, winner bells
        x = sum(bpf(noise(n), RNG.uniform(250, 400), RNG.uniform(900, 1500)) *
                (0.6 + 0.4 * np.sin(np.linspace(0, RNG.uniform(8, 20), n))) for _ in range(3)) * 0.22
        for i in range(int(dur / 2.3)):
            nm = ["chips", "cards", "dice", "chips", "bell_win"][i % 5]
            e = sfx_simple(nm)
            s0 = int((i * 2.3 + RNG.uniform(0, 1.2)) * SR)
            if s0 < n:
                x[s0:s0 + len(e)] += e[:n - s0] * (0.25 if nm != "bell_win" else 0.12)
    elif kind == "lark":     # street at night: crowd, distant music box, bells
        x = bpf(noise(n), 300, 1200) * 0.18 * (0.7 + 0.3 * np.sin(np.linspace(0, dur / 3, n)))
        for i in range(int(dur / 5)):
            e = sfx_simple("bell_win")
            s0 = int((i * 5 + RNG.uniform(0, 3)) * SR)
            if s0 < n:
                x[s0:s0 + len(e)] += e[:n - s0] * 0.15
    elif kind in ("city_rain", "rain_room"):   # rain; outside: + low traffic, inside: muffled through glass
        x = bpf(noise(n), 900, 7000) * (0.16 if kind == "city_rain" else 0.08)
        x += lp(noise(n), 110) * (0.35 if kind == "city_rain" else 0.12)
        for i in range(int(dur / 0.37)):
            k = int(0.012 * SR)
            s0 = int((i * 0.37 + RNG.uniform(0, 0.3)) * SR)
            if s0 + k < n:
                x[s0:s0 + k] += hp(noise(k), 2500) * env(k, 0.0005, 0.008) * 0.12
        if kind == "rain_room":
            x = lp(x, 2500)
    elif kind == "train":   # train / night bus: engine rumble + rail clacks
        x = lp(noise(n), 140) * 0.5 + bpf(noise(n), 200, 900) * 0.08
        for i in range(int(dur / 1.15)):
            for off in (0.0, 0.13):
                k = int(0.05 * SR)
                s0 = int((i * 1.15 + off) * SR)
                if s0 + k < n:
                    x[s0:s0 + k] += lp(noise(k), 600) * env(k, 0.001, 0.03) * 0.35
    else:  # manor_night: wind + clock
        x = bpf(noise(n), 150, 700) * 0.3 * (0.6 + 0.4 * np.sin(np.linspace(0, dur / 5, n)))
        for i in range(int(dur)):
            s = int(i * SR)
            k = int(0.02 * SR)
            x[s:s + k] += hp(noise(k), 2000) * env(k, 0.0002, 0.004) * 0.25
    return x.astype(np.float32)


# ---------------------------------------------------------------------------
# 5. mix
# ---------------------------------------------------------------------------
def place(buf, x, t, gain=1.0):
    s = int(max(0, t) * SR)
    if s >= len(buf):
        return
    m = min(len(x), len(buf) - s)
    buf[s:s + m] += x[:m] * gain


def mix(tl):
    total = tl["total"]
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    mus = np.zeros(n, np.float32)
    amb = np.zeros(n, np.float32)
    silences = []
    for ln in tl["lines"]:
        v = read_wav(VOX / f"{ln['id']}.wav")
        place(voice, v, ln["start"], 1.0)
        if ln["chime_at"] is not None:
            place(fx, sfx_chime(), ln["chime_at"], 0.55)
        for name in ln["sfx"]:
            if name in ("system_chime",):
                continue
            if name == "silence":
                silences.append((ln["start"] - 0.75, ln["start"] - 0.05))
                continue
            x = sfx(name)
            if x is None:
                continue
            mode, off, g = SFX_PLACE.get(name, ("start", 0.0, 0.6))
            at = {"start": ln["start"] + off, "before": ln["start"] - off,
                  "end": ln["end"] + off}.get(mode, ln["start"])
            place(fx, x, at, g)
    # music & ambience per scene with crossfades
    for sc in tl["scenes"]:
        a, b = sc["start"] - 1.0, sc["end"] + 1.5
        dur = b - a
        m = music_for(sc["music"], dur)
        am = ambience(sc["ambience"], dur)
        f = int(1.5 * SR)
        for arr in (m, am):
            arr[:f] *= np.linspace(0, 1, f)
            arr[-f:] *= np.linspace(1, 0, f)
        place(mus, m, a)
        place(amb, am, a)
    es, ee = tl["endscreen"]
    m = music_for("endscreen", ee - es + 1)
    m[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
    place(mus, m, es - 0.5)
    # ducking: music -10 dB, ambience -6 dB under speech (attack 150 ms, release 500 ms)
    k = int(0.02 * SR)
    venv = np.sqrt(np.convolve(voice ** 2, np.ones(k) / k, mode="same"))
    active = (venv > 0.01).astype(np.float32)
    duck = np.zeros_like(active)
    a_c, r_c = math.exp(-1 / (0.15 * SR / 64)), math.exp(-1 / (0.5 * SR / 64))
    g = 0.0
    act64 = active[::64]
    d64 = np.zeros_like(act64)
    for i, v in enumerate(act64):
        c = a_c if v > g else r_c
        g = c * g + (1 - c) * v
        d64[i] = g
    duck = np.repeat(d64, 64)[:n]
    mus *= (1 - duck * (1 - 10 ** (-10 / 20)))
    amb *= (1 - duck * (1 - 10 ** (-6 / 20)))
    # planned silences: full drop of music+ambience (and fx) for ~0.7 s
    for s0, s1 in silences:
        i0, i1 = int(s0 * SR), int(s1 * SR)
        r = int(0.05 * SR)
        for arr in (mus, amb, fx):
            seg = arr[i0:i1]
            ramp = np.ones(len(seg), np.float32)
            ramp[:r] = np.linspace(1, 0, min(r, len(seg)))
            ramp[r:] = 0
            arr[i0:i1] = seg * ramp
    # cliffhanger: music cuts out on the first red warning
    warn = next((l for l in tl["lines"] if l["text"] in ("Warning.", "Comment from the Author.")
                 and l["scene"] == tl["scenes"][-1]["scene"]), None)
    if warn:
        i0 = int((warn["start"] - 0.3) * SR)
        i1 = int(tl["story_end"] * SR)
        mus[i0:i1] *= 0.15
    # levels and stereo
    mus = mus * 0.55
    amb = amb * 0.35
    fx = fx * 0.6
    d = int(0.011 * SR)
    L = voice + mus + amb + fx
    R = voice + np.concatenate([np.zeros(d, np.float32), mus[:-d]]) + \
        np.concatenate([amb[d:], np.zeros(d, np.float32)]) + fx
    st = np.stack([L, R], 1)[:int(total * SR)]
    write_wav(AUDIO / "mix_raw.wav", st)
    write_wav(AUDIO / "voice_only.wav", voice[:int(total * SR)])
    return AUDIO / "mix_raw.wav"


def master(inp, out, target=-14.0):
    import subprocess
    flt = f"loudnorm=I={target}:TP=-1.5:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(inp), "-af", flt + ":print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    flt2 = (f"{flt}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
            f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=false")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), "-af",
                    "highpass=f=30," + flt2 + ",alimiter=limit=0.82:level=false:attack=2:release=50",
                    "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le",
                    str(out)], check=True)


def main():
    data = load_script()
    print("== voices ==")
    meta = synth_lines(data["lines"])
    tl = build_timeline(data, meta)
    (AUDIO / "timeline.json").write_text(json.dumps(tl, indent=1))
    story = tl["story_end"]
    print(f"story {story/60:.2f} min  (+{tl['endscreen'][1]-tl['endscreen'][0]:.0f}s endscreen)"
          f"  total {tl['total']/60:.2f} min")
    for sc in tl["scenes"]:
        print(f"  {sc['scene']:<12} {sc['start']/60:5.2f} -> {sc['end']/60:5.2f} min")
    if "--timeline-only" in sys.argv:
        return
    print("== mix ==")
    raw = mix(tl)
    master(raw, AUDIO / "mix_master.wav")
    print("mastered ->", AUDIO / "mix_master.wav")


if __name__ == "__main__":
    main()
