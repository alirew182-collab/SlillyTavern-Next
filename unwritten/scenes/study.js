// Location: the academy study, morning. Parallax layers (d = depth; 1 = the character plane):
//   sky + city (d 7) -> back wall, windows, blackboard, bookshelf (d 1.7) -> desk & plant (d 1.25)
//   -> floor, rug, sun patches (d 1) -> [characters] -> foreground leaves (d 0.55)
// Light: low morning sun through the left windows (matches the rig's upper-left key light).
// Coordinates are world units at the reference framing; floor/back-wall junction at y = -200 (wall layer).
import { rgba, mix, hex, mul, lighten, cel, ink, part, lineOf, shadow1, shadow2, smoothPath, clamp } from '../engine/runtime/draw.js';
import { rand, noise1 } from '../engine/runtime/rand.js';

const HORIZON = -620;
const WALL_BASE = -200;
const WINDOWS = [{ x: -1050, w: 360 }, { x: -430, w: 360 }];
const WIN_TOP = -1560, WIN_SILL = -470;

function rectP(x, y, w, h) { const p = new Path2D(); p.rect(x, y, w, h); return p; }
function poly(pts) { const p = new Path2D(); p.moveTo(...pts[0]); for (const q of pts.slice(1)) p.lineTo(...q); p.closePath(); return p; }
function archP(cx, top, bottom, w, reverse = false) {
  const p = new Path2D();
  const r = w / 2;
  if (!reverse) {
    p.moveTo(cx - r, bottom);
    p.lineTo(cx - r, top + r);
    p.arc(cx, top + r, r, Math.PI, 0);
    p.lineTo(cx + r, bottom);
  } else {               // opposite winding: cuts a hole when added to a clockwise outline (nonzero fill)
    p.moveTo(cx + r, bottom);
    p.lineTo(cx + r, top + r);
    p.arc(cx, top + r, r, 0, Math.PI, true);
    p.lineTo(cx - r, bottom);
  }
  p.closePath();
  return p;
}

// ---------------- sky / city ----------------
function sky(ctx, P, e) {
  const g = ctx.createLinearGradient(0, -2600, 0, -300);
  g.addColorStop(0, P.sky[0]);
  g.addColorStop(0.62, P.sky[1]);
  g.addColorStop(1, P.sky[2]);
  ctx.fillStyle = g;
  ctx.fillRect(-4000, -3200, 8000, 4400);
  // sun glow (upper left, behind the windows)
  const sg = ctx.createRadialGradient(-1500, -1500, 0, -1500, -1500, 1300);
  sg.addColorStop(0, rgba(hex(P.light), 0.95));
  sg.addColorStop(0.25, rgba(hex(P.light), 0.45));
  sg.addColorStop(1, rgba(hex(P.light), 0));
  ctx.fillStyle = sg;
  ctx.fillRect(-4000, -3200, 8000, 4400);
  // cel clouds: flat base + hard shadow underside, slow drift
  const cloud = hex(P.cloud);
  for (let i = 0; i < 6; i++) {
    const cx = -2400 + i * 860 + rand('cl', i) * 200 + e.t * 9;
    const cy = -1900 + rand('cy', i) * 900;
    const s = 0.45 + rand('cs', i) * 0.5;
    // one bumpy outline (overlapping circles would break the evenodd cel crescent)
    const pts = [];
    for (let k = 0; k < 14; k++) {
      const a = (k / 14) * Math.PI * 2;
      const bump = k % 2 ? 0.78 : 1 + rand('cb', i * 20 + k) * 0.25;
      const rx = 230 * s * bump, ry = 90 * s * bump * (Math.sin(a) < 0 ? 1.3 : 0.55);
      pts.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]);
    }
    const p = smoothPath(pts, true, 0.5);
    cel(ctx, p, cloud, { size: 26 * s, dark: mix(cloud, hex(P.sky[0]), 0.35) });
    ctx.restore();
  }
  // distant city: towers and roofs in atmospheric haze (two depths)
  for (const [layer, base, alpha] of [[0, -560, 0.55], [1, -470, 0.8]]) {
    const col = mix(hex(P.far), hex(P.sky[2]), layer ? 0.2 : 0.5);
    ctx.fillStyle = rgba(col, alpha);
    const p = new Path2D();
    p.moveTo(-4000, 400);
    let x = -4000;
    let i = 0;
    while (x < 4000) {
      const w = 90 + rand(`bw${layer}`, i) * 160;
      const h = 80 + rand(`bh${layer}`, i) * (layer ? 220 : 380);
      const top = base - h;
      p.lineTo(x, top);
      if (rand(`sp${layer}`, i) < 0.3) { p.lineTo(x + w / 2, top - 120 - rand('spire', i) * 160); }
      else if (rand(`rf${layer}`, i) < 0.5) { p.lineTo(x + w / 2, top - 50); }
      p.lineTo(x + w, top);
      x += w + rand(`gap${layer}`, i) * 30;
      i++;
    }
    p.lineTo(4000, 400);
    p.closePath();
    ctx.fill(p);
  }
  // haze band over the horizon
  const hz = ctx.createLinearGradient(0, -900, 0, -300);
  hz.addColorStop(0, rgba(hex(P.haze), 0));
  hz.addColorStop(1, rgba(hex(P.haze), 0.75));
  ctx.fillStyle = hz;
  ctx.fillRect(-4000, -900, 8000, 1300);
}

// ---------------- back wall ----------------
function book(ctx, x, y, w, h, col, tilt = 0) {
  ctx.save();
  ctx.translate(x + w / 2, y);
  ctx.rotate(tilt);
  const p = rectP(-w / 2, -h, w, h);
  part(ctx, p, col, { size: w * 0.35, lw: 2.2, heavy: 1.6 });
  ctx.fillStyle = rgba(lighten(col, 0.45), 0.85);
  ctx.fillRect(-w / 2 + 3, -h + h * 0.15, w - 6, 3);
  ctx.fillRect(-w / 2 + 3, -h * 0.22, w - 6, 3);
  ctx.restore();
}

function wall(ctx, P, e) {
  const W0 = hex(P.wall);
  // wall plane with window holes
  const holes = WINDOWS.map((w) => archP(w.x, WIN_TOP, WIN_SILL, w.w));
  const wp = rectP(-4000, -3200, 8000, 3800);   // runs below the floor line: the floor layer covers it
  for (const h of holes) wp.addPath(h);
  const g = ctx.createLinearGradient(-1600, 0, 1900, 0);
  g.addColorStop(0, rgba(lighten(W0, 0.18)));
  g.addColorStop(0.45, rgba(W0));
  g.addColorStop(1, rgba(mix(W0, hex(P.wallShade), 0.55)));
  ctx.fillStyle = g;
  ctx.fill(wp, 'evenodd');
  // ceiling shadow + crown moulding
  const cg = ctx.createLinearGradient(0, -2300, 0, -1700);
  cg.addColorStop(0, rgba(hex(P.wallDark), 0.75));
  cg.addColorStop(1, rgba(hex(P.wallDark), 0));
  ctx.fillStyle = cg;
  ctx.fillRect(-4000, -3200, 8000, 1500);
  part(ctx, rectP(-4000, -1880, 8000, 46), hex(P.woodLight), { size: 18, lw: 2.5 });
  // pilasters between windows (hard cel)
  for (const x of [-1340, -740, -120, 1980]) {
    part(ctx, rectP(x - 38, -1834, 76, 1834 + WALL_BASE), mix(W0, [255, 255, 255], 0.12), { size: 22, lw: 2.4, heavy: 1.5 });
  }
  // windows: glass tint, frames, mullions, sill, curtains
  for (const w of WINDOWS) {
    const hole = archP(w.x, WIN_TOP, WIN_SILL, w.w);
    ctx.save();
    ctx.clip(hole);
    ctx.fillStyle = rgba([255, 255, 255], 0.08);
    ctx.fill(hole);
    // glare streaks
    ctx.fillStyle = rgba([255, 255, 255], 0.22);
    ctx.fill(poly([[w.x - 150, WIN_SILL], [w.x - 70, WIN_SILL], [w.x + 140, WIN_TOP], [w.x + 60, WIN_TOP]]));
    ctx.fillStyle = rgba([255, 255, 255], 0.12);
    ctx.fill(poly([[w.x - 40, WIN_SILL], [w.x - 10, WIN_SILL], [w.x + 200, WIN_TOP], [w.x + 170, WIN_TOP]]));
    ctx.restore();
    const wood = hex(P.wood);
    // frame ring
    const frame = archP(w.x, WIN_TOP - 26, WIN_SILL + 10, w.w + 52);
    frame.addPath(archP(w.x, WIN_TOP, WIN_SILL, w.w, true));
    ctx.save();
    cel(ctx, frame, wood, { size: 10 });
    ctx.restore();
    ctx.fillStyle = rgba(lineOf(wood));
    ink(ctx, archP(w.x, WIN_TOP - 26, WIN_SILL + 10, w.w + 52), lineOf(wood), 3);
    ink(ctx, hole, lineOf(wood), 2.4, 1.4);
    // mullions
    ctx.save();
    ctx.clip(hole);
    const mull = new Path2D();
    mull.rect(w.x - 7, WIN_TOP, 14, WIN_SILL - WIN_TOP);
    for (const y of [-1180, -840]) mull.rect(w.x - w.w / 2, y - 6, w.w, 12);
    part(ctx, mull, wood, { size: 4, lw: 2, heavy: 1.3 });
    ctx.restore();
    // sill ledge
    part(ctx, rectP(w.x - w.w / 2 - 50, WIN_SILL + 6, w.w + 100, 30), hex(P.woodLight), { size: 12, lw: 2.6 });
    // shadow cast by the frame on the wall (light from the left -> shadow to the right)
    ctx.fillStyle = rgba(hex(P.wallShade), 0.55);
    ctx.fill(poly([[w.x + w.w / 2 + 26, WIN_TOP + w.w / 2], [w.x + w.w / 2 + 60, WIN_TOP + w.w / 2 + 40],
      [w.x + w.w / 2 + 60, WIN_SILL + 60], [w.x + w.w / 2 + 26, WIN_SILL + 36]]));
    // curtains (gathered at both sides)
    const C = hex(P.curtain);
    for (const s of [-1, 1]) {
      const x0 = w.x + s * (w.w / 2 + 18);
      const sw = 0.7 + 0.3 * Math.sin(e.t * 0.7 + w.x);
      const pts = [[x0 - s * 6, WIN_TOP - 120], [x0 + s * 70, WIN_TOP - 120], [x0 + s * 52, -1000], [x0 + s * 28 + sw * 4, -860],
        [x0 + s * 58, -640], [x0 + s * 80, WIN_SILL + 40], [x0 - s * 26, WIN_SILL + 40], [x0 - s * 8 + sw * 3, -860], [x0 - s * 32, -1050]];
      const cp = smoothPath(pts, true, 0.35);
      cel(ctx, cp, C, { size: 22, dark2: 8, rim: { color: hex(P.curtainLight), w: 4, alpha: 0.7 } });
      // fold lines
      ctx.save();
      ctx.clip(cp);
      ctx.strokeStyle = rgba(shadow1(C), 0.9);
      ctx.lineWidth = 5;
      for (let k = 0; k < 3; k++) {
        const fx = x0 + s * (8 + k * 20);
        ctx.beginPath(); ctx.moveTo(fx, WIN_TOP - 110); ctx.quadraticCurveTo(fx + s * 6, -900, fx + s * (12 + k * 6), WIN_SILL + 40); ctx.stroke();
      }
      ctx.restore();
      ink(ctx, cp, lineOf(C), 3);
      // tie-back
      part(ctx, rectP(Math.min(x0 - s * 20, x0 + s * 64), -880, 84, 16), hex(P.rugTrim), { size: 5, lw: 2 });
    }
    // curtain rod
    part(ctx, rectP(w.x - w.w / 2 - 120, WIN_TOP - 140, w.w + 240, 16), hex(P.woodDark), { size: 6, lw: 2.4 });
  }
  // blackboard
  const bx = 280, by = -1360, bw = 760, bh = 520;
  part(ctx, rectP(bx - 26, by - 26, bw + 52, bh + 52), hex(P.wood), { size: 14, lw: 3 });
  const board = rectP(bx, by, bw, bh);
  const B = hex(P.board);
  cel(ctx, board, B, { size: 0 });
  ctx.save();
  ctx.clip(board);
  // smudges of old chalk
  for (let i = 0; i < 7; i++) {
    ctx.fillStyle = rgba(hex(P.chalk), 0.05 + rand('smg', i) * 0.05);
    ctx.beginPath();
    ctx.ellipse(bx + rand('smx', i) * bw, by + rand('smy', i) * bh, 80 + rand('smr', i) * 120, 30 + rand('sms', i) * 40, -0.2, 0, Math.PI * 2);
    ctx.fill();
  }
  // hard shadow of the frame on the board (top-left light)
  ctx.fillStyle = rgba(mul(B, 0.7), 0.8);
  ctx.fill(poly([[bx + bw, by], [bx + bw, by + bh], [bx + bw - 22, by + bh], [bx + bw - 22, by + 22], [bx, by + 22], [bx, by]]));
  ctx.restore();
  ink(ctx, board, lineOf(B), 2.4, 1.3);
  // chalk: WHO · DOES · WHAT, arrows, stick figure
  ctx.save();
  ctx.translate(bx + bw / 2, by + 150);
  ctx.rotate(-0.025);
  ctx.font = '700 70px Montserrat';
  ctx.textAlign = 'center';
  ctx.fillStyle = rgba(hex(P.chalk), 0.92);
  ctx.fillText('WHO · DOES · WHAT', 0, 0);
  ctx.strokeStyle = rgba(hex(P.chalk), 0.8);
  ctx.lineWidth = 6;
  ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-330, 30); ctx.quadraticCurveTo(0, 46, 330, 26); ctx.stroke();
  // arrows WHO -> DOES -> WHAT
  for (const [x0, x1] of [[-250, -90], [70, 220]]) {
    ctx.beginPath(); ctx.moveTo(x0, 90); ctx.quadraticCurveTo((x0 + x1) / 2, 130, x1, 92); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x1 - 20, 78); ctx.lineTo(x1, 92); ctx.lineTo(x1 - 24, 104); ctx.stroke();
  }
  ctx.font = '600 44px Montserrat';
  ctx.fillStyle = rgba(hex(P.chalk), 0.75);
  ctx.fillText('Rook  →  swims  →  ?', 0, 230);
  // stick figure doodle
  ctx.lineWidth = 5;
  ctx.beginPath(); ctx.arc(290, 190, 22, 0, Math.PI * 2); ctx.moveTo(290, 212); ctx.lineTo(290, 280);
  ctx.moveTo(260, 240); ctx.lineTo(320, 236); ctx.moveTo(290, 280); ctx.lineTo(270, 320); ctx.moveTo(290, 280); ctx.lineTo(312, 320); ctx.stroke();
  ctx.restore();
  // chalk tray
  part(ctx, rectP(bx - 10, by + bh + 22, bw + 20, 20), hex(P.woodLight), { size: 8, lw: 2.4 });
  ctx.fillStyle = rgba(hex(P.chalk));
  ctx.fillRect(bx + 120, by + bh + 14, 48, 10);
  ctx.fillRect(bx + 180, by + bh + 15, 30, 9);

  // bookshelf (right)
  const sx = 1220, sw = 720, sTop = -1720;
  const SH = hex(P.wood);
  part(ctx, rectP(sx, sTop, sw, -sTop + WALL_BASE + 40), mul(SH, 0.62), { size: 0, lw: 3.4 });
  for (let r = 0; r < 5; r++) {
    const y = sTop + 60 + r * 300;
    // books on the shelf
    let x = sx + 34;
    let i = 0;
    while (x < sx + sw - 60) {
      const k = r * 40 + i;
      const w = 28 + rand('bkw', k) * 26;
      const h = 170 + rand('bkh', k) * 90;
      if (rand('gap', k) < 0.1) { x += 40; i++; continue; }
      const tilt = rand('tl', k) < 0.08 ? 0.2 : 0;
      book(ctx, x, y + 236, w, h, hex(P.books[Math.floor(rand('bc', k) * P.books.length)]), tilt);
      x += w + 3 + (tilt ? 30 : 0);
      i++;
    }
    part(ctx, rectP(sx, y + 236, sw, 26), SH, { size: 10, lw: 2.6 });
  }
  // shelf sides
  part(ctx, rectP(sx - 20, sTop - 40, 46, -sTop + WALL_BASE + 80), hex(P.woodLight), { size: 16, lw: 3 });
  part(ctx, rectP(sx + sw - 26, sTop - 40, 46, -sTop + WALL_BASE + 80), SH, { size: 16, lw: 3 });
  part(ctx, rectP(sx - 40, sTop - 70, sw + 80, 40), hex(P.woodLight), { size: 14, lw: 3 });

  // wainscot (lower panelling) + baseboard
  const wy = WALL_BASE - 330;
  part(ctx, rectP(-4000, wy, 8000, 330), hex(P.woodLight), { size: 0, lw: 3 });
  for (let x = -3960; x < 4000; x += 300) {
    const p = rectP(x + 22, wy + 46, 256, 220);
    cel(ctx, p, mul(hex(P.woodLight), 0.92), { size: 10 });
    ink(ctx, p, lineOf(hex(P.wood)), 2, 1.3);
  }
  part(ctx, rectP(-4000, wy - 18, 8000, 26), hex(P.wood), { size: 9, lw: 2.6 });
  // ambient occlusion at the wall base
  const ao = ctx.createLinearGradient(0, WALL_BASE - 120, 0, WALL_BASE);
  ao.addColorStop(0, rgba(hex(P.shadow), 0));
  ao.addColorStop(1, rgba(hex(P.shadow), 0.35));
  ctx.fillStyle = ao;
  ctx.fillRect(-4000, WALL_BASE - 120, 8000, 120);
}

// ---------------- props (desk, plant) ----------------
function props(ctx, P, e) {
  // desk at left, behind Seren
  const dx = -1250, dTop = -470, dw = 620;
  const W1 = hex(P.wood);
  const legs = new Path2D();
  legs.rect(dx - dw / 2 + 30, dTop, 40, -dTop - 130);
  legs.rect(dx + dw / 2 - 70, dTop, 40, -dTop - 130);
  part(ctx, legs, mul(W1, 0.8), { size: 12, lw: 2.6 });
  part(ctx, rectP(dx - dw / 2 + 50, dTop + 40, dw - 100, 120), mul(W1, 0.7), { size: 0, lw: 2.4 });
  part(ctx, poly([[dx - dw / 2 - 20, dTop], [dx + dw / 2 + 20, dTop], [dx + dw / 2 - 10, dTop - 40], [dx - dw / 2 + 10, dTop - 40]]),
    hex(P.woodLight), { size: 12, lw: 3 });
  part(ctx, rectP(dx - dw / 2 - 20, dTop, dw + 40, 30), W1, { size: 10, lw: 2.8 });
  // book stack, inkwell + quill, candle
  const cols = P.books.map(hex);
  [[0, 150, 40], [4, 140, 36], [-6, 160, 32]].reduce((y, [ox, w, h], i) => {
    part(ctx, rectP(dx - 200 + ox, y - h, w, h), cols[(i * 2 + 1) % cols.length], { size: 10, lw: 2.4 });
    ctx.fillStyle = rgba([250, 244, 228]);
    ctx.fillRect(dx - 200 + ox + w - 8, y - h + 6, 6, h - 12);
    return y - h;
  }, dTop - 40);
  const ink0 = new Path2D(); ink0.ellipse(dx + 40, dTop - 62, 30, 24, 0, 0, Math.PI * 2);
  part(ctx, ink0, [40, 48, 70], { size: 8, lw: 2.4, rim: { color: [200, 220, 255], w: 3 } });
  ctx.save();
  ctx.translate(dx + 50, dTop - 80);
  ctx.rotate(0.45 + Math.sin(e.t * 1.3) * 0.01);
  const q = smoothPath([[0, 0], [14, -60], [24, -150], [6, -210], [-10, -140], [-6, -60]], true, 0.4);
  part(ctx, q, [248, 244, 236], { size: 8, lw: 2 });
  ctx.restore();
  part(ctx, rectP(dx + 170, dTop - 150, 36, 110), [246, 238, 220], { size: 10, lw: 2.2 });
  const fl = noise1('flame', e.t * 6) * 4;
  const flame = smoothPath([[dx + 188, dTop - 154], [dx + 200, dTop - 175], [dx + 188 + fl, dTop - 205], [dx + 176, dTop - 175]], true, 0.5);
  ctx.fillStyle = rgba([255, 220, 120]);
  ctx.fill(flame);
  // potted fern (right, near the shelf)
  const px = 1060;
  for (let i = 0; i < 9; i++) {
    const a = -Math.PI / 2 + (i - 4) * 0.32 + noise1(`fern${i}`, e.t * 0.5) * 0.04;
    const len = 300 + rand('fl', i) * 160;
    const tip = [px + Math.cos(a) * len, -330 + Math.sin(a) * len * 0.9];
    const mid = [px + Math.cos(a) * len * 0.5 - (i - 4) * 10, -330 + Math.sin(a) * len * 0.6 - 40];
    const p = new Path2D();
    p.moveTo(px - 10, -330);
    p.quadraticCurveTo(mid[0] - 34, mid[1], tip[0], tip[1]);
    p.quadraticCurveTo(mid[0] + 34, mid[1] + 20, px + 10, -330);
    part(ctx, p, i % 2 ? [74, 128, 80] : [92, 150, 92], { size: 12, lw: 2.4 });
  }
  part(ctx, poly([[px - 110, -340], [px + 110, -340], [px + 80, -150], [px - 80, -150]]), [176, 98, 70], { size: 26, lw: 3 });
  part(ctx, rectP(px - 124, -366, 248, 34), [196, 116, 84], { size: 10, lw: 3 });
}

// ---------------- floor ----------------
function floor(ctx, P, e) {
  const F = hex(P.floor);
  const top = WALL_BASE, bot = 1400;
  const fp = rectP(-4000, top, 8000, bot - top);
  const g = ctx.createLinearGradient(0, top, 0, 900);
  g.addColorStop(0, rgba(mix(F, hex(P.haze), 0.25)));
  g.addColorStop(1, rgba(mul(F, 0.82)));
  ctx.fillStyle = g;
  ctx.fill(fp);
  ctx.save();
  ctx.clip(fp);
  // planks converge on the vanishing point (perspective)
  ctx.strokeStyle = rgba(hex(P.floorDark), 0.75);
  ctx.lineWidth = 2.5;
  for (let i = -40; i <= 40; i++) {
    const xb = i * 150;
    ctx.beginPath();
    ctx.moveTo(xb, 1400);
    const k = (top - HORIZON) / (1400 - HORIZON);
    ctx.lineTo(xb * k, top);
    ctx.stroke();
  }
  // staggered end joints at perspective depths
  for (let r = 0; r < 14; r++) {
    const z = 1 + r * 0.55;
    const y = HORIZON + (top + 40 - HORIZON) * z;
    if (y > 1400) break;
    const k = (y - HORIZON) / (1400 - HORIZON);
    for (let i = -40; i <= 40; i++) {
      if ((i + r) % 3) continue;
      const x0 = i * 150 * k, x1 = (i + 1) * 150 * k;
      ctx.beginPath();
      ctx.moveTo(x0, y);
      ctx.lineTo(x1, y);
      ctx.stroke();
    }
  }
  // wood grain tone bands
  for (let i = -40; i <= 40; i++) {
    if (rand('pl', i) < 0.55) continue;
    const k = (top - HORIZON) / (1400 - HORIZON);
    ctx.fillStyle = rgba(rand('plc', i) < 0.5 ? hex(P.floorLight) : hex(P.floorDark), 0.18);
    ctx.fill(poly([[i * 150, 1400], [(i + 1) * 150, 1400], [(i + 1) * 150 * k, top], [i * 150 * k, top]]));
  }
  // sun patches: window shapes thrown down-right onto the floor
  ctx.globalCompositeOperation = 'screen';
  for (const w of WINDOWS) {
    const x0 = w.x + 520, y0 = -150;
    const pg = ctx.createLinearGradient(x0, y0, x0 + 300, y0 + 400);
    pg.addColorStop(0, rgba(hex(P.light), 0.5));
    pg.addColorStop(1, rgba(hex(P.light), 0.28));
    ctx.fillStyle = pg;
    const pane = (a, b) => poly([[x0 + a * 1.1, y0 + b], [x0 + a * 1.1 + 160, y0 + b], [x0 + a * 1.1 + 160 + (b + 90) * 0.9, y0 + b + 90],
      [x0 + a * 1.1 + (b + 90) * 0.9, y0 + b + 90]]);
    for (const [a, b] of [[0, 0], [175, 0], [0, 105], [175, 105], [0, 210], [175, 210]]) ctx.fill(pane(a, b));
  }
  ctx.globalCompositeOperation = 'source-over';
  // rug (perspective rounded quad) with trim
  const rug = (inset) => {
    const yT = -110 + inset * 0.5, yB = 300 - inset * 0.9;
    const kT = (yT - HORIZON) / (300 - HORIZON);
    const hw = 860 - inset;
    return smoothPath([[-hw * kT, yT], [hw * kT, yT], [hw, yB], [-hw, yB]], true, 0.06);
  };
  cel(ctx, rug(0), hex(P.rugTrim), { size: 0 });
  ink(ctx, rug(0), lineOf(hex(P.rug)), 3);
  cel(ctx, rug(26), hex(P.rug), { size: 0 });
  ctx.save();
  ctx.clip(rug(26));
  ctx.strokeStyle = rgba(hex(P.rugTrim), 0.6);
  ctx.lineWidth = 6;
  ctx.stroke(rug(70));
  ctx.lineWidth = 3;
  ctx.stroke(rug(92));
  ctx.restore();
  // AO line where floor meets the wall
  const ao = ctx.createLinearGradient(0, top, 0, top + 90);
  ao.addColorStop(0, rgba(hex(P.shadow), 0.4));
  ao.addColorStop(1, rgba(hex(P.shadow), 0));
  ctx.fillStyle = ao;
  ctx.fillRect(-4000, top, 8000, 90);
  ctx.restore();
}

// ---------------- light shafts (additive, between props and characters) ----------------
function shafts(ctx, P, e) {
  ctx.save();
  ctx.globalCompositeOperation = 'screen';
  for (const [i, w] of WINDOWS.entries()) {
    const pulse = 0.85 + 0.15 * noise1(`shaft${i}`, e.t * 0.4);
    const x0 = w.x - w.w / 2 + 20, x1 = w.x + w.w / 2 - 20;
    const g = ctx.createLinearGradient(w.x, WIN_TOP, w.x + 700, 200);
    g.addColorStop(0, rgba(hex(P.light), 0.34 * pulse));
    g.addColorStop(0.7, rgba(hex(P.light), 0.12 * pulse));
    g.addColorStop(1, rgba(hex(P.light), 0));
    ctx.fillStyle = g;
    ctx.fill(poly([[x0, WIN_TOP + 140], [x1, WIN_TOP + 140], [x1 + 900, 260], [x0 + 700, 260]]));
  }
  ctx.restore();
}

// ---------------- foreground (out-of-focus, anchored to the reference frame corners) ----------------
function foreground(ctx, P, e) {
  const r = e.ref;
  const s = r.h / 1100;
  ctx.save();
  ctx.filter = `blur(${Math.round(10 * e.px)}px)`;
  const dark = mix(hex(P.wood), [20, 16, 30], 0.6);
  // leaves at lower-left
  for (let i = 0; i < 5; i++) {
    const bx = r.l - 40 * s + i * 60 * s, by = r.b + 60 * s;
    const a = -1.0 + i * 0.22 + noise1(`fg${i}`, e.t * 0.6) * 0.05;
    const len = (360 + i * 30) * s;
    const p = new Path2D();
    p.moveTo(bx, by);
    p.quadraticCurveTo(bx + Math.cos(a - 0.3) * len * 0.6, by + Math.sin(a - 0.3) * len * 0.6, bx + Math.cos(a) * len, by + Math.sin(a) * len);
    p.quadraticCurveTo(bx + Math.cos(a + 0.3) * len * 0.6, by + Math.sin(a + 0.3) * len * 0.6, bx, by);
    ctx.fillStyle = rgba(i % 2 ? [30, 52, 40] : [40, 66, 48], 0.95);
    ctx.fill(p);
  }
  // chair back at lower-right
  ctx.fillStyle = rgba(dark, 0.95);
  ctx.fillRect(r.r - 130 * s, r.b - 300 * s, 60 * s, 420 * s);
  ctx.fillRect(r.r - 260 * s, r.b - 300 * s, 300 * s, 46 * s);
  ctx.restore();
}

export default {
  name: 'study',
  horizon: HORIZON,
  layers: [
    { name: 'sky', d: 7, draw: sky },
    { name: 'wall', d: 1.7, draw: wall },
    { name: 'floor', d: 1, draw: floor },          // drawn before props: everything stands on it
    { name: 'props', d: 1.25, draw: props },
    { name: 'shafts', d: 1.2, draw: shafts },
    { name: 'fg', d: 0.55, draw: foreground, front: true },
  ],
};
