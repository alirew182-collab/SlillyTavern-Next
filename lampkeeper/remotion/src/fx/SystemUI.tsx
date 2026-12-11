import React from 'react';
import {P} from '../lib/palette';
import {BACK, clamp, rand, ramp} from '../lib/anim';
import {FONT} from '../lib/fonts';

/**
 * The Lamp's System window: warm paper-lantern panel, gold frame, brush title, ink text.
 * age = frames since it opened; dur = frames it stays. glitch = red-ink tear (System slipping into Lan).
 */
export const SystemWindow: React.FC<{
  title: string;
  lines: string[];
  age: number;
  dur: number;
  x?: number;
  y?: number;
  w?: number;
  glitch?: boolean;
  scale?: number;
  theme?: string;
}> = ({title, lines, age, dur, x = 960, y = 300, w = 760, glitch = false, scale = 1, theme}) => {
  // 'demon': the rewritten System of the Forgotten Seat — black lacquer, crimson frame, pale bone ink
  // 'creep' (ep15): the demon window with a thin sea-green edge (the sea getting into the wick); 'tide': fully green
  const tide = theme === 'tide';
  const creep = theme === 'creep';
  const dm = theme === 'demon' || tide || creep;
  const gold = tide ? '#2fc890' : dm ? '#c8283c' : P.sysGold;
  const ink = dm ? '#f2e6dc' : P.sysInk;
  if (age < 0 || age > dur) return null;
  const open = ramp(age, 0, 14, BACK);
  const close = ramp(age, dur - 12, dur);
  const s = (0.6 + 0.4 * open) * (1 - close * 0.15) * scale;
  const o = Math.min(ramp(age, 0, 6), 1 - close);
  const h = 120 + lines.length * 58;
  const jitter = glitch && Math.floor(age / 3) % 5 === 0 ? (rand(age) - 0.5) * 24 : 0;
  const shown = Math.floor(clamp((age - 8) / 1.2, 0, 999)); // typewriter: characters revealed
  let budget = shown;
  return (
    <div
      style={{
        position: 'absolute',
        left: x - w / 2 + jitter,
        top: y - h / 2,
        width: w,
        height: h,
        transform: `scale(${s})`,
        opacity: o,
        transformOrigin: 'center',
      }}
    >
      <svg width={w} height={h} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <defs>
          <linearGradient id="sysPaper" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor={dm ? '#24161c' : '#fbefcf'} />
            <stop offset="100%" stopColor={dm ? '#0c0709' : P.sysPaper} />
          </linearGradient>
        </defs>
        <rect x={-30} y={-30} width={w + 60} height={h + 60} rx={30} fill={tide ? '#2fe0a0' : dm ? '#ff2a4a' : P.amber} opacity={dm ? 0.22 : 0.18} />
        <rect x={0} y={0} width={w} height={h} rx={14} fill="url(#sysPaper)" stroke={gold} strokeWidth={5} />
        <rect x={10} y={10} width={w - 20} height={h - 20} rx={8} fill="none" stroke={creep ? '#2fe0a0' : gold} strokeWidth={creep ? 2.5 : 1.5} opacity={0.7} />
        {/* lantern ribs */}
        {[0.25, 0.5, 0.75].map((k) => (
          <line key={k} x1={w * k} y1={14} x2={w * k} y2={h - 14} stroke={gold} strokeWidth={1} opacity={0.15} />
        ))}
        {/* tiny lamp icon */}
        <g transform={`translate(44,48)`}>
          <ellipse cx={0} cy={6} rx={16} ry={8} fill={dm ? '#3a1a22' : P.sysInk} />
          <path d={`M0,-22 C6,-12 8,-4 0,4 C-8,-4 -6,-12 0,-22 Z`} fill={tide ? '#2fe0a0' : dm ? '#ff2a4a' : P.amber} />
          <path d={`M0,-12 C3,-6 3,-2 0,2 C-3,-2 -3,-6 0,-12 Z`} fill={dm ? '#0a0406' : P.flameBlue} />
        </g>
        <line x1={24} y1={84} x2={w - 24} y2={84} stroke={gold} strokeWidth={2} />
        {glitch && (
          <path d={`M${w * 0.62},0 L${w * 0.58},${h * 0.4} L${w * 0.66},${h * 0.55} L${w * 0.6},${h}`} stroke={P.sysRed} strokeWidth={4} fill="none" opacity={0.85} />
        )}
      </svg>
      <div
        style={{
          position: 'absolute',
          left: 80,
          top: 22,
          fontFamily: FONT.brush,
          fontSize: 44,
          color: tide ? '#5fe8b8' : dm ? '#ff4a5e' : glitch ? P.sysRed : P.sysInk,
          textShadow: creep ? '0 0 10px #2fe0a0' : undefined,
          letterSpacing: 2,
        }}
      >
        {title}
      </div>
      {lines.map((ln, i) => {
        const vis = ln.slice(0, Math.max(0, budget));
        budget -= ln.length;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: 40,
              right: 30,
              top: 100 + i * 58,
              fontFamily: FONT.sub,
              fontWeight: 600,
              fontSize: 36,
              color: ink,
              whiteSpace: 'nowrap',
            }}
          >
            {vis}
          </div>
        );
      })}
    </div>
  );
};

/** Life Lamp tag that floats above someone: a small lamp + NAME · OIL. */
export const LampTag: React.FC<{name: string; oil: string; age: number; dur: number; x: number; y: number; red?: boolean}> = ({
  name,
  oil,
  age,
  dur,
  x,
  y,
  red,
}) => {
  if (age < 0 || age > dur) return null;
  const o = Math.min(ramp(age, 0, 10), 1 - ramp(age, dur - 10, dur));
  const bob = Math.sin(age / 20) * 6;
  return (
    <div style={{position: 'absolute', left: x - 220, top: y - 60 + bob, width: 440, height: 120, opacity: o, textAlign: 'center'}}>
      <svg width={440} height={70} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        <circle cx={220} cy={34} r={46} fill={P.amber} opacity={0.22} />
        <path d="M206,16 L234,16 L240,48 L200,48 Z" fill="#3a2414" stroke={P.sysGold} strokeWidth={2} />
        <path d={`M220,${20} C228,30 230,38 220,46 C210,38 212,30 220,20 Z`} fill={red ? P.sysRed : P.amber} />
        <path d="M220,32 C223,37 223,41 220,44 C217,41 217,37 220,32 Z" fill={P.flameBlue} />
      </svg>
      <div
        style={{
          position: 'absolute',
          top: 66,
          left: 0,
          right: 0,
          fontFamily: FONT.title,
          fontWeight: 700,
          fontSize: 30,
          color: red ? '#ff9a8a' : P.amberHot,
          textShadow: '0 0 10px #000, 0 2px 3px #000',
          letterSpacing: 2,
        }}
      >
        {name} · {oil.includes(':') ? oil : `OIL: ${oil}`}
      </div>
    </div>
  );
};

/** Big title card text block (Cinzel title + brush subtitle). */
export const TitleText: React.FC<{title: string; sub?: string; age: number; dur: number; y?: number; size?: number}> = ({title, sub, age, dur, y = 470, size = 110}) => {
  const o = Math.min(ramp(age, 0, 18), 1 - ramp(age, dur - 16, dur));
  const spread = 14 - ramp(age, 0, 60) * 8;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: y - size, textAlign: 'center', opacity: o}}>
      <div
        style={{
          fontFamily: FONT.title,
          fontWeight: 700,
          fontSize: size,
          letterSpacing: spread,
          color: '#fff4dc',
          textShadow: `0 0 30px ${P.amber}, 0 0 6px #000`,
        }}
      >
        {title}
      </div>
      {sub && (
        <div style={{fontFamily: FONT.brush, fontSize: size * 0.48, color: P.amber, marginTop: 10, textShadow: '0 0 12px #000'}}>{sub}</div>
      )}
    </div>
  );
};
