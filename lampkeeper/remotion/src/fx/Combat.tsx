import React from 'react';
import {P} from '../lib/palette';
import {clamp, rand} from '../lib/anim';

type Pt = {x: number; y: number};

/** Points along a travelling-wave whip from `a` (hand) toward `b` (target). u = how far it has extended (0..1). */
export const whipPoints = (a: Pt, b: Pt, u: number, t: number, amp = 60, bow = -120, n = 28, rigid = 0): Pt[] => {
  const pts: Pt[] = [];
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const L = Math.hypot(dx, dy) || 1;
  const nx = -dy / L;
  const ny = dx / L;
  for (let i = 0; i <= n; i++) {
    const s = (i / n) * u;
    const wave = Math.sin(s * Math.PI * 3 - t * 14) * amp * s * (1 - rigid);
    const arc = Math.sin(s * Math.PI) * bow;
    pts.push({x: a.x + dx * s + nx * (wave + arc), y: a.y + dy * s + ny * (wave + arc)});
  }
  return pts;
};

/** Black Undertow — black-water whip with silver foam, tapered, with a glowing "wick point" (Ren's Snuff target). */
export const WaterWhip: React.FC<{pts: Pt[]; t: number; wick?: number; frozen?: number}> = ({pts, t, wick = 0, frozen = 0}) => {
  if (pts.length < 2) return null;
  const segs = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const k = i / (pts.length - 1);
    const w = 26 * (1 - k * 0.8);
    segs.push(
      <line key={'b' + i} x1={pts[i].x} y1={pts[i].y} x2={pts[i + 1].x} y2={pts[i + 1].y} stroke={P.water} strokeWidth={w + 6} strokeLinecap="round" />,
    );
  }
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p.x},${p.y}`).join(' ');
  const wp = pts[Math.floor(pts.length * 0.62)];
  return (
    <g>
      <path d={d} stroke="#000" strokeWidth={40} strokeLinecap="round" fill="none" opacity={0.25} />
      {segs}
      <path d={d} stroke="#16233a" strokeWidth={8} strokeLinecap="round" fill="none" />
      <path d={d} stroke={P.silver} strokeWidth={3} strokeDasharray="14 22" strokeDashoffset={-t * 300} fill="none" opacity={0.9 - frozen * 0.4} />
      {pts.map((p, i) =>
        i % 3 === 1 ? (
          <circle key={'f' + i} cx={p.x + Math.sin(t * 20 + i) * 8} cy={p.y + Math.cos(t * 17 + i) * 8} r={3 + (i % 2) * 2} fill={P.silver} opacity={0.75} />
        ) : null,
      )}
      {wick > 0.01 && wp && (
        <g>
          <circle cx={wp.x} cy={wp.y} r={40 * wick} fill="#e8f0ff" opacity={0.25 * wick} />
          <circle cx={wp.x} cy={wp.y} r={9 * wick} fill="#ffffff" />
          <circle cx={wp.x} cy={wp.y} r={18 * wick} fill="none" stroke="#fff" strokeWidth={2} opacity={0.7 * wick} />
        </g>
      )}
    </g>
  );
};

/** Droplets a whip breaks into (age in seconds since burst). */
export const Droplets: React.FC<{pts: Pt[]; age: number; seed?: number}> = ({pts, age, seed = 1}) => {
  if (age < 0 || age > 1.4) return null;
  return (
    <g>
      {pts.flatMap((p, i) =>
        [0, 1].map((j) => {
          const r0 = rand(i * 7 + j * 3 + seed);
          const vx = (r0 - 0.5) * 500;
          const vy = -200 - rand(i * 5 + j + seed) * 400;
          const x = p.x + vx * age;
          const y = p.y + vy * age + 900 * age * age;
          const life = clamp(1 - age / 1.4);
          return <ellipse key={`${i}-${j}`} cx={x} cy={y} rx={4 + r0 * 5} ry={6 + r0 * 6} fill={j ? P.silver : '#0b1220'} opacity={life} />;
        }),
      )}
    </g>
  );
};

/** Expanding shockwave rings (age in s). */
export const Shockwave: React.FC<{x: number; y: number; age: number; color?: string; size?: number; squash?: number}> = ({
  x,
  y,
  age,
  color = '#ffe2a0',
  size = 1,
  squash = 0.45,
}) => {
  if (age < 0 || age > 0.7) return null;
  const k = age / 0.7;
  return (
    <g>
      {[0, 0.12, 0.24].map((o, i) => {
        const kk = clamp((age - o * 0.4) / 0.7);
        if (kk <= 0) return null;
        const r = (60 + 900 * Math.pow(kk, 0.6)) * size;
        return <ellipse key={i} cx={x} cy={y} rx={r} ry={r * squash} fill="none" stroke={i ? '#ffffff' : color} strokeWidth={(30 - i * 8) * (1 - kk)} opacity={1 - kk} />;
      })}
      <circle cx={x} cy={y} r={70 * size * (1 - k)} fill="#fff" opacity={(1 - k) * 0.7} />
    </g>
  );
};

/** Rock debris + dust from a ground impact. */
export const Debris: React.FC<{x: number; y: number; age: number; seed?: number; count?: number; power?: number}> = ({x, y, age, seed = 3, count = 18, power = 1}) => {
  if (age < 0 || age > 1.6) return null;
  return (
    <g>
      {Array.from({length: 6}, (_, i) => {
        const k = clamp(age / 1.2);
        const dx = (rand(i + seed) - 0.5) * 300 * k * power;
        return <circle key={'d' + i} cx={x + dx} cy={y - 20 - k * 60} r={(40 + rand(i * 3 + seed) * 50) * (0.4 + k) * power} fill="#8a90b0" opacity={(1 - k) * 0.35} />;
      })}
      {Array.from({length: count}, (_, i) => {
        const a = -Math.PI * (0.1 + rand(i * 2 + seed) * 0.8);
        const sp = (300 + rand(i * 5 + seed) * 700) * power;
        const px = x + Math.cos(a) * sp * age;
        const py = y + Math.sin(a) * sp * age + 1400 * age * age;
        const s = 6 + rand(i + seed * 9) * 14;
        const r = age * (200 + rand(i) * 600);
        if (py > y + 60) return null;
        return (
          <polygon
            key={i}
            points={`${-s},${-s * 0.6} ${s * 0.8},${-s} ${s},${s * 0.5} ${-s * 0.4},${s}`}
            transform={`translate(${px},${py}) rotate(${r})`}
            fill={i % 3 ? P.rock : P.rockLit}
            stroke={P.line}
            strokeWidth={2}
          />
        );
      })}
    </g>
  );
};

/** Ground crack decal that appears at an impact point. */
export const Crack: React.FC<{x: number; y: number; k: number; seed?: number}> = ({x, y, k, seed = 1}) => {
  if (k <= 0) return null;
  return (
    <g opacity={Math.min(1, k * 1.5)}>
      {Array.from({length: 7}, (_, i) => {
        const a = (i / 7) * Math.PI * 2 + rand(i + seed);
        const L = (60 + rand(i * 3 + seed) * 140) * k;
        const mx = x + Math.cos(a) * L * 0.5 + (rand(i * 9) - 0.5) * 20;
        const my = y + Math.sin(a) * L * 0.18;
        return <path key={i} d={`M${x},${y} L${mx},${my} L${x + Math.cos(a) * L},${y + Math.sin(a) * L * 0.3}`} stroke={P.line} strokeWidth={4} fill="none" />;
      })}
      <ellipse cx={x} cy={y} rx={50 * k} ry={12 * k} fill="#0a0c18" opacity={0.7} />
    </g>
  );
};

/** Smear arc (sword / palm path) — a crescent of light. */
export const Smear: React.FC<{x: number; y: number; r: number; a0: number; a1: number; k: number; color?: string; width?: number}> = ({
  x,
  y,
  r,
  a0,
  a1,
  k,
  color = '#fff1c4',
  width = 60,
}) => {
  if (k <= 0.01 || k >= 1) return null;
  const head = a0 + (a1 - a0) * Math.min(1, k * 1.6);
  const tail = a0 + (a1 - a0) * Math.max(0, k * 1.6 - 0.6);
  const p = (a: number, rr: number) => `${x + Math.cos(a) * rr},${y + Math.sin(a) * rr}`;
  const large = Math.abs(head - tail) > Math.PI ? 1 : 0;
  const sweep = a1 > a0 ? 1 : 0;
  const w = width * Math.sin(k * Math.PI);
  return (
    <path
      d={`M${p(tail, r)} A${r},${r} 0 ${large} ${sweep} ${p(head, r)} L${p(head, r - w)} A${r - w},${r - w} 0 ${large} ${1 - sweep} ${p(tail, r - w * 0.2)} Z`}
      fill={color}
      opacity={0.85 * Math.sin(k * Math.PI)}
    />
  );
};
