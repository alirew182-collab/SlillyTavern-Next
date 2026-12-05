// Hair as clusters of pointed locks: back mass (behind the body), cap, side locks, bangs (front),
// hard-edged shadow under the bangs, an "angel ring" highlight band, streaks, buns and beards.
// Each lock sways around its root (secondary motion) driven by time and head motion.
import { cel, ink, ribbon, rgba, mix, shadow1, shadow2, lineOf, smoothPath, castShadow, taper, clamp,
  ellipsePath, TAPER_BOTH, lighten, LIGHT } from '../draw.js';
import { fx } from './face.js';
import { noise1 } from '../rand.js';

const LOCK = (u) => Math.pow(1 - u, 0.85) * (0.6 + 0.4 * Math.min(1, u * 3.5));

function rot(p, o, a) {
  const c = Math.cos(a), s = Math.sin(a);
  const x = p[0] - o[0], y = p[1] - o[1];
  return [o[0] + x * c - y * s, o[1] + x * s + y * c];
}

// lock = { p: [[x,y]...] root..tip, w, key }
function swayLock(L, st, k) {
  const len = Math.hypot(L.p[L.p.length - 1][0] - L.p[0][0], L.p[L.p.length - 1][1] - L.p[0][1]);
  const flex = clamp(len / 120, 0.15, 2.2) * (L.stiff ?? 1);
  const time = st.time || 0;
  const a = (noise1(`hair${k}`, time * 0.55) * 0.045 + Math.sin(time * 1.9 + k * 1.3) * 0.018 + (st.hairLag || 0) * 0.5) * flex;
  return L.p.map((q, i) => (i === 0 ? q : rot(q, L.p[0], a * (i / (L.p.length - 1)))));
}

function lockPath(L, st, k, t) {
  const pts = swayLock(L, st, k).map(([x, y]) => [fx(x, y, t), y]);
  return ribbon(pts, L.w, L.profile || LOCK);
}

const SIDE = (s, pts) => pts.map(([x, y]) => [s * x, y]);

// ---------- hairstyle generators (head space, W ~ 50) ----------
const STYLES = {
  messy(H) {
    const cap = [[-56, -4], [-60, -46], [-48, -80], [-26, -100], [0, -106], [26, -102], [48, -84], [60, -48], [56, -4],
      [40, -38], [0, -50], [-40, -38]];
    const crown = [
      { p: [[-20, -80], [-46, -98], [-66, -96]], w: 30 }, { p: [[-8, -90], [-26, -108], [-46, -112]], w: 30 },
      { p: [[2, -94], [12, -112], [26, -118]], w: 26 }, { p: [[14, -88], [36, -104], [52, -108]], w: 30 },
      { p: [[22, -76], [50, -88], [68, -86]], w: 28 },
    ];
    const bangs = [
      { p: [[-14, -86], [-34, -50], [-50, -8]], w: 30 }, { p: [[-6, -88], [-22, -50], [-30, -14]], w: 30 },
      { p: [[0, -90], [-6, -50], [-10, -2]], w: 30 }, { p: [[6, -90], [10, -50], [6, -16]], w: 28 },
      { p: [[12, -88], [22, -46], [24, -2]], w: 30 }, { p: [[18, -86], [36, -50], [42, -14]], w: 30 },
      { p: [[22, -82], [46, -52], [56, -22]], w: 26 },
    ];
    const sides = [{ p: [[-54, -50], [-60, -10], [-56, 24]], w: 22 }, { p: [[54, -50], [60, -10], [56, 22]], w: 22 }];
    const back = [{ p: [[-34, -40], [-46, 0], [-44, 36]], w: 30 }, { p: [[34, -40], [46, 0], [44, 36]], w: 30 },
      { p: [[0, -50], [-10, 0], [-8, 40]], w: 38 }];
    return { cap, crown, bangs, sides, back, ringY: -66 };
  },
  neat(H) {
    const cap = [[-55, -2], [-58, -46], [-44, -84], [-18, -102], [12, -102], [40, -88], [57, -50], [55, -2],
      [40, -34], [0, -46], [-40, -34]];
    const part = -18;
    const bangs = [
      { p: [[part, -94], [12, -70], [50, -30]], w: 34 }, { p: [[part + 2, -92], [8, -60], [36, -14]], w: 32 },
      { p: [[part, -92], [-4, -56], [12, -12]], w: 30 }, { p: [[part - 2, -92], [-22, -60], [-26, -24]], w: 24 },
      { p: [[part - 4, -90], [-36, -64], [-48, -30]], w: 26 },
    ];
    const sides = [{ p: [[-53, -46], [-58, -14], [-54, 14]], w: 20 }, { p: [[53, -46], [58, -14], [55, 12]], w: 20 }];
    const back = [{ p: [[0, -50], [-6, -10], [-4, 26]], w: 70, profile: TAPER_BOTH }];
    return { cap, crown: [], bangs, sides, back, ringY: -70 };
  },
  long(H) {
    const cap = [[-56, -2], [-58, -48], [-44, -86], [-16, -104], [16, -104], [44, -86], [58, -48], [56, -2],
      [40, -36], [0, -48], [-40, -36]];
    const bangs = [];
    const n = 7;
    for (let i = 0; i < n; i++) {
      const u = i / (n - 1), x = -42 + u * 84;
      bangs.push({ p: [[x * 0.25, -96], [x * 0.85, -54], [x * 1.02 + (i % 2 ? 2 : -2), -10 - (i % 3) * 4]], w: 26 });
    }
    const sides = [];
    for (const s of [-1, 1]) {
      sides.push({ p: SIDE(s, [[54, -54], [64, 20], [70, 100], [62, 170]]), w: 30, stiff: 0.8 });
      sides.push({ p: SIDE(s, [[50, -40], [54, 30], [50, 120]]), w: 20, stiff: 0.8 });
    }
    const backMass = [[-60, -60], [-74, 40], [-86, 180], [-80, 250], [-50, 236], [-24, 262], [0, 240], [24, 262],
      [50, 236], [80, 250], [86, 180], [74, 40], [60, -60], [0, -100]];
    return { cap, crown: [], bangs, sides, back: [], backMass, ringY: -70 };
  },
  curtain(H) {          // Vesper: centre part, curtain locks, very long, streak lock
    const cap = [[-56, -2], [-58, -50], [-44, -88], [-14, -104], [14, -104], [44, -88], [58, -50], [56, -2],
      [36, -46], [0, -66], [-36, -46]];
    const bangs = [
      { p: [[-2, -96], [-26, -66], [-44, -24], [-52, 20]], w: 34 }, { p: [[2, -96], [26, -66], [44, -24], [52, 20]], w: 34 },
      { p: [[-4, -94], [-18, -64], [-28, -34]], w: 20 }, { p: [[4, -94], [18, -64], [28, -34]], w: 20 },
    ];
    const sides = [];
    for (const s of [-1, 1]) {
      sides.push({ p: SIDE(s, [[54, -54], [64, 30], [66, 120], [56, 210]]), w: 32, stiff: 0.7 });
      sides.push({ p: SIDE(s, [[48, -30], [56, 60], [50, 160]]), w: 22, stiff: 0.7 });
    }
    const backMass = [[-60, -60], [-76, 60], [-86, 210], [-76, 290], [-44, 276], [-16, 300], [12, 278], [40, 298],
      [76, 284], [86, 210], [76, 60], [60, -60], [0, -100]];
    return { cap, crown: [], bangs, sides, back: [], backMass, ringY: -74 };
  },
  swept(H) {            // Hal: long hair swept back, high hairline, no bangs
    const cap = [[-55, 0], [-58, -46], [-46, -86], [-16, -104], [16, -104], [46, -86], [58, -46], [55, 0],
      [44, -44], [20, -62], [0, -66], [-20, -62], [-44, -44]];
    const bangs = [{ p: [[-6, -64], [-24, -40], [-30, -14]], w: 10 }];
    const sides = [];
    for (const s of [-1, 1]) sides.push({ p: SIDE(s, [[52, -40], [62, 20], [66, 90], [60, 130]]), w: 26, stiff: 0.8 });
    const backMass = [[-58, -50], [-70, 40], [-76, 130], [-56, 150], [-30, 138], [0, 156], [30, 138], [56, 150],
      [76, 130], [70, 40], [58, -50], [0, -100]];
    return { cap, crown: [], bangs, sides, back: [], backMass, strands: true, ringY: -80 };
  },
  bun(H) {
    const cap = [[-54, -2], [-56, -48], [-42, -86], [-14, -100], [14, -100], [42, -86], [56, -48], [54, -2],
      [36, -40], [0, -54], [-36, -40]];
    const bangs = H.child
      ? [{ p: [[-10, -92], [-28, -52], [-38, -18]], w: 26 }, { p: [[-2, -94], [-8, -50], [-14, -12]], w: 26 },
        { p: [[6, -94], [12, -52], [12, -16]], w: 24 }, { p: [[12, -90], [30, -54], [38, -20]], w: 26 }]
      : [{ p: [[-8, -96], [-34, -70], [-48, -36]], w: 22 }, { p: [[8, -96], [34, -70], [48, -36]], w: 22 }];
    const sides = [{ p: [[-50, -40], [-58, -6], [-54, 28]], w: 12 }, { p: [[50, -40], [58, -6], [54, 28]], w: 12 }];
    return { cap, crown: [], bangs, sides, back: [], bun: { x: 0, y: H.child ? -112 : -108, r: H.child ? 24 : 28 }, ringY: -72 };
  },
  short(H) {            // Corvin: short, swept back, receding temples
    const cap = [[-54, -6], [-56, -48], [-44, -86], [-16, -104], [16, -104], [44, -86], [56, -48], [54, -6],
      [46, -44], [30, -56], [14, -66], [0, -64], [-14, -66], [-30, -56], [-46, -44]];
    const sides = [{ p: [[-52, -46], [-58, -14], [-54, 6]], w: 16 }, { p: [[52, -46], [58, -14], [54, 6]], w: 16 }];
    return { cap, crown: [], bangs: [], sides, back: [], strands: true, ringY: -82 };
  },
};

function hairSet(D) {
  if (!D._hair) D._hair = STYLES[D.hair.style](D.hair);
  return D._hair;
}

const tx = (pts, t) => pts.map(([x, y]) => [fx(x, y, t), y]);

/** behind the body: long back mass, nape locks, bun */
export function drawHairBack(ctx, D, st) {
  const H = hairSet(D);
  const t = st.turn;
  const C = D.hair.color;
  const back = shadow1(C);
  const line = lineOf(C);
  if (H.backMass) {
    const sway = (noise1(`back${D.name}`, (st.time || 0) * 0.4) * 3 + (st.hairLag || 0) * 20);
    const pts = H.backMass.map(([x, y], i) => [fx(x, Math.min(y, -10), t) + (y > 60 ? sway * (y / 250) : 0) - 6 * t, y]);
    const p = smoothPath(pts, true, 0.42);
    cel(ctx, p, back, { size: 14, dark: shadow2(C) });
    ink(ctx, p, line, 3, 1.6);
    ctx.save();
    ctx.clip(p);
    ctx.globalAlpha = 0.5;
    for (let i = -3; i <= 3; i++) taper(ctx, [[i * 14 + fx(0, -20, t), -40], [i * 18, 90], [i * 20 + sway * 0.6, 220]], 2, line, TAPER_BOTH);
    ctx.restore();
  }
  for (let k = 0; k < H.back.length; k++) {
    const p = lockPath(H.back[k], st, 100 + k, t);
    cel(ctx, p, back, { size: 6 });
    ink(ctx, p, line, 2.4, 1.5);
  }
  if (H.bun) {
    const b = ellipsePath(fx(H.bun.x, -80, t) - 4 * t, H.bun.y, H.bun.r, H.bun.r * 0.92);
    cel(ctx, b, C, { size: 8, rim: { color: mix(C, D.rim, 0.6), w: 3 } });
    ink(ctx, b, line, 3, 1.6);
    ctx.save();
    ctx.clip(b);
    ctx.strokeStyle = rgba(line, 0.7);
    ctx.lineWidth = 1.8;
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      ctx.arc(fx(H.bun.x, -80, t) - 4 * t, H.bun.y, H.bun.r * (0.35 + i * 0.22), 3.6 + i * 0.4, 5.9 + i * 0.3);
      ctx.stroke();
    }
    ctx.restore();
  }
}

function capPath(H, t) {
  return smoothPath(tx(H.cap, t), true, 0.4);
}

/** in front of the face: cap, crown spikes, side locks, bangs + their shadow on the face, highlight band */
export function drawHairFront(ctx, D, st, headPath) {
  const H = hairSet(D);
  const t = st.turn;
  const C = D.hair.color;
  const line = lineOf(C);
  const rim = { color: mix(C, D.rim, 0.5), w: 2.2, alpha: 0.65 };
  const cap = capPath(H, t);
  const bangs = H.bangs.map((L, k) => lockPath(L, st, k, t));
  const sides = H.sides.map((L, k) => lockPath(L, st, 50 + k, t));
  const crown = H.crown.map((L, k) => lockPath(L, st, 80 + k, t));

  // hard shadow of the hair onto the forehead / cheeks
  const caster = new Path2D();
  caster.addPath(cap);
  for (const b of bangs) caster.addPath(b);
  castShadow(ctx, headPath, caster, -LIGHT.key[0] * 3.6, 6, shadow1(D.skin));

  for (const p of crown) { cel(ctx, p, C, { size: 7, rim }); ink(ctx, p, line, 2.6, 1.6); }
  cel(ctx, cap, C, { size: 9, rim });
  ink(ctx, cap, line, 3, 1.7);
  if (H.strands) {         // swept-back strand lines on short / swept hair
    ctx.save();
    ctx.clip(cap);
    ctx.globalAlpha = 0.7;
    for (let i = -4; i <= 4; i++) {
      const x = i * 11;
      taper(ctx, tx([[x * 0.6, -60], [x * 0.9, -86], [x * 0.55, -104]], t), 1.8, line, TAPER_BOTH);
    }
    ctx.restore();
  }
  for (const p of sides) { cel(ctx, p, C, { size: 6, rim }); ink(ctx, p, line, 2.4, 1.6); }

  // streak lock (e.g. Vesper) — a real lock in its own colour
  if (D.hair.streak) {
    const L = { p: [[-6, -98], [-30, -60], [-46, -10], [-56, 60], [-58, 140]], w: 22, stiff: 0.7 };
    const p = lockPath(L, st, 77, t);
    cel(ctx, p, D.hair.streak, { size: 6 });
    ink(ctx, p, lineOf(D.hair.streak), 2.2, 1.5);
  }
  for (const p of bangs) { cel(ctx, p, C, { size: 6, rim }); ink(ctx, p, line, 2.4, 1.6); }

  // angel-ring highlight: zig-zag band clipped to the hair
  const union = new Path2D();
  union.addPath(cap);
  for (const b of bangs) union.addPath(b);
  for (const p of crown) union.addPath(p);
  ctx.save();
  ctx.clip(union);
  const y0 = H.ringY;
  const ring = new Path2D();
  const xs = [];
  for (let x = -64; x <= 64; x += 9) xs.push(x);
  ring.moveTo(fx(xs[0], y0, t), y0 + 4);
  xs.forEach((x, i) => {
    const arc = Math.pow(x / 64, 2) * 10;
    ring.lineTo(fx(x, y0, t), y0 - 4 + arc + (i % 2 ? -2 : 1));
  });
  for (let i = xs.length - 1; i >= 0; i--) {
    const x = xs[i];
    const arc = Math.pow(x / 64, 2) * 10;
    ring.lineTo(fx(x + 4, y0, t), y0 + 3 + arc + (i % 2 ? 6 : 2));
  }
  ring.closePath();
  ctx.fillStyle = rgba(mix(D.hair.color, D.hair.hi, 0.8), 0.85);
  ctx.fill(ring);
  ctx.restore();
}

/** beard / moustache drawn over the jaw (after the face, before bangs) */
export function drawBeard(ctx, D, st) {
  if (!D.beard) return;
  const F = D.F, t = st.turn;
  const C = D.beard.color || D.hair.color;
  const len = D.beard.length || 14;
  const outer = [[-F.W * 0.9, 6], [-F.W * 0.86, 30], [-F.W * 0.58, F.jawY + 6], [-18, F.chin + len * 0.7],
    [0, F.chin + len], [18, F.chin + len * 0.7], [F.W * 0.58, F.jawY + 6], [F.W * 0.86, 30], [F.W * 0.9, 6],
    [F.W * 0.66, 28], [18, F.mouthY - 2], [0, F.mouthY - 6], [-18, F.mouthY - 2], [-F.W * 0.66, 28]];
  const p = smoothPath(outer.map(([x, y]) => [fx(x, y, t), y]), true, 0.35);
  const mouthHole = ellipsePath(fx(0, F.mouthY, t) + 2 * t, F.mouthY + 3, F.mouthW * 0.75, 6.5);
  const beard = new Path2D();
  beard.addPath(p);
  beard.addPath(mouthHole);
  ctx.save();
  ctx.fillStyle = rgba(C);
  ctx.fill(beard, 'evenodd');
  ctx.clip(beard, 'evenodd');
  ctx.fillStyle = rgba(shadow1(C));
  const sh = new Path2D();
  sh.rect(-200, -200, 400, 400);
  sh.addPath(p, new DOMMatrix().translate(-5, -8));
  ctx.fill(sh, 'evenodd');
  ctx.globalAlpha = 0.6;
  for (let i = -5; i <= 5; i++) taper(ctx, [[fx(i * 8, 40, t), F.mouthY + 8], [fx(i * 7.5, 50, t), F.chin + len * 0.6]], 1.4, lineOf(C), TAPER_BOTH);
  ctx.restore();
  ink(ctx, p, lineOf(C), 2.4, 1.5);
  // moustache
  for (const s of [-1, 1]) {
    const m = [[fx(s * 2, F.mouthY, t), F.mouthY - 8], [fx(s * 10, F.mouthY, t), F.mouthY - 7], [fx(s * 19, F.mouthY, t), F.mouthY + 2]];
    taper(ctx, m, 7, C, (u) => Math.sin(Math.PI * clamp(u * 0.9 + 0.1)));
  }
}

export const HAIRSTYLES = Object.keys(STYLES);
export { lighten };
