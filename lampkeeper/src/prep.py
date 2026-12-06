#!/usr/bin/env python3
"""Plates for the renderer: RealESRGAN-anime x4 upscale → 2688x1536 plate + Depth-Anything-V2 depth map.

    python src/prep.py            # every build/shots/*.png without a plate
    python src/prep.py --watch    # keep polling while SDXL is still producing shots
"""
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "build" / "shots"
PLATES = ROOT / "build" / "plates"
DEPTH = ROOT / "build" / "depth"
ESRGAN = "/home/user/models/esrgan/RealESRGAN_x4plus_anime_6B.pth"
DEPTH_MODEL = "/home/user/models/depth"
PW, PH = 2688, 1536


class RDB(nn.Module):
    def __init__(self, nf=64, gc=32):
        super().__init__()
        self.conv1 = nn.Conv2d(nf, gc, 3, 1, 1)
        self.conv2 = nn.Conv2d(nf + gc, gc, 3, 1, 1)
        self.conv3 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1)
        self.conv4 = nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1)
        self.conv5 = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1)
        self.lrelu = nn.LeakyReLU(0.2, True)

    def forward(self, x):
        x1 = self.lrelu(self.conv1(x))
        x2 = self.lrelu(self.conv2(torch.cat((x, x1), 1)))
        x3 = self.lrelu(self.conv3(torch.cat((x, x1, x2), 1)))
        x4 = self.lrelu(self.conv4(torch.cat((x, x1, x2, x3), 1)))
        x5 = self.conv5(torch.cat((x, x1, x2, x3, x4), 1))
        return x5 * 0.2 + x


class RRDB(nn.Module):
    def __init__(self, nf=64, gc=32):
        super().__init__()
        self.rdb1, self.rdb2, self.rdb3 = RDB(nf, gc), RDB(nf, gc), RDB(nf, gc)

    def forward(self, x):
        return self.rdb3(self.rdb2(self.rdb1(x))) * 0.2 + x


class RRDBNet(nn.Module):
    def __init__(self, nb=6, nf=64, gc=32):
        super().__init__()
        self.conv_first = nn.Conv2d(3, nf, 3, 1, 1)
        self.body = nn.Sequential(*[RRDB(nf, gc) for _ in range(nb)])
        self.conv_body = nn.Conv2d(nf, nf, 3, 1, 1)
        self.conv_up1 = nn.Conv2d(nf, nf, 3, 1, 1)
        self.conv_up2 = nn.Conv2d(nf, nf, 3, 1, 1)
        self.conv_hr = nn.Conv2d(nf, nf, 3, 1, 1)
        self.conv_last = nn.Conv2d(nf, 3, 3, 1, 1)
        self.lrelu = nn.LeakyReLU(0.2, True)

    def forward(self, x):
        feat = self.conv_first(x)
        feat = feat + self.conv_body(self.body(feat))
        feat = self.lrelu(self.conv_up1(F.interpolate(feat, scale_factor=2, mode="nearest")))
        feat = self.lrelu(self.conv_up2(F.interpolate(feat, scale_factor=2, mode="nearest")))
        return self.conv_last(self.lrelu(self.conv_hr(feat)))


_M = {}


def esrgan():
    if "e" not in _M:
        sd = torch.load(ESRGAN, map_location="cpu", weights_only=True)
        sd = sd.get("params_ema", sd.get("params", sd))
        m = RRDBNet()
        m.load_state_dict(sd, strict=True)
        _M["e"] = m.eval()
    return _M["e"]


def upscale(im, tile=256, pad=12):
    m = esrgan()
    x = torch.from_numpy(np.asarray(im.convert("RGB"), np.float32) / 255).permute(2, 0, 1)[None]
    _, _, h, w = x.shape
    out = torch.zeros(1, 3, h * 4, w * 4)
    with torch.no_grad(), torch.autocast("cpu", dtype=torch.bfloat16):
        for y0 in range(0, h, tile):
            for x0 in range(0, w, tile):
                ya, xa = max(0, y0 - pad), max(0, x0 - pad)
                yb, xb = min(h, y0 + tile + pad), min(w, x0 + tile + pad)
                o = m(x[:, :, ya:yb, xa:xb]).float()
                th, tw = min(tile, h - y0), min(tile, w - x0)
                oy, ox = (y0 - ya) * 4, (x0 - xa) * 4
                out[:, :, y0 * 4:(y0 + th) * 4, x0 * 4:(x0 + tw) * 4] = o[:, :, oy:oy + th * 4, ox:ox + tw * 4]
    arr = (out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)
    return Image.fromarray(arr)


def depth_model():
    if "d" not in _M:
        from transformers import AutoImageProcessor, AutoModelForDepthEstimation
        _M["dp"] = AutoImageProcessor.from_pretrained(DEPTH_MODEL)
        _M["d"] = AutoModelForDepthEstimation.from_pretrained(DEPTH_MODEL).eval()
    return _M["dp"], _M["d"]


def depth(im):
    proc, m = depth_model()
    inp = proc(images=im.convert("RGB"), return_tensors="pt")
    with torch.no_grad():
        d = m(**inp).predicted_depth[0]
    d = F.interpolate(d[None, None], size=(PH // 2, PW // 2), mode="bicubic", align_corners=False)[0, 0].numpy()
    d = (d - np.percentile(d, 1)) / (np.percentile(d, 99) - np.percentile(d, 1) + 1e-6)
    return Image.fromarray((np.clip(d, 0, 1) * 255).astype(np.uint8))      # bright = near


def process(p):
    PLATES.mkdir(parents=True, exist_ok=True)
    DEPTH.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    im = Image.open(p).convert("RGB")
    up = upscale(im).resize((PW, PH), Image.LANCZOS)
    up.save(PLATES / f"{p.stem}.jpg", quality=95)
    depth(im).save(DEPTH / f"{p.stem}.png")
    print(f"  plate {p.stem} {time.time() - t0:.0f}s", flush=True)


def run(watch=False):
    torch.set_num_threads(4)
    while True:
        todo = [p for p in sorted(SHOTS.glob("*.png")) if not p.name.endswith(".tmp.png")
                and not (PLATES / f"{p.stem}.jpg").exists()]
        for p in todo:
            process(p)
        if not watch:
            break
        if (ROOT / "build" / "shots.done").exists() and not todo:
            break
        time.sleep(30)
    print("PREP_DONE", flush=True)


if __name__ == "__main__":
    run("--watch" in sys.argv)
