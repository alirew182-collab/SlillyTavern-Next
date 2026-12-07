#!/usr/bin/env python3
"""Animagine XL 4.0 on CPU with optional IP-Adapter-plus character references.

    python src/gen.py refs              # reference portraits + full-body sheets -> build/refs/
    python src/gen.py shots [keys...]   # shots from script/shots.json -> build/shots/
    python src/gen.py one key "prompt" seed [ref]

Character tags from script/cast.json are inserted with {tag} placeholders, e.g. "{ren}".
Quality tags go FIRST (CLIP truncates at 77 tokens).
"""
import json
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = "/home/user/models/animagine-xl-4.0-opt.safetensors"
IPA = "/home/user/models/ipadapter"
FAST = "/home/user/models/hypersd/Hyper-SDXL-8steps-CFG-lora.safetensors"
# FAST=1 → Hyper-SDXL 8-step CFG LoRA (keeps real CFG, so negatives + Animagine style still work), DDIM trailing,
# 8 steps, cfg 5, eta 0.5  ≈ 2.5× fewer UNet passes than the 20-step default.
# (SDXL-Lightning was tried first and dropped: washed-out colours, lost scene content at low CFG.)
USE_FAST = os.environ.get("FAST") == "1"
FAST_SCALE = float(os.environ.get("FAST_SCALE", "1.0"))
CAST = json.loads((ROOT / "script" / "cast.json").read_text())
REFS = ROOT / "build" / "refs"
SHOTS = ROOT / "build" / "shots"
PRE = "masterpiece, high score, great score, absurdres, anime screencap, wuxia"
NEG = ("text, watermark, signature, logo, speech bubble, lowres, blurry, jpeg artifacts, worst quality, low quality, "
       "bad anatomy, bad hands, extra fingers, missing fingers, extra limbs, extra arms, deformed, fused fingers, "
       "modern clothes, nsfw, sketch, monochrome, lineart, chibi, 3d")

_P = {}


def pipe(ipa=False):
    import torch
    from diffusers import EulerAncestralDiscreteScheduler, StableDiffusionXLPipeline
    if "p" not in _P:
        torch.set_num_threads(os.cpu_count() or 4)
        p = StableDiffusionXLPipeline.from_single_file(MODEL, torch_dtype=torch.bfloat16)
        p.vae.to(torch.float32)
        p.vae.config.force_upcast = False
        if USE_FAST:
            from diffusers import DDIMScheduler
            p.load_lora_weights(FAST, adapter_name="fast")
            p.fuse_lora(lora_scale=FAST_SCALE)
            p.unload_lora_weights()
            p.scheduler = DDIMScheduler.from_config(p.scheduler.config, timestep_spacing="trailing")
        else:
            p.scheduler = EulerAncestralDiscreteScheduler.from_config(p.scheduler.config)
        p.set_progress_bar_config(disable=True)
        _P["p"] = p
    p = _P["p"]
    if ipa and "ipa" not in _P:
        from transformers import CLIPVisionModelWithProjection
        enc = CLIPVisionModelWithProjection.from_pretrained(f"{IPA}/image_encoder", torch_dtype=torch.bfloat16)
        p.image_encoder = enc
        p.register_modules(image_encoder=enc)
        p.load_ip_adapter(IPA, subfolder="", weight_name="ip-adapter-plus_sdxl_vit-h.safetensors",
                          image_encoder_folder=None, torch_dtype=torch.bfloat16)
        _P["ipa"] = True
    return p


def expand(prompt):
    return re.sub(r"\{(\w+)\}", lambda m: CAST[m.group(1)]["tag"], prompt)


def render(out, prompt, seed, w=1344, h=768, steps=22, cfg=5.5, ref=None, scale=0.45, neg_extra=""):
    import torch
    from PIL import Image
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    p = pipe(ipa=bool(ref) or "ipa" in _P)
    kw = {}
    if "ipa" in _P:
        if ref:
            p.set_ip_adapter_scale(scale)
            kw["ip_adapter_image"] = Image.open(ref).convert("RGB")
        else:
            p.set_ip_adapter_scale(0.0)
            kw["ip_adapter_image"] = Image.new("RGB", (224, 224), (128, 128, 128))
    if USE_FAST:
        steps = int(os.environ.get("FAST_STEPS", "8"))
        cfg = float(os.environ.get("FAST_CFG", "5.0"))
        kw["eta"] = 0.5
    full = f"{PRE}, {expand(prompt)}"
    lat = p(prompt=full, negative_prompt=NEG + (", " + neg_extra if neg_extra else ""), width=w, height=h,
            num_inference_steps=steps, guidance_scale=cfg, generator=torch.Generator().manual_seed(seed),
            output_type="latent", **kw).images
    with torch.no_grad():
        img = p.vae.decode(lat.to(torch.float32) / p.vae.config.scaling_factor).sample
    im = p.image_processor.postprocess(img, output_type="pil")[0]
    tmp = out.with_suffix(".tmp.png")
    im.save(tmp)
    os.replace(tmp, out)
    print(f"  {out.name}  {time.time() - t0:.0f}s", flush=True)
    return out


def refs():
    for k, c in CAST.items():
        render(REFS / f"{k}.png", f"{{{k}}}, upper body, portrait, looking at viewer, simple background, "
               "soft lighting", seed=1000 + list(CAST).index(k), w=1024, h=1024)


def sheets():
    for k, c in CAST.items():
        o = REFS / f"{k}_full.png"
        if o.exists():
            continue
        render(o, f"{{{k}}}, full body, standing, simple background, white background",
               seed=2000 + list(CAST).index(k), w=832, h=1216, ref=REFS / f"{k}.png", scale=0.5)


def shots(only=None):
    data = json.loads((ROOT / "script" / "shots.json").read_text())
    todo = [(k, v) for k, v in data.items() if (not only or k in only)]
    for k, v in todo:
        o = SHOTS / f"{k}.png"
        if o.exists() and not only:
            continue
        ref = v.get("ref")
        rp = None
        if ref:
            rp = REFS / (ref if ref.endswith(".png") else f"{ref}.png")
            if not rp.exists():
                rp = None
        render(o, v["prompt"], v.get("seed", 1), ref=rp, scale=v.get("scale", 0.4), neg_extra=v.get("neg", ""),
               cfg=v.get("cfg", 5.5))
    print("SHOTS_DONE", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "refs":
        refs()
    elif cmd == "sheets":
        sheets()
    elif cmd == "shots":
        shots(sys.argv[2:] or None)
    elif cmd == "one":
        render(SHOTS / f"{sys.argv[2]}.png", sys.argv[3], int(sys.argv[4]),
               ref=(REFS / f"{sys.argv[5]}.png") if len(sys.argv) > 5 else None)
