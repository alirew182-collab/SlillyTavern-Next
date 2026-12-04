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
    global _pipe
    if _pipe is None:
        import torch
        from diffusers import LCMScheduler, StableDiffusionImg2ImgPipeline
        torch.set_num_threads(os.cpu_count() or 4)
        p = StableDiffusionImg2ImgPipeline.from_single_file(MODEL, torch_dtype=torch.float32, safety_checker=None)
        p.load_lora_weights("latent-consistency/lcm-lora-sdv1-5")
        p.fuse_lora()
        p.scheduler = LCMScheduler.from_config(p.scheduler.config)
        p.set_progress_bar_config(disable=True)
        _pipe = p
    return _pipe


def _gen(src, prompt, seed, neg=NEG, strength=STRENGTH, size=None):
    import torch
    bg = Image.new("RGBA", src.size, (122, 128, 146, 255))
    bg.alpha_composite(src)
    x = bg.convert("RGB").resize(size or (GW, GH), Image.LANCZOS)
    im = pipe()(prompt, negative_prompt=neg, image=x, strength=strength, num_inference_steps=8,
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
    t2i = StableDiffusionPipeline(**pipe().components)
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
HEAD_STRENGTH = 0.45
BODY_STRENGTH = 0.38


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
