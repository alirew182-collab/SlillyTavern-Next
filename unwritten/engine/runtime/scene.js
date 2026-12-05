// Scene renderer: one compiled scene plan -> frame N (N / fps seconds). No timers, no unseeded randomness:
// any frame can be rendered alone, in any order, in any format.
import { drawCharacter, anchors, resolve } from './rig/character.js';
import { castOf } from '/characters/index.js';
import { frame as frameView, move } from './camera.js';
import { fxOf } from '/fx/index.js';
import { buildTimeline, charState } from './animate.js';
import { drawSubtitle } from './subs.js';
import { mirrorLight, rgba, hex, INK } from './draw.js';

let S = null;

const mkCanvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

export async function init(plan, canvas) {
  const loc = (await import(`/scenes/${plan.location}.js`)).default;
  const P = (await import(plan.palette)).default;
  canvas.width = plan.W;
  canvas.height = plan.H;
  const aspect = plan.W / plan.H;
  const cast = {};
  for (const [name, b] of Object.entries(plan.blocking)) {
    const def = castOf(name);
    if (!def) throw new Error(`unknown character ${name}`);
    resolve(def);
    cast[name] = { def, b, a: anchors(def) };
  }
  const targets = (names, speaker) => names.map((n) => ({ name: n, x: cast[n].b.x, a: cast[n].a, speaking: n === speaker }));
  const all = Object.keys(cast);
  const ref = frameView('wide', targets(all), aspect, { noCollapse: true });
  ref.l = ref.cx - (ref.h * aspect) / 2; ref.r = ref.cx + (ref.h * aspect) / 2;
  ref.t = ref.cy - ref.h / 2; ref.b = ref.cy + ref.h / 2;
  for (const sh of plan.shots) {
    const c = sh.camera || {};
    const names = c.framing === 'wide' || c.framing === 'full' || !c.target ? all : [].concat(c.target);
    const speaker = sh.line?.speaker;
    const facing = names.length === 1 ? cast[names[0]].b.facing : 0;
    sh._view = frameView(c.framing || 'medium', targets(names, speaker), aspect, { facing });
  }
  S = { plan, loc, P, cast, ref, aspect, canvas, ctx: canvas.getContext('2d'), tl: buildTimeline(plan),
    A: mkCanvas(plan.W, plan.H), B: mkCanvas(plan.W, plan.H), bg: mkCanvas(Math.ceil(plan.W / 2), Math.ceil(plan.H / 2)),
    px: Math.min(plan.W, plan.H) / 1080 };
  return { frames: plan.frames, ref, views: plan.shots.map((s) => s._view) };
}

function shotAt(t) {
  const sh = S.plan.shots;
  let k = 0;
  while (k + 1 < sh.length && sh[k + 1].start <= t + 1e-9) k++;
  return k;
}

function setView(ctx, v, d = 1) {
  const r = S.ref;
  const cx = r.cx + (v.cx - r.cx) / d, cy = r.cy + (v.cy - r.cy) / d;
  const h = r.h * Math.pow(v.h / r.h, 1 / d);
  const s = S.plan.H / h;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.translate(S.plan.W / 2, S.plan.H / 2);
  if (v.rot) ctx.rotate(v.rot / d);
  ctx.translate(-cx * s, -cy * s);
  ctx.scale(s, s);
  return s;
}

function activeFx(sh, t) {
  return (sh.fx || []).map((f) => ({ f, u: (t - f.at) / Math.max(1e-3, f.dur) })).filter(({ u }) => u >= 0 && u < 1)
    .map((x) => ({ ...x, impl: fxOf(x.f.type) })).filter((x) => x.impl);
}

function toScreen(v, x, y) {
  const s = S.plan.H / v.h;
  return [S.plan.W / 2 + (x - v.cx) * s, S.plan.H / 2 + (y - v.cy) * s];
}

/** Draw shot k at time t / frame n into ctx. Returns the env used for post effects. */
function drawShot(ctx, k, t, n) {
  const { plan, loc, P } = S;
  const sh = plan.shots[k];
  const u = (t - sh.start) / Math.max(1e-3, sh.end - sh.start);
  let view = move(sh._view, sh.camera?.move ? { type: sh.camera.move, ease: sh.camera.ease, amount: sh.camera.amount } : null, u, t, S.aspect,
    `cam${k}`);
  const fx = activeFx(sh, t);
  for (const x of fx) if (x.impl.stage === 'camera') view = x.impl.apply(view, x.u, x.f, { t, n });
  const close = ['close', 'xclose'].includes(sh.camera?.framing);
  const env = { t, n, ref: S.ref, px: S.px, view };
  // background layers (behind the characters); on close shots render at half res + blur = depth of field
  const back = loc.layers.filter((l) => !l.front);
  if (close) {
    const b = S.bg.getContext('2d');
    for (const l of back) {
      setView(b, view, l.d);
      b.setTransform(...(() => { const m = b.getTransform(); return [m.a * 0.5, m.b * 0.5, m.c * 0.5, m.d * 0.5, m.e * 0.5, m.f * 0.5]; })());
      l.draw(b, P, env);
    }
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.filter = `blur(${(3 * S.px).toFixed(1)}px)`;
    ctx.drawImage(S.bg, 0, 0, plan.W, plan.H);
    ctx.filter = 'none';
  } else {
    for (const l of back) { setView(ctx, view, l.d); l.draw(ctx, P, env); }
  }
  // characters: contact shadows, then figures (speaker drawn last so gestures overlap the listener)
  const s = setView(ctx, view, 1);
  INK.k = Math.min(1, Math.pow((plan.H / S.ref.h) / s, 0.5));
  const names = Object.keys(S.cast).sort((a, b) => (sh.line?.speaker === a) - (sh.line?.speaker === b));
  for (const name of names) {
    const { b, def } = S.cast[name];
    const sc = def._resolved.build.sc;
    ctx.save();
    ctx.translate(b.x, 0);
    ctx.fillStyle = rgba(hex(P.shadow || '#3a2f52'), 0.3);
    ctx.beginPath(); ctx.ellipse(0, 4, 150 * sc, 24 * sc, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = rgba(hex(P.shadow || '#3a2f52'), 0.12);
    ctx.beginPath(); ctx.moveTo(-100 * sc, 0); ctx.lineTo(100 * sc, 0); ctx.lineTo(420 * sc, 70); ctx.lineTo(160 * sc, 74); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  for (const name of names) {
    const { b, def } = S.cast[name];
    const st = charState(plan, S.tl, name, n, sh);
    ctx.save();
    ctx.translate(b.x, 0);
    if (b.facing < 0) ctx.scale(-1, 1);
    mirrorLight(b.facing < 0);
    drawCharacter(ctx, def, st);
    mirrorLight(false);
    ctx.restore();
  }
  INK.k = 1;
  // foreground layers
  for (const l of loc.layers.filter((l) => l.front)) {
    if (close) continue;              // would fill the whole frame on a close-up
    setView(ctx, view, l.d);
    l.draw(ctx, P, { ...env, px: 1 / s });
  }
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  // focus point for fx: speaker's (or target's) face on screen
  const who = sh.line?.speaker || [].concat(sh.camera?.target || Object.keys(S.cast)[0])[0];
  const W = S.cast[who];
  const focus = W ? toScreen(view, W.b.x + W.b.facing * 40, W.a.eye + 40) : [plan.W / 2, plan.H / 2];
  const E = { t, n, W: plan.W, H: plan.H, P, px: S.px, view, scale: s, focus };
  for (const x of fx) if (x.impl.stage === 'screen') x.impl.draw(ctx, x.u, x.f, E);
  return { E, fx, sh };
}

function grade(ctx) {
  const { W, H } = S.plan;
  const G = S.P.grade || {};
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  // warm bloom from the window side
  const g = ctx.createRadialGradient(W * 0.08, H * 0.05, 0, W * 0.08, H * 0.05, Math.hypot(W, H) * 0.7);
  g.addColorStop(0, rgba(hex(S.P.light || '#fff1cf'), G.bloom ?? 0.18));
  g.addColorStop(1, rgba(hex(S.P.light || '#fff1cf'), 0));
  ctx.globalCompositeOperation = 'screen';
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
  // vignette
  const v = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.42, W / 2, H / 2, Math.hypot(W, H) * 0.62);
  v.addColorStop(0, 'rgba(24,16,40,0)');
  v.addColorStop(1, `rgba(24,16,40,${G.vignette ?? 0.3})`);
  ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = v;
  ctx.fillRect(0, 0, W, H);
  ctx.restore();
}

export function frame(n) {
  const { plan, ctx } = S;
  const t = n / plan.fps;
  const k = shotAt(t);
  const prev = plan.shots[k - 1];
  const tr = prev?.transition;
  const impl = tr && fxOf(tr.type);
  let res;
  if (impl && impl.stage === 'transition' && t < plan.shots[k].start + tr.dur) {
    const u = (t - plan.shots[k].start) / tr.dur;
    const resA = drawShot(S.A.getContext('2d'), k - 1, t, n);
    res = drawShot(S.B.getContext('2d'), k, t, n);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    impl.composite(ctx, S.A, S.B, u, res.E, resA.E.focus, res.E.focus);
  } else {
    res = drawShot(ctx, k, t, n);
  }
  for (const x of res.fx) if (x.impl.stage === 'post') x.impl.draw(ctx, x.u, x.f, res.E);
  grade(ctx);
  if (plan.subtitles?.burn) {
    // the line of the current shot, or the previous line while its tail is still on screen
    const line = res.sh.line && t >= res.sh.line.start - 0.04 ? res.sh.line : prev?.line;
    drawSubtitle(ctx, line, t, res.E);
  }
}

export function info() { return S && { frames: S.plan.frames, ref: S.ref }; }
