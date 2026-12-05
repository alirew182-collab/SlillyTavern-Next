// Body: legs, torso + outfit layers, articulated arms (shoulder/elbow/wrist pivots), hands.
// Body space: feet on y = 0, y up is negative. All parts cel-shaded with variable-weight ink.
import { cel, ink, inkOutside, part, rgba, mix, mul, lighten, shadow1, shadow2, lineOf, smoothPath, ellipsePath, taper, deg,
  clamp, TAPER_BOTH, castShadow } from '../draw.js';

export function dims(D) {
  const B = D.build;
  const hipY = -455 * B.ll;
  const shY = hipY - 285 * B.tl;
  const neckTop = shY - 34 * (B.neck || 1);
  return {
    hipY, shY, neckTop,
    headY: neckTop - 60,
    SW: 92 * B.sw, WW: 64 * B.ww, HW: 62 * B.hip,
    UA: 168 * B.al, FA: 150 * B.al,
    ra: [24 * B.aw + B.mus * 10, 19 * B.aw + B.mus * 6, 14 * B.aw],
    thigh: 232 * B.ll, shin: 222 * B.ll,
    rl: [37 * (B.thigh || 1), 24 * (B.calf || 1), 15 * (B.calf || 1)],
  };
}

// capsule between two points with radii r0,r1
export function capsule(a, b, r0, r1) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const L = Math.hypot(dx, dy) || 1;
  const ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
  const ang = Math.atan2(dy, dx);
  const p = new Path2D();
  p.moveTo(a[0] + nx * r0, a[1] + ny * r0);
  p.lineTo(b[0] + nx * r1, b[1] + ny * r1);
  p.arc(b[0], b[1], r1, ang + Math.PI / 2, ang - Math.PI / 2, true);
  p.lineTo(a[0] - nx * r0, a[1] - ny * r0);
  p.arc(a[0], a[1], r0, ang - Math.PI / 2, ang + Math.PI / 2, true);
  p.closePath();
  return p;
}

const bx = (x, t) => (x > 0 ? x * (1 - 0.17 * t) : x * (1 + 0.03 * t)) + 7 * t;

// ---------- hands (hand space: wrist at 0,0, fingers toward +y; thumb toward -x) ----------
export function drawHand(ctx, D, shape, size = 1) {
  // simplified anime hands: mitten silhouettes + short finger-separation lines (reads cleanly at any size)
  const skin = D.skin, line = D.skinLine;
  ctx.save();
  ctx.scale(size, size);
  const sep = (pts) => { ctx.strokeStyle = rgba(line, 0.8); ctx.lineWidth = 1.5; ctx.lineCap = 'round';
    for (const [x0, y0, x1, y1] of pts) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); } };
  if (shape === 'fist' || shape === 'hold' || shape === 'point') {
    const f = new Path2D();
    f.moveTo(-15, -2); f.lineTo(15, -2);
    f.bezierCurveTo(20, 8, 21, 26, 15, 34); f.bezierCurveTo(8, 40, -10, 40, -16, 33);
    f.bezierCurveTo(-21, 24, -20, 8, -15, -2); f.closePath();
    const parts = [f];
    let idx = null;
    if (shape === 'point') { idx = capsule([-8, 28], [-9, 66], 6, 5); parts.push(idx); }
    for (const p of parts) cel(ctx, p, skin, { size: 4 });
    inkOutside(ctx, f, idx ? [idx] : [], line, 2.2, 1.5);
    if (idx) inkOutside(ctx, idx, [f], line, 2, 1.4);
    sep([[-3, 26, -3, 36], [5, 26, 5, 36], [12, 24, 12, 33]]);
    const th = new Path2D();
    th.moveTo(-16, 8); th.bezierCurveTo(-8, 10, 2, 16, 4, 22); th.bezierCurveTo(-2, 25, -12, 22, -17, 18); th.closePath();
    cel(ctx, th, skin, { size: 2 });
    ink(ctx, th, line, 1.8, 1.3);
  } else {
    const open = shape === 'open';
    const L = open ? 62 : 52;
    const m = new Path2D();         // palm + fingers as one mitten
    m.moveTo(-14, -2); m.lineTo(14, -2);
    m.bezierCurveTo(17, 14, 18, L - 22, 16, L - 10);
    m.bezierCurveTo(14, L, 4, L + 3, -2, L + 1);
    m.bezierCurveTo(-10, L, -15, L - 6, -15, L - 14);
    m.bezierCurveTo(-16, 30, -17, 12, -14, -2); m.closePath();
    cel(ctx, m, skin, { size: 4 });
    const th = new Path2D();
    if (open) { th.moveTo(-13, 6); th.bezierCurveTo(-24, 10, -32, 22, -32, 32); th.bezierCurveTo(-27, 34, -20, 28, -12, 24); }
    else { th.moveTo(-13, 8); th.bezierCurveTo(-20, 16, -21, 28, -16, 36); th.bezierCurveTo(-11, 34, -9, 26, -8, 18); }
    th.closePath();
    cel(ctx, th, skin, { size: 3 });
    inkOutside(ctx, m, [th], line, 2.2, 1.5);
    ink(ctx, th, line, 1.8, 1.3);
    sep([[-5, L - 18, -6, L - 2], [3, L - 18, 3, L - 1], [10, L - 20, 11, L - 6]]);
  }
  ctx.restore();
}

// ---------- arm FK ----------
export function armJoints(K, side, a) {
  const S = [side * K.SW * 0.84, K.shY + 26];
  const th = deg(side * a.sh);
  const E = [S[0] + Math.sin(th) * K.UA, S[1] + Math.cos(th) * K.UA];
  const tf = th - deg(side * a.el);
  const W = [E[0] + Math.sin(tf) * K.FA, E[1] + Math.cos(tf) * K.FA];
  return { S, E, W, th, tf, hand: tf - deg(side * (a.wr || 0)) };
}

export function drawUpperArm(ctx, D, K, J) {
  const O = D.outfit;
  const p = capsule(J.S, J.E, K.ra[0], K.ra[1]);
  part(ctx, p, O.sleeve, { size: 6, rim: { color: mix(O.sleeve, D.rim, 0.6), w: 3 }, lw: 2.8 });
  if (O.puff) {
    const q = ellipsePath(J.S[0], J.S[1] + 10, K.ra[0] * 1.45, K.ra[0] * 1.25);
    part(ctx, q, O.sleeve, { size: 6, lw: 2.6 });
  }
}

export function drawForeArm(ctx, D, K, J, side, a) {
  const O = D.outfit;
  const fore = capsule(J.E, J.W, K.ra[1], K.ra[2]);
  const upperArm = capsule(J.S, J.E, K.ra[0], K.ra[1]);
  const bare = O.rolled;
  const fc = bare ? D.skin : O.sleeve;
  cel(ctx, fore, fc, { size: 5, rim: { color: mix(fc, D.rim, 0.6), w: 2.6 } });
  if (!bare) {        // re-fill the elbow so the upper arm reads as continuous cloth
    ctx.save(); ctx.clip(fore); cel(ctx, upperArm, O.sleeve, { size: 6, rim: { color: mix(O.sleeve, D.rim, 0.6), w: 3 } }); ctx.restore();
  }
  inkOutside(ctx, fore, bare ? [] : [upperArm], bare ? D.skinLine : lineOf(fc), 2.6);
  if (bare) {      // rolled sleeve band at the elbow
    const d = [J.W[0] - J.E[0], J.W[1] - J.E[1]];
    const L = Math.hypot(...d);
    const e2 = [J.E[0] + d[0] / L * 20, J.E[1] + d[1] / L * 20];
    part(ctx, capsule(J.E, e2, K.ra[1] + 3, K.ra[1] + 2), O.sleeve, { size: 4, lw: 2.4 });
  } else if (O.cuff) {
    const d = [J.W[0] - J.E[0], J.W[1] - J.E[1]];
    const L = Math.hypot(...d);
    const c0 = [J.W[0] - d[0] / L * 16, J.W[1] - d[1] / L * 16];
    part(ctx, capsule(c0, J.W, K.ra[2] + 2.5, K.ra[2] + 2), O.cuff, { size: 3, lw: 2.2 });
  }
  ctx.save();
  ctx.translate(J.W[0], J.W[1]);
  ctx.rotate(-J.hand);
  if (side < 0) ctx.scale(-1, 1);
  drawHand(ctx, D, a.hand, D.build.handSize || 1);
  ctx.restore();
}

// ---------- legs ----------
export function legJoints(K, side, legs) {
  const H = [side * K.HW * 0.52, K.hipY + 26];
  const a = deg(side * legs.spread);
  const Kn = [H[0] + Math.sin(a) * K.thigh, H[1] + Math.cos(a) * K.thigh];
  const b = a - deg(side * (legs.knee || 0));
  const A = [Kn[0] + Math.sin(b) * K.shin * (1 - (legs.knee || 0) * 0.004), Math.min(-10, Kn[1] + Math.cos(b) * K.shin)];
  return { H, Kn, A };
}

export function drawLeg(ctx, D, K, side, legs, { pants, stock } = {}) {
  const J = legJoints(K, side, legs);
  const O = D.outfit;
  const col = stock || pants || O.pants;
  const thigh = capsule(J.H, J.Kn, K.rl[0], K.rl[1]);
  const shin = capsule(J.Kn, J.A, K.rl[1], K.rl[2]);
  const lc = stock === D.skin ? D.skinLine : undefined;
  cel(ctx, thigh, col, { size: 8, rim: { color: mix(col, D.rim, 0.5), w: 2.6 } });
  cel(ctx, shin, col, { size: 6, rim: { color: mix(col, D.rim, 0.5), w: 2.4 } });
  inkOutside(ctx, thigh, [shin], lc || lineOf(col), 2.8);
  inkOutside(ctx, shin, [thigh], lc || lineOf(col), 2.6);
  // shoe
  const sx = J.A[0] + side * 4, sy = J.A[1] + 4;
  const shoe = new Path2D();
  shoe.moveTo(sx - side * 17, sy - 9);
  shoe.bezierCurveTo(sx - side * 21, sy + 8, sx - side * 12, sy + 14, sx + side * 6, sy + 14);
  shoe.bezierCurveTo(sx + side * 34, sy + 14, sx + side * 40, sy + 4, sx + side * 22, sy - 9);
  shoe.closePath();
  part(ctx, shoe, O.shoes, { size: 4, lw: 2.4 });
  ctx.fillStyle = rgba(lighten(O.shoes, 0.35), 0.8);
  ctx.fill(ellipsePath(sx + side * 8, sy + 2, 6, 2.2, side * -0.2));
  return J;
}

// ---------- torso ----------
export function torsoPath(K, D, t, { toY = null, flare = 1 } = {}) {
  const B = D.build;
  const { shY, hipY, SW, WW, HW } = K;
  const waistY = shY + (hipY - shY) * 0.62;
  const bust = (B.bust || 0) * (D.female ? 1 : 0);
  const R = [[15, shY - 12], [SW * 0.6, shY - 1], [SW * 0.9, shY + 12], [SW * 1.0, shY + 38], [SW * 0.93, shY + 72], [SW * 0.86 + bust * 4, shY + 112],
    [WW, waistY], [HW, hipY + 8], [HW * 0.98, hipY + 48]];
  if (toY !== null) { const hw = Math.max(HW, SW * 0.9) * flare; R.push([HW * 1.04 + (hw - HW) * 0.35, (hipY + toY) / 2], [hw, toY]); }
  const pts = R.map(([x, y]) => [bx(x, t), y]);
  const L = R.slice().reverse().map(([x, y]) => [bx(-x, t), y]);
  const all = [...pts, ...(toY !== null ? [] : [[bx(0, t), hipY + 56]]), ...L];
  return smoothPath(all, true, 0.32);
}

export function drawNeck(ctx, D, K, t) {
  const n = new Path2D();
  const x = bx(0, t);
  const w = 13 * (D.build.neckW || 1);
  n.moveTo(x - w, K.neckTop - 10);
  n.lineTo(x + w, K.neckTop - 10);
  n.lineTo(x + w + 4, K.shY + 6);
  n.lineTo(x - w - 4, K.shY + 6);
  n.closePath();
  cel(ctx, n, D.skin, { size: 5 });
  // hard chin shadow on the neck
  ctx.save();
  ctx.clip(n);
  ctx.fillStyle = rgba(shadow1(D.skin));
  const s = new Path2D();
  s.moveTo(x - 30, K.neckTop - 12);
  s.lineTo(x + 30, K.neckTop - 12);
  s.lineTo(x + 30, K.neckTop + 6);
  s.quadraticCurveTo(x, K.neckTop + 30, x - 30, K.neckTop + 10);
  s.closePath();
  ctx.fill(s);
  ctx.restore();
  ink(ctx, n, D.skinLine, 2.4, 1.4);
  return n;
}

// outfit-specific front details drawn over the torso
function buttons(ctx, x, y0, y1, n, col) {
  for (let i = 0; i < n; i++) {
    const y = y0 + (y1 - y0) * (i / Math.max(1, n - 1));
    const b = ellipsePath(x, y, 4.2, 4.2);
    cel(ctx, b, col, { size: 1.5 });
    ink(ctx, b, mul(col, 0.4), 1.4, 1.2);
  }
}

export function drawTorso(ctx, D, K, t, breath) {
  const O = D.outfit;
  const type = O.type;
  const cx = bx(0, t);
  const { shY, hipY } = K;
  const waistY = shY + (hipY - shY) * 0.62;
  const rim = { color: mix(O.main, D.rim, 0.6), w: 3.6 };
  const long = type === 'robe' || type === 'dress';
  const hem = long ? (O.hem ?? -26) : (type === 'tailcoat' ? hipY + 70 : null);
  ctx.save();
  ctx.translate(0, -breath * 1.5);

  // under-layer: shirt visible at the neck opening
  const torso = torsoPath(K, D, t, long ? { toY: hem, flare: O.flare || 1.5 } : {});
  cel(ctx, torso, O.main, { size: 13, rim, dark2: 0 });

  ctx.save();
  ctx.clip(torso);
  if (type === 'tailcoat' || type === 'jacket' || type === 'robe' || type === 'vest') {
    // V opening with shirt / inner layer
    const vb = type === 'robe' ? waistY + 10 : shY + (type === 'vest' ? 120 : 150);
    const vw = type === 'robe' ? 22 : 34;
    const v = new Path2D();
    v.moveTo(cx - vw, shY - 14);
    v.lineTo(cx + vw, shY - 14);
    v.lineTo(cx + 4, vb);
    v.lineTo(cx - 4, vb);
    v.closePath();
    cel(ctx, v, O.inner || O.second, { size: 6 });
    ink(ctx, v, lineOf(O.main), 2.4, 1.6);
    if (O.vestUnder) {                 // waistcoat under the jacket
      const w2 = new Path2D();
      w2.moveTo(cx - 24, shY + 40); w2.lineTo(cx + 24, shY + 40); w2.lineTo(cx + 6, vb); w2.lineTo(cx - 6, vb); w2.closePath();
      cel(ctx, w2, O.vestUnder, { size: 5 });
      ink(ctx, w2, lineOf(O.vestUnder), 2, 1.4);
    }
    if (O.tie === 'bow') {
      const y = shY - 4;
      for (const s of [-1, 1]) {
        const w = new Path2D();
        w.moveTo(cx, y); w.lineTo(cx + s * 17, y - 8); w.lineTo(cx + s * 17, y + 8); w.closePath();
        part(ctx, w, O.tieColor || O.accent, { size: 3, lw: 2 });
      }
      part(ctx, ellipsePath(cx, y, 5, 5), O.tieColor || O.accent, { size: 2, lw: 2 });
    } else if (O.tie === 'ribbon') {
      const y = shY + 2;
      for (const s of [-1, 1]) {
        const w = new Path2D();
        w.moveTo(cx, y); w.quadraticCurveTo(cx + s * 22, y - 16, cx + s * 24, y + 4); w.quadraticCurveTo(cx + s * 12, y + 8, cx, y); w.closePath();
        part(ctx, w, O.tieColor, { size: 3, lw: 2 });
        const tl = new Path2D();
        tl.moveTo(cx, y + 2); tl.lineTo(cx + s * 12, y + 40); tl.lineTo(cx + s * 3, y + 38); tl.closePath();
        part(ctx, tl, O.tieColor, { size: 2, lw: 1.8 });
      }
      part(ctx, ellipsePath(cx, y, 5.5, 5), O.tieColor, { size: 2, lw: 2 });
    }
    // lapels
    if (type === 'tailcoat' || type === 'jacket') {
      for (const s of [-1, 1]) {
        const l = new Path2D();
        l.moveTo(cx + s * 34, shY - 14);
        l.lineTo(cx + s * 52, shY + 34);
        l.lineTo(cx + s * 30, shY + 52);
        l.lineTo(cx + s * 5, vb);
        l.lineTo(cx + s * 2, vb - 10);
        l.closePath();
        part(ctx, l, O.lapel || lighten(O.main, 0.08), { size: 5, lw: 2.4, rim: { color: mix(O.main, D.rim, 0.5), w: 2 } });
      }
    }
  }
  if (type === 'jacket' || type === 'tailcoat') buttons(ctx, cx + (type === 'jacket' ? 0 : 6), shY + 168, waistY + 40, type === 'jacket' ? 4 : 2, O.button || [232, 190, 96]);
  if (type === 'vest') {
    for (const s of [-1, 1]) {
      const p = new Path2D();
      p.moveTo(cx + s * 30, shY - 10); p.lineTo(cx + s * 4, shY + 120); p.lineTo(cx + s * 4, hipY + 30);
      p.lineTo(cx + s * K.HW * 0.98, hipY + 30); p.lineTo(cx + s * K.WW * 0.98, waistY); p.lineTo(cx + s * K.SW * 0.68, shY + 50);
      p.lineTo(cx + s * K.SW * 0.6, shY + 4);
      p.closePath();
      part(ctx, p, O.vest, { size: 8, lw: 2.6, rim: { color: mix(O.vest, D.rim, 0.6), w: 3 } });
    }
    buttons(ctx, cx + 8, shY + 140, hipY, 3, O.button || [230, 200, 120]);
  }
  if (type === 'dress') {               // maid: apron bib + apron skirt + collar
    const bib = new Path2D();
    bib.moveTo(cx - 40, shY + 70); bib.lineTo(cx + 40, shY + 70); bib.lineTo(cx + 46, waistY); bib.lineTo(cx - 46, waistY); bib.closePath();
    part(ctx, bib, O.apron, { size: 5, lw: 2.4 });
    const ap = new Path2D();
    ap.moveTo(cx - 70, waistY - 4); ap.lineTo(cx + 70, waistY - 4);
    ap.bezierCurveTo(cx + 110, hem * 0.6 + waistY * 0.4, cx + 100, hem - 40, cx + 92, hem - 30);
    ap.lineTo(cx - 92, hem - 30);
    ap.bezierCurveTo(cx - 100, hem - 40, cx - 110, hem * 0.6 + waistY * 0.4, cx - 70, waistY - 4);
    ap.closePath();
    part(ctx, ap, O.apron, { size: 12, lw: 2.6 });
    ctx.globalAlpha = 0.5;
    for (const x of [-46, -14, 18, 50]) taper(ctx, [[cx + x * 0.6, waistY + 30], [cx + x, hem - 40]], 2, lineOf(O.apron), TAPER_BOTH);
    ctx.globalAlpha = 1;
    for (const s of [-1, 1]) {
      const c = new Path2D();
      c.moveTo(cx, shY - 12); c.lineTo(cx + s * 44, shY - 4); c.lineTo(cx + s * 38, shY + 22); c.lineTo(cx + s * 4, shY + 12); c.closePath();
      part(ctx, c, O.apron, { size: 3, lw: 2.2 });
    }
    part(ctx, ellipsePath(cx, shY + 6, 6, 6), O.accent2 || [180, 190, 210], { size: 2, lw: 1.6 });
  }
  if (type === 'robe') {
    // opening trim + folds
    for (const s of [-1, 1]) {
      const tr = new Path2D();
      tr.moveTo(cx + s * 22, shY - 14); tr.lineTo(cx + s * 4, waistY + 10); tr.lineTo(cx + s * 12, hem); tr.lineTo(cx + s * 26, hem);
      tr.lineTo(cx + s * 16, waistY + 10); tr.lineTo(cx + s * 36, shY - 14); tr.closePath();
      part(ctx, tr, O.trim || O.accent, { size: 3, lw: 2 });
    }
    ctx.globalAlpha = 0.55;
    for (const x of [-90, -50, 50, 90]) taper(ctx, [[cx + x * 0.5, waistY + 40], [cx + x * 0.85, (waistY + hem) / 2], [cx + x * 1.05, hem - 10]], 2.4, lineOf(O.main), TAPER_BOTH);
    ctx.globalAlpha = 1;
    if (O.sash) {
      const sh = new Path2D();
      sh.rect(cx - K.WW * 1.2, waistY - 10, K.WW * 2.4, 26);
      part(ctx, sh, O.sash, { size: 4, lw: 2.2 });
    }
  }
  if (O.belt) {
    const y = hipY + 4;
    const b = new Path2D();
    b.rect(cx - K.HW * 1.1, y - 11, K.HW * 2.2, 22);
    part(ctx, b, O.belt, { size: 4, lw: 2.2 });
    const k = new Path2D();
    k.rect(cx - 12, y - 10, 24, 20);
    part(ctx, k, [232, 190, 96], { size: 3, lw: 2 });
  }
  // bust shading (adult women): soft under-bust cel shadow, no outlines
  const bust = (D.build.bust || 0) * (D.female ? 1 : 0);
  if (bust > 0.5) {
    ctx.fillStyle = rgba(shadow1(type === 'dress' ? O.apron : O.main), 0.9);
    for (const s of [-1, 1]) {
      const p = new Path2D();
      const x = cx + s * 30, y = shY + 104;
      p.moveTo(x - 30, y); p.quadraticCurveTo(x, y + 26 * bust, x + 30, y); p.quadraticCurveTo(x, y + 14 * bust, x - 30, y);
      ctx.fill(p);
    }
  }
  ctx.restore();
  ink(ctx, torso, lineOf(O.main), 3, 1.9);

  // epaulettes / high collar wings
  if (O.epaulettes) {
    for (const s of [-1, 1]) {
      const e = ellipsePath(bx(s * K.SW * 0.86, t), shY + 16, 30, 13, s * 0.25);
      part(ctx, e, O.epaulettes, { size: 4, lw: 2.2 });
      ctx.fillStyle = rgba(shadow1(O.epaulettes));
      for (let i = -3; i <= 3; i++) ctx.fillRect(bx(s * K.SW * 0.86, t) + i * 7 - 1.5, shY + 24, 3, 9);
    }
  }
  ctx.restore();
}

export function drawCollar(ctx, D, K, t) {
  const O = D.outfit;
  if (!O.collar) return;
  const cx = bx(0, t);
  const { shY } = K;
  if (O.collar === 'high') {      // flared standing collar (headmaster)
    for (const s of [-1, 1]) {
      const c = new Path2D();
      c.moveTo(cx + s * 16, shY + 8);
      c.lineTo(cx + s * 58, shY - 18);
      c.lineTo(cx + s * 64, shY - 96);
      c.quadraticCurveTo(cx + s * 40, shY - 70, cx + s * 22, shY - 46);
      c.closePath();
      part(ctx, c, O.collarColor || O.accent, { size: 6, lw: 2.6, rim: { color: mix(O.accent, D.rim, 0.5), w: 2.4 } });
    }
  } else if (O.collar === 'stand') {
    const c = new Path2D();
    c.roundRect(cx - 24, shY - 30, 48, 30, 6);
    part(ctx, c, O.collarColor || O.accent, { size: 4, lw: 2.2 });
  } else if (O.collar === 'shirt') {
    for (const s of [-1, 1]) {
      const c = new Path2D();
      c.moveTo(cx, shY - 2); c.lineTo(cx + s * 26, shY - 22); c.lineTo(cx + s * 32, shY + 6); c.closePath();
      part(ctx, c, O.second, { size: 3, lw: 2 });
    }
  }
}

export function drawLowerGarment(ctx, D, K, t) {
  const O = D.outfit;
  if (O.lower !== 'skirt') return;
  const cx = bx(0, t);
  const y0 = K.hipY - 10, y1 = K.hipY + (O.skirtLen || 150);
  const w0 = K.HW * 1.04, w1 = K.HW * 1.55;
  const p = new Path2D();
  p.moveTo(cx - w0, y0); p.lineTo(cx + w0, y0);
  p.lineTo(cx + w1, y1);
  for (let i = 6; i >= -6; i--) p.lineTo(cx + (w1 * i) / 6, y1 + (i % 2 ? 6 : 0));
  p.closePath();
  part(ctx, p, O.skirt || O.main, { size: 10, lw: 2.6, rim: { color: mix(O.skirt || O.main, D.rim, 0.5), w: 3 } });
  ctx.save();
  ctx.clip(p);
  ctx.globalAlpha = 0.6;
  for (let i = -5; i <= 5; i += 2) taper(ctx, [[cx + (w0 * i) / 6, y0 + 8], [cx + (w1 * i) / 6, y1]], 2.2, lineOf(O.skirt || O.main), TAPER_BOTH);
  ctx.restore();
}

export function drawCoatTails(ctx, D, K, t) {
  const O = D.outfit;
  if (O.type !== 'tailcoat') return;
  const cx = bx(0, t);
  for (const s of [-1, 1]) {
    const p = new Path2D();
    p.moveTo(cx + s * 6, K.hipY - 20);
    p.lineTo(cx + s * K.HW * 1.08, K.hipY - 20);
    p.quadraticCurveTo(cx + s * K.HW * 1.2, K.hipY + 160, cx + s * K.HW * 0.9, K.hipY + 260);
    p.lineTo(cx + s * 10, K.hipY + 200);
    p.closePath();
    part(ctx, p, shadow1(O.main), { size: 6, lw: 2.6 });
  }
}

export { castShadow };
