// Character sheet: front + 3/4 full body, three emotion close-ups, palette swatches, name and notes.
import { drawCharacter, anchors, resolve } from './rig/character.js';
import { rgba, mix, hex } from './draw.js';
import { emotion } from './rig/emotions.js';

function backdrop(ctx, W, H, D) {
  const g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, rgba(mix([236, 236, 244], D.rim, 0.08)));
  g.addColorStop(1, rgba([200, 204, 220]));
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(80,90,130,0.07)';
  ctx.lineWidth = 1;
  for (let x = 0; x < W; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
  for (let y = 0; y < H; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
}

function label(ctx, text, x, y, size = 22, color = '#2a2c40', font = 'Montserrat', weight = 700) {
  ctx.font = `${weight} ${size}px ${font}`;
  ctx.fillStyle = color;
  ctx.fillText(text, x, y);
}

function floorShadow(ctx, x, y, w) {
  ctx.fillStyle = 'rgba(40,40,70,0.18)';
  ctx.beginPath();
  ctx.ellipse(x, y, w, w * 0.13, 0, 0, Math.PI * 2);
  ctx.fill();
}

export function sheet(canvas, def, { time = 0.4 } = {}) {
  const W = 1920, H = 1080;
  canvas.width = W; canvas.height = H;
  const ctx = canvas.getContext('2d');
  const D = resolve(def);
  backdrop(ctx, W, H, D);
  const A = anchors(def);

  // full bodies
  const figH = 860;
  const k = figH / (A.height + 30);
  const views = [{ x: 270, turn: 0, pose: 'idle', title: 'FRONT' }, { x: 730, turn: 1, pose: 'talk2', title: '3/4' }];
  for (const v of views) {
    floorShadow(ctx, v.x, 1010, 120);
    ctx.save();
    ctx.translate(v.x, 1010);
    ctx.scale(k, k);
    drawCharacter(ctx, def, { pose: v.pose, emotion: 'neutral', turn: v.turn, time, blink: 0 });
    ctx.restore();
    label(ctx, v.title, v.x - 40, 1058, 20, '#5a5e7a');
  }

  // emotion close-ups
  const emos = def.signature || ['happy', 'angry', 'shocked'];
  const pw = 270, ph = 360, px0 = 1010, py0 = 150;
  emos.forEach((e, i) => {
    const x = px0 + i * (pw + 22), y = py0;
    ctx.save();
    const r = new Path2D();
    r.roundRect(x, y, pw, ph, 18);
    ctx.fillStyle = rgba(mix([40, 44, 70], D.rim, 0.12));
    ctx.fill(r);
    ctx.clip(r);
    const g = ctx.createRadialGradient(x + pw / 2, y + ph * 0.4, 20, x + pw / 2, y + ph * 0.4, ph * 0.7);
    g.addColorStop(0, rgba(mix([70, 76, 110], D.rim, 0.25)));
    g.addColorStop(1, rgba([30, 32, 52]));
    ctx.fillStyle = g;
    ctx.fillRect(x, y, pw, ph);
    const kk = 2.45;
    ctx.translate(x + pw / 2 - 6, y + ph * 0.42 - A.eye * kk);
    ctx.scale(kk, kk);
    const pose = e === 'shocked' || e === 'scared' ? 'shock' : e === 'angry' ? 'fists' : e === 'smirk' ? 'crossed' : 'idle';
    drawCharacter(ctx, def, { pose, emotion: e, turn: i === 1 ? 0.55 : 0.2, time: time + i, blink: 0, look: i === 1 ? [0.4, 0] : null });
    ctx.restore();
    ctx.strokeStyle = 'rgba(30,30,50,0.85)';
    ctx.lineWidth = 3;
    ctx.stroke(r);
    label(ctx, emotion(e).name.toUpperCase(), x + 14, y + ph + 34, 20, '#3a3e5a');
  });

  // talking mouths row (visemes)
  const vis = ['closed', 'A', 'I', 'U', 'E', 'O'];
  const vy = 600, vw = 136;
  label(ctx, 'LIP-SYNC  closed / A / I / U / E / O    ·    EYES  open / half / closed', 1010, vy - 14, 18, '#3a3e5a');
  vis.forEach((m, i) => {
    const x = 1010 + i * (vw + 10);
    ctx.save();
    const r = new Path2D();
    r.roundRect(x, vy, vw, 150, 12);
    ctx.fillStyle = 'rgba(40,44,70,0.85)';
    ctx.fill(r);
    ctx.clip(r);
    const kk = 1.55;
    ctx.translate(x + vw / 2, vy + 66 - A.eye * kk);
    ctx.scale(kk, kk);
    drawCharacter(ctx, def, { pose: 'idle', emotion: 'neutral', turn: 0, time, blink: 0, mouth: m, talking: true,
      eyes: i === 4 ? 'half' : i === 5 ? 'closed' : 'open' });
    ctx.restore();
    label(ctx, m, x + 8, vy + 144, 16, '#ffffff');
  });

  // header
  label(ctx, def.name.toUpperCase(), 40, 78, 66, '#1c1e30', 'Anton', 400);
  ctx.font = '700 22px Montserrat';
  const nameW = ctx.measureText(def.name.toUpperCase()).width;
  label(ctx, `${def.age} y.o. · ${def.height} cm`, 40 + Math.max(nameW * 1.75, 230), 74, 22, '#4a4e6a');
  ctx.font = '500 20px Montserrat';
  ctx.fillStyle = '#3a3e5a';
  wrap(ctx, def.about || '', 1010, 820, 860, 28);

  // palette swatches
  const sw = [D.skin, D.hair.color, D.hair.hi, D.eyes.color, D.outfit.main, D.outfit.second, D.outfit.accent, D.rim];
  const names = ['skin', 'hair', 'hair hi', 'eyes', 'main', 'second', 'accent', 'rim'];
  sw.forEach((c, i) => {
    const x = 1010 + i * 108, y = 920;
    ctx.fillStyle = rgba(hex(c));
    ctx.fillRect(x, y, 92, 54);
    ctx.strokeStyle = 'rgba(20,20,40,0.6)';
    ctx.strokeRect(x, y, 92, 54);
    label(ctx, names[i], x, y + 76, 15, '#4a4e6a', 'Montserrat', 600);
  });
}

function wrap(ctx, text, x, y, w, lh) {
  const words = text.split(' ');
  let line = '';
  for (const wd of words) {
    const t = line ? `${line} ${wd}` : wd;
    if (ctx.measureText(t).width > w) { ctx.fillText(line, x, y); line = wd; y += lh; } else line = t;
  }
  if (line) ctx.fillText(line, x, y);
}
