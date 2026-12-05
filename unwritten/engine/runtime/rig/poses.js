// Pose library. Angles in degrees. Arms: sh = shoulder abduction (0 hanging, 90 horizontal out, 180 up),
// el = elbow bend (positive folds the forearm in front of the body), wr = wrist, hand = open|relaxed|fist|point|hold.
// R is the character's lead arm (screen-right when facing right). lean = upper-body lean (+ forward/right),
// head = { tilt (roll), nod (+ down) }, legs = { spread, knee }, bounce = idle energy multiplier.

const P = {
  idle: { L: { sh: 7, el: 12, hand: 'relaxed' }, R: { sh: 7, el: 12, hand: 'relaxed' }, legs: { spread: 4 } },
  stand: { L: { sh: 5, el: 6, hand: 'relaxed' }, R: { sh: 5, el: 6, hand: 'relaxed' }, legs: { spread: 3 }, bounce: 0.6 },
  talk: { L: { sh: 8, el: 14, hand: 'relaxed' }, R: { sh: 24, el: 78, wr: -10, hand: 'open' }, legs: { spread: 4 } },
  talk2: { L: { sh: 22, el: 70, wr: 10, hand: 'open' }, R: { sh: 9, el: 16, hand: 'relaxed' }, legs: { spread: 4 }, head: { tilt: -3 } },
  explain: { L: { sh: 22, el: 118, wr: -10, hand: 'open' }, R: { sh: 42, el: -55, wr: 10, hand: 'open' }, legs: { spread: 5 }, head: { tilt: -2 } },
  point: { L: { sh: 8, el: 14, hand: 'relaxed' }, R: { sh: 84, el: 4, wr: 0, hand: 'point' }, legs: { spread: 6 }, lean: 3 },
  crossed: { L: { sh: 16, el: 128, wr: 0, hand: 'fist' }, R: { sh: 16, el: 118, wr: 0, hand: 'fist' }, legs: { spread: 5 }, head: { tilt: 2 } },
  hips: { L: { sh: 42, el: 118, wr: 40, hand: 'fist' }, R: { sh: 42, el: 118, wr: 40, hand: 'fist' }, legs: { spread: 7 } },
  shock: { L: { sh: 38, el: 132, wr: -20, hand: 'open' }, R: { sh: 38, el: 132, wr: -20, hand: 'open' }, legs: { spread: 6 }, lean: -4, head: { nod: -4 } },
  fists: { L: { sh: 30, el: 138, hand: 'fist' }, R: { sh: 26, el: 128, hand: 'fist' }, legs: { spread: 10, knee: 8 }, lean: 4 },
  guard: { L: { sh: 34, el: 140, hand: 'fist' }, R: { sh: 52, el: 108, hand: 'fist' }, legs: { spread: 12, knee: 12 }, lean: 6 },
  punch: { L: { sh: 30, el: 138, hand: 'fist' }, R: { sh: 88, el: 0, hand: 'fist' }, legs: { spread: 13, knee: 10 }, lean: 9 },
  think: { L: { sh: 14, el: 112, wr: 0, hand: 'fist' }, R: { sh: 14, el: 152, wr: 20, hand: 'relaxed' }, legs: { spread: 3 }, head: { tilt: 5, nod: 2 } },
  chest: { L: { sh: 8, el: 14, hand: 'relaxed' }, R: { sh: 8, el: 140, wr: 12, hand: 'open' }, legs: { spread: 3 }, head: { nod: 3 } },
  write: { L: { sh: 12, el: 70, hand: 'open' }, R: { sh: 16, el: 92, wr: -30, hand: 'hold' }, legs: { spread: 3 }, head: { nod: 9 } },
  wave: { L: { sh: 8, el: 12, hand: 'relaxed' }, R: { sh: 148, el: 22, hand: 'open' }, legs: { spread: 4 } },
  sad: { L: { sh: 4, el: 8, hand: 'relaxed' }, R: { sh: 4, el: 8, hand: 'relaxed' }, legs: { spread: 2 }, head: { nod: 9, tilt: -3 }, bounce: 0.4 },
  bow: { L: { sh: 4, el: 30, hand: 'relaxed' }, R: { sh: 4, el: 120, hand: 'open' }, legs: { spread: 2 }, lean: 8, head: { nod: 12 } },
  shrug: { L: { sh: 30, el: 92, wr: 40, hand: 'open' }, R: { sh: 30, el: 92, wr: 40, hand: 'open' }, legs: { spread: 5 }, head: { tilt: 6 } },
  facepalm: { L: { sh: 8, el: 14, hand: 'relaxed' }, R: { sh: 18, el: 158, wr: 10, hand: 'open' }, legs: { spread: 4 }, head: { nod: 8 } },
  reach: { L: { sh: 10, el: 16, hand: 'relaxed' }, R: { sh: 70, el: 18, hand: 'open' }, legs: { spread: 7 }, lean: 6 },
};

const ALIAS = { arms_crossed: 'crossed', cross: 'crossed', hands_on_hips: 'hips', fight: 'fists', stance: 'guard',
  write_air: 'write', thinking: 'think', hand_chest: 'chest', gesture: 'talk', present: 'explain' };

export function pose(name) {
  const k = ALIAS[name] || name;
  const p = P[k] || P.idle;
  return {
    name: k,
    L: { sh: 7, el: 12, wr: 0, hand: 'relaxed', ...p.L },
    R: { sh: 7, el: 12, wr: 0, hand: 'relaxed', ...p.R },
    legs: { spread: 4, knee: 0, ...(p.legs || {}) },
    lean: p.lean || 0,
    head: { tilt: 0, nod: 0, ...(p.head || {}) },
    bounce: p.bounce ?? 1,
  };
}

export const POSES = Object.keys(P);

// blend two resolved poses (hand shape switches at the midpoint)
export function blendPose(a, b, t) {
  const L = (x, y) => x + (y - x) * t;
  const arm = (u, v) => ({ sh: L(u.sh, v.sh), el: L(u.el, v.el), wr: L(u.wr, v.wr), hand: t < 0.5 ? u.hand : v.hand });
  return {
    name: t < 0.5 ? a.name : b.name,
    L: arm(a.L, b.L), R: arm(a.R, b.R),
    legs: { spread: L(a.legs.spread, b.legs.spread), knee: L(a.legs.knee, b.legs.knee) },
    lean: L(a.lean, b.lean),
    head: { tilt: L(a.head.tilt, b.head.tilt), nod: L(a.head.nod, b.head.nod) },
    bounce: L(a.bounce, b.bounce),
  };
}
