import React from 'react';
import {P} from '../lib/palette';
import {rand, wind} from '../lib/anim';

const svg = (children: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {children}
  </svg>
);

const Lantern: React.FC<{x: number; y: number; t: number; ph: number; s?: number}> = ({x, y, t, ph, s = 1}) => {
  const sw = wind(t, ph) * 6;
  const fl = 0.85 + 0.15 * Math.sin(t * 8 + ph * 3);
  return (
    <g transform={`translate(${x},${y}) rotate(${sw}) scale(${s})`}>
      <line x1={0} y1={-40} x2={0} y2={0} stroke="#0a0c18" strokeWidth={2} />
      <circle cx={0} cy={26} r={70} fill={P.amber} opacity={0.12 * fl} />
      <circle cx={0} cy={26} r={36} fill={P.amber} opacity={0.2 * fl} />
      <rect x={-6} y={-2} width={12} height={6} fill="#3a1a10" />
      <ellipse cx={0} cy={26} rx={20} ry={24} fill="#e0402a" />
      <ellipse cx={-5} cy={22} rx={7} ry={14} fill="#ff9a5a" opacity={0.8 * fl} />
      <rect x={-6} y={48} width={12} height={5} fill="#3a1a10" />
      <path d={`M0,53 L${-2 + sw * 0.4},74`} stroke="#c42a2a" strokeWidth={3} />
    </g>
  );
};

/** Back wall of the lodging courtyard: white plaster, tiled coping, a round moon gate, a far roofline. */
export const CourtyardBack: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      {/* far roofs of the tournament town */}
      {[-300, 200, 760, 1300, 1840].map((x, i) => (
        <g key={i} transform={`translate(${x},${470 - (i % 2) * 40})`}>
          <rect x={-150} y={0} width={300} height={200} fill="#151a36" />
          <path d="M-200,0 Q-90,-40 0,-44 Q90,-40 200,0 Q176,6 166,14 Q0,-26 -166,14 Q-176,6 -200,0 Z" fill="#0c1024" stroke="#3a4680" strokeWidth={2} />
          {[-100, -30, 40, 100].map((wx, k) => (
            <rect key={k} x={wx} y={40} width={22} height={34} fill={P.amber} opacity={(0.35 + 0.3 * Math.sin(t * 1.3 + i * 2 + k)) * (rand(i * 9 + k) > 0.3 ? 1 : 0)} />
          ))}
        </g>
      ))}
      {/* the wall */}
      <rect x={-700} y={560} width={3320} height={360} fill="#c8c4d6" />
      <rect x={-700} y={560} width={3320} height={360} fill="#1a2050" opacity={0.55} />
      <rect x={-700} y={540} width={3320} height={30} fill="#0e1228" />
      {Array.from({length: 44}, (_, i) => (
        <path key={i} d={`M${-700 + i * 76},540 q38,-20 76,0`} fill="#141a38" stroke="#3a4680" strokeWidth={1.5} />
      ))}
      {/* moon gate */}
      <circle cx={1180} cy={760} r={170} fill="#070a18" />
      <circle cx={1180} cy={760} r={170} fill="none" stroke="#2a3060" strokeWidth={14} />
      <path d="M1060,860 Q1180,800 1300,860 L1300,930 L1060,930 Z" fill="#0b0f22" />
      {/* plum tree in the gate */}
      <path d="M1130,930 C1120,840 1160,780 1140,700 M1140,760 C1190,730 1230,700 1250,660 M1146,720 C1100,690 1080,650 1090,610" stroke="#0a0c16" strokeWidth={10} fill="none" strokeLinecap="round" />
      {Array.from({length: 26}, (_, i) => (
        <circle key={i} cx={1080 + rand(i * 3) * 190} cy={600 + rand(i * 5) * 160} r={6 + rand(i) * 6} fill="#f0b0c8" opacity={0.75} />
      ))}
      <Lantern x={700} y={600} t={t} ph={0.3} />
      <Lantern x={1640} y={600} t={t} ph={1.9} />
    </>,
  );

export const CourtyardFloor: React.FC<{t: number; y?: number}> = ({y = 900}) =>
  svg(
    <>
      <rect x={-700} y={y - 20} width={3320} height={700} fill="#2a2f4e" />
      <rect x={-700} y={y - 20} width={3320} height={10} fill="#4a5288" opacity={0.7} />
      {Array.from({length: 7}, (_, k) => (
        <line key={k} x1={-700} y1={y + k * k * 10 + 10} x2={2620} y2={y + k * k * 10 + 10} stroke="#1a1e36" strokeWidth={2} />
      ))}
      {Array.from({length: 25}, (_, i) => (
        <line key={i} x1={960 + (i - 12) * 140} y1={y - 10} x2={960 + (i - 12) * 380} y2={1500} stroke="#1a1e36" strokeWidth={2} />
      ))}
      {/* moon puddle of light */}
      <ellipse cx={1180} cy={y + 60} rx={420} ry={50} fill="#8fa0e0" opacity={0.12} />
    </>,
  );

/** Balcony: wooden railing in the foreground, the lit arena far below. */
export const BalconyBack: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <ellipse cx={960} cy={900} rx={700} ry={120} fill={P.amber} opacity={0.18 + 0.04 * Math.sin(t * 2)} />
      {Array.from({length: 40}, (_, i) => (
        <circle key={i} cx={300 + rand(i * 4) * 1320} cy={860 + rand(i * 6) * 80} r={3 + rand(i) * 3} fill={P.amberHot} opacity={0.6} />
      ))}
      <rect x={-700} y={560} width={3320} height={20} fill="#0e1228" />
      <path d="M-700,560 L-700,400 Q960,330 2620,400 L2620,560 Z" fill="#0b0f24" opacity={0.0} />
    </>,
  );

export const Railing: React.FC<{y?: number}> = ({y = 930}) =>
  svg(
    <>
      <rect x={-700} y={y} width={3320} height={26} fill="#3a2418" stroke="#140c08" strokeWidth={3} />
      {Array.from({length: 36}, (_, i) => (
        <rect key={i} x={-700 + i * 96} y={y + 26} width={16} height={200} fill="#2a1a10" />
      ))}
      <rect x={-700} y={y + 120} width={3320} height={16} fill="#3a2418" />
    </>,
  );
