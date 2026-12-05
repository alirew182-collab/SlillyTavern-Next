"""Casting, local TTS (Kokoro, Piper fallback, ElevenLabs overrides) and voice FX chains."""
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from pedalboard import (Bitcrush, Chorus, Compressor, Delay, Gain, HighpassFilter,
                        HighShelfFilter, LowpassFilter, LowShelfFilter, Pedalboard,
                        PeakFilter, PitchShift, Reverb)

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "assets" / "models"
OVERRIDES = ROOT / "assets" / "voice"
SR = 48000

# speaker -> (kokoro voice, speed, lang)
CAST = {
    "Kai": ("am_michael", 1.05, "en-us"),
    "Kai_inner": ("am_michael", 1.05, "en-us"),
    "Lucien": ("am_puck", 1.0, "en-us"),
    "Varn": ("bm_george", 0.88, "en-gb"),
    "Elsa": ("bf_emma", 0.98, "en-gb"),
    "Tobias": ("am_eric", 1.0, "en-us"),
    "System": ("af_nicole", 0.95, "en-us"),
    "Guard": ("am_onyx", 1.0, "en-us"),
    "Editor": ("am_eric", 0.97, "en-us"),
    "Mira": ("af_bella", 1.0, "en-us"),
    "Seren": ("af_sarah", 1.0, "en-us"),
    "Corvin": ("bm_lewis", 0.9, "en-gb"),
    "Dorian": ("am_liam", 1.03, "en-us"),
    "Finn": ("am_echo", 1.06, "en-us"),
    "Hollow": ("am_onyx", 0.86, "en-us"),
    "HollowKing": ("bm_george", 0.8, "en-gb"),
    "Aria": ("af_kore", 0.98, "en-us"),
    "Rook": ("am_fenrir", 1.05, "en-us"),
    "Celia": ("bf_isabella", 0.97, "en-gb"),
    "Cassius": ("bm_daniel", 0.96, "en-gb"),
    "Bram": ("am_onyx", 0.9, "en-us"),
    "Hal": ("bm_fable", 0.88, "en-gb"),
    "Pip": ("af_sky", 1.06, "en-us"),
    "Odile": ("bf_alice", 0.9, "en-gb"),
    "Vesper": ("bf_lily", 0.88, "en-gb"),
    "DraftLucien": ("am_puck", 0.94, "en-us"),
    "Queen": ("bf_lily", 0.93, "en-gb"),
    "Author": ("af_heart", 0.97, "en-us"),
    "Mum": ("bf_alice", 0.9, "en-gb"),
}

# emotion -> speed multiplier (fear faster, threat slower)
EMO_SPEED = {"panic": 1.08, "urgent": 1.06, "fear": 1.07, "shout": 1.02, "threat": 0.92,
             "dread": 0.95, "cold": 0.96, "quiet": 0.95, "command": 0.93, "shaken": 0.92,
             "serious": 0.97}


@lru_cache(maxsize=1)
def kokoro():
    from kokoro_onnx import Kokoro
    return Kokoro(str(MODELS / "kokoro-v1.0.onnx"), str(MODELS / "voices-v1.0.bin"))


def resample(x, sr_in, sr_out=SR):
    if sr_in == sr_out:
        return x.astype(np.float32)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr_in), "-ac", "1",
                          "-i", "-", "-af", "aresample=resampler=soxr", "-ar", str(sr_out),
                          "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(),
                         capture_output=True).stdout
    return np.frombuffer(pcm, np.float32).copy()


def decode(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(pcm, np.float32).copy()


def trim(x, thr_db=-48, pre=0.02, post=0.05):
    hop = int(0.01 * SR)
    env = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, mode="same"))
    idx = np.flatnonzero(env > 10 ** (thr_db / 20))
    if not len(idx):
        return x
    a = max(0, idx[0] - int(pre * SR))
    b = min(len(x), idx[-1] + int(post * SR))
    y = x[a:b].copy()
    f = int(0.008 * SR)
    y[:f] *= np.linspace(0, 1, f)
    y[-f:] *= np.linspace(1, 0, f)
    return y


def tts_text(text):
    """Small text fixes for the TTS (pronunciation, em-dash cut-offs)."""
    t = text.replace("—", "... ").replace("Varn", "Varn").replace("Mira", "Meera")
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def synth_raw(line_id, speaker, text, emotion="neutral"):
    """Dry voice at 48 kHz. ElevenLabs/user recordings in assets/voice/<id>.* win."""
    for ext in (".wav", ".mp3", ".flac", ".m4a"):
        f = OVERRIDES / f"{line_id}{ext}"
        if f.exists():
            return trim(decode(f)), "override"
    voice, speed, lang = CAST.get(speaker, CAST["Kai"])
    speed = speed * EMO_SPEED.get(emotion, 1.0)
    samples, sr = kokoro().create(tts_text(text), voice=voice, speed=speed, lang=lang)
    return trim(resample(np.asarray(samples, np.float32), sr)), "kokoro"


# ---------------------------------------------------------------------------
# FX chains (pedalboard)
# ---------------------------------------------------------------------------
def _deess(x, lo=6000, hi=8000, thresh_db=-30, max_cut_db=8):
    """Dynamic de-esser: duck only the 6–8 kHz band when it gets hot."""
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, [lo, hi], btype="band", fs=SR, output="sos")
    band = sosfiltfilt(sos, x)
    k = int(0.004 * SR)
    env = np.sqrt(np.convolve(band ** 2, np.ones(k) / k, mode="same")) + 1e-9
    over = np.clip(20 * np.log10(env) - thresh_db, 0, max_cut_db)
    g = 10 ** (-over / 20)
    return (x - band + band * g).astype(np.float32)


BASE = [HighpassFilter(80), Compressor(threshold_db=-20, ratio=3, attack_ms=6, release_ms=120)]


def chain_for(speaker):
    if speaker == "Varn":
        return Pedalboard([PitchShift(-2), *BASE, LowShelfFilter(120, 3.0),
                           PeakFilter(3000, 1.5, 1.0),
                           Reverb(room_size=0.75, damping=0.7, wet_level=0.2, dry_level=0.9,
                                  width=0.6)])
    if speaker == "System":
        return Pedalboard([HighpassFilter(300), LowpassFilter(4000), *BASE[1:],
                           Chorus(rate_hz=1.4, depth=0.25, mix=0.35),
                           Bitcrush(bit_depth=9),
                           Delay(delay_seconds=0.015, feedback=0.0, mix=0.35),
                           Reverb(room_size=0.3, wet_level=0.08, dry_level=1.0)])
    if speaker == "Editor":     # Tobias's voice, but wrong: lower, doubled, cold room
        return Pedalboard([PitchShift(-1.5), *BASE, Chorus(rate_hz=0.6, depth=0.15, mix=0.25),
                           Delay(delay_seconds=0.021, feedback=0.0, mix=0.25),
                           Reverb(room_size=0.6, damping=0.5, wet_level=0.16, dry_level=0.9)])
    if speaker == "DraftLucien":     # Lucien's voice, written first: lower, doubled, paper-dry
        return Pedalboard([PitchShift(-1.5), *BASE, Chorus(rate_hz=0.8, depth=0.2, mix=0.3),
                           Delay(delay_seconds=0.025, feedback=0.0, mix=0.28),
                           Reverb(room_size=0.65, damping=0.5, wet_level=0.18, dry_level=0.9)])
    if speaker == "HollowKing":     # a king made of every deleted draft: low, wide, many voices at once
        return Pedalboard([PitchShift(-3), *BASE, Bitcrush(bit_depth=9), Chorus(rate_hz=0.6, depth=0.35, mix=0.45),
                           Delay(delay_seconds=0.045, feedback=0.25, mix=0.3),
                           Reverb(room_size=0.9, damping=0.4, wet_level=0.26, dry_level=0.85, width=1.0)])
    if speaker == "Hollow":     # paper-dry, inhuman: pitched down, crushed, doubled
        return Pedalboard([PitchShift(-4), *BASE, Bitcrush(bit_depth=7), Chorus(rate_hz=3.0, depth=0.3, mix=0.4),
                           Delay(delay_seconds=0.033, feedback=0.2, mix=0.3),
                           Reverb(room_size=0.7, damping=0.4, wet_level=0.2, dry_level=0.85)])
    if speaker == "Vesper":     # older witch: a little lower, big round stone archive
        return Pedalboard([PitchShift(-2.2), *BASE, LowShelfFilter(180, 2.0), PeakFilter(2800, 1.5, 1.0),
                           Reverb(room_size=0.82, damping=0.55, wet_level=0.2, dry_level=0.9, width=0.8)])
    if speaker in ("Author", "Mum"):     # the other side: small flat / soup shop, close and dry
        return Pedalboard([*BASE, LowShelfFilter(150, 1.0), PeakFilter(3000, 1.2, 1.0),
                           Reverb(room_size=0.12, damping=0.8, wet_level=0.05, dry_level=1.0)])
    if speaker == "Kai_inner":
        return Pedalboard([*BASE, LowShelfFilter(160, 1.5), PeakFilter(3500, 1.5, 1.0),
                           Reverb(room_size=0.15, damping=0.8, wet_level=0.04, dry_level=1.0)])
    # spoken aloud in a stone manor: short room
    return Pedalboard([*BASE, PeakFilter(3200, 1.2, 1.0), HighShelfFilter(9000, -1.5),
                       Reverb(room_size=0.28, damping=0.6, wet_level=0.10, dry_level=0.95)])


def process(x, speaker):
    y = chain_for(speaker)(x[None, :].astype(np.float32), SR)[0]
    y = _deess(y)
    peak = np.abs(y).max() + 1e-9
    return (y / peak * 0.7).astype(np.float32)


def system_chime(level=0.35):
    """Clean 'UI' chime that precedes System lines (two glassy partials)."""
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    env = np.exp(-t / 0.12) * np.minimum(1, t / 0.004)
    tone = (np.sin(2 * np.pi * 1568 * t) + 0.6 * np.sin(2 * np.pi * 2349 * t) +
            0.25 * np.sin(2 * np.pi * 3136 * t)) * env
    tone[int(0.07 * SR):] += (np.sin(2 * np.pi * 2093 * t[:n - int(0.07 * SR)]) * 0.7 *
                              env[:n - int(0.07 * SR)])
    return (tone / np.abs(tone).max() * level).astype(np.float32)


def stutter(x, slices=6, seg=0.07):
    """Glitch-cut for the final red System lines: repeat the first syllable."""
    k = int(seg * SR)
    head = x[:k]
    rep = np.concatenate([head * (0.9 if i % 2 else 1.0) for i in range(slices)])
    return np.concatenate([rep, x]).astype(np.float32)
