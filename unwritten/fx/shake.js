// Camera shake: decaying deterministic noise on the view (smooth, every frame). amount 1 = strong hit.
import { noise1 } from '../engine/runtime/rand.js';

export default {
  stage: 'camera',
  apply(view, u, f, E) {
    const a = (f.amount ?? 1) * Math.pow(1 - u, 2);
    const k = `shake${f.at}`;
    return { ...view, cx: view.cx + noise1(`${k}x`, E.t * 38) * view.h * 0.018 * a,
      cy: view.cy + noise1(`${k}y`, E.t * 41) * view.h * 0.014 * a, rot: (view.rot || 0) + noise1(`${k}r`, E.t * 30) * 0.012 * a };
  },
};
