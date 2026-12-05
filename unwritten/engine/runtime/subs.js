// Burned-in subtitles. 16:9: lower band. 9:16: raised to ~72% height so platform UI never covers them.
// Speaker name in the character's colour, line in white with a heavy ink outline; quick fade/rise in.
function wrap(ctx, text, maxW) {
  const words = text.split(/\s+/);
  const lines = [];
  let cur = '';
  for (const w of words) {
    const t = cur ? `${cur} ${w}` : w;
    if (ctx.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t;
  }
  if (cur) lines.push(cur);
  return lines;
}

export function drawSubtitle(ctx, line, t, E) {
  if (!line || !line.text) return;
  const t0 = line.start - 0.04, t1 = line.end + 0.3;
  if (t < t0 || t > t1) return;
  const tall = E.H > E.W;
  const a = Math.min(1, (t - t0) / 0.12, (t1 - t) / 0.12);
  const size = Math.round(tall ? E.W * 0.056 : E.H * 0.046);
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalAlpha = a;
  ctx.font = `800 ${size}px Montserrat`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'alphabetic';
  ctx.lineJoin = 'round';
  const lines = wrap(ctx, line.text, E.W * (tall ? 0.84 : 0.74));
  const lh = size * 1.22;
  const baseY = tall ? E.H * 0.73 : E.H * 0.915;
  const y0 = baseY - (lines.length - 1) * lh + (1 - a) * size * 0.25;
  // speaker tag
  const P = E.P.subtitle || {};
  if (line.speaker) {
    const ns = Math.round(size * 0.62);
    ctx.font = `800 ${ns}px Montserrat`;
    const label = line.speaker.toUpperCase();
    const tw = ctx.measureText(label).width + ns * 1.1;
    const ty = y0 - size * 1.12;
    ctx.fillStyle = 'rgba(16,14,28,0.82)';
    ctx.beginPath();
    ctx.roundRect(E.W / 2 - tw / 2, ty - ns * 0.95, tw, ns * 1.35, ns * 0.3);
    ctx.fill();
    ctx.fillStyle = (P.name && P.name[line.speaker]) || '#ffd678';
    ctx.fillText(label, E.W / 2, ty);
  }
  ctx.font = `800 ${size}px Montserrat`;
  lines.forEach((s, i) => {
    const y = y0 + i * lh;
    ctx.strokeStyle = P.stroke || '#141622';
    ctx.lineWidth = size * 0.2;
    ctx.strokeText(s, E.W / 2, y);
    ctx.fillStyle = P.fill || '#ffffff';
    ctx.fillText(s, E.W / 2, y);
  });
  ctx.restore();
}
