"""Shared paths, palette, fonts and tiny helpers."""
import json
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "script" / "script.json"
BUILD = ROOT / "build"
AUDIO = BUILD / "audio"
SCENES_DIR = BUILD / "scenes"
CACHE = BUILD / "cache"
OUT = ROOT / "output"
FONTS = ROOT / "assets" / "fonts"
for d in (AUDIO, SCENES_DIR, CACHE, OUT):
    d.mkdir(parents=True, exist_ok=True)

SR = 48000

# strict palette
BG = (11, 16, 38)          # #0B1026
SHADOW = (20, 27, 58)      # #141B3A
CYAN = (61, 232, 255)      # #3DE8FF
FIRE = (255, 77, 61)       # #FF4D3D
GOLD = (232, 184, 90)      # #E8B85A
SKIN = (242, 211, 188)     # #F2D3BC
INK = (5, 6, 13)           # #05060D
WHITE = (240, 244, 255)

SPEAKER_COLOR = {
    "Kai": (120, 200, 255), "Kai_inner": (120, 200, 255), "Lucien": (110, 150, 255),
    "Varn": FIRE, "Elsa": (230, 230, 240), "Tobias": GOLD, "System": CYAN,
    "Guard": (180, 180, 190), "Editor": FIRE, "Mira": (200, 220, 255),
    "Seren": (255, 214, 120), "Corvin": (190, 140, 255), "Dorian": (255, 140, 80), "Finn": (140, 230, 150),
    "Hollow": (160, 160, 170), "Aria": (200, 215, 235), "Rook": (200, 140, 255), "Celia": (255, 225, 150), "Cassius": (255, 130, 150), "Bram": (170, 200, 240), "Hal": (230, 200, 120), "Pip": (120, 230, 230), "Odile": (255, 90, 140), "DraftLucien": (255, 77, 61), "Queen": (200, 220, 255), "Vesper": (140, 255, 210),
}
SPEAKER_NAME = {"Kai_inner": "KAI (thinking)", "Kai": "KAI", "Lucien": "LUCIEN",
                "Varn": "DUKE VARN", "Elsa": "ELSA", "Tobias": "TOBIAS", "System": "SYSTEM",
                "Guard": "GUARD", "Editor": "THE EDITOR", "Mira": "MIRA",
                "Seren": "SEREN", "Corvin": "HEADMASTER CORVIN", "Dorian": "DORIAN", "Finn": "FINN", "Hollow": "HOLLOW", "Aria": "ARIA", "Rook": "ROOK", "Celia": "SAINTESS CELIA", "Cassius": "PRINCE CASSIUS", "Bram": "BRAM OF THE SEVENTH", "Hal": "SWORD MASTER HAL", "Pip": "PIP", "Odile": "MADAME ODILE", "DraftLucien": "LUCIEN · DRAFT ONE", "Queen": "THE QUEEN (DELETED)", "Vesper": "VESPER · WITCH OF THE ARCHIVE", "HollowKing": "THE HOLLOW KING"}


@lru_cache(maxsize=64)
def font(name, size, weight=None):
    path = {"bangers": FONTS / "Bangers-Regular.ttf", "anton": FONTS / "Anton-Regular.ttf",
            "mono": FONTS / "JetBrainsMono-Bold.ttf", "mono_r": FONTS / "JetBrainsMono-Regular.ttf",
            "sans": FONTS / "Montserrat[wght].ttf"}[name]
    f = ImageFont.truetype(str(path), size)
    if name == "sans":
        try:
            f.set_variation_by_name(weight or "ExtraBold")
        except Exception:
            pass
    return f


def load_script():
    return json.loads(SCRIPT.read_text())


def write_wav(path, arr, sr=SR):
    arr = np.asarray(arr, np.float32)
    ch = 1 if arr.ndim == 1 else arr.shape[1]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", str(ch),
                    "-i", "-", "-c:a", "pcm_s16le", str(path)], input=arr.tobytes(), check=True)


def read_wav(path, ch=1):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", str(ch),
                          "-ar", str(SR), "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.float32).copy()
    return a if ch == 1 else a.reshape(-1, ch)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3
