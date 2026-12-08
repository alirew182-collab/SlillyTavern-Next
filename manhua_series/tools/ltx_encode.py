#!/usr/bin/env python3
"""Encode prompts with T5-XXL (fp8 weights upcast to bf16, CPU) and save embeddings for LTX-Video.

    python3 tools/ltx_encode.py prompts.json out.pt
prompts.json = {"key": "prompt", ...}. The T5 weights can be deleted afterwards.
"""
import json
import sys

import torch
from safetensors.torch import load_file
from transformers import T5Config, T5EncoderModel, T5TokenizerFast

T5 = "/home/user/models/ltx/t5"
NEG = "worst quality, inconsistent motion, blurry, jittery, distorted, deformed face, extra fingers, static image"


def main(src, out):
    torch.set_num_threads(4)
    tok = T5TokenizerFast.from_pretrained(T5)
    cfg = T5Config.from_pretrained(T5)
    with torch.device("meta"):
        model = T5EncoderModel(cfg)
    sd = load_file(f"{T5}/t5xxl_fp8_e4m3fn.safetensors")
    sd = {k: v.to(torch.bfloat16) for k, v in sd.items() if not k.startswith("decoder")}
    if "shared.weight" in sd:
        sd.setdefault("encoder.embed_tokens.weight", sd["shared.weight"])
    missing, unexpected = model.load_state_dict(sd, strict=False, assign=True)
    print("missing", missing[:5], "unexpected", unexpected[:5])
    model.eval()
    prompts = json.load(open(src))
    prompts["__neg__"] = NEG
    res = {}
    with torch.no_grad():
        for k, p in prompts.items():
            t = tok(p, padding="max_length", max_length=256, truncation=True, add_special_tokens=True,
                    return_tensors="pt")
            e = model(t.input_ids, attention_mask=t.attention_mask)[0]
            res[k] = (e.to(torch.bfloat16), t.attention_mask)
            print("encoded", k, flush=True)
    torch.save(res, out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
