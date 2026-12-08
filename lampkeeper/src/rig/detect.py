"""Rig helpers (CPU, ONNX): anime-seg (skytnt, Apache-2.0) cut-out + DWPose RTMPose-l wholebody (Apache-2.0) keypoints.
Used once per puppet drawing; nothing here generates motion."""
import cv2, numpy as np, onnxruntime as ort, os
M = "/home/user/models"
_s = {}
def sess(p):
    if p not in _s:
        o = ort.SessionOptions(); o.intra_op_num_threads = 4
        _s[p] = ort.InferenceSession(p, o, providers=["CPUExecutionProvider"])
    return _s[p]

def alpha(rgb):
    """rgb uint8 HxWx3 -> float alpha HxW (0..1)."""
    s = 1024; h, w = rgb.shape[:2]; r = s / max(h, w)
    nh, nw = int(h * r), int(w * r); ph, pw = (s - nh) // 2, (s - nw) // 2
    x = np.zeros((s, s, 3), np.float32)
    x[ph:ph + nh, pw:pw + nw] = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA) / 255.0
    m = sess(f"{M}/animseg/isnetis.onnx").run(None, {"img": x.transpose(2, 0, 1)[None]})[0][0, 0]
    m = m[ph:ph + nh, pw:pw + nw]
    return np.clip(cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR), 0, 1)

def pose(rgb, box):
    """RTMPose wholebody on a crop box (x0,y0,x1,y1). Returns (133,2) keypoints and (133,) scores.
    0 nose 1/2 eyes 3/4 ears 5/6 shoulders 7/8 elbows 9/10 wrists 11/12 hips 13/14 knees 15/16 ankles,
    23-90 face (68 pts: 23+36..41 right eye, 23+42..47 left eye, 23+48..67 mouth), 91-132 hands."""
    x0, y0, x1, y1 = box; c = np.array([(x0 + x1) / 2, (y0 + y1) / 2], np.float32)
    w, h = (x1 - x0) * 1.25, (y1 - y0) * 1.25
    if w / h > 288 / 384: h = w * 384 / 288
    else: w = h * 288 / 384
    sc = np.array([w, h], np.float32)
    src = np.float32([c - sc / 2, [c[0] + sc[0] / 2, c[1] - sc[1] / 2], [c[0] - sc[0] / 2, c[1] + sc[1] / 2]])
    dst = np.float32([[0, 0], [288, 0], [0, 384]])
    crop = cv2.warpAffine(rgb, cv2.getAffineTransform(src, dst), (288, 384), flags=cv2.INTER_LINEAR).astype(np.float32)
    crop = (crop - [123.675, 116.28, 103.53]) / [58.395, 57.12, 57.375]
    sx, sy = sess(f"{M}/dwpose/dw-ll_ucoco_384.onnx").run(None, {"input": crop.transpose(2, 0, 1)[None].astype(np.float32)})
    lx, ly = sx[0].argmax(1) / 2.0, sy[0].argmax(1) / 2.0
    score = np.minimum(sx[0].max(1), sy[0].max(1))
    kp = np.stack([lx, ly], 1) / [288, 384] * sc + c - sc / 2
    return kp.astype(np.float32), score

def analyse(path):
    rgb = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
    a = alpha(rgb); ys, xs = np.where(a > 0.5)
    box = (xs.min(), ys.min(), xs.max(), ys.max())
    kp, sc = pose(rgb, box)
    return rgb, a, kp, sc, box

if __name__ == "__main__":
    import sys, json
    if sys.argv[1] == "--save":   # detect.py --save base.png outdir  → alpha.png + det.json (run as a subprocess)
        rgb, a, kp, sc, box = analyse(sys.argv[2])
        cv2.imwrite(os.path.join(sys.argv[3], "alpha.png"), (a * 255).astype(np.uint8))
        json.dump({"kp": kp.tolist(), "score": sc.tolist(), "box": [int(v) for v in box]},
                  open(os.path.join(sys.argv[3], "det.json"), "w"))
        sys.exit(0)
    for p in sys.argv[1:]:
        rgb, a, kp, sc, box = analyse(p)
        v = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR) // 2 + (a[..., None] * 127).astype(np.uint8)
        for i, (x, y) in enumerate(kp):
            col = (0, 0, 255) if i < 23 else (0, 255, 0) if i < 91 else (255, 0, 0)
            if sc[i] > 0.3: cv2.circle(v, (int(x), int(y)), 3 if i >= 23 else 6, col, -1)
        out = os.path.splitext(os.path.basename(p))[0]
        cv2.imwrite(f"/tmp/claude-0/-home-user-SlillyTavern-Next/e32f50dd-cc87-5ed0-8c19-be02c5ec5bde/scratchpad/kp_{out}.jpg", v)
        print(p, box, "body", np.round(sc[:17], 2))
