import React from 'react';
import {staticFile} from 'remotion';
import {P} from '../lib/palette';
import {rand, wind} from '../lib/anim';

/** Layer 0 — sky: gradient, twinkling stars, Heaven's Lantern (the moon), drifting cloud bands. */
export const Sky: React.FC<{t: number; moonX?: number; moonY?: number; moonR?: number; moonHot?: number}> = ({
  t,
  moonX = 1320,
  moonY = 250,
  moonR = 150,
  moonHot = 0,
}) => {
  const stars = Array.from({length: 140}, (_, i) => ({
    x: rand(i * 3.1) * 2600 - 340,
    y: rand(i * 7.3) * 640 - 60,
    r: 0.6 + rand(i * 1.7) * 1.8,
    ph: rand(i * 9.1) * 6.28,
  }));
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
      <defs>
        <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={P.skyTop} />
          <stop offset="45%" stopColor={P.skyMid} />
          <stop offset="80%" stopColor={P.skyLow} />
          <stop offset="100%" stopColor={P.horizon} />
        </linearGradient>
        <radialGradient id="moonHalo">
          <stop offset="0%" stopColor={P.moonGlow} stopOpacity={0.55 + moonHot * 0.3} />
          <stop offset="35%" stopColor={P.moonGlow} stopOpacity={0.18} />
          <stop offset="100%" stopColor={P.moonGlow} stopOpacity={0} />
        </radialGradient>
        <radialGradient id="moonFace" cx="40%" cy="38%" r="70%">
          <stop offset="0%" stopColor="#ffffff" />
          <stop offset="70%" stopColor={P.moon} />
          <stop offset="100%" stopColor="#c9c6d8" />
        </radialGradient>
      </defs>
      <rect x={-600} y={-400} width={3120} height={1900} fill="url(#skyG)" />
      {stars.map((s, i) => (
        <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#fff" opacity={0.35 + 0.45 * (0.5 + 0.5 * Math.sin(t * 2 + s.ph))} />
      ))}
      <circle cx={moonX} cy={moonY} r={moonR * 4.2} fill="url(#moonHalo)" />
      <circle cx={moonX} cy={moonY} r={moonR} fill="url(#moonFace)" />
      {/* maria — faint, like an old lantern's paper patches */}
      <g opacity={0.16} fill="#7c7f9e">
        <ellipse cx={moonX - 40} cy={moonY - 30} rx={42} ry={30} />
        <ellipse cx={moonX + 46} cy={moonY + 20} rx={30} ry={22} />
        <ellipse cx={moonX - 10} cy={moonY + 60} rx={24} ry={14} />
      </g>
      {/* lantern-frame ribs: the moon is Heaven's Lantern */}
      <g stroke="#b9bfdc" strokeWidth={2} opacity={0.22} fill="none">
        <ellipse cx={moonX} cy={moonY} rx={moonR * 0.45} ry={moonR} />
        <ellipse cx={moonX} cy={moonY} rx={moonR * 0.8} ry={moonR} />
      </g>
      {/* cloud bands */}
      {[0, 1, 2].map((k) => {
        const x = ((t * (14 + k * 6) + k * 700) % 2800) - 700;
        const y = 380 + k * 70;
        return (
          <path
            key={k}
            d={`M${x},${y} q120,-40 260,-8 q90,-36 200,0 q120,-20 220,14 q-300,30 -680,-6 Z`}
            fill={k === 1 ? '#4b4f86' : '#363b70'}
            opacity={0.55}
          />
        );
      })}
    </svg>
  );
};

/** Layer 1/2 — mountain silhouettes with mist. */
export const Mountains: React.FC<{tone: 'far' | 'mid'; t: number}> = ({tone, t}) => {
  const far = tone === 'far';
  const col = far ? P.mtnFar : P.mtnMid;
  const base = far ? 640 : 720;
  const pts: string[] = [];
  const n = 26;
  for (let i = 0; i <= n; i++) {
    const x = -500 + (i / n) * 2900;
    const h =
      (far ? 180 : 140) * (0.5 + 0.5 * Math.sin(i * (far ? 1.3 : 2.1) + (far ? 0 : 2))) + (far ? 60 : 40) * rand(i * (far ? 5 : 11));
    pts.push(`${x},${base - h}`);
  }
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
      <defs>
        <linearGradient id={`mist${tone}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={P.mist} stopOpacity={0} />
          <stop offset="100%" stopColor={P.mist} stopOpacity={far ? 0.55 : 0.35} />
        </linearGradient>
      </defs>
      <polygon points={`-500,1400 ${pts.join(' ')} 2400,1400`} fill={col} />
      {/* moonlit ridge rim */}
      <polyline points={pts.join(' ')} fill="none" stroke={far ? '#5b67a6' : '#3f4a86'} strokeWidth={2} opacity={0.7} />
      <rect x={-500} y={base - 120} width={2900} height={500} fill={`url(#mist${tone})`} />
      {/* drifting mist ribbon */}
      <path
        d={`M${-600 + ((t * 20) % 400)},${base - 30} q300,-40 700,0 q400,40 900,-10 q300,-30 700,10 l0,60 l-2300,0 Z`}
        fill={P.mist}
        opacity={far ? 0.18 : 0.12}
      />
    </svg>
  );
};

/** Layer 3 — Moonwell's Hall of Lamps on its peak: tiered roofs, glowing windows, swaying lanterns. */
export const LampHall: React.FC<{t: number; glow?: number; x?: number}> = ({t, glow = 1, x = 520}) => {
  const lanterns = [-150, -90, 90, 150];
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
      <defs>
        <radialGradient id="winGlow">
          <stop offset="0%" stopColor={P.amber} stopOpacity={0.8} />
          <stop offset="100%" stopColor={P.amber} stopOpacity={0} />
        </radialGradient>
      </defs>
      {/* peak */}
      <path d={`M${x - 520},1100 L${x - 200},620 L${x - 120},600 L${x + 160},600 L${x + 240},640 L${x + 600},1100 Z`} fill="#161c3a" />
      <path d={`M${x - 200},620 L${x - 120},600 L${x + 160},600 L${x + 240},640`} stroke="#4a5596" strokeWidth={2} fill="none" />
      {/* hall body */}
      <g transform={`translate(${x},600)`}>
        <ellipse cx={20} cy={-70} rx={260} ry={120} fill="url(#winGlow)" opacity={0.35 * glow} />
        <rect x={-150} y={-110} width={340} height={110} fill="#1a1f3c" stroke="#0a0c18" strokeWidth={3} />
        {Array.from({length: 7}, (_, i) => (
          <rect key={i} x={-130 + i * 46} y={-88} width={26} height={60} fill={P.amber} opacity={(0.55 + 0.35 * Math.sin(t * 3 + i * 1.7)) * glow} />
        ))}
        {/* tiered roofs with upturned eaves */}
        <path d="M-210,-110 Q-120,-130 20,-132 Q160,-130 250,-110 Q220,-104 210,-96 Q20,-120 -170,-96 Q-180,-104 -210,-110 Z" fill="#0e1124" stroke="#4a5596" strokeWidth={2} />
        <rect x={-100} y={-190} width={240} height={70} fill="#1a1f3c" stroke="#0a0c18" strokeWidth={3} />
        {Array.from({length: 5}, (_, i) => (
          <rect key={i} x={-84 + i * 44} y={-176} width={22} height={40} fill={P.amber} opacity={(0.5 + 0.4 * Math.sin(t * 2.4 + i)) * glow} />
        ))}
        <path d="M-160,-190 Q-80,-208 20,-210 Q120,-208 200,-190 Q176,-184 166,-176 Q20,-198 -126,-176 Q-136,-184 -160,-190 Z" fill="#0e1124" stroke="#4a5596" strokeWidth={2} />
        <rect x={-30} y={-250} width={100} height={54} fill="#1a1f3c" stroke="#0a0c18" strokeWidth={3} />
        <rect x={-10} y={-240} width={60} height={30} fill={P.amber} opacity={0.7 * glow} />
        <path d="M-90,-250 Q-30,-266 20,-268 Q70,-266 130,-250 Q100,-244 94,-238 Q20,-256 -54,-238 Q-60,-244 -90,-250 Z" fill="#0e1124" stroke="#4a5596" strokeWidth={2} />
        <path d="M20,-268 L20,-300" stroke="#0e1124" strokeWidth={6} />
        {/* lanterns on the eaves */}
        {lanterns.map((lx, i) => {
          const sw = wind(t, i * 1.3) * 7;
          return (
            <g key={i} transform={`translate(${lx + 20},-100) rotate(${sw})`}>
              <line x1={0} y1={0} x2={0} y2={22} stroke="#0a0c18" strokeWidth={2} />
              <circle cx={0} cy={36} r={34} fill="url(#winGlow)" opacity={0.7 * glow} />
              <ellipse cx={0} cy={36} rx={11} ry={14} fill="#ff8a3c" />
              <ellipse cx={-3} cy={33} rx={4} ry={8} fill={P.amberHot} opacity={0.8} />
            </g>
          );
        })}
      </g>
    </svg>
  );
};

/** Layer 4 — the cliff ledge in the action plane, cel-shaded rock + windblown grass. */
export const Cliff: React.FC<{t: number; rim?: number; y?: number}> = ({t, rim = 0, y = 900}) => {
  const tufts = Array.from({length: 26}, (_, i) => ({x: 300 + i * 52 + rand(i) * 30, h: 26 + rand(i * 3) * 34, ph: i * 0.7}));
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
      <path
        d={`M200,${y + 10} Q600,${y - 26} 1000,${y - 18} Q1400,${y - 12} 1760,${y + 22} L1900,1500 L60,1500 Z`}
        fill={P.rock}
        stroke={P.line}
        strokeWidth={4}
      />
      {/* top-plane light */}
      <path d={`M220,${y + 8} Q600,${y - 26} 1000,${y - 18} Q1400,${y - 12} 1750,${y + 20} Q1380,${y + 18} 1000,${y + 14} Q600,${y + 10} 220,${y + 8} Z`} fill={P.rockLit} />
      {/* cracks + cel facets */}
      <path d={`M480,${y + 40} L560,${y + 120} L520,${y + 220} M1300,${y + 36} L1240,${y + 140} L1290,${y + 240} M900,${y + 50} L940,${y + 160}`} stroke={P.line} strokeWidth={3} fill="none" />
      <path d={`M60,1500 L200,${y + 10} Q260,${y + 60} 300,${y + 180} L240,1500 Z`} fill="#141830" />
      {rim > 0 && (
        <path d={`M220,${y + 6} Q600,${y - 28} 1000,${y - 20} Q1400,${y - 14} 1750,${y + 18}`} stroke={P.amber} strokeWidth={4} fill="none" opacity={rim} />
      )}
      {tufts.map((g, i) => {
        const s = wind(t, g.ph) * 10;
        const yy = y - 18 + Math.sin(i) * 6;
        return (
          <path
            key={i}
            d={`M${g.x - 8},${yy} Q${g.x - 10 - s * 0.5},${yy - g.h * 0.6} ${g.x - 14 - s},${yy - g.h} Q${g.x - 2 - s * 0.6},${yy - g.h * 0.5} ${g.x},${yy}
                Q${g.x + 2 - s * 0.4},${yy - g.h * 0.7} ${g.x + 6 - s * 1.2},${yy - g.h * 1.1} Q${g.x + 8 - s * 0.5},${yy - g.h * 0.4} ${g.x + 10},${yy} Z`}
            fill={P.grass}
            stroke={P.line}
            strokeWidth={1.6}
          />
        );
      })}
    </svg>
  );
};

/** Layer 5 — out-of-focus foreground: pre-blurred sprites (depth of field without per-frame blur) + bokeh. */
export const Foreground: React.FC<{t: number; side?: 'left' | 'right' | 'both'}> = ({t, side = 'both'}) => {
  const sw = wind(t, 5) * 6;
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
      {(side === 'left' || side === 'both') && (
        <image href={staticFile('sprites/fg_branch.png')} x={-260} y={-120} width={900} height={700} transform={`rotate(${sw * 0.4} -100 -50)`} />
      )}
      {(side === 'right' || side === 'both') && (
        <image href={staticFile('sprites/fg_rock.png')} x={1500} y={500 + sw} width={700} height={900} />
      )}
      {(
        [
          [180, 820, 120, 'bokeh_amber'],
          [1780, 210, 90, 'bokeh_amber'],
          [1640, 940, 140, 'bokeh_blue'],
          [90, 300, 80, 'bokeh_blue'],
        ] as [number, number, number, string][]
      ).map(([x, y, r, img], i) => (
        <image key={i} href={staticFile(`sprites/${img}.png`)} x={x - r} y={y - r + Math.sin(t + i) * 8} width={r * 2} height={r * 2} opacity={0.45} />
      ))}
    </svg>
  );
};

/** Atmospheric haze between depth planes — stands in for background blur (cheap, flat alpha). */
export const Haze: React.FC<{amount: number; color?: string}> = ({amount, color = '#7f8cc4'}) =>
  amount > 0.01 ? <div style={{position: 'absolute', inset: 0, background: color, opacity: amount}} /> : null;
