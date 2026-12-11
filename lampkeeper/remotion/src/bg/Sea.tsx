import React from 'react';
import {P} from '../lib/palette';
import {rand} from '../lib/anim';

/** Ep15 sets: the way down to the bottom of the sea, and what is waiting there.
 *  ferry — the Ferryman's boat on the open night sea (the floor is the deck);
 *  road  — the Tide Road: a causeway on the seabed between two standing walls of water, lantern posts into the dark;
 *  court — the Drowned Court: three hundred years of the scraped, sitting in rows of stone chairs, and one great chair
 *          with chains where the Heavenly Demon is held beside his own lamp. */
const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

/** Shafts of moonlight coming down through deep water. */
const DeepRays: React.FC<{t: number; k?: number}> = ({t, k = 1}) => (
  <g style={{mixBlendMode: 'screen'}}>
    {[-300, 220, 760, 1300, 1820].map((x, i) => {
      const sway = Math.sin(t * 0.4 + i * 1.7) * 60;
      return (
        <path key={i} d={`M${x + sway - 40},-40 L${x + sway + 60},-40 L${x + 260 + sway},1000 L${x - 120 + sway},1000 Z`}
          fill="#9fe8ff" opacity={(0.05 + 0.03 * Math.sin(t * 0.9 + i)) * k} />
      );
    })}
  </g>
);

/** Rising bubbles and drifting specks. */
const Drift: React.FC<{t: number; n?: number; c?: string}> = ({t, n = 26, c = '#bff4ff'}) => (
  <g>
    {Array.from({length: n}, (_, i) => {
      const x = -600 + rand(i * 3.1) * 3100;
      const sp = 30 + rand(i * 5.3) * 60;
      const y = 1100 - ((t * sp + rand(i * 7.7) * 1200) % 1200);
      return <circle key={i} cx={x + Math.sin(t * 1.3 + i) * 14} cy={y} r={2 + rand(i) * 5} fill="none" stroke={c} strokeWidth={2} opacity={0.35} />;
    })}
  </g>
);

/** A scraped name drifting up: a strip of paper with a ghost of writing on it. */
const NameSlip: React.FC<{x: number; y: number; r: number; o: number}> = ({x, y, r, o}) => (
  <g transform={`translate(${x},${y}) rotate(${r})`} opacity={o}>
    <rect x={-46} y={-12} width={92} height={24} fill="#e8f0e4" stroke="#6a8a84" strokeWidth={2} />
    <path d="M-34,0 L-12,-2 M-6,1 L20,-1 M24,0 L34,1" stroke="#4a6a64" strokeWidth={3} />
  </g>
);

const Kelp: React.FC<{x: number; h: number; t: number; i: number}> = ({x, h, t, i}) => {
  const s = Math.sin(t * 0.8 + i) * 40;
  return (
    <path d={`M${x},1000 C${x + s},${1000 - h * 0.35} ${x - s},${1000 - h * 0.7} ${x + s * 1.4},${1000 - h}`}
      stroke="#1e4a3a" strokeWidth={16} fill="none" strokeLinecap="round" opacity={0.85} />
  );
};

/** A seated scraped soul: a pale, faceless figure on a stone chair (they do not move; they wait). */
const Scraped: React.FC<{x: number; y: number; s: number; t: number; i: number; empty?: boolean}> = ({x, y, s, t, i, empty}) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    {/* chair */}
    <rect x={-46} y={-150} width={92} height={150} rx={6} fill="#1c3a40" stroke="#0a1418" strokeWidth={4} />
    <rect x={-58} y={-30} width={116} height={24} fill="#244a50" stroke="#0a1418" strokeWidth={4} />
    <rect x={-58} y={-6} width={14} height={60} fill="#1c3a40" />
    <rect x={44} y={-6} width={14} height={60} fill="#1c3a40" />
    {!empty && (
      <g opacity={0.55 + 0.1 * Math.sin(t * 0.7 + i)}>
        <ellipse cx={0} cy={-118 + Math.sin(t * 0.5 + i) * 2} rx={22} ry={26} fill="#b8d8d4" />
        <path d="M-34,-92 C-40,-40 -40,-20 -36,-8 L36,-8 C40,-20 40,-40 34,-92 C20,-100 -20,-100 -34,-92 Z" fill="#9ec4c0" />
        <path d="M-30,-8 L-26,40 L-6,40 L-4,-8 Z M4,-8 L6,40 L26,40 L30,-8 Z" fill="#8ab4b0" />
      </g>
    )}
  </g>
);

/** The Ferryman's boat at sea, seen from the deck. */
export const FerrySea: React.FC<{t: number; night?: boolean}> = ({t}) =>
  svg(
    <>
      <defs>
        <linearGradient id="fsSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#04080f" />
          <stop offset="70%" stopColor="#0e2032" />
          <stop offset="100%" stopColor="#1a3a50" />
        </linearGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#fsSky)" />
      {Array.from({length: 60}, (_, i) => (
        <circle key={i} cx={-600 + rand(i * 2.3) * 3100} cy={rand(i * 4.1) * 420} r={1 + rand(i) * 2} fill="#e8f0ff" opacity={0.3 + 0.4 * rand(i * 9)} />
      ))}
      <circle cx={1360} cy={210} r={96} fill="#eef4ff" />
      <circle cx={1360} cy={210} r={150} fill="#cfe0ff" opacity={0.12} />
      {/* the open sea */}
      <rect x={-700} y={560} width={3320} height={520} fill="#0c2236" />
      {Array.from({length: 9}, (_, r) => (
        <path key={r} d={Array.from({length: 26}, (_, k) => {
          const x = -700 + k * 140;
          const y = 580 + r * 52 + Math.sin(t * 1.2 + k * 0.9 + r) * (6 + r * 2);
          return `${k ? 'L' : 'M'}${x},${y}`;
        }).join(' ')} stroke="#2a5a7a" strokeWidth={3 + r * 0.6} fill="none" opacity={0.5} />
      ))}
      {/* moon path on the water */}
      {Array.from({length: 14}, (_, i) => (
        <rect key={i} x={1300 - i * 6 + Math.sin(t * 2 + i) * 20} y={590 + i * 30} width={120 + i * 12} height={5} fill="#dfeaff" opacity={0.35 - i * 0.018} />
      ))}
      {/* a far lantern bobbing: the shore */}
      <circle cx={-260} cy={556 + Math.sin(t * 1.4) * 4} r={7} fill="#ffd08a" />
    </>,
  );

export const FerryDeck: React.FC<{t: number}> = ({t}) => {
  const bob = Math.sin(t * 1.1) * 6;
  return svg(
    <g transform={`translate(0,${bob})`}>
      <path d="M-700,880 L2620,880 L2520,1180 L-600,1180 Z" fill="#4a2e18" stroke={P.line} strokeWidth={5} />
      {Array.from({length: 8}, (_, i) => (
        <line key={i} x1={-700} y1={900 + i * 34} x2={2620} y2={900 + i * 34} stroke="#2e1a0c" strokeWidth={3} />
      ))}
      <rect x={-700} y={866} width={3320} height={18} fill="#6a4424" stroke={P.line} strokeWidth={4} />
      {/* the stern lantern post */}
      <rect x={1780} y={620} width={14} height={250} fill="#3a2410" />
      <rect x={1760} y={590} width={54} height={44} rx={8} fill="#ffd08a" stroke={P.line} strokeWidth={4} opacity={0.95} />
      <circle cx={1787} cy={612} r={70} fill="#ffd08a" opacity={0.12} />
    </g>,
  );
};

/** The Tide Road: a causeway across the seabed with the sea standing up on both sides like walls. low (0..1): how far
 *  the walls have drawn back (the Dead Tide). */
export const TideRoad: React.FC<{t: number; low?: number}> = ({t, low = 1}) =>
  svg(
    <>
      <defs>
        <linearGradient id="trDeep" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#0a2a3a" />
          <stop offset="100%" stopColor="#020a10" />
        </linearGradient>
        <linearGradient id="trWall" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#0e3a50" />
          <stop offset="100%" stopColor="#1e6a84" />
        </linearGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#trDeep)" />
      {/* the surface, far above: a rippling ceiling of moonlight */}
      <path d={`M-700,0 L2620,0 L2620,${60 + Math.sin(t) * 6} ${Array.from({length: 24}, (_, k) => `L${2620 - k * 140},${60 + Math.sin(t * 1.4 + k) * 10}`).join(' ')} L-700,60 Z`} fill="#4aa8c8" opacity={0.35} />
      <DeepRays t={t} k={0.8} />
      {/* the two walls of standing water */}
      {[-1, 1].map((sd) => {
        const edge = 960 + sd * (420 + low * 160);
        const far = sd < 0 ? -700 : 2620;
        return (
          <g key={sd}>
            <path d={`M${far},0 L${edge},0 ${Array.from({length: 12}, (_, k) => `L${edge + Math.sin(t * 1.6 + k) * 14 * sd},${k * 90}`).join(' ')} L${edge},1000 L${far},1000 Z`}
              fill="url(#trWall)" opacity={0.85} />
            <path d={`M${edge},0 ${Array.from({length: 12}, (_, k) => `L${edge + Math.sin(t * 1.6 + k) * 14 * sd},${k * 90}`).join(' ')}`} stroke="#bff4ff" strokeWidth={5} fill="none" opacity={0.55} />
            {/* shadows of big fish passing inside the wall */}
            {[0, 1].map((f) => {
              const fx = far + sd * -1 * (((t * 70 + f * 600) % 1400) + 100);
              return <ellipse key={f} cx={fx} cy={300 + f * 260} rx={120} ry={30} fill="#04141c" opacity={0.5} />;
            })}
          </g>
        );
      })}
      {/* lantern posts down the road into the dark */}
      {Array.from({length: 7}, (_, i) => {
        const k = 1 - i / 7;
        const y = 860 - (1 - k) * 380;
        const x = 960 + (i % 2 ? 1 : -1) * 260 * k;
        return (
          <g key={i} opacity={0.35 + 0.65 * k}>
            <rect x={x - 5 * k} y={y - 150 * k} width={10 * k} height={150 * k} fill="#1a2a30" />
            <circle cx={x} cy={y - 160 * k} r={12 * k} fill="#5fd6e8" />
            <circle cx={x} cy={y - 160 * k} r={40 * k} fill="#5fd6e8" opacity={0.15} />
          </g>
        );
      })}
      <Drift t={t} n={20} />
    </>,
  );

export const SeabedFloor: React.FC<{t: number; green?: number}> = ({t, green = 0}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#14262a" />
      <path d="M-700,870 Q960,850 2620,870 L2620,900 L-700,900 Z" fill="#20383c" />
      {Array.from({length: 26}, (_, i) => (
        <ellipse key={i} cx={-600 + rand(i * 4.3) * 3100} cy={910 + rand(i * 2.9) * 160} rx={20 + rand(i) * 60} ry={6 + rand(i * 3) * 8} fill="#2a4448" opacity={0.7} />
      ))}
      {Array.from({length: 8}, (_, i) => (
        <ellipse key={`c${i}`} cx={-400 + i * 400 + Math.sin(t * 0.6 + i) * 40} cy={950 + (i % 3) * 40} rx={140} ry={10} fill="#9ff0ff" opacity={0.06 + 0.05 * Math.sin(t * 1.7 + i)} />
      ))}
      {green > 0 && <rect x={-700} y={870} width={3320} height={700} fill="#1a6a4a" opacity={0.15 * green} />}
    </>,
  );

/** The Drowned Court. chained (0..1): the Demon's chains on the great chair; lamp: the Demon's lamp beside the chair —
 *  green (sea oil, 0..1) or amber (lit, 0..1); rows: how many of the scraped are seated. */
export const DrownedCourt: React.FC<{t: number; green?: number; lit?: number; rows?: number; chained?: number}> = ({t, green = 0, lit = 0, rows = 1, chained = 1}) => {
  const lampC = lit > 0 ? '#ffd08a' : '#3fe0a0';
  const lampK = Math.max(lit, green);
  return svg(
    <>
      <defs>
        <radialGradient id="dcGlow" cx="50%" cy="40%" r="60%">
          <stop offset="0%" stopColor="#14404a" />
          <stop offset="100%" stopColor="#02080c" />
        </radialGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#dcGlow)" />
      <DeepRays t={t} k={1.2} />
      {/* sunken colonnade, leaning */}
      {Array.from({length: 9}, (_, i) => {
        const x = -560 + i * 380;
        const lean = (rand(i * 3) - 0.5) * 6;
        return (
          <g key={i} transform={`rotate(${lean},${x},880)`}>
            <rect x={x - 46} y={80} width={92} height={800} fill="#16303a" stroke="#081418" strokeWidth={5} />
            <rect x={x - 66} y={60} width={132} height={40} fill="#1e3e48" stroke="#081418" strokeWidth={5} />
            <path d={`M${x - 46},${300 + i * 20} q30,40 0,80 q-20,30 10,70`} stroke="#2a5a50" strokeWidth={10} fill="none" opacity={0.7} />
          </g>
        );
      })}
      {/* a broken lintel carved with a tide-mark crescent */}
      <path d="M200,140 L1720,140 L1700,200 L220,200 Z" fill="#1a3640" stroke="#081418" strokeWidth={5} />
      <path d="M900,170 a60,60 0 1,0 120,0 a44,44 0 1,1 -120,0" fill="#5fd6e8" opacity={0.5} />
      {/* tiers of the scraped (back rows smaller, dimmer) */}
      {Array.from({length: Math.round(3 * rows)}, (_, r) => (
        <g key={r} opacity={0.5 + r * 0.18}>
          {Array.from({length: 14 - r * 2}, (_, c) => {
            const s = 0.55 + r * 0.12;
            const span = 2600 - r * 300;
            const x = 960 - span / 2 + (c + 0.5) * (span / (14 - r * 2));
            if (Math.abs(x - 960) < 230) return null;
            return <Scraped key={c} x={x} y={560 + r * 90} s={s} t={t} i={r * 20 + c} empty={rand(r * 31 + c) < 0.12} />;
          })}
        </g>
      ))}
      {/* the great chair */}
      <g transform="translate(960,700)">
        <path d="M-150,-420 L150,-420 L170,-360 L130,-360 L130,0 L-130,0 L-130,-360 L-170,-360 Z" fill="#0e2228" stroke="#04080a" strokeWidth={6} />
        <path d="M-110,-380 L110,-380 L110,-60 L-110,-60 Z" fill="#163036" />
        <path d="M-200,-40 L200,-40 L200,0 L-200,0 Z" fill="#1c3a42" stroke="#04080a" strokeWidth={5} />
        <path d="M-90,-400 a90,90 0 0,1 180,0" fill="none" stroke="#5fd6e8" strokeWidth={6} opacity={0.6} />
        {chained > 0 && (
          <g opacity={chained}>
            {[-1, 1].map((sd) => (
              <path key={sd} d={`M${sd * 150},-300 C${sd * 260},-200 ${sd * 300},-60 ${sd * 420},${40 + Math.sin(t + sd) * 6}`} stroke="#5a6a70" strokeWidth={12} strokeDasharray="22 10" fill="none" />
            ))}
            <path d="M-150,-200 L150,-200" stroke="#5a6a70" strokeWidth={12} strokeDasharray="22 10" />
          </g>
        )}
      </g>
      {/* the Demon's lamp on its pedestal */}
      <g transform="translate(1250,700)">
        <rect x={-30} y={-120} width={60} height={120} fill="#1c3a42" stroke="#04080a" strokeWidth={5} />
        <path d="M-40,-150 L40,-150 L30,-120 L-30,-120 Z" fill="#2a2a2a" stroke="#04080a" strokeWidth={4} />
        {lampK > 0 && (
          <g>
            <circle cx={0} cy={-190} r={110 * lampK} fill={lampC} opacity={0.14} />
            <path d={`M0,${-152} C-22,${-180} -10,${-214 - Math.sin(t * 9) * 6} 0,${-236 - Math.sin(t * 7) * 8} C10,${-214} 22,${-180} 0,${-152} Z`} fill={lampC} opacity={0.6 + 0.4 * lampK} />
            {lit <= 0 && <path d="M0,-160 C-8,-180 -4,-200 0,-212 C4,-200 8,-180 0,-160 Z" fill="#0a1a10" />}
          </g>
        )}
      </g>
      {/* scraped names drifting up toward the surface */}
      {Array.from({length: 12}, (_, i) => {
        const y = 900 - ((t * (18 + rand(i) * 14) + rand(i * 3) * 900) % 900);
        return <NameSlip key={i} x={-500 + rand(i * 7) * 2900 + Math.sin(t * 0.7 + i) * 30} y={y} r={Math.sin(t + i) * 20} o={0.25 + 0.3 * rand(i * 2)} />;
      })}
      {Array.from({length: 8}, (_, i) => (
        <Kelp key={i} x={-600 + i * 470 + rand(i) * 100} h={260 + rand(i * 4) * 260} t={t} i={i} />
      ))}
      <Drift t={t} n={30} />
      {green > 0 && <rect x={-700} y={0} width={3320} height={1080} fill="#1a8a5a" opacity={0.06 * green} style={{mixBlendMode: 'screen'}} />}
    </>,
  );
};

/** Over everything (actors included) when under the sea: a cold teal wash and moving caustic light. */
export const UnderwaterWash: React.FC<{t: number; green?: number}> = ({t, green = 0}) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{position: 'absolute', inset: 0}}>
    <rect x={-700} y={0} width={3320} height={1080} fill={green > 0 ? '#0e4a3a' : '#0a3a4a'} opacity={0.16} />
    <g style={{mixBlendMode: 'screen'}}>
      {Array.from({length: 16}, (_, i) => (
        <ellipse key={i} cx={-200 + rand(i * 5.1) * 2400 + Math.sin(t * 0.8 + i) * 80} cy={rand(i * 2.7) * 1000 + Math.cos(t * 0.6 + i) * 40}
          rx={90 + rand(i) * 120} ry={14 + rand(i * 3) * 16} fill="#9ff0ff" opacity={0.035 + 0.03 * Math.sin(t * 1.9 + i * 1.3)} />
      ))}
    </g>
  </svg>
);
