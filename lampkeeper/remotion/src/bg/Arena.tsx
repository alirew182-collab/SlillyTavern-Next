import React from 'react';
import {P} from '../lib/palette';
import {rand, wind} from '../lib/anim';

/** Time of day for the Nine Peaks sets. Every colour of the set comes from here. */
export type Tod = 'dawn' | 'morning' | 'day' | 'noon' | 'dusk' | 'night';

export const TOD: Record<Tod, {sky: string[]; sun: string; sunY: number; far: string; mid: string; near: string; rim: string; stone: string; stoneLit: string; stoneDark: string; mist: string; tint: string; tintA: number; crowd: string}> = {
  dawn: {sky: ['#27305e', '#8a5a86', '#f09a7a', '#ffd9a0'], sun: '#ffd28a', sunY: 700, far: '#6a5f8e', mid: '#45406c', near: '#2c2a4a', rim: '#ffc48a', stone: '#8a7f8a', stoneLit: '#c9a99a', stoneDark: '#4a4258', mist: '#f3c6b0', tint: '#ff9a6a', tintA: 0.06, crowd: '#3a3550'},
  morning: {sky: ['#3a6fb8', '#79aee0', '#c9e4f6', '#f4f0de'], sun: '#fff6dc', sunY: 260, far: '#8ea4c8', mid: '#6582aa', near: '#3f5478', rim: '#fff1cf', stone: '#b7ae9e', stoneLit: '#e4dccb', stoneDark: '#7a7266', mist: '#e8f0fa', tint: '#fff3d6', tintA: 0.03, crowd: '#4a5068'},
  day: {sky: ['#2f68b4', '#6aa6de', '#bfe0f6', '#eef4ea'], sun: '#ffffff', sunY: 150, far: '#8aa2c8', mid: '#5e7ca6', near: '#3a5074', rim: '#ffffff', stone: '#b9b2a2', stoneLit: '#e8e0ce', stoneDark: '#7a7266', mist: '#e6f0fa', tint: '#ffffff', tintA: 0, crowd: '#465068'},
  noon: {sky: ['#2a62b0', '#62a2dc', '#b8dcf4', '#eaf2ea'], sun: '#ffffff', sunY: 120, far: '#88a0c6', mid: '#5a78a2', near: '#384e72', rim: '#ffffff', stone: '#bdb5a3', stoneLit: '#ece4d0', stoneDark: '#7e7668', mist: '#e6f0fa', tint: '#ffffff', tintA: 0, crowd: '#465068'},
  dusk: {sky: ['#241a44', '#7a3a6a', '#e0645a', '#ffc070'], sun: '#ffb060', sunY: 640, far: '#5a3a6a', mid: '#3c2850', near: '#241a36', rim: '#ffb070', stone: '#7a5a64', stoneLit: '#d08a6a', stoneDark: '#3e2c40', mist: '#f0907a', tint: '#ff7a4a', tintA: 0.08, crowd: '#2a1e34'},
  night: {sky: [P.skyTop, P.skyMid, P.skyLow, P.horizon], sun: P.moon, sunY: 230, far: '#2a3462', mid: '#1c2448', near: '#121834', rim: '#8fa0e0', stone: '#3a3f5e', stoneLit: '#5a6290', stoneDark: '#1a1e34', mist: '#7f8cc4', tint: '#1a2460', tintA: 0.12, crowd: '#0c0f20'},
};

const svg = (children: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {children}
  </svg>
);

/** Sky with sun / day moon, soft cloud banks. Night uses the series' Sky (Heaven's Lantern). */
export const DaySky: React.FC<{t: number; tod: Tod; moon?: boolean}> = ({t, tod, moon}) => {
  const c = TOD[tod];
  const sunX = tod === 'dawn' ? 1500 : tod === 'dusk' ? 420 : 1450;
  return svg(
    <>
      <defs>
        <linearGradient id={`dsky${tod}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={c.sky[0]} />
          <stop offset="45%" stopColor={c.sky[1]} />
          <stop offset="78%" stopColor={c.sky[2]} />
          <stop offset="100%" stopColor={c.sky[3]} />
        </linearGradient>
        <radialGradient id={`dsun${tod}`}>
          <stop offset="0%" stopColor={c.sun} stopOpacity={0.95} />
          <stop offset="18%" stopColor={c.sun} stopOpacity={0.55} />
          <stop offset="100%" stopColor={c.sun} stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={-700} y={-500} width={3320} height={2100} fill={`url(#dsky${tod})`} />
      <circle cx={sunX} cy={c.sunY} r={tod === 'dusk' || tod === 'dawn' ? 520 : 380} fill={`url(#dsun${tod})`} />
      <circle cx={sunX} cy={c.sunY} r={tod === 'dusk' || tod === 'dawn' ? 70 : 46} fill={c.sun} opacity={0.95} />
      {/* the pale daytime moon: Heaven's Lantern never quite leaves */}
      {(moon ?? true) && (
        <g opacity={tod === 'dusk' ? 0.75 : 0.5}>
          <circle cx={560} cy={210} r={52} fill="#f4f6ff" />
          <ellipse cx={560} cy={210} rx={22} ry={52} fill="none" stroke="#b9bfdc" strokeWidth={2} opacity={0.5} />
        </g>
      )}
      {[0, 1, 2, 3].map((k) => {
        const x = ((t * (8 + k * 4) + k * 640) % 3000) - 800;
        const y = 300 + k * 90 - (k % 2) * 30;
        return (
          <path
            key={k}
            d={`M${x},${y} q140,-60 300,-14 q110,-48 240,-4 q150,-26 260,20 q-360,40 -800,-2 Z`}
            fill={tod === 'night' ? '#363b70' : '#ffffff'}
            opacity={tod === 'dusk' ? 0.28 : tod === 'dawn' ? 0.32 : 0.55}
          />
        );
      })}
    </>,
  );
};

/** The Nine Peaks: needle mountains with tiny pagodas, wrapped in mist. */
export const NinePeaks: React.FC<{t: number; tod: Tod; tone: 'far' | 'mid'}> = ({t, tod, tone}) => {
  const c = TOD[tod];
  const far = tone === 'far';
  const peaks = far
    ? [[-300, 330], [80, 220], [380, 300], [700, 170], [1000, 250], [1290, 140], [1600, 260], [1900, 200], [2200, 300]]
    : [[-200, 560], [260, 470], [760, 520], [1220, 440], [1700, 500], [2150, 460]];
  const col = far ? c.far : c.mid;
  return svg(
    <>
      <defs>
        <linearGradient id={`pm${tod}${tone}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={c.mist} stopOpacity={0} />
          <stop offset="100%" stopColor={c.mist} stopOpacity={far ? 0.6 : 0.4} />
        </linearGradient>
      </defs>
      {peaks.map(([x, top], i) => {
        const w = far ? 190 + rand(i * 3) * 80 : 300 + rand(i * 5) * 120;
        const base = far ? 800 : 900;
        return (
          <g key={i}>
            <path
              d={`M${x - w},${base + 200} C${x - w * 0.5},${base - 60} ${x - w * 0.24},${top + 120} ${x - 18},${top} L${x + 16},${top + 6} C${x + w * 0.28},${top + 140} ${x + w * 0.55},${base - 40} ${x + w},${base + 200} Z`}
              fill={col}
            />
            <path d={`M${x - 18},${top} C${x - w * 0.24},${top + 120} ${x - w * 0.5},${base - 60} ${x - w},${base + 200}`} stroke={c.rim} strokeWidth={2} fill="none" opacity={0.35} />
            {/* pagoda on the summit */}
            {i % 2 === 1 && (
              <g transform={`translate(${x},${top + 4}) scale(${far ? 0.5 : 0.8})`}>
                <rect x={-12} y={-34} width={24} height={30} fill={far ? c.near : c.near} />
                <path d="M-30,-30 Q0,-44 30,-30 L22,-26 Q0,-36 -22,-26 Z M-22,-50 Q0,-62 22,-50 L16,-46 Q0,-56 -16,-46 Z" fill={c.near} />
                <rect x={-4} y={-26} width={8} height={10} fill={tod === 'night' || tod === 'dusk' ? P.amber : '#2a2a3a'} opacity={0.8} />
              </g>
            )}
          </g>
        );
      })}
      <rect x={-700} y={far ? 560 : 680} width={3320} height={700} fill={`url(#pm${tod}${tone})`} />
      <path
        d={`M${-700 + ((t * (far ? 12 : 20)) % 500)},${far ? 700 : 820} q320,-50 760,0 q420,46 960,-12 q330,-36 760,12 l0,90 l-2480,0 Z`}
        fill={c.mist}
        opacity={far ? 0.22 : 0.16}
      />
    </>,
  );
};

const BANNER = ['#c42a2a', '#2f68b4', '#e0a64a', '#4f8a4e', '#7a3aa0', '#e8ecf0', '#1f8a8a', '#a86a2a', '#30303a'];

/** Tiered stands packed with spectators, sect banners and the judges' pavilion. */
export const Stands: React.FC<{t: number; tod: Tod; crowd?: number; lanterns?: boolean}> = ({t, tod, crowd = 1, lanterns}) => {
  const c = TOD[tod];
  const heads: React.ReactNode[] = [];
  for (let row = 0; row < 4; row++) {
    const y = 560 + row * 52;
    for (let i = 0; i < 46; i++) {
      const x = -500 + i * 64 + (row % 2) * 30 + rand(i * 7 + row) * 18;
      if (x > 760 && x < 1160 && row < 2) continue; // pavilion gap
      const bob = Math.max(0, Math.sin(t * (3 + rand(i + row * 50) * 3) + i)) * 5 * crowd;
      const shade = rand(i * 13 + row * 3);
      heads.push(
        <g key={`${row}-${i}`} transform={`translate(${x},${y - bob})`}>
          <path d="M-20,40 Q-20,8 0,6 Q20,8 20,40 Z" fill={c.crowd} opacity={0.75 + shade * 0.25} />
          <circle cx={0} cy={-6} r={13} fill={c.crowd} opacity={0.8 + shade * 0.2} />
        </g>,
      );
    }
  }
  return svg(
    <>
      {/* tiers */}
      {[0, 1, 2, 3, 4].map((k) => (
        <rect key={k} x={-700} y={540 + k * 52} width={3320} height={52} fill={k % 2 ? c.stoneDark : c.near} opacity={0.95} />
      ))}
      {heads}
      {/* judges' pavilion */}
      <g transform="translate(960,560)">
        <rect x={-190} y={-140} width={380} height={150} fill={c.near} />
        <rect x={-170} y={-120} width={340} height={110} fill={tod === 'night' || tod === 'dusk' ? '#3a2a1a' : '#5a3a2a'} />
        {[-130, -60, 10, 80].map((x) => (
          <rect key={x} x={x} y={-110} width={44} height={70} fill={tod === 'night' ? P.amber : '#d8b070'} opacity={tod === 'night' ? 0.55 : 0.35} />
        ))}
        <path d="M-250,-140 Q-120,-172 0,-176 Q120,-172 250,-140 Q220,-132 206,-122 Q0,-158 -206,-122 Q-220,-132 -250,-140 Z" fill={c.stoneDark} stroke={c.rim} strokeWidth={2} strokeOpacity={0.4} />
        <rect x={-8} y={-210} width={16} height={36} fill={c.stoneDark} />
      </g>
      {/* sect banners */}
      {BANNER.map((col, i) => {
        const x = -300 + i * 300;
        const sw = wind(t, i * 0.9) * 18;
        return (
          <g key={i} transform={`translate(${x},380)`}>
            <rect x={-3} y={0} width={6} height={200} fill={c.stoneDark} />
            <path d={`M3,8 L${80 + sw},${14 + sw * 0.3} Q${74 + sw * 0.6},60 ${86 + sw},${108 - sw * 0.2} L3,100 Z`} fill={col} opacity={0.92} />
            <circle cx={36 + sw * 0.4} cy={56} r={14} fill="none" stroke="#ffffff" strokeWidth={3} opacity={0.5} />
          </g>
        );
      })}
      {lanterns &&
        Array.from({length: 22}, (_, i) => {
          const x = -400 + i * 130;
          const sw = wind(t, i * 0.6) * 4;
          return (
            <g key={i} transform={`translate(${x},${520 + (i % 2) * 14}) rotate(${sw})`}>
              <circle cx={0} cy={0} r={30} fill={P.amber} opacity={0.16} />
              <ellipse cx={0} cy={0} rx={11} ry={14} fill="#ff8a3c" />
            </g>
          );
        })}
    </>,
  );
};

/** Action-plane ground. ring: raised stone platform; plaza/desk: paved square with a gate; stands: a terrace edge. */
export const ArenaGround: React.FC<{t: number; tod: Tod; view: string; y?: number; crack?: number}> = ({tod, view, y = 900, crack = 0}) => {
  const c = TOD[tod];
  const tiles: React.ReactNode[] = [];
  for (let k = 0; k < 7; k++) {
    const yy = y + 12 + k * k * 9 + k * 14;
    tiles.push(<line key={`h${k}`} x1={-700} y1={yy} x2={2620} y2={yy} stroke={c.stoneDark} strokeWidth={2} opacity={0.45} />);
  }
  for (let i = -12; i <= 12; i++) {
    const x = 960 + i * 150;
    tiles.push(<line key={`v${i}`} x1={x} y1={y + 4} x2={960 + i * 420} y2={1500} stroke={c.stoneDark} strokeWidth={2} opacity={0.35} />);
  }
  return svg(
    <>
      {view === 'plaza' || view === 'desk' ? (
        <>
          {/* gate (paifang) behind the plaza */}
          <g transform={`translate(${view === 'desk' ? 300 : 960},${y - 10})`} opacity={0.96}>
            <rect x={-330} y={-470} width={34} height={470} fill={c.near} />
            <rect x={296} y={-470} width={34} height={470} fill={c.near} />
            <rect x={-130} y={-440} width={26} height={440} fill={c.near} />
            <rect x={104} y={-440} width={26} height={440} fill={c.near} />
            <rect x={-380} y={-500} width={760} height={40} fill="#8a2a24" />
            <path d="M-430,-500 Q-200,-548 0,-552 Q200,-548 430,-500 Q400,-490 388,-478 Q0,-530 -388,-478 Q-400,-490 -430,-500 Z" fill={c.stoneDark} />
            <rect x={-90} y={-470} width={180} height={50} fill="#1e1a14" stroke="#e0b25a" strokeWidth={3} />
            <text x={0} y={-436} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={26} fill="#e0b25a">
              NINE PEAKS
            </text>
          </g>
          <rect x={-700} y={y} width={3320} height={600} fill={c.stone} />
          <rect x={-700} y={y} width={3320} height={14} fill={c.stoneLit} opacity={0.8} />
          {tiles}
        </>
      ) : view === 'stands' ? (
        <>
          <rect x={-700} y={y - 70} width={3320} height={70} fill={c.near} />
          {Array.from({length: 30}, (_, i) => (
            <rect key={i} x={-700 + i * 112} y={y - 64} width={14} height={64} fill={c.stoneDark} />
          ))}
          <rect x={-700} y={y - 80} width={3320} height={14} fill={c.stoneLit} opacity={0.7} />
          <rect x={-700} y={y} width={3320} height={600} fill={c.stoneDark} />
          <rect x={-700} y={y} width={3320} height={10} fill={c.stone} />
        </>
      ) : (
        <>
          {/* the ring: a raised octagonal stone stage seen from the side */}
          <rect x={-700} y={y + 60} width={3320} height={600} fill={c.near} />
          <path d={`M-260,${y} L2180,${y} L2260,${y + 90} L-340,${y + 90} Z`} fill={c.stone} />
          <path d={`M-260,${y} L2180,${y} L2190,${y + 12} L-270,${y + 12} Z`} fill={c.stoneLit} />
          <rect x={-340} y={y + 90} width={2600} height={90} fill={c.stoneDark} />
          {Array.from({length: 18}, (_, i) => (
            <rect key={i} x={-300 + i * 150} y={y + 96} width={6} height={80} fill={c.near} opacity={0.6} />
          ))}
          {tiles}
          {/* painted ring circle */}
          <ellipse cx={960} cy={y + 40} rx={720} ry={34} fill="none" stroke="#c42a2a" strokeWidth={5} opacity={0.5} />
          {crack > 0 && (
            <path
              d={`M960,${y + 30} l-60,20 l-80,6 l-70,28 M960,${y + 30} l70,16 l90,22 l60,-4 M960,${y + 30} l-10,40 l30,40`}
              stroke="#0a0a10"
              strokeWidth={5}
              fill="none"
              opacity={crack}
            />
          )}
        </>
      )}
    </>,
  );
};

/** Hundreds of sky lanterns rising (the Lantern Rite). rise 0..1 = how far the release has progressed. */
export const SkyLanterns: React.FC<{t: number; rise: number; count?: number; near?: boolean; drain?: number}> = ({t, rise, count = 90, near, drain = 0}) => {
  if (rise <= 0) return null;
  return svg(
    <>
      <defs>
        <radialGradient id="slg">
          <stop offset="0%" stopColor="#ffd08a" stopOpacity={0.7} />
          <stop offset="100%" stopColor="#ff8a3c" stopOpacity={0} />
        </radialGradient>
      </defs>
      {Array.from({length: count}, (_, i) => {
        const r0 = rand(i * 3.3);
        const sp = 18 + rand(i * 5.1) * 26;
        const x = -500 + r0 * 2900 + Math.sin(t * 0.4 + i) * 20;
        const y = 1050 - ((rise * 900 + t * sp * (near ? 1.2 : 0.6) + rand(i * 7.7) * 900) % 1400);
        const s = near ? 1.6 + rand(i) * 1.2 : 0.5 + rand(i * 2.2) * 0.7;
        const fl = 0.8 + 0.2 * Math.sin(t * 9 + i * 2);
        const k = Math.max(0, 1 - drain * (0.5 + rand(i * 4) * 0.8));
        return (
          <g key={i} transform={`translate(${x},${y}) scale(${s})`} opacity={Math.min(1, rise * 2)}>
            <circle cx={0} cy={0} r={34} fill="url(#slg)" opacity={fl * k} />
            <path d="M-10,-14 L10,-14 L12,12 L-12,12 Z" fill={k > 0.3 ? '#ffb65c' : '#6a4a3a'} opacity={0.95} />
            <path d="M-10,-14 L10,-14 L8,-18 L-8,-18 Z" fill="#b06a2a" />
            <ellipse cx={0} cy={4} rx={5} ry={7} fill="#fff2c0" opacity={fl * k} />
          </g>
        );
      })}
    </>,
  );
};

/** Flat colour grade for the time of day (cheap: one alpha layer, no blend modes). */
export const TodTint: React.FC<{tod: Tod}> = ({tod}) =>
  TOD[tod].tintA > 0 ? <div style={{position: 'absolute', inset: 0, background: TOD[tod].tint, opacity: TOD[tod].tintA}} /> : null;
