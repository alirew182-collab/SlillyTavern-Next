#!/usr/bin/env python3
"""HQ anime plates with Animagine XL 4.0 (SDXL) (Euler a, 24 steps), UNet bf16 on CPU (AMX), VAE fp32.

Replaces the SD1.5 background pass for the series from episode 14 on: 1344x768 plates written to
build/cache/bg_ai/{kind}_{variant}.png, picked up by backgrounds.layers() like any AI plate.

    python src/sdxl.py bgs script/bg_prompts_xl.json            # only missing / symlinked plates
    python src/sdxl.py bgs script/bg_prompts_xl.json --force    # repaint all
    python src/sdxl.py one library_ink "prompt..." 7             # single plate
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CACHE  # noqa: E402

MODEL = "/home/user/models/animagine-xl-4.0-opt.safetensors"
LORA = "latent-consistency/lcm-lora-sdxl"
W, H = 1344, 768
POS = ("no humans, scenery, anime background, anime screencap, detailed background, cinematic lighting, "
       "masterpiece, high score, great score, absurdres")
NEG = ("person, people, 1girl, 1boy, character, text, watermark, signature, logo, lowres, blurry, jpeg artifacts, "
       "worst quality, low quality, bad perspective")

_P = None


def pipe():
    global _P
    if _P is None:
        import torch
        from diffusers import EulerAncestralDiscreteScheduler, StableDiffusionXLPipeline
        torch.set_num_threads(os.cpu_count() or 4)
        p = StableDiffusionXLPipeline.from_single_file(MODEL, torch_dtype=torch.bfloat16)
        p.vae.to(torch.float32)               # bf16 VAE decode gives grain / washed colours
        p.vae.config.force_upcast = False
        p.scheduler = EulerAncestralDiscreteScheduler.from_config(p.scheduler.config)
        p.set_progress_bar_config(disable=True)
        _P = p
    return _P


def plate(key, prompt, seed=7, force=False, steps=24, cfg=5.0):
    import torch
    out = CACHE / "bg_ai" / f"{key}.png"
    if out.exists() and not out.is_symlink() and not force:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    p = pipe()
    lat = p(prompt=f"{prompt}, {POS}", negative_prompt=NEG, width=W, height=H, num_inference_steps=steps,
            guidance_scale=cfg, generator=torch.Generator().manual_seed(seed), output_type="latent").images
    with torch.no_grad():
        img = p.vae.decode(lat.to(torch.float32) / p.vae.config.scaling_factor).sample
    im = p.image_processor.postprocess(img, output_type="pil")[0]
    if out.is_symlink():
        out.unlink()
    tmp = out.with_suffix(".tmp.png")
    im.save(tmp)
    os.replace(tmp, out)
    print(f"  {key}  {time.time() - t0:.0f}s", flush=True)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "bgs":
        prompts = json.load(open(sys.argv[2]))
        force = "--force" in sys.argv
        for i, (k, pr) in enumerate(prompts.items()):
            plate(k, pr, seed=500 + i, force=force)
        print("done", flush=True)
    elif cmd == "one":
        plate(sys.argv[2], sys.argv[3], seed=int(sys.argv[4]) if len(sys.argv) > 4 else 7, force=True)
