#!/usr/bin/env python3
"""Encode prompts with T5-XXL (fp8 weights upcast to bf16, CPU) and save embeddings for LTX-Video.

    python3 tools/ltx_encode.py prompts.json out.pt
prompts.json = {"key": "prompt", ...}. The T5 weights can be deleted afterwards.
"""
import json
import os
import sys

import torch
from safetensors.torch import load_file
from transformers import T5Config, T5EncoderModel, T5TokenizerFast

T5 = "/home/user/models/ltx/t5"
GGUF = "t5-v1_1-xxl-encoder-Q4_K_M.gguf"  # 2.9 GB; fp8 safetensors (4.9 GB) is the fallback
NEG = "worst quality, inconsistent motion, blurry, jittery, distorted, deformed face, extra fingers, static image"


URL = "https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors"


def stream_fp8(cfg):
    """Build the bf16 encoder straight from the HTTP stream of the fp8 safetensors (nothing written to disk)."""
    import subprocess
    with torch.device("meta"):
        model = T5EncoderModel(cfg)
    p = subprocess.Popen(["curl", "-sL", URL], stdout=subprocess.PIPE, bufsize=1 << 20)
    f = p.stdout
    n = int.from_bytes(f.read(8), "little")
    hdr = json.loads(f.read(n))
    hdr.pop("__metadata__", None)
    DT = {"F8_E4M3": torch.float8_e4m3fn, "F16": torch.float16, "BF16": torch.bfloat16, "F32": torch.float32}
    sd, pos = {}, 0
    for k, v in sorted(hdr.items(), key=lambda kv: kv[1]["data_offsets"][0]):
        a, b = v["data_offsets"]
        if a > pos:
            f.read(a - pos)
        buf = bytearray(b - a)
        mv, got = memoryview(buf), 0
        while got < len(buf):
            r = f.readinto(mv[got:])
            if not r:
                raise IOError("stream ended early")
            got += r
        pos = b
        if k.startswith("decoder"):
            continue
        t = torch.frombuffer(buf, dtype=DT[v["dtype"]]).reshape(v["shape"])
        sd[k] = t.to(torch.bfloat16)
    p.wait()
    if "shared.weight" in sd:
        sd.setdefault("encoder.embed_tokens.weight", sd["shared.weight"])
    missing, unexpected = model.load_state_dict(sd, strict=False, assign=True)
    print("stream fp8: missing", missing[:5], "unexpected", unexpected[:5], flush=True)
    return model


def main(src, out):
    torch.set_num_threads(4)
    tok = T5TokenizerFast.from_pretrained(T5)
    cfg = T5Config.from_pretrained(T5)
    if os.environ.get("T5_STREAM", "1") == "1":
        model = stream_fp8(cfg)
    elif os.path.exists(f"{T5}/{GGUF}"):
        model = T5EncoderModel.from_pretrained(T5, gguf_file=GGUF, torch_dtype=torch.bfloat16)
    else:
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
