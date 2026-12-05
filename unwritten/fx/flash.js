// White (or coloured) flash that decays quadratically.
import { rgba, hex } from '../engine/runtime/draw.js';

export default {
  stage: 'screen',
  draw(ctx, u, f, E) {
    ctx.fillStyle = rgba(hex(f.color || '#ffffff'), (f.amount ?? 0.85) * Math.pow(1 - u, 2));
    ctx.fillRect(0, 0, E.W, E.H);
  },
};
