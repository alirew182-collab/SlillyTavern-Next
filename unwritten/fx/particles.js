// Particles: dust (floating motes in sun light), sparks (radial burst with gravity), petals (falling, tumbling).
// Every particle is a pure function of (index, time) — no state, fully deterministic, seekable.
import { rand, noise1 } from '../engine/runtime/rand.js';
import { rgba, hex } from '../engine/runtime/draw.js';

function dust(ctx, u, f, E) {
  const N = f.count || 70;
  const fade = Math.min(1, u * 6, (1 - u) * 6);
  const px = E.px;
  ctx.save();
  ctx.globalCompositeOperation = 'screen';
  for (let i = 0; i < N; i++) {
    const depth = 0.5 + rand('dd', i) * 1.2;                 // parallax with the camera
    const x0 = rand('dx', i) * E.W * 1.4, y0 = rand('dy', i) * E.H * 1.2;
    let x = x0 + noise1(`dwx${i}`, E.t * 0.18) * 90 * px + E.t * 8 * px - E.view.cx * E.scale * 0.15 / depth;
    let y = y0 + noise1(`dwy${i}`, E.t * 0.15) * 70 * px - E.t * 10 * px - E.view.cy * E.scale * 0.15 / depth;
    x = ((x % (E.W * 1.4)) + E.W * 1.4) % (E.W * 1.4) - E.W * 0.2;
    y = ((y % (E.H * 1.2)) + E.H * 1.2) % (E.H * 1.2) - E.H * 0.1;
    // brighter inside the sun shafts (upper-left diagonal)
    const lit = 0.35 + 0.65 * Math.max(0, 1 - Math.abs((x / E.W) - (y / E.H) * 0.6 - 0.12) * 2.2);
    const r = (1.2 + rand('dr', i) * 2.6) * px / depth * (E.scale / (E.H / 1100));
    const tw = 0.55 + 0.45 * Math.sin(E.t * (1 + rand('dt', i) * 2) + i);
    ctx.fillStyle = rgba(hex(E.P.light || '#fff1cf'), 0.75 * fade * lit * tw);
    ctx.beginPath();
    ctx.arc(x, y, Math.min(r, 7 * px), 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
}

function sparks(ctx, u, f, E) {
  const [fx, fy] = f.focus || E.focus;
  const N = f.count || 46;
  const px = E.px;
  const T = u * (f.dur || 0.7);
  ctx.save();
  ctx.globalCompositeOperation = 'lighter';
  ctx.lineCap = 'round';
  for (let i = 0; i < N; i++) {
    const a = rand('spa', i) * Math.PI * 2;
    const v = (500 + rand('spv', i) * 1400) * px;
    const life = 0.25 + rand('spl', i) * 0.45;
    if (T > life) continue;
    const k = T / life;
    const x = fx + Math.cos(a) * v * T, y = fy + Math.sin(a) * v * T + 900 * px * T * T;
    const vx = Math.cos(a) * v, vy = Math.sin(a) * v + 1800 * px * T;
    const L = 0.022;
    ctx.strokeStyle = rgba(k < 0.4 ? [255, 250, 220] : [255, 196, 90], 1 - k);
    ctx.lineWidth = (3.2 - 2 * k) * px;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x - vx * L, y - vy * L);
    ctx.stroke();
  }
  ctx.restore();
}

function petals(ctx, u, f, E) {
  const N = f.count || 40;
  const px = E.px;
  const fade = Math.min(1, u * 5, (1 - u) * 5);
  ctx.save();
  for (let i = 0; i < N; i++) {
    const sp = 60 + rand('pv', i) * 90;
    const x = (rand('px', i) * E.W * 1.3 + E.t * 70 * px + noise1(`pw${i}`, E.t * 0.6) * 80 * px) % (E.W * 1.3) - E.W * 0.15;
    const y = (rand('py', i) * E.H * 1.3 + E.t * sp * px) % (E.H * 1.3) - E.H * 0.15;
    const rot = E.t * (1 + rand('pr', i) * 3) + i;
    const flip = Math.abs(Math.sin(E.t * (1.5 + rand('pf', i) * 2) + i));
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot);
    ctx.scale(1, 0.25 + flip * 0.75);
    ctx.fillStyle = rgba(i % 3 ? [255, 196, 214] : [255, 226, 236], 0.95 * fade);
    ctx.beginPath();
    ctx.ellipse(0, 0, 9 * px, 5 * px, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

const KINDS = { dust, sparks, petals };

export default {
  stage: 'screen',
  draw(ctx, u, f, E) { (KINDS[f.kind || 'dust'] || dust)(ctx, u, f, E); },
};
