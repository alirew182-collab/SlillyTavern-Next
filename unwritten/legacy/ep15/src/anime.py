"""ANIME PASS (from episode 13).

The code-drawn bust (characters._render) is used as a layout guide, and an anime
diffusion model (Counterfeit-V2.5 + LCM-LoRA, CPU) repaints it as an anime frame.
Identity and gender/age come from per-character prompts. Mouth shapes and blinks
are patched into the base frame only around the mouth / eyes, so talking does not
flicker. Results are cached in build/cache/chars_ai/.

    python3 anime.py pregen            # every character/expression used in build/timeline.json
    python3 anime.py sheet Kai,Seren   # preview sheet
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import characters as C
from common import CACHE

MODEL = "/home/user/models/Counterfeit-V2.5_fp16.safetensors"
OUT = CACHE / "chars_ai"
GW, GH = 576, 704          # generation size (same aspect as the 900x1100 bust)
STRENGTH = 0.58

BOY, GIRL = "1boy, solo, male focus, masculine", "1girl, solo"
PROMPTS = {
    "Kai": f"{BOY}, 19 year old young man, handsome, sharp jawline, short messy black hair, cyan eyes, black butler tailcoat, bow tie",
    "KaiCasual": f"{BOY}, 18 year old young man, messy black hair, cyan eyes, grey hoodie",
    "Lucien": f"{BOY}, 19 year old handsome prince, sharp jawline, short neat blonde hair, blue eyes, navy military jacket, gold epaulettes",
    "Varn": f"{BOY}, adult man, long black hair, glowing red eyes, black cloak, villain, pale skin",
    "Elsa": f"{GIRL}, young woman, brown hair in a bun, grey eyes, maid uniform, white collar",
    "Tobias": f"{BOY}, young man, short ginger hair, green eyes, brown vest, friendly",
    "Editor": f"{BOY}, man, short dark red hair, glowing red eyes, dark cloak, sinister",
    "Mira": f"{GIRL}, young woman, long silver white hair, pale blue eyes, white cloak, gentle",
    "Seren": f"{GIRL}, 17 year old girl, long dark navy hair, golden eyes, navy academy uniform with gold trim, clever",
    "Corvin": f"{BOY}, old man, 60 years old, grey hair, short grey beard, wrinkles, amber eyes, dark headmaster robe, wise",
    "CorvinEditor": f"{BOY}, old man, 60 years old, grey hair, grey beard, wrinkles, glowing red eyes, dark robe, sinister",
    "Dorian": f"{BOY}, young man, messy red hair, orange eyes, dark jacket, arrogant",
    "Finn": f"{BOY}, young man, short brown hair, green eyes, jacket, cheerful",
    "Celia": f"{GIRL}, young woman, long blonde hair, green eyes, white saint robe, holy",
    "Hollow": f"{BOY}, faceless shadow figure, long black hair, white eyes, black cloak, creepy",
    "HollowKing": f"{BOY}, tall dark king, pale grey skin, long black hair, glowing white eyes, crown made of torn paper and black ink, black cloak covered in crossed-out handwriting, ink dripping, ominous, villain",
    "Aria": f"{GIRL}, young woman, long red hair, blue eyes, silver knight armor, knight",
    "Rook": f"{BOY}, 20 year old young man, rogue, sharp jawline, short messy dark teal hair, amber eyes, tan skin, leather vest",
    "Cassius": f"{BOY}, young prince, neat dark purple hair, violet eyes, elegant jacket, cold smile",
    "Bram": f"{BOY}, middle-aged man, 45 years old, short grey-brown hair, stubble beard, scar, steel armor, soldier",
    "Hal": f"{BOY}, old man, 70 years old, long white hair, long white beard, wrinkles, amber eyes, swordmaster robe",
    "Pip": f"{GIRL}, 12 year old girl, child, small, dark teal hair in a bun, amber eyes, tan skin, vest, mischievous",
    "Odile": f"{GIRL}, mature woman, 40 years old, long black hair, violet eyes, red velvet dress with gold, casino owner, elegant",
    "DraftLucien": f"{BOY}, young man, neat grey hair, glowing red eyes, pale grey skin, sketch lines, unfinished",
    "Queen": f"{GIRL}, mature woman, queen, long blonde hair, blue eyes, royal cloak",
    "Vesper": f"{GIRL}, mature woman, 60 years old, witch, long silver hair, violet eyes, wrinkles at the eyes, dark green archive robe, ink stains, mysterious",
    "Guard": f"{BOY}, soldier, steel helmet, armor",
}
EXPR_TXT = {"calm": "calm expression", "shock": "surprised, wide eyes", "angry": "angry, frown",
            "smirk": "smirk, confident"}
POS = "anime screencap, upper body, cel shading, masterpiece, best quality"
NEG = "lowres, bad anatomy, blurry, extra eyes, text, watermark, deformed, ugly"
NEG_MALE = "1girl, female, girl, loli, child, cute, feminine, makeup, lipstick, long eyelashes, blush, breasts"

# head layer is scaled 1.12 around (450, 640): mouth ~ (450, 564), eyes ~ (450±112, 425)
MOUTH_BOX = (380, 520, 520, 620)
EYE_BOXES = ((250, 345, 430, 500), (470, 345, 650, 500))

_pipe = None


def pipe():
    """One Counterfeit pipeline; LCM-LoRA stays unfused so the HQ mode can switch it off."""
    global _pipe
    if _pipe is None:
        import torch
        from diffusers import DPMSolverMultistepScheduler, LCMScheduler, StableDiffusionImg2ImgPipeline
        torch.set_num_threads(os.cpu_count() or 4)
        p = StableDiffusionImg2ImgPipeline.from_single_file(MODEL, torch_dtype=torch.float32, safety_checker=None)
        p.load_lora_weights("latent-consistency/lcm-lora-sdv1-5", adapter_name="lcm")
        p._sched = {"lcm": LCMScheduler.from_config(p.scheduler.config),
                    "hq": DPMSolverMultistepScheduler.from_config(p.scheduler.config, use_karras_sigmas=True,
                                                                  algorithm_type="dpmsolver++")}
        p.set_progress_bar_config(disable=True)
        _pipe = p
    return _pipe


def _mode(m):
    p = pipe()
    p.scheduler = p._sched[m]
    if m == "hq":
        p.disable_lora()
    else:
        p.enable_lora()
    return p


def _embed(p, text, n_chunks=None):
    """Long prompts: encode 75-token chunks and concatenate (no 77-token truncation)."""
    import torch
    tok = p.tokenizer
    ids = tok(text, add_special_tokens=False).input_ids
    chunks = [ids[i:i + 75] for i in range(0, max(1, len(ids)), 75)]
    if n_chunks:
        chunks += [[]] * (n_chunks - len(chunks))
    out = []
    for c in chunks:
        row = [tok.bos_token_id] + c + [tok.eos_token_id]
        row += [tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id] * (77 - len(row))
        with torch.no_grad():
            out.append(p.text_encoder(torch.tensor([row]))[0])
    return torch.cat(out, 1), len(chunks)


HQ_STEPS = 22
HQ_CFG = 7.0
HQ_POS = ("masterpiece, best quality, ultra-detailed, anime screencap, official art, cel shading, clean sharp lineart, "
          "beautiful detailed eyes, glossy detailed hair, vivid colors, simple background")
HQ_NEG = ("lowres, worst quality, low quality, normal quality, jpeg artifacts, blurry, bad anatomy, bad hands, "
          "extra fingers, missing fingers, fused fingers, extra arms, extra legs, deformed, disfigured, ugly, "
          "3d, realistic, photo, sketch, monochrome, watermark, text, signature, cropped")


def _gen_hq(src, prompt, seed, neg=HQ_NEG, strength=0.55, size=None, bgc=(122, 128, 146)):
    import torch
    p = _mode("hq")
    bg = Image.new("RGBA", src.size, bgc + (255,))
    bg.alpha_composite(src)
    x = bg.convert("RGB").resize(size or (GW, GH), Image.LANCZOS)
    pe, n = _embed(p, prompt)
    ne, n2 = _embed(p, neg, n)
    if n2 > n:
        pe, _ = _embed(p, prompt, n2)
    im = p(prompt_embeds=pe, negative_prompt_embeds=ne, image=x, strength=strength, num_inference_steps=HQ_STEPS,
           guidance_scale=HQ_CFG, generator=torch.Generator().manual_seed(seed)).images[0]
    return im.resize(src.size, Image.LANCZOS)


CN_PATH = "/home/user/models/cn_lineart_anime"
_cn = None


def pipe_cn():
    """Img2img + anime-lineart ControlNet on the same Counterfeit weights: the code drawing's lines fix
    pose/face/hair shapes, so the model can repaint strongly (real anime rendering) without losing identity."""
    global _cn
    if _cn is None:
        import torch
        from diffusers import ControlNetModel, StableDiffusionControlNetImg2ImgPipeline
        p = pipe()
        cn = ControlNetModel.from_pretrained(CN_PATH, torch_dtype=torch.float32, variant="fp16")
        _cn = StableDiffusionControlNetImg2ImgPipeline(**{k: v for k, v in p.components.items()}, controlnet=cn)
        _cn._sched = p._sched
        _cn.set_progress_bar_config(disable=True)
    return _cn


def lineart(src, size, bgc=(122, 128, 146)):
    """White-on-black line image from the code drawing (outlines + inner detail lines)."""
    import cv2
    bg = Image.new("RGBA", src.size, bgc + (255,))
    bg.alpha_composite(src)
    g = np.asarray(bg.convert("L").resize(size, Image.LANCZOS))
    e = cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), 40, 120)
    e = cv2.GaussianBlur(e, (3, 3), 0)
    return Image.fromarray(np.clip(e.astype(np.float32) * 1.6, 0, 255).astype(np.uint8)).convert("RGB")


def gen_cn(src, prompt, seed, neg=HQ_NEG, strength=0.82, size=None, cn_scale=1.0, mode="hq", steps=None,
           bgc=(122, 128, 146), init=None, cn_end=1.0):
    import torch
    p = pipe_cn()
    p.scheduler = p._sched[mode]
    (p.disable_lora if mode == "hq" else p.enable_lora)()
    size = size or (GW, GH)
    bg = Image.new("RGBA", src.size, bgc + (255,))
    bg.alpha_composite(init if init is not None else src)
    x = bg.convert("RGB").resize(size, Image.LANCZOS)
    ctrl = lineart(src, size, bgc)
    if mode == "hq":
        pe, n = _embed(p, prompt)
        ne, n2 = _embed(p, neg, n)
        if n2 > n:
            pe, _ = _embed(p, prompt, n2)
        kw = dict(prompt_embeds=pe, negative_prompt_embeds=ne, num_inference_steps=steps or HQ_STEPS, guidance_scale=HQ_CFG)
    else:
        kw = dict(prompt=prompt, negative_prompt=neg, num_inference_steps=steps or 8, guidance_scale=1.5)
    im = p(image=x, control_image=ctrl, strength=strength, controlnet_conditioning_scale=cn_scale,
           control_guidance_end=cn_end, generator=torch.Generator().manual_seed(seed), **kw).images[0]
    return im.resize(src.size, Image.LANCZOS)


def _gen(src, prompt, seed, neg=NEG, strength=STRENGTH, size=None):
    import torch
    p = _mode("lcm")
    bg = Image.new("RGBA", src.size, (122, 128, 146, 255))
    bg.alpha_composite(src)
    x = bg.convert("RGB").resize(size or (GW, GH), Image.LANCZOS)
    im = p(prompt, negative_prompt=neg, image=x, strength=strength, num_inference_steps=8,
           guidance_scale=1.5, generator=torch.Generator().manual_seed(seed)).images[0]
    return im.resize(src.size, Image.LANCZOS)


BGC = np.array((122, 128, 146), np.float32)


def _alpha(src, im=None):
    """Code silhouette (slightly grown), minus areas the model repainted as plain backdrop."""
    a = np.asarray(src.getchannel("A").filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.2)), np.float32)
    if im is not None:
        rgb = np.asarray(im.convert("RGB"), np.float32)
        dist = np.sqrt(((rgb - BGC) ** 2).sum(2))
        keep = np.clip((dist - 14) / 22, 0, 1)
        # only trust "backdrop" near the outer edge (inside the face it can be legit grey)
        inner = np.asarray(src.getchannel("A").filter(ImageFilter.MinFilter(41)), np.float32) / 255
        keep = np.maximum(keep, inner)
        keep = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
        a = a * keep
    return Image.fromarray(a.astype(np.uint8))


def _soft_box(size, boxes, feather=18):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    for b in boxes:
        d.ellipse(b, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))


def _grade(im):
    """Light anime finish: a little saturation and contrast."""
    a = np.asarray(im).astype(np.float32)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * 1.12
    a = (a - 128) * 1.05 + 130
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


BG_STYLE = "anime background, scenery, no humans, masterpiece, best quality"
BG_NEG = "person, people, girl, boy, character, text, watermark, signature, lowres, blurry"
BG_PROMPTS = {}       # "kind_variant" -> prompt; filled by the episode (script/bg_prompts.json)


def make_bg(key, prompt, seed=7):
    import torch
    from diffusers import StableDiffusionPipeline
    out = CACHE / "bg_ai" / f"{key}.png"
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    t2i = StableDiffusionPipeline(**_mode("lcm").components)
    t2i.set_progress_bar_config(disable=True)
    im = t2i(f"{BG_STYLE}, {prompt}", negative_prompt=BG_NEG, num_inference_steps=8, guidance_scale=2.0,
             width=912, height=512, generator=torch.Generator().manual_seed(seed)).images[0]
    _grade(im).save(out)
    return out


def path(name, expr, m, blink):
    return OUT / f"{name}_{expr}_{m}_{int(blink)}.png"


def make(name, expr):
    """Build base + mouth(1,2) + blink variants for one character/expression."""
    OUT.mkdir(parents=True, exist_ok=True)
    if all(path(name, expr, m, b).exists() for m in (0, 1, 2) for b in (0, 1)):
        return
    prompt = f"{EXPR_TXT[expr]}, {PROMPTS.get(name, '')}, {POS}"
    neg = NEG if C.DESIGN[name].get("female") else NEG + ", " + NEG_MALE
    seed = sum(map(ord, name)) * 7 + 11
    src0 = C._render(name, expr, 0, False)
    base = _grade(_gen(src0, prompt, seed, neg))
    alpha = _alpha(src0, base)
    variants = {(0, 0): base}
    v = _grade(_gen(C._render(name, expr, 2, False), prompt + ", open mouth, talking", seed, neg))
    variants[(2, 0)] = Image.composite(v, base, _soft_box(base.size, [MOUTH_BOX]))
    # half-open: the open mouth squashed vertically into the closed frame
    mb = MOUTH_BOX
    crop = v.crop(mb)
    half = crop.resize((crop.width, int(crop.height * 0.62)), Image.LANCZOS)
    v1 = base.copy()
    v1.paste(half, (mb[0], mb[1] + int(crop.height * 0.12)))
    variants[(1, 0)] = Image.composite(v1, base, _soft_box(base.size, [(mb[0] + 25, mb[1] + 18, mb[2] - 25, mb[3] - 30)], 12))
    bl = _grade(_gen(C._render(name, expr, 0, True), prompt + ", closed eyes", seed, neg))
    eye_mask = _soft_box(base.size, EYE_BOXES, 14)
    for m in (0, 1, 2):
        variants[(m, 1)] = Image.composite(bl, variants[(m, 0)], eye_mask)
    for (m, b), im in variants.items():
        out = im.convert("RGBA")
        out.putalpha(alpha)
        out.save(path(name, expr, m, b))


def available(name, expr, m, blink):
    p = path(name, expr, m, blink)
    return p if p.exists() else None


def used_in_timeline(tl_path):
    tl = json.load(open(tl_path))
    need = set()
    import renderer as R
    for item in tl if isinstance(tl, list) else tl.get("lines", tl.get("items", [])):
        vis = item.get("visual", "") if isinstance(item, dict) else ""
        if "silhouette" in vis or " back" in vis:
            pass
        for part in vis.split("|"):
            part = part.strip()
            if ":" not in part:
                continue
            tag, rest = part.split(":", 1)
            if tag in R.CHARS:
                expr = rest.split()[0] if rest.split() else "calm"
                expr = R.EXPR.get(expr, "calm")
                n_ = R.CHARS[tag]
                if n_ == "Kai" and vis.split("|")[0].strip() == "bedroom":
                    n_ = "KaiCasual"
                if n_ == "Corvin" and "editor_eyes" in rest:
                    n_ = "CorvinEditor"
                need.add((n_, expr))
    return sorted(need)


# ===========================================================================
# ANIME PASS FOR THE FULL-BODY RIG: heads (per expression, mouth, blink) and body parts are
# repainted by the model at moderate strength; shapes (alpha) stay the code-drawn ones, so
# builds, heights and faces stay recognisable. Results: build/cache/rig_ai/.
# ===========================================================================
RIG_OUT = CACHE / "rig_ai"
HEAD_STRENGTH = 0.6
BODY_STRENGTH = 0.5


def _neg(name):
    return NEG if C.DESIGN[name].get("female") else NEG + ", " + NEG_MALE


def _keep_alpha(ai, orig):
    out = ai.convert("RGBA")
    out.putalpha(orig.getchannel("A"))
    return out


def rig_head(name, expr):
    import rig
    RIG_OUT.mkdir(parents=True, exist_ok=True)
    fn = lambda m, b, part: RIG_OUT / f"{name}_{expr}_{m}_{int(b)}_{part}.png"
    if all(fn(m, b, p).exists() for m in (0, 1, 2) for b in (0, 1) for p in ("back", "front")):
        return
    prompt = f"{EXPR_TXT[expr]}, {PROMPTS.get(name, '')}, {POS}"
    neg = _neg(name)
    seed = sum(map(ord, name)) * 7 + 11
    gen = lambda m, b, extra="": _grade(_gen(C._render(name, expr, m, b), prompt + extra, seed, neg, HEAD_STRENGTH))
    base = gen(0, False)
    v2 = gen(2, False, ", open mouth, talking")
    bl = gen(0, True, ", closed eyes")
    frames = {(0, 0): base, (2, 0): Image.composite(v2, base, _soft_box(base.size, [MOUTH_BOX2]))}
    mb = MOUTH_BOX2
    crop = v2.crop(mb)
    half = crop.resize((crop.width, int(crop.height * 0.62)), Image.LANCZOS)
    v1 = base.copy()
    v1.paste(half, (mb[0], mb[1] + int(crop.height * 0.12)))
    frames[(1, 0)] = Image.composite(v1, base, _soft_box(base.size, [(mb[0] + 25, mb[1] + 18, mb[2] - 25, mb[3] - 30)], 12))
    em = _soft_box(base.size, EYE_BOXES2, 12)
    for m in (0, 1, 2):
        frames[(m, 1)] = Image.composite(bl, frames[(m, 0)], em)
    for (m, b), im in frames.items():
        ob, of = rig._head(name, expr, m, bool(b))
        _keep_alpha(im, of).save(fn(m, b, "front"))
        _keep_alpha(im, ob).save(fn(m, b, "back"))


# v1 bust geometry: mouth ~ (450, 560), eyes at 450±86, y 425
MOUTH_BOX2 = (380, 520, 520, 610)
EYE_BOXES2 = ((280, 360, 450, 490), (450, 360, 620, 490))


def rig_body(name):
    import rig
    RIG_OUT.mkdir(parents=True, exist_ok=True)
    out = RIG_OUT / f"{name}_torso.png"
    if out.exists():
        return
    p = rig.parts(name)
    neg = _neg(name)
    seed = sum(map(ord, name)) * 3 + 5
    desc = PROMPTS.get(name, "")
    torso = p["torso"]
    box = torso.getbbox()
    crop = torso.crop(box)
    w, h = crop.size
    gw = 512
    gh = int(round(gw * h / w / 8) * 8)
    gh = min(gh, 1024)
    ai = _grade(_gen(crop, f"full body, standing, {desc}, anime screencap, cel shading, masterpiece, best quality",
                     seed, neg + ", head, face", BODY_STRENGTH, (gw, gh)))
    full = Image.new("RGBA", torso.size, (0, 0, 0, 0))
    full.paste(_keep_alpha(ai, crop), box[:2])
    # limbs and hands: laid out on one sheet, repainted lightly together
    keys = ["upper", "fore"] + [f"hand_{k}" for k in p["hands"]]
    ims = [p["upper"][0], p["fore"][0]] + [p["hands"][k][0] for k in p["hands"]]
    W = sum(i.width for i in ims) + 20 * len(ims)
    H = max(i.height for i in ims)
    sheet = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x = 0
    pos = []
    for im in ims:
        sheet.alpha_composite(im, (x, 0))
        pos.append(x)
        x += im.width + 20
    gw = 768
    gh = max(256, int(round(gw * H / W / 8) * 8))
    ai = _grade(_gen(sheet, f"anime screencap, cel shading, {desc}, sleeves, hands", seed + 1, neg, 0.3, (gw, min(gh, 1024))))
    for k, im, x in zip(keys, ims, pos):
        _keep_alpha(ai.crop((x, 0, x + im.width, im.height)), im).save(RIG_OUT / f"{name}_{k}.png")
    full.save(out)


# ------------------------------------------------------------------ HQ anime pass (ControlNet, full quality)
APOSE = ((30, 22, "open"), (30, 22, "open"))
HEAD_CN = dict(strength=0.9, cn_scale=0.8, cn_end=0.65)
BODY_CN = dict(strength=0.88, cn_scale=1.0, cn_end=0.8)


def _hq_neg(name):
    return HQ_NEG + ("" if C.DESIGN[name].get("female") else ", " + NEG_MALE)


def _fig_gen(canvas, prompt, seed, neg, **kw):
    """Generate a tall full-figure canvas (crop to bbox, ~512 wide), return painted RGBA canvas."""
    bb = canvas.getbbox()
    bb = (max(0, bb[0] - 24), max(0, bb[1] - 24), min(canvas.width, bb[2] + 24), min(canvas.height, bb[3] + 24))
    crop = canvas.crop(bb)
    w, h = crop.size
    gh = min(1344, int(round(512 * h / w / 8)) * 8)
    gw = min(640, max(256, int(round(gh * w / h / 8)) * 8))
    ai = _color_lock(_grade(gen_cn(crop, prompt, seed, neg, size=(gw, gh), **kw)), crop)
    full = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    full.paste(ai.convert("RGBA"), bb[:2])
    return full


def _mask_to(ai, code):
    """AI paint with the code part's silhouette (edge pixels cleaned of backdrop grey)."""
    out = ai.convert("RGBA")
    a = np.asarray(code.getchannel("A"), np.float32)
    rgb = np.asarray(out.convert("RGB"), np.float32)
    dist = np.sqrt(((rgb - BGC) ** 2).sum(2))
    keep = np.clip((dist - 10) / 20, 0, 1)
    inner = np.asarray(code.getchannel("A").filter(ImageFilter.MinFilter(9)), np.float32) / 255
    a = a * np.maximum(keep, inner)
    out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out


def rig_body_hq(name):
    import rig
    C.CLEAN = True
    RIG_OUT.mkdir(parents=True, exist_ok=True)
    if (RIG_OUT / f"{name}_torso.png").exists():
        return
    seed = sum(map(ord, name)) * 3 + 5
    neg = _hq_neg(name) + ", emblem, badge, logo, patch, extra arms, extra hands"
    desc = PROMPTS.get(name, "")
    size, items = rig.layout(name, "calm", APOSE)
    by = {it["key"]: it for it in items}
    # 1) no arms -> clean torso/legs/outfit
    armless = rig.compose(size, items, {"head_back", "torso", "head_front"})
    ai1 = _fig_gen(armless, f"{desc}, full body, standing, arms behind back, {HQ_POS}", seed, neg, **BODY_CN)
    torso = _mask_to(ai1, by["torso"]["im"])
    # 2) A-pose -> arms and open hand, cut back out along the rig's own pivots
    full = rig.compose(size, items)
    ai2 = _fig_gen(full, f"{desc}, full body, standing, arms at sides, {HQ_POS}", seed + 1, neg, **BODY_CN)
    up = _mask_to(rig.extract(ai2, by["upper_R"]), by["upper_R"]["im"])
    fo = _mask_to(rig.extract(ai2, by["fore_R"]), by["fore_R"]["im"])
    hands = {"open": _mask_to(rig.extract(ai2, by["hand_open_R"]), by["hand_open_R"]["im"])}
    # 3) other hand shapes on one sheet
    p = rig.parts_code(name)
    ks = [k for k in p["hands"] if k != "open"]
    ims = [p["hands"][k][0] for k in ks]
    W = sum(i.width for i in ims) + 40 * (len(ims) + 1)
    H = max(i.height for i in ims) + 80
    sheet = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    xs, x = [], 40
    for im in ims:
        sheet.alpha_composite(im, (x, 40))
        xs.append(x)
        x += im.width + 40
    gw = 768
    gh = max(256, min(768, int(round(gw * H / W / 8)) * 8))
    ai3 = _grade(gen_cn(sheet, f"anime hands, {desc.split(',')[0]}, sleeve cuffs, holding, {HQ_POS}", seed + 2,
                        neg, strength=0.7, size=(gw, gh), cn_scale=1.0, cn_end=1.0))
    for k, im, x in zip(ks, ims, xs):
        hands[k] = _mask_to(ai3.crop((x, 40, x + im.width, 40 + im.height)), im)
    up.save(RIG_OUT / f"{name}_upper.png")
    fo.save(RIG_OUT / f"{name}_fore.png")
    for k, im in hands.items():
        im.save(RIG_OUT / f"{name}_hand_{k}.png")
    torso.save(RIG_OUT / f"{name}_torso.png")
    full_dbg = rig.compose(size, items)
    return ai1, ai2, full_dbg


def _color_lock(ai, code, k=0.7, kl=0.35, r=10):
    """Keep the model's detail but pull local mean colour back to the design (hair/eye/outfit colours stay true)."""
    import cv2
    bg = Image.new("RGBA", code.size, (122, 128, 146, 255))
    bg.alpha_composite(code.convert("RGBA"))
    A = cv2.cvtColor(np.asarray(ai.convert("RGB").resize(code.size)), cv2.COLOR_RGB2LAB).astype(np.float32)
    Cd = cv2.cvtColor(np.asarray(bg.convert("RGB")), cv2.COLOR_RGB2LAB).astype(np.float32)
    s = r * 2 + 1
    d = cv2.GaussianBlur(Cd, (0, 0), r) - cv2.GaussianBlur(A, (0, 0), r)
    A[..., 0] += kl * d[..., 0]
    A[..., 1:] += k * d[..., 1:]
    out = cv2.cvtColor(np.clip(A, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)
    return Image.fromarray(out)


def _patch(base, code_base, code_var, prompt, seed, neg, strength=0.45):
    """Re-render only what changes between two code frames (mouth shape / closed eyes) on the AI base."""
    import cv2
    cb = np.asarray(code_base.convert("RGBA"), np.float32)
    cv = np.asarray(code_var.convert("RGBA"), np.float32)
    m = (np.abs(cb - cv).max(2) > 14).astype(np.uint8) * 255
    if m.sum() == 0:
        return base, Image.new("L", base.size, 0)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    ys, xs = np.nonzero(m)
    x0, y0 = max(0, xs.min() - 56), max(0, ys.min() - 56)
    x1, y1 = min(base.width, xs.max() + 56), min(base.height, ys.max() + 56)
    # code pixels shifted to the AI's local tones, pasted only where the drawing changed
    bA = np.asarray(base.convert("RGB"), np.float32)
    off = cv2.GaussianBlur(bA, (0, 0), 18) - cv2.GaussianBlur(cb[..., :3], (0, 0), 18)
    adj = np.clip(cv[..., :3] + off, 0, 255)
    mb = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None] / 255
    init = Image.fromarray((adj * mb + bA * (1 - mb)).astype(np.uint8)).convert("RGBA")
    box = (x0, y0, x1, y1)
    w, h = x1 - x0, y1 - y0
    gw = 512
    gh = max(128, int(round(gw * h / w / 8)) * 8)
    ai = gen_cn(code_var.crop(box), prompt, seed, neg, strength=strength, size=(gw, gh), cn_scale=1.0, cn_end=1.0,
                init=init.crop(box))
    ai = _color_lock(ai, init.crop(box).convert("RGBA"), k=0.8, kl=0.6, r=6)
    piece = Image.new("RGBA", base.size, (0, 0, 0, 0))
    piece.paste(ai.convert("RGBA"), (x0, y0))
    mm = cv2.GaussianBlur(cv2.dilate(m, np.ones((15, 15), np.uint8)), (0, 0), 6)
    return Image.composite(piece, base.convert("RGBA"), Image.fromarray(mm)), Image.fromarray(mm)


def rig_head_hq(name, expr):
    import rig
    C.CLEAN = True
    RIG_OUT.mkdir(parents=True, exist_ok=True)
    fn = lambda m, b, part: RIG_OUT / f"{name}_{expr}_{m}_{int(b)}_{part}.png"
    if all(fn(m, b, p).exists() for m in (0, 1, 2) for b in (0, 1) for p in ("back", "front")):
        return
    pr = f"{PROMPTS.get(name, '')}, {EXPR_TXT[expr]}, beautiful detailed face, portrait, upper body, looking at viewer, {HQ_POS}"
    neg = _hq_neg(name)
    seed = sum(map(ord, name)) * 7 + 11
    src = C._render(name, expr, 0, False)
    base = _color_lock(_grade(gen_cn(src, pr, seed, neg, size=(512, 640), **HEAD_CN)), src).convert("RGBA")
    frames = {(0, 0): base}
    for mm in (1, 2):
        frames[(mm, 0)] = _patch(base, src, C._render(name, expr, mm, False),
                                 ("open mouth, talking, " if mm == 2 else "talking, ") + pr, seed, neg)[0]
    bl, em = _patch(base, src, C._render(name, expr, 0, True), "closed eyes, " + pr, seed, neg, strength=0.6)
    for mm in (0, 1, 2):
        frames[(mm, 1)] = Image.composite(bl, frames[(mm, 0)], em)
    for (m, b), im in frames.items():
        ob, of = rig._head(name, expr, m, bool(b))
        _mask_to(im, of).save(fn(m, b, "front"))
        _mask_to(im, ob).save(fn(m, b, "back"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pregen":
        todo = used_in_timeline(sys.argv[2] if len(sys.argv) > 2 else "script/script.json")
        print(len(todo), "char/expr pairs:", todo, flush=True)
        for i, (n, e) in enumerate(todo):
            make(n, e)
            print(f"[{i + 1}/{len(todo)}] {n} {e}", flush=True)
    elif cmd == "rig":
        for n in sys.argv[2].split(","):
            rig_body(n)
            for e in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["calm"]):
                rig_head(n, e)
            print("rig ok", n, flush=True)
    elif cmd == "righq":
        for n in sys.argv[2].split(","):
            for e in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["calm"]):
                rig_head_hq(n, e)
                print("head ok", n, e, flush=True)
            rig_body_hq(n)
            print("body ok", n, flush=True)
    elif cmd == "rigpregen":
        todo = used_in_timeline(sys.argv[2])
        names = sorted({n for n, _ in todo})
        for n in names:
            rig_body(n)
            print("body", n, flush=True)
        for i, (n, e) in enumerate(todo):
            rig_head(n, e)
            print(f"[{i + 1}/{len(todo)}] {n} {e}", flush=True)
    elif cmd == "bgs":
        prompts = json.load(open(sys.argv[2]))
        for i, (k, pr) in enumerate(prompts.items()):
            make_bg(k, pr, seed=100 + i)
            print(f"[bg {i + 1}/{len(prompts)}] {k}", flush=True)
    elif cmd == "sheet":
        names = sys.argv[2].split(",")
        exprs = sys.argv[3].split(",") if len(sys.argv) > 3 else ["calm"]
        W, H = 450, 550
        sh = Image.new("RGB", (W * len(names), H * len(exprs)), (40, 44, 70))
        for i, n in enumerate(names):
            for j, e in enumerate(exprs):
                make(n, e)
                im = Image.open(path(n, e, 0, 0)).resize((W, H), Image.LANCZOS)
                sh.paste(im, (i * W, j * H), im)
        sh.save(sys.argv[4] if len(sys.argv) > 4 else "anime_sheet.jpg")
        print("ok")
