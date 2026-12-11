import React from 'react';
import {Person, PersonPose, IDLE, Look, BUILD_SCALE} from '../chars/Person';
import {Eel, EEL_IDLE, EelPose, eelHand} from '../chars/Eel';
import {LOOKS} from '../chars/cast';
import {clamp, lerp, rad, wind} from '../lib/anim';
import {P} from '../lib/palette';

/**
 * Pose library for Ep6: named key poses for dialogue acts and fight moves.
 * A move is (anticipation → strike → follow-through); poseAt() blends the keys with the move phase u.
 */
export type Extra = {grip: number; rot: number; dy: number; prop?: string; weaponOut?: boolean};
export type FullPose = PersonPose & Extra;

const base = (p: Partial<FullPose>): FullPose => ({...IDLE, grip: 0, rot: 0, dy: 0, ...p});

const GUARD = base({lean: 6, crouch: 0.35, stance: 0.85, look: 0.6, armN: [58, 56], armF: [18, 70], handN: 'fist', handF: 'fist', brow: -0.55, narrow: 0.2, grip: -95});

// key poses per fight move: [anticipation, strike, follow]
const K: Record<string, Partial<FullPose>[]> = {
  guard: [{}, {}, {}],
  step: [{}, {}, {}],
  dash: [{lean: 22, crouch: 0.55, armN: [20, 40], armF: [-30, 30], grip: -40}, {lean: 26, crouch: 0.5, armN: [10, 30], grip: -30}, {lean: 14}],
  swing: [{lean: -10, armN: [150, 34], crouch: 0.42, grip: -100}, {lean: 20, armN: [86, -8], grip: -88}, {lean: 14, armN: [22, -20], grip: -80}],
  swing2: [{lean: -4, armN: [-24, 12], crouch: 0.5, grip: -70}, {lean: 16, armN: [118, 4], grip: -96}, {lean: 8, armN: [160, 22], grip: -100}],
  thrust: [{lean: -8, armN: [36, 104], crouch: 0.45, grip: -10}, {lean: 24, armN: [90, 0], grip: 0}, {lean: 18, armN: [84, 6], grip: 0}],
  sweep: [{lean: 6, crouch: 0.85, armN: [-34, 24], grip: -40}, {lean: 28, crouch: 0.8, armN: [70, -30], grip: -60}, {lean: 22, crouch: 0.7, armN: [110, -20], grip: -70}],
  palm: [{lean: -6, armN: [18, 124], handN: 'palm', armF: [40, 60]}, {lean: 22, armN: [90, 0], handN: 'palm', eyeGlow: 0.8}, {lean: 18, armN: [88, 4], handN: 'palm'}],
  block: [{lean: -6, crouch: 0.45, armN: [104, 58], armF: [80, 60], brow: -0.85, grip: -170}, {lean: -12, crouch: 0.5, armN: [104, 58], grip: -170, narrow: 0.5}, {lean: -4, armN: [80, 60], grip: -140}],
  parry: [{lean: -2, armN: [72, 84], grip: -150}, {lean: -8, armN: [92, 64], grip: -160}, {lean: 0, armN: [60, 60], grip: -110}],
  dodge: [{lean: -18, crouch: 0.45, armN: [20, 40], armF: [-30, 30], look: 0.8}, {lean: -26, crouch: 0.6, armN: [10, 30], narrow: 0.3}, {lean: -8, crouch: 0.4}],
  hit: [{lean: -22, headTilt: -14, armN: [-10, 30], armF: [-40, 20], brow: 0.8, narrow: 0.6, mouth: 0.45}, {lean: -26, headTilt: -16, armN: [-20, 20], mouth: 0.5}, {lean: -10, headTilt: -6, mouth: 0.2}],
  fall: [{lean: -24, headTilt: -16, armN: [-20, 30], armF: [-50, 20], brow: 0.8, mouth: 0.5}, {lean: -10, armN: [120, 10], armF: [100, 20], blink: 1}, {lean: 0, armN: [120, 10], blink: 1}],
  slide: [{lean: 0, armN: [150, 10], armF: [140, 10], blink: 1, mouth: 0.6}, {lean: 0, armN: [150, 10], mouth: 0.6}, {lean: 0, armN: [150, 10], mouth: 0.6}],
  rise: [{crouch: 0.9, lean: 20, armN: [-20, 40], brow: -0.4}, {crouch: 0.6, lean: 10}, {crouch: 0.35}],
  stagger: [{lean: -14, headTilt: -10, brow: 0.6, narrow: 0.4}, {lean: -10}, {lean: -2}],
  jump: [{crouch: 0.7, lean: 10, armN: [-20, 30], armF: [-30, 30]}, {crouch: 0.6, lean: 12, armN: [110, 50], armF: [90, 40], grip: -120}, {crouch: 0.55, lean: 8}],
  cast: [{crouch: 0.4, stance: 1, armN: [64, 84], armF: [64, 84], handN: 'palm', handF: 'palm', eyeGlow: 1, brow: -1, lean: -4, grip: -120}, {crouch: 0.45, armN: [70, 90], armF: [70, 90], eyeGlow: 1}, {crouch: 0.45, armN: [70, 90], armF: [70, 90], eyeGlow: 1}],
  release: [{lean: 22, armN: [92, 0], armF: [82, 0], handN: 'palm', handF: 'palm', eyeGlow: 1, grip: -20}, {lean: 22, armN: [92, 0], eyeGlow: 1}, {lean: 10, armN: [70, 20]}],
  snuff: [{lean: 4, armN: [70, 62], handN: 'pinch', narrow: 0.6, eyeGlow: 0.9, brow: -0.9}, {lean: 16, armN: [92, 4], handN: 'pinch', eyeGlow: 1, narrow: 0.7}, {lean: 12, armN: [88, 8], handN: 'pinch', eyeGlow: 0.6}],
  kindle: [{armN: [150, 10], armF: [150, 10], handN: 'palm', handF: 'palm', headTilt: -10, eyeGlow: 1, crouch: 0.3, grip: -170}, {armN: [160, 6], armF: [160, 6], eyeGlow: 1}, {armN: [80, 60], armF: [80, 60], eyeGlow: 1}],
  clash: [{lean: 22, crouch: 0.5, armN: [86, 12], brow: -1, mouth: 0.4, narrow: 0.5, grip: -90}, {lean: 26, crouch: 0.55, armN: [86, 10], mouth: 0.5}, {lean: 26, armN: [86, 10]}],
  throw: [{lean: -12, armN: [160, 60], handN: 'pinch'}, {lean: 18, armN: [70, -10], handN: 'palm'}, {lean: 10, armN: [50, 0], handN: 'palm'}],
  reach: [{armN: [168, 0], armF: [120, 20], handN: 'pinch', headTilt: -14, eyeGlow: 1, crouch: 0.3}, {armN: [170, 0], handN: 'pinch', eyeGlow: 1}, {armN: [170, 0], handN: 'pinch', eyeGlow: 1}],
  caught: [{armN: [30, 20], blink: 1}, {armN: [30, 20], blink: 1}, {armN: [30, 20], blink: 0.5}],
  lash: [{lean: -6, armN: [150, 30], crouch: 0.4}, {lean: 18, armN: [80, -6]}, {lean: 12, armN: [40, -10]}],
};

const NUM: (keyof FullPose)[] = ['lean', 'crouch', 'headTilt', 'look', 'blink', 'mouth', 'brow', 'eyeGlow', 'narrow', 'stance', 'grip', 'rot', 'dy'];

export const mix = (a: FullPose, b: FullPose, k: number): FullPose => {
  const o: FullPose = {...(k < 0.5 ? a : b)};
  for (const n of NUM) (o as unknown as Record<string, number>)[n] = lerp((a[n] as number) ?? 0, (b[n] as number) ?? 0, k);
  o.armN = [lerp(a.armN[0], b.armN[0], k), lerp(a.armN[1], b.armN[1], k)];
  o.armF = [lerp(a.armF[0], b.armF[0], k), lerp(a.armF[1], b.armF[1], k)];
  return o;
};

/** Pose of a fight move at phase u (0..1). Anticipation is held longer, the strike snaps (2 drawings), follow eases out. */
export const movePose = (kind: string, u: number, from?: FullPose): FullPose => {
  const keys = (K[kind] ?? K.guard).map((k) => ({...GUARD, ...k}) as FullPose);
  let p: FullPose;
  if (u < 0.45) p = mix(from ?? GUARD, keys[0], clamp(u / 0.2, 0, 1));
  else if (u < 0.6) p = mix(keys[0], keys[1], clamp((u - 0.45) / 0.06, 0, 1));
  else p = mix(keys[1], keys[2], clamp((u - 0.6) / 0.4, 0, 1));
  // lying down: falls / slides rotate the whole body around the feet
  if (kind === 'fall') {
    const k = clamp((u - 0.35) / 0.3, 0, 1);
    p.rot = -86 * k;
    p.dy = 0;
  } else if (kind === 'slide') p.rot = -86;
  else if (kind === 'rise') p.rot = -86 * clamp(1 - u / 0.4, 0, 1);
  return p;
};
export const GUARD_POSE = GUARD;

/** Dialogue acts (held until the next act of that actor). */
export const ACT: Record<string, Partial<FullPose>> = {
  idle: {},
  cheer: {armN: [160, 10], armF: [150, 20], handN: 'fist', handF: 'fist', mouth: 0.5, headTilt: -6, brow: 0.4},
  point: {armN: [96, -4], handN: 'relaxed', lean: 6},
  hands_hips: {armN: [-26, -96], armF: [-26, -96], handN: 'fist', handF: 'fist', lean: -3},
  tea: {armN: [52, 78], handN: 'pinch', prop: 'tea', lean: 4},
  bow: {lean: 26, headTilt: 14, armN: [40, 90], armF: [40, 90]},
  sit: {crouch: 0.95, dy: 70, armN: [30, 50], armF: [30, 50]},
  sleep: {rot: -88, dy: 0, blink: 1, armN: [100, 30], armF: [120, 30]},
  sleep_bed: {rot: -88, dy: -150, blink: 1, armN: [100, 30], armF: [120, 30]},
  kneel: {crouch: 1, dy: 60, lean: 16, headTilt: 10},
  palm: {crouch: 1, dy: 60, lean: 10, armN: [96, 20], handN: 'palm'},
  dissolve: {crouch: 1, dy: 60},
  lean: {lean: 16, headTilt: 8},
  place_broom: {armN: [74, 10], lean: 10, grip: -90},
  ledger: {armN: [40, 64], armF: [36, 70], handN: 'pinch', lean: 6, prop: 'ledger'},
  stamp: {armN: [64, 44], handN: 'fist', lean: 8, prop: 'ledger'},
  beads: {armF: [38, 72], handF: 'fist', prop: 'beads'},
  arms_wide: {armN: [110, 8], armF: [104, 8], handN: 'palm', handF: 'palm', headTilt: -6},
  laugh: {headTilt: -12, mouth: 0.7, lean: -6, brow: 0.5, narrow: 0.6},
  boat: {armN: [48, 80], armF: [44, 84], handN: 'palm', handF: 'palm', prop: 'boat', headTilt: 8},
  boat_head: {headTilt: -4, mouth: 0.6, brow: 0.5, prop: 'boat_head', narrow: 0.5},
  give_bun: {armN: [84, 8], handN: 'palm', prop: 'bun', lean: 8},
  smile: {brow: 0.35, narrow: 0.25},
  read: {armN: [56, 74], armF: [54, 74], handN: 'pinch', handF: 'pinch', headTilt: 10, prop: 'scroll'},
  gloves: {armN: [40, 96], armF: [44, 90], handN: 'fist', headTilt: 8, brow: 0.6},
  take_boat: {armN: [60, 60], handN: 'palm', prop: 'boat'},
  palm_glow: {armN: [70, 64], handN: 'palm', prop: 'glow', headTilt: 10, brow: 0.7},
  ruffle: {armN: [132, -26], handN: 'palm', lean: 10},
  hug: {armN: [84, 44], armF: [84, 44], lean: 14, headTilt: 10, blink: 1},
  toss_broom: {armN: [60, -10], handN: 'palm', lean: 10},
  sheathe: {armN: [-10, 30], handN: 'fist', grip: 0},
  hold_child: {crouch: 0.3, armN: [70, 64], armF: [66, 70], lean: 8},
  float: {armN: [16, 14], armF: [10, 12], blink: 1, dy: -60},
  wall: {crouch: 0.95, dy: -220, armN: [30, 40], armF: [20, 50]},
  desk: {},
  turn: {},
  walk: {},
  run: {lean: 20, armN: [60, 80], armF: [-40, 80]},
  cast: {crouch: 0.4, armN: [64, 84], armF: [64, 84], handN: 'palm', handF: 'palm', eyeGlow: 1, brow: -1},
  proud: {armN: [-26, -96], armF: [-26, -96], handN: 'fist', handF: 'fist', headTilt: -8, brow: 0.2},
};

const BROOM_LEN = 520;

/** Weapons in the near hand. Drawn along +x (grip at 0,0). */
export const Weapon: React.FC<{kind: string; glow?: string}> = ({kind, glow}) => {
  if (kind === 'broom')
    return (
      <g>
        <rect x={-60} y={-7} width={420} height={14} rx={6} fill="#8a6234" stroke={P.line} strokeWidth={3} />
        <rect x={-60} y={-3} width={420} height={4} fill="#b88a50" opacity={0.7} />
        <path d="M352,-12 L372,-12 L372,12 L352,12 Z" fill="#5a3a20" stroke={P.line} strokeWidth={2.5} />
        <path d={`M370,-14 L${BROOM_LEN},-46 L${BROOM_LEN + 14},0 L${BROOM_LEN},46 L370,14 Z`} fill="#d8b860" stroke={P.line} strokeWidth={3} />
        {[-30, -15, 0, 15, 30].map((k) => (
          <path key={k} d={`M378,${k * 0.3} L${BROOM_LEN + 4},${k * 1.4}`} stroke="#a8863a" strokeWidth={2} />
        ))}
        {glow && <path d={`M370,-14 L${BROOM_LEN},-46 L${BROOM_LEN + 14},0 L${BROOM_LEN},46 L370,14 Z`} fill={glow} opacity={0.35} />}
      </g>
    );
  if (kind === 'sword')
    return (
      <g>
        <rect x={-46} y={-8} width={56} height={16} rx={4} fill="#3a2410" stroke={P.line} strokeWidth={2.5} />
        <rect x={8} y={-20} width={12} height={40} rx={3} fill="#e0b24a" stroke={P.line} strokeWidth={2.5} />
        <path d="M20,-9 L400,-4 L440,0 L400,4 L20,9 Z" fill="#eef2f8" stroke={P.line} strokeWidth={2.5} />
        <path d="M20,0 L420,0" stroke="#9aa6b8" strokeWidth={2} />
        {glow && <path d="M20,-14 L410,-6 L450,0 L410,6 L20,14 Z" fill={glow} opacity={0.4} />}
      </g>
    );
  if (kind === 'spear')
    return (
      <g>
        <rect x={-260} y={-7} width={680} height={14} rx={6} fill="#2a3a5a" stroke={P.line} strokeWidth={3} />
        <path d="M410,-6 L430,-20 L438,0 L430,20 L410,6 Z" fill="#dfe8f4" stroke={P.line} strokeWidth={2} />
        <path d="M430,-12 L540,0 L430,12 Z" fill="#eef2f8" stroke={P.line} strokeWidth={2.5} />
        <path d="M404,0 C390,30 380,50 360,70 M404,0 C396,26 392,46 380,74" stroke="#4fb6ff" strokeWidth={6} fill="none" />
        {glow && <path d="M430,-18 L560,0 L430,18 Z" fill={glow} opacity={0.5} />}
      </g>
    );
  if (kind === 'abacus')
    // Qian Bao's iron abacus: a short grip, then a heavy gold-rimmed frame with beads that rattle when he swings it
    return (
      <g>
        <rect x={-40} y={-8} width={150} height={16} rx={6} fill="#3a2410" stroke={P.line} strokeWidth={2.5} />
        <rect x={100} y={-62} width={230} height={124} rx={6} fill="#2a1a0e" stroke="#e0b24a" strokeWidth={8} />
        <rect x={100} y={-20} width={230} height={8} fill="#e0b24a" />
        {[0, 1, 2, 3, 4].map((c) => (
          <g key={c}>
            <line x1={128 + c * 44} y1={-56} x2={128 + c * 44} y2={56} stroke="#8a6a3a" strokeWidth={3} />
            <ellipse cx={128 + c * 44} cy={-38} rx={16} ry={9} fill="#ffd860" stroke={P.line} strokeWidth={2} />
            <ellipse cx={128 + c * 44} cy={10} rx={16} ry={9} fill="#c8932c" stroke={P.line} strokeWidth={2} />
            <ellipse cx={128 + c * 44} cy={30} rx={16} ry={9} fill="#c8932c" stroke={P.line} strokeWidth={2} />
          </g>
        ))}
        {glow && <rect x={92} y={-70} width={246} height={140} rx={10} fill={glow} opacity={0.35} />}
      </g>
    );
  if (kind === 'oar')
    // Wu Shen's ferry oar: a long shaft and a broad, iron-shod blade that sheds black water
    return (
      <g>
        <rect x={-200} y={-8} width={560} height={16} rx={7} fill="#5a3a1e" stroke={P.line} strokeWidth={3} />
        <path d="M350,-10 C400,-46 520,-52 600,-30 L606,30 C520,52 400,46 350,10 Z" fill="#6a4a2a" stroke={P.line} strokeWidth={3} />
        <path d="M600,-30 L606,30" stroke="#9aa6b8" strokeWidth={8} />
        <path d="M380,0 L590,0" stroke="#3a2410" strokeWidth={3} />
        {glow && <path d="M350,-16 C400,-58 530,-64 616,-36 L622,36 C530,64 400,58 350,16 Z" fill={glow} opacity={0.4} />}
      </g>
    );
  return null;
};

/** Forearm direction (unit) in character coords, matching Person's FK, rotated by lean. */
const armDir = (pose: PersonPose) => {
  const [a1, a2] = pose.armN;
  const a = rad(-a1 - a2);
  const d = {x: -Math.sin(a), y: Math.cos(a)};
  const l = rad(pose.lean);
  return {x: d.x * Math.cos(l) - d.y * Math.sin(l), y: d.x * Math.sin(l) + d.y * Math.cos(l)};
};

const Prop: React.FC<{kind?: string; hand: {x: number; y: number}; head: {x: number; y: number}; t: number}> = ({kind, hand, head, t}) => {
  if (!kind) return null;
  if (kind === 'tea')
    return (
      <g transform={`translate(${hand.x + 8},${hand.y + 6})`}>
        <path d="M-26,-30 Q-30,10 0,14 Q30,10 26,-30 Z" fill="#e8eef0" stroke={P.line} strokeWidth={3} />
        <path d="M26,-20 Q48,-18 52,-40" stroke="#e8eef0" strokeWidth={8} fill="none" />
        <path d="M-6,-40 Q-14,-70 -4,-96 M6,-44 Q14,-74 4,-100" stroke="#ffffff" strokeWidth={3} fill="none" opacity={0.35 + 0.2 * Math.sin(t * 3)} />
      </g>
    );
  if (kind === 'boat' || kind === 'boat_head') {
    const p = kind === 'boat' ? {x: hand.x, y: hand.y - 4} : {x: head.x + 4, y: head.y - 120};
    return (
      <g transform={`translate(${p.x},${p.y}) scale(${kind === 'boat' ? 0.9 : 1.3})`}>
        <path d="M-40,0 L40,0 L26,18 L-26,18 Z" fill="#f4efe2" stroke={P.line} strokeWidth={2.5} />
        <path d="M-12,0 L4,-40 L20,0 Z" fill="#fbf8ee" stroke={P.line} strokeWidth={2.5} />
      </g>
    );
  }
  if (kind === 'bun')
    return <ellipse cx={hand.x + 10} cy={hand.y - 10} rx={26} ry={20} fill="#f6ecd8" stroke={P.line} strokeWidth={3} />;
  if (kind === 'scroll')
    return (
      <g transform={`translate(${hand.x + 20},${hand.y - 50})`}>
        <rect x={-10} y={-60} width={90} height={140} fill="#f3e2b8" stroke={P.line} strokeWidth={3} />
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <path key={i} d={`M${6 + i * 12},-44 L${6 + i * 12},${60 - (i % 3) * 20}`} stroke="#3a1f0f" strokeWidth={3} />
        ))}
        <rect x={-16} y={-66} width={102} height={10} rx={5} fill="#8a2a24" />
        <rect x={-16} y={74} width={102} height={10} rx={5} fill="#8a2a24" />
      </g>
    );
  if (kind === 'beads')
    return (
      <g>
        {Array.from({length: 9}, (_, i) => {
          const a = (i / 9) * Math.PI * 1.6 + t * 0.6;
          return <circle key={i} cx={hand.x + Math.cos(a) * 22} cy={hand.y + 26 + Math.sin(a) * 30} r={7} fill="#0b0d16" stroke="#8fa0c0" strokeWidth={1.5} />;
        })}
        <circle cx={hand.x} cy={hand.y + 62 + ((t * 40) % 40)} r={3} fill="#cfd8ea" opacity={0.7} />
      </g>
    );
  if (kind === 'ledger')
    return (
      <g transform={`translate(${hand.x - 30},${hand.y + 6})`}>
        <path d="M-60,0 L60,0 L70,24 L-50,24 Z" fill="#f3ead2" stroke={P.line} strokeWidth={2.5} />
        <path d="M0,0 L5,24" stroke={P.line} strokeWidth={2} />
      </g>
    );
  if (kind === 'glow')
    return (
      <g>
        <circle cx={hand.x + 6} cy={hand.y + 10} r={70} fill="#eef4ff" opacity={0.25 + 0.1 * Math.sin(t * 6)} />
        <path d={`M${hand.x - 6},${hand.y} a14,14 0 1,0 18,26 a11,11 0 1,1 -18,-26 Z`} fill="#ffffff" />
      </g>
    );
  return null;
};

export type ActorProps = {
  id: string;
  look?: string;
  pose: FullPose;
  t: number;
  x: number;
  y: number;
  s: number;
  face: number;
  weapon?: string;
  glow?: string;
  windAmt?: number;
  opacity?: number;
  eel?: EelPose;
  clip?: number;
};

/** Draws one cast member (Person puppet or the Eel), with weapon + prop attached by forward kinematics. */
export const Actor: React.FC<ActorProps> = ({id, look, pose, t, x, y, s, face, weapon, glow, windAmt = 1, opacity = 1, eel}) => {
  const L: Look | undefined = LOOKS[look ?? id];
  if ((look ?? id) === 'eel') {
    const ep = eel ?? EEL_IDLE;
    return (
      <g opacity={opacity} transform={`translate(${x},${y + pose.dy * s}) rotate(${pose.rot}) scale(${face > 0 ? -1 : 1},1) translate(${-x},${-y})`}>
        <Eel pose={ep} t={t} x={x} y={y} scale={s} />
      </g>
    );
  }
  if (!L) return null;
  const sc = s;
  const bs = BUILD_SCALE[L.build ?? 'boy'];
  const cy = pose.crouch * 46;
  // near hand (FK duplicated from Person so weapons stay glued to the hand)
  const [a1, a2] = pose.armN;
  const r = (vx: number, vy: number, a: number) => ({x: vx * Math.cos(a) - vy * Math.sin(a), y: vx * Math.sin(a) + vy * Math.cos(a)});
  const e = r(0, 100, rad(-a1));
  const h = r(0, 104, rad(-a1 - a2));
  const raw = {x: -56 + e.x + h.x, y: -486 + e.y + h.y + cy};
  const lw = r(raw.x - 0, raw.y + 330, rad(pose.lean));
  const hand = {x: lw.x, y: lw.y - 330};
  const head = r(4, -560 + cy + 330, rad(pose.lean));
  const headP = {x: head.x, y: head.y - 330};
  const d = armDir(pose);
  const ang = (Math.atan2(d.y, d.x) * 180) / Math.PI + pose.grip;
  const sway = wind(t, 2.2) * 2 * windAmt;
  const w = weapon && weapon !== 'none' ? weapon : undefined;
  return (
    <g opacity={opacity} transform={`translate(${x},${y + pose.dy * s}) rotate(${pose.rot}) scale(${face > 0 ? sc : -sc},${sc})`}>
      {(w === 'spear' || w === 'oar') && <g transform={`scale(${bs}) translate(${hand.x},${hand.y + 14}) rotate(${ang + sway})`}><Weapon kind={w} glow={glow} /></g>}
      <Person look={L} pose={pose} t={t} x={0} y={0} scale={1} windAmt={windAmt} />
      <g transform={`scale(${bs})`}>
        {w && w !== 'spear' && w !== 'oar' && (
          <g transform={`translate(${hand.x},${hand.y + 14}) rotate(${ang + sway})`}>
            <Weapon kind={w} glow={glow} />
          </g>
        )}
        <Prop kind={pose.prop} hand={{x: hand.x, y: hand.y + 14}} head={headP} t={t} />
      </g>
    </g>
  );
};

/** Eel poses for fight moves. */
export const eelMove = (kind: string, u: number): EelPose => {
  const p = {...EEL_IDLE};
  const k = u < 0.45 ? u / 0.45 : 1;
  if (kind === 'lash' || kind === 'swing' || kind === 'swing2' || kind === 'thrust') {
    if (u < 0.45) p.armF = [lerp(40, 150, k), lerp(30, 30, k)];
    else p.armF = [lerp(150, 70, clamp((u - 0.45) / 0.1, 0, 1)), -6];
    p.lean = u < 0.45 ? 0 : 18;
  } else if (kind === 'dodge') {
    p.lean = -14;
    p.crouch = 0.85;
  } else if (kind === 'hit' || kind === 'stagger') {
    p.lean = -26;
    p.head = 16;
    p.maskCrack = 0.5;
  } else if (kind === 'fall') {
    p.kneel = clamp(u * 2, 0, 1);
    p.lean = -10;
    p.maskCrack = 0.8;
  } else if (kind === 'cast') {
    p.armF = [90, 40];
    p.armB = [70, 40];
    p.eyeGlow = 1;
  } else if (kind === 'release') {
    p.armF = [80, 0];
    p.lean = 16;
  } else if (kind === 'block' || kind === 'parry') {
    p.armF = [110, 60];
    p.lean = -6;
  }
  return p;
};
export const eelHandWorld = (p: EelPose, x: number, y: number, s: number, face: number) => {
  const h = eelHand(p, 'F');
  return {x: x + (face > 0 ? -h.x : h.x) * s, y: y + h.y * s};
};
