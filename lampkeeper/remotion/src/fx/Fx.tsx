import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {P} from '../lib/palette';
import {noise1, rand, wind} from '../lib/anim';
import {PERF} from '../lib/perf';

const svgProps = {
  width: '100%',
  height: '100%',
  viewBox: '0 0 1920 1080',
  preserveAspectRatio: 'xMidYMid slice',
  style: {overflow: 'visible' as const},
};

/** Kindle — pale amber flame with a blue core (Ren's qi). Drawn upright at (x,y) = base of the flame. Smooth 60 fps. */
export const QiFlame: React.FC<{x: number; y: number; s: number; t: number; power?: number; id?: string}> = ({
  x,
  y,
  s,
  t,
  power = 1,
  id = 'qf',
}) => {
  if (s <= 0.01) return null;
  const tongue = (k: number, h: number, w: number, ph: number) => {
    const sway = noise1(t * 6 + ph, k) * w * 0.6 + Math.sin(t * 11 + ph) * w * 0.15;
    const hh = h * (0.85 + 0.25 * noise1(t * 8 + ph * 3, k + 9));
    return `M${-w},0 C${-w * 1.1},${-hh * 0.35} ${-w * 0.4 + sway * 0.4},${-hh * 0.6} ${sway},${-hh}
            C${w * 0.5 + sway * 0.4},${-hh * 0.6} ${w * 1.1},${-hh * 0.35} ${w},0 Q0,${w * 0.7} ${-w},0 Z`;
  };
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <radialGradient id={`${id}halo`}>
          <stop offset="0%" stopColor={P.amberHot} stopOpacity={0.9} />
          <stop offset="30%" stopColor={P.amber} stopOpacity={0.45} />
          <stop offset="100%" stopColor={P.amber} stopOpacity={0} />
        </radialGradient>
        <linearGradient id={`${id}outer`} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0%" stopColor="#ff9a2e" />
          <stop offset="70%" stopColor={P.amber} />
          <stop offset="100%" stopColor="#fff1c4" stopOpacity={0.6} />
        </linearGradient>
      </defs>
      <circle cx={0} cy={-50} r={160 * power} fill={`url(#${id}halo)`} style={{mixBlendMode: PERF.noBlend ? undefined : 'screen'}} />
      <path d={tongue(1, 150 * power, 34, 0)} fill={`url(#${id}outer)`} opacity={0.92} />
      <path d={tongue(2, 110 * power, 26, 1.7)} fill={P.amberHot} opacity={0.95} />
      <path d={tongue(3, 70 * power, 16, 3.1)} fill={P.flameBlue} />
      <path d={tongue(4, 38 * power, 8, 4.4)} fill={P.flameCore} />
      {/* licking sparks */}
      {Array.from({length: 8}, (_, i) => {
        const life = (t * 1.6 + rand(i)) % 1;
        const sx = (rand(i * 3) - 0.5) * 60 + Math.sin(t * 5 + i) * 10 * life;
        const sy = -40 - life * 200 * power;
        return <circle key={i} cx={sx} cy={sy} r={3 * (1 - life)} fill={P.amberHot} opacity={1 - life} />;
      })}
    </g>
  );
};

/** Anime focus lines (concentration lines) converging on (cx,cy). Redrawn on twos for a hand-made feel. */
export const SpeedLines: React.FC<{cx: number; cy: number; f: number; amount: number; inner?: number; color?: string}> = ({
  cx,
  cy,
  f,
  amount,
  inner = 300,
  color = '#ffffff',
}) => {
  if (amount <= 0.01) return null;
  const seed = Math.floor(f / 2);
  const n = 90;
  return (
    <svg {...svgProps}>
      {Array.from({length: n}, (_, i) => {
        const a = (i / n) * Math.PI * 2 + rand(seed * 31 + i) * 0.06;
        const r0 = inner + rand(seed * 7 + i) * 260;
        const r1 = 1500;
        const w = 1.5 + rand(seed * 13 + i) * 7;
        const x0 = cx + Math.cos(a) * r0;
        const y0 = cy + Math.sin(a) * r0;
        const nx = -Math.sin(a) * w;
        const ny = Math.cos(a) * w;
        const x1 = cx + Math.cos(a) * r1;
        const y1 = cy + Math.sin(a) * r1;
        return (
          <polygon
            key={i}
            points={`${x0},${y0} ${x1 + nx},${y1 + ny} ${x1 - nx},${y1 - ny}`}
            fill={color}
            opacity={amount * (0.35 + rand(seed + i * 5) * 0.6)}
          />
        );
      })}
    </svg>
  );
};

/** Horizontal speed lines for dashes (direction +1 right / -1 left). */
export const DashLines: React.FC<{f: number; amount: number; dir?: number; color?: string}> = ({f, amount, dir = 1, color = '#e6ecff'}) => {
  if (amount <= 0.01) return null;
  const seed = Math.floor(f / 2);
  return (
    <svg {...svgProps}>
      {Array.from({length: 46}, (_, i) => {
        const y = rand(seed * 3 + i) * 1080;
        const len = 300 + rand(seed * 5 + i) * 900;
        const x = ((rand(seed * 7 + i) * 2400 + f * 90 * dir) % 2400) - 240;
        return (
          <rect key={i} x={dir > 0 ? x - len : x} y={y} width={len} height={1 + rand(i) * 4} fill={color} opacity={amount * (0.25 + rand(i * 9) * 0.5)} />
        );
      })}
    </svg>
  );
};

/** Lens flare: hot core + anamorphic streak + ghosts mirrored through the frame centre. */
export const LensFlare: React.FC<{x: number; y: number; power: number; color?: string; t?: number}> = ({x, y, power, color = P.amber, t = 0}) => {
  if (power <= 0.01) return null;
  const cx = 960;
  const cy = 540;
  const ghosts = [0.35, 0.7, 1.15, 1.5, 1.9];
  return (
    <svg {...svgProps} style={{overflow: 'visible', mixBlendMode: PERF.noBlend ? undefined : 'screen'}}>
      <defs>
        <radialGradient id="lfCore">
          <stop offset="0%" stopColor="#ffffff" stopOpacity={1} />
          <stop offset="20%" stopColor={P.amberHot} stopOpacity={0.8} />
          <stop offset="100%" stopColor={color} stopOpacity={0} />
        </radialGradient>
        <linearGradient id="lfStreak" x1="0" x2="1">
          <stop offset="0%" stopColor="#7fd4ff" stopOpacity={0} />
          <stop offset="50%" stopColor="#ffffff" stopOpacity={0.95} />
          <stop offset="100%" stopColor="#7fd4ff" stopOpacity={0} />
        </linearGradient>
        <radialGradient id="lfGhost">
          <stop offset="60%" stopColor={color} stopOpacity={0} />
          <stop offset="92%" stopColor={color} stopOpacity={0.5} />
          <stop offset="100%" stopColor={color} stopOpacity={0} />
        </radialGradient>
      </defs>
      <circle cx={x} cy={y} r={260 * power} fill="url(#lfCore)" opacity={power} />
      <rect x={x - 1300 * power} y={y - 5 * power} width={2600 * power} height={10 * power} fill="url(#lfStreak)" opacity={power} />
      <rect x={x - 700 * power} y={y - 1.5} width={1400 * power} height={3} fill="#fff" opacity={power * 0.9} />
      {/* star burst */}
      {Array.from({length: 6}, (_, i) => {
        const a = (i / 6) * Math.PI + t * 0.3;
        const L = 220 * power;
        return (
          <line key={i} x1={x - Math.cos(a) * L} y1={y - Math.sin(a) * L} x2={x + Math.cos(a) * L} y2={y + Math.sin(a) * L} stroke="#fff" strokeWidth={1.5} opacity={power * 0.5} />
        );
      })}
      {ghosts.map((k, i) => {
        const gx = x + (cx - x) * k * 2;
        const gy = y + (cy - y) * k * 2;
        const r = (30 + i * 24) * power;
        return <circle key={i} cx={gx} cy={gy} r={r} fill={i % 2 ? 'url(#lfGhost)' : color} opacity={power * (i % 2 ? 0.8 : 0.12)} />;
      })}
    </svg>
  );
};

/** God rays from a light source (moon), slowly breathing. */
export const GodRays: React.FC<{x: number; y: number; t: number; power?: number; color?: string}> = ({x, y, t, power = 1, color = '#c9d4ff'}) => (
  <svg {...svgProps} style={{overflow: 'visible', mixBlendMode: PERF.noBlend ? undefined : 'screen'}}>
    <defs>
      <radialGradient id="rayFade" cx={x / 1920} cy={y / 1080} r="1" gradientUnits="objectBoundingBox">
        <stop offset="0%" stopColor={color} stopOpacity={0.5} />
        <stop offset="60%" stopColor={color} stopOpacity={0} />
      </radialGradient>
    </defs>
    {Array.from({length: 11}, (_, i) => {
      const a = Math.PI * 0.35 + (i / 10) * Math.PI * 0.6 + Math.sin(t * 0.4 + i) * 0.02;
      const w = 0.03 + rand(i * 4) * 0.05;
      const L = 2200;
      const p1 = `${x + Math.cos(a - w) * L},${y + Math.sin(a - w) * L}`;
      const p2 = `${x + Math.cos(a + w) * L},${y + Math.sin(a + w) * L}`;
      return <polygon key={i} points={`${x},${y} ${p1} ${p2}`} fill="url(#rayFade)" opacity={power * (0.25 + 0.2 * Math.sin(t * 0.9 + i * 2))} />;
    })}
  </svg>
);

/** Wind-carried particles: embers (rise), petals (tumble), fireflies (drift). Smooth 60 fps. */
export const Particles: React.FC<{
  t: number;
  kind: 'embers' | 'petals' | 'fireflies' | 'sparks';
  count?: number;
  seed?: number;
  area?: [number, number, number, number];
  power?: number;
  origin?: {x: number; y: number};
}> = ({t, kind, count = 40, seed = 1, area = [-200, -100, 2300, 1300], power = 1, origin}) => {
  const [ax, ay, aw, ah] = area;
  return (
    <svg {...svgProps}>
      {Array.from({length: count}, (_, i) => {
        const r0 = rand(i * 1.3 + seed * 17);
        const r1 = rand(i * 2.9 + seed * 31);
        const r2 = rand(i * 5.1 + seed * 7);
        if (kind === 'sparks' && origin) {
          // radial burst from origin; t = seconds since burst
          const a = r0 * Math.PI * 2;
          const sp = 600 + r1 * 1500;
          const life = Math.max(0, 1 - t / (0.45 + r2 * 0.5));
          if (life <= 0) return null;
          const d = sp * t * (1 - t * 0.6);
          const x = origin.x + Math.cos(a) * d;
          const y = origin.y + Math.sin(a) * d + 400 * t * t;
          const tail = 40 * life * power;
          return (
            <line key={i} x1={x} y1={y} x2={x - Math.cos(a) * tail} y2={y - Math.sin(a) * tail} stroke={i % 3 ? P.amberHot : P.flameBlue} strokeWidth={3 * life + 1} opacity={life} strokeLinecap="round" />
          );
        }
        if (kind === 'embers') {
          const speed = 60 + r1 * 120;
          const life = (t * speed + r0 * ah) % ah;
          const x = ax + r2 * aw + Math.sin(t * 1.5 + i) * 30 - life * 0.35;
          const y = ay + ah - life;
          const fl = 0.5 + 0.5 * Math.sin(t * 9 + i * 3);
          return <circle key={i} cx={x} cy={y} r={1.5 + r1 * 3} fill={i % 4 ? P.amber : P.flameBlue} opacity={power * (0.4 + 0.6 * fl) * Math.min(1, life / 120)} />;
        }
        if (kind === 'petals') {
          const speed = 120 + r1 * 160;
          const life = (t * speed + r0 * aw) % aw;
          const x = ax + aw - life;
          const y = ay + r2 * ah + Math.sin(t * 2 + i) * 50 + life * 0.18 + wind(t, i) * 12;
          const rot = t * (90 + r1 * 200) + i * 40;
          return (
            <g key={i} transform={`translate(${x},${y}) rotate(${rot}) scale(${0.7 + r2 * 0.8}, ${0.4 + 0.6 * Math.abs(Math.sin(t * 3 + i))})`}>
              <path d="M0,-8 C6,-6 8,4 0,9 C-8,4 -6,-6 0,-8 Z" fill={i % 3 ? '#f7c6d4' : '#ffe1ea'} opacity={0.85 * power} />
            </g>
          );
        }
        // fireflies
        const x = ax + r0 * aw + Math.sin(t * 0.7 + i * 1.7) * 40;
        const y = ay + r1 * ah + Math.cos(t * 0.9 + i) * 30;
        const fl = 0.5 + 0.5 * Math.sin(t * 3 + i * 2.3);
        return (
          <g key={i}>
            <circle cx={x} cy={y} r={10} fill={P.amber} opacity={0.12 * fl * power} />
            <circle cx={x} cy={y} r={2.2} fill={P.amberHot} opacity={fl * power} />
          </g>
        );
      })}
    </svg>
  );
};

/** Film grain (pre-rendered tiles, a different tile + offset every frame) + vignette. */
export const FilmLook: React.FC<{f: number; grain?: number; vignette?: number}> = ({f, grain = 0.09, vignette = 0.65}) => {
  const tile = f % 4;
  const ox = Math.floor(rand(f * 1.7) * 512);
  const oy = Math.floor(rand(f * 3.3) * 512);
  return (
    <>
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 45%, rgba(4,4,12,${vignette}) 100%)`,
        }}
      />
      {!PERF.noGrain && <AbsoluteFill
        style={{
          backgroundImage: `url(${staticFile(`grain/g${tile}.png`)})`,
          backgroundPosition: `${ox}px ${oy}px`,
          backgroundSize: '512px 512px',
          opacity: grain * 6,
        }}
      />}
    </>
  );
};

/** Full-frame flash (white or tinted) — impact frames. */
export const Flash: React.FC<{amount: number; color?: string; invert?: boolean}> = ({amount, color = '#fff', invert}) =>
  amount > 0.01 ? (
    <AbsoluteFill style={{background: color, opacity: amount, mixBlendMode: invert ? 'difference' : 'normal'}} />
  ) : null;

/** Cinematic letterbox bars (2.39:1 inside 16:9 when amount = 1). */
export const Letterbox: React.FC<{amount: number}> = ({amount}) => {
  const h = 132 * amount;
  return (
    <>
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: h, background: '#000'}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: h, background: '#000'}} />
    </>
  );
};

/** Burned-in subtitle in the series style (Ren amber, System gold, villains silver). */
export const Subtitle: React.FC<{text: string; speaker: string; opacity: number; bottom?: number}> = ({text, speaker, opacity, bottom = 70}) => {
  const col: Record<string, string> = {
    Narrator: '#ffffff',
    Ren: '#ffd9a0',
    System: '#ffe6a8',
    Eel: '#cfe0ff',
    AhMei: '#ffd0dc',
    WuShen: '#d8dde8',
    Lan: '#ffc0b4',
    Jun: '#c8f0b0',
    Tao: '#b8f0e0',
    SuQing: '#f6e2b0',
    QiaoBai: '#a8d8ff',
    Gao: '#dccaf4',
    Feng: '#e8f0ff',
    YinYu: '#e0c8ff',
    Announcer: '#ffffff',
    Ox: '#f0c8a0',
    Cultist: '#9fe8dc',
    GaoTide: '#9ff0ff',
    Patriarch: '#eef2fa',
    Guard: '#d8d0e8',
    GuSheng: '#e8c8ff',
    MoShou: '#cfe4ee',
    Registrar: '#f0d890',
    Demon: '#ff6a7a',
    SystemDemon: '#ff9aa6',
    YeHua: '#d8a8e0',
    HeiLang: '#e8b878',
    Nangong: '#a8c8ff',
    Abbot: '#f0c890',
    MeiRuyi: '#ffb8cc',
    NangongAo: '#c8d4f0',
    Auditor: '#fff2c8',
    SongLian: '#b8e8e0',
    Scraper: '#e4e4ec',
    Collector: '#c8ccd8',
    QianBao: '#ffd860',
    Auctioneer: '#ffd890',
    SystemLan: '#ffc0b4',
  };
  if (!text || opacity <= 0.01) return null;
  return (
    <div
      style={{
        position: 'absolute',
        left: 120,
        right: 120,
        bottom,
        textAlign: 'center',
        fontFamily: 'LKSans, Inter, sans-serif',
        fontSize: 46,
        fontWeight: 700,
        color: col[speaker] ?? '#fff',
        opacity,
        textShadow: '0 0 6px #000, 0 2px 4px #000, 2px 2px 0 #000, -2px -2px 0 #000, 2px -2px 0 #000, -2px 2px 0 #000',
        letterSpacing: 0.5,
      }}
    >
      {text}
    </div>
  );
};

export {Img};
