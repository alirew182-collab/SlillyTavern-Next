import React from 'react';
import {P} from '../lib/palette';
import {rand} from '../lib/anim';

/** Ep11 sets: the Gap in Heaven's Ledger (the Forgotten Seat) and the Hidden Flame sanctuary. */
const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

/** A dark Keeper's lamp: black flame with a crimson rim (the colour of the Seat). */
export const BlackFlame: React.FC<{x: number; y: number; s?: number; t: number; seed?: number}> = ({x, y, s = 1, t, seed = 0}) => {
  const fl = 1 + 0.08 * Math.sin(t * 7 + seed) + 0.05 * Math.sin(t * 13 + seed * 2);
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <circle cx={0} cy={-18} r={30} fill="#ff2a4a" opacity={0.18 + 0.06 * Math.sin(t * 3 + seed)} />
      <path d="M-22,0 L22,0 L16,14 L-16,14 Z" fill="#2a1a1e" stroke="#000" strokeWidth={3} />
      <g transform={`scale(1,${fl})`}>
        <path d="M0,-46 C10,-30 12,-14 0,-2 C-12,-14 -10,-30 0,-46 Z" fill="#ff2a4a" />
        <path d="M0,-36 C6,-24 7,-14 0,-6 C-7,-14 -6,-24 0,-36 Z" fill="#0a0406" />
      </g>
    </g>
  );
};

/** The Gap: where Heaven files what it has scraped out. Pale torn paper to the horizon, ruled ledger columns with
 *  their entries erased, drifting scraps, and one black seat on a low dais. lit = the seat's own lamp (0..1). */
export const GapVoid: React.FC<{t: number; lit?: number}> = ({t, lit = 0}) =>
  svg(
    <>
      <defs>
        <radialGradient id="gapSky" cx="50%" cy="40%" r="70%">
          <stop offset="0%" stopColor="#e9e2d4" />
          <stop offset="60%" stopColor="#b9b0a2" />
          <stop offset="100%" stopColor="#4a4640" />
        </radialGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#gapSky)" />
      {/* ledger columns receding — every entry scraped */}
      {Array.from({length: 26}, (_, i) => {
        const x = -600 + i * 130;
        return (
          <g key={i} opacity={0.5}>
            <line x1={x} y1={60} x2={x} y2={840} stroke="#8a7e6c" strokeWidth={2} />
            {Array.from({length: 9}, (_, j) => {
              const y = 110 + j * 80 + rand(i * 9 + j) * 20;
              const w = 40 + rand(i * 3 + j * 7) * 60;
              return <rect key={j} x={x + 18} y={y} width={w} height={10} rx={4} fill="#f6f0e4" opacity={0.7} />;
            })}
          </g>
        );
      })}
      {/* deep gouges: the one line scraped so many times the paper wore through */}
      <path d="M-700,430 C-100,410 500,450 960,436 C1500,420 2100,452 2620,430 L2620,470 C2100,492 1500,462 960,478 C500,492 -100,452 -700,472 Z" fill="#2a2620" opacity={0.85} />
      <path d="M-700,436 C-100,418 500,456 960,444 C1500,428 2100,458 2620,438" stroke="#ff2a4a" strokeWidth={2} fill="none" opacity={0.25 + 0.35 * lit} />
      {/* drifting scraps */}
      {Array.from({length: 22}, (_, i) => {
        const ph = (t * 0.05 + rand(i * 5)) % 1;
        const x = -500 + rand(i * 11) * 2900 + Math.sin(t * 0.6 + i) * 40;
        const y = 1000 - ph * 1100;
        return (
          <g key={i} transform={`translate(${x},${y}) rotate(${(t * 30 + i * 47) % 360})`} opacity={0.65 * Math.sin(ph * Math.PI)}>
            <rect x={-14} y={-10} width={28} height={20} fill="#f6f0e4" stroke="#8a7e6c" strokeWidth={1.5} />
            <line x1={-8} y1={-2} x2={8} y2={-2} stroke="#8a7e6c" strokeWidth={1.5} />
          </g>
        );
      })}
      {/* the Seat */}
      <g transform="translate(1340,880)">
        <path d="M-260,0 L-220,-60 L220,-60 L260,0 Z" fill="#3a3430" stroke={P.line} strokeWidth={4} />
        <path d="M-220,-60 L-200,-100 L200,-100 L220,-60 Z" fill="#4a4440" stroke={P.line} strokeWidth={4} />
        <path d="M-110,-100 L-120,-420 Q0,-470 120,-420 L110,-100 Z" fill="#14090c" stroke={P.line} strokeWidth={5} />
        <path d="M-150,-100 L-150,-230 L-110,-230 L-110,-100 Z M150,-100 L150,-230 L110,-230 L110,-100 Z" fill="#1e1216" stroke={P.line} strokeWidth={4} />
        <path d="M-80,-400 Q0,-430 80,-400" stroke="#ff2a4a" strokeWidth={3} fill="none" opacity={0.5 + 0.5 * lit} />
        {/* the name plate, scraped blank */}
        <rect x={-60} y={-360} width={120} height={44} fill="#e9e2d4" stroke={P.line} strokeWidth={3} />
        <path d="M-50,-346 L50,-350 M-46,-332 L48,-328" stroke="#b9b0a2" strokeWidth={5} />
        {lit > 0 && <BlackFlame x={0} y={-112} s={1.3} t={t} seed={3} />}
      </g>
    </>,
  );

export const GapFloor: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#8e877a" />
      <rect x={-700} y={870} width={3320} height={8} fill="#5a544a" />
      {Array.from({length: 12}, (_, i) => (
        <rect key={i} x={-600 + rand(i * 7) * 2900} y={900 + rand(i * 3) * 150} width={60 + rand(i) * 120} height={6} rx={3} fill="#f6f0e4" opacity={0.25 + 0.1 * Math.sin(t + i)} />
      ))}
    </>,
  );

/** The Hidden Flame sanctuary: a cave cut into the mountain three hundred years ago; black lamps on every ledge.
 *  lit = how many of them are burning (the sect surfacing). */
export const Sanctuary: React.FC<{t: number; lit?: number}> = ({t, lit = 1}) =>
  svg(
    <>
      <rect x={-700} y={0} width={3320} height={1080} fill="#120a10" />
      <ellipse cx={960} cy={520} rx={760} ry={480} fill="#ff2a4a" opacity={0.1 * lit + 0.03 * Math.sin(t * 1.3)} />
      {[0, 1, 2, 3, 4].map((k) => {
        const s = 1 - k * 0.17;
        const op = 1 - k * 0.15;
        return (
          <g key={k} transform={`translate(960,${880 - k * 70}) scale(${s})`} opacity={op}>
            <path d="M-1400,40 L-1400,-1100 L1400,-1100 L1400,40 L900,40 Q880,-700 0,-760 Q-880,-700 -900,40 Z" fill={k === 0 ? '#2a1a22' : '#22141c'} stroke="#050204" strokeWidth={6} />
            <path d="M-900,40 Q-880,-700 0,-760 Q880,-700 900,40" stroke="#c8283c" strokeWidth={4} fill="none" opacity={0.35} />
            {/* hanging banners with the old crest (a flame inside a circle) */}
            {k === 1 &&
              [-560, 560].map((bx) => (
                <g key={bx} transform={`translate(${bx},-640)`}>
                  <path d={`M-60,0 L60,0 L60,300 L0,${340 + Math.sin(t * 1.2 + bx) * 6} L-60,300 Z`} fill="#3a0e18" stroke="#000" strokeWidth={4} />
                  <circle cx={0} cy={130} r={38} fill="none" stroke="#c8283c" strokeWidth={5} />
                  <path d="M0,104 C10,118 12,134 0,150 C-12,134 -10,118 0,104 Z" fill="#c8283c" />
                </g>
              ))}
            {[-760, 760].map((lx) =>
              [0, 1].map((j) => (
                <g key={`${lx}${j}`} transform={`translate(${lx + (lx < 0 ? 40 : -40) * j},${-200 - j * 220})`}>
                  <rect x={-90} y={0} width={180} height={18} fill="#1a1016" stroke="#000" strokeWidth={3} />
                  {[-50, 0, 50].map((px, q) =>
                    rand(k * 31 + q * 7 + j * 3 + (lx > 0 ? 1 : 0)) < lit ? <BlackFlame key={px} x={px} y={0} s={0.8} t={t} seed={k + q + j} /> : null,
                  )}
                </g>
              )),
            )}
          </g>
        );
      })}
      {Array.from({length: 16}, (_, i) => {
        const ph = (t * 0.25 + rand(i * 3)) % 1;
        return <circle key={i} cx={-200 + rand(i * 7) * 2300} cy={900 - ph * 800} r={2.5} fill="#ff6a7a" opacity={0.5 * (1 - ph) * lit} />;
      })}
    </>,
  );

export const SanctuaryFloor: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#24161c" />
      {Array.from({length: 9}, (_, i) => (
        <ellipse key={i} cx={-200 + rand(i * 5) * 2300} cy={900 + rand(i * 7) * 140} rx={80 + rand(i) * 140} ry={10 + rand(i * 3) * 8} fill="#ff2a4a" opacity={0.05 + 0.03 * Math.sin(t * 2 + i)} />
      ))}
    </>,
  );
