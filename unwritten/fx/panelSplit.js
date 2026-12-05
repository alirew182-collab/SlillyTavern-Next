// Manhwa-panel transition between two shots. The outgoing shot is squeezed into one panel while the
// incoming shot slides in as a second panel behind a slanted white gutter; then the new panel takes the frame.
// 16:9: the new shot enters from the right. 9:16: it enters from the TOP (vertical comic layout), so the
// bottom panel holding the old shot is the one under the subtitle band, never the new speaker's face.
// Each panel re-centres its own subject (the speaker's face) so no face is cut by the gutter.
const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

export default {
  stage: 'transition',
  composite(ctx, A, B, u, E, focusA = null, focusB = null) {
    const { W, H } = E;
    const tall = H > W;
    const L = tall ? H : W;
    // share of the axis the NEW panel occupies: slides in (0-.4), holds (.4-.65), takes the frame (.65-1)
    let q;
    if (u < 0.4) q = -0.08 + 0.58 * ease(u / 0.4);
    else if (u < 0.65) q = 0.5 + 0.03 * ((u - 0.4) / 0.25);
    else q = 0.53 + 0.6 * ease((u - 0.65) / 0.35);
    q = clamp(q, -0.1, 1.15);
    const slant = 0.12 * L;
    // edge position along the axis, measured from the side B comes from
    const p = q * L;                               // B occupies [0, p] from its side
    const e = tall ? p : W - p;                    // 9:16: B = top [0, e]; 16:9: B = right [e, W]
    const edge = tall ? [[0, e + slant / 2], [W, e - slant / 2]] : [[e + slant / 2, 0], [e - slant / 2, H]];
    const regionB = new Path2D();
    if (tall) { regionB.moveTo(0, -10); regionB.lineTo(W, -10); regionB.lineTo(...edge[1]); regionB.lineTo(...edge[0]); }
    else { regionB.moveTo(...edge[0]); regionB.lineTo(W + 10, 0); regionB.lineTo(W + 10, H); regionB.lineTo(...edge[1]); }
    regionB.closePath();
    const ax = tall ? 1 : 0;
    const fA = focusA ? focusA[ax] : L / 2, fB = focusB ? focusB[ax] : L / 2;
    const ec = clamp(e, 0, L);
    const slide = (1 - Math.min(1, u / 0.4)) * 0.12 * L;
    let sA, sB;
    if (tall) {
      // A covers [ec, L] -> shift in [0, ec]; B covers [0, ec] -> shift in [ec - L, 0]
      sA = clamp((ec + L) / 2 - fA, 0, ec);
      sB = clamp(clamp(ec * 0.5 - fB, ec - L, 0) - slide, ec - L, 0);
    } else {
      // A covers [0, ec] -> shift in [ec - L, 0]; B covers [ec, L] -> shift in [0, ec]
      sA = clamp(ec / 2 - fA, ec - L, 0);
      sB = clamp(clamp((ec + L) / 2 - fB, 0, ec) + slide, 0, ec);
    }
    ctx.fillStyle = '#f6f3ee';
    ctx.fillRect(0, 0, W, H);
    ctx.drawImage(A, tall ? 0 : sA, tall ? sA : 0);
    ctx.save();
    ctx.clip(regionB);
    ctx.drawImage(B, tall ? 0 : sB, tall ? sB : 0);
    ctx.restore();
    // gutter: white band with ink borders on both sides
    const gw = 0.032 * Math.min(W, H);
    ctx.save();
    ctx.lineCap = 'butt';
    ctx.strokeStyle = '#141020';
    ctx.lineWidth = gw + 10 * E.px;
    ctx.beginPath(); ctx.moveTo(...edge[0]); ctx.lineTo(...edge[1]); ctx.stroke();
    ctx.strokeStyle = '#f6f3ee';
    ctx.lineWidth = gw;
    ctx.beginPath(); ctx.moveTo(...edge[0]); ctx.lineTo(...edge[1]); ctx.stroke();
    // page margin around the panels while split
    if (u < 0.75) {
      ctx.strokeStyle = '#f6f3ee';
      ctx.lineWidth = 26 * E.px * Math.min(1, u * 5) * (u > 0.65 ? 1 - (u - 0.65) / 0.1 : 1);
      ctx.strokeRect(0, 0, W, H);
    }
    ctx.restore();
  },
};
