// One rig for the whole series. A character module only supplies a design (colours, face type, hairstyle,
// outfit, build); this file resolves it and draws the full figure in layer order with per-layer pivots.
import { hex, mix, mul, lineOf, shadow2, lighten, deg, clamp } from '../draw.js';
import { FACES, drawFace, neckShadow } from './face.js';
import { drawHairBack, drawHairFront, drawBeard } from './hair.js';
import { dims, armJoints, drawUpperArm, drawForeArm, drawLeg, drawTorso, drawNeck, drawCollar, drawLowerGarment,
  drawCoatTails } from './body.js';
import { emotion } from './emotions.js';
import { pose as poseOf } from './poses.js';
import { noise1 } from '../rand.js';

const BUILD_M = { tl: 0.92, ll: 1.0, sw: 0.96, ww: 0.86, hip: 0.9, al: 1.0, aw: 1.0, mus: 0.06, sc: 1.0, stoop: 0, bust: 0, head: 1.1 };
const BUILD_F = { tl: 0.9, ll: 1.06, sw: 0.8, ww: 0.64, hip: 1.12, al: 0.95, aw: 0.82, mus: 0, sc: 0.97, stoop: 0, bust: 1, head: 1.1,
  handSize: 0.88, neckW: 0.85, thigh: 0.86, calf: 0.84 };

export function resolve(def) {
  if (def._resolved) return def._resolved;
  const female = def.sex === 'f';
  const D = {
    ...def,
    female,
    age: def.age || 20,
    skin: hex(def.skin || '#f4d6c2'),
    rim: hex(def.rim || '#bfe8ff'),
    hair: { ...def.hair, color: hex(def.hair.color), hi: hex(def.hair.hi || lighten(hex(def.hair.color), 0.4)),
      streak: def.hair.streak ? hex(def.hair.streak) : null },
    eyes: { size: 1, ...def.eyes, color: hex(def.eyes.color) },
    build: { ...(female ? BUILD_F : BUILD_M), ...(def.build || {}) },
  };
  const ft = def.face || (D.age >= 55 ? (female ? 'old_f' : 'old_m') : D.age <= 13 ? 'child' : female ? 'f' : 'm');
  D.F = { ...FACES[ft], ...(def.faceTweak || {}) };
  D.eyes.style = D.eyes.style || (ft.startsWith('old') ? 'old' : ft === 'child' ? 'child' : female ? 'f' : 'm');
  D.skinLine = mix(lineOf(D.skin), [120, 40, 40], 0.18);
  D.eyeWhite = [252, 252, 255];
  D.lashColor = mix(mul(D.hair.color, 0.35), [24, 14, 30], 0.7);
  D.browColor = D.hair.color[0] + D.hair.color[1] + D.hair.color[2] > 560 ? mul(D.hair.color, 0.72) : mix(D.hair.color, [20, 14, 26], 0.35);
  const o = def.outfit;
  D.outfit = {
    lower: 'trousers', shoes: [40, 30, 34], cuff: null, ...o,
    main: hex(o.main), second: hex(o.second || '#ecebf2'), accent: hex(o.accent || o.main),
  };
  for (const k of ['pants', 'sleeve', 'cuff', 'inner', 'vest', 'vestUnder', 'trim', 'sash', 'apron', 'skirt', 'tieColor', 'lapel',
    'epaulettes', 'collarColor', 'shoes', 'belt', 'button', 'stock']) {
    if (D.outfit[k] && !Array.isArray(D.outfit[k])) D.outfit[k] = hex(D.outfit[k]);
  }
  D.outfit.pants = D.outfit.pants || mul(D.outfit.main, 0.9);
  D.outfit.sleeve = D.outfit.sleeve || D.outfit.main;
  if (def.beard) D.beard = { ...def.beard, color: def.beard.color ? hex(def.beard.color) : D.hair.color };
  def._resolved = D;
  return D;
}

/**
 * Draw a character with feet at (0,0). st:
 *  pose (name or resolved), emotion (name), turn 0..1 (3/4 view), blink 0..1, mouth (closed|A|I|U|E|O),
 *  look [x,y], time (s, already on twos), breath phase, hairLag, headTurn override.
 */
export function drawCharacter(ctx, def, st) {
  const D = resolve(def);
  const K = dims(D);
  const P = typeof st.pose === 'string' || !st.pose ? poseOf(st.pose || 'idle') : st.pose;
  const emo = typeof st.emotion === 'object' ? st.emotion : emotion(st.emotion || 'neutral');
  const time = st.time || 0;
  const t = clamp(st.turn || 0, 0, 1);
  const breath = Math.sin((time / 3.4) * Math.PI * 2 + (D.name.length % 5));
  const energy = P.bounce * (st.energy ?? 1);
  const sway = noise1(`sway${D.name}`, time * 0.35) * 1.2 * energy;

  ctx.save();
  ctx.scale(D.build.sc, D.build.sc);
  const open = st.blink >= 0.85 ? 0 : st.blink > 0.25 ? 0.42 : (emo.eye ?? 1);
  const fst = { turn: t, emo, open: st.eyes === 'closed' ? 0 : st.eyes === 'half' ? Math.min(open, 0.45) : open,
    mouth: st.mouth && st.mouth !== 'closed' ? st.mouth : (emo.mouth.base !== 'closed' && !st.talking ? emo.mouth.base : 'closed'),
    look: st.look || emo.look || [0, 0], blush: emo.blush || 0, sweat: emo.sweat || 0, gloom: emo.gloom || 0,
    time, hairLag: st.hairLag || 0 };

  // ---- upper-body transform (lean + breathing + stoop) around the hips
  const hipC = [0, K.hipY];
  const lean = deg(P.lean + sway * 0.5);
  const headPos = [0, K.headY - breath * 1.6 + D.build.stoop * 3];
  const ht = deg(P.head.tilt + sway * 0.8 + (st.headTilt || 0));
  const nod = P.head.nod + (st.nod || 0) + D.build.stoop * 1.2;

  const upper = (fn) => {
    ctx.save();
    ctx.translate(hipC[0], hipC[1]);
    ctx.rotate(lean);
    ctx.translate(-hipC[0], -hipC[1]);
    fn();
    ctx.restore();
  };
  const head = (fn) => upper(() => {
    ctx.save();
    ctx.translate(headPos[0] + 7 * t + nod * 0.15, headPos[1] + nod * 0.9);
    ctx.rotate(ht);
    ctx.scale(D.build.head, D.build.head * (1 - nod * 0.004));
    fn();
    ctx.restore();
  });

  const arms = [-1, 1].map((s) => ({ s, a: s > 0 ? P.R : P.L, J: armJoints(K, s, s > 0 ? P.R : P.L) }));
  const foreUp = (A) => Math.cos(A.J.tf) < -0.25 || A.a.el > 135;

  // 1. back hair (behind everything)
  head(() => drawHairBack(ctx, D, fst));
  // 2. coat tails, legs, lower garments
  drawCoatTails(ctx, D, K, t);
  const long = D.outfit.type === 'robe' || D.outfit.type === 'dress';
  for (const s of [-1, 1]) {
    drawLeg(ctx, D, K, s, P.legs, long ? { pants: D.outfit.main } : D.outfit.lower === 'skirt' ? { stock: D.outfit.stock || D.skin } : {});
  }
  drawLowerGarment(ctx, D, K, t);
  // 3. upper arms behind the torso edge; far arm entirely behind in 3/4
  upper(() => {
    for (const A of arms) {
      ctx.save();
      ctx.translate(0, -breath * 1.5);
      drawUpperArm(ctx, D, K, A.J);
      if (t > 0.4 && A.s > 0 && !foreUp(A)) drawForeArm(ctx, D, K, A.J, A.s, A.a);
      ctx.restore();
    }
    // 4. neck + torso + collar
    const neck = drawNeck(ctx, D, K, t);
    head(() => {});
    drawTorso(ctx, D, K, t, breath);
    drawCollar(ctx, D, K, t);
    ctx.save();
    ctx.translate(0, -breath * 1.5);
    for (const A of arms) if (!foreUp(A) && !(t > 0.4 && A.s > 0)) drawForeArm(ctx, D, K, A.J, A.s, A.a);
    ctx.restore();
    void neck;
  });
  // 5. head (face, beard, front hair)
  let headPath = null;
  head(() => {
    headPath = drawFace(ctx, D, fst);
    drawBeard(ctx, D, fst);
    drawHairFront(ctx, D, fst, headPath);
  });
  // 6. raised forearms/hands in front of the face
  upper(() => {
    ctx.save();
    ctx.translate(0, -breath * 1.5);
    for (const A of arms) if (foreUp(A)) drawForeArm(ctx, D, K, A.J, A.s, A.a);
    ctx.restore();
  });
  ctx.restore();
  return { K, D };
}

// anchor points in figure space (for camera framing / props): head centre, eye line, chest, feet
export function anchors(def) {
  const D = resolve(def);
  const K = dims(D);
  const s = D.build.sc;
  return { eye: K.headY * s, crown: (K.headY - 110) * s, chin: (K.headY + 70) * s, chest: (K.shY + 80) * s, hip: K.hipY * s, feet: 0,
    height: -(K.headY - 110) * s, width: K.SW * 2.4 * s };
}

export { neckShadow, shadow2 };
