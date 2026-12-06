#!/usr/bin/env python3
"""Save a Hugging Face Z-Image Turbo result (webp) as a shot PNG: python3 src/zsave.py <key> <webp>"""
import sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
key, src = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB").resize((1344, 768), Image.LANCZOS)
im.save(ROOT / "build" / "shots" / f"{key}.png")
print("saved", key)
