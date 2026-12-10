import React from 'react';
import {P} from '../lib/palette';
import {rand} from '../lib/anim';

/** Ep12 sets: the Hall of Nine Chairs (the Conclave, on Mount Hua) and the Free Roads market. */
const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

/** The nine sects that signed the Heavenly Demon's erasure, left to right around the arc. */
export const CHAIRS: {name: string; c: string}[] = [
  {name: 'KUNLUN', c: '#7a9ab8'},
  {name: 'EMEI', c: '#b88ac8'},
  {name: 'WUDANG', c: '#5a8a7a'},
  {name: 'NANGONG', c: '#e0b050'},
  {name: 'MOONWELL', c: '#ffd08a'},
  {name: 'IRON CRANE', c: '#d8dee8'},
  {name: 'MOUNT HUA', c: '#f08aa8'},
  {name: 'SHAOLIN', c: '#c8782a'},
  {name: 'AZURE TIDE', c: '#7ab0ea'},
];

const Chair: React.FC<{x: number; y: number; s: number; c: string; name: string; vote?: string; draped?: boolean; t: number; i: number}> = ({x, y, s, c, name, vote, draped, t, i}) => {
  const lamp = vote === 'P' ? '#ffd08a' : vote === 'W' ? '#ff3a3a' : vote === 'B' ? '#ff2a4a' : null;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {/* banner */}
      <g transform="translate(0,-520)">
        <path d={`M-62,0 L62,0 L62,230 L0,${262 + Math.sin(t * 1.1 + i) * 5} L-62,230 Z`} fill="#2a2430" stroke={P.line} strokeWidth={4} />
        <rect x={-62} y={0} width={124} height={16} fill={c} />
        <circle cx={0} cy={110} r={34} fill="none" stroke={c} strokeWidth={6} />
        <text x={0} y={200} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={name.length > 8 ? 17 : 21} fill={c}>
          {name}
        </text>
      </g>
      {/* chair */}
      <path d="M-70,0 L-62,-250 Q0,-286 62,-250 L70,0 Z" fill="#3a2a22" stroke={P.line} strokeWidth={5} />
      <path d="M-48,-232 Q0,-258 48,-232" stroke={c} strokeWidth={5} fill="none" />
      <rect x={-96} y={-110} width={192} height={30} rx={6} fill="#4a3628" stroke={P.line} strokeWidth={4} />
      <path d="M-96,-80 L-90,0 M96,-80 L90,0" stroke={P.line} strokeWidth={8} />
      {draped && (
        <path d={`M-84,-268 Q0,-300 84,-268 L96,-90 L${84 + Math.sin(t) * 4},20 L-84,20 L-96,-90 Z`} fill="#0e2a30" stroke={P.line} strokeWidth={4} opacity={0.96} />
      )}
      {draped &&
        [-50, 10, 60].map((dx, k) => {
          const ph = (t * 0.7 + k * 0.33) % 1;
          return <ellipse key={k} cx={dx} cy={20 + ph * 60} rx={5} ry={8} fill="#9fdcff" opacity={0.8 * (1 - ph)} />;
        })}
      {/* vote lamp on the arm */}
      {lamp && (
        <g transform="translate(110,-120)">
          <circle cx={0} cy={-16} r={34} fill={lamp} opacity={0.25 + 0.08 * Math.sin(t * 4 + i)} />
          <path d="M0,-40 C9,-26 10,-12 0,-2 C-10,-12 -9,-26 0,-40 Z" fill={vote === 'B' ? '#0a0406' : lamp} stroke={vote === 'B' ? '#ff2a4a' : 'none'} strokeWidth={3} />
          <rect x={-16} y={0} width={32} height={10} fill="#2a2016" stroke={P.line} strokeWidth={2} />
        </g>
      )}
    </g>
  );
};

/** The Hall of Nine Chairs. votes: 9 chars ('P' peace · 'W' war · '-' none); flood: the sea rising through the pool (0..1);
 *  draped: index of the chair under a wet black cloth (-1 none); crate: the Free Roads' tenth "chair". */
export const ConclaveHall: React.FC<{t: number; night?: boolean; votes?: string; flood?: number; draped?: number; crate?: boolean}> = ({t, night, votes = '---------', flood = 0, draped = -1, crate}) =>
  svg(
    <>
      <defs>
        <linearGradient id="cnWall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={night ? '#1a1826' : '#5a4a5a'} />
          <stop offset="100%" stopColor={night ? '#2a2232' : '#8a7270'} />
        </linearGradient>
        <radialGradient id="cnPool" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor={flood > 0 ? '#5fd6e8' : '#4a8aa0'} />
          <stop offset="100%" stopColor="#0e2a36" />
        </radialGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#cnWall)" />
      {/* high windows: plum blossoms outside (Mount Hua) */}
      {[-300, 300, 960, 1620, 2220].map((wx, i) => (
        <g key={wx}>
          <path d={`M${wx - 90},420 L${wx - 90},150 Q${wx},60 ${wx + 90},150 L${wx + 90},420 Z`} fill={night ? '#1e2a4a' : '#f6e6d8'} stroke={P.line} strokeWidth={5} />
          {!night &&
            Array.from({length: 6}, (_, k) => (
              <circle key={k} cx={wx - 60 + rand(i * 9 + k) * 120} cy={170 + rand(i * 3 + k * 5) * 200} r={9} fill="#f08aa8" opacity={0.8} />
            ))}
          <path d={`M${wx},80 L${wx},420 M${wx - 90},260 L${wx + 90},260`} stroke={P.line} strokeWidth={4} />
        </g>
      ))}
      {/* columns */}
      {[-560, -40, 600, 1320, 1960, 2480].map((cx) => (
        <g key={cx}>
          <rect x={cx - 36} y={0} width={72} height={880} fill="#6a1e24" stroke={P.line} strokeWidth={5} />
          <rect x={cx - 50} y={820} width={100} height={60} fill="#3a2a22" stroke={P.line} strokeWidth={4} />
        </g>
      ))}
      {/* dais */}
      <path d="M-700,700 Q960,600 2620,700 L2620,880 L-700,880 Z" fill="#4a3a34" stroke={P.line} strokeWidth={5} />
      <path d="M-700,720 Q960,622 2620,720" stroke="#c8a35a" strokeWidth={4} fill="none" opacity={0.6} />
      {/* the nine chairs on the arc */}
      {CHAIRS.map((ch, i) => {
        const u = (i - 4) / 4;
        const x = 960 + u * 770;
        const y = 690 - (1 - u * u) * 70;
        const s = 0.74 - (1 - u * u) * 0.08;
        return <Chair key={ch.name} x={x} y={y} s={s} c={ch.c} name={ch.name} vote={votes[i]} draped={draped === i} t={t} i={i} />;
      })}
      {crate && (
        <g transform="translate(1850,860) scale(0.8)">
          <rect x={-80} y={-120} width={160} height={120} fill="#8a5a2a" stroke={P.line} strokeWidth={5} />
          <path d="M-80,-120 L80,0 M80,-120 L-80,0" stroke="#5a3a1a" strokeWidth={5} />
          <text x={0} y={-140} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={22} fill="#e0a040">FREE ROADS</text>
        </g>
      )}
      {/* the pool at the foot of the dais (the sea comes up through it) */}
      <ellipse cx={960} cy={840} rx={420 + flood * 160} ry={44 + flood * 14} fill="url(#cnPool)" stroke={P.line} strokeWidth={5} />
      {Array.from({length: 5}, (_, i) => {
        const ph = (t * (0.4 + flood) + i * 0.2) % 1;
        return <ellipse key={i} cx={960 + (rand(i * 7) - 0.5) * 600} cy={840} rx={30 + ph * 90} ry={5 + ph * 12} fill="none" stroke="#bff4ff" strokeWidth={2} opacity={0.5 * (1 - ph)} />;
      })}
      {flood > 0 && (
        <g>
          <ellipse cx={960} cy={820} rx={300} ry={300 * flood} fill="#5fd6e8" opacity={0.08 + 0.05 * Math.sin(t * 3)} />
          {Array.from({length: 14}, (_, i) => {
            const ph = (t * 0.8 + rand(i * 3)) % 1;
            return <circle key={i} cx={960 + (rand(i * 11) - 0.5) * 760} cy={840 - ph * 500 * flood} r={4 + rand(i) * 5} fill="#9ff0ff" opacity={0.7 * (1 - ph)} />;
          })}
        </g>
      )}
    </>,
  );

export const ConclaveFloor: React.FC<{t: number; flood?: number; night?: boolean}> = ({t, flood = 0, night}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill={night ? '#2a2430' : '#6a5a54'} />
      {Array.from({length: 18}, (_, i) => (
        <line key={i} x1={-700 + i * 200} y1={870} x2={-1400 + i * 300} y2={1300} stroke="#00000033" strokeWidth={3} />
      ))}
      <rect x={-700} y={870} width={3320} height={6} fill="#3a2e2a" />
      {flood > 0 && (
        <g opacity={Math.min(1, flood * 1.4)}>
          <path d={`M-700,${900 - flood * 10} Q960,${880 - flood * 20 + Math.sin(t * 2) * 6} 2620,${900 - flood * 10} L2620,1300 L-700,1300 Z`} fill="#1e6a7a" opacity={0.55} />
          {Array.from({length: 10}, (_, i) => (
            <ellipse key={i} cx={-300 + rand(i * 5) * 2500} cy={930 + rand(i * 7) * 100} rx={60 + rand(i) * 80} ry={6} fill="#bff4ff" opacity={0.25 + 0.2 * Math.sin(t * 2.4 + i)} />
          ))}
        </g>
      )}
    </>,
  );

/** The Free Roads: a market that is also a road, never in the same valley twice. Stalls, awnings, lantern strings, carts. */
export const FreeRoads: React.FC<{t: number; night?: boolean}> = ({t, night}) =>
  svg(
    <>
      {/* lantern strings */}
      {[-400, 500, 1400, 2300].map((lx, i) => (
        <g key={lx}>
          <path d={`M${lx - 450},180 Q${lx},${300 + Math.sin(t * 0.8 + i) * 8} ${lx + 450},180`} stroke="#3a2416" strokeWidth={3} fill="none" />
          {Array.from({length: 7}, (_, k) => {
            const u = (k + 1) / 8;
            const x = lx - 450 + u * 900;
            const y = 180 + 4 * u * (1 - u) * (120 + Math.sin(t * 0.8 + i) * 8);
            return (
              <g key={k}>
                {night && <circle cx={x} cy={y + 24} r={30} fill="#ffb060" opacity={0.22} />}
                <ellipse cx={x} cy={y + 24} rx={16} ry={20} fill={k % 2 ? '#c8402a' : '#e0a040'} stroke={P.line} strokeWidth={2.5} />
              </g>
            );
          })}
        </g>
      ))}
      {/* stalls */}
      {[-520, -60, 400, 1500, 1960, 2420].map((sx, i) => (
        <g key={sx} transform={`translate(${sx},870)`}>
          <rect x={-170} y={-300} width={340} height={300} fill="#5a3a22" stroke={P.line} strokeWidth={5} />
          <path d={`M-200,-300 L200,-300 L180,-380 L-180,-380 Z`} fill={['#a8302a', '#e0a040', '#4a7a5a', '#a8302a', '#6a4a8a', '#e0a040'][i]} stroke={P.line} strokeWidth={5} />
          {[-140, -70, 0, 70, 140].map((fx) => (
            <path key={fx} d={`M${fx - 30},-300 q30,${26 + Math.sin(t * 2 + fx) * 4} 60,0`} fill="#00000022" />
          ))}
          <rect x={-150} y={-160} width={300} height={24} fill="#3a2416" stroke={P.line} strokeWidth={4} />
          {Array.from({length: 6}, (_, k) => (
            <circle key={k} cx={-120 + k * 48} cy={-180} r={16} fill={['#e0b050', '#c8402a', '#7ab0ea', '#86c07a', '#f08aa8', '#e8e0cc'][(k + i) % 6]} stroke={P.line} strokeWidth={2.5} />
          ))}
        </g>
      ))}
      {/* the sign over the road: a wheel, and no gate */}
      <g transform="translate(960,120)">
        <rect x={-210} y={0} width={420} height={80} rx={8} fill="#3a2416" stroke={P.line} strokeWidth={5} />
        <circle cx={-160} cy={40} r={26} fill="none" stroke="#e0a040" strokeWidth={5} />
        {[0, 45, 90, 135].map((a) => (
          <line key={a} x1={-160} y1={40} x2={-160 + Math.cos((a * Math.PI) / 180) * 26} y2={40 + Math.sin((a * Math.PI) / 180) * 26} stroke="#e0a040" strokeWidth={3} />
        ))}
        <text x={30} y={54} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={40} fill="#e0a040">FREE ROADS</text>
      </g>
      {/* a cart */}
      <g transform="translate(1180,860)">
        <rect x={-140} y={-110} width={280} height={70} fill="#7a5a32" stroke={P.line} strokeWidth={5} />
        {[-90, 90].map((wx) => (
          <g key={wx}>
            <circle cx={wx} cy={-30} r={34} fill="none" stroke={P.line} strokeWidth={8} />
            <circle cx={wx} cy={-30} r={34} fill="none" stroke="#5a3a1a" strokeWidth={4} />
          </g>
        ))}
        {[-100, -40, 20, 80].map((bx, k) => (
          <rect key={bx} x={bx} y={-160 - (k % 2) * 16} width={50} height={50} fill={['#c8a35a', '#8a5a2a', '#a8302a', '#c8a35a'][k]} stroke={P.line} strokeWidth={3} />
        ))}
      </g>
    </>,
  );

export const RoadFloor: React.FC<{t: number}> = ({t}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#7a6248" />
      <rect x={-700} y={870} width={3320} height={8} fill="#4a3a28" />
      {Array.from({length: 14}, (_, i) => (
        <path key={i} d={`M${-600 + rand(i * 3) * 2900},${920 + rand(i * 7) * 120} l${40 + rand(i) * 60},0`} stroke="#5a4632" strokeWidth={6} strokeLinecap="round" opacity={0.6 + 0.1 * Math.sin(t + i)} />
      ))}
    </>,
  );
