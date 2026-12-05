// Impact frame: 2-4 frames of high-contrast monochrome, alternating positive/negative (classic anime hit).
const tmp = { c: null };

export default {
  stage: 'post',
  draw(ctx, u, f, E) {
    const c = tmp.c || (tmp.c = document.createElement('canvas'));
    if (c.width !== E.W || c.height !== E.H) { c.width = E.W; c.height = E.H; }
    const x = c.getContext('2d');
    x.filter = 'none';
    x.drawImage(ctx.canvas, 0, 0);
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.filter = 'grayscale(1) contrast(5) brightness(1.15)';
    ctx.drawImage(c, 0, 0);
    ctx.filter = 'none';
    if (Math.floor(E.n) % 2 === 1) {          // negative on odd frames
      ctx.globalCompositeOperation = 'difference';
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, E.W, E.H);
    }
    // red-violet tint keeps it from looking like a glitch
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = f.tint || '#ffd9e6';
    ctx.fillRect(0, 0, E.W, E.H);
    ctx.restore();
  },
};
