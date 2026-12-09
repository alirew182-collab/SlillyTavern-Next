import React from 'react';
import {P} from '../lib/palette';
import {rad, wind} from '../lib/anim';

/**
 * Bai Ren, 16 (soul 31) — vector cut-out puppet, cel-shaded with ink lineart.
 * Canon look (bible): black hair, short LOW ponytail, single white streak in the bangs, amber eyes,
 * plain grey servant robe, rope belt, cloth shoes. Qi = pale amber flame with a blue core.
 *
 * Local coords: feet at (0,0), y up is negative, ~640 units tall. 3/4 view facing screen-right.
 */
export type RenPose = {
  lean: number; // upper-body lean, deg (+ = forward / right)
  crouch: number; // 0..1 knees bend
  headTilt: number; // deg
  look: number; // pupils -1 (left) .. 1 (right)
  armN: [number, number]; // near arm (screen-left shoulder, drawn in front): upper, forearm; deg, + = raise toward +x
  armF: [number, number]; // far arm (behind torso)
  handN: 'relaxed' | 'palm' | 'fist' | 'pinch';
  handF: 'relaxed' | 'palm' | 'fist' | 'pinch';
  blink: number; // 0 open .. 1 closed
  mouth: number; // 0 closed .. 1 open
  brow: number; // -1 fierce .. 0 calm .. 1 worried
  eyeGlow: number; // 0..1 amber qi in the eyes
  narrow: number; // 0..1 squint
};

export const REN_IDLE: RenPose = {
  lean: 0,
  crouch: 0,
  headTilt: 0,
  look: 0.3,
  armN: [6, 8],
  armF: [-4, 6],
  handN: 'relaxed',
  handF: 'relaxed',
  blink: 0,
  mouth: 0,
  brow: 0,
  eyeGlow: 0,
  narrow: 0,
};

const SH_N = {x: -56, y: -486};
const SH_F = {x: 50, y: -490};
const WAIST = {x: 0, y: -330};
const UPPER = 100;
const FORE = 104;

const rot = (x: number, y: number, a: number) => {
  const c = Math.cos(a);
  const s = Math.sin(a);
  return {x: x * c - y * s, y: x * s + y * c};
};

/** Rotate a point around the waist pivot by the body lean. */
const leanPt = (p: {x: number; y: number}, lean: number) => {
  const r = rot(p.x - WAIST.x, p.y - WAIST.y, rad(lean));
  return {x: r.x + WAIST.x, y: r.y + WAIST.y};
};

/** Forward kinematics of the hand (character coords) — used to place flames / flares in the scene. */
export const renHand = (pose: RenPose, which: 'N' | 'F' = 'N') => {
  const [a1, a2] = which === 'N' ? pose.armN : pose.armF;
  const sh = which === 'N' ? SH_N : SH_F;
  const e = rot(0, UPPER, rad(-a1));
  const h = rot(0, FORE, rad(-a1 - a2));
  return leanPt({x: sh.x + e.x + h.x, y: sh.y + e.y + h.y + crouchDy(pose.crouch)}, pose.lean);
};
export const renHead = (pose: RenPose) => leanPt({x: 4, y: -560 + crouchDy(pose.crouch)}, pose.lean);

const crouchDy = (c: number) => c * 46;

const LW = 3.2; // lineart width
const ink = {stroke: P.line, strokeWidth: LW, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const};

// ───────────────────────────── hands ─────────────────────────────
const Hand: React.FC<{kind: RenPose['handN']; far?: boolean}> = ({kind, far}) => {
  const fill = far ? P.skinShade : P.skin;
  if (kind === 'fist')
    return (
      <g>
        <path d="M-13,-2 C-16,10 -14,24 -4,28 C6,31 15,26 15,14 L14,0 Z" fill={fill} {...ink} />
        <path d="M-10,10 L10,10 M-9,18 L9,18" stroke={P.skinDeep} strokeWidth={2} />
      </g>
    );
  if (kind === 'palm')
    // open hand, palm up, fingers spread (holding a flame)
    return (
      <g>
        <path
          d="M-12,-2 C-16,10 -18,20 -20,30 C-21,36 -15,37 -13,31 L-10,24 C-10,34 -8,42 -3,42 C1,42 1,36 0,28 C2,38 6,42 10,40 C13,38 11,30 9,24 C12,32 16,34 18,31 C20,27 16,18 14,10 C18,12 24,12 25,8 C26,4 18,0 13,-2 Z"
          fill={fill}
          {...ink}
          strokeWidth={2.6}
        />
        <path d="M-6,14 Q2,18 10,12" stroke={P.skinDeep} strokeWidth={1.8} fill="none" />
      </g>
    );
  if (kind === 'pinch')
    return (
      <g>
        <path d="M-12,-2 C-15,10 -12,22 -2,26 L8,30 C14,31 16,26 12,22 L14,0 Z" fill={fill} {...ink} strokeWidth={2.6} />
        <path d="M8,30 L20,40 M12,22 L22,34" stroke={P.line} strokeWidth={3} strokeLinecap="round" />
        <circle cx={21} cy={38} r={2.5} fill={P.amberHot} />
      </g>
    );
  return (
    <g>
      <path
        d="M-12,-2 C-15,12 -14,26 -8,34 C-4,40 4,40 8,34 C12,28 14,14 13,0 Z"
        fill={fill}
        {...ink}
        strokeWidth={2.6}
      />
      <path d="M-4,26 L-4,36 M3,26 L3,37" stroke={P.skinDeep} strokeWidth={1.6} />
    </g>
  );
};

// ───────────────────────────── arm with wide servant sleeve ─────────────────────────────
const Arm: React.FC<{
  sh: {x: number; y: number};
  a: [number, number];
  hand: RenPose['handN'];
  far?: boolean;
  t: number;
  windAmt: number;
}> = ({sh, a, hand, far, t, windAmt}) => {
  const [a1, a2] = a;
  const theta = rad(a1 + a2);
  // gravity direction expressed in forearm-local coords → the sleeve mouth droops toward the ground
  const down = {x: -Math.sin(theta), y: Math.cos(theta)};
  const sag = 26 * Math.min(1, Math.abs(Math.sin(theta)) + 0.15);
  const w = wind(t, far ? 2.1 : 0.4) * windAmt;
  const dx = down.x * sag - w * 10;
  const dy = down.y * sag * 0.4 + Math.abs(w) * 3;
  const base = far ? P.robeShade : P.robe;
  const shade = far ? P.robeDeep : P.robeShade;
  return (
    <g transform={`translate(${sh.x},${sh.y}) rotate(${-a1})`}>
      {/* upper sleeve */}
      <path d="M-21,4 C-26,-22 22,-26 21,2 C23,36 22,70 18,106 L-18,106 C-22,70 -24,36 -21,4 Z" fill={base} {...ink} />
      <path d="M-21,4 C-24,36 -22,70 -18,106 L-6,106 C-10,70 -10,36 -8,-14 C-16,-12 -21,-6 -21,4 Z" fill={shade} opacity={0.85} />
      <g transform={`translate(0,${UPPER}) rotate(${-a2})`}>
        <g transform={`translate(0,${FORE - 8})`}>
          <Hand kind={hand} far={far} />
        </g>
        {/* forearm: wide sleeve flaring + drooping with gravity and wind */}
        <path
          d={`M-18,-4 C-26,30 ${-36 + dx * 0.5},${60 + dy * 0.5} ${-42 + dx * 1.2},${98 + dy * 1.2}
              Q${-10 + dx * 0.8},${112 + dy} ${30 + dx * 0.35},${94 + dy * 0.3}
              C27,60 23,28 18,-4 Z`}
          fill={base}
          {...ink}
        />
        <path
          d={`M-18,-4 C-26,30 ${-36 + dx * 0.5},${60 + dy * 0.5} ${-42 + dx * 1.2},${98 + dy * 1.2} Q${-24 + dx * 0.9},${106 + dy} ${-8 + dx * 0.6},${104 + dy * 0.7} C-12,60 -10,24 -6,-2 Z`}
          fill={shade}
          opacity={0.9}
        />
        {/* sleeve mouth (inner dark) */}
        <path
          d={`M${-38 + dx * 1.2},${98 + dy * 1.2} Q${-8 + dx * 0.8},${106 + dy} ${26 + dx * 0.35},${92 + dy * 0.3}`}
          stroke={P.robeDeep}
          strokeWidth={5}
          fill="none"
        />
        <path d="M-4,10 Q-6,40 -2,78" stroke={P.robeHi} strokeWidth={2} opacity={far ? 0.2 : 0.55} fill="none" />
      </g>
    </g>
  );
};

// ───────────────────────────── eyes ─────────────────────────────
const Eye: React.FC<{cx: number; cy: number; s: number; far?: boolean; pose: RenPose}> = ({cx, cy, s, far, pose}) => {
  const open = Math.max(0.04, 1 - pose.blink) * (1 - pose.narrow * 0.45);
  const px = pose.look * 3.2;
  const w = far ? 11 : 15;
  const lidTilt = -pose.brow * 2;
  if (open < 0.12) {
    return (
      <g transform={`translate(${cx},${cy}) scale(${s})`}>
        <path d={`M${-w},2 Q0,${9} ${w},1`} stroke={P.line} strokeWidth={3.6} fill="none" strokeLinecap="round" />
        <path d={`M${w - 2},1 L${w + 5},-2`} stroke={P.line} strokeWidth={2.6} />
      </g>
    );
  }
  return (
    <g transform={`translate(${cx},${cy}) scale(${s})`}>
      {pose.eyeGlow > 0.01 && (
        <ellipse cx={px} cy={2} rx={w * 1.9} ry={18} fill="url(#renEyeGlow)" opacity={pose.eyeGlow} />
      )}
      <g transform={`scale(1,${open})`}>
        <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 Q${w - 1},8 ${w - 4},12 Q0,17 ${-w + 3},11 Q${-w},4 ${-w},-6 Z`} fill="#fbf8f2" />
        <clipPath id={`eyeclip${far ? 'f' : 'n'}`}>
          <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 Q${w - 1},8 ${w - 4},12 Q0,17 ${-w + 3},11 Q${-w},4 ${-w},-6 Z`} />
        </clipPath>
        <g clipPath={`url(#eyeclip${far ? 'f' : 'n'})`}>
          <ellipse cx={px} cy={2} rx={far ? 7.5 : 9.5} ry={13} fill="url(#renIris)" />
          <ellipse cx={px} cy={3} rx={far ? 3.6 : 4.6} ry={7} fill={P.hairShade} />
          <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 L${w},-1 Q0,-6 ${-w},0 Z`} fill={P.skinShade} opacity={0.5} />
          <circle cx={px + 3.5} cy={-3} r={far ? 2.6 : 3.4} fill="#fff" />
          <circle cx={px - 3} cy={7} r={1.6} fill="#fff" opacity={0.85} />
          {pose.eyeGlow > 0.3 && <ellipse cx={px} cy={4} rx={5} ry={8} fill={P.amberHot} opacity={(pose.eyeGlow - 0.3) * 0.9} />}
        </g>
      </g>
      {/* upper lid: thick ink with lash flick */}
      <path
        d={`M${-w - 2},${-5 * open} Q0,${(-15 + lidTilt) * open} ${w + 1},${-8 * open} L${w + 6},${-11 * open}`}
        stroke={P.line}
        strokeWidth={4.6}
        fill="none"
        strokeLinecap="round"
      />
      <path d={`M${-w + 4},${12 * open} Q0,${16 * open} ${w - 5},${12 * open}`} stroke={P.skinDeep} strokeWidth={1.6} fill="none" />
    </g>
  );
};

// ───────────────────────────── head ─────────────────────────────
const Head: React.FC<{pose: RenPose; t: number; windAmt: number}> = ({pose, t, windAmt}) => {
  // bangs: [baseL, baseR, tipX, tipY, phase, isStreak]
  const bangs: [number, number, number, number, number, boolean][] = [
    [-54, -34, -50, 8, 0.1, false],
    [-44, -22, -34, -2, 0.6, false],
    [-30, -8, -22, 6, 1.1, false],
    [-14, 6, -4, -6, 1.7, false],
    [-2, 16, 8, 2, 2.2, true],
    [10, 30, 22, -8, 2.8, false],
    [22, 44, 36, 0, 3.3, false],
    [34, 52, 50, -10, 3.9, false],
  ];
  const sway = (ph: number) => wind(t, ph) * windAmt;
  const brow = pose.brow;
  const mouthOpen = pose.mouth;
  return (
    <g>
      {/* back hair mass */}
      <path
        d={`M-58,-30 C-62,-70 -30,-96 4,-96 C40,-96 64,-70 58,-30 C56,-2 50,14 ${46 + sway(0.5) * -3},30 L-50,40 C-58,20 -60,-6 -58,-30 Z`}
        fill={P.hair}
        {...ink}
      />
      {/* face */}
      <path d="M-42,-30 C-45,4 -35,30 -10,48 Q4,58 17,51 C35,39 45,12 46,-28 Z" fill={P.skin} {...ink} />
      {/* cel shadows: under bangs + near cheek */}
      <path d="M-42,-30 L46,-28 L46,-12 C32,-2 14,-14 -4,-8 C-20,-2 -34,-10 -42,-8 Z" fill={P.skinShade} opacity={0.75} />
      <path d="M-42,-8 C-45,10 -36,28 -18,42 C-30,24 -34,8 -36,-4 Z" fill={P.skinShade} opacity={0.8} />
      {/* ear */}
      <path d="M-42,-6 C-54,-10 -56,10 -44,16" fill={P.skin} {...ink} strokeWidth={2.6} />
      <path d="M-46,-2 C-50,2 -49,8 -45,10" stroke={P.skinDeep} strokeWidth={1.6} fill="none" />
      {/* blush when calm */}
      <ellipse cx={-22} cy={22} rx={8} ry={3} fill="#e89a8a" opacity={0.25} />
      {/* eyes */}
      <Eye cx={-12} cy={4} s={1} pose={pose} />
      <Eye cx={26} cy={3} s={0.95} far pose={pose} />
      {/* brows */}
      <path d={`M-28,${-16 + brow * 1} Q-16,${-22 - brow * 2} -2,${-18 + brow * -3 + (brow < 0 ? 5 * -brow : 0)}`} stroke={P.line} strokeWidth={3.4} fill="none" strokeLinecap="round" />
      <path d={`M15,${-19 + (brow < 0 ? 5 * -brow : 0)} Q26,${-24 - brow * 2} 36,${-19 + brow}`} stroke={P.line} strokeWidth={3} fill="none" strokeLinecap="round" />
      {/* nose */}
      <path d="M13,14 L16,21 L11,22" stroke={P.skinDeep} strokeWidth={2} fill="none" strokeLinejoin="round" />
      {/* mouth */}
      {mouthOpen < 0.12 ? (
        <path d={`M1,${35 + brow} Q8,${37 - brow * 2} 15,${34 + brow}`} stroke={P.line} strokeWidth={2.6} fill="none" strokeLinecap="round" />
      ) : (
        <g>
          <path
            d={`M1,34 Q8,${32} 15,33 Q14,${36 + mouthOpen * 12} 8,${37 + mouthOpen * 12} Q2,${36 + mouthOpen * 10} 1,34 Z`}
            fill="#5a1e24"
            {...ink}
            strokeWidth={2.4}
          />
          <path d={`M4,${35 + mouthOpen * 9} Q8,${32 + mouthOpen * 8} 12,${35 + mouthOpen * 9}`} fill="#c8646a" />
        </g>
      )}
      {/* bangs (each lock sways on its own phase) */}
      {bangs.map(([l, r, tx, ty, ph, streak], i) => {
        const s = sway(ph);
        const tipX = tx - s * 7;
        const tipY = ty + Math.abs(s) * 2;
        return (
          <path
            key={i}
            d={`M${l},-64 C${l - 4},${-40} ${tipX - 6},${tipY - 18} ${tipX},${tipY} C${tipX + 3},${tipY - 22} ${r},-40 ${r + 4},-64 Z`}
            fill={streak ? P.streak : P.hair}
            {...ink}
            strokeWidth={2.6}
          />
        );
      })}
      {/* hair top cap over the bang roots */}
      <path d="M-60,-34 C-66,-62 -54,-84 -38,-94 L-37,-103 L-27,-97 C-14,-103 0,-105 12,-103 L19,-110 L26,-100 C44,-96 56,-84 62,-66 L70,-61 L61,-54 C61,-46 60,-40 58,-34 C40,-58 -36,-60 -60,-34 Z" fill={P.hair} {...ink} />
      {/* angel-ring highlight + moon rim */}
      <g stroke={P.hairHi} strokeWidth={5} strokeLinecap="round" fill="none" opacity={0.95}>
        <path d="M-34,-74 Q-26,-82 -16,-84" />
        <path d="M-4,-88 Q6,-90 16,-88" />
        <path d="M28,-84 Q36,-80 42,-72" />
      </g>
      <path d="M40,-92 C58,-80 64,-56 58,-30" stroke="#8fa6e8" strokeWidth={2.4} fill="none" opacity={0.8} />
      {/* side locks */}
      <path d={`M-58,-36 C-62,0 ${-58 - sway(4.2) * 6},26 ${-52 - sway(4.2) * 9},48 C-48,24 -48,0 -46,-30 Z`} fill={P.hair} {...ink} strokeWidth={2.6} />
      <path d={`M54,-38 C58,-6 ${56 - sway(4.8) * 5},18 ${52 - sway(4.8) * 8},38 C46,16 46,-8 44,-30 Z`} fill={P.hair} {...ink} strokeWidth={2.6} />
    </g>
  );
};

// ───────────────────────────── full body ─────────────────────────────
export const Ren: React.FC<{
  pose: RenPose;
  t: number; // character time in seconds (already stepped on twos by the caller)
  windAmt?: number;
  x: number;
  y: number;
  scale?: number;
  flip?: boolean;
  flameN?: number; // palm-flame intensity on the near hand 0..1 (drawn by <PalmFlame/> in the scene)
}> = ({pose, t, windAmt = 1, x, y, scale = 1, flip}) => {
  const w = (ph: number) => wind(t, ph) * windAmt;
  const breath = Math.sin(t * 2.2) * 0.012;
  const cy = crouchDy(pose.crouch);
  const tail = w(0.9);
  const flap = w(1.6);
  const hem = w(2.4);
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -scale : scale},${scale})`}>
      <defs>
        <radialGradient id="renIris" cx="50%" cy="30%" r="70%">
          <stop offset="0%" stopColor={P.amberHot} />
          <stop offset="45%" stopColor={P.iris} />
          <stop offset="100%" stopColor={P.irisDeep} />
        </radialGradient>
        <radialGradient id="renEyeGlow">
          <stop offset="0%" stopColor={P.amber} stopOpacity={0.9} />
          <stop offset="100%" stopColor={P.amber} stopOpacity={0} />
        </radialGradient>
      </defs>
      {/* contact shadow */}
      <ellipse cx={4} cy={2} rx={110} ry={14} fill="#000" opacity={0.45} />
      {/* legs + shoes */}
      <g transform={`translate(0,0)`}>
        <path d={`M-40,${-84 + cy} L${-38 - pose.crouch * 14},-14 L-12,-14 L-10,${-84 + cy} Z`} fill={P.pants} {...ink} />
        <path d={`M8,${-84 + cy} L${12 + pose.crouch * 16},-14 L38,-14 L36,${-84 + cy} Z`} fill={P.pants} {...ink} />
        <path d={`M${-46 - pose.crouch * 14},-2 C-48,-16 -12,-20 -6,-8 C-6,0 -40,4 ${-46 - pose.crouch * 14},-2 Z`} fill={P.shoe} {...ink} />
        <path d={`M8,-8 C12,-22 52,-18 ${56 + pose.crouch * 16},-4 C52,3 12,3 8,-8 Z`} fill={P.shoe} {...ink} />
      </g>
      <g transform={`translate(0,${cy})`}>
        {/* far arm sits behind the skirt and torso */}
        <g transform={`rotate(${pose.lean} ${WAIST.x} ${WAIST.y})`}>
            <Arm sh={SH_F} a={pose.armF} hand={pose.handF} far t={t} windAmt={windAmt} />
        </g>
        {/* robe tail blown by the wind (behind) */}
        <path
          d={`M-44,-330 C-70,-262 ${-100 + flap * 26},-182 ${-118 + flap * 40},${-112 + flap * 12}
              L${-88 + flap * 22},-104 C-72,-190 -58,-268 -36,-330 Z`}
          fill={P.robeShade}
          {...ink}
        />
        {/* skirt */}
        <path
          d={`M-48,-335 C-60,-250 -74,-150 ${-84 + hem * 10},-72
              Q${-44 + hem * 6},${-58 + hem * 3} 0,-66 Q40,-62 ${88 + hem * 4},-74
              C76,-160 60,-250 48,-335 Z`}
          fill={P.robe}
          {...ink}
        />
        <path d={`M-48,-335 C-60,-250 -74,-150 ${-84 + hem * 10},-72 Q${-50 + hem * 6},-60 -20,-64 C-28,-160 -26,-260 -20,-335 Z`} fill={P.robeShade} opacity={0.85} />
        <path d="M6,-320 C10,-240 18,-150 26,-70" stroke={P.robeDeep} strokeWidth={2.4} fill="none" />
        <path d={`M44,-300 C56,-220 66,-150 ${80 + hem * 4},-80`} stroke={P.robeHi} strokeWidth={2.4} fill="none" opacity={0.7} />
        {/* upper body pivots at the waist */}
        <g transform={`rotate(${pose.lean} ${WAIST.x} ${WAIST.y})`}>
          {/* low ponytail behind the head */}
          <g transform={`translate(${4 + pose.headTilt * 0.4},-560)`}>
            <path
              d={`M-36,18 C-52,40 ${-66 + tail * 22},70 ${-86 + tail * 34},${96 + tail * 6}
                  C${-74 + tail * 26},${92 + tail * 4} ${-60 + tail * 18},${80} ${-52 + tail * 10},${64}
                  C${-58 + tail * 16},${92} ${-70 + tail * 26},${110} ${-76 + tail * 30},${124 + tail * 4}
                  C-46,96 -30,60 -20,24 Z`}
              fill={P.hair}
              {...ink}
            />
            <rect x={-42} y={14} width={20} height={12} rx={3} fill={P.rope} transform="rotate(-30 -32 20)" {...ink} strokeWidth={2} />
          </g>
          {/* torso */}
          <g transform={`translate(0,-335) scale(1,${1 + breath}) translate(0,335)`}>
            <path d="M-48,-502 C-62,-498 -68,-482 -64,-462 C-60,-420 -56,-380 -50,-335 L50,-335 C54,-380 58,-420 60,-462 C62,-482 58,-498 44,-504 C18,-514 -22,-514 -48,-502 Z" fill={P.robe} {...ink} />
            <path d="M-30,-470 C-26,-430 -22,-390 -16,-350 M30,-470 C28,-430 24,-392 20,-352" stroke={P.robeDeep} strokeWidth={2} fill="none" opacity={0.7} />
            <path d="M-48,-502 C-62,-498 -68,-482 -64,-462 C-60,-420 -56,-380 -50,-335 L-14,-335 C-20,-380 -24,-440 -18,-506 C-30,-508 -40,-506 -48,-502 Z" fill={P.robeShade} opacity={0.85} />
            <path d="M52,-486 C58,-440 56,-380 50,-338" stroke="#a9b8ea" strokeWidth={2.4} fill="none" opacity={0.75} />
            {/* neck */}
            <path d="M-14,-520 L-12,-488 L14,-488 L14,-520 Z" fill={P.skinShade} {...ink} strokeWidth={2.4} />
            {/* cross collar: inner white V + dark lapels */}
            <path d="M-24,-500 L4,-414 L28,-502 Z" fill={P.inner} />
            <path d="M-24,-500 L4,-414 L-6,-500 Z" fill={P.innerShade} />
            <path d="M-30,-503 L-16,-504 L10,-404 L0,-398 Z" fill={P.robeDeep} {...ink} strokeWidth={2.4} />
            <path d="M32,-505 L20,-505 L4,-426 L12,-420 Z" fill={P.robeDeep} {...ink} strokeWidth={2.4} />
            {/* rope belt + knot + hanging ends */}
            <path d="M-52,-350 Q0,-340 52,-352 L52,-332 Q0,-320 -52,-330 Z" fill={P.rope} {...ink} strokeWidth={2.6} />
            {[-40, -26, -12, 2, 16, 30, 44].map((bx) => (
              <path key={bx} d={`M${bx},-348 L${bx + 6},-330`} stroke={P.ropeShade} strokeWidth={2} />
            ))}
            <path
              d={`M-14,-334 C${-18 + flap * 6},-300 ${-20 + flap * 14},-280 ${-16 + flap * 22},-252`}
              stroke={P.rope}
              strokeWidth={6}
              fill="none"
              strokeLinecap="round"
            />
            <path
              d={`M-6,-334 C${-4 + flap * 4},-306 ${-4 + flap * 10},-288 ${0 + flap * 16},-266`}
              stroke={P.ropeShade}
              strokeWidth={6}
              fill="none"
              strokeLinecap="round"
            />
            <circle cx={-10} cy={-338} r={9} fill={P.rope} {...ink} strokeWidth={2.4} />
          </g>
          {/* head (tilts around the neck) */}
          <g transform={`translate(4,-560) rotate(${pose.headTilt} 0 40)`}>
            <Head pose={pose} t={t} windAmt={windAmt} />
          </g>
          <Arm sh={SH_N} a={pose.armN} hand={pose.handN} t={t} windAmt={windAmt} />
        </g>
      </g>
    </g>
  );
};
