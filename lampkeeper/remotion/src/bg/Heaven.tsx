import React from 'react';
import {P} from '../lib/palette';
import {rand} from '../lib/anim';

/** Ep13 sets: the Court of the Ledger (Heaven's audit hall, above the clouds), the Ledger stacks (Heaven's archive),
 *  and Moonwell's duck pond. */
const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

const Clouds: React.FC<{t: number; y: number; flood: number; n?: number; seed?: number; s?: number}> = ({t, y, flood, n = 22, seed = 1, s = 1}) => (
  <g>
    {Array.from({length: n}, (_, i) => {
      const x = ((-700 + rand(i * 7 + seed) * 3400 + t * (8 + rand(i) * 10)) % 3400) - 700;
      const r = (90 + rand(i * 3 + seed) * 120) * s;
      const c = flood > 0 ? `rgb(${Math.round(250 - flood * 160)},${Math.round(244 - flood * 40)},${Math.round(236 - flood * 10)})` : '#fbf3e6';
      return <ellipse key={i} cx={x} cy={y + rand(i * 5 + seed) * 60} rx={r} ry={r * 0.42} fill={c} opacity={0.85} />;
    })}
  </g>
);

/** The Court of the Ledger. brush: the gold brush hovering over the open Ledger; margin (0..1): black writing climbing
 *  the margin; witnesses: lamps lit on the witness bench (0..9); flood (0..1): the sea coming up through the clouds. */
export const HeavenCourt: React.FC<{t: number; brush?: boolean; margin?: number; witnesses?: number; flood?: number}> = ({t, brush, margin = 0, witnesses = 0, flood = 0}) =>
  svg(
    <>
      <defs>
        <linearGradient id="hvSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={flood > 0.3 ? '#0e2a3a' : '#1c2a5a'} />
          <stop offset="55%" stopColor={flood > 0.3 ? '#3a7a8a' : '#c8a0a0'} />
          <stop offset="100%" stopColor={flood > 0.3 ? '#9fdcd8' : '#f4d8a8'} />
        </linearGradient>
        <linearGradient id="hvPage" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#efe4cc" />
          <stop offset="50%" stopColor="#fff8e8" />
          <stop offset="100%" stopColor="#efe4cc" />
        </linearGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#hvSky)" />
      {/* far stars, still visible above the sunset */}
      {Array.from({length: 40}, (_, i) => (
        <circle key={i} cx={-700 + rand(i * 13) * 3320} cy={rand(i * 17) * 260} r={1 + rand(i) * 1.8} fill="#fff8e0" opacity={0.4 + 0.4 * Math.sin(t * 1.3 + i)} />
      ))}
      {/* towers of ledgers, receding into the light */}
      {[-560, -240, 140, 1780, 2140, 2460].map((x, i) => {
        const h = 420 + rand(i * 5) * 200;
        return (
          <g key={x} opacity={0.55}>
            {Array.from({length: Math.floor(h / 34)}, (_, k) => (
              <rect key={k} x={x - 70 + rand(i * 31 + k) * 20} y={700 - k * 34} width={140 - rand(k + i) * 20} height={30} fill={k % 3 ? '#d8b878' : '#b08a4a'} stroke="#7a5a2a" strokeWidth={2} />
            ))}
          </g>
        );
      })}
      {/* columns of the court */}
      {[200, 560, 1360, 1720].map((cx) => (
        <g key={cx}>
          <rect x={cx - 34} y={80} width={68} height={720} fill="#f4ead4" stroke={P.line} strokeWidth={4} />
          <rect x={cx - 48} y={60} width={96} height={30} fill="#e8c060" stroke={P.line} strokeWidth={4} />
          <rect x={cx - 48} y={790} width={96} height={30} fill="#e8c060" stroke={P.line} strokeWidth={4} />
          {[200, 360, 520, 680].map((yy) => (
            <path key={yy} d={`M${cx - 34},${yy} L${cx + 34},${yy}`} stroke="#d8c8a0" strokeWidth={3} />
          ))}
        </g>
      ))}
      <path d="M100,70 L1820,70" stroke="#e8c060" strokeWidth={10} />
      <text x={960} y={52} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={34} fill="#fff0c0" letterSpacing={6}>THE COURT OF THE LEDGER</text>
      {/* the witness bench (left) with nine lamps */}
      <g transform="translate(80,770)">
        <rect x={-200} y={-40} width={420} height={40} fill="#c8a35a" stroke={P.line} strokeWidth={4} />
        {Array.from({length: 9}, (_, i) => {
          const lit = i < witnesses;
          const x = -170 + i * 45;
          const c = flood > 0.2 ? '#6fe0d0' : '#ffd08a';
          return (
            <g key={i} transform={`translate(${x},-40)`}>
              {lit && <circle cx={0} cy={-22} r={20} fill={c} opacity={0.3 + 0.1 * Math.sin(t * 3 + i)} />}
              <path d="M0,-36 C6,-26 7,-16 0,-8 C-7,-16 -6,-26 0,-36 Z" fill={lit ? c : '#6a6050'} opacity={lit ? 1 : 0.5} />
              <rect x={-9} y={-8} width={18} height={8} fill="#7a5a2a" />
            </g>
          );
        })}
        <text x={10} y={36} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={22} fill="#7a5a2a">WITNESSES</text>
      </g>
      {/* the scales (right) */}
      <g transform={`translate(1840,520)`}>
        <rect x={-8} y={0} width={16} height={300} fill="#e8c060" stroke={P.line} strokeWidth={3} />
        <g transform={`rotate(${Math.sin(t * 0.7) * 4 + (flood > 0 ? 10 * flood : 0)})`}>
          <path d="M-150,0 L150,0" stroke="#e8c060" strokeWidth={8} />
          {[-150, 150].map((sx) => (
            <g key={sx}>
              <path d={`M${sx},0 L${sx - 50},90 M${sx},0 L${sx + 50},90`} stroke="#c8a35a" strokeWidth={2.5} />
              <path d={`M${sx - 60},90 Q${sx},130 ${sx + 60},90 Z`} fill="#e8c060" stroke={P.line} strokeWidth={3} />
            </g>
          ))}
        </g>
        <circle cx={0} cy={0} r={14} fill="#fff0c0" stroke={P.line} strokeWidth={3} />
      </g>
      {/* the sea of clouds */}
      <Clouds t={t} y={690} flood={flood} seed={2} />
      {/* the Ledger, open on its lectern */}
      <g transform="translate(960,0)">
        <path d="M-120,880 L-70,640 L70,640 L120,880 Z" fill="#8a6a3a" stroke={P.line} strokeWidth={5} />
        <path d="M-300,610 L300,610 L280,650 L-280,650 Z" fill="#6a4a22" stroke={P.line} strokeWidth={5} />
        <circle cx={0} cy={470} r={330} fill="#fff4c8" opacity={0.12 + 0.05 * Math.sin(t * 1.2)} />
        <path d="M0,600 C-120,560 -280,570 -340,590 L-340,350 C-280,330 -120,320 0,360 Z" fill="url(#hvPage)" stroke={P.line} strokeWidth={5} />
        <path d="M0,600 C120,560 280,570 340,590 L340,350 C280,330 120,320 0,360 Z" fill="url(#hvPage)" stroke={P.line} strokeWidth={5} />
        <path d="M0,360 L0,600" stroke="#b89a5a" strokeWidth={4} />
        {Array.from({length: 7}, (_, i) => (
          <g key={i}>
            <path d={`M-290,${392 + i * 28} L${-40 - (i % 2) * 40},${404 + i * 28}`} stroke="#a89a80" strokeWidth={3} strokeDasharray="10 6" />
            <path d={`M40,${404 + i * 28} L${290 - (i % 3) * 30},${392 + i * 28}`} stroke="#a89a80" strokeWidth={3} strokeDasharray="12 5" />
          </g>
        ))}
        {/* the entry under audit */}
        <rect x={-282} y={470} width={236} height={30} fill="#ffe8a0" opacity={0.55 + 0.2 * Math.sin(t * 2)} />
        <text x={-164} y={494} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={24} fill="#3a2a10">BAI REN</text>
        {/* the margin, written in black flame */}
        {margin > 0 && (
          <g>
            <rect x={-336} y={600 - margin * 240} width={30} height={margin * 240} fill="#0a0406" opacity={0.85} />
            {Array.from({length: Math.floor(margin * 9)}, (_, i) => (
              <circle key={i} cx={-321} cy={590 - i * 26} r={9} fill="#ff2a4a" opacity={0.6 + 0.4 * Math.sin(t * 5 + i)} />
            ))}
            <circle cx={-321} cy={600 - margin * 240} r={26} fill="#ff2a4a" opacity={0.3} />
          </g>
        )}
        {/* Heaven's brush */}
        {brush && (
          <g transform={`translate(${-150 + Math.sin(t * 0.9) * 40},${300 + Math.sin(t * 1.7) * 14}) rotate(-24)`}>
            <rect x={-10} y={-230} width={20} height={200} fill="#e8c060" stroke={P.line} strokeWidth={3} />
            <path d="M-14,-30 L14,-30 L6,40 L0,60 L-6,40 Z" fill="#14141c" stroke={P.line} strokeWidth={3} />
            <circle cx={0} cy={-238} r={12} fill="#fff0c0" stroke={P.line} strokeWidth={3} />
            <circle cx={0} cy={66} r={6} fill="#e8c060" opacity={0.5 + 0.5 * Math.sin(t * 4)} />
          </g>
        )}
      </g>
      {/* the sea, coming up through the clouds */}
      {flood > 0 && (
        <g>
          <path d={`M-700,${820 - flood * 160} Q480,${790 - flood * 160 + Math.sin(t * 1.6) * 14} 960,${820 - flood * 160} T2620,${820 - flood * 160} L2620,1080 L-700,1080 Z`} fill="#1e6a7a" opacity={0.5 * flood} />
          {Array.from({length: 18}, (_, i) => {
            const ph = (t * 0.6 + rand(i * 3)) % 1;
            return <circle key={i} cx={-500 + rand(i * 11) * 2900} cy={860 - ph * 420 * flood} r={4 + rand(i) * 6} fill="#9ff0ff" opacity={0.7 * (1 - ph)} />;
          })}
        </g>
      )}
    </>,
  );

/** A gold-tiled platform floating on the clouds. */
export const HeavenFloor: React.FC<{t: number; flood?: number}> = ({t, flood = 0}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#efe2c4" />
      {Array.from({length: 20}, (_, i) => (
        <line key={i} x1={-700 + i * 180} y1={870} x2={-1500 + i * 280} y2={1300} stroke="#c8a35a" strokeWidth={3} opacity={0.6} />
      ))}
      {[920, 990, 1080].map((y) => (
        <line key={y} x1={-700} y1={y} x2={2620} y2={y} stroke="#c8a35a" strokeWidth={2} opacity={0.5} />
      ))}
      <rect x={-700} y={866} width={3320} height={8} fill="#e8c060" />
      {flood > 0 && (
        <g opacity={Math.min(1, flood * 1.3)}>
          <path d={`M-700,${905 - flood * 12} Q960,${885 - flood * 24 + Math.sin(t * 2) * 6} 2620,${905 - flood * 12} L2620,1300 L-700,1300 Z`} fill="#1e6a7a" opacity={0.55} />
          {Array.from({length: 10}, (_, i) => (
            <ellipse key={i} cx={-300 + rand(i * 5) * 2500} cy={930 + rand(i * 7) * 100} rx={60 + rand(i) * 80} ry={6} fill="#bff4ff" opacity={0.25 + 0.2 * Math.sin(t * 2.4 + i)} />
          ))}
        </g>
      )}
    </>,
  );

/** Heaven's archive: shelves of ledgers to the end of the light, loose pages drifting, one ladder. */
export const LedgerStacks: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <defs>
        <linearGradient id="hsBack" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#14141c" />
          <stop offset="100%" stopColor="#3a3226" />
        </linearGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#hsBack)" />
      <circle cx={960} cy={360} r={360} fill="#e8c060" opacity={0.1} />
      {[-520, -60, 400, 1520, 1980, 2440].map((sx, i) => (
        <g key={sx} transform={`translate(${sx},0)`}>
          <rect x={-200} y={40} width={400} height={840} fill="#3a2a1a" stroke={P.line} strokeWidth={5} />
          {Array.from({length: 7}, (_, r) => (
            <g key={r}>
              <rect x={-200} y={140 + r * 112} width={400} height={12} fill="#5a4028" stroke={P.line} strokeWidth={3} />
              {Array.from({length: 11}, (_, b) => {
                const w = 26 + rand(i * 97 + r * 13 + b) * 10;
                const missing = rand(i * 7 + r * 31 + b * 3) > 0.9;
                return missing ? null : (
                  <rect key={b} x={-188 + b * 34} y={140 + r * 112 - (78 + rand(b + r) * 14)} width={w} height={78 + rand(b + r) * 14}
                    fill={['#b08a4a', '#8a3a2a', '#3a5a6a', '#d8b878', '#5a4a6a'][(b + r + i) % 5]} stroke={P.line} strokeWidth={2} />
                );
              })}
            </g>
          ))}
        </g>
      ))}
      {/* a ladder */}
      <g transform="translate(1180,0)">
        <path d="M-40,880 L-10,60 M60,880 L90,60" stroke="#7a5a32" strokeWidth={10} />
        {Array.from({length: 12}, (_, k) => (
          <path key={k} d={`M${-38 + k * 2.5},${820 - k * 66} L${62 + k * 2.5},${820 - k * 66}`} stroke="#7a5a32" strokeWidth={7} />
        ))}
      </g>
      {/* drifting pages */}
      {Array.from({length: 16}, (_, i) => {
        const ph = (t * 0.05 + rand(i * 7)) % 1;
        const x = -400 + rand(i * 3) * 2700 + Math.sin(t * 0.8 + i) * 40;
        const y = 900 - ph * 900;
        return (
          <g key={i} transform={`translate(${x},${y}) rotate(${Math.sin(t + i) * 30})`} opacity={0.7 * Math.sin(ph * Math.PI)}>
            <rect x={-22} y={-15} width={44} height={30} fill="#efe4cc" stroke="#8a7a5a" strokeWidth={1.5} />
            <path d="M-14,-6 L14,-6 M-14,2 L10,2" stroke="#8a7a5a" strokeWidth={2} />
          </g>
        );
      })}
      {/* hanging lanterns */}
      {[220, 960, 1700].map((lx, i) => (
        <g key={lx}>
          <path d={`M${lx},0 L${lx},${170 + Math.sin(t + i) * 4}`} stroke="#2a2016" strokeWidth={3} />
          <circle cx={lx} cy={200} r={60} fill="#ffd08a" opacity={0.18} />
          <ellipse cx={lx} cy={200} rx={26} ry={32} fill="#e8c060" stroke={P.line} strokeWidth={3} />
        </g>
      ))}
    </>,
  );

export const StacksFloor: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#2a2016" />
      {Array.from({length: 16}, (_, i) => (
        <line key={i} x1={-700 + i * 220} y1={870} x2={-1300 + i * 320} y2={1300} stroke="#00000044" strokeWidth={3} />
      ))}
      <rect x={-700} y={866} width={3320} height={8} fill="#4a3a26" />
      {Array.from({length: 12}, (_, i) => (
        <rect key={i} x={-500 + rand(i * 9) * 2800} y={900 + rand(i * 5) * 120} width={40} height={26} fill="#efe4cc" opacity={0.5 + 0.1 * Math.sin(t + i)}
          transform={`rotate(${rand(i) * 60 - 30},${-480 + rand(i * 9) * 2800},${913 + rand(i * 5) * 120})`} />
      ))}
    </>,
  );

/** Moonwell's duck pond (Jun's ducks: Dumpling, Second Dumpling, Sect Leader and Vice Sect Leader). */
export const DuckPond: React.FC<{t: number; x?: number; y?: number; n?: number}> = ({t, x = 1660, y = 846, n = 4}) => (
  <g transform={`translate(${x},${y})`}>
    <ellipse cx={0} cy={4} rx={262} ry={60} fill="#8a8478" stroke={P.line} strokeWidth={4} />
    {Array.from({length: 14}, (_, i) => {
      const a = (i / 14) * Math.PI * 2;
      return <ellipse key={i} cx={Math.cos(a) * 248} cy={4 + Math.sin(a) * 54} rx={26} ry={13} fill={i % 2 ? '#a8a294' : '#9a9486'} stroke={P.line} strokeWidth={2.5} />;
    })}
    <ellipse cx={0} cy={0} rx={226} ry={44} fill="#3a6a7a" stroke={P.line} strokeWidth={3} />
    <ellipse cx={-30} cy={-6} rx={170} ry={26} fill="#5a8a9a" opacity={0.6} />
    <text x={0} y={-120} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={1} fill="none">pond</text>
    {Array.from({length: n}, (_, i) => {
      const a = t * (0.4 + i * 0.07) + i * 1.6;
      const dx = Math.cos(a) * (120 - i * 14);
      const dy = Math.sin(a) * 18 - 10;
      const f = Math.sin(a) > 0 ? -1 : 1;
      const bob = Math.sin(t * 5 + i) * 2;
      return (
        <g key={i} transform={`translate(${dx},${dy + bob}) scale(${f},1)`}>
          <ellipse cx={0} cy={0} rx={26} ry={14} fill={i === 2 ? '#e8e0cc' : '#f4f0e6'} stroke={P.line} strokeWidth={2.5} />
          <circle cx={20} cy={-16} r={11} fill={i === 3 ? '#4a8a4a' : '#f4f0e6'} stroke={P.line} strokeWidth={2.5} />
          <path d="M29,-16 L40,-13 L29,-10 Z" fill="#e0a040" stroke={P.line} strokeWidth={1.5} />
          <circle cx={23} cy={-19} r={2} fill={P.line} />
          <path d="M-14,-4 Q-4,-12 8,-4" stroke="#c8c0a8" strokeWidth={2} fill="none" />
        </g>
      );
    })}
  </g>
);
