// Manga focus/speed lines: wedges from the frame edge toward the focus point. Redrawn on twos
// (new random set every 2 frames, like hand-drawn lines), fade in fast, fade out over the last third.
import { rand } from '../engine/runtime/rand.js';

export default {
  stage: 'screen',
  draw(ctx, u, f, E) {
    const [fx, fy] = f.focus || E.focus;
    const R = Math.hypot(E.W, E.H);
    const alpha = Math.min(1, u * 8) * (u > 0.66 ? (1 - u) / 0.34 : 1);
    const set = Math.floor(E.n / 2);
    const inner = (f.inner ?? 0.36) * Math.min(E.W, E.H);
    ctx.save();
    ctx.globalAlpha = alpha * (f.alpha ?? 0.9);
    ctx.fillStyle = f.color || '#ffffff';
    const N = f.count || 90;
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2 + rand(`sl${set}`, i) * 0.06;
      const w = (0.004 + rand(`slw${set}`, i) * 0.01);
      const r0 = inner * (0.8 + rand(`slr${set}`, i) * 0.6);
      ctx.beginPath();
      ctx.moveTo(fx + Math.cos(a) * r0, fy + Math.sin(a) * r0);
      ctx.lineTo(fx + Math.cos(a - w) * R, fy + Math.sin(a - w) * R);
      ctx.lineTo(fx + Math.cos(a + w) * R, fy + Math.sin(a + w) * R);
      ctx.closePath();
      ctx.fill();
    }
    // dark rim so white lines read on bright backgrounds
    const g = ctx.createRadialGradient(fx, fy, inner * 1.2, fx, fy, R * 0.75);
    g.addColorStop(0, 'rgba(20,16,40,0)');
    g.addColorStop(1, 'rgba(20,16,40,0.45)');
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, E.W, E.H);
    ctx.restore();
  },
};
