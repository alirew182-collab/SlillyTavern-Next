#!/usr/bin/env python3
"""Voices → timeline → SFX + ambience + procedural wuxia score → mix → master (-14 LUFS).

    python src/audio.py            # everything (cached voices are reused)
    python src/audio.py --timeline # voices + timeline only

Outputs build/audio/{timeline.json, voice.wav, music.wav, fx.wav, mix_master.wav}.
All music/SFX is synthesized here (royalty-free by construction).
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voices as V  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
from epcfg import EPB, SCRIPT  # noqa: E402
AUDIO = EPB / "audio"
VOX = AUDIO / "vox"
SR = 48000
RNG = np.random.default_rng(7)
for d in (AUDIO, VOX):
    d.mkdir(parents=True, exist_ok=True)


def write_wav(path, arr, sr=SR):
    arr = np.asarray(arr, np.float32)
    ch = 1 if arr.ndim == 1 else arr.shape[1]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", str(ch), "-i", "-",
                    "-c:a", "pcm_s24le", str(path)], input=arr.tobytes(), check=True)


def read_wav(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True).stdout
    return np.frombuffer(pcm, np.float32).copy()


# ───────────────────────────── 1. voices ─────────────────────────────
def synth_lines(lines):
    mf = AUDIO / "vox_meta.json"
    meta = json.loads(mf.read_text()) if mf.exists() else {}
    cache = ROOT / "build" / "audio" / "vox_cache"
    cache.mkdir(exist_ok=True)
    out_meta = {}
    for ln in lines:
        lid = ln["id"]
        if ln["speaker"] == "none":
            out_meta[lid] = {"dur": ln["dur"]}
            continue
        cast = V.CAST[ln["speaker"]]
        key = hashlib.md5(f"{ln['speaker']}|{cast}|{ln['emotion']}|{ln['text']}|v3".encode()).hexdigest()[:16]
        cf = cache / f"{key}.wav"
        if not cf.exists() or key not in meta:
            raw, src = V.synth_raw(lid, ln["speaker"], ln["text"], ln["emotion"])
            y = V.process(raw, ln["speaker"], ln["emotion"])
            if ln["emotion"] == "glitch":
                y = V.bitcrush_tail(V.stutter(y, 2), 0.3)
            if ln["emotion"] == "glitch_soft":
                y = V.bitcrush_tail(y, 0.25)
            if ln["emotion"] == "cheerful_muffled":
                y = lp(y, 1200) * 1.6
            write_wav(cf, y)
            meta[key] = {"dur": len(y) / SR, "src": src}
            print(f"  {lid} {ln['speaker']:<9} {len(y) / SR:5.2f}s  {ln['text'][:50]}", flush=True)
        shutil.copyfile(cf, VOX / f"{lid}.wav")
        out_meta[lid] = meta[key]
    mf.write_text(json.dumps(meta, indent=1))
    return out_meta


# ───────────────────────────── 2. timeline ─────────────────────────────
DRAMA = {"dread", "heavy", "quiet", "whisper", "broken", "cold"}


def build_timeline(data, meta):
    t, out, prev = 0.25, [], None
    scenes = {s["scene"]: dict(s) for s in data["scenes"]}
    for ln in data["lines"]:
        if prev is not None and prev["scene"] != ln["scene"]:
            scenes[prev["scene"]]["end"] = round(t + 0.35, 3)
            t += 1.1
        if "start" not in scenes[ln["scene"]]:
            scenes[ln["scene"]]["start"] = round(max(0, t - 0.2), 3) if prev else 0.0
        if prev is not None and prev["scene"] == ln["scene"]:
            if ln["speaker"] == "none" or prev["speaker"] == "none":
                t += 0.08
            elif ln["emotion"] in DRAMA and prev["speaker"] != ln["speaker"]:
                t += 0.6
            else:
                t += 0.28 if prev["speaker"] == ln["speaker"] else 0.42
        chime = None
        if ln["speaker"] in ("System",) and ln.get("win"):
            chime = t
            t += 0.32
        d = meta[ln["id"]]["dur"]
        out.append({**ln, "start": round(t, 3), "end": round(t + d, 3), "dur": round(d, 3), "chime_at": chime})
        t += d
        prev = ln
    scenes[prev["scene"]]["end"] = round(t + 0.3, 3)
    total = round(t + 0.3, 3)
    sc = [scenes[s["scene"]] for s in data["scenes"]]
    for a, b in zip(sc, sc[1:]):
        a["end"] = b["start"]
    return {"lines": out, "scenes": sc, "total": total}


# ───────────────────────────── 3. DSP helpers ─────────────────────────────
def _sos(kind, f, order=4):
    return butter(order, f, btype=kind, fs=SR, output="sos")


def lp(x, f):
    return sosfilt(_sos("low", min(f, SR / 2 - 100)), x).astype(np.float32)


def hp(x, f):
    return sosfilt(_sos("high", f), x).astype(np.float32)


def bpf(x, lo, hi):
    return sosfilt(_sos("band", [lo, hi], 2), x).astype(np.float32)


def env(n, a, d, sus=0.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * (sus + (1 - sus) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4)))
    return e.astype(np.float32)


def noise(n):
    return RNG.standard_normal(n).astype(np.float32)


def norm(x, peak=0.9):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def sweep(f0, f1, dur, curve=1.0):
    n = int(dur * SR)
    f = f0 + (f1 - f0) * np.linspace(0, 1, n) ** curve
    return np.sin(2 * np.pi * np.cumsum(f) / SR).astype(np.float32)


def tone(f, dur, partials=((1, 1),), decay=0.5, attack=0.003):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (decay / (1 + 0.3 * i)))
            for i, (m, a) in enumerate(partials))
    return (x * np.minimum(1, t / attack)).astype(np.float32)


# ───────────────────────────── 4. SFX ─────────────────────────────
def sfx_impact(big=True):
    n = int((1.6 if big else 0.8) * SR)
    body = sweep(120 if big else 180, 38, n / SR, 0.4) * env(n, 0.002, 0.35 if big else 0.18)
    crack = hp(noise(n), 1500) * env(n, 0.0005, 0.03)
    thump = lp(noise(n), 200) * env(n, 0.001, 0.12)
    return norm(body * 1.0 + crack * 0.5 + thump * 0.8, 1.0)


def sfx_whoosh(dur=0.55, lo=300, hi=3000):
    n = int(dur * SR)
    x = noise(n)
    out = np.zeros(n, np.float32)
    seg = n // 8
    for i in range(8):
        f = lo + (hi - lo) * np.sin(np.pi * (i + 0.5) / 8)
        out[i * seg:(i + 1) * seg] = bpf(x[i * seg:(i + 1) * seg], f * 0.6, f * 1.4)
    return norm(lp(out, hi) * np.sin(np.linspace(0, np.pi, n)) ** 1.5, 0.7)


def sfx_crash():
    n = int(1.8 * SR)
    x = sfx_impact(False)[:n] if False else np.zeros(n, np.float32)
    for i in range(26):
        s = int(RNG.uniform(0, 0.9) * SR)
        k = int(RNG.uniform(0.05, 0.25) * SR)
        if s + k < n:
            x[s:s + k] += bpf(noise(k), RNG.uniform(300, 1500), RNG.uniform(2000, 6000)) * env(k, 0.001, 0.05)
    x[:int(1.6 * SR)] += sfx_impact(True)[:int(1.6 * SR)] * 0.8
    return norm(x, 0.9)


def sfx_water(kind):
    if kind in ("splash", "water_splash_big", "water_split"):
        n = int((2.2 if kind != "splash" else 1.2) * SR)
        x = bpf(noise(n), 300, 6000) * env(n, 0.004, 0.35 if kind != "splash" else 0.18)
        x += lp(noise(n), 300) * env(n, 0.002, 0.25) * 0.7
        for i in range(30):
            s = int(RNG.uniform(0.1, n / SR - 0.2) * SR)
            k = int(0.04 * SR)
            x[s:s + k] += sweep(RNG.uniform(600, 1500), RNG.uniform(1800, 3500), 0.04) * env(k, 0.001, 0.01) * 0.3
        return norm(x, 0.9)
    if kind in ("water_roar", "water_surge", "water_rise", "water_recede"):
        dur = {"water_roar": 4.0, "water_surge": 2.0, "water_rise": 3.5, "water_recede": 4.0}[kind]
        n = int(dur * SR)
        x = lp(noise(n), 900) + bpf(noise(n), 800, 4000) * 0.3
        shape = {"water_roar": np.sin(np.linspace(0, np.pi, n)) ** 0.5,
                 "water_surge": np.linspace(0, 1, n) ** 0.5 * np.linspace(1, 0, n) ** 2 * 3,
                 "water_rise": np.linspace(0, 1, n) ** 1.5,
                 "water_recede": np.linspace(1, 0, n) ** 1.2}[kind]
        return norm(x * shape, 0.8)
    if kind == "drip":
        n = int(0.5 * SR)
        x = sweep(900, 2200, 0.03)
        y = np.zeros(n, np.float32)
        y[:len(x)] = x * env(len(x), 0.0005, 0.01)
        return norm(y + np.pad(y[:n // 2] * 0.3, (n // 2, 0))[:n] * 0, 0.4)
    if kind == "bubble":
        n = int(1.2 * SR)
        y = np.zeros(n, np.float32)
        for i in range(10):
            s = int(RNG.uniform(0, 1.0) * SR)
            k = int(0.06 * SR)
            if s + k < n:
                y[s:s + k] += sweep(RNG.uniform(300, 600), RNG.uniform(800, 1400), 0.06) * env(k, 0.002, 0.02)
        return norm(y, 0.4)
    if kind == "underwater":
        n = int(3 * SR)
        return norm(lp(noise(n), 250) * (0.7 + 0.3 * np.sin(np.linspace(0, 9, n))), 0.6)
    return None


def sfx_fire(kind):
    if kind in ("fire_whoomp", "fire_roar", "nova"):
        dur = {"fire_whoomp": 3.0, "fire_roar": 3.5, "nova": 4.0}[kind]
        n = int(dur * SR)
        x = lp(noise(n), 700) * env(n, 0.05 if kind != "fire_whoomp" else 0.01, dur / 3)
        x += sfx_crackle(dur) * 0.5
        if kind == "nova":
            x += sweep(60, 30, dur, 0.5) * env(n, 0.005, 1.5) * 1.5
            x += hp(noise(n), 3000) * env(n, 0.001, 0.6) * 0.3
        if kind == "fire_whoomp":
            x[:int(1.6 * SR)] += sfx_impact(True)[:int(1.6 * SR)] * 0.7
        return norm(x, 1.0)
    if kind == "flame_out":
        n = int(0.7 * SR)
        return norm(bpf(noise(n), 200, 1500) * env(n, 0.01, 0.15) * np.linspace(1, 0, n), 0.45)
    if kind in ("flame_whoof", "snuff"):
        n = int(0.9 * SR)
        x = lp(noise(n), 600) * env(n, 0.02, 0.2)
        if kind == "snuff":
            x = bpf(noise(n), 400, 3000) * env(n, 0.001, 0.08) + tone(1600, 0.9, ((1, 1), (2.7, .4)), 0.25) * 0.6
        return norm(x, 0.7)
    if kind == "paper_burn":
        return norm(sfx_crackle(2.0) + bpf(noise(int(2 * SR)), 2000, 7000) * 0.2 * np.linspace(1, 0, int(2 * SR)), 0.6)
    return None


def sfx_crackle(dur):
    n = int(dur * SR)
    x = lp(noise(n), 400) * 0.15
    for i in range(int(dur * 40)):
        s = int(RNG.uniform(0, dur - 0.01) * SR)
        k = int(RNG.uniform(0.001, 0.006) * SR)
        x[s:s + k] += hp(noise(k), 2000) * RNG.uniform(0.3, 1.0)
    return norm(x, 0.6)


def sfx_bell(f=180, dur=6.0, level=0.8):
    parts = ((0.5, 0.6), (1, 1), (1.19, 0.5), (1.56, 0.4), (2.0, 0.35), (2.74, 0.2), (3.76, 0.12))
    return norm(tone(f, dur, parts, decay=2.2, attack=0.002), level)


def sfx_chime(level=0.5):
    n = int(1.0 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t / 0.25)
    k = int(0.09 * SR)
    x[k:] += (np.sin(2 * np.pi * 1975.5 * t[:n - k]) + 0.4 * np.sin(2 * np.pi * 3951 * t[:n - k])) * np.exp(-t[:n - k] / 0.35) * 0.8
    paper = bpf(noise(n), 1500, 6000) * env(n, 0.005, 0.06) * 0.25
    return norm(x * np.minimum(1, t / 0.002) + paper, level)


def sfx_glitch(dur=0.5):
    n = int(dur * SR)
    x = np.zeros(n, np.float32)
    pos = 0
    while pos < n:
        k = int(RNG.uniform(0.015, 0.06) * SR)
        kind = RNG.integers(0, 3)
        seg = (np.sign(np.sin(2 * np.pi * RNG.uniform(200, 2000) * np.arange(k) / SR)) if kind == 0 else
               hp(noise(k), 3000) if kind == 1 else np.zeros(k))
        x[pos:pos + k] = seg[:max(0, min(k, n - pos))] * 0.6
        pos += k
    return norm(x, 0.45)


def sfx_heartbeat(bpm=62, beats=3):
    period = 60 / bpm
    n = int(period * beats * SR)
    x = np.zeros(n, np.float32)
    for b in range(beats):
        for off, a in ((0, 1.0), (0.18, 0.7)):
            s = int((b * period + off) * SR)
            k = int(0.2 * SR)
            if s + k < n:
                x[s:s + k] += sweep(70, 40, 0.2) * env(k, 0.003, 0.06) * a
    return norm(lp(x, 200), 0.85)


def sfx_misc(name):
    if name == "riser":
        n = int(3.0 * SR)
        x = sweep(200, 1600, 3.0, 2) * 0.4 + bpf(noise(n), 500, 6000) * np.linspace(0, 1, n) ** 2
        return norm(x * np.linspace(0.1, 1, n) ** 2, 0.7)
    if name in ("whoosh", "whoosh_heavy"):
        return sfx_whoosh(0.9, 120, 1200) if name == "whoosh_heavy" else sfx_whoosh()
    if name == "wind_burst":
        n = int(1.6 * SR)
        return norm(bpf(noise(n), 300, 2500) * env(n, 0.05, 0.5) + sfx_whoosh(1.6, 200, 2000) * 0.6, 0.85)
    if name == "wind":
        n = int(4 * SR)
        return norm(bpf(noise(n), 200, 900) * (0.6 + 0.4 * np.sin(np.linspace(0, 6, n))) * np.sin(np.linspace(0, np.pi, n)), 0.35)
    if name == "thunder":
        n = int(4 * SR)
        x = lp(noise(n), 300) * env(n, 0.02, 1.2) + bpf(noise(n), 200, 2000) * env(n, 0.001, 0.15) * 0.6
        return norm(x, 0.9)
    if name in ("impact", "impact_big"):
        return sfx_impact(name == "impact_big")
    if name in ("crash",):
        return sfx_crash()
    if name == "crack":
        n = int(0.8 * SR)
        return norm(hp(noise(n), 1200) * env(n, 0.0005, 0.05) + tone(90, 0.8, decay=0.2), 0.9)
    if name in ("thud", "oar_drop", "cloth_drop"):
        n = int(0.6 * SR)
        x = lp(noise(n), 250) * env(n, 0.002, 0.08) + sweep(90, 50, 0.6) * env(n, 0.002, 0.1)
        if name == "oar_drop":
            x += tone(320, 0.6, ((1, 1), (2.3, .5)), 0.2) * 0.4
        return norm(x, 0.5 if name == "cloth_drop" else 0.8)
    if name == "door_slide":
        n = int(1.0 * SR)
        return norm(bpf(noise(n), 300, 2000) * np.sin(np.linspace(0, np.pi, n)) * (0.7 + 0.3 * np.sin(np.linspace(0, 40, n))), 0.4)
    if name == "door_bang":
        return norm(sfx_impact(False) * 0.8 + bpf(noise(int(0.8 * SR)), 200, 1500) * env(int(0.8 * SR), 0.001, 0.05), 0.8)
    if name in ("crowd", "crowd_gasp"):
        n = int((4 if name == "crowd" else 1.4) * SR)
        x = sum(bpf(noise(n), RNG.uniform(300, 600), RNG.uniform(1000, 2500)) *
                (0.5 + 0.5 * np.sin(np.linspace(0, RNG.uniform(8, 25), n) + RNG.uniform(0, 6))) for _ in range(6))
        shp = np.sin(np.linspace(0, np.pi, n)) if name == "crowd" else env(n, 0.08, 0.4)
        return norm(x * shp, 0.35 if name == "crowd" else 0.5)
    if name == "glass_fall":
        n = int(1.5 * SR)
        x = np.zeros(n, np.float32)
        s = int(0.6 * SR)
        x[s:] = (bpf(noise(n - s), 2000, 9000) * env(n - s, 0.0005, 0.08) +
                 tone(3200, (n - s) / SR, ((1, 1), (1.6, .6), (2.3, .4)), 0.15) * 0.5)
        return norm(x, 0.6)
    if name == "pot_smash":
        return norm(sfx_crash()[:int(1.2 * SR)] + tone(700, 1.2, ((1, 1), (1.7, .5)), 0.1) * 0.4, 0.9)
    if name in ("paper",):
        n = int(0.8 * SR)
        return norm(bpf(noise(n), 1500, 7000) * (0.5 + 0.5 * np.sin(np.linspace(0, 25, n))) * env(n, 0.03, 0.3), 0.35)
    if name == "rope":
        n = int(2.0 * SR)
        x = np.zeros(n, np.float32)
        for i in range(5):
            s = int((0.2 + i * 0.35) * SR)
            k = int(0.25 * SR)
            x[s:s + k] += bpf(noise(k), 400, 1800) * env(k, 0.05, 0.1)
        return norm(x, 0.4)
    if name == "scream_fx":
        n = int(1.0 * SR)
        f = 500 + 200 * np.sin(np.linspace(0, 20, n))
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + bpf(noise(n), 800, 3000) * 0.6
        return norm(bpf(x.astype(np.float32), 400, 3500) * env(n, 0.03, 0.4), 0.45)
    if name == "slap":
        n = int(0.4 * SR)
        return norm(bpf(noise(n), 800, 6000) * env(n, 0.0005, 0.02) + lp(noise(n), 400) * env(n, 0.001, 0.04), 0.8)
    if name == "quack":
        n = int(0.35 * SR)
        f = 520 - 200 * np.linspace(0, 1, n)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(n, 0.01, 0.12)
        return norm(bpf(x.astype(np.float32), 600, 2400), 0.5)
    if name == "sword_ring":
        return norm(tone(1480, 2.5, ((1, 1), (2.1, .5), (3.3, .3), (4.7, .15)), 0.9) +
                    bpf(noise(int(2.5 * SR)), 3000, 9000) * env(int(2.5 * SR), 0.001, 0.1) * 0.4, 0.55)
    if name in ("chime",):
        return sfx_chime(0.5)
    if name in ("chime_soft", "lamp_chime"):
        return norm(tone(1760 if name == "lamp_chime" else 1318, 2.0, ((1, 1), (2.0, .3), (3.01, .15)), 0.6) +
                    tone(2637, 2.0, ((1, 1),), 0.4) * 0.3, 0.32)
    if name == "ui_tick":
        n = int(1.2 * SR)
        x = np.zeros(n, np.float32)
        for i in range(8):
            s = int(i * 0.12 * SR)
            k = int(0.03 * SR)
            x[s:s + k] += tone(2400 + 80 * i, 0.03, decay=0.008)
        return norm(x, 0.3)
    if name == "bell":
        return sfx_bell(196, 7.0, 0.9)
    if name == "bell_alarm":
        n = int(4.5 * SR)
        x = np.zeros(n, np.float32)
        b = sfx_bell(330, 1.8, 0.9)
        for i in range(4):
            s = int(i * 0.9 * SR)
            x[s:s + len(b)] += b[:max(0, min(len(b), n - s))]
        return norm(x, 0.85)
    if name == "bell_far":
        return norm(lp(sfx_bell(260, 4.0, 1.0), 2000), 0.35)
    if name in ("low_boom", "low_drone"):
        n = int((3 if name == "low_boom" else 6) * SR)
        x = sweep(55, 40, n / SR) * (env(n, 0.01, 1.2) if name == "low_boom" else np.sin(np.linspace(0, np.pi, n)))
        return norm(x, 0.8)
    if name == "wheels":
        n = int(3 * SR)
        return norm(lp(noise(n), 300) * (0.6 + 0.4 * np.abs(np.sin(np.linspace(0, 30, n)))), 0.4)
    if name == "footsteps":
        n = int(2.0 * SR)
        x = np.zeros(n, np.float32)
        for i in range(4):
            s = int((0.1 + i * 0.45) * SR)
            k = int(0.12 * SR)
            x[s:s + k] += lp(noise(k), 900) * env(k, 0.002, 0.03)
        return norm(x, 0.4)
    if name == "hum3":      # Hu Lan's hum: the Lamp motif's first three notes (A G F), soft closed-mouth voice
        x = np.zeros(int(2.6 * SR), np.float32)
        for i, f in enumerate((220.0, 196.0, 174.6)):
            d = 0.75
            n = int(d * SR)
            t = np.arange(n) / SR
            vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t)
            ph = 2 * np.pi * np.cumsum(f * vib) / SR
            v = sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 9))
            v = bpf(v.astype(np.float32), 150, 1400) * np.sin(np.linspace(0, np.pi, n)) ** 0.6
            s0 = int(i * 0.8 * SR)
            x[s0:s0 + n] += v
        return norm(x, 0.45)
    if name == "chime3":    # the System's victory chime, same three notes as Hu Lan's hum (A G F)
        x = np.zeros(int(2.2 * SR), np.float32)
        for i, f in enumerate((880.0, 784.0, 698.5)):
            b = tone(f, 1.2, ((1, 1), (2.0, .35), (3.01, .15)), 0.45)
            s0 = int(i * 0.32 * SR)
            x[s0:s0 + len(b)] += b
        return norm(x, 0.4)
    if name == "hiss_salt":
        n = int(1.6 * SR)
        return norm(bpf(noise(n), 2500, 9000) * env(n, 0.01, 0.7) + lp(noise(n), 400) * env(n, 0.005, 0.3) * 0.5, 0.6)
    if name == "heartbeat":
        return sfx_heartbeat()
    if name == "glitch":
        return sfx_glitch()
    return None


def sfx_extra(name):
    """Ep6+ additions (arena, crowds, blades, ledger)."""
    def clicks(n_hits, spread, f=2600, level=0.5, seed=1):
        r = np.random.default_rng(seed)
        x = np.zeros(int((spread + 0.3) * SR), np.float32)
        for _ in range(n_hits):
            k = int(0.03 * SR)
            c = bpf(noise(k), f * 0.7, f * 1.6) * env(k, 0.0005, 0.012)
            put(x, c * r.uniform(0.5, 1.0), r.uniform(0, spread))
        return norm(x, level)
    alias = {"body_fall": "thud", "cart_wheels": "wheels", "duck_quack": "quack", "paper_rustle": "paper", "brush": "paper",
             "wood_crash": "crash", "water_rush": "water_surge", "water_collapse": "splash", "flame_roar": "fire_roar",
             "glass_ring": "sword_ring", "thunder_far": "thunder", "dust_burst": "whoosh_heavy"}
    if name in alias:
        x = sfx(alias[name])
        return None if x is None else (x * 0.4 if name == "thunder_far" else x)
    # Ep7: coin chains, lanterns, steam, armour
    if name == "water_drip":
        return sfx("drip")
    if name == "fire_crackle":
        return norm(sfx_crackle(3.0) + lp(noise(int(3 * SR)), 300) * 0.15, 0.4)
    if name == "lanterns":
        n = int(2.5 * SR)
        return norm(bpf(noise(n), 800, 5000) * (0.5 + 0.5 * np.sin(np.linspace(0, 23, n)) ** 2) * np.sin(np.linspace(0, np.pi, n)), 0.2)
    if name in ("chain_whip", "chain_rattle"):
        d = 0.7 if name == "chain_whip" else 1.1
        x = np.zeros(int(d * SR), np.float32)
        r = np.random.default_rng(11 if name == "chain_whip" else 12)
        if name == "chain_whip":
            put(x, sfx_whoosh(0.45, 500, 4000), 0.0)
        for i in range(18 if name == "chain_whip" else 30):
            t0 = r.uniform(0.15, d - 0.2) if name == "chain_whip" else r.uniform(0, d - 0.2)
            put(x, tone(r.uniform(2500, 5200), 0.18, ((1, 1), (2.4, .5), (3.9, .2)), 0.05) * r.uniform(0.2, 0.6), t0)
        return norm(x, 0.7)
    if name == "coin_rain":
        x = np.zeros(int(2.4 * SR), np.float32)
        r = np.random.default_rng(13)
        for i in range(70):
            put(x, tone(r.uniform(3500, 6800), 0.35, ((1, 1), (2.7, .3)), 0.08) * r.uniform(0.15, 0.5), r.uniform(0, 2.0) ** 1.3)
        return norm(x, 0.6)
    if name == "fan_snap":
        n = int(0.35 * SR)
        return norm(clicks(9, 0.12, 1800, 0.6, seed=4)[:n] + bpf(noise(n), 1000, 6000) * env(n, 0.001, 0.05) * 0.6, 0.7)
    if name == "metal_snap":
        n = int(1.2 * SR)
        x = bpf(noise(n), 1500, 8000) * env(n, 0.0005, 0.03)
        x += tone(2900, 1.2, ((1, 1), (2.2, .5), (3.7, .3)), 0.3) * 0.5
        return norm(x, 0.8)
    if name == "steam_hiss":
        n = int(1.6 * SR)
        return norm(hp(noise(n), 3500) * env(n, 0.01, 1.0), 0.45)
    if name == "stone_crack":
        n = int(1.0 * SR)
        x = sfx_impact(False)[:n] * 0.6
        x[:n] += (bpf(noise(n), 600, 5000) * env(n, 0.001, 0.12))[:len(x)]
        return norm(x, 0.8)
    if name == "armor_clank":
        x = np.zeros(int(0.9 * SR), np.float32)
        for i, t0 in enumerate((0.0, 0.18, 0.31)):
            put(x, tone(900 + 230 * i, 0.4, ((1, 1), (2.6, .4)), 0.06) * 0.6
                + np.pad(bpf(noise(int(0.05 * SR)), 800, 4000), (0, int(0.35 * SR)))[:int(0.4 * SR)] * 0.4, t0)
        return norm(x, 0.6)
    if name in ("impact_med", "impact_small"):
        return sfx_impact(False) * (0.75 if name == "impact_med" else 0.5)
    if name == "whoosh_thin":
        return sfx_whoosh(0.32, 1500, 7000)
    if name == "cloth_snap":
        n = int(0.18 * SR)
        return norm(bpf(noise(n), 800, 5000) * env(n, 0.002, 0.06), 0.6)
    if name == "cloth_tear":
        n = int(0.7 * SR)
        g = (np.random.default_rng(3).random(n) > 0.7).astype(np.float32)
        return norm(bpf(noise(n), 1200, 6000) * lp(g, 200) * env(n, 0.01, 0.4), 0.6)
    if name in ("sword_clash", "cut"):
        n = int(1.6 * SR)
        ring = sum(tone(f, 1.6, ((1, 1),), 0.35 if name == "sword_clash" else 0.15) * a
                   for f, a in ((2150, 1), (3420, .6), (5110, .35)))
        hit = bpf(noise(n), 1500, 9000) * env(n, 0.0005, 0.05)
        x = ring[:n] * 0.6 + hit * (1.0 if name == "sword_clash" else 0.5)
        if name == "sword_clash":
            x += sfx_impact(False)[:n] * 0.4 if len(sfx_impact(False)) >= n else 0
        return norm(x, 0.85 if name == "sword_clash" else 0.6)
    if name in ("sword_draw", "sword_sheathe"):
        d = 0.7 if name == "sword_draw" else 0.5
        n = int(d * SR)
        x = bpf(noise(n), 2500, 9000) * np.linspace(0.3, 1, n) * env(n, 0.02, d * 0.6)
        x += tone(2900, d, ((1, 1), (1.5, .4)), 0.4)[:n] * 0.3 * np.linspace(0, 1, n)
        if name == "sword_sheathe":
            x[-int(0.08 * SR):] += clicks(1, 0.01, 900, 0.8)[:int(0.08 * SR)]
        return norm(x, 0.6)
    if name == "bead_click":
        return clicks(2, 0.03, 2200, 0.55)
    if name == "beads_scatter":
        return clicks(140, 1.8, 2600, 0.6)
    if name == "coins":
        x = np.zeros(int(1.0 * SR), np.float32)
        r = np.random.default_rng(5)
        for i in range(6):
            put(x, tone(r.uniform(3800, 6200), 0.5, ((1, 1), (2.7, .3)), 0.12) * r.uniform(0.3, 0.7), r.uniform(0, 0.5))
        return norm(x, 0.4)
    if name == "wood_knock":
        n = int(0.25 * SR)
        return norm(tone(420, 0.25, ((1, 1), (2.3, .4)), 0.05) + bpf(noise(n), 400, 2500) * env(n, 0.001, 0.03), 0.7)
    if name == "pop":
        n = int(0.3 * SR)
        return norm(sweep(900, 200, 0.3) * env(n, 0.001, 0.08) + bpf(noise(n), 500, 4000) * env(n, 0.001, 0.03), 0.7)
    if name == "foot_slide":
        n = int(0.8 * SR)
        return norm(bpf(noise(n), 300, 3000) * env(n, 0.02, 0.5), 0.5)
    if name == "land_heavy":
        return norm(sfx("thud") + sfx_impact(True)[:len(sfx("thud"))] * 0.4 if len(sfx_impact(True)) >= len(sfx("thud")) else sfx("thud"), 0.85)
    if name == "water_whip":
        return norm(np.concatenate([sfx_whoosh(0.35, 400, 3000), np.zeros(int(0.1 * SR), np.float32)]) + 0, 0.6)
    if name == "jade_chime":
        x = np.zeros(int(1.6 * SR), np.float32)
        for i, f in enumerate((1568.0, 1975.5, 2349.3)):
            put(x, tone(f, 1.2, ((1, 1), (2.76, .2)), 0.5), i * 0.06)
        return norm(x, 0.45)
    if name == "teapot":
        n = int(1.8 * SR)
        return norm(bpf(noise(n), 600, 2400) * (0.6 + 0.4 * np.sin(np.linspace(0, 40, n))) * env(n, 0.1, 1.2), 0.3)
    if name == "birds":
        x = np.zeros(int(2.5 * SR), np.float32)
        r = np.random.default_rng(9)
        for i in range(7):
            f0 = r.uniform(2800, 4200)
            put(x, sweep(f0, f0 * r.uniform(1.1, 1.4), 0.09) * env(int(0.09 * SR), 0.005, 0.04), r.uniform(0, 2.2))
        return norm(x, 0.25)
    if name == "crickets":
        x = np.zeros(int(2.5 * SR), np.float32)
        t = 0.0
        while t < 2.3:
            put(x, tone(4300, 0.05, decay=0.02), t); t += 0.22
        return norm(x, 0.15)
    if name in ("rain", "rain_light"):
        n = int(3 * SR)
        return norm(bpf(noise(n), 1500, 7000) * np.sin(np.linspace(0, np.pi, n)), 0.3 if name == "rain" else 0.15)
    if name in ("crowd_roar", "crowd_laugh", "crowd_hush", "crowd_far", "crowd_muffle"):
        d = {"crowd_roar": 2.6, "crowd_laugh": 2.2, "crowd_hush": 2.0, "crowd_far": 3.0, "crowd_muffle": 3.0}[name]
        n = int(d * SR)
        r = np.random.default_rng(len(name))
        base = bpf(noise(n), 250, 2600)
        if name == "crowd_laugh":
            mod = np.zeros(n, np.float32)
            for i in range(26):
                s0 = int(r.uniform(0, d - 0.4) * SR); k = int(0.35 * SR)
                ha = (np.sin(np.linspace(0, 2 * np.pi * r.uniform(5, 8) * 0.35, k)) > 0).astype(np.float32)
                mod[s0:s0 + k] += lp(ha, 30) * r.uniform(0.3, 1)
            x = base * mod + bpf(noise(n), 300, 1200) * 0.2
        elif name == "crowd_roar":
            x = base * env(n, 0.25, d * 0.6, 0.6) + lp(noise(n), 400) * env(n, 0.3, d * 0.6) * 0.5
        elif name == "crowd_hush":
            x = bpf(noise(n), 2000, 7000) * env(n, 0.1, 0.9) * 0.6 + base * np.linspace(0.6, 0.0, n)
        else:
            x = lp(base, 900 if name == "crowd_far" else 500) * (0.8 + 0.2 * np.sin(np.linspace(0, 9, n)))
        return norm(x * np.sin(np.linspace(0, np.pi, n)) ** 0.3, {"crowd_roar": 0.8, "crowd_laugh": 0.6}.get(name, 0.35))
    if name in ("drums", "drums_far"):
        b = np.zeros(int(3.2 * SR), np.float32)
        for k, lv in enumerate([1, .6, .8, .5, 1, .6, .9, 1]):
            put(b, taiko(lv, k % 4 == 0), k * 0.36)
        return lp(b, 600) * 0.5 if name == "drums_far" else b
    if name == "gong":
        return gong(0.7, 5)
    if name == "child_gasp":
        n = int(0.4 * SR)
        return norm(bpf(noise(n), 1500, 6000) * env(n, 0.02, 0.2), 0.4)
    if name == "blood_drop":
        return sfx("drip")
    return None


_SFX = {}


def sfx(name):
    if name not in _SFX:
        x = sfx_water(name)
        if x is None:
            x = sfx_fire(name)
        if x is None:
            x = sfx_misc(name)
        if x is None:
            x = sfx_extra(name)
        _SFX[name] = x
    return _SFX[name]


SFX_GAIN = {"heartbeat": 0.7, "chime": 0.45, "glitch": 0.5, "drip": 0.5, "crowd": 0.5, "wind": 0.5,
            "flame_out": 0.6, "footsteps": 0.6, "ui_tick": 0.45, "bell": 0.7, "riser": 0.6}
SFX_BEFORE = {"riser": 3.0}


# ───────────────────────────── 5. music engine ─────────────────────────────
A4 = 440.0


def hz(note):
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    m = re.match(r"([A-G])(#|b)?(\d)", note)
    s = names[m.group(1)] + {"#": 1, "b": -1, None: 0}[m.group(2)] + (int(m.group(3)) - 4) * 12
    return A4 * 2 ** (s / 12)


def ks_pluck(f, dur, bright=0.6, decay=0.996):
    """Karplus-Strong guzheng/pipa pluck."""
    n = int(dur * SR)
    p = max(2, int(SR / f))
    buf = RNG.uniform(-1, 1, p).astype(np.float32)
    buf = lp(buf, 1500 + 6000 * bright) if p > 30 else buf
    out = np.zeros(n, np.float32)
    for i in range(0, n, p):
        k = min(p, n - i)
        out[i:i + k] = buf[:k]
        buf = decay * 0.5 * (buf + np.roll(buf, 1))
    t = np.arange(n) / SR
    return (out * np.exp(-t / (dur * 0.6)) * np.minimum(1, t / 0.002)).astype(np.float32)


def erhu(f, dur, vib=5.5, level=1.0, bend=0.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    vdepth = 0.012 * np.minimum(1, t / 0.35)
    fr = f * (1 + vdepth * np.sin(2 * np.pi * vib * t)) * (1 + bend * np.exp(-t / 0.08))
    ph = np.cumsum(fr) / SR
    x = 2 * (ph % 1.0) - 1
    x = bpf(x.astype(np.float32), 350, 3800) + bpf(x.astype(np.float32), 900, 1300) * 0.8
    a = min(0.18, dur * 0.3)
    e = np.minimum(1, t / a) * np.minimum(1, (dur - t) / min(0.25, dur * 0.3))
    bow = bpf(noise(n), 1500, 5000) * 0.04
    return ((x + bow) * e * level).astype(np.float32)


def dizi(f, dur, level=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    fr = f * (1 + 0.008 * np.sin(2 * np.pi * 5 * t) * np.minimum(1, t / 0.3))
    ph = np.cumsum(fr) / SR
    x = np.sin(2 * np.pi * ph) + 0.25 * np.sin(4 * np.pi * ph) + 0.1 * np.sin(6 * np.pi * ph)
    breath = bpf(noise(n), f * 2, min(f * 6, 16000)) * 0.12
    e = np.minimum(1, t / 0.06) * np.minimum(1, (dur - t) / min(0.15, dur * 0.3))
    return ((x + breath) * e * level * 0.6).astype(np.float32)


def padv(freqs, dur, cutoff=1200, level=0.2, detune=0.004):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for f in freqs:
        for d in (-detune, 0, detune):
            x += (2 * ((f * (1 + d) * t) % 1.0) - 1).astype(np.float32)
    x = lp(x / (len(freqs) * 3), cutoff)
    e = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    return (x * e * level).astype(np.float32)


def taiko(level=1.0, big=False):
    n = int(1.2 * SR)
    x = sweep(110 if big else 150, 45, 1.2, 0.3) * env(n, 0.002, 0.35 if big else 0.2)
    x += lp(noise(n), 500) * env(n, 0.001, 0.04) * 0.6
    return (x * level).astype(np.float32)


def woodblock(level=0.5):
    return (tone(900, 0.2, ((1, 1), (2.3, .3)), 0.04) * level).astype(np.float32)


def gong(level=0.6, dur=6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t * (1 + 0.002 * np.sin(2 * np.pi * 0.7 * t))) * np.exp(-t / dl)
            for f, a, dl in ((90, 1, 3.0), (143, .6, 2.5), (211, .5, 2.0), (287, .4, 1.5), (412, .3, 1.0)))
    x *= np.minimum(1, t / 0.15)
    return (x * level / 2).astype(np.float32)


def movavg(x, k):
    k = max(1, int(k))
    c = np.cumsum(np.concatenate([np.zeros(1, np.float64), x.astype(np.float64)]))
    y = (c[k:] - c[:-k]) / k
    pad = len(x) - len(y)
    return np.pad(y, (pad // 2, pad - pad // 2), mode="edge").astype(np.float32)


def put(buf, x, t, g=1.0):
    s = int(t * SR)
    if s >= len(buf) or s + len(x) <= 0:
        return
    if s < 0:
        x, s = x[-s:], 0
    k = min(len(x), len(buf) - s)
    buf[s:s + k] += x[:k] * g


LAMP = ["A4", "G4", "F4", "D4", "C4", "D4"]           # the Lamp motif (minor)
LAMP_MAJ = ["A4", "F#4", "E4", "D4", "B3", "D4"]      # family variant
MINOR_CH = [["D3", "A3", "F4"], ["Bb2", "F3", "D4"], ["C3", "G3", "E4"], ["A2", "E3", "C4"]]
MAJOR_CH = [["D3", "A3", "F#4"], ["B2", "F#3", "D4"], ["G2", "D3", "B3"], ["A2", "E3", "C#4"]]
PENTA_MIN = ["D", "F", "G", "A", "C"]
PENTA_MAJ = ["D", "E", "F#", "A", "B"]


def chords(buf, dur, prog, bar, cutoff, level, start=0.0):
    t = start
    i = 0
    while t < dur:
        put(buf, padv([hz(n) for n in prog[i % len(prog)]], bar + 0.8, cutoff, level), t)
        t += bar
        i += 1


def arps(buf, dur, prog, bpm, level, octave_up=True, start=0.0, bright=0.6):
    step = 60 / bpm / 2
    t, i = start, 0
    while t < dur:
        ch = prog[int(t / (step * 8)) % len(prog)]
        notes = [hz(n) * (2 if octave_up else 1) for n in ch] + [hz(ch[1]) * 4 if octave_up else hz(ch[1]) * 2]
        put(buf, ks_pluck(notes[i % 4], 1.4, bright), t, level * (1 if i % 4 == 0 else 0.7))
        t += step
        i += 1


def melody(buf, notes, t0, beat, inst="erhu", level=0.5, octave=0):
    t = t0
    for j, nm in enumerate(notes):
        d = beat * (2 if j == len(notes) - 1 else 1)
        f = hz(nm) * 2 ** octave
        x = erhu(f, d * 1.05, level=level, bend=-0.03) if inst == "erhu" else dizi(f, d * 1.05, level=level)
        put(buf, x, t)
        t += d
    return t


def drums_pattern(buf, dur, bpm, pattern, level, start=0.0):
    beat = 60 / bpm
    t, i = start, 0
    pats = {"battle": [1, 0, .5, 0, 1, .5, 0, .7], "pulse": [1, 0, 0, 0, .6, 0, 0, 0],
            "final": [1, .4, .7, .4, 1, .6, .8, 1], "heart": [1, .6, 0, 0, 0, 0, 0, 0]}[pattern]
    while t < dur:
        a = pats[i % 8]
        if a:
            put(buf, taiko(a * level, big=(i % 8 == 0)), t)
        t += beat / 2
        i += 1


def ostinato_low(buf, dur, bpm, notes, level):
    step = 60 / bpm / 2
    t, i = 0, 0
    while t < dur:
        f = hz(notes[i % len(notes)])
        n = int(step * 0.95 * SR)
        tt = np.arange(n) / SR
        x = (2 * ((f * tt) % 1) - 1) * np.exp(-tt / 0.15)
        put(buf, lp(x.astype(np.float32), 1100) * level, t)
        t += step
        i += 1


def music_for(mood, dur, seed=0):
    n = int(dur * SR) + SR
    b = np.zeros(n, np.float32)
    rng = np.random.default_rng(seed)
    if mood in ("none",):
        return b[:int(dur * SR)]
    if mood == "hook":
        put(b, gong(0.7, 8), 0.0)
        chords(b, dur, [["D2", "A2", "D3"], ["Bb1", "F2", "D3"]], 6, 500, 0.35)
        drums_pattern(b, dur, 60, "heart", 0.5)
        melody(b, LAMP, 2.0, 1.6, "erhu", 0.32)
        put(b, sfx_misc("riser") * 0.4, max(0, dur - 3.2))
    elif mood == "system":
        chords(b, dur, MAJOR_CH, 4, 1500, 0.12)
        arps(b, dur, MAJOR_CH, 92, 0.11, bright=0.8)
        for k in range(int(dur / 5)):
            put(b, tone(hz("D6") * rng.choice([1, 1.25, 1.5]), 1.5, ((1, 1), (2.01, .2)), 0.5) * 0.05, 1 + k * 5)
    elif mood == "family":
        chords(b, dur, MAJOR_CH, 4.5, 1300, 0.12)
        arps(b, dur, MAJOR_CH, 76, 0.13, bright=0.55)
        t = 3.0
        while t < dur - 6:
            t = melody(b, LAMP_MAJ, t, 0.95, "dizi", 0.18) + 6.0
    elif mood == "villain_light":
        chords(b, dur, MINOR_CH, 4, 700, 0.12)
        step = 60 / 100
        t, i = 0, 0
        while t < dur:
            nm = ["D3", "F3", "A3", "G#3", "A3", "F3", "D3", "C#3"][i % 8]
            put(b, ks_pluck(hz(nm), 0.5, 0.3, 0.99), t, 0.25)
            if i % 2 == 0:
                put(b, woodblock(0.12), t)
            t += step / 2
            i += 1
    elif mood == "mystery":
        chords(b, dur, [["D3", "A3", "E4"], ["Bb2", "F3", "C4"]], 6, 900, 0.12)
        t = 1.0
        while t < dur:
            put(b, ks_pluck(hz(rng.choice(["D5", "A5", "E5", "F5", "C6"])), 2.5, 0.9), t, 0.08)
            t += rng.uniform(1.2, 2.6)
        t = 4.0
        while t < dur - 4:
            put(b, dizi(hz(rng.choice(["A4", "G4", "D5", "F4"])), 2.2, 0.12), t)
            t += rng.uniform(6, 10)
    elif mood == "tension":
        chords(b, dur, [["D2", "A2", "Eb3"], ["D2", "Ab2", "D3"]], 3, 600, 0.18)
        ostinato_low(b, dur, 116, ["D2", "D2", "Eb2", "D2"], 0.2)
        k = 0
        while k * 0.517 < dur:
            put(b, woodblock(0.08), k * 0.517)
            k += 1
        put(b, sfx_misc("riser") * 0.35, max(0, dur - 3.2))
    elif mood in ("fight", "boss"):
        return music_for({"fight": "battle", "boss": "battle_final"}[mood], dur, seed)
    elif mood == "journey":
        chords(b, dur, MAJOR_CH, 4, 1500, 0.12)
        drums_pattern(b, dur, 96, "pulse", 0.25)
        t = 2.0
        while t < dur - 6:
            t = melody(b, LAMP_MAJ, t, 0.8, "dizi", 0.2) + 3.0
    elif mood == "lament":
        chords(b, dur, [["D3", "A3", "F4"], ["Bb2", "F3", "D4"]], 7, 800, 0.1)
        t = 1.5
        while t < dur - 5:
            t = melody(b, LAMP, t, 1.9, "erhu", 0.2) + 4.0
    elif mood in ("battle", "battle_dark", "battle_final"):
        bpm = {"battle": 138, "battle_dark": 120, "battle_final": 144}[mood]
        prog = MINOR_CH
        chords(b, dur, prog, 60 / bpm * 8, 900 if mood != "battle_dark" else 450, 0.17)
        ostinato_low(b, dur, bpm, ["D2", "D3", "D2", "F2", "D2", "C3", "D2", "A2"], 0.22)
        drums_pattern(b, dur, bpm, "final" if mood == "battle_final" else "battle", 0.55)
        beat = 60 / bpm
        t = 4 * beat
        while t < dur - 8:
            t = melody(b, LAMP, t, beat * 2, "erhu", 0.22 if mood != "battle_dark" else 0.12, 0) + beat * 8
        if mood == "battle_final":
            k = 0
            while k * 16 * beat < dur:
                put(b, gong(0.45, 6), k * 16 * beat)
                k += 1
            # choir swell layer that grows over the fight
            m = len(b)
            grow = np.linspace(0.2, 1.0, m) ** 1.5
            ch = np.zeros(m, np.float32)
            chords(ch, dur, [["D3", "A3", "D4", "F4"], ["Bb2", "F3", "Bb3", "D4"], ["C3", "G3", "C4", "E4"],
                             ["A2", "E3", "A3", "C#4"]], beat * 8, 1800, 0.12)
            b += bpf(ch, 300, 2500) * grow * 1.4
        if mood == "battle_dark":
            b = lp(b, 1400) * 1.3
    elif mood == "villain":
        put(b, gong(0.6, 8), 0.2)
        chords(b, dur, [["D2", "A2", "D3", "F3"], ["C#2", "G#2", "C#3", "E3"], ["C2", "G2", "C3", "Eb3"]], 5, 600, 0.26)
        t = 2.5
        while t < dur:
            put(b, erhu(hz(rng.choice(["D3", "Eb3", "A2"])), 2.0, vib=4, level=0.12), t)
            t += 5.0
    elif mood == "resolve":
        chords(b, dur, [["D3", "A3", "F4"], ["Bb2", "F3", "D4"], ["F2", "C3", "A3"], ["C3", "G3", "E4"]], 5, 1100, 0.14)
        arps(b, dur, MINOR_CH, 60, 0.08, bright=0.4)
        melody(b, LAMP, 3.0, 1.4, "erhu", 0.2)
        if dur > 30:
            melody(b, LAMP_MAJ, dur * 0.55, 1.4, "erhu", 0.18, -0)
    elif mood == "cliff":
        chords(b, dur, [["D2", "A2", "D3"], ["Eb2", "Bb2", "Eb3"]], 6, 500, 0.2)
        t = 1.5
        for nm in LAMP + LAMP[:4]:
            put(b, ks_pluck(hz(nm) * 2, 2.5, 0.95), t, 0.12)
            t += 1.3
        put(b, sfx_misc("riser") * 0.5, max(0, dur - 4.0))
    elif mood == "endcard":
        bpm = 120
        drums_pattern(b, dur, bpm, "battle", 0.45)
        chords(b, dur, MINOR_CH, 2, 1000, 0.17)
        melody(b, LAMP, 0.5, 0.5, "erhu", 0.3)
        put(b, gong(0.5, 6), 0.0)
    return b[:int(dur * SR)]


# ───────────────────────────── 6. ambience ─────────────────────────────
AMB_ALIAS = {"mountain_wind": "mountain_day", "night_rain": "rain_yard", "night_calm": "night_roof",
             "dawn_calm": "interior_dawn", "teahouse": "interior_day"}
CROWDED = {"arena_wind": 0.10, "arena_dusk": 0.06, "hall_crowd": 0.14, "market": 0.12}


def ambience(kind, dur):
    n = int(dur * SR)
    if kind == "none":
        return np.zeros(n, np.float32)
    if kind in CROWDED:
        base = ambience("mountain_day" if kind != "hall_crowd" else "interior_day", dur)
        crowd = lp(bpf(noise(n), 250, 2200), 1200) * (0.8 + 0.2 * np.sin(np.linspace(0, dur / 2.5, n)))
        return (base + crowd * CROWDED[kind]).astype(np.float32)
    if kind in AMB_ALIAS:
        x = ambience(AMB_ALIAS[kind], dur)
        if kind == "teahouse":
            x = x + bpf(noise(n), 1500, 7000) * 0.04
        return x
    x = np.zeros(n, np.float32)
    if kind in ("storm_sea", "flood_night"):
        x += lp(noise(n), 700) * 0.5 + bpf(noise(n), 2000, 8000) * 0.12   # rain + surf
        x *= 0.7 + 0.3 * np.sin(np.linspace(0, dur / 3, n))
    elif kind in ("interior_dawn", "interior_day", "interior_dusk"):
        x += lp(noise(n), 300) * 0.05
        for i in range(int(dur / 3)):
            put(x, sfx_crackle(0.6) * 0.03, RNG.uniform(0, dur))
        if kind != "interior_dusk":
            for i in range(int(dur / 4)):
                k = int(0.12 * SR)
                put(x, sweep(RNG.uniform(3000, 4000), RNG.uniform(4500, 5500), 0.12) * env(k, .005, .04) * 0.03,
                    RNG.uniform(0, dur))
    elif kind == "mountain_day":
        x += bpf(noise(n), 200, 900) * 0.1 * (0.6 + 0.4 * np.sin(np.linspace(0, dur / 4, n)))
        for i in range(int(dur / 2.5)):
            k = int(0.12 * SR)
            put(x, sweep(RNG.uniform(3000, 4000), RNG.uniform(4500, 6000), 0.12) * env(k, .005, .04) * 0.05,
                RNG.uniform(0, dur))
    elif kind in ("night_roof", "night_mist", "night_corridor"):
        x += bpf(noise(n), 150, 600) * 0.05
        t = 0.0
        while t < dur:     # crickets
            k = int(0.05 * SR)
            put(x, tone(4300, 0.05, decay=0.02) * 0.025, t)
            t += RNG.uniform(0.15, 0.6)
    elif kind in ("cave_water", "temple_water", "hall_flood"):
        x += lp(noise(n), 200) * 0.12
        t = 0.0
        while t < dur:
            put(x, sfx_water("drip") * 0.12, t)
            t += RNG.uniform(0.7, 2.5)
        if kind == "hall_flood":
            x += lp(noise(n), 600) * 0.12
    elif kind == "rain_yard":
        x += bpf(noise(n), 1500, 7000) * 0.12 + lp(noise(n), 500) * 0.18
        x *= 0.8 + 0.2 * np.sin(np.linspace(0, dur / 5, n))
    elif kind == "carriage":
        x += lp(noise(n), 250) * 0.15 * (0.8 + 0.2 * np.sin(np.linspace(0, dur * 9, n)))
    elif kind == "dawn_after":
        x += bpf(noise(n), 200, 900) * 0.05
        t = 0.0
        while t < dur:
            put(x, sfx_water("drip") * 0.05, t)
            t += RNG.uniform(1.5, 4)
    f = int(1.0 * SR)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x


# ───────────────────────────── 7. mix ─────────────────────────────
def mix(tl, data):
    total = tl["total"]
    n = int((total + 1) * SR)
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    amb = np.zeros(n, np.float32)
    mus = np.zeros(n, np.float32)
    for ln in tl["lines"]:
        if ln["speaker"] != "none":
            put(voice, read_wav(VOX / f"{ln['id']}.wav"), ln["start"])
        if ln.get("chime_at") is not None:
            put(fx, sfx_chime(0.5), ln["chime_at"], 0.8)
        for s in ln["sfx"]:
            if s == "silence":
                continue
            x = sfx(s)
            if x is None:
                print("  ! missing sfx", s)
                continue
            t0 = ln["start"] - SFX_BEFORE.get(s, 0.0) - (0.05 if s.startswith("impact") else 0)
            if s == "thud":
                t0 += 0.6 * ln["sfx"][:ln["sfx"].index(s)].count("thud") if False else 0
            put(fx, x, max(0, t0), SFX_GAIN.get(s, 0.85))
        # repeated thuds (three bows)
        if ln["sfx"].count("thud") > 1:
            for k in range(1, ln["sfx"].count("thud")):
                put(fx, sfx("thud"), ln["start"] + 0.75 * k, 0.8)
    # ambience + music per scene, with crossfades
    for i, sc in enumerate(tl["scenes"]):
        a, bnd = sc["start"], sc["end"]
        dur = bnd - a + 1.5
        put(amb, ambience(sc["ambience"], dur), a)
        m = music_for(sc["music"], dur, seed=i)
        fade = int(1.2 * SR)
        if len(m) > 2 * fade:
            m[:fade] *= np.linspace(0, 1, fade) if i else 1
            m[-fade:] *= np.linspace(1, 0, fade)
        put(mus, m, a)
    # silence device: dip music under 'silence' beats
    g = np.ones(n, np.float32)
    for ln in tl["lines"]:
        if "silence" in ln["sfx"]:
            s, e = int((ln["start"] - 0.1) * SR), int((ln["end"] + 0.2) * SR)
            g[max(0, s):e] = 0.04
    cut = [ln for ln in tl["lines"] if ln["v"] == "black"]
    for ln in cut:
        g[int(ln["start"] * SR):int(ln["end"] * SR)] = 0.0
    k = int(0.15 * SR)
    g = movavg(g, k).astype(np.float32)
    # ducking from voice envelope
    hop = int(0.02 * SR)
    venv = np.sqrt(movavg(voice ** 2, hop))
    duck = 1 - 0.62 * np.clip(venv / 0.08, 0, 1)
    k = int(0.25 * SR)
    duck = movavg(duck, k).astype(np.float32)
    mus = mus * duck * g
    amb = amb * (1 - 0.35 * (1 - duck)) * np.maximum(g, 0.6)
    mix_l = voice * 1.0 + fx * 0.7 + mus * 0.55 + amb * 0.45
    # light stereo: music/amb decorrelated
    d = int(0.011 * SR)
    mus_r = np.concatenate([np.zeros(d, np.float32), mus[:-d]])
    amb_r = np.concatenate([amb[d:], np.zeros(d, np.float32)])
    left = voice + fx * 0.7 + mus * 0.55 + amb * 0.45
    right = voice + fx * 0.7 + mus_r * 0.55 + amb_r * 0.45
    st = np.stack([left, right], 1)
    write_wav(AUDIO / "voice.wav", voice)
    write_wav(AUDIO / "music.wav", np.stack([mus, mus_r], 1) * 0.55)
    write_wav(AUDIO / "fxamb.wav", np.stack([fx * 0.7 + amb * 0.45, fx * 0.7 + amb_r * 0.45], 1))
    write_wav(AUDIO / "mix_raw.wav", st)
    del mix_l
    return AUDIO / "mix_raw.wav"


def master(inp, out):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false", "-ar", str(SR),
                    "-c:a", "pcm_s24le", str(out)], check=True)


def main():
    data = json.loads((SCRIPT / "script.json").read_text())
    meta = synth_lines(data["lines"])
    tl = build_timeline(data, meta)
    (AUDIO / "timeline.json").write_text(json.dumps(tl, indent=1))
    print(f"total {tl['total'] / 60:.2f} min")
    for s in tl["scenes"]:
        print(f"  {s['scene']:<5} {s['start'] / 60:5.2f}–{s['end'] / 60:5.2f}  {(s['end'] - s['start']):6.1f}s  {s['title']}")
    if "--timeline" in sys.argv:
        return
    raw = mix(tl, data)
    master(raw, AUDIO / "mix_master.wav")
    print("MIX_DONE")


if __name__ == "__main__":
    main()
