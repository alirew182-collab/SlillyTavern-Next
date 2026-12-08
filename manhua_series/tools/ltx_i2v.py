#!/usr/bin/env python3
"""Image-to-video with LTX-Video 2B 0.9.8 distilled on CPU.

    python3 tools/ltx_i2v.py embeds.pt key first.png out.mp4 [frames=49] [w=512] [h=768] [seed=0] [last.png]
"""
import os
import sys
import time

import torch
from diffusers import AutoencoderKLLTXVideo, FlowMatchEulerDiscreteScheduler, LTXConditionPipeline, \
    LTXVideoTransformer3DModel
from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
from diffusers.utils import export_to_video
from PIL import Image

CKPT = "/home/user/models/ltx/ltxv-2b-0.9.8-distilled.safetensors"
STEPS = [1000, 993, 987, 981, 975, 909, 725, 0.03]


def fit(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


_P = {}


def get_pipe():
    if "p" not in _P:
        torch.set_num_threads(os.cpu_count() or 4)
        t0 = time.time()
        tr = LTXVideoTransformer3DModel.from_single_file(CKPT, torch_dtype=torch.bfloat16)
        vae = AutoencoderKLLTXVideo.from_single_file(CKPT, torch_dtype=torch.bfloat16)
        sch = FlowMatchEulerDiscreteScheduler.from_pretrained("Lightricks/LTX-Video-0.9.5", subfolder="scheduler")
        _P["p"] = LTXConditionPipeline(scheduler=sch, vae=vae, text_encoder=None, tokenizer=None, transformer=tr)
        _P["p"].set_progress_bar_config(disable=True)
        print(f"loaded {time.time() - t0:.0f}s", flush=True)
    return _P["p"]


def main(emb, key, first, out, frames=49, w=512, h=768, seed=0, last=None):
    pipe = get_pipe()
    E = torch.load(emb) if isinstance(emb, str) else emb
    pe, pm = E[key]
    ne, nm = E["__neg__"]
    conds = [LTXVideoCondition(image=fit(Image.open(first).convert("RGB"), w, h), frame_index=0)]
    if last:
        conds.append(LTXVideoCondition(image=fit(Image.open(last).convert("RGB"), w, h), frame_index=frames - 1))
    t1 = time.time()
    v = pipe(conditions=conds, prompt_embeds=pe, prompt_attention_mask=pm, negative_prompt_embeds=ne,
             negative_prompt_attention_mask=nm, width=w, height=h, num_frames=frames, frame_rate=24,
             timesteps=STEPS, num_inference_steps=len(STEPS), guidance_scale=1.0, decode_timestep=0.05,
             decode_noise_scale=0.025, image_cond_noise_scale=0.0,
             generator=torch.Generator().manual_seed(seed), output_type="pil").frames[0]
    tmp = str(out).replace(".mp4", ".tmp.mp4")
    export_to_video(v, tmp, fps=24)
    os.replace(tmp, out)
    print(f"GEN {out} {frames}f {w}x{h} {time.time() - t1:.0f}s", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], a[3], *(int(x) for x in a[4:8]), *(a[8:9]))
