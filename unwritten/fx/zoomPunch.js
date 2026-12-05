// Zoom punch: fast push in (≈4 frames) then a damped spring back with overshoot.
export default {
  stage: 'camera',
  apply(view, u, f) {
    const amt = f.amount ?? 1;
    const a = 0.08;
    const k = u < a ? Math.sin((u / a) * Math.PI / 2) : Math.exp(-(u - a) * 6) * Math.cos((u - a) * 16);
    return { ...view, h: view.h * (1 - 0.16 * amt * k) };
  },
};
