// Virtual camera. A shot names a framing (wide / full / medium / close / xclose) and targets; the camera
// computes a view rectangle in world units for ANY aspect ratio, so the same scene reframes itself for
// 16:9 and 9:16. Moves (pushIn, pullOut, panL, panR, tiltUp, tiltDown, drift, static) are eased with GSAP.
import { noise1 } from './rand.js';

const ease = (name) => (window.gsap ? window.gsap.parseEase(name) : (x) => x);

// target box for a framing, from a character's anchors (world units, feet at y=0)
function boxFor(kind, T) {
  const a = T.a;
  const half = Math.max(150, a.width * 0.55);
  switch (kind) {
    case 'wide': case 'full': return { l: T.x - half, r: T.x + half, t: a.crown - 90, b: 60 };
    case 'medium': return { l: T.x - half, r: T.x + half, t: a.crown - 60, b: a.hip + 90 };
    case 'close': return { l: T.x - half * 0.75, r: T.x + half * 0.75, t: a.crown - 40, b: a.chest + 50 };
    case 'xclose': return { l: T.x - 120, r: T.x + 120, t: a.eye - 95, b: a.eye + 85 };
    default: return { l: T.x - half, r: T.x + half, t: a.crown - 90, b: 60 };
  }
}

/**
 * Base view {cx, cy, h} for a shot. targets: [{x, a: anchors, speaking}]. aspect = W/H.
 */
export function frame(kind, targets, aspect, opts = {}) {
  let use = targets;
  const tall = aspect < 1;
  const union = (ts) => ts.map((T) => boxFor(kind, T)).reduce((u, b) => ({
    l: Math.min(u.l, b.l), r: Math.max(u.r, b.r), t: Math.min(u.t, b.t), b: Math.max(u.b, b.b) }));
  let B = union(use);
  let h = (B.b - B.t) * (kind === 'wide' ? (tall ? 1.1 : 1.5) : kind === 'full' ? 1.08 : 1.0);
  const needW = (B.r - B.l) * 1.12;
  if (h * aspect < needW) h = needW / aspect;
  // vertical format: a group shot that would need a huge zoom-out collapses onto the speaker
  if (tall && !opts.noCollapse && use.length > 1 && h > (B.b - B.t) * 2.2) {
    const sp = use.find((T) => T.speaking) || use[0];
    use = [sp];
    B = union(use);
    h = Math.max((B.b - B.t) * 1.0, (B.r - B.l) * 1.12 / aspect);
  }
  if (tall && kind !== 'wide' && kind !== 'full') h *= 1.18;        // breathing room under the face for captions
  let cx = (B.l + B.r) / 2;
  // faces sit a little high (rule of thirds); in 9:16 keep heads in the upper half, never cropped
  let cy = B.t + h * (tall ? 0.47 : 0.5);
  if (kind === 'close' || kind === 'xclose') cy = B.t + h * (tall ? 0.44 : 0.47);
  if (kind === 'wide' || kind === 'full') cy = (B.t + B.b) / 2 - h * 0.03;     // group centred, a bit more wall than floor
  // lead room: shift toward the side the subject looks to
  if (use.length === 1 && opts.facing && kind !== 'wide') cx += opts.facing * h * aspect * (tall ? 0.04 : 0.09);
  return { cx, cy, h, focus: use.map((T) => T.name) };
}

/** Apply a camera move over the shot (u = 0..1) and continuous micro-motion. */
export function move(base, mv, u, t, aspect, key = 'cam') {
  const e = ease(mv?.ease || 'sine.inOut')(Math.min(1, Math.max(0, u)));
  const amt = mv?.amount ?? 1;
  let { cx, cy, h } = base;
  const w = h * aspect;
  switch (mv?.type || mv) {
    case 'pushIn': h *= 1 + 0.09 * amt * (1 - e) - 0.03 * amt * e; break;
    case 'pullOut': h *= 1 - 0.05 * amt + 0.1 * amt * e; break;
    case 'panL': cx += w * 0.06 * amt * (1 - 2 * e); break;
    case 'panR': cx -= w * 0.06 * amt * (1 - 2 * e); break;
    case 'tiltUp': cy += h * 0.05 * amt * (1 - 2 * e); break;
    case 'tiltDown': cy -= h * 0.05 * amt * (1 - 2 * e); break;
    case 'dolly': cx += w * 0.08 * amt * (1 - 2 * e); h *= 1.02 - 0.04 * e; break;
    default: break;
  }
  // always-alive camera: very slow drift (handheld feel, never perfectly still)
  const d = mv?.type === 'locked' ? 0 : 1;
  cx += noise1(`${key}x`, t * 0.25) * h * 0.004 * d;
  cy += noise1(`${key}y`, t * 0.22) * h * 0.003 * d;
  return { cx, cy, h };
}

export function worldToScreen(view, W, H) {
  const s = H / view.h;
  return { s, tx: W / 2 - view.cx * s, ty: H / 2 - view.cy * s };
}
