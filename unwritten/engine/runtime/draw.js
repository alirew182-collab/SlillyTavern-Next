// Drawing primitives for the cel-shaded look: colours, Path2D builders, hard-edged cel shadows,
// rim light, variable-weight line art and tapered strokes. Pure functions, no randomness.

export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;

// ---------- colour ----------
export function hex(c) {
  if (Array.isArray(c)) return c;
  const n = parseInt(c.replace('#', ''), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}
export const rgba = (c, a = 1) => {
  c = hex(c);
  return `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
};
export const mix = (a, b, t) => {
  a = hex(a); b = hex(b);
  return [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
};
export const mul = (c, k) => hex(c).map((v) => clamp(v * k, 0, 255));
export const lighten = (c, t) => mix(c, [255, 255, 255], t);

// anime palette rules: shadows go darker AND cooler, line art is a dark shade of the object colour
const COOL = [54, 44, 112];
export const shadow1 = (c) => mix(mul(c, 0.74), COOL, 0.16);
export const shadow2 = (c) => mix(mul(c, 0.52), COOL, 0.26);
export const lineOf = (c) => mix(mul(c, 0.32), [22, 16, 34], 0.55);

// ---------- paths ----------
// smooth closed path through points (Catmull-Rom -> cubic Bezier)
export function smoothPath(pts, closed = true, tension = 0.5) {
  const p = new Path2D();
  const n = pts.length;
  if (n < 2) return p;
  p.moveTo(pts[0][0], pts[0][1]);
  const last = closed ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n], p3 = pts[(i + 2) % n];
    const a = closed || i > 0 ? p0 : p1;
    const d = closed || i < n - 2 ? p3 : p2;
    const k = tension / 3;
    p.bezierCurveTo(p1[0] + (p2[0] - a[0]) * k, p1[1] + (p2[1] - a[1]) * k,
      p2[0] - (d[0] - p1[0]) * k, p2[1] - (d[1] - p1[1]) * k, p2[0], p2[1]);
  }
  if (closed) p.closePath();
  return p;
}

// sample a smooth open curve to a polyline (for tapered strokes)
export function sampleCurve(pts, steps = 10) {
  const out = [];
  const n = pts.length;
  for (let i = 0; i < n - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(n - 1, i + 2)];
    for (let s = 0; s < steps; s++) {
      const t = s / steps, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map((k) => 0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 +
        (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)));
    }
  }
  out.push(pts[n - 1]);
  return out;
}

// filled ribbon along a curve whose width follows profile(u) (u = 0..1 along the curve)
export function ribbon(pts, width, profile = (u) => Math.sin(Math.PI * clamp(u * 0.92 + 0.04))) {
  const s = sampleCurve(pts, 8);
  const L = [], R = [];
  for (let i = 0; i < s.length; i++) {
    const a = s[Math.max(0, i - 1)], b = s[Math.min(s.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1];
    const len = Math.hypot(dx, dy) || 1;
    dx /= len; dy /= len;
    const w = width * profile(i / (s.length - 1)) / 2;
    L.push([s[i][0] - dy * w, s[i][1] + dx * w]);
    R.push([s[i][0] + dy * w, s[i][1] - dx * w]);
  }
  const p = new Path2D();
  p.moveTo(L[0][0], L[0][1]);
  for (const q of L) p.lineTo(q[0], q[1]);
  for (let i = R.length - 1; i >= 0; i--) p.lineTo(R[i][0], R[i][1]);
  p.closePath();
  return p;
}

export function taper(ctx, pts, width, color, profile) {
  ctx.fillStyle = rgba(color);
  ctx.fill(ribbon(pts, width, profile));
}

export const TAPER_IN = (u) => clamp(u * 3) * (1 - 0.85 * u);      // thick near start, sharp tip
export const TAPER_BOTH = (u) => Math.sin(Math.PI * clamp(u));
export const TAPER_TAIL = (u) => 0.35 + 0.65 * Math.sin(Math.PI * clamp(u * 0.7 + 0.15));

export function ellipsePath(cx, cy, rx, ry, rot = 0) {
  const p = new Path2D();
  p.ellipse(cx, cy, Math.max(0.01, rx), Math.max(0.01, ry), rot, 0, Math.PI * 2);
  return p;
}

export function shifted(path, dx, dy) {
  const p = new Path2D();
  p.addPath(path, new DOMMatrix().translate(dx, dy));
  return p;
}

const BIG = 1e5;
function outside(path) {          // everything except path (use with evenodd)
  const p = new Path2D();
  p.rect(-BIG, -BIG, 2 * BIG, 2 * BIG);
  p.addPath(path);
  return p;
}

// ---------- cel shading ----------
// The lighting rig for the whole show: key light from upper-left, cool rim from upper-right/behind.
export const LIGHT = { key: [-0.55, -0.83], rim: [0.86, -0.5] };
const LIGHT0 = { key: [...LIGHT.key], rim: [...LIGHT.rim] };
// a mirrored figure (facing left) flips its local x; flip the light too so the scene keeps one key-light direction
export function mirrorLight(m) {
  LIGHT.key[0] = LIGHT0.key[0] * (m ? -1 : 1);
  LIGHT.rim[0] = LIGHT0.rim[0] * (m ? -1 : 1);
}

// region of `path` NOT covered by `path` shifted by (dx,dy): a hard-edged crescent on the far side
function crescent(ctx, path, dx, dy, color, alpha = 1) {
  ctx.save();
  ctx.clip(path);
  ctx.globalAlpha *= alpha;
  ctx.fillStyle = rgba(color);
  ctx.fill(outside(shifted(path, dx, dy)), 'evenodd');
  ctx.restore();
}

/**
 * Fill a part with base colour + hard cel shadow + optional rim light.
 * size: shadow crescent width (local units). rim: {color, w} or null. light: override key light dir.
 */
export function cel(ctx, path, base, { size = 10, rim = null, key = LIGHT.key, dark = null, dark2 = 0, extra = null } = {}) {
  ctx.fillStyle = rgba(base);
  ctx.fill(path);
  if (size > 0) crescent(ctx, path, key[0] * size, key[1] * size, dark || shadow1(base));
  if (dark2 > 0) crescent(ctx, path, key[0] * dark2, key[1] * dark2, shadow2(base));
  if (extra) extra();
  if (rim && rim.w > 0) {
    crescent(ctx, path, -LIGHT.rim[0] * rim.w, -LIGHT.rim[1] * rim.w, rim.color, rim.alpha ?? 0.9);
  }
}

// shadow cast by `caster` onto `receiver` (e.g. bangs on forehead, chin on neck): hard edge, clipped
export function castShadow(ctx, receiver, caster, dx, dy, color, alpha = 1) {
  ctx.save();
  ctx.clip(receiver);
  ctx.globalAlpha *= alpha;
  ctx.fillStyle = rgba(color);
  ctx.fill(shifted(caster, dx, dy));
  ctx.restore();
}

/**
 * Variable-weight outline: a thick pass only OUTSIDE the shape, offset to the shadow side, then a thin
 * pass on the edge. Lines are thin on the lit side and heavy on the shadow side, like inked cels.
 */
// line weight compensation: the camera zooms the drawing, but inked cels keep similar pen widths on screen,
// so close-ups get relatively thinner lines (set per frame by the scene renderer; 1 on sheets / wide shots)
export const INK = { k: 1 };
export function ink(ctx, path, color, w = 3, heavy = 1.9) {
  const c = rgba(color);
  w *= INK.k;
  ctx.save();
  ctx.clip(outside(path), 'evenodd');
  ctx.strokeStyle = c;
  ctx.lineJoin = 'round';
  ctx.lineCap = 'round';
  ctx.lineWidth = w * heavy;
  ctx.stroke(shifted(path, -LIGHT.key[0] * w * 0.55, -LIGHT.key[1] * w * 0.55));
  ctx.restore();
  ctx.strokeStyle = c;
  ctx.lineJoin = 'round';
  ctx.lineCap = 'round';
  ctx.lineWidth = w;
  ctx.stroke(path);
}

// ink a part but skip the stretch of its outline that lies inside neighbouring parts (no seams at joints)
export function inkOutside(ctx, path, others, color, w = 3, heavy = 1.9) {
  ctx.save();
  const o = new Path2D();
  o.rect(-BIG, -BIG, 2 * BIG, 2 * BIG);
  for (const q of others) o.addPath(q);
  ctx.clip(o, 'evenodd');
  ink(ctx, path, color, w, heavy);
  ctx.restore();
}

// full part: cel fill + ink
export function part(ctx, path, base, opts = {}) {
  cel(ctx, path, base, opts);
  if (opts.line !== false) ink(ctx, path, opts.lineColor || lineOf(base), opts.lw ?? 3, opts.heavy ?? 1.9);
}

// transform helpers (local rig space)
export function withT(ctx, x, y, rot, sx, sy, fn) {
  ctx.save();
  ctx.translate(x, y);
  if (rot) ctx.rotate(rot);
  if (sx !== 1 || sy !== 1) ctx.scale(sx, sy);
  fn();
  ctx.restore();
}

export const deg = (d) => (d * Math.PI) / 180;
