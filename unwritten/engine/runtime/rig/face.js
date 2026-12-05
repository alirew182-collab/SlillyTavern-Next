// Head: skull/face silhouette (front and 3/4 via `turn`), ears, layered anime eyes, brows, nose,
// viseme mouths (closed, A, I, U, E, O), blush, sweat, gloom lines, age lines.
// Head space: origin on the eye line at the face centre, y down. Adult head ~150 units crown-to-chin.
import { cel, ink, taper, ribbon, ellipsePath, mix, mul, lighten, rgba, shadow1, shadow2, lineOf, clamp, lerp,
  TAPER_BOTH, LIGHT, castShadow } from '../draw.js';

const SS = (e0, e1, x) => { const t = clamp((x - e0) / (e1 - e0)); return t * t * (3 - 2 * t); };

// face geometry presets
export const FACES = {
  m: { W: 49, chin: 66, jawX: 0.56, jawY: 46, cheekY: 20, eyeX: 24, eyeY: 0, eyeW: 30, eyeH: 19, slant: 3,
    mouthY: 46, mouthW: 15, noseY: 30, browY: -16, browW: 6.2 },
  f: { W: 46, chin: 60, jawX: 0.5, jawY: 42, cheekY: 21, eyeX: 23, eyeY: 1, eyeW: 29, eyeH: 24, slant: 2,
    mouthY: 44, mouthW: 12.5, noseY: 29, browY: -18, browW: 4.4 },
  child: { W: 49, chin: 55, jawX: 0.62, jawY: 39, cheekY: 22, eyeX: 23, eyeY: 4, eyeW: 29, eyeH: 27, slant: 0,
    mouthY: 40, mouthW: 11, noseY: 27, browY: -15, browW: 4 },
  old_m: { W: 49, chin: 70, jawX: 0.6, jawY: 50, cheekY: 26, eyeX: 24, eyeY: 0, eyeW: 28, eyeH: 15, slant: -1,
    mouthY: 50, mouthW: 16, noseY: 33, browY: -15, browW: 7.2 },
  old_f: { W: 46, chin: 65, jawX: 0.52, jawY: 47, cheekY: 25, eyeX: 23, eyeY: 1, eyeW: 28, eyeH: 17, slant: 1,
    mouthY: 47, mouthW: 13, noseY: 31, browY: -17, browW: 4.6 },
};

// x mapping for a turned head (turn 0 = front, 1 = 3/4 toward +x)
export function fx(x, y, t) {
  const sx = x > 0 ? x * (1 - 0.27 * t) : x * (1 + 0.05 * t);
  return sx + lerp(-9 * t, 12 * t, SS(-82, -10, y));
}

export function headPaths(F, t) {
  const W = F.W;
  const R = [[0, -90], [W * 0.74, -82], [W * 0.99, -52], [W, -18], [W * 0.97, 6], [W * 0.88, F.cheekY],
    [W * F.jawX, F.jawY], [W * 0.25, F.chin - 4]];
  const pts = [];
  for (const [x, y] of R) pts.push([x, y]);
  pts.push([0, F.chin]);
  for (let i = R.length - 1; i >= 1; i--) pts.push([-R[i][0], R[i][1]]);
  const mapped = pts.map(([x, y]) => {
    let X = fx(x, y, t);
    if (x > 0 && y > -4 && y < 34) X += 5 * t * Math.sin(Math.PI * (y + 4) / 38);   // far cheekbone bump
    if (y >= F.chin - 5) X += 3 * t;
    return [X, y];
  });
  // build with gentle curves but a defined chin point
  const p = new Path2D();
  const n = mapped.length;
  const ci = R.length;                                  // chin index
  p.moveTo(mapped[0][0], mapped[0][1]);
  for (let i = 0; i < n; i++) {
    const a = mapped[i], b = mapped[(i + 1) % n];
    const pa = mapped[(i - 1 + n) % n], nb = mapped[(i + 2) % n];
    const k = (i === ci - 1 || i === ci) ? 0.08 : 0.17;   // tighter into the chin
    p.bezierCurveTo(a[0] + (b[0] - pa[0]) * k, a[1] + (b[1] - pa[1]) * k, b[0] - (nb[0] - a[0]) * k, b[1] - (nb[1] - a[1]) * k, b[0], b[1]);
  }
  p.closePath();
  return { head: p, pts: mapped };
}

function bez(p0, c1, c2, p1, n = 12) {
  const out = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, u = 1 - t;
    out.push([u * u * u * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t * t * t * p1[0],
      u * u * u * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t * t * t * p1[1]]);
  }
  return out;
}

// ---------- eye ----------
function drawEye(ctx, D, F, side, st, emo) {
  const w = F.eyeW * (D.eyes.size || 1), h = F.eyeH * (D.eyes.size || 1);
  const o = st.open;                       // 0..1.2
  const sq = (emo.squint || 0) * h * 0.32;
  const slant = F.slant + (D.eyes.slant || 0);
  const lineC = D.lashColor;
  const style = D.eyes.style || 'm';
  // eye-local coordinates (outer corner toward +x)
  const inner = [-w / 2, h * 0.1];
  const outer = [w / 2, -h * 0.14 - slant];
  const lowC1 = [w * 0.26, h * 0.52 - sq], lowC2 = [-w * 0.28, h * 0.52 - sq];
  const upY1 = -h * 0.84, upY2 = -h * 0.8;
  const oc = clamp(o, 0, 1.25);
  const upC1 = [-w * 0.3, lerp(lowC2[1] - 2, upY1, oc)];
  const upC2 = [w * 0.28, lerp(lowC1[1] - 2, upY2, oc)];
  const lidPts = bez(inner, upC1, upC2, outer, 14);

  if (o < 0.12) {          // closed: a single lash curve, shape by emotion
    const shape = emo.closedShape || 'relaxed';
    let pts;
    if (shape === 'smile') pts = bez(inner, [-w * 0.25, -h * 0.55], [w * 0.25, -h * 0.55], [outer[0], outer[1] + h * 0.2], 12);
    else if (shape === 'squeeze') pts = [[inner[0] + 2, inner[1] - 5], [w * 0.05, 1], [outer[0], outer[1] + 6]];
    else pts = bez(inner, [-w * 0.2, h * 0.32], [w * 0.25, h * 0.32], outer, 12);
    taper(ctx, pts, style === 'f' || style === 'child' ? 5.2 : 4.2, lineC, TAPER_BOTH);
    if (style === 'f' || style === 'child') taper(ctx, [outer, [outer[0] + 5, outer[1] - 3]], 2.4, lineC, (u) => 1 - u);
    return;
  }

  const eye = new Path2D();
  eye.moveTo(...inner);
  eye.bezierCurveTo(...upC1, ...upC2, ...outer);
  eye.bezierCurveTo(...lowC1, ...lowC2, ...inner);
  eye.closePath();

  ctx.fillStyle = rgba(D.eyeWhite);
  ctx.fill(eye);
  ctx.save();
  ctx.clip(eye);
  // iris
  const ks = (emo.iris || 1) * (D.eyes.iris || 1);
  const rx = w * 0.3 * ks, ry = rx * (style === 'm' || style === 'old' ? 1.16 : 1.26);
  const lk = st.look || [0, 0];
  const ix = w * 0.03 + lk[0] * w * 0.17 * side, iy = h * 0.06 + lk[1] * h * 0.14;
  const E = D.eyes.color;
  const g = ctx.createLinearGradient(0, iy - ry, 0, iy + ry);
  g.addColorStop(0, rgba(mix(E, [12, 8, 24], 0.62)));
  g.addColorStop(0.45, rgba(mul(E, 0.92)));
  g.addColorStop(1, rgba(lighten(E, 0.42)));
  const iris = ellipsePath(ix, iy, rx, ry);
  ctx.fillStyle = g;
  ctx.fill(iris);
  // reflected-light crescent at the bottom of the iris (hard edge)
  ctx.save();
  ctx.clip(iris);
  ctx.fillStyle = rgba(lighten(E, 0.55), 0.55);
  const ref = new Path2D();
  ref.rect(-200, -200, 400, 400);
  ref.addPath(ellipsePath(ix, iy - ry * 0.32, rx * 1.05, ry));
  ctx.fill(ref, 'evenodd');
  ctx.restore();
  // pupil
  ctx.fillStyle = rgba(mix(E, [8, 4, 16], 0.85));
  ctx.fill(ellipsePath(ix, iy - ry * 0.06, rx * 0.42, ry * 0.5));
  // iris rim
  ctx.lineWidth = 1.4;
  ctx.strokeStyle = rgba(mix(E, [10, 6, 20], 0.72));
  ctx.stroke(iris);
  // upper-lid shadow over white + iris
  ctx.fillStyle = rgba([40, 30, 90], 0.3);
  const band = new Path2D();
  band.rect(-200, -200, 400, 400);
  band.addPath(eye, new DOMMatrix().translate(0, h * 0.24));
  ctx.fill(band, 'evenodd');
  // highlights (two)
  ctx.fillStyle = '#ffffff';
  ctx.fill(ellipsePath(ix - rx * 0.36, iy - ry * 0.4, rx * 0.34, rx * 0.3, -0.4));
  ctx.fill(ellipsePath(ix + rx * 0.34, iy + ry * 0.38, rx * 0.15, rx * 0.13));
  if (style !== 'm' && style !== 'old') {
    ctx.fillStyle = 'rgba(255,255,255,0.75)';
    ctx.fill(ellipsePath(ix - rx * 0.05, iy + ry * 0.55, rx * 0.08, rx * 0.08));
  }
  ctx.restore();

  // lash line (thick toward the outer corner) and lower lash
  const lw = style === 'f' ? 6.4 : style === 'child' ? 5.6 : style === 'old' ? 4.6 : 5.2;
  ctx.fillStyle = rgba(lineC);
  ctx.fill(ribbon(lidPts, lw, (u) => 0.28 + 0.72 * Math.pow(u, 0.6) * (u > 0.94 ? 0.75 : 1)));
  if (style === 'f' || style === 'child') {
    taper(ctx, [outer, [outer[0] + 4.5, outer[1] - 2.5], [outer[0] + 7.5, outer[1] - 6.5]], 3.2, lineC, (u) => 1 - u * 0.9);
  }
  const lowPts = bez(outer, lowC1, lowC2, inner, 12).slice(0, 7);
  ctx.globalAlpha = 0.85;
  taper(ctx, lowPts, style === 'f' ? 2.2 : 1.8, lineC, (u) => 1 - u);
  ctx.globalAlpha = 1;
  // crease / age
  if (style === 'f' || style === 'old' || D.eyes.crease) {
    const cr = lidPts.slice(3, 13).map(([x, y]) => [x + 1, y - 5.5]);
    ctx.globalAlpha = 0.55;
    taper(ctx, cr, 1.6, lineC, TAPER_BOTH);
    ctx.globalAlpha = 1;
  }
  if (D.age >= 55) {
    ctx.strokeStyle = rgba(shadow2(D.skin), 0.38);
    ctx.lineWidth = 1.2;
    const bag = new Path2D();
    bag.moveTo(-w * 0.32, h * 0.62);
    bag.quadraticCurveTo(w * 0.02, h * 0.95, w * 0.34, h * 0.58);
    ctx.stroke(bag);
    const cf = new Path2D();
    cf.moveTo(w * 0.58, -h * 0.05); cf.lineTo(w * 0.72, -h * 0.12);
    cf.moveTo(w * 0.58, h * 0.12); cf.lineTo(w * 0.7, h * 0.2);
    ctx.stroke(cf);
  }
}

function drawBrow(ctx, D, F, side, emo) {
  const b = (side > 0 ? emo.browR : emo.browL) || emo.brow || [0, 0];
  const w = F.eyeW * (D.eyes.size || 1);
  const y0 = F.browY - (F.eyeH * (D.eyes.size || 1) - F.eyeH) * 0.6;
  const pts = [[-w * 0.5, y0 + 2 - b[0]], [-w * 0.05, y0 - 3 - (b[0] + b[1]) * 0.5], [w * 0.55, y0 - 1 - b[1]]];
  const th = F.browW * (D.brows?.thick || 1);
  taper(ctx, pts, th, D.browColor, (u) => (1 - 0.75 * u) * Math.min(1, u * 6 + 0.35));
}

// mouth shapes in mouth-local coords
function mouthInterior(shape, mw, curve) {
  const c = -curve * 3;
  const p = new Path2D();
  switch (shape) {
    case 'A': p.moveTo(-mw * 0.55, c); p.bezierCurveTo(-mw * 0.2, -1.5, mw * 0.2, -1.5, mw * 0.55, c);
      p.bezierCurveTo(mw * 0.45, mw * 0.95, -mw * 0.45, mw * 0.95, -mw * 0.55, c); break;
    case 'I': p.moveTo(-mw * 0.62, c); p.bezierCurveTo(-mw * 0.2, -2, mw * 0.2, -2, mw * 0.62, c);
      p.bezierCurveTo(mw * 0.3, 6, -mw * 0.3, 6, -mw * 0.62, c); break;
    case 'E': p.moveTo(-mw * 0.56, c); p.bezierCurveTo(-mw * 0.2, -1.5, mw * 0.2, -1.5, mw * 0.56, c);
      p.bezierCurveTo(mw * 0.36, mw * 0.55, -mw * 0.36, mw * 0.55, -mw * 0.56, c); break;
    case 'O': p.ellipse(0, mw * 0.32, mw * 0.32, mw * 0.46, 0, 0, Math.PI * 2); break;
    case 'U': p.ellipse(0, mw * 0.18, mw * 0.22, mw * 0.26, 0, 0, Math.PI * 2); break;
    default: return null;
  }
  p.closePath();
  return p;
}

function drawMouth(ctx, D, F, st, emo) {
  const shape = st.mouth || emo.mouth.base || 'closed';
  const curve = emo.mouth.curve || 0;
  const asym = emo.mouth.asym || 0;
  const mw = F.mouthW;
  const lip = mix(shadow2(D.skin), [60, 20, 30], 0.4);
  ctx.save();
  if (asym) ctx.rotate(-asym * 0.08);
  const inside = mouthInterior(shape, mw, curve);
  if (!inside) {
    const cy = curve * 1.6;
    const pts = [[-mw / 2, -curve * 3.6 + asym * 1.2], [0, cy], [mw / 2, -curve * 3.6 - asym * 4.5]];
    taper(ctx, pts, 2.6, lip, (u) => 0.45 + 0.55 * Math.sin(Math.PI * u));
    if (curve > 0.4) {      // smile dimples at the corners
      ctx.globalAlpha = 0.6;
      taper(ctx, [[mw / 2 - 1, -curve * 3.6 - asym * 4.5], [mw / 2 + 2.5, -curve * 3.6 - asym * 4.5 - 2]], 1.6, lip, (u) => 1 - u);
      ctx.globalAlpha = 1;
    }
    if (emo.mouth.teeth) {
      ctx.fillStyle = '#fbfbff';
      const t = new Path2D();
      t.rect(-mw * 0.3, -1.6, mw * 0.6, 2.4);
      ctx.fill(t);
    }
    ctx.restore();
    return;
  }
  ctx.fillStyle = rgba([92, 30, 44]);
  ctx.fill(inside);
  ctx.save();
  ctx.clip(inside);
  ctx.fillStyle = rgba([214, 98, 112]);
  ctx.fill(ellipsePath(0, mw * 0.86, mw * 0.42, mw * 0.4));
  if (shape === 'A' || shape === 'E' || shape === 'I' || emo.mouth.teeth) {
    ctx.fillStyle = '#fbfbff';
    ctx.fillRect(-mw, -6, mw * 2, shape === 'I' ? 7.4 : 5.6);
  }
  if (shape === 'I' && emo.mouth.teeth) {
    ctx.fillStyle = '#f2f2fa';
    ctx.fillRect(-mw, 3.6, mw * 2, 6);
  }
  ctx.restore();
  ctx.lineWidth = 2;
  ctx.strokeStyle = rgba(lip);
  ctx.stroke(inside);
  ctx.restore();
}

/** Draw the face (skin, features). Hair is drawn by hair.js before/after. Returns the head path for clipping. */
export function drawFace(ctx, D, st) {
  const F = D.F;
  const t = st.turn;
  const emo = st.emo;
  const { head } = headPaths(F, t);
  const skin = D.skin;

  // ears (behind the face silhouette)
  for (const s of [-1, 1]) {
    if (s > 0 && t > 0.45) continue;
    const ex = fx(s * F.W * 0.97, 8, t) + (s < 0 ? 4 * t : 0);
    const ear = new Path2D();
    ear.moveTo(ex, -6);
    ear.bezierCurveTo(ex + s * 13, -12, ex + s * 14, 18, ex + s * 2, 26);
    ear.lineTo(ex - s * 2, 22);
    ear.closePath();
    cel(ctx, ear, skin, { size: 3 });
    ink(ctx, ear, D.skinLine, 2.2, 1.5);
  }

  cel(ctx, head, skin, { size: 5, rim: { color: mix(skin, D.rim, 0.4), w: 2.4, alpha: 0.7 } });

  // 3/4: far side of the face turns into shadow along the cheek plane (hard edge)
  if (t > 0.05) {
    ctx.save();
    ctx.clip(head);
    ctx.fillStyle = rgba(shadow1(skin), clamp(t * 0.9));
    const sh = new Path2D();
    const x0 = fx(F.W * 0.78, 10, t);
    sh.moveTo(x0, -60); sh.bezierCurveTo(x0 + 4, -10, x0 + 8, 30, x0 - 6, F.chin + 6);
    sh.lineTo(200, F.chin + 20); sh.lineTo(200, -60); sh.closePath();
    ctx.fill(sh);
    ctx.restore();
  }

  ctx.save();
  ctx.clip(head);
  // blush
  if (st.blush > 0) {
    ctx.fillStyle = rgba([255, 120, 140], 0.32 * st.blush);
    for (const s of [-1, 1]) {
      ctx.fill(ellipsePath(fx(s * (F.eyeX + 3), 22, t), F.eyeY + 21, 12 * (s > 0 ? 1 - 0.25 * t : 1), 5));
      ctx.strokeStyle = rgba([220, 70, 100], 0.5 * st.blush);
      ctx.lineWidth = 1.2;
      for (let k = -1; k <= 1; k++) {
        const x = fx(s * (F.eyeX + 3), 22, t) + k * 5;
        ctx.beginPath(); ctx.moveTo(x + 2, F.eyeY + 18); ctx.lineTo(x - 2, F.eyeY + 24); ctx.stroke();
      }
    }
  }
  // age lines
  if (D.age >= 55) {
    ctx.strokeStyle = rgba(shadow2(skin), 0.38);
    ctx.lineWidth = 1.4;
    for (const s of [-1, 1]) {
      if (s > 0 && t > 0.7) continue;
      const p = new Path2D();
      p.moveTo(fx(s * 10, F.noseY, t), F.noseY + 1);
      p.quadraticCurveTo(fx(s * 17, F.noseY + 10, t), F.noseY + 9, fx(s * 15, F.mouthY + 3, t), F.mouthY + 4);
      ctx.stroke(p);
    }
  }
  ctx.restore();

  // nose
  const nx = fx(0, F.noseY, t) + 2 * t;
  const nose = new Path2D();
  if (t < 0.25) {
    ctx.fillStyle = rgba(shadow1(skin));
    nose.moveTo(nx + 1.5, F.noseY - 12); nose.lineTo(nx + 5.5, F.noseY - 1); nose.lineTo(nx + 0.5, F.noseY + 0.5); nose.closePath();
    ctx.fill(nose);
    taper(ctx, [[nx - 3, F.noseY + 0.5], [nx + 1, F.noseY + 1.6], [nx + 4, F.noseY]], 2.1, D.skinLine, TAPER_BOTH);
  } else {
    const tip = [nx + 7 * t, F.noseY];
    ctx.fillStyle = rgba(shadow1(skin));
    nose.moveTo(nx + 2, F.noseY - 20); nose.quadraticCurveTo(tip[0] + 1, F.noseY - 6, tip[0], tip[1]);
    nose.lineTo(nx + 1, F.noseY + 1.5); nose.closePath();
    ctx.fill(nose);
    taper(ctx, [[nx + 2, F.noseY - 18], [tip[0] + 0.5, F.noseY - 5], tip, [nx, F.noseY + 1.2]], 2, D.skinLine, (u) => 0.4 + 0.6 * u);
  }

  // mouth
  ctx.save();
  ctx.translate(fx(0, F.mouthY, t) + 2.5 * t, F.mouthY);
  ctx.scale(1 - 0.12 * t, 1);
  drawMouth(ctx, D, F, st, emo);
  ctx.restore();

  // eyes + brows
  for (const s of [-1, 1]) {
    const ex = fx(s * F.eyeX, F.eyeY, t);
    const sx = s > 0 ? 1 - 0.3 * t : 1 + 0.03 * t;
    ctx.save();
    ctx.translate(ex, F.eyeY);
    ctx.scale(s * sx, 1);
    drawEye(ctx, D, F, s, st, emo);
    drawBrow(ctx, D, F, s, emo);
    ctx.restore();
  }

  // gloom lines / sweat
  if (st.gloom > 0) {
    ctx.save();
    ctx.clip(head);
    const g = ctx.createLinearGradient(0, -70, 0, 4);
    g.addColorStop(0, rgba([70, 50, 140], 0.55 * st.gloom));
    g.addColorStop(1, rgba([70, 50, 140], 0));
    ctx.fillStyle = g;
    ctx.fillRect(-80, -80, 160, 84);
    ctx.strokeStyle = rgba([50, 34, 110], 0.6 * st.gloom);
    ctx.lineWidth = 1.6;
    for (let i = 0; i < 9; i++) {
      const x = -34 + i * 8.5;
      ctx.beginPath(); ctx.moveTo(fx(x, -20, t), -64); ctx.lineTo(fx(x, -20, t), -18 - (i % 3) * 6); ctx.stroke();
    }
    ctx.restore();
  }
  if (st.sweat > 0) {
    const x = fx(F.W * 0.78, -30, t) + 6, y = -34;
    const d = new Path2D();
    d.moveTo(x, y - 12); d.bezierCurveTo(x + 9, y + 2, x + 6, y + 9, x, y + 9); d.bezierCurveTo(x - 6, y + 9, x - 9, y + 2, x, y - 12);
    ctx.globalAlpha = clamp(st.sweat);
    cel(ctx, d, [190, 228, 255], { size: 0 });
    ctx.fillStyle = '#fff';
    ctx.fill(ellipsePath(x - 2, y + 3, 1.8, 2.6));
    ink(ctx, d, [70, 110, 170], 1.8, 1.3);
    ctx.globalAlpha = 1;
  }

  ink(ctx, head, D.skinLine, 3.2, 1.8);
  return head;
}

export function neckShadow(ctx, neck, head, D) {
  castShadow(ctx, neck, head, 0, 13, shadow1(D.skin));
  castShadow(ctx, neck, head, 0, 5, shadow2(D.skin), 0.5);
}

export { LIGHT, shadow2, lineOf };
