// Onomatopoeia: big hand-lettered text that pops in with overshoot, jitters on twos, and fades out.
import { rand } from '../engine/runtime/rand.js';

const back = (x, s = 2.6) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);

export default {
  stage: 'screen',
  draw(ctx, u, f, E) {
    const tall = E.H > E.W;
    const size = (f.size || 1) * Math.min(E.W, E.H) * (tall ? 0.2 : 0.17);
    let x = E.W * (tall ? 0.5 : (f.x ?? 0.5));
    let y = E.H * (f.y ?? 0.3);
    // never cover the face the effect is about: move to the other side (16:9) or above/below it (9:16)
    const [fx, fy] = E.focus || [-1e4, -1e4];
    const tw = size * (f.text || 'BAM!').length * 0.32, th = size * 0.55;
    if (Math.abs(x - fx) < tw + size * 0.3 && Math.abs(y - fy) < th + size * 0.5) {
      if (tall) y = fy - size * 1.1 > size * 0.7 ? fy - size * 1.1 : fy + size * 1.4;
      else x = fx < E.W / 2 ? Math.min(E.W - tw - 20, fx + tw + size * 0.6) : Math.max(tw + 20, fx - tw - size * 0.6);
    }
    const pop = u < 0.18 ? back(u / 0.18) : 1;
    const fade = u > 0.75 ? 1 - (u - 0.75) / 0.25 : 1;
    const j = Math.floor(E.n / 2);
    ctx.save();
    ctx.translate(x + (rand('sfxj', j) - 0.5) * size * 0.04, y + (rand('sfxk', j) - 0.5) * size * 0.04);
    ctx.rotate((f.rot ?? -9) * Math.PI / 180);
    ctx.scale(pop * (1 + u * 0.12), pop * (1 + u * 0.12));
    ctx.globalAlpha = fade;
    ctx.font = `${Math.round(size)}px Bangers`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round';
    const text = f.text || 'BAM!';
    // colour drop + thick ink outline + fill with a hard two-tone split
    ctx.fillStyle = f.shadow || '#e2335a';
    ctx.fillText(text, size * 0.06, size * 0.07);
    ctx.strokeStyle = '#120e1c';
    ctx.lineWidth = size * 0.12;
    ctx.strokeText(text, 0, 0);
    const g = ctx.createLinearGradient(0, -size * 0.45, 0, size * 0.45);
    g.addColorStop(0, f.color || '#fff6a0');
    g.addColorStop(0.5, f.color || '#fff6a0');
    g.addColorStop(0.5, f.color2 || '#ffc23a');
    g.addColorStop(1, f.color2 || '#ffc23a');
    ctx.fillStyle = g;
    ctx.fillText(text, 0, 0);
    ctx.restore();
  },
};
