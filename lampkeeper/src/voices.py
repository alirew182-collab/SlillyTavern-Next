"""Casting, local TTS (Kokoro) and per-character voice FX.  Reusable for every episode.

Voice bible (keep identical across episodes):
  Narrator  am_onyx  0.92  deep, close, dry        = adult Ren (31) telling the story
  OldRen    am_onyx  0.88  same voice, hoarse      (past life, on the Moon Altar)
  Ren       am_michael 1.00 young, clipped, quiet
  System    af_bella 1.02  bright customer-service + paper-lantern shimmer (chorus, slap delay, bell)
  SystemLan bf_emma  0.95  the System slipping into Lan's voice (glitch)
  Lan       bf_emma  0.98  firm British, warm
  Jun       am_puck  1.08  fast, theatrical
  Tao       bm_lewis 0.95  soft British
  Feng      bm_fable 0.98  posh sneer
  YinYu     bf_lily  0.95  quiet, amused, airy
  YanShu    bm_george 0.86 velvet, slow, pitched down 1 st, cathedral tail
  WuShen    am_fenrir 0.86 gravel, pitched down 2 st
  Eel       am_echo  1.02  hissing whisper, pitched up, wet
User recordings / ElevenLabs takes in assets/voice/<line_id>.wav replace synthesis.
"""
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from pedalboard import (Chorus, Compressor, Delay, Distortion, Gain, HighpassFilter, HighShelfFilter,
                        LowpassFilter, LowShelfFilter, Pedalboard, PeakFilter, PitchShift, Reverb)

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "assets" / "models"
OVERRIDES = ROOT / "assets" / "voice"
SR = 48000

CAST = {
    "Narrator": ("am_onyx", 0.82, "en-us"),
    "OldRen": ("am_onyx", 0.8, "en-us"),
    "Ren": ("am_michael", 0.92, "en-us"),
    "System": ("af_bella", 0.98, "en-us"),
    "SystemLan": ("bf_emma", 0.92, "en-gb"),
    "Lan": ("bf_emma", 0.9, "en-gb"),
    "Jun": ("am_puck", 1.0, "en-us"),
    "Tao": ("bm_lewis", 0.9, "en-gb"),
    "Feng": ("bm_fable", 0.95, "en-gb"),
    "YinYu": ("bf_lily", 0.9, "en-gb"),
    "YanShu": ("bm_george", 0.8, "en-gb"),
    "WuShen": ("am_fenrir", 0.85, "en-us"),
    "Eel": ("am_echo", 0.95, "en-us"),
    "Servant": ("am_eric", 1.05, "en-us"),
    "JinHao": ("bm_daniel", 1.0, "en-gb"),
    "MoLing": ("af_nicole", 0.86, "en-us"),
    "Kid": ("af_sky", 1.08, "en-us"),
    "Patriarch": ("am_adam", 0.84, "en-us"),
    "GuShan": ("am_liam", 1.0, "en-us"),
    "Mother": ("bf_isabella", 0.84, "en-gb"),
    "AhMei": ("af_heart", 1.04, "en-us"),
    "PeiLang": ("bm_daniel", 1.02, "en-gb"),
    "Boatman": ("am_santa", 0.9, "en-us"),
    "SuQing": ("bf_alice", 0.9, "en-gb"),
    "QiaoBai": ("am_liam", 1.02, "en-us"),
    "Gao": ("bm_daniel", 0.84, "en-gb"),
    "Announcer": ("am_eric", 1.0, "en-us"),
    "Ox": ("am_santa", 0.95, "en-us"),
    "Guard": ("am_adam", 0.98, "en-us"),
    "Cultist": ("am_echo", 0.88, "en-us"),
    "GaoTide": ("bm_daniel", 0.8, "en-gb"),
    "GuSheng": ("bm_george", 1.04, "en-gb"),
    "MoShou": ("am_santa", 0.8, "en-us"),
    "Registrar": ("bm_lewis", 0.8, "en-gb"),
    "Demon": ("bm_george", 0.8, "en-gb"),          # ep11: the Heavenly Demon, the name Heaven scraped out
    "SystemDemon": ("af_nova", 0.9, "en-us"),      # ep11: the rewritten System of the Forgotten Seat
    "YeHua": ("af_sarah", 0.88, "en-us"),          # ep11: Elder Ye Hua, Hidden Flame Sect (demonic)
    "HeiLang": ("am_eric", 1.02, "en-us"),         # ep11: Hei Lang, the Free Roads (unorthodox)
    "Nangong": ("bm_lewis", 1.06, "en-gb"),        # ep11: Young Master Nangong Che (orthodox)
    "Abbot": ("am_fenrir", 0.82, "en-us"),         # ep12: Abbot Kong Jian of Shaolin (gentle, slow; the sea bought his vote)
    "MeiRuyi": ("af_kore", 0.92, "en-us"),         # ep12: Sword Saint Mei Ruyi of Mount Hua (the respected enemy)
    "NangongAo": ("am_santa", 0.88, "en-us"),      # ep12: Lord Nangong Ao, Nangong Che's father
    "Auditor": ("af_aoede", 0.86, "en-us"),        # ep13: Auditor Heng Yue of the Court of the Ledger (fair, exact)
    "SongLian": ("am_echo", 1.04, "en-us"),        # ep13: Song Lian, the Pure Sword of Wudang (arrogant young master)
    "Scraper": ("af_river", 0.82, "en-us"),        # ep13: Heaven's Scrapers (blank masks)
    "Collector": ("bm_fable", 0.8, "en-gb"),       # ep14: Collector Wen, Heaven's bailiff (deep, unhurried, courteous)
    "Auctioneer": ("af_jessica", 1.08, "en-us"),   # ep14: Madam Qian, auctioneer of the Golden Ledger (fast, bright)
    "QianBao": ("am_puck", 1.1, "en-gb"),          # ep15: Qian Bao, heir of the Golden Ledger (posh, bratty, high)
}

EMO_SPEED = {"panic": 1.1, "urgent": 1.08, "fast": 1.12, "shout": 1.03, "scream": 1.0, "roar": 0.95,
             "cold": 0.95, "quiet": 0.95, "whisper": 0.9, "heavy": 0.92, "dread": 0.92, "weary": 0.9,
             "velvet": 0.95, "gravel": 0.95, "tired": 0.92, "broken": 0.88, "soft": 0.96, "warm": 0.97,
             "smug": 0.97, "posh": 0.97, "delighted": 1.06, "proud": 1.04, "sheepish": 1.02, "tiny": 0.95,
             "hoarse": 0.9, "glitch_soft": 0.9}
LOUD = {"shout", "scream", "roar", "panic", "command", "furious", "fierce"}
SOFT = {"whisper", "quiet", "muffled", "tiny", "weak", "glitch_soft", "broken"}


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


def trim(x, thr_db=-48, pre=0.02, post=0.06):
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


PRON = {"Bai Ren": "Bye Ren", "Hu Lan": "Hoo Lahn", "Yan Shu": "Yahn Shoo", "Wu Shen": "Woo Shen",
        "Feng Tai": "Fung Tie", "Ah-Mei": "Ah May", "Lu Jun": "Loo Joon", "Jun": "Joon", "Ren": "Ren",
        "taels": "tails", "dantian": "dan tee en", "qi": "chee", "Pei": "Pay", "Gao": "Gow", "Su": "Soo", "Qinghe": "Ching huh", "Qiao Bai": "Chyow Bye", "Qiao": "Chyow", "Gao Wen": "Gow Wen",
        "Jin Hao": "Jin How", "Mo Ling": "Mo Ling", "Xiao Bo": "Shyao Bo", "Moon-Dew": "Moon Dew", "Feng Wuji": "Fung Woo Jee", "Wuji": "Woo Jee", "Gu Shan": "Goo Shahn", "Tao Ming": "Tao Ming", "Mei-Lin": "May Lin", "Pei Lang": "Pay Lahng", "Willow Ferry": "Willow Ferry", "Mei-Lin": "May Lin", "Mo Shou": "Mo Show", "Shen Ji": "Shen Jee", "Ye Hua": "Yeh Hwah", "Hei Lang": "Hay Lahng", "Nangong Che": "Nahn gong Chuh", "Nangong Ao": "Nahn gong Ow", "Nangong": "Nahn gong", "Murim": "Moo rim", "Kong Jian": "Kong Jyen", "Mei Ruyi": "May Roo-ee", "Shaolin": "Shao lin", "Kunlun": "Koon loon", "Emei": "Uh may", "Wudang": "Woo dahng", "Song Lian": "Song Lyen", "Heng Yue": "Hung Yweh", "Ye Qing": "Yeh Ching", "Qian Bao": "Chyen Bao", "Qian": "Chyen", "Wen": "Wun", "Gao Chen": "Gow Chun", "Tianmo": "Tyen mo"}


def tts_text(text):
    t = text.replace("—", ", ").replace("...", ",")
    for a, b in PRON.items():
        t = re.sub(rf"\b{re.escape(a)}\b", b, t)
    t = t.replace("DESCENDS", "descends").replace("MASTER", "Master").replace("LAST CROSSING", "Last Crossing")
    t = t.replace("NINE HEAVENS THUNDER TALISMAN", "Nine Heavens Thunder Talisman")
    return re.sub(r"\s+", " ", t).strip()


def synth_raw(line_id, speaker, text, emotion="neutral"):
    for ext in (".wav", ".mp3", ".flac", ".m4a"):
        f = OVERRIDES / f"{line_id}{ext}"
        if f.exists():
            return trim(decode(f)), "override"
    voice, speed, lang = CAST.get(speaker, CAST["Ren"])
    speed = speed * EMO_SPEED.get(emotion, 1.0)
    samples, sr = kokoro().create(tts_text(text), voice=voice, speed=speed, lang=lang)
    return trim(resample(np.asarray(samples, np.float32), sr)), "kokoro"


def _deess(x, lo=6000, hi=8500, thresh_db=-30, max_cut_db=8):
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, [lo, hi], btype="band", fs=SR, output="sos")
    band = sosfiltfilt(sos, x)
    k = int(0.004 * SR)
    env = np.sqrt(np.convolve(band ** 2, np.ones(k) / k, mode="same")) + 1e-9
    over = np.clip(20 * np.log10(env) - thresh_db, 0, max_cut_db)
    return (x - band + band * 10 ** (-over / 20)).astype(np.float32)


COMP = Compressor(threshold_db=-20, ratio=3, attack_ms=6, release_ms=120)


def chain_for(speaker, emotion=""):
    if speaker == "System":
        return Pedalboard([HighpassFilter(220), PeakFilter(2800, 3, 1.0), HighShelfFilter(7000, 2.5), COMP,
                           Chorus(rate_hz=0.9, depth=0.18, mix=0.3), Delay(0.022, 0.0, 0.3),
                           Reverb(room_size=0.35, damping=0.3, wet_level=0.12, dry_level=1.0)])
    if speaker == "SystemLan":
        return Pedalboard([HighpassFilter(300), LowpassFilter(5000), COMP, Chorus(rate_hz=0.5, depth=0.3, mix=0.4),
                           Reverb(room_size=0.8, damping=0.3, wet_level=0.35, dry_level=0.8)])
    if speaker == "Narrator":
        return Pedalboard([HighpassFilter(60), COMP, LowShelfFilter(140, 2.5), PeakFilter(3000, 1.5, 1.0),
                           Reverb(room_size=0.12, damping=0.85, wet_level=0.035, dry_level=1.0)])
    if speaker == "OldRen":
        return Pedalboard([HighpassFilter(80), COMP, Distortion(6), LowpassFilter(6500), LowShelfFilter(150, 2),
                           Reverb(room_size=0.6, damping=0.5, wet_level=0.18, dry_level=0.9)])
    if speaker == "YanShu":
        return Pedalboard([PitchShift(-1), HighpassFilter(60), COMP, LowShelfFilter(150, 2),
                           Reverb(room_size=0.85, damping=0.4, wet_level=0.22, dry_level=0.9)])
    if speaker == "WuShen":
        return Pedalboard([PitchShift(-2), HighpassFilter(55), COMP, Distortion(4), LowShelfFilter(130, 3),
                           Reverb(room_size=0.45, damping=0.6, wet_level=0.12, dry_level=0.95)])
    if speaker == "MoLing":
        return Pedalboard([PitchShift(-1), HighpassFilter(140), LowpassFilter(6000), COMP,
                           Chorus(rate_hz=0.3, depth=0.35, mix=0.35), Delay(0.12, 0.25, 0.18),
                           Reverb(room_size=0.9, damping=0.25, wet_level=0.32, dry_level=0.8)])
    if speaker == "Kid":
        return Pedalboard([PitchShift(3), HighpassFilter(160), COMP,
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "JinHao":
        return Pedalboard([PitchShift(0.5), HighpassFilter(110), COMP, PeakFilter(1800, 3, 1.2),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Patriarch":
        return Pedalboard([PitchShift(-1.5), HighpassFilter(55), COMP, LowShelfFilter(140, 3), PeakFilter(2500, 1.5, 1.0),
                           Reverb(room_size=0.75, damping=0.45, wet_level=0.2, dry_level=0.92)])
    if speaker == "GuShan":
        return Pedalboard([PitchShift(0.8), HighpassFilter(150), COMP, PeakFilter(1400, 4, 1.4),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Mother":
        return Pedalboard([PitchShift(-1), HighpassFilter(180), LowpassFilter(4200), COMP,
                           Chorus(rate_hz=0.4, depth=0.3, mix=0.3),
                           Reverb(room_size=0.85, damping=0.3, wet_level=0.35, dry_level=0.8)])
    if speaker == "AhMei":
        return Pedalboard([PitchShift(2.5), HighpassFilter(170), COMP, HighShelfFilter(6000, 2),
                           Reverb(room_size=0.35, damping=0.5, wet_level=0.12, dry_level=0.95)])
    if speaker == "PeiLang":
        return Pedalboard([PitchShift(1), HighpassFilter(140), COMP, PeakFilter(1100, 4, 1.2), PeakFilter(3500, 3, 1.0),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Boatman":
        return Pedalboard([PitchShift(-1), HighpassFilter(70), COMP, Distortion(3), LowpassFilter(7000),
                           Reverb(room_size=0.4, damping=0.6, wet_level=0.12, dry_level=0.95)])
    if speaker == "SuQing":
        return Pedalboard([HighpassFilter(120), COMP, PeakFilter(4200, 2, 1.0),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.08, dry_level=1.0)])
    if speaker == "QiaoBai":
        return Pedalboard([PitchShift(0.6), HighpassFilter(110), COMP, PeakFilter(2200, 3, 1.2),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Gao":
        return Pedalboard([PitchShift(-2), HighpassFilter(60), COMP, LowShelfFilter(150, 2.5),
                           Reverb(room_size=0.55, damping=0.5, wet_level=0.14, dry_level=0.95)])
    if speaker == "Announcer":
        return Pedalboard([HighpassFilter(160), COMP, PeakFilter(2500, 4, 1.0), Distortion(2),
                           Delay(0.18, 0.25, 0.18), Reverb(room_size=0.9, damping=0.3, wet_level=0.3, dry_level=0.85)])
    if speaker == "Ox":
        return Pedalboard([PitchShift(-3), HighpassFilter(55), COMP, Distortion(3), LowShelfFilter(130, 3),
                           Reverb(room_size=0.4, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Cultist":
        return Pedalboard([PitchShift(-3), HighpassFilter(120), COMP, Chorus(rate_hz=2.5, depth=0.3, mix=0.3),
                           Reverb(room_size=0.6, damping=0.3, wet_level=0.25, dry_level=0.85)])
    if speaker == "GaoTide":
        return Pedalboard([PitchShift(-4), HighpassFilter(50), COMP, LowShelfFilter(140, 3.5), Chorus(rate_hz=1.2, depth=0.35, mix=0.35),
                           Delay(0.09, 0.2, 0.15), Reverb(room_size=0.85, damping=0.25, wet_level=0.3, dry_level=0.9)])
    if speaker == "Registrar":
        return Pedalboard([PitchShift(-2.5), HighpassFilter(70), COMP, LowShelfFilter(160, 2), HighShelfFilter(6500, 2),
                           Delay(0.14, 0.18, 0.12), Reverb(room_size=0.95, damping=0.2, wet_level=0.3, dry_level=0.9)])
    if speaker == "Demon":
        return Pedalboard([PitchShift(-3.5), HighpassFilter(45), COMP, LowShelfFilter(130, 4), Distortion(2.5), PeakFilter(2400, 2, 1.0),
                           Delay(0.2, 0.22, 0.14), Reverb(room_size=0.98, damping=0.15, wet_level=0.34, dry_level=0.88)])
    if speaker == "SystemDemon":
        return Pedalboard([PitchShift(-2), HighpassFilter(160), PeakFilter(1800, 2.5, 1.0), COMP, Distortion(2),
                           Chorus(rate_hz=0.35, depth=0.25, mix=0.3), Delay(0.03, 0.0, 0.25),
                           Reverb(room_size=0.7, damping=0.3, wet_level=0.2, dry_level=0.95)])
    if speaker == "YeHua":
        return Pedalboard([PitchShift(-1), HighpassFilter(120), COMP, PeakFilter(3600, 2, 1.0),
                           Reverb(room_size=0.7, damping=0.35, wet_level=0.2, dry_level=0.92)])
    if speaker == "HeiLang":
        return Pedalboard([PitchShift(-0.8), HighpassFilter(80), COMP, Distortion(3), PeakFilter(1500, 3, 1.1),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Nangong":
        return Pedalboard([PitchShift(1.2), HighpassFilter(140), COMP, PeakFilter(2600, 3, 1.2), HighShelfFilter(7000, 1.5),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Abbot":
        return Pedalboard([PitchShift(-1.5), HighpassFilter(60), COMP, LowShelfFilter(150, 2), LowpassFilter(7500),
                           Reverb(room_size=0.8, damping=0.4, wet_level=0.24, dry_level=0.9)])
    if speaker == "MeiRuyi":
        return Pedalboard([PitchShift(-0.5), HighpassFilter(130), COMP, PeakFilter(3000, 2, 1.0), HighShelfFilter(8000, 1.5),
                           Reverb(room_size=0.6, damping=0.4, wet_level=0.16, dry_level=0.94)])
    if speaker == "NangongAo":
        return Pedalboard([PitchShift(-2.2), HighpassFilter(60), COMP, LowShelfFilter(140, 3), PeakFilter(1800, 2, 1.0),
                           Reverb(room_size=0.7, damping=0.4, wet_level=0.18, dry_level=0.92)])
    if speaker == "Auditor":
        return Pedalboard([PitchShift(-0.8), HighpassFilter(120), COMP, PeakFilter(2800, 2, 1.0), HighShelfFilter(7000, 2),
                           Delay(0.12, 0.15, 0.1), Reverb(room_size=0.92, damping=0.25, wet_level=0.26, dry_level=0.9)])
    if speaker == "SongLian":
        return Pedalboard([PitchShift(1.5), HighpassFilter(150), COMP, PeakFilter(2400, 3, 1.2), HighShelfFilter(7500, 1.5),
                           Reverb(room_size=0.3, damping=0.6, wet_level=0.1, dry_level=0.95)])
    if speaker == "Collector":
        return Pedalboard([PitchShift(-3.5), HighpassFilter(50), COMP, LowShelfFilter(130, 3.5), PeakFilter(2200, 1.5, 1.0),
                           Delay(0.05, 0.05, 0.08), Reverb(room_size=0.7, damping=0.55, wet_level=0.18, dry_level=0.94)])
    if speaker == "Auctioneer":
        return Pedalboard([PitchShift(0.6), HighpassFilter(160), COMP, PeakFilter(3200, 2.5, 1.0), HighShelfFilter(8000, 2),
                           Reverb(room_size=0.55, damping=0.5, wet_level=0.14, dry_level=0.95)])
    if speaker == "QianBao":
        return Pedalboard([PitchShift(2.2), HighpassFilter(180), COMP, PeakFilter(1700, 3, 1.4), HighShelfFilter(7000, 2.5),
                           Reverb(room_size=0.35, damping=0.5, wet_level=0.1, dry_level=0.96)])
    if speaker == "Scraper":
        return Pedalboard([PitchShift(-5), HighpassFilter(140), COMP, Chorus(rate_hz=0.8, depth=0.4, mix=0.45), Distortion(2),
                           Delay(0.06, 0.1, 0.2), Reverb(room_size=0.8, damping=0.3, wet_level=0.28, dry_level=0.85)])
    if speaker == "Eel":
        return Pedalboard([PitchShift(1.5), HighpassFilter(250), PeakFilter(5000, 5, 1.0), COMP,
                           Chorus(rate_hz=4, depth=0.2, mix=0.25),
                           Reverb(room_size=0.7, damping=0.2, wet_level=0.3, dry_level=0.85)])
    room = 0.28
    fx = [HighpassFilter(85), COMP, PeakFilter(3200, 1.2, 1.0), HighShelfFilter(9000, -1.5)]
    if emotion in LOUD:
        fx += [Distortion(3), Gain(1)]
        room = 0.4
    return Pedalboard([*fx, Reverb(room_size=room, damping=0.6, wet_level=0.10, dry_level=0.95)])


def process(x, speaker, emotion=""):
    y = chain_for(speaker, emotion)(x[None, :].astype(np.float32), SR)[0]
    y = _deess(y)
    peak = np.abs(y).max() + 1e-9
    level = 0.7
    if emotion in SOFT:
        level = 0.5
    if emotion in LOUD:
        level = 0.8
    return (y / peak * level).astype(np.float32)


def stutter(x, slices=3, seg=0.07):
    k = int(seg * SR)
    head = x[:k]
    rep = np.concatenate([head * (0.9 if i % 2 else 1.0) for i in range(slices)])
    return np.concatenate([rep, x]).astype(np.float32)


def bitcrush_tail(x, frac=0.35):
    """Glitch: last part of the line gets crushed and cut."""
    n = len(x)
    a = int(n * (1 - frac))
    y = x.copy()
    seg = y[a:]
    step = 6
    seg = np.repeat(seg[::step], step)[:len(seg)]
    seg = np.round(seg * 12) / 12
    y[a:] = seg * np.linspace(1, 0.2, len(seg))
    return y.astype(np.float32)
