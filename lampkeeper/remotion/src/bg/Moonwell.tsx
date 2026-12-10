import React from 'react';
import {P} from '../lib/palette';
import {rand, wind} from '../lib/anim';
import {TOD, Tod} from './Arena';

/** Moonwell Sect at home (Ep8): the well courtyard, the Hall of Lamps (interior), the north stairs, and rain. */

const svg = (children: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {children}
  </svg>
);

const Roof: React.FC<{w: number; c: string; rim: string}> = ({w, c, rim}) => (
  <path
    d={`M${-w / 2 - 60},0 Q${-w / 4},-34 0,-38 Q${w / 4},-34 ${w / 2 + 60},0 Q${w / 2 + 36},6 ${w / 2 + 26},14 Q0,-22 ${-w / 2 - 26},14 Q${-w / 2 - 36},6 ${-w / 2 - 60},0 Z`}
    fill={c}
    stroke={rim}
    strokeWidth={2}
  />
);

const Lamp: React.FC<{x: number; y: number; t: number; ph: number; fl?: number; color?: string; s?: number}> = ({x, y, t, ph, fl = 1, color = P.amber, s = 1}) => {
  const f = (0.86 + 0.14 * Math.sin(t * 9 + ph * 5)) * fl;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <path d="M-16,0 L16,0 L20,20 L-20,20 Z" fill="#3a2414" stroke="#140c08" strokeWidth={2} />
      {fl > 0 && <circle cx={0} cy={-14} r={34 * f} fill={color} opacity={0.22 * f} />}
      {fl > 0 && <path d={`M0,${-34 * f} C8,-22 8,-10 0,-2 C-8,-10 -8,-22 0,${-34 * f} Z`} fill={color} opacity={f} />}
    </g>
  );
};

/** The sacred well: a ring of old stone; its water reflects the moon — or, as it rises, something else. */
export const SacredWell: React.FC<{t: number; tod: Tod; x?: number; y?: number; rise?: number; drowned?: number}> = ({t, tod, x = 960, y = 868, rise = 0, drowned = 0}) => {
  const c = TOD[tod];
  const night = tod === 'night';
  const glow = drowned * (0.75 + 0.25 * Math.sin(t * 3));
  return (
    <g transform={`translate(${x},${y})`}>
      {drowned > 0 && <ellipse cx={0} cy={-70} rx={360} ry={150} fill="#3fd0c0" opacity={0.18 * glow} />}
      {/* water inside the ring */}
      <ellipse cx={0} cy={-92} rx={150} ry={30} fill={night ? '#05070f' : '#1a2640'} />
      <ellipse cx={0} cy={-92 - rise * 10} rx={146} ry={27} fill={drowned > 0 ? '#061214' : night ? '#0c1430' : '#3a5a80'} />
      {/* the reflected moon: white, then black with a silver rim */}
      <ellipse cx={18 + Math.sin(t * 0.8) * 4} cy={-94 - rise * 10} rx={34} ry={9} fill={drowned > 0.5 ? '#000' : '#eef4ff'} opacity={night ? 0.85 : 0.35} />
      {drowned > 0 && <ellipse cx={18} cy={-94 - rise * 10} rx={38} ry={11} fill="none" stroke="#cfe0ff" strokeWidth={2.5} opacity={glow} />}
      {Array.from({length: 4}, (_, i) => (
        <ellipse key={i} cx={0} cy={-92 - rise * 10} rx={40 + ((t * 30 + i * 30) % 110)} ry={(40 + ((t * 30 + i * 30) % 110)) * 0.2} fill="none" stroke={drowned > 0 ? '#3fd0c0' : '#8fa0e0'} strokeWidth={1.5} opacity={0.35 * (1 - ((t * 30 + i * 30) % 110) / 110)} />
      ))}
      {/* stone ring */}
      <path d="M-170,-92 L-170,-10 Q0,22 170,-10 L170,-92 Q0,-64 -170,-92 Z" fill={c.stone} stroke={P.line} strokeWidth={4} />
      {Array.from({length: 7}, (_, i) => (
        <path key={i} d={`M${-150 + i * 50},${-80 + Math.abs(i - 3) * -3} l0,74`} stroke={c.stoneDark} strokeWidth={2.5} opacity={0.6} />
      ))}
      <path d="M-170,-50 Q0,-22 170,-50" stroke={c.stoneDark} strokeWidth={2.5} fill="none" opacity={0.6} />
      <ellipse cx={0} cy={-92} rx={172} ry={34} fill="none" stroke={c.stoneLit} strokeWidth={10} />
      <ellipse cx={0} cy={-92} rx={172} ry={34} fill="none" stroke={P.line} strokeWidth={3} />
      {/* windlass frame + bucket */}
      <rect x={-150} y={-300} width={16} height={210} fill="#3a2414" stroke={P.line} strokeWidth={3} />
      <rect x={134} y={-300} width={16} height={210} fill="#3a2414" stroke={P.line} strokeWidth={3} />
      <path d="M-190,-300 Q0,-350 190,-300 L176,-286 Q0,-330 -176,-286 Z" fill="#241a2a" stroke={P.line} strokeWidth={3} />
      <rect x={-140} y={-250} width={280} height={12} rx={6} fill="#5a3a1e" stroke={P.line} strokeWidth={2.5} />
      <path d={`M40,-238 L40,${-150 + Math.sin(t * 1.2) * 4}`} stroke="#8a6a3a" strokeWidth={3} />
      <path d={`M24,${-150 + Math.sin(t * 1.2) * 4} l32,0 l-4,30 l-24,0 Z`} fill="#5a3a1e" stroke={P.line} strokeWidth={2.5} />
      {/* overflow: black water spilling over the rim, silver foam */}
      {rise > 0.6 &&
        Array.from({length: 6}, (_, i) => {
          const sx = -150 + i * 60;
          const len = 30 + ((t * 80 + i * 37) % 70);
          return <path key={i} d={`M${sx},-90 q6,${len / 2} 0,${len}`} stroke={drowned > 0 ? '#3fd0c0' : '#6a86c0'} strokeWidth={6} fill="none" opacity={0.6 * (rise - 0.6) * 2.5} />;
        })}
    </g>
  );
};

/** Back of the courtyard: the main hall, white walls, the old cypress, the Hall of Lamps far up the peak. */
export const MoonwellYard: React.FC<{t: number; tod: Tod; seal?: boolean}> = ({t, tod, seal}) => {
  const c = TOD[tod];
  const night = tod === 'night' || tod === 'dusk';
  return svg(
    <>
      {/* wall */}
      <rect x={-700} y={610} width={3320} height={300} fill="#d8d2c6" />
      <rect x={-700} y={610} width={3320} height={300} fill={c.near} opacity={night ? 0.62 : 0.25} />
      <rect x={-700} y={592} width={3320} height={26} fill={c.near} />
      {Array.from({length: 44}, (_, i) => (
        <path key={i} d={`M${-700 + i * 76},592 q38,-18 76,0`} fill={c.near} stroke={c.rim} strokeWidth={1.2} opacity={0.9} />
      ))}
      {/* main hall */}
      <g transform="translate(960,640)">
        <rect x={-380} y={-250} width={760} height={260} fill={night ? '#2a2236' : '#8a6a5a'} stroke={P.line} strokeWidth={4} />
        {[-300, -150, 150, 300].map((px) => (
          <rect key={px} x={px - 16} y={-250} width={32} height={260} fill="#8a1e22" stroke={P.line} strokeWidth={3} />
        ))}
        {/* doors (sealed with paper when the Alliance comes) */}
        <rect x={-110} y={-200} width={220} height={210} fill={night ? '#1a1220' : '#4a2a20'} stroke={P.line} strokeWidth={3} />
        {Array.from({length: 6}, (_, i) => (
          <rect key={i} x={-96 + (i % 3) * 66} y={-186 + Math.floor(i / 3) * 100} width={56} height={86} fill={night ? P.amber : '#e8d8b0'} opacity={night ? 0.45 + 0.15 * Math.sin(t * 2 + i) : 0.5} />
        ))}
        {seal && (
          <g>
            <path d="M-120,-150 L120,-60" stroke="#f3ead2" strokeWidth={30} />
            <path d="M-120,-60 L120,-150" stroke="#f3ead2" strokeWidth={30} />
            <circle cx={0} cy={-105} r={34} fill="#b01e1e" />
            <text x={0} y={-94} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={30} fill="#f3ead2">封</text>
          </g>
        )}
        <g transform="translate(0,-250)">
          <Roof w={820} c={c.near} rim={c.rim} />
        </g>
        <rect x={-260} y={-330} width={520} height={80} fill={night ? '#221c30' : '#7a5a4a'} stroke={P.line} strokeWidth={3} />
        <g transform="translate(0,-330)">
          <Roof w={560} c={c.near} rim={c.rim} />
        </g>
        <rect x={-90} y={-300} width={180} height={44} fill="#1a1216" stroke="#d9b45a" strokeWidth={3} />
        <text x={0} y={-268} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={28} fill="#d9b45a">月 井</text>
      </g>
      {/* cypress */}
      <g transform="translate(260,620)">
        <rect x={-14} y={-40} width={28} height={290} fill="#2a1a12" />
        {[0, 1, 2, 3].map((i) => (
          <ellipse key={i} cx={Math.sin(t * 0.7 + i) * 4} cy={-90 - i * 70} rx={120 - i * 22} ry={60} fill={night ? '#0e1a1c' : '#2a4a3a'} stroke={P.line} strokeWidth={2} />
        ))}
      </g>
      {/* hanging lanterns along the wall */}
      {[420, 1500, 1760].map((lx, i) => {
        const sw = wind(t, i * 1.7) * 6;
        return (
          <g key={i} transform={`translate(${lx},600) rotate(${sw})`}>
            <line x1={0} y1={0} x2={0} y2={26} stroke="#0a0c18" strokeWidth={2} />
            {night && <circle cx={0} cy={48} r={60} fill={P.amber} opacity={0.14} />}
            <ellipse cx={0} cy={48} rx={18} ry={22} fill="#e0402a" />
            <ellipse cx={-4} cy={44} rx={6} ry={12} fill="#ff9a5a" opacity={night ? 0.9 : 0.5} />
          </g>
        );
      })}
    </>,
  );
};

export const MoonwellFloor: React.FC<{t: number; tod: Tod; y?: number; wet?: number}> = ({tod, y = 900, wet = 0}) => {
  const c = TOD[tod];
  return svg(
    <>
      <rect x={-700} y={y - 20} width={3320} height={700} fill={c.stoneDark} />
      <rect x={-700} y={y - 20} width={3320} height={700} fill={c.stone} opacity={0.35} />
      <rect x={-700} y={y - 20} width={3320} height={8} fill={c.stoneLit} opacity={0.6} />
      {Array.from({length: 7}, (_, k) => (
        <line key={k} x1={-700} y1={y + k * k * 10 + 12} x2={2620} y2={y + k * k * 10 + 12} stroke={P.line} strokeWidth={2} opacity={0.35} />
      ))}
      {Array.from({length: 25}, (_, i) => (
        <line key={i} x1={960 + (i - 12) * 150} y1={y - 12} x2={960 + (i - 12) * 400} y2={1500} stroke={P.line} strokeWidth={2} opacity={0.3} />
      ))}
      {wet > 0 && Array.from({length: 9}, (_, i) => (
        <ellipse key={i} cx={-200 + rand(i * 5) * 2300} cy={y + 30 + rand(i * 7) * 140} rx={80 + rand(i) * 120} ry={10 + rand(i * 3) * 10} fill="#9ab0e8" opacity={0.18 * wet} />
      ))}
    </>,
  );
};

/** Hall of Lamps, inside: three tiers of shelves, one soul lamp for every disciple. */
export const LampShelves: React.FC<{t: number; out?: number; ren?: boolean}> = ({t, out = 0, ren = true}) =>
  svg(
    <>
      <rect x={-700} y={0} width={3320} height={1080} fill="#120d14" />
      {Array.from({length: 22}, (_, i) => (
        <rect key={i} x={-700 + i * 160} y={0} width={150} height={1080} fill="#1c141c" opacity={0.8} />
      ))}
      {/* tiers */}
      {[0, 1, 2].map((r) => {
        const y = 420 + r * 170;
        return (
          <g key={r}>
            <rect x={-500} y={y + 20} width={2920} height={20} fill="#3a2418" stroke={P.line} strokeWidth={3} />
            <rect x={-500} y={y + 40} width={2920} height={8} fill="#1a0e08" />
            {Array.from({length: 18}, (_, i) => {
              const x = -380 + i * 160 + r * 50;
              const id = r * 18 + i;
              const dark = rand(id * 7 + 3) < out;
              const lan = r === 1 && i === 8;
              const renLamp = ren && r === 0 && i === 8;
              return <Lamp key={i} x={x} y={y} t={t} ph={id} fl={dark ? 0 : 1} color={lan ? '#ff6a5a' : renLamp ? '#9fdcff' : P.amber} s={renLamp ? 1.25 : 1} />;
            })}
          </g>
        );
      })}
      {/* plaques */}
      {Array.from({length: 18}, (_, i) => (
        <rect key={i} x={-392 + i * 160 + 50} y={640} width={24} height={14} fill="#d9b45a" opacity={0.4} />
      ))}
      {/* the founder's tablet high on the wall */}
      <rect x={840} y={150} width={240} height={150} fill="#1a1216" stroke="#d9b45a" strokeWidth={4} />
      <text x={960} y={246} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={52} fill="#d9b45a">守 燈</text>
      <ellipse cx={960} cy={600} rx={1100} ry={360} fill={P.amber} opacity={0.06 + 0.02 * Math.sin(t * 2)} />
    </>,
  );

export const HallPillars: React.FC = () =>
  svg(
    <>
      {[-260, 560, 1360, 2180].map((x) => (
        <g key={x}>
          <rect x={x - 40} y={-40} width={80} height={1160} fill="#6e1a1e" stroke={P.line} strokeWidth={4} />
          <rect x={x - 40} y={-40} width={22} height={1160} fill="#9a2a2e" opacity={0.6} />
        </g>
      ))}
    </>,
  );

export const HallFloor: React.FC<{t: number; y?: number}> = ({t, y = 900}) =>
  svg(
    <>
      <rect x={-700} y={y - 20} width={3320} height={700} fill="#24161a" />
      {Array.from({length: 26}, (_, i) => (
        <line key={i} x1={960 + (i - 13) * 140} y1={y - 16} x2={960 + (i - 13) * 380} y2={1500} stroke="#120a0c" strokeWidth={3} />
      ))}
      {/* reflections of the lamps on lacquered wood */}
      {Array.from({length: 14}, (_, i) => (
        <rect key={i} x={-300 + i * 200} y={y} width={10} height={90 + 10 * Math.sin(t * 3 + i)} fill={P.amber} opacity={0.12} />
      ))}
    </>,
  );

/** The north stairs: a long stone stair climbing the mountain toward the Hall of Lamps. */
export const NorthStairs: React.FC<{t: number; tod: Tod}> = ({t, tod}) => {
  const c = TOD[tod];
  const night = tod === 'night' || tod === 'dusk';
  const steps = 34;
  return svg(
    <>
      {/* mountain shoulder */}
      <path d="M-700,1100 L-700,760 Q200,560 900,420 Q1500,300 2000,120 L2620,40 L2620,1100 Z" fill={c.mid} />
      <path d="M-700,760 Q200,560 900,420 Q1500,300 2000,120 L2620,40" stroke={c.rim} strokeWidth={2} fill="none" opacity={0.5} />
      {/* the stair: a diagonal band of steps */}
      {Array.from({length: steps}, (_, i) => {
        const k = i / steps;
        const x = -300 + k * 2300;
        const y = 860 - k * 700;
        const w = 300 - k * 150;
        return (
          <g key={i}>
            <rect x={x} y={y} width={w} height={20 - k * 9} fill={c.stoneLit} opacity={0.85} />
            <rect x={x} y={y + 20 - k * 9} width={w} height={8 - k * 3} fill={c.stoneDark} />
          </g>
        );
      })}
      {/* stone lanterns along the stair */}
      {[0.1, 0.3, 0.5, 0.7, 0.88].map((k, i) => {
        const x = -300 + k * 2300 + 300 - k * 150 + 20;
        const y = 860 - k * 700;
        const s = 1 - k * 0.6;
        return (
          <g key={i} transform={`translate(${x},${y}) scale(${s})`}>
            <rect x={-12} y={-90} width={24} height={90} fill={c.stone} stroke={P.line} strokeWidth={3} />
            <rect x={-30} y={-130} width={60} height={42} fill={c.stone} stroke={P.line} strokeWidth={3} />
            <rect x={-16} y={-122} width={32} height={26} fill={night ? P.amber : '#2a2a2a'} opacity={night ? 0.6 + 0.3 * Math.sin(t * 4 + i) : 0.6} />
            <path d="M-44,-130 L0,-160 L44,-130 Z" fill={c.near} stroke={P.line} strokeWidth={3} />
          </g>
        );
      })}
      {/* the Hall of Lamps at the top */}
      <g transform="translate(1980,150) scale(0.5)">
        <rect x={-150} y={-110} width={300} height={110} fill={c.near} stroke={P.line} strokeWidth={4} />
        {Array.from({length: 6}, (_, i) => (
          <rect key={i} x={-130 + i * 46} y={-88} width={26} height={60} fill={P.amber} opacity={0.5 + 0.35 * Math.sin(t * 3 + i * 1.7)} />
        ))}
        <path d="M-210,-110 Q-120,-130 0,-132 Q120,-130 210,-110 Q190,-104 180,-96 Q0,-120 -180,-96 Q-190,-104 -210,-110 Z" fill={c.near} stroke={c.rim} strokeWidth={2} />
        <ellipse cx={0} cy={-60} rx={260} ry={120} fill={P.amber} opacity={night ? 0.16 : 0.05} />
      </g>
    </>,
  );
};

/** Stone landing on the stairs (the action plane). */
export const StairLanding: React.FC<{t: number; tod: Tod; y?: number; wet?: number}> = ({t, tod, y = 900, wet = 0}) => {
  const c = TOD[tod];
  return svg(
    <>
      <rect x={-700} y={y - 20} width={3320} height={700} fill={c.stoneDark} />
      <rect x={-700} y={y - 20} width={3320} height={700} fill={c.stone} opacity={0.4} />
      <rect x={-700} y={y - 20} width={3320} height={10} fill={c.stoneLit} opacity={0.7} />
      {/* steps going down in front of the landing */}
      {Array.from({length: 4}, (_, k) => (
        <rect key={k} x={-700} y={y + 60 + k * 60} width={3320} height={12} fill={P.line} opacity={0.35} />
      ))}
      {Array.from({length: 22}, (_, i) => (
        <line key={i} x1={-700 + i * 160} y1={y - 12} x2={-700 + i * 160} y2={y + 40} stroke={P.line} strokeWidth={2} opacity={0.3} />
      ))}
      {wet > 0 && Array.from({length: 16}, (_, i) => {
        const ph = (t * 1.3 + rand(i * 9)) % 1;
        return <ellipse key={i} cx={-200 + rand(i * 5) * 2300} cy={y + 10 + rand(i * 7) * 200} rx={10 + ph * 40} ry={3 + ph * 8} fill="none" stroke="#bcd0ff" strokeWidth={2} opacity={0.5 * (1 - ph) * wet} />;
      })}
    </>,
  );
};

/** Rain, in front of everything (two speeds for depth). */
export const Rain: React.FC<{t: number; power?: number; near?: boolean}> = ({t, power = 1, near}) =>
  svg(
    <>
      {Array.from({length: near ? 40 : 140}, (_, i) => {
        const sp = near ? 2200 : 1400 + rand(i * 3) * 400;
        const x = (rand(i) * 2600 - 300 + t * 260) % 2600 - 300;
        const y = ((rand(i * 7) * 1300 + t * sp) % 1300) - 150;
        const len = near ? 90 : 36 + rand(i * 5) * 30;
        return <line key={i} x1={x} y1={y} x2={x - len * 0.25} y2={y + len} stroke="#c8d6ff" strokeWidth={near ? 3 : 1.6} opacity={(near ? 0.35 : 0.45) * power} />;
      })}
    </>,
  );

/** Ep9 — the Sect Leader's chamber: a sleeping old man's room. Salt on everything, a cup that is always full. */
export const LeaderChamber: React.FC<{t: number; salt?: number}> = ({t, salt = 1}) =>
  svg(
    <>
      <rect x={-700} y={0} width={3320} height={1080} fill="#1a1418" />
      {Array.from({length: 22}, (_, i) => (
        <rect key={i} x={-700 + i * 160} y={0} width={8} height={1080} fill="#0e0a0c" opacity={0.8} />
      ))}
      {/* paper window with moonlight */}
      <g transform="translate(1380,300)">
        <rect x={-220} y={-160} width={440} height={300} fill="#2a3050" stroke={P.line} strokeWidth={5} />
        {Array.from({length: 12}, (_, i) => (
          <rect key={i} x={-206 + (i % 4) * 106} y={-146 + Math.floor(i / 4) * 96} width={94} height={84} fill="#9fb0e0" opacity={0.28 + 0.04 * Math.sin(t + i)} />
        ))}
        <ellipse cx={0} cy={0} rx={420} ry={260} fill="#9fb0e0" opacity={0.05} />
      </g>
      {/* scroll: 守燈 (Keep the Lamp) */}
      <g transform="translate(560,330)">
        <rect x={-70} y={-210} width={140} height={400} fill="#e8dfc8" stroke={P.line} strokeWidth={4} />
        <rect x={-84} y={-222} width={168} height={16} fill="#3a2418" />
        <rect x={-84} y={186} width={168} height={16} fill="#3a2418" />
        <text x={0} y={-70} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={84} fill="#2a1a12">守</text>
        <text x={0} y={60} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={84} fill="#2a1a12">燈</text>
        <path d="M-70,170 q70,-30 140,0" stroke="#cfe8ff" strokeWidth={6} fill="none" opacity={0.5 * salt} />
      </g>
      {/* the bed platform */}
      <rect x={-200} y={700} width={2300} height={70} fill="#3a2418" stroke={P.line} strokeWidth={4} />
      <rect x={-200} y={690} width={2300} height={14} fill="#5a3a24" />
      {/* the seal box on a low table, cord dark and wet */}
      <g transform="translate(1660,700)">
        <rect x={-120} y={-60} width={240} height={60} fill="#2a1a12" stroke={P.line} strokeWidth={4} />
        <rect x={-50} y={-120} width={100} height={60} fill="#6e1a1e" stroke={P.line} strokeWidth={3} />
        <path d="M-50,-90 L50,-90" stroke="#1e3a44" strokeWidth={6} />
        <path d="M0,-90 q6,30 0,60" stroke="#1e3a44" strokeWidth={5} fill="none" />
        <circle cx={0} cy={-26} r={6 + 2 * Math.sin(t * 3)} fill="#9ab0e8" opacity={0.6 * salt} />
        {/* the cup that is always full */}
        <path d="M80,-96 l40,0 l-6,36 l-28,0 Z" fill="#d8d0c0" stroke={P.line} strokeWidth={3} />
        <ellipse cx={100} cy={-96} rx={20} ry={5} fill="#3fb8a8" opacity={0.8} />
      </g>
      {/* salt crust drifts on the floor */}
      {Array.from({length: 10}, (_, i) => (
        <ellipse key={i} cx={-100 + rand(i * 11) * 2200} cy={800 + rand(i * 5) * 40} rx={30 + rand(i) * 60} ry={5} fill="#eef4ff" opacity={0.25 * salt} />
      ))}
      <ellipse cx={1380} cy={600} rx={900} ry={400} fill="#9fb0e0" opacity={0.04} />
    </>,
  );

export const ChamberFloor: React.FC<{t: number; y?: number}> = ({y = 900}) =>
  svg(
    <>
      <rect x={-700} y={y - 130} width={3320} height={800} fill="#20161a" />
      {Array.from({length: 26}, (_, i) => (
        <line key={i} x1={960 + (i - 13) * 140} y1={y - 126} x2={960 + (i - 13) * 380} y2={1500} stroke="#0e080a" strokeWidth={3} />
      ))}
    </>,
  );

/** Ep9 — Low Tide: the sea has walked a mile out. Wet sand, tide pools, drowned lamps on the sea floor, the cliffs of Moonwell above,
 *  and the mouth of the sea cave the ferrymen call the Long Road. */
export const LowTideFlats: React.FC<{t: number; tod: Tod; tide?: number}> = ({t, tod, tide = 0}) => {
  const c = TOD[tod];
  const night = tod === 'night' || tod === 'dusk';
  const seaY = 520 - tide * 60;
  return svg(
    <>
      {/* the far sea line, pulled back */}
      <rect x={-700} y={seaY} width={3320} height={40} fill={night ? '#0e2a3a' : '#5a86a8'} />
      {Array.from({length: 18}, (_, i) => (
        <path key={i} d={`M${-700 + i * 190 + ((t * 20) % 190)},${seaY + 6} q40,-8 80,0`} stroke={night ? '#5fd6e8' : '#e8f4ff'} strokeWidth={2} fill="none" opacity={0.35} />
      ))}
      {/* the cliff with Moonwell high up on the left */}
      <path d="M-700,760 L-700,40 L-260,30 Q-120,180 -60,420 Q0,600 120,700 L200,760 Z" fill={c.mid} stroke={P.line} strokeWidth={4} />
      <path d="M-700,40 L-260,30" stroke={c.rim} strokeWidth={3} opacity={0.6} />
      <g transform="translate(-460,34) scale(0.4)">
        <rect x={-150} y={-110} width={300} height={110} fill={c.near} stroke={P.line} strokeWidth={4} />
        {Array.from({length: 6}, (_, i) => (
          <rect key={i} x={-130 + i * 46} y={-88} width={26} height={60} fill={P.amber} opacity={night ? 0.5 + 0.35 * Math.sin(t * 3 + i * 1.7) : 0.3} />
        ))}
      </g>
      {/* the sea cave: the Long Road */}
      <g transform="translate(1560,760)">
        <path d="M-520,0 Q-500,-420 -200,-520 Q0,-560 220,-500 Q520,-380 560,0 Z" fill={c.near} stroke={P.line} strokeWidth={5} />
        <path d="M-260,0 Q-250,-300 0,-330 Q240,-300 260,0 Z" fill="#03080c" />
        <path d="M-260,0 Q-250,-300 0,-330 Q240,-300 260,0" stroke="#3fb8a8" strokeWidth={4} fill="none" opacity={0.35 + 0.2 * Math.sin(t * 2)} />
        {Array.from({length: 5}, (_, i) => (
          <circle key={i} cx={-120 + i * 60} cy={-80 - (i % 2) * 40} r={6} fill="#5fd6e8" opacity={0.5 + 0.4 * Math.sin(t * 2 + i)} />
        ))}
      </g>
      {/* wet sand */}
      <rect x={-700} y={seaY + 40} width={3320} height={760 - seaY - 40} fill={night ? '#26304a' : '#a89a80'} />
      <rect x={-700} y={seaY + 40} width={3320} height={760 - seaY - 40} fill="#3a5a7a" opacity={night ? 0.3 : 0.18} />
      {/* drowned lamps half-buried in the sand: the lamps the sea has collected */}
      {Array.from({length: 16}, (_, i) => {
        const x = -400 + rand(i * 13) * 1800;
        const y = seaY + 70 + rand(i * 3) * 160;
        const s = 0.5 + (y - seaY) / 500;
        const on = rand(i * 17) < 0.45;
        return (
          <g key={i} transform={`translate(${x},${y}) scale(${s})`}>
            <path d="M-16,0 L16,0 L20,18 L-20,18 Z" fill="#1e2a2a" stroke={P.line} strokeWidth={2} />
            {on && <circle cx={0} cy={-10} r={22} fill="#3fd0c0" opacity={0.25 + 0.15 * Math.sin(t * 4 + i)} />}
            {on && <path d="M0,-28 C6,-18 6,-8 0,-2 C-6,-8 -6,-18 0,-28 Z" fill="#7ff0e0" opacity={0.8} />}
          </g>
        );
      })}
      {/* rocks */}
      {[[-200, 700, 130], [520, 690, 90], [980, 720, 160], [2240, 700, 140]].map(([x, y, r], i) => (
        <path key={i} d={`M${x - r},${y} Q${x - r * 0.8},${y - r * 0.8} ${x},${y - r * 0.9} Q${x + r * 0.9},${y - r * 0.7} ${x + r},${y} Z`} fill={c.near} stroke={P.line} strokeWidth={4} />
      ))}
    </>,
  );
};

export const SandFloor: React.FC<{t: number; tod: Tod; y?: number; tide?: number}> = ({t, tod, y = 900, tide = 0}) => {
  const night = tod === 'night' || tod === 'dusk';
  return svg(
    <>
      <rect x={-700} y={y - 140} width={3320} height={800} fill={night ? '#2c3854' : '#b8a888'} />
      <rect x={-700} y={y - 140} width={3320} height={800} fill="#2a4a6a" opacity={night ? 0.35 : 0.2} />
      {Array.from({length: 14}, (_, i) => (
        <path key={i} d={`M${-700 + i * 260},${y - 60 + (i % 3) * 40} q60,-10 120,0 q60,10 120,0`} stroke="#0a0e18" strokeWidth={2} fill="none" opacity={0.3} />
      ))}
      {/* tide pools catching the light */}
      {Array.from({length: 7}, (_, i) => {
        const ph = (t * 0.6 + rand(i * 5)) % 1;
        return (
          <g key={i}>
            <ellipse cx={-300 + rand(i * 7) * 2500} cy={y + 10 + rand(i * 3) * 120} rx={90 + rand(i) * 110} ry={14 + rand(i * 2) * 8} fill={night ? '#0e2a3a' : '#6a9ab8'} opacity={0.7} />
            <ellipse cx={-300 + rand(i * 7) * 2500} cy={y + 10 + rand(i * 3) * 120} rx={(90 + rand(i) * 110) * (0.3 + ph * 0.7)} ry={(14 + rand(i * 2) * 8) * (0.3 + ph * 0.7)} fill="none" stroke="#9fdcff" strokeWidth={2} opacity={0.4 * (1 - ph)} />
          </g>
        );
      })}
      {/* the returning tide: a sheet of water sliding in from the right */}
      {tide > 0 && <rect x={2620 - tide * 3600} y={y - 150} width={3600} height={800} fill="#0e3a4a" opacity={0.55} />}
      {tide > 0 && <path d={`M${2620 - tide * 3600},${y - 150} l0,800`} stroke="#eef8ff" strokeWidth={10} opacity={0.6} />}
    </>,
  );
};

/** Inside the Long Road: a corridor of wet rock arches, drowned lamps on ledges, a teal glow from far inside. */
export const SeaCave: React.FC<{t: number; glow?: number}> = ({t, glow = 1}) =>
  svg(
    <>
      <rect x={-700} y={0} width={3320} height={1080} fill="#0a1a22" />
      <ellipse cx={960} cy={520} rx={720} ry={460} fill="#3fd0c0" opacity={0.16 * glow + 0.04 * Math.sin(t * 1.5)} />
      {/* receding arches */}
      {[0, 1, 2, 3, 4].map((k) => {
        const s = 1 - k * 0.17;
        const op = 1 - k * 0.15;
        return (
          <g key={k} transform={`translate(960,${880 - k * 70}) scale(${s})`} opacity={op}>
            <path d="M-1400,40 L-1400,-1100 L1400,-1100 L1400,40 L900,40 Q880,-700 0,-760 Q-880,-700 -900,40 Z" fill={k === 0 ? '#1e3440' : '#182c36'} stroke="#04080c" strokeWidth={6} />
            <path d="M-900,40 Q-880,-700 0,-760 Q880,-700 900,40" stroke="#5fd6e8" strokeWidth={5} fill="none" opacity={0.45} />
            {/* ledges with drowned lamps */}
            {[-760, 760].map((lx) =>
              [0, 1].map((j) => (
                <g key={`${lx}${j}`} transform={`translate(${lx + (lx < 0 ? 40 : -40) * j},${-200 - j * 220})`}>
                  <rect x={-90} y={0} width={180} height={18} fill="#16242c" stroke="#000" strokeWidth={3} />
                  {[-50, 0, 50].map((px, q) => (
                    <g key={px} transform={`translate(${px},0)`}>
                      <circle cx={0} cy={-14} r={20} fill="#3fd0c0" opacity={0.22 + 0.12 * Math.sin(t * 3 + k + q + j)} />
                      <path d="M0,-30 C6,-20 6,-8 0,-2 C-6,-8 -6,-20 0,-30 Z" fill="#7ff0e0" opacity={0.85} />
                    </g>
                  ))}
                </g>
              )),
            )}
          </g>
        );
      })}
      {/* drips */}
      {Array.from({length: 14}, (_, i) => {
        const ph = (t * 0.9 + rand(i * 3)) % 1;
        return <circle key={i} cx={-200 + rand(i * 7) * 2300} cy={80 + ph * 760} r={3} fill="#9fdcff" opacity={0.6 * (1 - ph)} />;
      })}
    </>,
  );

export const CaveFloor: React.FC<{t: number; y?: number; flood?: number}> = ({t, y = 900, flood = 0}) =>
  svg(
    <>
      <rect x={-700} y={y - 30} width={3320} height={700} fill="#16262e" />
      {Array.from({length: 9}, (_, i) => (
        <ellipse key={i} cx={-200 + rand(i * 5) * 2300} cy={y + 20 + rand(i * 7) * 140} rx={80 + rand(i) * 140} ry={10 + rand(i * 3) * 8} fill="#3fd0c0" opacity={0.08 + 0.04 * Math.sin(t * 2 + i)} />
      ))}
      {flood > 0 && <rect x={-700} y={y - 30 - flood * 140} width={3320} height={700} fill="#0e3a4a" opacity={0.6} />}
      {flood > 0 && <rect x={-700} y={y - 34 - flood * 140} width={3320} height={8} fill="#9fdcff" opacity={0.5} />}
    </>,
  );
