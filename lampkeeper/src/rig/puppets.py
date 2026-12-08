#!/usr/bin/env python3
"""Puppet drawings for the cut-out rig. One base drawing per (character, pose) from Animagine XL + IP-Adapter
reference (build/refs/<char>.png), then *drawn replacement parts* for the face via inpainting only inside the
eye / mouth masks found by DWPose: eyes half / closed, mouth small / open. Motion itself is done by rig/anim.py.

    FAST=1 python src/rig/puppets.py <char> <pose> "<pose prompt>" <seed>
Outputs build/puppets/<char>_<pose>/{base,eyes_half,eyes_closed,mouth_mid,mouth_open}.png + rig.json
"""
import json, os, sys
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gen  # noqa: E402
from rig import detect  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "puppets"
VAR = {
    "eyes_half": ("eyes", "half-closed eyes, sleepy eyes, eyelashes", 0.62),
    "eyes_closed": ("eyes", "closed eyes, eyelashes", 0.72),
    "mouth_mid": ("mouth", "open mouth, talking, small open mouth", 0.62),
    "mouth_open": ("mouth", "open mouth, shouting, teeth", 0.72),
}

def masks(kp, sc, shape):
    h, w = shape
    f = kp[23:91]
    eye_w = np.linalg.norm(f[39] - f[36]) + 1e-3
    m = {}
    me = np.zeros((h, w), np.uint8)
    for a, b in ((36, 42), (42, 48)):
        hull = cv2.convexHull(f[a:b].astype(np.int32))
        cv2.fillConvexPoly(me, hull, 255)
    k = int(eye_w * 0.55) | 1
    m["eyes"] = cv2.dilate(me, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    mm = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(mm, cv2.convexHull(f[48:60].astype(np.int32)), 255)
    mw = np.linalg.norm(f[54] - f[48]) + 1e-3
    k2 = int(mw * 0.5) | 1
    mm = cv2.dilate(mm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k2, k2)))
    # let the jaw drop: extend the mouth mask downward
    mm = np.maximum(mm, np.roll(mm, int(mw * 0.35), axis=0))
    m["mouth"] = mm
    return m

def proc_eyes(rgb, kp, alpha):
    """Hand-made style eyelids (SDXL inpaint refuses to close anime eyes): fill the eye with lid skin and draw the
    lash line, like an animator's replacement drawing. Returns (half, closed, mask)."""
    f = kp[23:91]
    H, W = alpha.shape
    half, closed = rgb.copy(), rgb.copy()
    mask = np.zeros((H, W), np.uint8)
    lum = rgb.astype(np.float32).mean(2)
    for a in (36, 42):
        e = f[a:a + 6]
        c0, c1 = e[0], e[3]                       # corners
        w = np.linalg.norm(c1 - c0) + 1e-3
        cx, cy = (c0 + c1) / 2
        ang = np.degrees(np.arctan2(c1[1] - c0[1], c1[0] - c0[0]))
        ax, ay = 0.72 * w, 0.62 * w               # anime eyes are larger than the landmark hull
        ecy = cy - 0.02 * w
        reg = np.zeros((H, W), np.uint8)
        cv2.ellipse(reg, (int(cx), int(ecy)), (int(ax), int(ay)), ang, 0, 360, 255, -1)
        # lid skin: median colour of the cheek band just under the eye
        band = np.zeros((H, W), np.uint8)
        cv2.ellipse(band, (int(cx), int(cy + 0.95 * w)), (int(0.6 * w), int(0.18 * w)), ang, 0, 360, 255, -1)
        sel = (band > 0) & (alpha > 0.5)
        bl = lum[sel] if sel.sum() > 20 else None
        skin = (rgb[sel][(bl >= np.percentile(bl, 55)) & (bl <= np.percentile(bl, 90))].mean(0)
                if bl is not None else np.array([235, 205, 190]))
        dark = rgb[(reg > 0)][lum[reg > 0] < np.percentile(lum[reg > 0], 6)]
        lash = (dark.mean(0) * 0.8 if len(dark) else np.array([40, 25, 30])).astype(np.float32)
        th = max(2, int(w * 0.07))
        # closed: whole eye is lid; lash line is a gentle downward arc through the lower third
        sk = np.zeros_like(rgb); sk[:] = skin
        shade = np.clip(1.0 - 0.08 * ((np.mgrid[0:H, 0:W][0] - (ecy - ay)) / (2 * ay + 1e-3)), 0.85, 1.0)[..., None]
        lid = (sk * shade).astype(np.uint8)
        # keep hair strands that cross the eye: pixels near the hair colour, outside the landmark eye core
        bh = np.zeros((H, W), np.uint8)
        by = f[17:27, 1].min()
        cv2.rectangle(bh, (int(cx - w), int(by - 0.9 * w)), (int(cx + w), int(by - 0.25 * w)), 255, -1)
        fd = np.linalg.norm(rgb.astype(np.float32) - skin, axis=2)
        hs = (bh > 0) & (alpha > 0.5) & (fd > 70)
        core = np.zeros((H, W), np.uint8)
        cv2.fillConvexPoly(core, cv2.convexHull(e.astype(np.int32)), 255)
        core = cv2.dilate(core, np.ones((int(w * 0.2) | 1,) * 2, np.uint8))
        if hs.sum() > 50:
            hair = np.median(rgb[hs], 0).astype(np.float32)
            keep = (np.linalg.norm(rgb.astype(np.float32) - hair, axis=2) < 55) & (core == 0)
            keep = cv2.morphologyEx(keep.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
            reg = np.where(keep, 0, reg).astype(np.uint8)
        rf = cv2.GaussianBlur(reg.astype(np.float32) / 255, (0, 0), max(1.5, w * 0.05))[..., None]
        closed = (lid * rf + closed * (1 - rf)).astype(np.uint8)
        t = np.linspace(0, 1, 24)
        R = np.array([[np.cos(np.radians(ang)), -np.sin(np.radians(ang))], [np.sin(np.radians(ang)), np.cos(np.radians(ang))]])
        arc = np.stack([(t - 0.5) * 2 * ax * 0.92, 0.18 * w + 0.16 * w * np.sin(np.pi * t)], 1) @ R.T + [cx, ecy]
        cv2.polylines(closed, [arc.astype(np.int32)], False, lash.tolist(), th, cv2.LINE_AA)
        # half: upper half of the eye is lid, lid edge drawn as a heavier line
        up = np.zeros((H, W), np.uint8)
        cv2.ellipse(up, (int(cx), int(ecy + 0.1 * w)), (int(ax), int(ay + 0.1 * w)), ang, 180, 360, 255, -1)
        up = np.minimum(up, cv2.dilate(reg, np.ones((3, 3), np.uint8)))
        up = np.minimum(up, reg)
        uf = cv2.GaussianBlur(up.astype(np.float32) / 255, (0, 0), max(1.5, w * 0.04))[..., None]
        half = (lid * uf + half * (1 - uf)).astype(np.uint8)
        line = np.stack([(t - 0.5) * 2 * ax * 0.95, 0.1 * w - 0.08 * w * np.sin(np.pi * t)], 1) @ R.T + [cx, ecy]
        cv2.polylines(half, [line.astype(np.int32)], False, lash.tolist(), th + 1, cv2.LINE_AA)
        mask = np.maximum(mask, cv2.dilate(reg, np.ones((int(w * 0.25) | 1,) * 2, np.uint8)))
    return half, closed, mask


def _rss():
    try:
        return int(open("/proc/self/statm").read().split()[1]) * 4096 // 2**20
    except Exception:
        return -1


def inpaint(base_rgb, mask, prompt, seed, ref, strength):
    """Inpaint a 1024x1024 crop around the mask (upscaled) and paste back with a feathered edge."""
    import torch
    from PIL import Image
    from diffusers import StableDiffusionXLInpaintPipeline
    p = gen.pipe(ipa=False)   # no IP-Adapter here: the surrounding face carries the identity, and it saves ~2 GB RAM
    if "inp" not in gen._P:
        # build from the shared components directly (from_pipe duplicated ~5 GB of weights on CPU)
        comp = {k: v for k, v in p.components.items()
                if k in ("vae", "text_encoder", "text_encoder_2", "tokenizer", "tokenizer_2", "unet", "scheduler")}
        # the inpaint pipe feeds the image to the VAE in the UNet dtype: give it its own bf16 VAE copy (~170 MB)
        import copy
        comp["vae"] = copy.deepcopy(p.vae).to(torch.bfloat16)
        gen._P["inp"] = StableDiffusionXLInpaintPipeline(**comp)
        print("    inpaint pipe ready, rss", _rss(), flush=True)
        gen._P["inp"].set_progress_bar_config(disable=True)
        gen._P["inp"].enable_attention_slicing()   # lower peak RAM on CPU
        gen._P["inp"].vae.enable_slicing()
    ip = gen._P["inp"]
    ys, xs = np.where(mask > 0)
    cx, cy = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2
    half = int(max(xs.max() - xs.min(), ys.max() - ys.min()) * 1.6) // 2
    half = max(half, 112)
    H, W = mask.shape
    x0, y0 = max(0, cx - half), max(0, cy - half)
    x1, y1 = min(W, cx + half), min(H, cy + half)
    crop = base_rgb[y0:y1, x0:x1]; cm = mask[y0:y1, x0:x1]
    S = 768
    ci = Image.fromarray(cv2.resize(crop, (S, S), interpolation=cv2.INTER_LANCZOS4))
    mi = Image.fromarray(cv2.resize(cm, (S, S), interpolation=cv2.INTER_LINEAR))
    steps = int(os.environ.get("FAST_STEPS", "8")) if gen.USE_FAST else 24
    cfg = 5.0 if gen.USE_FAST else 6.0
    kw = {"eta": 0.5} if gen.USE_FAST else {}
    print("    inpaint start, rss", _rss(), flush=True)
    out = ip(prompt=f"{gen.PRE}, {prompt}", negative_prompt=gen.NEG, image=ci, mask_image=mi, width=S, height=S,
             strength=strength, num_inference_steps=max(steps, int(round(steps / strength))), guidance_scale=cfg,
             generator=torch.Generator().manual_seed(seed), **kw).images[0]
    o = cv2.resize(np.asarray(out), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    feather = cv2.GaussianBlur(cm.astype(np.float32) / 255, (0, 0), max(2, half / 40))[..., None]
    res = base_rgb.copy()
    res[y0:y1, x0:x1] = (o * feather + crop * (1 - feather)).astype(np.uint8)
    return res

NEG_CROP = ("cropped, out of frame, cut off, close-up, upper body, feet out of frame, "
            "panties, upskirt, bare thighs, miniskirt, cleavage, "
            "energy effects, swirling, smoke, particles, speed lines, scenery, detailed background")


def _pre(prompt):
    return "full body, standing on ground, shoes, plain white background, " if "full body" in prompt else ""


def base_only(char, prompt, seed, dirname, w=832, h=1216):
    d = OUT / dirname; d.mkdir(parents=True, exist_ok=True)
    full = "full body" in prompt
    if full:
        w, h = 768, 1344
    if not (d / "base.png").exists():
        gen.render(d / "base.png", _pre(prompt) + "{" + char + "}" + f", {prompt}, simple background, white background", seed=seed, w=w, h=h,
                   ref=ROOT / "build" / "refs" / f"{char}.png", scale=0.3 if full else 0.5,
                   neg_extra=NEG_CROP if full else "")


def build(char, pose, prompt, seed, w=832, h=1216, only=None, dirname=None):
    d = OUT / (dirname or f"{char}_{pose}"); d.mkdir(parents=True, exist_ok=True)
    ref = ROOT / "build" / "refs" / f"{char}.png"
    tag = "{" + char + "}"
    base = d / "base.png"
    if not base.exists():
        gen.render(base, _pre(prompt) + f"{tag}, {prompt}, simple background, white background", seed=seed, w=w, h=h, ref=ref, scale=0.5,
                   neg_extra=NEG_CROP if "full body" in prompt else "")
    if not (d / "det.json").exists():   # ONNX models in a child process: keeps the SDXL process under the RAM limit
        import subprocess
        subprocess.run([sys.executable, str(Path(__file__).with_name("detect.py")), "--save", str(base), str(d)], check=True)
    det = json.loads((d / "det.json").read_text())
    rgb = cv2.cvtColor(cv2.imread(str(base)), cv2.COLOR_BGR2RGB)
    a = cv2.imread(str(d / "alpha.png"), 0).astype(np.float32) / 255
    kp, sc, box = np.array(det["kp"], np.float32), np.array(det["score"], np.float32), det["box"]
    m = masks(kp, sc, a.shape)
    face_ok = bool(sc[23:91].mean() > 0.45)
    rig = {"size": [int(rgb.shape[1]), int(rgb.shape[0])], "box": [int(v) for v in box], "kp": kp.round(1).tolist(), "score": sc.round(3).tolist(),
           "face_ok": face_ok, "parts": []}
    if face_ok and (only is None or any(n.startswith("eyes") for n in only)):
        eh, ec, em = proc_eyes(rgb, kp, a)          # eyelids are drawn, not generated
        cv2.imwrite(str(d / "eyes_half.png"), cv2.cvtColor(eh, cv2.COLOR_RGB2BGR))
        cv2.imwrite(str(d / "eyes_closed.png"), cv2.cvtColor(ec, cv2.COLOR_RGB2BGR))
        m["eyes"] = em
    for name, (region, pr, st) in VAR.items():
        if only is not None and name not in only:
            continue
        if not face_ok:
            break
        f = d / f"{name}.png"
        if not f.exists():
            r = inpaint(rgb, m[region], f"{tag}, {pr}", seed + 7, ref, st)
            import gc; gc.collect()
            cv2.imwrite(str(f), cv2.cvtColor(r, cv2.COLOR_RGB2BGR))
            print("   ", f.name, flush=True)
        rig["parts"].append(name)
    for region in ("eyes", "mouth"):
        cv2.imwrite(str(d / f"mask_{region}.png"), m[region])
    (d / "rig.json").write_text(json.dumps(rig))
    return d

if __name__ == "__main__":
    c, p, pr, s = sys.argv[1:5]
    build(c, p, pr, int(s), only=sys.argv[5].split(",") if len(sys.argv) > 5 else None)
