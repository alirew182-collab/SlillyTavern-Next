import React from 'react';
import {P} from '../lib/palette';
import {rad, wind} from '../lib/anim';

/**
 * The Eel — Drowned Moon Cult scout (bible): masked, black wet bodysuit, eel tattoo, webbed gloves.
 * Qi "Black Undertow" = black water with silver foam. Slim, long-limbed, always low to the ground.
 * Local coords: feet at (0,0), y up negative, ~600 tall standing. Faces screen-LEFT (toward Ren).
 */
export type EelPose = {
  lean: number; // deg, + = toward the left (forward)
  crouch: number; // 0 stand .. 1 deep crouch .. (kneel uses `kneel`)
  kneel: number; // 0..1
  head: number; // head tilt deg
  armF: [number, number]; // front arm (screen-left shoulder) — + = raise toward -x (forward)
  armB: [number, number];
  maskCrack: number; // 0..1
  eyeGlow: number; // 0..1 silver slit eyes
  rise: number; // 0..1 emerging from the black puddle (clip from below)
  palmOpen: boolean; // front hand open toward camera (crescent mark)
  mark: number; // crescent mark glow 0..1
};

export const EEL_IDLE: EelPose = {
  lean: 8,
  crouch: 0.45,
  kneel: 0,
  head: -4,
  armF: [40, 30],
  armB: [-20, 40],
  maskCrack: 0,
  eyeGlow: 0.8,
  rise: 1,
  palmOpen: false,
  mark: 0,
};

const ink = {stroke: P.line, strokeWidth: 3, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const};
const SH_F = {x: 30, y: -470};
const SH_B = {x: -26, y: -474};
const WAIST = {x: 0, y: -300};
const UP = 112;
const LOW = 112;

const rot = (x: number, y: number, a: number) => ({x: x * Math.cos(a) - y * Math.sin(a), y: x * Math.sin(a) + y * Math.cos(a)});

const bodyDy = (p: EelPose) => p.crouch * 90 + p.kneel * 150;

/** Hand position in character coords (for attaching the water whip). */
export const eelHand = (p: EelPose, which: 'F' | 'B' = 'F') => {
  const [a1, a2] = which === 'F' ? p.armF : p.armB;
  const sh = which === 'F' ? SH_F : SH_B;
  // arms raise toward -x → SVG rotate(+a)
  const e = rot(0, UP, rad(a1));
  const h = rot(0, LOW, rad(a1 + a2));
  const local = {x: sh.x + e.x + h.x - WAIST.x, y: sh.y + e.y + h.y - WAIST.y};
  const l = rot(local.x, local.y, rad(-p.lean));
  return {x: l.x + WAIST.x, y: l.y + WAIST.y + bodyDy(p)};
};

/** A tapered limb segment (capsule) of the wet bodysuit with a sheen line. */
const Seg: React.FC<{len: number; w0: number; w1: number; fill?: string}> = ({len, w0, w1, fill = P.eelSuit}) => (
  <g>
    <path d={`M${-w0},0 C${-w0 - 2},${len * 0.5} ${-w1 - 1},${len * 0.8} ${-w1},${len} Q0,${len + w1} ${w1},${len} C${w1 + 1},${len * 0.8} ${w0 + 2},${len * 0.5} ${w0},0 Q0,${-w0} ${-w0},0 Z`} fill={fill} {...ink} />
    <path d={`M${w0 * 0.4},${len * 0.1} C${w0 * 0.5},${len * 0.45} ${w1 * 0.5},${len * 0.75} ${w1 * 0.3},${len * 0.92}`} stroke={P.eelSheen} strokeWidth={3} fill="none" opacity={0.9} />
  </g>
);

const WebHand: React.FC<{open: boolean; mark: number}> = ({open, mark}) =>
  open ? (
    <g>
      {/* open webbed palm facing camera */}
      <path d="M-20,0 C-30,10 -36,30 -34,44 L-26,40 L-24,58 L-14,50 L-8,66 L2,52 L10,62 L14,46 L26,50 C24,30 20,10 14,0 Z" fill="#183038" {...ink} strokeWidth={2.6} />
      <path d="M-26,40 Q-20,30 -14,50 M-8,66 Q-4,40 2,52 M10,62 Q12,40 14,46" stroke="#2c5866" strokeWidth={2} fill="none" />
      {mark > 0.01 && (
        <g>
          <circle cx={-4} cy={26} r={30} fill="#eef4ff" opacity={0.25 * mark} />
          <path d="M-14,14 A14,14 0 1,0 4,40 A11,11 0 1,1 -14,14 Z" fill="#ffffff" opacity={mark} />
        </g>
      )}
    </g>
  ) : (
    <g>
      <path d="M-14,0 C-20,12 -22,26 -16,36 L-6,30 L-2,44 L6,32 L14,38 C18,24 18,10 12,0 Z" fill="#183038" {...ink} strokeWidth={2.6} />
    </g>
  );

const Arm: React.FC<{sh: {x: number; y: number}; a: [number, number]; back?: boolean; open?: boolean; mark?: number}> = ({sh, a, back, open = false, mark = 0}) => (
  <g transform={`translate(${sh.x},${sh.y}) rotate(${a[0]})`}>
    <Seg len={UP} w0={23} w1={16} fill={back ? '#080b10' : P.eelSuit} />
    {/* eel tattoo: silver spiral line along the upper arm */}
    {!back && <path d="M-6,20 C10,34 -12,52 6,66 C16,76 -8,90 2,100" stroke={P.silver} strokeWidth={2.2} fill="none" opacity={0.85} />}
    <g transform={`translate(0,${UP}) rotate(${a[1]})`}>
      <Seg len={LOW} w0={16} w1={12} fill={back ? '#080b10' : P.eelSuit} />
      <g transform={`translate(0,${LOW})`}>
        <WebHand open={open} mark={mark} />
      </g>
    </g>
  </g>
);

const Leg: React.FC<{hip: {x: number; y: number}; thigh: number; shin: number; back?: boolean}> = ({hip, thigh, shin, back}) => (
  <g transform={`translate(${hip.x},${hip.y}) rotate(${thigh})`}>
    <Seg len={150} w0={30} w1={19} fill={back ? '#080b10' : P.eelSuit} />
    <g transform={`translate(0,150) rotate(${shin})`}>
      <Seg len={140} w0={19} w1={13} fill={back ? '#080b10' : P.eelSuit} />
      <path d="M-14,136 C-30,140 -44,148 -42,156 L12,156 C14,146 8,138 0,136 Z" fill="#0a0e14" {...ink} strokeWidth={2.4} />
    </g>
  </g>
);

export const Eel: React.FC<{pose: EelPose; t: number; x: number; y: number; scale?: number}> = ({pose, t, x, y, scale = 1}) => {
  const dy = bodyDy(pose);
  // legs: knee bend from crouch / kneel (2-bone, solved loosely by angle tables)
  const bend = pose.crouch * 55 + pose.kneel * 30;
  const thighF = 22 + bend * 0.9 + pose.kneel * 40;
  const shinF = -bend * 1.6 - pose.kneel * 10;
  const thighB = -18 - bend * 0.5 + pose.kneel * 80;
  const shinB = bend * 0.9 + pose.kneel * 40;
  const drip = (i: number) => ((t * 0.8 + i * 0.37) % 1);
  const hood = wind(t, 7) * 6;
  const cw = wind(t, 3.3);
  return (
    <g transform={`translate(${x},${y}) scale(${scale})`}>
      <defs>
        <clipPath id="eelRise">
          <rect x={-400} y={-900} width={800} height={900 * pose.rise + 2} transform={`translate(0,${900 * (1 - pose.rise)})`} />
        </clipPath>
        <radialGradient id="eelEye">
          <stop offset="0%" stopColor="#ffffff" />
          <stop offset="60%" stopColor={P.silver} stopOpacity={0.6} />
          <stop offset="100%" stopColor={P.silver} stopOpacity={0} />
        </radialGradient>
      </defs>
      <ellipse cx={0} cy={2} rx={120} ry={14} fill="#000" opacity={0.5} />
      <g clipPath="url(#eelRise)">
        <g transform={`translate(0,${dy})`}>
          {/* tattered wet cloak streaming behind */}
          <g transform={`rotate(${-pose.lean} ${WAIST.x} ${WAIST.y})`}>
            <path
              d={`M-30,-490 C10,-500 40,-480 50,-440 C${80 + cw * 20},-360 ${110 + cw * 40},-260 ${130 + cw * 60},${-150 + cw * 10}
                  L${104 + cw * 50},-170 L${110 + cw * 46},-120 L${80 + cw * 36},-160 L${76 + cw * 30},-96 L${50 + cw * 20},-170
                  C30,-260 10,-380 -30,-490 Z`}
              fill="#0a0d14"
              {...ink}
            />
            <path d={`M30,-460 C${60 + cw * 14},-360 ${80 + cw * 30},-260 ${96 + cw * 44},-170`} stroke={P.eelSheen} strokeWidth={3} fill="none" opacity={0.7} />
          </g>
          <Leg hip={{x: 16, y: -300}} thigh={thighB} shin={shinB} back />
          <g transform={`rotate(${-pose.lean} ${WAIST.x} ${WAIST.y})`}>
            <Arm sh={SH_B} a={pose.armB} back />
          </g>
          <Leg hip={{x: -14, y: -300}} thigh={thighF} shin={shinF} />
          <g transform={`rotate(${-pose.lean} ${WAIST.x} ${WAIST.y})`}>
            {/* torso: slim, wet sheen */}
            <path d="M-44,-482 C-56,-430 -44,-360 -32,-300 L32,-300 C42,-360 54,-430 44,-484 C18,-498 -20,-498 -44,-482 Z" fill={P.eelSuit} {...ink} />
            <path d="M14,-470 C22,-420 22,-360 16,-310" stroke={P.eelSheen} strokeWidth={4} fill="none" />
            <path d="M-20,-460 C-26,-420 -22,-370 -16,-320" stroke="#1d2a38" strokeWidth={3} fill="none" />
            {/* belt of knotted rope + silver hook */}
            <path d="M-28,-312 L28,-312 L26,-296 L-26,-296 Z" fill="#1c2430" {...ink} strokeWidth={2.2} />
            <path d="M6,-304 q10,10 0,22 q-8,4 -6,-4" stroke={P.silver} strokeWidth={3} fill="none" />
            {/* head: hood + eel mask (faces left) */}
            <g transform={`translate(-4,-520) rotate(${pose.head})`}>
              <path d={`M-40,-30 C-44,-70 -10,-92 18,-86 C48,-80 58,-46 52,-10 C50,14 ${44 + hood},34 ${36 + hood},50 L-10,46 C-34,30 -40,0 -40,-30 Z`} fill="#0a0d14" {...ink} />
              {/* mask: smooth, eel-nosed, pale grey porcelain */}
              <path d="M-44,-34 C-46,-58 -20,-70 4,-66 C22,-62 28,-40 24,-14 C20,10 6,28 -14,34 C-30,38 -50,20 -58,4 C-62,-6 -52,-14 -44,-34 Z" fill="#c9cfdb" {...ink} />
              <path d="M-44,-34 C-46,-58 -20,-70 4,-66 C-12,-58 -28,-46 -34,-24 C-40,-6 -52,-2 -58,4 C-62,-6 -52,-14 -44,-34 Z" fill="#eef2f8" opacity={0.7} />
              <path d="M-58,4 C-50,12 -34,16 -18,12" stroke="#6d7690" strokeWidth={2} fill="none" />
              {/* slit eyes */}
              <ellipse cx={-30} cy={-24} rx={22} ry={12} fill="url(#eelEye)" opacity={pose.eyeGlow} />
              <path d="M-42,-26 Q-30,-32 -18,-26 Q-30,-22 -42,-26 Z" fill="#0b0d14" />
              <path d="M-38,-26 Q-30,-29 -22,-26" stroke="#ffffff" strokeWidth={2.4} opacity={pose.eyeGlow} />
              {/* gill slits */}
              <path d="M8,-20 l-4,14 M14,-16 l-4,14" stroke="#6d7690" strokeWidth={2.4} />
              {/* crack */}
              {pose.maskCrack > 0 && (
                <g opacity={Math.min(1, pose.maskCrack * 2)}>
                  <path d={`M-6,-66 L-14,-44 L-4,-34 L-18,-14 L-10,${-14 + 30 * pose.maskCrack}`} stroke={P.line} strokeWidth={2.6} fill="none" />
                  {pose.maskCrack > 0.6 && (
                    // a shard missing: human eye under the mask, wet with silver
                    <g>
                      <path d="M-14,-44 L-4,-34 L-18,-14 L-30,-30 Z" fill="#26202a" />
                      <ellipse cx={-18} cy={-29} rx={5} ry={3.5} fill="#d9e3f4" />
                      <circle cx={-18} cy={-29} r={2} fill="#202432" />
                    </g>
                  )}
                </g>
              )}
            </g>
            <Arm sh={SH_F} a={pose.armF} open={pose.palmOpen} mark={pose.mark} />
          </g>
          {/* drips falling off the wet suit */}
          {[0, 1, 2, 3].map((i) => (
            <circle key={i} cx={-30 + i * 22} cy={-300 + drip(i) * 300} r={3} fill={P.silver} opacity={0.6 * (1 - drip(i))} />
          ))}
        </g>
      </g>
    </g>
  );
};
