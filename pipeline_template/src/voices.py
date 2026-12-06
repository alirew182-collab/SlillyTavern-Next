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
    "Narrator": ("bm_george", 0.95, "en-gb"),
    "Hero": ("am_michael", 1.05, "en-us"),
    "Hero_inner": ("am_michael", 1.05, "en-us"),
    "System": ("af_sky", 0.95, "en-us"),
}
# Kokoro voices: af_heart af_bella af_nicole af_sarah af_sky af_kore bf_emma bf_alice bf_lily bf_isabella
#                am_michael am_puck am_eric am_liam am_echo am_onyx am_fenrir bm_george bm_lewis bm_daniel bm_fable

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
    t = text.replace("—", "... ")
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def synth_raw(line_id, speaker, text, emotion="neutral"):
    """Dry voice at 48 kHz. ElevenLabs/user recordings in assets/voice/<id>.* win."""
    for ext in (".wav", ".mp3", ".flac", ".m4a"):
        f = OVERRIDES / f"{line_id}{ext}"
        if f.exists():
            return trim(decode(f)), "override"
    voice, speed, lang = CAST.get(speaker, CAST["Hero"])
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
    if speaker == "System":      # game-UI voice: band-limited, chorus, light bitcrush
        return Pedalboard([HighpassFilter(300), LowpassFilter(4000), *BASE[1:],
                           Chorus(rate_hz=1.4, depth=0.25, mix=0.35),
                           Bitcrush(bit_depth=9),
                           Delay(delay_seconds=0.015, feedback=0.0, mix=0.35),
                           Reverb(room_size=0.3, wet_level=0.08, dry_level=1.0)])
    if speaker.endswith("_monster"):     # inhuman: pitched down, crushed, doubled
        return Pedalboard([PitchShift(-4), *BASE, Bitcrush(bit_depth=7), Chorus(rate_hz=3.0, depth=0.3, mix=0.4),
                           Delay(delay_seconds=0.033, feedback=0.2, mix=0.3),
                           Reverb(room_size=0.7, damping=0.4, wet_level=0.2, dry_level=0.85)])
    if speaker.endswith("_inner") or speaker == "Narrator":     # close, dry, warm
        return Pedalboard([*BASE, LowShelfFilter(160, 1.5), PeakFilter(3500, 1.5, 1.0),
                           Reverb(room_size=0.15, damping=0.8, wet_level=0.04, dry_level=1.0)])
    # spoken aloud: short room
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
    """Glitch-cut: repeat the first syllable."""
    k = int(seg * SR)
    head = x[:k]
    rep = np.concatenate([head * (0.9 if i % 2 else 1.0) for i in range(slices)])
    return np.concatenate([rep, x]).astype(np.float32)
