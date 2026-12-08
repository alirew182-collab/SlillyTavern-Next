"""Second cut-out pass for full-body drawings: the anime segmenter keeps painted white/pale swirls that touch
the character. Pale, unsaturated regions connected to the canvas border are background (they were generated on
a plain white background); outlines stop the flood before it reaches a white costume."""
import cv2
import numpy as np


def bg_mask(rgb, lum_t=0.86, sat_t=0.14):
    f = rgb.astype(np.float32) / 255
    mx, mn = f.max(2), f.min(2)
    pale = ((mx > lum_t) & ((mx - mn) < sat_t * np.maximum(mx, 1e-3))).astype(np.uint8)
    pale = cv2.morphologyEx(pale, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab = cv2.connectedComponents(pale, connectivity=4)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, border[border > 0])
    return bg


def edge_fade(shape, frac=0.035):
    h, w = shape
    r = max(4, int(min(h, w) * frac))
    y = np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]
    x = np.minimum(np.arange(w), np.arange(w)[::-1])[None, :]
    return np.clip(np.minimum(y, x) / r, 0, 1).astype(np.float32)


def refine(rgb, a):
    bg = bg_mask(rgb).astype(np.float32)
    bg = cv2.GaussianBlur(bg, (0, 0), 1.5)
    return np.clip(a * (1 - bg), 0, 1) * edge_fade(a.shape)
