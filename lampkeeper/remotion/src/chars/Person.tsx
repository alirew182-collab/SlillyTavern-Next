import React, {createContext, useContext} from 'react';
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
  stance?: number; // 0..1 feet apart (fighting stance)
};

export const IDLE: RenPose = {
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
export const renHand = (pose: RenPose, which: 'N' | 'F' = 'N', k = 1) => {
  const [a1, a2] = which === 'N' ? pose.armN : pose.armF;
  const sh = which === 'N' ? SH_N : SH_F;
  const e = rot(0, UPPER, rad(-a1));
  const h = rot(0, FORE, rad(-a1 - a2));
  const p = leanPt({x: sh.x + e.x + h.x, y: sh.y + e.y + h.y + crouchDy(pose.crouch)}, pose.lean);
  return {x: p.x * k, y: p.y * k};
};
export const renHead = (pose: RenPose) => leanPt({x: 4, y: -560 + crouchDy(pose.crouch)}, pose.lean);

const crouchDy = (c: number) => c * 46;

export type Look = {
  id: string;
  skin: string; skinShade: string; skinDeep: string;
  hair: string; hairShade: string; hairHi: string; streak?: string;
  iris: string; irisDeep: string;
  robe: string; robeShade: string; robeDeep: string; robeHi: string;
  inner: string; innerShade: string; rope: string; ropeShade: string;
  pants: string; shoe: string;
  hairStyle: 'lowTail' | 'highTail' | 'loose' | 'messy' | 'tiedBack' | 'buns' | 'swept' | 'bald';
  build?: 'boy' | 'man' | 'woman' | 'child' | 'elder';
  gloves?: string; // glove colour (Tao Ming: black)
  furCollar?: string; // Feng Tai
  strawCape?: boolean; // Wu Shen
  swordBack?: string; // scabbard colour (Hu Lan)
  headband?: string; // Lu Jun
  hairpin?: string; // jade / gold pin
  foxMask?: boolean; // Yin Yu, mask pushed up on the head
  officialHat?: string; // the Registrar: black winged court cap (band colour)
  scar?: boolean; // small cheek scar (Hu Lan)
  scraped?: boolean; // the Heavenly Demon (ep11): pale erasure scratches across the face, where Heaven scraped his name
  demonCrown?: string; // the Heavenly Demon / his successor: small black topknot crown with a crimson flame bead
  markRed?: string; // the Seat's mark on the forehead (a thin flame) — Ren after the inheritance
  stubble?: boolean; // Wu Shen
  beads?: string; // ep12: Shaolin prayer beads round the neck (bead colour)
  monkDots?: boolean; // ep12: ordination dots on a shaved head
  wet?: boolean; // ep12: drips from the hem and sleeves (the sea's people)
  blankMask?: string; // ep13: Heaven's Scrapers — a featureless porcelain mask over the face (mask colour)
  halo?: string; // ep13: Heaven's Auditor — a thin ring of light behind the head (ring colour)
  freckles?: boolean; // Lu Jun
  talismans?: boolean; // Lu Jun's paper talismans in the sash
  lips?: string;
  rim?: string;
};

const LookCtx = createContext<Look>(null as unknown as Look);
const useLook = () => useContext(LookCtx);

const LW = 3.2; // lineart width
const ink = {stroke: P.line, strokeWidth: LW, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const};

// ───────────────────────────── hands ─────────────────────────────
const Hand: React.FC<{kind: RenPose['handN']; far?: boolean}> = ({kind, far}) => {
  const L = useLook();
  const fill = L.gloves ? (far ? '#0c0d12' : L.gloves) : far ? L.skinShade : L.skin;
  if (kind === 'fist')
    return (
      <g>
        <path d="M-13,-2 C-16,10 -14,24 -4,28 C6,31 15,26 15,14 L14,0 Z" fill={fill} {...ink} />
        <path d="M-10,10 L10,10 M-9,18 L9,18" stroke={L.skinDeep} strokeWidth={2} />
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
        <path d="M-6,14 Q2,18 10,12" stroke={L.skinDeep} strokeWidth={1.8} fill="none" />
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
      <path d="M-4,26 L-4,36 M3,26 L3,37" stroke={L.skinDeep} strokeWidth={1.6} />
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
  const L = useLook();
  const [a1, a2] = a;
  const theta = rad(a1 + a2);
  // gravity direction expressed in forearm-local coords → the sleeve mouth droops toward the ground
  const down = {x: -Math.sin(theta), y: Math.cos(theta)};
  const sag = 26 * Math.min(1, Math.abs(Math.sin(theta)) + 0.15);
  const w = wind(t, far ? 2.1 : 0.4) * windAmt;
  const dx = down.x * sag - w * 10;
  const dy = down.y * sag * 0.4 + Math.abs(w) * 3;
  const base = far ? L.robeShade : L.robe;
  const shade = far ? L.robeDeep : L.robeShade;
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
          stroke={L.robeDeep}
          strokeWidth={5}
          fill="none"
        />
        <path d="M-4,10 Q-6,40 -2,78" stroke={L.robeHi} strokeWidth={2} opacity={far ? 0.2 : 0.55} fill="none" />
      </g>
    </g>
  );
};

// ───────────────────────────── eyes ─────────────────────────────
const Eye: React.FC<{cx: number; cy: number; s: number; far?: boolean; pose: RenPose}> = ({cx, cy, s, far, pose}) => {
  const L = useLook();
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
        <ellipse cx={px} cy={2} rx={w * 1.9} ry={18} fill={`url(#${L.id}EyeGlow)`} opacity={pose.eyeGlow} />
      )}
      <g transform={`scale(1,${open})`}>
        <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 Q${w - 1},8 ${w - 4},12 Q0,17 ${-w + 3},11 Q${-w},4 ${-w},-6 Z`} fill="#fbf8f2" />
        <clipPath id={`${L.id}eyeclip${far ? 'f' : 'n'}`}>
          <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 Q${w - 1},8 ${w - 4},12 Q0,17 ${-w + 3},11 Q${-w},4 ${-w},-6 Z`} />
        </clipPath>
        <g clipPath={`url(#${L.id}eyeclip${far ? 'f' : 'n'})`}>
          <ellipse cx={px} cy={2} rx={far ? 7.5 : 9.5} ry={13} fill={`url(#${L.id}Iris)`} />
          <ellipse cx={px} cy={3} rx={far ? 3.6 : 4.6} ry={7} fill={L.hairShade} />
          <path d={`M${-w},-6 Q0,${-13 + lidTilt} ${w},-7 L${w},-1 Q0,-6 ${-w},0 Z`} fill={L.skinShade} opacity={0.5} />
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
      <path d={`M${-w + 4},${12 * open} Q0,${16 * open} ${w - 5},${12 * open}`} stroke={L.skinDeep} strokeWidth={1.6} fill="none" />
    </g>
  );
};

// ───────────────────────────── head ─────────────────────────────
const BANGS: Record<Look['hairStyle'], [number, number, number, number, number, boolean][]> = {
  lowTail: [],
  highTail: [
    [-56, -34, -52, 16, 0.1, false],
    [-40, -16, -34, -8, 0.7, false],
    [12, 32, 30, -12, 2.3, false],
    [28, 52, 52, 6, 3.1, false],
  ],
  loose: [
    [-56, -26, -54, 34, 0.2, false],
    [-30, -6, -20, -22, 1.0, false],
    [6, 26, 22, -24, 2.0, false],
    [24, 54, 54, 30, 3.0, false],
  ],
  messy: [
    [-56, -36, -60, -6, 0.1, false],
    [-44, -20, -40, 4, 0.6, false],
    [-30, -6, -18, -10, 1.1, false],
    [-14, 8, -2, 2, 1.7, false],
    [0, 20, 16, -14, 2.2, false],
    [14, 36, 30, -2, 2.8, false],
    [30, 52, 54, -12, 3.6, false],
  ],
  tiedBack: [[8, 26, 30, 6, 2.0, false]],
  bald: [],
  buns: [
    [-52, -24, -40, -22, 0.2, false],
    [-26, 4, -10, -24, 1.0, false],
    [2, 30, 18, -24, 1.8, false],
    [28, 54, 46, -18, 2.6, false],
  ],
  swept: [
    [-56, -30, -62, 6, 0.1, false],
    [-36, -10, -46, -6, 0.6, false],
    [-14, 10, -26, -4, 1.2, false],
    [6, 30, -6, -12, 1.8, false],
    [26, 52, 18, -16, 2.6, false],
  ],
};

const Head: React.FC<{pose: RenPose; t: number; windAmt: number}> = ({pose, t, windAmt}) => {
  const L = useLook();
  const woman = L.build === 'woman';
  // bangs: [baseL, baseR, tipX, tipY, phase, isStreak]
  const renBangs: [number, number, number, number, number, boolean][] = [
    [-54, -34, -50, 8, 0.1, false],
    [-44, -22, -34, -2, 0.6, false],
    [-30, -8, -22, 6, 1.1, false],
    [-14, 6, -4, -6, 1.7, false],
    [-2, 16, 8, 2, 2.2, true],
    [10, 30, 22, -8, 2.8, false],
    [22, 44, 36, 0, 3.3, false],
    [34, 52, 50, -10, 3.9, false],
  ];
  const bangs = L.hairStyle === 'lowTail' ? renBangs : BANGS[L.hairStyle];
  const sway = (ph: number) => wind(t, ph) * windAmt;
  const brow = pose.brow;
  const mouthOpen = pose.mouth;
  return (
    <g>
      {L.halo && (
        <g>
          <circle cx={4} cy={-46} r={104} fill={L.halo} opacity={0.1 + 0.04 * Math.sin(t * 1.6)} />
          <circle cx={4} cy={-46} r={98} fill="none" stroke={L.halo} strokeWidth={5} opacity={0.85} />
          <circle cx={4} cy={-46} r={88} fill="none" stroke={L.halo} strokeWidth={1.6} opacity={0.5} strokeDasharray="4 10" transform={`rotate(${t * 12},4,-46)`} />
        </g>
      )}
      {/* back hair mass */}
      {L.hairStyle === 'bald' ? (
        <path d="M-54,-30 C-58,-72 -30,-98 4,-98 C40,-98 60,-72 54,-30 C52,-6 48,10 44,22 L-46,26 C-54,6 -56,-10 -54,-30 Z" fill={L.skin} {...ink} />
      ) : (
      <path
        d={L.hairStyle === 'loose' || L.hairStyle === 'highTail'
          ? `M-60,-30 C-64,-70 -30,-98 4,-98 C42,-98 66,-70 60,-30 C60,10 ${58 + sway(0.5) * -4},60 ${54 + sway(0.5) * -8},96 L-58,100 C-64,60 -64,10 -60,-30 Z`
          : `M-58,-30 C-62,-70 -30,-96 4,-96 C40,-96 64,-70 58,-30 C56,-2 50,14 ${46 + sway(0.5) * -3},30 L-50,40 C-58,20 -60,-6 -58,-30 Z`}
        fill={L.hair}
        {...ink}
      />
      )}
      {/* face */}
      <path d="M-42,-30 C-45,4 -35,30 -10,48 Q4,58 17,51 C35,39 45,12 46,-28 Z" fill={L.skin} {...ink} />
      {/* cel shadows: under bangs + near cheek */}
      <path d="M-42,-30 L46,-28 L46,-12 C32,-2 14,-14 -4,-8 C-20,-2 -34,-10 -42,-8 Z" fill={L.skinShade} opacity={0.75} />
      <path d="M-42,-8 C-45,10 -36,28 -18,42 C-30,24 -34,8 -36,-4 Z" fill={L.skinShade} opacity={0.8} />
      {/* ear */}
      <path d="M-42,-6 C-54,-10 -56,10 -44,16" fill={L.skin} {...ink} strokeWidth={2.6} />
      <path d="M-46,-2 C-50,2 -49,8 -45,10" stroke={L.skinDeep} strokeWidth={1.6} fill="none" />
      {/* blush when calm */}
      <ellipse cx={-22} cy={22} rx={8} ry={3} fill="#e89a8a" opacity={0.25} />
      {/* eyes */}
      <Eye cx={-12} cy={4} s={1} pose={pose} />
      <Eye cx={26} cy={3} s={0.95} far pose={pose} />
      {/* brows */}
      <path d={`M-28,${-16 + brow * 1} Q-16,${-22 - brow * 2} -2,${-18 + brow * -3 + (brow < 0 ? 5 * -brow : 0)}`} stroke={P.line} strokeWidth={3.4} fill="none" strokeLinecap="round" />
      <path d={`M15,${-19 + (brow < 0 ? 5 * -brow : 0)} Q26,${-24 - brow * 2} 36,${-19 + brow}`} stroke={P.line} strokeWidth={3} fill="none" strokeLinecap="round" />
      {/* nose */}
      <path d="M13,14 L16,21 L11,22" stroke={L.skinDeep} strokeWidth={2} fill="none" strokeLinejoin="round" />
      {/* mouth */}
      {mouthOpen < 0.12 ? (
        <path d={`M1,35 Q8,${37.5 - Math.abs(brow) * 4} 15,34`} stroke={L.lips ?? P.line} strokeWidth={woman ? 3 : 2.6} fill="none" strokeLinecap="round" />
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
            fill={streak && L.streak ? L.streak : L.hair}
            {...ink}
            strokeWidth={2.6}
          />
        );
      })}
      {/* hair top cap over the bang roots */}
      {L.hairStyle === 'messy' ? (
        <path d="M-62,-30 L-76,-44 L-62,-56 L-74,-76 L-50,-80 L-50,-102 L-26,-94 L-14,-116 L4,-100 L22,-118 L30,-98 L54,-106 L52,-84 L74,-78 L62,-60 L76,-44 L58,-34 C40,-58 -36,-60 -62,-30 Z" fill={L.hair} {...ink} />
      ) : L.hairStyle === 'tiedBack' ? (
        <path d="M-60,-30 C-66,-64 -50,-90 -20,-98 C10,-104 46,-96 60,-70 C64,-56 62,-44 58,-34 C40,-74 -30,-78 -60,-30 Z" fill={L.hair} {...ink} />
      ) : L.hairStyle === 'bald' ? (
        <g>
          <path d="M-56,-30 C-60,-70 -30,-98 4,-98 C40,-98 62,-70 56,-30 C40,-50 -36,-52 -56,-30 Z" fill={L.skin} {...ink} />
          <path d="M-30,-82 Q-14,-92 6,-92" stroke="#ffffff" strokeWidth={5} strokeLinecap="round" fill="none" opacity={0.55} />
          {L.monkDots && [[-16, -70], [0, -74], [16, -70], [-8, -58], [8, -58]].map(([dx, dy], i) => <circle key={i} cx={dx} cy={dy} r={3} fill={L.skinDeep} />)}
        </g>
      ) : L.hairStyle === 'lowTail' ? (
        <path d="M-60,-34 C-66,-64 -50,-92 -20,-100 C-4,-104 14,-104 28,-99 C48,-92 62,-74 62,-56 C62,-46 60,-40 58,-34 C40,-58 -36,-60 -60,-34 Z" fill={L.hair} {...ink} />
      ) : (
        <path d="M-60,-34 C-66,-66 -40,-100 2,-102 C44,-102 66,-70 58,-34 C40,-58 -36,-60 -60,-34 Z" fill={L.hair} {...ink} />
      )}
      {(L.hairStyle === 'loose' || L.hairStyle === 'highTail') && <path d="M2,-100 C0,-84 -2,-72 -4,-60" stroke={L.hairShade} strokeWidth={2.4} fill="none" />}
      {/* angel-ring highlight + moon rim */}
      {L.hairStyle !== 'bald' && (<>
      <g stroke={L.hairHi} strokeWidth={5} strokeLinecap="round" fill="none" opacity={0.95}>
        <path d="M-34,-74 Q-26,-82 -16,-84" />
        <path d="M-4,-88 Q6,-90 16,-88" />
        <path d="M28,-84 Q36,-80 42,-72" />
      </g>
      <path d="M40,-92 C58,-80 64,-56 58,-30" stroke="#8fa6e8" strokeWidth={2.4} fill="none" opacity={0.8} />
      </>)}
      {/* side locks */}
      {L.hairStyle !== 'tiedBack' && L.hairStyle !== 'buns' && L.hairStyle !== 'bald' && (
      <g>
      <path d={`M-58,-36 C-62,0 ${-58 - sway(4.2) * 6},26 ${-52 - sway(4.2) * 9},48 C-48,24 -48,0 -46,-30 Z`} fill={L.hair} {...ink} strokeWidth={2.6} />
      <path d={`M54,-38 C58,-6 ${56 - sway(4.8) * 5},18 ${52 - sway(4.8) * 8},38 C46,16 46,-8 44,-30 Z`} fill={L.hair} {...ink} strokeWidth={2.6} />
      </g>
      )}
      {/* head extras */}
      {L.hairStyle === 'buns' &&
        [-34, 36].map((bx, i) => (
          <g key={i}>
            <circle cx={bx} cy={-96} r={22} fill={L.hair} {...ink} />
            <path d={`M${bx - 16},-84 q16,10 32,0`} stroke={L.rope} strokeWidth={5} fill="none" />
            <path d={`M${bx + 10},-80 q${8 - sway(i) * 6},18 ${4 - sway(i) * 10},34`} stroke={L.rope} strokeWidth={4} fill="none" strokeLinecap="round" />
          </g>
        ))}
      {L.hairStyle === 'tiedBack' && <ellipse cx={-34} cy={-88} rx={18} ry={14} fill={L.hair} {...ink} />}
      {L.headband && (
        <g>
          <path d="M-62,-52 Q0,-74 62,-56 L60,-44 Q0,-62 -60,-40 Z" fill={L.headband} {...ink} strokeWidth={2.4} />
          <path d={`M-58,-46 q${-20 - sway(1) * 10},10 ${-36 - sway(1) * 20},${30}`} stroke={L.headband} strokeWidth={8} fill="none" strokeLinecap="round" />
        </g>
      )}
      {L.hairpin && (
        <g>
          <path d="M-46,-96 L-6,-118" stroke={L.hairpin} strokeWidth={5} strokeLinecap="round" />
          <circle cx={-4} cy={-119} r={6} fill={L.hairpin} {...ink} strokeWidth={2} />
        </g>
      )}
      {L.foxMask && (
        <g transform="translate(36,-98) rotate(28)">
          <path d="M-30,0 L-26,-30 L-10,-12 L10,-12 L26,-30 L30,0 C28,20 12,34 0,36 C-12,34 -28,20 -30,0 Z" fill="#f4f1ea" {...ink} strokeWidth={2.6} />
          <path d="M-18,4 Q-10,0 -4,6 M4,6 Q10,0 18,4" stroke="#c2311f" strokeWidth={3} fill="none" />
          <path d="M-24,-20 L-14,-8 M24,-20 L14,-8" stroke="#c2311f" strokeWidth={2.4} />
          <path d="M-6,24 Q0,28 6,24" stroke={P.line} strokeWidth={2} fill="none" />
        </g>
      )}
      {L.officialHat && (
        <g>
          <path d="M-54,-84 C-56,-112 -40,-128 0,-130 C40,-128 56,-112 54,-84 Z" fill="#14141c" {...ink} strokeWidth={2.6} />
          <path d="M-30,-128 C-28,-150 28,-150 30,-128 Z" fill="#1c1c26" {...ink} strokeWidth={2.4} />
          <path d="M-54,-90 L54,-90" stroke={L.officialHat} strokeWidth={6} />
          <path d={`M-50,-106 L-150,${-110 + sway(2.2) * 3} L-150,${-100 + sway(2.2) * 3} L-50,-98 Z`} fill="#14141c" {...ink} strokeWidth={2} />
          <path d={`M50,-106 L150,${-110 - sway(2.2) * 3} L150,${-100 - sway(2.2) * 3} L50,-98 Z`} fill="#14141c" {...ink} strokeWidth={2} />
          <circle cx={0} cy={-112} r={6} fill={L.officialHat} {...ink} strokeWidth={1.6} />
        </g>
      )}
      {L.scar && <path d="M30,14 L38,22" stroke="#b05a5a" strokeWidth={2.4} strokeLinecap="round" />}
      {L.demonCrown && (
        <g>
          <path d="M-22,-112 L-26,-140 L-10,-128 L0,-148 L10,-128 L26,-140 L22,-112 Z" fill="#14090c" {...ink} strokeWidth={2.4} />
          <path d="M0,-140 C5,-132 5,-126 0,-122 C-5,-126 -5,-132 0,-140 Z" fill={L.demonCrown} opacity={0.75 + 0.25 * Math.sin(sway(3) * 3)} />
          <path d="M-30,-110 L30,-110" stroke={L.demonCrown} strokeWidth={4} />
        </g>
      )}
      {L.markRed && <path d="M0,-58 C4,-50 4,-44 0,-38 C-4,-44 -4,-50 0,-58 Z" fill={L.markRed} stroke="#3a0a12" strokeWidth={1.4} />}
      {L.scraped && (
        <g stroke="#f4ece2" strokeLinecap="round" opacity={0.55}>
          <path d="M-52,-30 L44,-40" strokeWidth={5} />
          <path d="M-46,-14 L50,-22" strokeWidth={3} />
          <path d="M-40,30 L40,22" strokeWidth={4} />
          <path d="M-30,44 L20,40" strokeWidth={2.5} />
        </g>
      )}
      {L.blankMask && (
        <g>
          <path d="M-50,-62 C-52,-86 -26,-96 4,-96 C34,-96 56,-86 54,-62 C56,-20 50,22 30,46 C18,58 -10,60 -24,48 C-44,28 -52,-14 -50,-62 Z" fill={L.blankMask} {...ink} strokeWidth={2.8} />
          <path d="M-30,-8 Q-18,-14 -8,-8 M12,-8 Q24,-14 36,-8" stroke="#00000055" strokeWidth={2.4} fill="none" />
          <path d="M4,-92 C2,-50 8,-10 2,52" stroke="#b8b0a4" strokeWidth={2} fill="none" opacity={0.7} />
        </g>
      )}
      {L.freckles && (
        <g fill="#b9715a" opacity={0.7}>
          {[[-24, 14], [-18, 18], [-28, 20], [26, 14], [32, 18]].map(([fx, fy], i) => (
            <circle key={i} cx={fx} cy={fy} r={1.6} />
          ))}
        </g>
      )}
      {L.stubble && <path d="M-34,26 C-24,44 -4,54 16,50 C30,42 38,30 42,14" stroke="#6b6770" strokeWidth={6} fill="none" opacity={0.45} strokeDasharray="2 3" />}
      {woman && (
        <g stroke={P.line} strokeWidth={2.4} strokeLinecap="round">
          <path d="M-27,-1 L-33,-6 M-26,4 L-32,2" />
          <path d="M37,-3 L42,-8" />
        </g>
      )}
    </g>
  );
};

// ───────────────────────────── full body ─────────────────────────────
export const BUILD_SCALE: Record<NonNullable<Look['build']>, number> = {boy: 1, man: 1.06, woman: 0.98, child: 0.62, elder: 1.02};
const HEAD_SCALE: Record<NonNullable<Look['build']>, number> = {boy: 1, man: 1, woman: 0.98, child: 1.38, elder: 1};

export const Person: React.FC<{
  look: Look;
  pose: RenPose;
  t: number; // character time in seconds (already stepped on twos by the caller)
  windAmt?: number;
  x: number;
  y: number;
  scale?: number;
  flip?: boolean;
  flameN?: number; // palm-flame intensity on the near hand 0..1 (drawn by <PalmFlame/> in the scene)
}> = (props) => (
  <LookCtx.Provider value={props.look}>
    <PersonInner {...props} />
  </LookCtx.Provider>
);

const PersonInner: React.FC<{
  look: Look;
  pose: RenPose;
  t: number;
  windAmt?: number;
  x: number;
  y: number;
  scale?: number;
  flip?: boolean;
}> = ({pose, t, windAmt = 1, x, y, scale: sc = 1, flip}) => {
  const L = useLook();
  const build = L.build ?? 'boy';
  const scale = sc * BUILD_SCALE[build];
  const hs = HEAD_SCALE[build];
  const narrow = build === 'woman' ? 0.88 : build === 'man' ? 1.08 : 1;
  const st = pose.stance ?? 0;
  const w = (ph: number) => wind(t, ph) * windAmt;
  const breath = Math.sin(t * 2.2) * 0.012;
  const cy = crouchDy(pose.crouch);
  const tail = w(0.9);
  const flap = w(1.6);
  const hem = w(2.4);
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -scale : scale},${scale})`}>
      <defs>
        <radialGradient id={`${L.id}Iris`} cx="50%" cy="30%" r="70%">
          <stop offset="0%" stopColor={P.amberHot} />
          <stop offset="45%" stopColor={L.iris} />
          <stop offset="100%" stopColor={L.irisDeep} />
        </radialGradient>
        <radialGradient id={`${L.id}EyeGlow`}>
          <stop offset="0%" stopColor={P.amber} stopOpacity={0.9} />
          <stop offset="100%" stopColor={P.amber} stopOpacity={0} />
        </radialGradient>
      </defs>
      {/* contact shadow */}
      <ellipse cx={4} cy={2} rx={110} ry={14} fill="#000" opacity={0.45} />
      {/* legs + shoes */}
      <g transform={`translate(0,0)`}>
        <path d={`M-40,${-84 + cy} L${-38 - pose.crouch * 14 - st * 70},-14 L${-12 - st * 70},-14 L-10,${-84 + cy} Z`} fill={L.pants} {...ink} />
        <path d={`M8,${-84 + cy} L${12 + pose.crouch * 16 + st * 80},-14 L${38 + st * 80},-14 L36,${-84 + cy} Z`} fill={L.pants} {...ink} />
        <path d={`M${-46 - pose.crouch * 14 - st * 70},-2 C${-48 - st * 70},-16 ${-12 - st * 70},-20 ${-6 - st * 70},-8 C${-6 - st * 70},0 ${-40 - st * 70},4 ${-46 - pose.crouch * 14 - st * 70},-2 Z`} fill={L.shoe} {...ink} />
        <path d={`M${8 + st * 80},-8 C${12 + st * 80},-22 ${52 + st * 80},-18 ${56 + pose.crouch * 16 + st * 80},-4 C${52 + st * 80},3 ${12 + st * 80},3 ${8 + st * 80},-8 Z`} fill={L.shoe} {...ink} />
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
          fill={L.robeShade}
          {...ink}
        />
        {/* skirt */}
        <path
          d={`M-48,-335 C-60,-250 ${-74 - st * 30},-150 ${-84 + hem * 10 - st * 60},-72
              Q${-44 + hem * 6},${-58 + hem * 3} 0,-66 Q40,-62 ${88 + hem * 4 + st * 70},-74
              C${76 + st * 40},-160 60,-250 48,-335 Z`}
          fill={L.robe}
          {...ink}
        />
        <path d={`M-48,-335 C-60,-250 ${-74 - st * 30},-150 ${-84 + hem * 10 - st * 60},-72 Q${-50 + hem * 6},-60 -20,-64 C-28,-160 -26,-260 -20,-335 Z`} fill={L.robeShade} opacity={0.85} />
        <path d="M6,-320 C10,-240 18,-150 26,-70" stroke={L.robeDeep} strokeWidth={2.4} fill="none" />
        <path d={`M44,-300 C56,-220 66,-150 ${80 + hem * 4},-80`} stroke={L.robeHi} strokeWidth={2.4} fill="none" opacity={0.7} />
        {/* upper body pivots at the waist */}
        <g transform={`rotate(${pose.lean} ${WAIST.x} ${WAIST.y})`}>
          {/* sword on the back (Hu Lan) */}
          {L.swordBack && (
            <g transform="rotate(-38 0 -420)">
              <rect x={-9} y={-640} width={18} height={330} rx={6} fill={L.swordBack} {...ink} />
              <rect x={-20} y={-650} width={40} height={10} rx={3} fill="#c9a44a" {...ink} strokeWidth={2} />
              <rect x={-6} y={-700} width={12} height={52} rx={3} fill="#2a1a14" {...ink} strokeWidth={2} />
              <path d="M0,-700 q-14,20 -6,44" stroke="#c2311f" strokeWidth={4} fill="none" />
            </g>
          )}
          {/* long loose hair down the back */}
          {L.hairStyle === 'loose' && (
            <g transform={`translate(${4 + pose.headTilt * 0.4},-560)`}>
              <path
                d={`M-62,-20 C-70,60 ${-74 + tail * 14},160 ${-66 + tail * 26},${250 + tail * 6} L${-20 + tail * 20},${262} C${-10 + tail * 8},170 40,80 58,-20 Z`}
                fill={L.hair}
                {...ink}
              />
              <path d={`M-40,40 C-46,120 ${-48 + tail * 14},190 ${-40 + tail * 22},240`} stroke={L.hairHi} strokeWidth={3} fill="none" opacity={0.6} />
            </g>
          )}
          {/* high ponytail from the crown (Hu Lan) */}
          {L.hairStyle === 'highTail' && (
            <g transform={`translate(${4 + pose.headTilt * 0.4},-560)`}>
              <path
                d={`M-20,-96 C-60,-110 ${-96 + tail * 20},-70 ${-110 + tail * 40},${10 + tail * 10}
                    C${-118 + tail * 50},${80} ${-100 + tail * 60},${140} ${-92 + tail * 70},${190 + tail * 8}
                    C${-80 + tail * 40},${120} ${-70 + tail * 26},${50} -60,-20 C-50,-60 -34,-78 0,-84 Z`}
                fill={L.hair}
                {...ink}
              />
              <path d={`M-86,-40 C${-96 + tail * 30},30 ${-94 + tail * 44},90 ${-88 + tail * 56},150`} stroke={L.hairHi} strokeWidth={3} fill="none" opacity={0.6} />
              <rect x={-30} y={-104} width={22} height={14} rx={4} fill={L.hairpin ?? L.rope} transform="rotate(-20 -20 -96)" {...ink} strokeWidth={2} />
            </g>
          )}
          {/* low ponytail behind the head */}
          {L.hairStyle === 'lowTail' && (
          <g transform={`translate(${4 + pose.headTilt * 0.4},-560)`}>
            <path
              d={`M-36,18 C-52,40 ${-66 + tail * 22},70 ${-86 + tail * 34},${96 + tail * 6}
                  C${-74 + tail * 26},${92 + tail * 4} ${-60 + tail * 18},${80} ${-52 + tail * 10},${64}
                  C${-58 + tail * 16},${92} ${-70 + tail * 26},${110} ${-76 + tail * 30},${124 + tail * 4}
                  C-46,96 -30,60 -20,24 Z`}
              fill={L.hair}
              {...ink}
            />
            <rect x={-42} y={14} width={20} height={12} rx={3} fill={L.rope} transform="rotate(-30 -32 20)" {...ink} strokeWidth={2} />
          </g>
          )}
          {/* torso */}
          <g transform={`translate(0,-335) scale(${narrow},${1 + breath}) translate(0,335)`}>
            <path d="M-48,-502 C-62,-498 -68,-482 -64,-462 C-60,-420 -56,-380 -50,-335 L50,-335 C54,-380 58,-420 60,-462 C62,-482 58,-498 44,-504 C18,-514 -22,-514 -48,-502 Z" fill={L.robe} {...ink} />
            <path d="M-30,-470 C-26,-430 -22,-390 -16,-350 M30,-470 C28,-430 24,-392 20,-352" stroke={L.robeDeep} strokeWidth={2} fill="none" opacity={0.7} />
            <path d="M-48,-502 C-62,-498 -68,-482 -64,-462 C-60,-420 -56,-380 -50,-335 L-14,-335 C-20,-380 -24,-440 -18,-506 C-30,-508 -40,-506 -48,-502 Z" fill={L.robeShade} opacity={0.85} />
            <path d="M52,-486 C58,-440 56,-380 50,-338" stroke="#a9b8ea" strokeWidth={2.4} fill="none" opacity={0.75} />
            {/* neck */}
            <path d="M-14,-520 L-12,-488 L14,-488 L14,-520 Z" fill={L.skinShade} {...ink} strokeWidth={2.4} />
            {/* cross collar: inner white V + dark lapels */}
            <path d="M-24,-500 L4,-414 L28,-502 Z" fill={L.inner} />
            <path d="M-24,-500 L4,-414 L-6,-500 Z" fill={L.innerShade} />
            <path d="M-30,-503 L-16,-504 L10,-404 L0,-398 Z" fill={L.robeDeep} {...ink} strokeWidth={2.4} />
            <path d="M32,-505 L20,-505 L4,-426 L12,-420 Z" fill={L.robeDeep} {...ink} strokeWidth={2.4} />
            {/* rope belt + knot + hanging ends */}
            <path d="M-52,-350 Q0,-340 52,-352 L52,-332 Q0,-320 -52,-330 Z" fill={L.rope} {...ink} strokeWidth={2.6} />
            {[-40, -26, -12, 2, 16, 30, 44].map((bx) => (
              <path key={bx} d={`M${bx},-348 L${bx + 6},-330`} stroke={L.ropeShade} strokeWidth={2} />
            ))}
            <path
              d={`M-14,-334 C${-18 + flap * 6},-300 ${-20 + flap * 14},-280 ${-16 + flap * 22},-252`}
              stroke={L.rope}
              strokeWidth={6}
              fill="none"
              strokeLinecap="round"
            />
            <path
              d={`M-6,-334 C${-4 + flap * 4},-306 ${-4 + flap * 10},-288 ${0 + flap * 16},-266`}
              stroke={L.ropeShade}
              strokeWidth={6}
              fill="none"
              strokeLinecap="round"
            />
            <circle cx={-10} cy={-338} r={9} fill={L.rope} {...ink} strokeWidth={2.4} />
            {L.talismans &&
              [-40, -28, 26, 38].map((tx, i) => (
                <g key={i} transform={`translate(${tx},-336) rotate(${(i % 2 ? 8 : -8) + flap * 6})`}>
                  <rect x={-6} y={0} width={12} height={46} fill="#f2d65a" {...ink} strokeWidth={1.8} />
                  <path d="M-2,8 l4,8 l-4,8 l4,8" stroke="#c2311f" strokeWidth={1.8} fill="none" />
                </g>
              ))}
          </g>
          {/* white fur collar (Feng Tai) */}
          {L.furCollar && (
            <path
              d="M-70,-470 C-80,-500 -60,-526 -36,-520 C-30,-536 -6,-540 6,-528 C18,-540 42,-536 46,-520 C70,-526 84,-500 72,-470 C60,-480 52,-470 40,-482 C28,-468 16,-478 4,-468 C-8,-478 -20,-468 -32,-480 C-44,-468 -56,-480 -70,-470 Z"
              fill={L.furCollar}
              {...ink}
            />
          )}
          {/* prayer beads (ep12) */}
          {L.beads && (
            <g>
              {Array.from({length: 15}, (_, i) => {
                const a = Math.PI * (0.08 + (0.84 * i) / 14);
                return <circle key={i} cx={Math.cos(a) * -70} cy={-500 + Math.sin(a) * 120} r={10} fill={L.beads} {...ink} strokeWidth={2} />;
              })}
              <path d="M0,-380 l-10,30 l20,0 Z" fill="#c8932c" {...ink} strokeWidth={2} />
            </g>
          )}
          {L.wet && (
            <g fill="#9fdcff" opacity={0.75}>
              {[[-60, -300, 0.0], [40, -260, 0.7], [-20, -120, 1.4], [70, -60, 2.1]].map(([wx, wy, ph], i) => {
                const k = ((t * 0.6 + ph) % 1);
                return <ellipse key={i} cx={wx} cy={wy + k * 60} rx={4} ry={7} opacity={1 - k} />;
              })}
            </g>
          )}
          {/* straw rain cape (Wu Shen) */}
          {L.strawCape && (
            <g>
              <path d={`M-84,-380 C-90,-440 -60,-510 0,-516 C60,-510 92,-440 88,-380 L${70 + flap * 6},-360 L50,-376 L30,-356 L10,-374 L-10,-354 L-30,-374 L-50,-356 L${-70 + flap * 8},-372 Z`} fill="#a88a4e" {...ink} />
              {[-60, -40, -20, 0, 20, 40, 60].map((sx) => (
                <path key={sx} d={`M${sx * 0.5},-500 L${sx},-372`} stroke="#7a6232" strokeWidth={2} />
              ))}
            </g>
          )}
          {/* head (tilts around the neck) */}
          <g transform={`translate(4,-560) rotate(${pose.headTilt} 0 40) translate(0,40) scale(${hs}) translate(0,-40)`}>
            <Head pose={pose} t={t} windAmt={windAmt} />
          </g>
          <Arm sh={SH_N} a={pose.armN} hand={pose.handN} t={t} windAmt={windAmt} />
        </g>
      </g>
    </g>
  );
};

/** Ren = Person with Ren's look (kept for the scenes written before the cast existed). */
export const Ren: React.FC<Omit<React.ComponentProps<typeof Person>, 'look'>> = (p) => <Person look={REN_LOOK} {...p} />;

export const REN_LOOK: Look = {
  id: 'ren',
  skin: P.skin, skinShade: P.skinShade, skinDeep: P.skinDeep,
  hair: P.hair, hairShade: P.hairShade, hairHi: P.hairHi, streak: P.streak,
  iris: P.iris, irisDeep: P.irisDeep,
  robe: P.robe, robeShade: P.robeShade, robeDeep: P.robeDeep, robeHi: P.robeHi,
  inner: P.inner, innerShade: P.innerShade, rope: P.rope, ropeShade: P.ropeShade,
  pants: P.pants, shoe: P.shoe,
  hairStyle: 'lowTail',
  build: 'boy',
};
export const REN_IDLE = IDLE;
export type PersonPose = RenPose;
