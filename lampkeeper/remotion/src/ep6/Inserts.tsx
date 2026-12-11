import React from 'react';
import {AbsoluteFill} from 'remotion';
import {DaySky, NinePeaks, SkyLanterns} from '../bg/Arena';
import {Mountains, Sky} from '../bg/Night';
import {GodRays, Particles, QiFlame} from '../fx/Fx';
import {Actor} from './Actor';
import {ACT, GUARD_POSE} from './Actor';
import {P} from '../lib/palette';
import {clamp, EASE, lerp, rand} from '../lib/anim';
import {MoonThread} from './Sets';
import {FONT} from '../lib/fonts';

const svg = (c: React.ReactNode, vb = '0 0 1920 1080') => (
  <svg width="100%" height="100%" viewBox={vb} preserveAspectRatio="xMidYMid slice" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
    {c}
  </svg>
);

/** Slow push-in wrapper every insert gets (camera never stops on a still). */
const Push: React.FC<{k: number; from?: number; to?: number; ox?: number; oy?: number; children: React.ReactNode}> = ({k, from = 1.0, to = 1.08, ox = 0, oy = 0, children}) => (
  <AbsoluteFill style={{transform: `scale(${lerp(from, to, EASE(k))}) translate(${ox * k}px, ${oy * k}px)`}}>{children}</AbsoluteFill>
);

const Crescent: React.FC<{x: number; y: number; r: number; glow: number}> = ({x, y, r, glow}) => (
  <g>
    <circle cx={x} cy={y} r={r * 3.4} fill="#eef4ff" opacity={0.18 * glow} />
    <circle cx={x} cy={y} r={r * 1.8} fill="#eef4ff" opacity={0.3 * glow} />
    <path d={`M${x - r},${y - r * 0.6} A${r},${r} 0 1,0 ${x + r * 0.3},${y + r * 0.95} A${r * 0.8},${r * 0.8} 0 1,1 ${x - r},${y - r * 0.6} Z`} fill="#ffffff" opacity={glow} />
  </g>
);

export const Insert: React.FC<{what: string; age: number; dur: number}> = ({what, age, dur}) => {
  const t = age / 60;
  const k = clamp(age / Math.max(1, dur), 0, 1);
  const tc = Math.floor(age / 5) * 5 / 60;
  switch (what) {
    case 'sleepers':
      return (
        <AbsoluteFill style={{background: '#05070f'}}>
          <Push k={k} from={1.05} to={1.15}>
            {svg(
              <>
                <rect x={-200} y={-200} width={2400} height={1500} fill="#0b1024" />
                <ellipse cx={960} cy={860} rx={900} ry={160} fill="#1a1e36" />
                <ellipse cx={960} cy={760} rx={520} ry={260} fill={P.amber} opacity={0.12 + 0.03 * Math.sin(t * 9)} />
                <Actor id="jun" pose={{...GUARD_POSE, ...ACT.sleep, rot: -88} as never} t={tc} x={640} y={880} s={0.9} face={1} windAmt={0.3} />
                <Actor id="ahmei" pose={{...GUARD_POSE, ...ACT.sleep, rot: -88} as never} t={tc} x={1180} y={880} s={0.9} face={1} windAmt={0.3} />
                <QiFlame x={960} y={820} s={0.55} t={t} power={0.9} />
                <path d="M900,860 L1020,840 M910,840 L1010,868" stroke="#2a1a10" strokeWidth={14} strokeLinecap="round" />
              </>,
            )}
            <Particles t={t} kind="embers" count={26} seed={7} area={[860, 500, 200, 340]} power={0.6} />
          </Push>
        </AbsoluteFill>
      );
    case 'eel_eyes':
      return (
        <AbsoluteFill style={{background: '#020308'}}>
          <Push k={k} from={1} to={1.25}>
            {svg(
              <>
                {[0, 1, 2, 3].map((i) => (
                  <ellipse key={i} cx={960} cy={700} rx={200 + ((age * 3 + i * 120) % 500)} ry={40 + ((age * 0.6 + i * 24) % 100)} fill="none" stroke="#3c5a74" strokeWidth={2} opacity={0.5 * (1 - ((age * 3 + i * 120) % 500) / 500)} />
                ))}
                <path d="M700,520 Q780,490 860,520 Q780,540 700,520 Z" fill="#dfe8ff" opacity={clamp(age / 20, 0, 1)} />
                <path d="M1060,520 Q1140,490 1220,520 Q1140,540 1060,520 Z" fill="#dfe8ff" opacity={clamp(age / 20, 0, 1)} />
                <path d="M776,508 L784,532 M1136,508 L1144,532" stroke="#05070d" strokeWidth={6} />
                <ellipse cx={960} cy={520} rx={420} ry={90} fill="#cfe0ff" opacity={0.06} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    case 'crescent_palm':
    case 'crescent_child': {
      const child = what === 'crescent_child';
      const glow = clamp(age / 40, 0, 1) * (0.85 + 0.15 * Math.sin(t * 5));
      return (
        <AbsoluteFill style={{background: child ? '#0a0e22' : '#04060c'}}>
          <Push k={k} from={1.0} to={1.12}>
            {svg(
              <g transform="translate(960,600)">
                <path
                  d="M-200,300 C-220,140 -230,40 -260,-90 C-270,-140 -210,-150 -195,-100 L-160,0 C-170,-140 -160,-230 -120,-240 C-80,-245 -80,-180 -82,-60 C-70,-200 -40,-260 0,-250 C40,-240 30,-160 20,-40 C40,-170 80,-210 110,-190 C140,-170 120,-90 100,10 C130,-60 170,-70 190,-40 C210,-10 150,120 120,300 Z"
                  fill={child ? '#f6dccb' : '#183038'}
                  stroke={P.line}
                  strokeWidth={6}
                />
                <Crescent x={-30} y={60} r={child ? 40 : 56} glow={glow} />
              </g>,
            )}
            <Particles t={t} kind="fireflies" count={18} seed={child ? 12 : 13} area={[600, 300, 700, 600]} power={0.5} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'peaks_dawn':
      return (
        <AbsoluteFill>
          <Push k={k} from={1.02} to={1.1} ox={-60}>
            <AbsoluteFill>
              <DaySky t={t} tod="dawn" />
            </AbsoluteFill>
            <AbsoluteFill>
              <NinePeaks t={t} tod="dawn" tone="far" />
            </AbsoluteFill>
            <AbsoluteFill style={{transform: `translateX(${-k * 60}px)`}}>
              <NinePeaks t={t} tod="dawn" tone="mid" />
            </AbsoluteFill>
            {svg(
              <>
                {Array.from({length: 7}, (_, i) => {
                  const x = ((t * 80 + i * 140) % 2400) - 200;
                  const y = 300 + Math.sin(i * 2 + t) * 30 + i * 12;
                  const w = Math.sin(t * 10 + i) * 8;
                  return <path key={i} d={`M${x - 14},${y + w} Q${x - 6},${y - 6} ${x},${y} Q${x + 6},${y - 6} ${x + 14},${y + w}`} stroke="#2a2440" strokeWidth={3} fill="none" />;
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    case 'day_moon':
      return (
        <AbsoluteFill>
          <Push k={k} from={1.0} to={1.35} ox={-20} oy={30}>
            <DaySky t={t} tod="morning" moon={false} />
            {svg(
              <g transform="translate(960,420)">
                <circle r={420} fill="#ffffff" opacity={0.12} />
                <circle r={170} fill="#f4f6ff" opacity={0.85} />
                <ellipse rx={74} ry={170} fill="none" stroke="#9aa4c8" strokeWidth={3} opacity={0.55} />
                <ellipse rx={136} ry={170} fill="none" stroke="#9aa4c8" strokeWidth={3} opacity={0.45} />
                <circle cx={-40} cy={-30} r={36} fill="#c8cce0" opacity={0.4} />
              </g>,
            )}
          </Push>
        </AbsoluteFill>
      );
    case 'broom_desk':
      return (
        <AbsoluteFill style={{background: '#3a2410'}}>
          <Push k={k} from={1.0} to={1.08}>
            {svg(
              <>
                {Array.from({length: 10}, (_, i) => (
                  <path key={i} d={`M-100,${80 + i * 110} Q960,${60 + i * 110 + Math.sin(i) * 20} 2020,${90 + i * 110}`} stroke="#2a1a0a" strokeWidth={5} fill="none" opacity={0.6} />
                ))}
                <g transform="translate(1200,620) rotate(-8)">
                  <rect x={-260} y={-160} width={520} height={330} fill="#f3ead2" stroke={P.line} strokeWidth={5} />
                  <path d="M0,-160 L0,170" stroke={P.line} strokeWidth={4} />
                  {Array.from({length: 8}, (_, i) => (
                    <path key={i} d={`M${-220 + i * 26},-120 l0,${180 - (i % 3) * 40}`} stroke="#3a1f0f" strokeWidth={5} />
                  ))}
                  <rect x={60} y={-40} width={120} height={120} fill="none" stroke="#c2311f" strokeWidth={8} opacity={clamp((age - 30) / 6, 0, 1)} />
                </g>
                <g transform="translate(240,560) rotate(12) scale(1.9)">
                  <rect x={-60} y={-7} width={420} height={14} rx={6} fill="#8a6234" stroke={P.line} strokeWidth={3} />
                  <path d="M370,-14 L520,-46 L534,0 L520,46 L370,14 Z" fill="#d8b860" stroke={P.line} strokeWidth={3} />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    case 'beads':
    case 'gao_sleeve': {
      const sleeve = what === 'gao_sleeve';
      const drip = (age % 70) / 70;
      return (
        <AbsoluteFill style={{background: '#0c0a16'}}>
          <Push k={k} from={1.0} to={1.12}>
            {svg(
              <>
                <rect x={-200} y={760} width={2400} height={500} fill="#2a2638" />
                <path d="M300,-100 C500,200 700,420 900,520 L1500,520 C1400,300 1300,100 1200,-100 Z" fill="#4a3a6a" stroke={P.line} strokeWidth={6} />
                <path d="M900,520 L1500,520 L1480,560 L920,560 Z" fill="#33284a" />
                {!sleeve &&
                  Array.from({length: 12}, (_, i) => {
                    const a = (i / 12) * Math.PI * 1.7 - 0.3;
                    return <circle key={i} cx={1180 + Math.cos(a) * 120} cy={640 + Math.sin(a) * 90} r={26} fill="#0b0d16" stroke="#8fa0c0" strokeWidth={3} />;
                  })}
                <ellipse cx={sleeve ? 1220 : 1190} cy={sleeve ? 560 + drip * 260 : 700 + drip * 120} rx={10} ry={16} fill="#05070d" stroke="#cfd8ea" strokeWidth={2} />
                <ellipse cx={sleeve ? 1220 : 1190} cy={880} rx={60 + drip * 120} ry={12 + drip * 20} fill="none" stroke="#cfd8ea" strokeWidth={3} opacity={1 - drip} />
                <ellipse cx={sleeve ? 1220 : 1190} cy={880} rx={140} ry={24} fill="#05070d" opacity={0.85} />
                {Array.from({length: 8}, (_, i) => (
                  <circle key={i} cx={(sleeve ? 1220 : 1190) - 100 + rand(i) * 200} cy={876 + rand(i * 3) * 10} r={3 + rand(i * 5) * 4} fill="#e6eefc" opacity={0.8} />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'paper_boat':
      return (
        <AbsoluteFill style={{background: 'linear-gradient(#3a1f3a, #a0504a)'}}>
          <Push k={k} from={1.0} to={1.1}>
            {svg(
              <g transform="translate(960,600)">
                <ellipse cx={0} cy={0} rx={600} ry={300} fill="#ffb070" opacity={0.18} />
                <g transform={`rotate(${Math.sin(t * 1.4) * 3}) scale(3.6)`}>
                  <path d="M-60,0 L60,0 L40,28 L-40,28 Z" fill="#f4efe2" stroke={P.line} strokeWidth={2} />
                  <path d="M-18,0 L6,-62 L30,0 Z" fill="#fbf8ee" stroke={P.line} strokeWidth={2} />
                  <path d="M-40,14 L40,14" stroke="#d8cfba" strokeWidth={1.5} />
                </g>
                <path d="M-420,260 C-360,140 -260,90 -180,120 L-150,180 C-220,170 -300,200 -340,280 Z" fill="#f6dccb" stroke={P.line} strokeWidth={5} />
                <path d="M420,260 C360,140 260,90 180,120 L150,180 C220,170 300,200 340,280 Z" fill="#e8c4ae" stroke={P.line} strokeWidth={5} />
              </g>,
            )}
            <Particles t={t} kind="petals" count={14} seed={21} />
          </Push>
        </AbsoluteFill>
      );
    case 'north_stairs': {
      const fl = age < dur * 0.6 ? 0.9 + 0.1 * Math.sin(t * 20) : clamp(1 - (age - dur * 0.6) / 10, 0, 1);
      return (
        <AbsoluteFill style={{background: '#0a0f1e', filter: 'grayscale(0.6)'}}>
          <Push k={k} from={1.0} to={1.15}>
            {svg(
              <>
                {Array.from({length: 14}, (_, i) => (
                  <rect key={i} x={560 - i * 10} y={980 - i * 52} width={800 + i * 20} height={20} fill="#2a3048" opacity={0.9 - i * 0.04} />
                ))}
                <g transform="translate(960,330)">
                  <path d="M-30,0 L30,0 L26,-160 L-26,-160 Z M-20,-160 L-36,-60 M20,-160 L36,-60" fill="#06080f" stroke="#06080f" strokeWidth={10} />
                  <circle cx={0} cy={-190} r={30} fill="#06080f" />
                </g>
                <g transform="translate(1500,760)">
                  <path d="M-24,0 L24,0 L30,40 L-30,40 Z" fill="#3a2414" />
                  <circle cx={0} cy={-20} r={50 * fl} fill={P.amber} opacity={0.3 * fl} />
                  <path d={`M0,${-48 * fl} C10,-30 10,-14 0,-4 C-10,-14 -10,-30 0,${-48 * fl} Z`} fill={P.amber} opacity={fl} />
                </g>
                {Array.from({length: 60}, (_, i) => (
                  <circle key={i} cx={(rand(i) * 2100 + t * 30) % 1920} cy={(rand(i * 3) * 1080 + t * (60 + rand(i * 7) * 50)) % 1080} r={2 + rand(i * 2) * 3} fill="#ffffff" opacity={0.6} />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'scroll': {
      const u = clamp((age - dur * 0.55) / 30, 0, 1);
      return (
        <AbsoluteFill style={{background: '#120e10'}}>
          <Push k={k} from={1.0} to={1.08}>
            {svg(
              <>
                <rect x={360} y={120} width={1200} height={840} fill="#f3e2b8" stroke={P.line} strokeWidth={6} />
                <rect x={330} y={100} width={1260} height={30} rx={14} fill="#8a2a24" />
                <rect x={330} y={950} width={1260} height={30} rx={14} fill="#8a2a24" />
                <text x={960} y={240} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={64} fill="#3a1f0f">
                  THE LANTERN RITE
                </text>
                {['Tonight, at the third watch,', 'all contestants, guests', 'and their HOUSEHOLDS', 'are invited to offer a lantern', "to Heaven's Lantern."].map((l, i) => (
                  <text key={i} x={960} y={360 + i * 100} textAnchor="middle" fontFamily={FONT.brush} fontSize={56} fill="#3a1f0f">
                    {l}
                  </text>
                ))}
                <path d={`M700,${580} L${700 + 520 * u},${574}`} stroke="#c2311f" strokeWidth={9} strokeLinecap="round" />
                <circle cx={1380} cy={860} r={60} fill="#c2311f" opacity={0.9} />
                <text x={1380} y={876} textAnchor="middle" fontFamily={FONT.title} fontSize={40} fill="#f3e2b8">
                  ☾
                </text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'lanterns_rise':
      return (
        <AbsoluteFill>
          <Push k={k} from={1.0} to={1.1} oy={30}>
            <Sky t={t} moonX={1300} moonY={180} moonR={130} />
            <AbsoluteFill>
              <Mountains tone="far" t={t} />
            </AbsoluteFill>
            <AbsoluteFill>
              <SkyLanterns t={t} rise={clamp(0.2 + k, 0, 1)} count={160} />
            </AbsoluteFill>
            <AbsoluteFill>
              <SkyLanterns t={t + 5} rise={clamp(0.2 + k, 0, 1)} count={14} near />
            </AbsoluteFill>
            <GodRays x={1300} y={180} t={t} power={0.5} />
          </Push>
        </AbsoluteFill>
      );
    case 'moon_thread':
      return (
        <AbsoluteFill>
          <Push k={k} from={1.15} to={1.0} oy={-30}>
            <Sky t={t} moonX={960} moonY={170} moonR={200} moonHot={0.6} />
            <AbsoluteFill>
              <SkyLanterns t={t} rise={1} count={100} />
            </AbsoluteFill>
            <AbsoluteFill style={{transform: 'translateY(300px)'}}>
              <MoonThread t={t} x={960} y={800} k={clamp(age / (dur * 0.7), 0, 1)} />
            </AbsoluteFill>
            <GodRays x={960} y={170} t={t} power={0.9} />
          </Push>
        </AbsoluteFill>
      );
    case 'invoice': {
      // the Lamp's bill: a glowing System scroll, the figures writing themselves in
      const lines = ['KINDLE', '3,000 lantern-flames', 'Interest: applied', 'Charged to: YOUR HOUSEHOLD'];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, #2a1e10 0%, #07060a 75%)'}}>
          <Push k={k} from={1.04} to={1.12}>
            {svg(
              <>
                <rect x={480} y={150} width={960} height={780} rx={18} fill="#f6e6bc" stroke="#c8963a" strokeWidth={8} />
                <rect x={500} y={170} width={920} height={740} rx={12} fill="none" stroke="#c8963a" strokeWidth={2} opacity={0.6} />
                <text x={960} y={270} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={70} fill="#5a2a10">INVOICE</text>
                {lines.map((l, i) => {
                  const o = clamp((age - 14 - i * 18) / 10, 0, 1);
                  return (
                    <text key={i} x={960} y={400 + i * 110} textAnchor="middle" fontFamily={i === 3 ? FONT.title : FONT.brush} fontWeight={i === 3 ? 700 : 400} fontSize={i === 3 ? 52 : 58} fill={i === 3 ? '#b0261c' : '#3a1f0f'} opacity={o}>
                      {l}
                    </text>
                  );
                })}
                <circle cx={1300} cy={820} r={62} fill="#b0261c" opacity={clamp((age - 90) / 8, 0, 1) * 0.92} />
                <path d="M1300,790 C1312,806 1312,822 1300,840 C1288,822 1288,806 1300,790 Z" fill="#f6e6bc" opacity={clamp((age - 90) / 8, 0, 1)} />
              </>,
            )}
            <Particles t={t} kind="embers" count={26} seed={31} power={0.6} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'wet_prints': {
      // dusty flagstones; ordinary dry footprints, and a line of footprints that are puddles
      return (
        <AbsoluteFill style={{background: '#3a3442'}}>
          <Push k={k} from={1.0} to={1.1} oy={-20}>
            {svg(
              <>
                {Array.from({length: 7}, (_, r) =>
                  Array.from({length: 9}, (_, c) => (
                    <rect key={`${r}-${c}`} x={c * 230 - (r % 2) * 110} y={r * 170} width={222} height={162} rx={8} fill={r % 2 ? '#5a5262' : '#625a6c'} stroke="#2a2430" strokeWidth={5} />
                  )),
                )}
                {Array.from({length: 6}, (_, i) => (
                  <ellipse key={`d${i}`} cx={300 + i * 120} cy={900 - i * 150} rx={26} ry={52} fill="#4a4250" opacity={0.6} transform={`rotate(${-20} ${300 + i * 120} ${900 - i * 150})`} />
                ))}
                {Array.from({length: 6}, (_, i) => {
                  const x = 1080 + i * 130;
                  const y = 980 - i * 170;
                  const shine = 0.5 + 0.5 * Math.sin(t * 3 + i);
                  return (
                    <g key={`w${i}`}>
                      <ellipse cx={x} cy={y} rx={34} ry={64} fill="#1e3a48" opacity={0.85} transform={`rotate(-15 ${x} ${y})`} />
                      <ellipse cx={x - 8} cy={y - 18} rx={10} ry={20} fill="#9ff0ff" opacity={0.35 + 0.3 * shine} transform={`rotate(-15 ${x} ${y})`} />
                      <circle cx={x} cy={y} r={40 + ((t * 30 + i * 13) % 40)} fill="none" stroke="#9ff0ff" strokeWidth={2} opacity={0.4 * (1 - ((t * 30 + i * 13) % 40) / 40)} />
                    </g>
                  );
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'black_pill': {
      // an old hand opening over a single bead of black water with a sea-green core
      const open = EASE(clamp(age / 40, 0, 1));
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 55%, #1a2a2e 0%, #05080a 75%)'}}>
          <Push k={k} from={1.0} to={1.12}>
            {svg(
              <>
                <path d={`M640,860 C700,${720 - open * 60} 820,${620 - open * 40} 960,${610 - open * 30} C1100,${620 - open * 40} 1220,${720 - open * 60} 1280,860 Z`} fill="#c8b0a0" stroke={P.line} strokeWidth={6} />
                {Array.from({length: 4}, (_, i) => (
                  <path key={i} d={`M${760 + i * 110},${700 - open * 40} q 20,${-120 * (1 - open)} 40,${-160 * (1 - open) - 40}`} stroke={P.line} strokeWidth={6} fill="none" opacity={0.6} />
                ))}
                <path d="M640,860 C620,960 700,1080 760,1080 L1160,1080 C1220,1080 1300,960 1280,860" fill="#4a3a6a" stroke={P.line} strokeWidth={6} />
                <circle cx={960} cy={640 - open * 30} r={120} fill="#3fb8a8" opacity={0.18 * open} />
                <circle cx={960} cy={640 - open * 30} r={46} fill="#06100f" stroke="#3fb8a8" strokeWidth={3} />
                <ellipse cx={948} cy={624 - open * 30} rx={12} ry={8} fill="#9ff0e8" opacity={0.7} />
                <circle cx={960} cy={640 - open * 30} r={16 + 4 * Math.sin(t * 5)} fill="#3fb8a8" opacity={0.5} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'hall_lamp': {
      // first life: the Hall of Lamps; one red lamp in the middle of the row goes out (Lan's)
      const fl = age < dur * 0.55 ? 0.92 + 0.08 * Math.sin(t * 17) : clamp(1 - (age - dur * 0.55) / 14, 0, 1);
      return (
        <AbsoluteFill style={{background: '#090b14', filter: 'grayscale(0.55)'}}>
          <Push k={k} from={1.0} to={1.18}>
            {svg(
              <>
                {[0, 1, 2].map((r) =>
                  Array.from({length: 11}, (_, c) => {
                    const x = 160 + c * 160 + r * 40;
                    const y = 360 + r * 230;
                    const lan = r === 1 && c === 5;
                    const lit = lan ? fl : rand(c * 3 + r * 17) > 0.75 ? 1 : 0;
                    return (
                      <g key={`${r}-${c}`} transform={`translate(${x},${y})`} opacity={1 - r * 0.2}>
                        <rect x={-50} y={10} width={100} height={14} fill="#2a2030" />
                        <path d="M-22,0 L22,0 L28,36 L-28,36 Z" fill="#3a2414" />
                        {lit > 0 && <circle cx={0} cy={-24} r={44 * lit} fill={lan ? '#ff6a5a' : P.amber} opacity={0.28 * lit} />}
                        {lit > 0 && <path d={`M0,${-50 * lit} C10,-32 10,-14 0,-4 C-10,-14 -10,-32 0,${-50 * lit} Z`} fill={lan ? '#ff6a5a' : P.amber} opacity={lit} />}
                      </g>
                    );
                  }),
                )}
                {fl < 0.6 && <path d={`M960,${560 - (1 - fl) * 120} q 14,-40 -6,-80 q -18,-40 8,-90`} stroke="#c8ccd6" strokeWidth={5} fill="none" opacity={0.6 * (1 - fl)} />}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'well_rope': {
      // Tao's measuring rope: one knot for every night, the wet line climbing higher each time
      const wetTo = lerp(0.2, 0.75, EASE(clamp(k * 1.3, 0, 1)));
      return (
        <AbsoluteFill style={{background: '#0a0e1c'}}>
          <Push k={k} from={1.0} to={1.12} oy={-30}>
            {svg(
              <>
                <rect x={0} y={0} width={1920} height={1080} fill="#0c1226" />
                <path d="M960,-20 L960,1100" stroke="#8a6a3a" strokeWidth={22} />
                <path d={`M960,${1100 - wetTo * 1100} L960,1100`} stroke="#3a2c1e" strokeWidth={24} />
                {Array.from({length: 12}, (_, i) => (
                  <g key={i} transform={`translate(960,${1000 - i * 80})`}>
                    <ellipse cx={0} cy={0} rx={26} ry={16} fill="#6a4a2a" stroke="#140c08" strokeWidth={3} />
                    <text x={60} y={12} fontFamily={FONT.brush} fontSize={40} fill="#e8dcc0" opacity={0.85}>{`night ${30 - i}`}</text>
                  </g>
                ))}
                {Array.from({length: 18}, (_, i) => (
                  <circle key={i} cx={960 + Math.sin(i) * 8} cy={(1100 - wetTo * 1100 + ((t * 120 + i * 60) % 400))} r={5} fill="#9ab0e8" opacity={0.7} />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'alliance_seal': {
      const stamp = clamp((age - 20) / 8, 0, 1);
      return (
        <AbsoluteFill style={{background: '#1a1410'}}>
          <Push k={k} from={1.04} to={1.12}>
            {svg(
              <>
                <rect x={260} y={60} width={1400} height={960} fill="#4a2a20" />
                {Array.from({length: 6}, (_, i) => (
                  <rect key={i} x={320 + (i % 3) * 440} y={120 + Math.floor(i / 3) * 460} width={400} height={420} fill="#2e1a14" stroke="#140c08" strokeWidth={6} />
                ))}
                <path d="M300,200 L1620,880" stroke="#f3ead2" strokeWidth={120} />
                <path d="M300,880 L1620,200" stroke="#f3ead2" strokeWidth={120} />
                <text x={960} y={330} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={62} fill="#3a1f0f" transform="rotate(27 960 330)">SEALED BY ORDER</text>
                <text x={960} y={800} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={56} fill="#3a1f0f" transform="rotate(-27 960 800)">OF THE ALLIANCE</text>
                <g transform={`translate(960,540) scale(${lerp(1.6, 1, stamp)})`} opacity={stamp}>
                  <circle cx={0} cy={0} r={150} fill="#b01e1e" />
                  <circle cx={0} cy={0} r={128} fill="none" stroke="#f3ead2" strokeWidth={6} />
                  <text x={0} y={-10} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={44} fill="#f3ead2">IRON CRANE</text>
                  <text x={0} y={46} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#f3ead2">Feng Wuji</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'empty_rack': {
      return (
        <AbsoluteFill style={{background: '#120c10'}}>
          <Push k={k} from={1.0} to={1.14}>
            {svg(
              <>
                <rect x={0} y={0} width={1920} height={1080} fill="#1c1418" />
                <rect x={360} y={300} width={1200} height={40} fill="#5a3418" stroke="#140c08" strokeWidth={5} />
                <rect x={360} y={700} width={1200} height={40} fill="#5a3418" stroke="#140c08" strokeWidth={5} />
                {[520, 1400].map((x) => (
                  <g key={x}>
                    <rect x={x - 30} y={250} width={60} height={100} fill="#3a2010" stroke="#140c08" strokeWidth={4} />
                    <rect x={x - 30} y={650} width={60} height={100} fill="#3a2010" stroke="#140c08" strokeWidth={4} />
                  </g>
                ))}
                {/* dust outline where the Red Kite sword lay — and a wet print on the wood */}
                <rect x={480} y={470} width={960} height={30} rx={14} fill="none" stroke="#e8dcc0" strokeWidth={4} strokeDasharray="18 12" opacity={0.6} />
                <rect x={480} y={510} width={960} height={14} fill="#3a2010" />
                <ellipse cx={1180} cy={560} rx={70} ry={26} fill="#6a86c0" opacity={0.35 + 0.1 * Math.sin(t * 2)} />
                <path d="M1180,580 q4,30 0,60" stroke="#6a86c0" strokeWidth={6} opacity={0.5} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'drowned_moon': {
      const dk = clamp((age - 10) / Math.max(30, dur * 0.6), 0, 1);
      return (
        <AbsoluteFill style={{background: '#02060a'}}>
          <Push k={k} from={1.0} to={1.2}>
            {svg(
              <>
                <ellipse cx={960} cy={560} rx={900} ry={420} fill="#061214" />
                <ellipse cx={960} cy={560} rx={900} ry={420} fill="none" stroke="#2a3a44" strokeWidth={40} />
                {Array.from({length: 6}, (_, i) => {
                  const r = (t * 90 + i * 80) % 480;
                  return <ellipse key={i} cx={960} cy={560} rx={r} ry={r * 0.45} fill="none" stroke="#3fd0c0" strokeWidth={3} opacity={0.4 * (1 - r / 480)} />;
                })}
                <circle cx={960} cy={540} r={190} fill="#eef4ff" opacity={1 - dk} />
                <circle cx={960} cy={540} r={190} fill="#000" opacity={dk} />
                <circle cx={960} cy={540} r={196} fill="none" stroke="#cfe0ff" strokeWidth={6} opacity={dk} />
                <circle cx={960} cy={540} r={260} fill="#3fd0c0" opacity={0.12 * dk} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'scripture_well': {
      const sink = EASE(clamp(age / Math.max(1, dur), 0, 1));
      return (
        <AbsoluteFill style={{background: '#02060a'}}>
          <Push k={k} from={1.0} to={1.1}>
            {svg(
              <>
                <ellipse cx={960} cy={600} rx={900} ry={420} fill="#061214" />
                <ellipse cx={960} cy={600} rx={720} ry={300} fill="#3fd0c0" opacity={0.25 * (1 - sink)} />
                <g transform={`translate(960,${400 + sink * 260}) scale(${1 - sink * 0.5}) rotate(${sink * 12})`} opacity={1 - sink * 0.6}>
                  <rect x={-200} y={-140} width={400} height={280} fill="#e8d8a8" stroke="#3a1f0f" strokeWidth={8} />
                  <rect x={-200} y={-140} width={30} height={280} fill="#8a2a1e" />
                  <text x={20} y={-30} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={44} fill="#3a1f0f">LAMPFIRE</text>
                  <text x={20} y={30} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={44} fill="#3a1f0f">SCRIPTURE</text>
                  <circle cx={20} cy={-110} r={60} fill={P.amber} opacity={0.4 * (1 - sink)} />
                </g>
                <circle cx={960} cy={640} r={220 + sink * 200} fill={P.amber} opacity={0.25 * sink} />
              </>,
            )}
            <Particles t={t} kind="embers" count={40} seed={8} power={1} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'lamp_relight': {
      // Jun's lamp: out, smoke, dark… then a new flame, the label rewritten in a hand Ren knows
      const out = clamp((age - 12) / 18, 0, 1);
      const re = clamp((age - dur * 0.55) / 20, 0, 1);
      const fl = re > 0 ? re * (0.9 + 0.1 * Math.sin(t * 14)) : (1 - out) * (0.9 + 0.1 * Math.sin(t * 17));
      return (
        <AbsoluteFill style={{background: '#06070c'}}>
          <Push k={k} from={1.0} to={1.2}>
            {svg(
              <>
                <g transform="translate(960,700)">
                  <path d="M-70,0 L70,0 L90,70 L-90,70 Z" fill="#3a2414" stroke="#140c08" strokeWidth={5} />
                  {fl > 0 && <circle cx={0} cy={-60} r={140 * fl} fill={re > 0 ? '#ff9a6a' : P.amber} opacity={0.25 * fl} />}
                  {fl > 0 && <path d={`M0,${-170 * fl} C30,-110 30,-50 0,-10 C-30,-50 -30,-110 0,${-170 * fl} Z`} fill={re > 0 ? '#ffb07a' : P.amber} opacity={fl} />}
                  {out > 0.3 && re === 0 && <path d={`M0,-20 q 30,-80 -10,-160 q -30,-80 20,-180`} stroke="#c8ccd6" strokeWidth={8} fill="none" opacity={0.5 * out} />}
                  <rect x={-150} y={100} width={300} height={70} fill="#e8dcc0" stroke="#3a1f0f" strokeWidth={4} />
                  <text x={0} y={150} textAnchor="middle" fontFamily={re > 0 ? FONT.brush : FONT.title} fontWeight={700} fontSize={44} fill={re > 0 ? '#9a1e1a' : '#3a1f0f'}>LU JUN</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'feng_letter': {
      // Feng Tai's letter, in a tidy, arrogant hand, sealed in white wax with a crane
      const lines = ['Bai Ren —', 'My father signed the seal.', 'Tomorrow night he brings', 'the Alliance up your road.', 'I am coming too.', 'Which side: undecided.', '— Feng Tai'];
      return (
        <AbsoluteFill style={{background: '#0c0e16'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={560} y={150} width={800} height={640} fill="#f1ecdf" stroke="#3a3a4a" strokeWidth={6} />
                <rect x={560} y={150} width={800} height={640} fill="#c8d4f0" opacity={0.12} />
                {lines.map((l, i) => (
                  <text key={i} x={i === lines.length - 1 ? 1300 : 620} y={232 + i * 76} textAnchor={i === lines.length - 1 ? 'end' : 'start'} fontFamily={FONT.brush} fontSize={46} fill="#1e2440" opacity={clamp((age - i * 6) / 10, 0, 1)}>
                    {l}
                  </text>
                ))}
                <circle cx={680} cy={720} r={42} fill="#e8ecf4" stroke="#8a94ac" strokeWidth={5} />
                <path d="M656,732 q24,-40 48,-16 M680,716 l0,-24" stroke="#5a6278" strokeWidth={5} fill="none" />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'year23': {
      // a Ledger page burning from the edges: YEAR 23 · SU QINGHE, with a sketch of a broom and a sword crossed
      const burn = clamp((age - 30) / Math.max(60, dur * 1.6), 0, 0.85);
      return (
        <AbsoluteFill style={{background: '#0a0708'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <defs>
                  <radialGradient id="burnG" cx="50%" cy="50%" r="50%">
                    <stop offset={`${Math.max(0, 70 - burn * 60)}%`} stopColor="#f3e2b8" />
                    <stop offset={`${Math.max(5, 82 - burn * 60)}%`} stopColor="#7a3a10" />
                    <stop offset={`${Math.max(10, 88 - burn * 60)}%`} stopColor="#000000" stopOpacity={0} />
                  </radialGradient>
                </defs>
                <rect x={440} y={110} width={1040} height={860} fill="url(#burnG)" />
                <text x={960} y={300} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={84} fill="#3a1f0f" opacity={1 - burn * 0.6}>YEAR 23</text>
                <text x={960} y={400} textAnchor="middle" fontFamily={FONT.brush} fontSize={62} fill="#7a1e14" opacity={1 - burn * 0.7}>Su Qinghe</text>
                <g transform="translate(960,640)" opacity={1 - burn * 0.8} stroke="#3a1f0f" strokeWidth={8} strokeLinecap="round">
                  <path d="M-170,140 L170,-140" />
                  <path d="M-150,-150 L150,150" />
                  <path d="M150,150 l30,40 M150,150 l40,25 M150,150 l45,5" />
                </g>
                <text x={960} y={880} textAnchor="middle" fontFamily={FONT.brush} fontSize={44} fill="#3a1f0f" opacity={1 - burn}>price of return — agreed</text>
              </>,
            )}
            <Particles t={t} kind="embers" count={60} seed={23} power={1.2} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'two_bowls': {
      // Lan's noodles: two bowls, the bigger one pushed across to Ren… then, the first life: one bowl, cold
      const past = clamp((age - dur * 0.55) / 24, 0, 1);
      return (
        <AbsoluteFill style={{background: '#120c0a'}}>
          <Push k={k} from={1.02} to={1.14}>
            {svg(
              <>
                <rect x={-200} y={560} width={2320} height={600} fill="#4a2c1a" />
                <rect x={-200} y={560} width={2320} height={14} fill="#6a4228" />
                <ellipse cx={960} cy={520} rx={900} ry={420} fill={P.amber} opacity={0.12 * (1 - past)} />
                {[{x: 700, s: 1}, {x: 1220, s: 1.25}].map((b, i) => {
                  const gone = i === 0 ? past : 0;
                  return (
                    <g key={i} transform={`translate(${b.x + (i === 1 ? -past * 260 : 0)},700) scale(${b.s})`} opacity={1 - gone}>
                      <path d="M-150,-40 Q-140,90 0,100 Q140,90 150,-40 Z" fill="#e8e0d0" stroke="#2a1a12" strokeWidth={5} />
                      <path d="M-150,-40 Q-140,90 0,100 Q140,90 150,-40 Z" fill="#3a5a8a" opacity={0.25} />
                      <ellipse cx={0} cy={-40} rx={150} ry={34} fill={past > 0.5 && i === 1 ? '#6a5a40' : '#e8b860'} stroke="#2a1a12" strokeWidth={4} />
                      {Array.from({length: 5}, (_, q) => (
                        <path key={q} d={`M${-90 + q * 40},-44 q14,-10 28,0`} stroke="#fff0c0" strokeWidth={4} fill="none" opacity={1 - past} />
                      ))}
                      {Array.from({length: 3}, (_, q) => (
                        <path key={`s${q}`} d={`M${-40 + q * 40},-90 q-20,-50 0,-100 q20,-50 0,-100`} stroke="#f4ecdc" strokeWidth={6} fill="none" opacity={(0.35 + 0.15 * Math.sin(t * 3 + q)) * (1 - past)} transform={`translate(0,${-((t * 30 + q * 20) % 30)})`} />
                      ))}
                    </g>
                  );
                })}
                <rect x={-200} y={-100} width={2320} height={1300} fill="#1a2a50" opacity={0.45 * past} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'salt_slippers': {
      // the sleeping Sect Leader's slippers: crusted white with sea salt, wet prints leading away to the door
      return (
        <AbsoluteFill style={{background: '#140e10'}}>
          <Push k={k} from={1.0} to={1.12} ox={-30}>
            {svg(
              <>
                <rect x={-200} y={0} width={2320} height={1200} fill="#24181a" />
                {Array.from({length: 18}, (_, i) => (
                  <line key={i} x1={-200 + i * 140} y1={0} x2={-600 + i * 200} y2={1080} stroke="#120a0c" strokeWidth={4} />
                ))}
                {[0, 1].map((i) => (
                  <g key={i} transform={`translate(${760 + i * 300},640) rotate(${i ? 8 : -6})`}>
                    <path d="M-110,0 Q-120,-70 -40,-80 L90,-70 Q130,-40 110,0 Q0,30 -110,0 Z" fill="#2e3a4e" stroke="#0a0c12" strokeWidth={5} />
                    <path d="M-40,-78 Q10,-120 90,-70" fill="#3e4c5e" stroke="#0a0c12" strokeWidth={4} />
                    {Array.from({length: 9}, (_, q) => (
                      <path key={q} d={`M${-100 + q * 24},${-6 - (q % 3) * 14} l14,-4`} stroke="#f4f8ff" strokeWidth={4} opacity={0.85} />
                    ))}
                    <ellipse cx={0} cy={14} rx={150} ry={16} fill="#9ab0e8" opacity={0.35} />
                  </g>
                ))}
                {Array.from({length: 7}, (_, i) => (
                  <ellipse key={i} cx={1260 + i * 120} cy={720 - i * 50} rx={34} ry={14} fill="#9ab0e8" opacity={clamp((age - 20 - i * 8) / 12, 0, 0.45)} />
                ))}
                {Array.from({length: 26}, (_, i) => (
                  <circle key={`g${i}`} cx={680 + rand(i * 3) * 520} cy={560 + rand(i * 5) * 90} r={2.5} fill="#ffffff" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 3 + i))} />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'pledge_compare': {
      // Su's audit: Jun's relit label beside the Ledger's pledge. Same Keeper's script. Different ink.
      const note = clamp((age - dur * 0.45) / 16, 0, 1);
      return (
        <AbsoluteFill style={{background: '#0c0a0a'}}>
          <Push k={k} from={1.0} to={1.06}>
            {svg(
              <>
                <rect x={260} y={140} width={620} height={560} fill="#f1e6cc" stroke="#3a1f0f" strokeWidth={6} />
                <text x={570} y={230} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={34} fill="#3a1f0f">LAMP · LU JUN</text>
                <text x={570} y={410} textAnchor="middle" fontFamily={FONT.brush} fontSize={96} fill="#9a1e1a">Lu Jun</text>
                <text x={570} y={520} textAnchor="middle" fontFamily={FONT.brush} fontSize={54} fill="#9a1e1a">731 days</text>
                <rect x={1040} y={140} width={620} height={560} fill="#e4d4b0" stroke="#3a1f0f" strokeWidth={6} />
                <text x={1350} y={230} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={34} fill="#3a1f0f">LEDGER · PLEDGE</text>
                <text x={1350} y={370} textAnchor="middle" fontFamily={FONT.brush} fontSize={70} fill="#5a3a22">Lu Jun —</text>
                <text x={1350} y={460} textAnchor="middle" fontFamily={FONT.brush} fontSize={54} fill="#5a3a22">two years,</text>
                <text x={1350} y={540} textAnchor="middle" fontFamily={FONT.brush} fontSize={54} fill="#5a3a22">to the sea</text>
                <rect x={1530} y={580} width={90} height={90} fill="#b01e1e" opacity={0.85} />
                <text x={1575} y={640} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={44} fill="#f3ead2">月</text>
                <g opacity={note}>
                  <text x={570} y={790} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={40} fill="#ffd08a">INK: 3 DAYS OLD</text>
                  <text x={1350} y={790} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={40} fill="#9fdcff">INK: 20 YEARS OLD</text>
                  <text x={960} y={880} textAnchor="middle" fontFamily={FONT.brush} fontSize={46} fill="#e8dcc0">same hand… or the hand that taught it</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gao_letter': {
      // a letter that arrived wet: sea-stained, the ink run, a ring of salt where a cup sat on it
      const lines = ['Keeper —', 'Low tide, tomorrow night.', 'The Long Road will be dry.', 'I have her sword, and her', 'twenty years. Bring her.', 'Come without her: I keep both.', '— G.'];
      return (
        <AbsoluteFill style={{background: '#06100f'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={540} y={100} width={840} height={680} fill="#d8d6c4" stroke="#1e3a3a" strokeWidth={6} />
                <path d="M540,600 Q760,520 1000,650 Q1200,740 1380,660 L1380,780 L540,780 Z" fill="#3fb8a8" opacity={0.22} />
                <circle cx={1220} cy={260} r={70} fill="none" stroke="#f4f8ff" strokeWidth={8} opacity={0.6} />
                {lines.map((l, i) => (
                  <text key={i} x={i === lines.length - 1 ? 1320 : 600} y={182 + i * 80} textAnchor={i === lines.length - 1 ? 'end' : 'start'} fontFamily={FONT.brush} fontSize={46} fill="#0e2a30" opacity={clamp((age - i * 6) / 10, 0, 1)}>
                    {l}
                  </text>
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'keeper_script': {
      // the old Keeper writes on the sea itself: two characters of light hold back a wall of water
      const w = clamp(age / 40, 0, 1);
      return (
        <AbsoluteFill style={{background: '#020a0e'}}>
          <Push k={k} from={1.0} to={1.12}>
            {svg(
              <>
                <rect x={-200} y={0} width={2320} height={1200} fill="#04161c" />
                <path d={`M-200,${760 - w * 520} Q480,${700 - w * 560} 960,${760 - w * 540} Q1440,${700 - w * 560} 2120,${760 - w * 520} L2120,1200 L-200,1200 Z`} fill="#0e3a4a" />
                {Array.from({length: 12}, (_, i) => (
                  <path key={i} d={`M${-200 + i * 200 + ((t * 40) % 200)},${770 - w * 530} q50,-20 100,0`} stroke="#eef8ff" strokeWidth={5} fill="none" opacity={0.5} />
                ))}
                <circle cx={960} cy={420} r={360} fill="#ffd08a" opacity={0.12 * w + 0.05 * Math.sin(t * 4)} />
                <text x={760} y={520} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={260} fill="#ffe2a0" opacity={clamp((age - 10) / 20, 0, 1)}>守</text>
                <text x={1160} y={520} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={260} fill="#ffe2a0" opacity={clamp((age - 26) / 20, 0, 1)}>燈</text>
              </>,
            )}
            <Particles t={t} kind="embers" count={50} seed={29} power={1.1} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'arrears': {
      // the sea's bill, left on the well-stone by a drowned bailiff: wet, salt-ringed, the figures writing themselves
      const lines = ['MOONWELL SECT', 'Payment plan: ENDED', 'Outstanding: 20 YEARS', 'Collection: nightly'];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #0e2a2c 0%, #02080a 75%)'}}>
          <Push k={k} from={1.03} to={1.12}>
            {svg(
              <>
                <rect x={500} y={110} width={920} height={720} rx={14} fill="#cfd6c8" stroke="#1e4a4a" strokeWidth={8} />
                <path d="M500,640 Q720,560 980,690 Q1200,780 1420,700 L1420,830 L500,830 Z" fill="#3fb8a8" opacity={0.25} />
                <circle cx={1260} cy={250} r={74} fill="none" stroke="#f4f8ff" strokeWidth={8} opacity={0.55} />
                <text x={960} y={220} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={64} fill="#0e2a30">ARREARS</text>
                {lines.map((l, i) => (
                  <text key={i} x={960} y={350 + i * 105} textAnchor="middle" fontFamily={i === 2 ? FONT.title : FONT.brush} fontWeight={i === 2 ? 700 : 400} fontSize={i === 2 ? 58 : 54} fill={i === 2 ? '#8a1a1a' : '#0e2a30'} opacity={clamp((age - 12 - i * 16) / 10, 0, 1)}>
                    {l}
                  </text>
                ))}
                {Array.from({length: 10}, (_, i) => (
                  <circle key={i} cx={560 + rand(i * 7) * 800} cy={140 + ((t * 60 + i * 90) % 700)} r={5} fill="#9fdcff" opacity={0.5} />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gao_book': {
      // Gao's own ledger, brought up from the cave: every line balanced… except one with no receiver
      const note = clamp((age - dur * 0.5) / 14, 0, 1);
      const rows = [['QIAO BAI', '41 years', 'repaid'], ['LU JUN', '2 years', 'repaid'], ['MOONWELL', '20 years', 'in arrears'], ['HU LAN', '20 years', 'held: Red Kite sword']];
      return (
        <AbsoluteFill style={{background: '#04100e'}}>
          <Push k={k} from={1.0} to={1.08}>
            {svg(
              <>
                <rect x={300} y={110} width={1320} height={740} rx={10} fill="#1e3a34" stroke="#0a1a16" strokeWidth={8} />
                <rect x={340} y={140} width={1240} height={680} fill="#d6dcc8" />
                <line x1={960} y1={140} x2={960} y2={820} stroke="#8a9a88" strokeWidth={4} />
                <text x={960} y={210} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={44} fill="#0e2a30">THE LONG ROAD · ACCOUNTS</text>
                {rows.map((r, i) => (
                  <g key={i} opacity={clamp((age - 8 - i * 10) / 10, 0, 1)}>
                    <text x={400} y={310 + i * 95} fontFamily={FONT.brush} fontSize={46} fill="#0e2a30">{r[0]}</text>
                    <text x={760} y={310 + i * 95} fontFamily={FONT.brush} fontSize={42} fill="#0e2a30">{r[1]}</text>
                    <text x={1010} y={310 + i * 95} fontFamily={FONT.brush} fontSize={42} fill={i === 3 ? '#8a1a1a' : '#2e4a40'}>{r[2]}</text>
                  </g>
                ))}
                <g opacity={note}>
                  <text x={400} y={700} fontFamily={FONT.brush} fontSize={46} fill="#8a1a1a">released at low tide →</text>
                  <text x={1010} y={700} fontFamily={FONT.title} fontWeight={700} fontSize={44} fill="#8a1a1a">RECEIVED BY: ——</text>
                  <ellipse cx={1240} cy={688} rx={250} ry={56} fill="none" stroke="#b01e1e" strokeWidth={5} />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gold_ink': {
      // Su Qinghe's hand resting on her ledger: fingertips stained with gold ink — Heaven's ink. Her own is red.
      const glint = 0.5 + 0.5 * Math.sin(t * 3);
      const fingers = [{y: 560, l: 300}, {y: 620, l: 340}, {y: 680, l: 320}, {y: 738, l: 270}];
      return (
        <AbsoluteFill style={{background: '#100c08'}}>
          <Push k={k} from={1.0} to={1.12} ox={-30}>
            {svg(
              <>
                <rect x={-200} y={380} width={2320} height={800} fill="#e8dcc0" />
                {Array.from({length: 8}, (_, i) => (
                  <line key={i} x1={120} y1={440 + i * 66} x2={1800} y2={440 + i * 66} stroke="#c8b898" strokeWidth={3} />
                ))}
                <text x={180} y={500} fontFamily={FONT.brush} fontSize={46} fill="#9a1e1a">Lu Jun — 731 d.</text>
                <text x={180} y={632} fontFamily={FONT.brush} fontSize={46} fill="#9a1e1a">Hu Lan — 33 d.</text>
                <text x={180} y={764} fontFamily={FONT.brush} fontSize={46} fill="#c8963a" opacity={0.9}>OPERATOR —</text>
                <g transform="rotate(-6 1500 650)">
                  {fingers.map((g, i) => (
                    <g key={i}>
                      <rect x={1400 - g.l} y={g.y - 26} width={g.l + 120} height={52} rx={26} fill="#f6dccb" stroke="#2a1a12" strokeWidth={5} />
                      <ellipse cx={1400 - g.l + 30} cy={g.y} rx={30} ry={22} fill="#e8c060" opacity={i < 3 ? 0.95 : 0.6} />
                      <ellipse cx={1400 - g.l + 24} cy={g.y - 8} rx={10} ry={5} fill="#fff6c8" opacity={glint} />
                    </g>
                  ))}
                  <path d="M1400,520 C1480,500 1640,500 1760,540 L1820,700 C1760,800 1560,820 1420,790 Z" fill="#f6dccb" stroke="#2a1a12" strokeWidth={5} />
                  <path d="M1500,520 C1440,460 1360,440 1300,470" stroke="#2a1a12" strokeWidth={5} fill="#f6dccb" />
                  <rect x={1720} y={520} width={300} height={300} fill="#f3ead2" stroke="#2a1a12" strokeWidth={5} />
                </g>
                <g transform="rotate(18 900 870)">
                  <rect x={600} y={856} width={560} height={26} rx={12} fill="#6a4a2a" stroke="#2a1a12" strokeWidth={4} />
                  <path d="M600,856 L520,869 L600,882 Z" fill="#e8c060" stroke="#2a1a12" strokeWidth={3} />
                </g>
                <text x={1640} y={420} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={90} fill="#e8c060" opacity={0.85}>天</text>
              </>,
            )}
            <Particles t={t} kind="embers" count={14} seed={41} power={0.4} />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'su_report': {
      // the letter Su sent upward, written in Heaven's gold, sealed with 天
      const lines = ['To the Ledger of Heaven —', 'Moonwell Sect. The Keeper.', 'An unlicensed OPERATOR', "runs inside his System.", 'My price: year twenty-three.', '— Su Qinghe, auditor'];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #2a2210 0%, #060504 75%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={520} y={100} width={880} height={720} fill="#f8f0d8" stroke="#c8963a" strokeWidth={8} />
                {lines.map((l, i) => (
                  <text key={i} x={580} y={200 + i * 92} fontFamily={FONT.brush} fontSize={i === 2 ? 52 : 46} fontWeight={i === 2 ? 700 : 400} fill={i === 4 ? '#9a1e1a' : '#8a6418'} opacity={clamp((age - i * 7) / 10, 0, 1)}>
                    {l}
                  </text>
                ))}
                <circle cx={1290} cy={720} r={64} fill="#e8c060" opacity={clamp((age - 50) / 8, 0, 1)} />
                <text x={1290} y={748} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={72} fill="#5a3a10" opacity={clamp((age - 50) / 8, 0, 1)}>天</text>
              </>,
            )}
            <GodRays x={960} y={-80} t={t} power={0.4} color="#ffe8a0" />
          </Push>
        </AbsoluteFill>
      );
    }
    case 'soup_bowl': {
      // a bowl of soup on an empty bed's edge, steaming… then the same bowl, empty, chopsticks laid across
      const empty = clamp((age - dur * 0.55) / 14, 0, 1);
      return (
        <AbsoluteFill style={{background: '#0c0a10'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={-200} y={0} width={2320} height={1200} fill="#1a1620" />
                <rect x={-200} y={600} width={2320} height={140} fill="#3a2c24" stroke="#120c0a" strokeWidth={5} />
                <rect x={-200} y={560} width={2320} height={50} fill="#d8d0bc" />
                <ellipse cx={960} cy={520} rx={700} ry={300} fill={P.amber} opacity={0.1} />
                <g transform="translate(960,560)">
                  <path d="M-160,-60 Q-150,70 0,80 Q150,70 160,-60 Z" fill="#e8e0d0" stroke="#2a1a12" strokeWidth={5} />
                  <ellipse cx={0} cy={-60} rx={160} ry={36} fill={empty > 0.5 ? '#c8c0b0' : '#d8a050'} stroke="#2a1a12" strokeWidth={4} />
                  {Array.from({length: 3}, (_, q) => (
                    <path key={q} d={`M${-50 + q * 50},-110 q-20,-50 0,-100 q20,-50 0,-100`} stroke="#f4ecdc" strokeWidth={6} fill="none" opacity={(0.35 + 0.15 * Math.sin(t * 3 + q)) * (1 - empty)} transform={`translate(0,${-((t * 30 + q * 20) % 30)})`} />
                  ))}
                  <g opacity={empty}>
                    <line x1={-190} y1={-70} x2={190} y2={-96} stroke="#6a4a2a" strokeWidth={9} strokeLinecap="round" />
                    <line x1={-190} y1={-56} x2={190} y2={-80} stroke="#6a4a2a" strokeWidth={9} strokeLinecap="round" />
                  </g>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'two_flames': {
      // Hu Lan's lamp on the top shelf: one wick, two flames — her red, and a pale one beside it
      const fl = (ph: number) => 1 + 0.08 * Math.sin(t * 9 + ph) + 0.05 * Math.sin(t * 15 + ph * 2);
      return (
        <AbsoluteFill style={{background: '#06050a'}}>
          <Push k={k} from={1.0} to={1.16} oy={10}>
            {svg(
              <>
                <rect x={-200} y={700} width={2320} height={40} fill="#3a2418" />
                <ellipse cx={960} cy={480} rx={520} ry={360} fill="#ff6a5a" opacity={0.08} />
                <path d="M800,640 Q960,760 1120,640 L1080,700 Q960,740 840,700 Z" fill="#8a5a2a" stroke="#1a0c06" strokeWidth={5} />
                <ellipse cx={960} cy={640} rx={160} ry={26} fill="#5a3a1a" stroke="#1a0c06" strokeWidth={4} />
                <g transform={`translate(900,620) scale(${fl(0)})`}>
                  <path d="M0,0 C-50,-60 -20,-150 0,-210 C20,-150 50,-60 0,0 Z" fill="#ff6a3a" />
                  <path d="M0,-10 C-24,-50 -10,-110 0,-150 C10,-110 24,-50 0,-10 Z" fill="#ffd08a" />
                </g>
                <g transform={`translate(1020,620) scale(${fl(1.7) * 0.9})`} opacity={0.55 + 0.25 * Math.sin(t * 1.3)}>
                  <path d="M0,0 C-50,-60 -20,-150 0,-210 C20,-150 50,-60 0,0 Z" fill="#9fdcff" />
                  <path d="M0,-10 C-24,-50 -10,-110 0,-150 C10,-110 24,-50 0,-10 Z" fill="#eef8ff" />
                </g>
                <rect x={810} y={760} width={300} height={70} fill="#f1e6cc" stroke="#3a1f0f" strokeWidth={4} />
                <text x={960} y={810} textAnchor="middle" fontFamily={FONT.brush} fontSize={44} fill="#9a1e1a">Hu Lan</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'nameless_lamp': {
      // the lowest shelf of the Hall: one lamp with a blank tag; a Keeper's hand pours oil; the flame has a dark heart
      const pour = clamp((age - 20) / 40, 0, 1) * (1 - clamp((age - dur + 30) / 20, 0, 1));
      const fl = 1 + 0.06 * Math.sin(t * 9);
      return (
        <AbsoluteFill style={{background: '#0a0806'}}>
          <Push k={k} from={1.02} to={1.14}>
            {svg(
              <>
                <rect x={-200} y={640} width={2320} height={40} fill="#3a2414" stroke="#120a06" strokeWidth={5} />
                {[360, 620, 1300, 1560].map((x, i) => (
                  <g key={x} transform={`translate(${x},640)`} opacity={0.55}>
                    <path d="M-30,0 L30,0 L38,40 L-38,40 Z" fill="#5a3418" />
                    <circle cx={0} cy={-30} r={50} fill={P.amber} opacity={0.18} />
                    <path d="M0,-70 C12,-46 12,-20 0,-6 C-12,-20 -12,-46 0,-70 Z" fill={P.amber} />
                    <rect x={-50} y={44} width={100} height={36} fill="#f1e6cc" />
                    <text x={0} y={70} textAnchor="middle" fontFamily={FONT.brush} fontSize={22} fill="#3a1f0f">{['Jun', 'Feng', 'Qiao', 'Lan'][i]}</text>
                  </g>
                ))}
                <g transform="translate(960,640)">
                  <path d="M-46,0 L46,0 L58,60 L-58,60 Z" fill="#2a1a10" stroke="#000" strokeWidth={4} />
                  <circle cx={0} cy={-50} r={90} fill={P.amber} opacity={0.14} />
                  <g transform={`scale(1,${fl})`}>
                    <path d="M0,-130 C22,-90 22,-40 0,-10 C-22,-40 -22,-90 0,-130 Z" fill={P.amber} />
                    <path d="M0,-96 C10,-70 10,-44 0,-26 C-10,-44 -10,-70 0,-96 Z" fill="#1a0a0e" />
                  </g>
                  <rect x={-80} y={70} width={160} height={52} fill="#f1e6cc" stroke="#3a1f0f" strokeWidth={4} />
                </g>
                {pour > 0 && (
                  <g transform={`translate(${1180 - pour * 60},${380 - pour * 20}) rotate(${-30 * pour})`}>
                    <path d="M-70,-30 L60,-30 Q90,0 60,30 L-70,30 Z" fill="#c8a060" stroke="#2a1a12" strokeWidth={4} />
                    <path d="M60,0 L110,-6" stroke="#c8a060" strokeWidth={10} strokeLinecap="round" />
                    <path d={`M110,-4 Q${120 - pour * 30},${120} ${-220 + 0},${200}`} stroke="#e8c060" strokeWidth={4} fill="none" opacity={0.8 * pour} />
                  </g>
                )}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'alliance_law': {
      // the Martial Alliance's founding code: the first article, and above it one line scraped away
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a2418 0%, #070604 75%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={460} y={150} width={1000} height={770} fill="#ece2c8" stroke="#6a5030" strokeWidth={6} />
                <text x={960} y={235} textAnchor="middle" fontFamily={FONT.brush} fontSize={58} fill="#3a1f0f">THE MARTIAL ALLIANCE</text>
                <text x={960} y={285} textAnchor="middle" fontFamily={FONT.brush} fontSize={38} fill="#6a5030">Founding Code · Year One</text>
                <rect x={540} y={320} width={840} height={56} rx={8} fill="#cfc4a6" />
                <path d="M550,338 L1370,334 M556,358 L1364,362" stroke="#f6f0e0" strokeWidth={7} opacity={0.8} />
                <text x={540} y={450} fontFamily={FONT.brush} fontSize={46} fill="#3a1f0f" opacity={clamp((age - 14) / 10, 0, 1)}>ARTICLE ONE.</text>
                <text x={540} y={530} fontFamily={FONT.brush} fontSize={46} fill="#9a1e1a" opacity={clamp((age - 26) / 10, 0, 1)}>No Keeper of Lamps shall ever</text>
                <text x={540} y={600} fontFamily={FONT.brush} fontSize={46} fill="#9a1e1a" opacity={clamp((age - 34) / 10, 0, 1)}>cultivate the black flame.</text>
                <text x={540} y={700} fontFamily={FONT.brush} fontSize={34} fill="#6a5030" opacity={clamp((age - 46) / 10, 0, 1)}>(The reason is not to be recorded.)</text>
                <circle cx={1330} cy={830} r={50} fill="#b0281c" opacity={0.85} />
                <text x={1330} y={850} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={52} fill="#f8e8d0">盟</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gao_note': {
      // a wet slip of paper, the sea's handwriting
      return (
        <AbsoluteFill style={{background: '#04121a'}}>
          <Push k={k} from={1.03} to={1.12}>
            {svg(
              <>
                <rect x={600} y={260} width={720} height={460} fill="#cfdcdc" stroke="#2a4a52" strokeWidth={6} transform="rotate(-3 960 490)" />
                {Array.from({length: 7}, (_, i) => (
                  <circle key={i} cx={640 + rand(i * 7) * 640} cy={290 + rand(i * 3) * 400} r={14 + rand(i) * 22} fill="#9fc0c8" opacity={0.35} />
                ))}
                <text x={960} y={420} textAnchor="middle" fontFamily={FONT.brush} fontSize={58} fill="#0e3a4a" opacity={clamp((age - 8) / 10, 0, 1)}>Bright lamps go up.</text>
                <text x={960} y={510} textAnchor="middle" fontFamily={FONT.brush} fontSize={58} fill="#0e3a4a" opacity={clamp((age - 22) / 10, 0, 1)}>Dark ones fall.</text>
                <text x={960} y={620} textAnchor="middle" fontFamily={FONT.brush} fontSize={46} fill="#2a6a7a" opacity={clamp((age - 40) / 10, 0, 1)}>Choose. — G.</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'meridian_scan': {
      // the System's scan: Ren's meridian map beside a deleted record's; the two traces slide together and match
      const m = clamp((age - 30) / (dur * 0.5), 0, 1);
      const sil = 'M0,-330 C36,-330 50,-300 50,-270 C50,-236 30,-214 22,-206 L22,-190 C70,-182 104,-166 112,-120 L136,40 C138,58 116,62 110,44 L84,-90 L72,-90 L76,60 L92,290 C94,310 66,312 62,292 L20,90 L-20,90 L-62,292 C-66,312 -94,310 -92,290 L-76,60 L-72,-90 L-84,-90 L-110,44 C-116,62 -138,58 -136,40 L-112,-120 C-104,-166 -70,-182 -22,-190 L-22,-206 C-30,-214 -50,-236 -50,-270 C-50,-300 -36,-330 0,-330 Z';
      const body = (x: number, col: string, label: string, scraped: boolean) => (
        <g transform={`translate(${x},560) scale(0.95)`}>
          <path d={sil} fill={col} opacity={0.12} stroke={col} strokeWidth={4} />
          {/* the channels: governing vessel, two arm meridians, two leg meridians */}
          <path d="M0,-300 C14,-220 -14,-140 0,-60 C14,20 -12,60 0,90" stroke={col} strokeWidth={4} fill="none" strokeDasharray="12 7" strokeDashoffset={-t * 40} />
          <path d="M-8,-170 C-60,-150 -96,-90 -110,20 M8,-170 C60,-150 96,-90 110,20" stroke={col} strokeWidth={3} fill="none" strokeDasharray="10 8" strokeDashoffset={-t * 40} />
          <path d="M-10,80 C-30,160 -50,220 -72,284 M10,80 C30,160 50,220 72,284" stroke={col} strokeWidth={3} fill="none" strokeDasharray="10 8" strokeDashoffset={-t * 40} />
          {[[0, -270], [0, -170], [0, -60], [0, 40], [-104, 0], [104, 0], [-60, 230], [60, 230]].map(([px, py], i) => (
            <circle key={i} cx={px} cy={py} r={(i === 3 ? 20 : 11) + 3 * Math.sin(t * 4 + i)} fill={col} opacity={0.85} />
          ))}
          <rect x={-170} y={316} width={340} height={50} fill="#0c0709" stroke={col} strokeWidth={3} />
          <text x={0} y={352} textAnchor="middle" fontFamily={FONT.sub} fontWeight={700} fontSize={28} fill={col}>{label}</text>
          {scraped && <path d="M-160,334 L160,330 M-150,350 L150,354" stroke="#e9e2d4" strokeWidth={6} opacity={0.7} />}
        </g>
      );
      return (
        <AbsoluteFill style={{background: '#0a0507'}}>
          <Push k={k} from={1.0} to={1.06}>
            {svg(
              <>
                {Array.from({length: 18}, (_, i) => (
                  <line key={i} x1={0} y1={i * 64} x2={1920} y2={i * 64} stroke="#3a1a22" strokeWidth={1} />
                ))}
                {body(lerp(600, 940, m), '#ffb347', 'BAI REN', false)}
                <g opacity={0.85}>{body(lerp(1320, 980, m), '#ff2a4a', 'DELETED RECORD', true)}</g>
                <text x={960} y={190} textAnchor="middle" fontFamily={FONT.sub} fontWeight={700} fontSize={44} fill={m > 0.95 ? '#ff4a5e' : '#f2e6dc'}>
                  {m > 0.95 ? 'MATCH: 100%' : `MATCH: ${Math.floor(m * 97)}%`}
                </text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'black_wave': {
      // a map of the Murim: across the mountains, hidden lamps light black, one after another
      return (
        <AbsoluteFill style={{background: '#0c0a08'}}>
          <Push k={k} from={1.0} to={1.12}>
            {svg(
              <>
                <rect x={260} y={100} width={1400} height={880} fill="#d8ccb0" stroke="#4a3a24" strokeWidth={8} />
                {Array.from({length: 9}, (_, i) => (
                  <path key={i} d={`M${300 + i * 150},${820 - rand(i) * 120} l70,-${160 + rand(i * 3) * 160} l70,${160 + rand(i * 3) * 160} Z`} fill="#b8aa8a" stroke="#4a3a24" strokeWidth={4} />
                ))}
                <path d="M300,560 C600,520 800,700 1100,620 C1350,560 1500,640 1640,600" stroke="#6a8aa0" strokeWidth={10} fill="none" />
                <text x={960} y={215} textAnchor="middle" fontFamily={FONT.brush} fontSize={52} fill="#3a2a14">THE MURIM</text>
                {Array.from({length: 24}, (_, i) => {
                  const on = clamp((age - 10 - i * 4) / 6, 0, 1);
                  const x = 340 + rand(i * 13) * 1240;
                  const y = 260 + rand(i * 17) * 640;
                  return (
                    <g key={i} transform={`translate(${x},${y}) scale(${on})`}>
                      <circle r={26} fill="#ff2a4a" opacity={0.3} />
                      <circle r={10} fill="#0a0406" stroke="#ff2a4a" strokeWidth={3} />
                    </g>
                  );
                })}
                <g transform="translate(960,560)">
                  <circle r={34 + 6 * Math.sin(t * 4)} fill="none" stroke="#ffb347" strokeWidth={5} />
                  <text y={-50} textAnchor="middle" fontFamily={FONT.brush} fontSize={36} fill="#3a1f0f">Moonwell</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'hunt_edict': {
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a1a10 0%, #070402 75%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={500} y={110} width={920} height={740} fill="#f4ecd8" stroke="#8a1a14" strokeWidth={8} />
                <text x={960} y={220} textAnchor="middle" fontFamily={FONT.brush} fontSize={70} fill="#8a1a14">DEMON-HUNT EDICT</text>
                {['All who carry the black flame', 'are to be put down on sight.', 'Their halls burned. Their lamps', 'broken. Their names not recorded.'].map((l, i) => (
                  <text key={i} x={960} y={350 + i * 84} textAnchor="middle" fontFamily={FONT.brush} fontSize={46} fill="#2a1a10" opacity={clamp((age - 10 - i * 8) / 10, 0, 1)}>{l}</text>
                ))}
                <text x={960} y={750} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#6a4a30">— The Martial Alliance</text>
                <circle cx={1310} cy={770} r={54} fill="#b0281c" />
                <text x={1310} y={792} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={56} fill="#f8e8d0">盟</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'chalk_feather': {
      // on the sanctuary's hidden path, a small chalk feather at every turn: the Night Courier's delivery mark
      return (
        <AbsoluteFill style={{background: '#100a0c'}}>
          <Push k={k} from={1.04} to={1.16} ox={-30}>
            {svg(
              <>
                <rect x={-200} y={0} width={2320} height={1200} fill="#2a1e22" />
                {Array.from({length: 14}, (_, i) => (
                  <path key={i} d={`M${-100 + i * 160},${rand(i) * 300} l${80 + rand(i * 3) * 60},${600 + rand(i * 5) * 300}`} stroke="#1a1014" strokeWidth={8} />
                ))}
                {[[520, 520, 1], [1020, 420, 1.3], [1520, 600, 0.9]].map(([x, y, s], i) => (
                  <g key={i} transform={`translate(${x},${y}) scale(${s}) rotate(-20)`} opacity={clamp((age - 8 - i * 14) / 8, 0, 1)}>
                    <path d="M0,-90 C40,-60 50,10 0,90 C-50,10 -40,-60 0,-90 Z" fill="none" stroke="#f4f1ea" strokeWidth={6} />
                    <path d="M0,-80 L0,100" stroke="#f4f1ea" strokeWidth={5} />
                    {[-50, -20, 10, 40].map((yy) => (
                      <path key={yy} d={`M0,${yy} l26,-18 M0,${yy} l-26,-18`} stroke="#f4f1ea" strokeWidth={3} />
                    ))}
                  </g>
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'erasure_petition': {
      // the petition that had the Heavenly Demon scraped from Heaven's Ledger — nine founders' seals; the first is Moonwell's
      const seals = ['MOONWELL', 'IRON CRANE', 'NANGONG', 'AZURE TIDE', 'MOUNT HUA', 'WUDANG', 'SHAOLIN', 'EMEI', 'KUNLUN'];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #2a2210 0%, #060504 75%)'}}>
          <Push k={k} from={1.0} to={1.07}>
            {svg(
              <>
                <rect x={380} y={140} width={1160} height={800} fill="#efe4c6" stroke="#8a6a3a" strokeWidth={8} />
                <text x={960} y={215} textAnchor="middle" fontFamily={FONT.brush} fontSize={50} fill="#3a1f0f">PETITION TO THE LEDGER OF HEAVEN</text>
                <text x={960} y={275} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#3a1f0f">that the name of</text>
                <rect x={760} y={292} width={400} height={52} fill="#cfc4a6" />
                <path d="M770,308 L1150,304 M774,328 L1146,332" stroke="#f6f0e0" strokeWidth={8} />
                <text x={960} y={395} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#3a1f0f">be scraped from every record, forever.</text>
                {seals.map((n, i) => {
                  const x = 470 + (i % 3) * 360;
                  const y = 490 + Math.floor(i / 3) * 145;
                  const first = i === 0;
                  return (
                    <g key={n} transform={`translate(${x},${y})`} opacity={clamp((age - 20 - i * 5) / 8, 0, 1)}>
                      <circle cx={0} cy={0} r={first ? 46 : 38} fill="#b0281c" opacity={first ? 1 : 0.75} />
                      <text x={60} y={14} fontFamily={FONT.brush} fontSize={first ? 40 : 32} fill={first ? '#9a1e1a' : '#5a4020'} fontWeight={first ? 700 : 400}>{n}</text>
                      {first && <text x={60} y={54} fontFamily={FONT.brush} fontSize={28} fill="#9a1e1a">— the First Keeper</text>}
                    </g>
                  );
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'first_seal': {
      // the nameless lamp lifted off its stand: in a hollow cut under it, a red seal three hundred years old
      const lift = clamp((age - 10) / 40, 0, 1);
      const glow = clamp((age - 40) / 30, 0, 1);
      return (
        <AbsoluteFill style={{background: '#0a0806'}}>
          <Push k={k} from={1.02} to={1.14} oy={10}>
            {svg(
              <>
                <rect x={-200} y={620} width={2320} height={60} fill="#3a2414" stroke="#120a06" strokeWidth={5} />
                <path d="M760,620 L1160,620 L1140,700 L780,700 Z" fill="#1a0e08" stroke="#000" strokeWidth={4} />
                <ellipse cx={960} cy={640} rx={150} ry={22} fill="#05030a" />
                <g transform={`translate(960,${630 - glow * 30})`}>
                  <circle cx={0} cy={-40} r={150} fill="#ff3a3a" opacity={0.18 * glow} />
                  <rect x={-90} y={-110} width={180} height={100} rx={10} fill="#a8281c" stroke="#2a0a06" strokeWidth={5} />
                  <rect x={-60} y={-170} width={120} height={64} rx={8} fill="#c8402a" stroke="#2a0a06" strokeWidth={5} />
                  <text x={0} y={-44} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={58} fill="#f8e0c8">月井</text>
                </g>
                <text x={960} y={820} textAnchor="middle" fontFamily={FONT.brush} fontSize={46} fill="#e8c8a8" opacity={glow}>MOONWELL · THE FIRST KEEPER</text>
                <g transform={`translate(${960 + lift * 380},${520 - lift * 300}) rotate(${lift * 14})`}>
                  <circle cx={0} cy={-60} r={80} fill={P.amber} opacity={0.12} />
                  <path d="M-50,0 L50,0 L62,60 L-62,60 Z" fill="#2a1a10" stroke="#000" strokeWidth={4} />
                  <path d="M0,-130 C22,-90 22,-40 0,-10 C-22,-40 -22,-90 0,-130 Z" fill={P.amber} />
                  <path d="M0,-96 C10,-70 10,-44 0,-26 C-10,-44 -10,-70 0,-96 Z" fill="#1a0a0e" />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'fever_memory': {
      // a night Ren never remembered: a child with a fever; a woman's hands tip one black drop from the lowest shelf's lamp
      const tip = clamp((age - 30) / 50, 0, 1);
      const drop = clamp((age - 80) / 40, 0, 1);
      return (
        <AbsoluteFill style={{background: '#08060a'}}>
          <Push k={k} from={1.0} to={1.12} ox={-20}>
            {svg(
              <>
                <ellipse cx={960} cy={560} rx={760} ry={420} fill="#ff8a4a" opacity={0.07} />
                {/* the bed */}
                <rect x={420} y={600} width={1080} height={200} rx={20} fill="#4a3426" stroke="#000" strokeWidth={5} />
                <path d="M480,600 Q960,500 1440,600 L1440,700 L480,700 Z" fill="#c8b48a" stroke="#000" strokeWidth={4} />
                {/* the child */}
                <ellipse cx={640} cy={560} rx={90} ry={80} fill="#f0c8b0" stroke="#000" strokeWidth={4} />
                <path d="M560,520 Q640,440 720,520 L720,500 Q640,460 560,500 Z" fill="#151722" />
                <ellipse cx={610} cy={590} rx={20} ry={9} fill="#e85a4a" opacity={0.6} />
                <ellipse cx={680} cy={590} rx={20} ry={9} fill="#e85a4a" opacity={0.6} />
                <path d="M600,560 Q612,566 624,560 M656,560 Q668,566 680,560" stroke="#000" strokeWidth={4} fill="none" />
                <path d="M630,612 Q642,606 654,612" stroke="#7a2a2a" strokeWidth={4} fill="none" />
                {/* the lamp from the lowest shelf: black flame */}
                <g transform="translate(1260,520)">
                  <circle cx={0} cy={-40} r={70} fill="#ff2a4a" opacity={0.15} />
                  <path d="M-40,0 L40,0 L50,40 L-50,40 Z" fill="#2a1a10" stroke="#000" strokeWidth={4} />
                  <path d="M0,-100 C18,-66 18,-30 0,-8 C-18,-30 -18,-66 0,-100 Z" fill="#ff2a4a" />
                  <path d="M0,-74 C8,-54 8,-34 0,-20 C-8,-34 -8,-54 0,-74 Z" fill="#0a0406" />
                </g>
                {/* her hands: crimson sleeves, a small spoon */}
                <g transform={`translate(${1100 - tip * 360},${380 + tip * 70}) rotate(${-tip * 24})`}>
                  <path d="M120,-60 L300,-140 L330,-70 L150,10 Z" fill="#a3262e" stroke="#000" strokeWidth={5} />
                  <ellipse cx={110} cy={-20} rx={40} ry={30} fill="#f6dccb" stroke="#000" strokeWidth={4} />
                  <path d="M80,-20 L0,0" stroke="#c8a060" strokeWidth={9} strokeLinecap="round" />
                  <ellipse cx={-10} cy={2} rx={20} ry={10} fill="#c8a060" stroke="#000" strokeWidth={3} />
                  <ellipse cx={-10} cy={0} rx={9} ry={5} fill="#0a0406" />
                </g>
                {drop > 0 && drop < 1 && <ellipse cx={730} cy={500 + drop * 100} rx={7} ry={11} fill="#0a0406" stroke="#ff2a4a" strokeWidth={2} />}
                {drop >= 1 && <circle cx={642} cy={612} r={30} fill="#ff2a4a" opacity={0.25 + 0.1 * Math.sin(t * 4)} />}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'nine_beads': {
      // the Abbot's prayer beads, always damp: he counts nine, and starts again. He never reaches ten.
      const n = Math.floor(age / 12) % 9;
      const drip = (age % 60) / 60;
      return (
        <AbsoluteFill style={{background: '#120c08'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={-200} y={780} width={2320} height={400} fill="#2a1e16" />
                <path d="M200,200 C500,320 700,420 860,520 L1300,520 C1200,360 1000,240 900,180 Z" fill="#c8782a" stroke={P.line} strokeWidth={6} />
                {Array.from({length: 18}, (_, i) => {
                  const a = Math.PI * (0.05 + (i / 17) * 0.9);
                  const x = 1080 + Math.cos(a) * 300;
                  const y = 480 + Math.sin(a) * 240;
                  const hot = i === n;
                  return <circle key={i} cx={x} cy={y} r={hot ? 34 : 28} fill={hot ? '#5a3a24' : '#3a2418'} stroke={hot ? '#9ff0ff' : '#000'} strokeWidth={hot ? 5 : 3} />;
                })}
                <text x={1080} y={360} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={80} fill="#e8d0b0" opacity={0.85}>{n + 1}</text>
                <ellipse cx={1080} cy={740 + drip * 60} rx={9} ry={15} fill="#9ff0ff" opacity={1 - drip} />
                <ellipse cx={1080} cy={810} rx={40 + drip * 90} ry={8 + drip * 10} fill="none" stroke="#9ff0ff" strokeWidth={3} opacity={1 - drip} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'vote_tally':
    case 'vote_final': {
      // the Conclave's tally board; first vote ties four-four, Shaolin breaks it; then the vote that was bought is struck
      const fin = what === 'vote_final';
      const rows: [string, string][] = [['MOONWELL', 'P'], ['IRON CRANE', 'P'], ['AZURE TIDE', 'P'], ['MOUNT HUA', 'P'], ['NANGONG', 'W'], ['WUDANG', 'W'], ['EMEI', 'W'], ['KUNLUN', 'W'], ['SHAOLIN', fin ? 'P' : 'W']];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a2018 0%, #070504 75%)'}}>
          <Push k={k} from={1.02} to={1.08}>
            {svg(
              <>
                <rect x={400} y={200} width={1120} height={690} fill="#ece2c8" stroke="#6a5030" strokeWidth={7} />
                <text x={960} y={262} textAnchor="middle" fontFamily={FONT.brush} fontSize={42} fill="#3a1f0f">THE CONCLAVE OF NINE · {fin ? 'THE VOTE AMENDED' : 'THE VOTE'}</text>
                {rows.map(([n, v], i) => {
                  const y = 330 + i * 56;
                  const show = clamp((age - 10 - i * 7) / 6, 0, 1);
                  const last = i === 8;
                  return (
                    <g key={n} opacity={show}>
                      <text x={560} y={y} fontFamily={FONT.brush} fontSize={40} fill="#3a1f0f">{n}</text>
                      <text x={1340} y={y} textAnchor="end" fontFamily={FONT.brush} fontSize={40} fill={v === 'P' ? '#2a6a3a' : '#9a1e1a'}>{v === 'P' ? 'PEACE' : 'WAR'}</text>
                      {last && fin && <text x={1150} y={y} textAnchor="end" fontFamily={FONT.brush} fontSize={36} fill="#9a1e1a" textDecoration="line-through">WAR</text>}
                    </g>
                  );
                })}
                <text x={960} y={856} textAnchor="middle" fontFamily={FONT.brush} fontSize={38} fill={fin ? '#2a6a3a' : '#9a1e1a'} opacity={clamp((age - 80) / 10, 0, 1)}>
                  {fin ? 'PEACE 5 · WAR 4 · EDICT SUSPENDED' : 'WAR 5 · PEACE 4'}
                </text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gold_witness': {
      // Heaven's Ledger, black paper: under BAI REN, one new line in gold ink — "Witnessed (9)"
      const w = clamp((age - 30) / 50, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #1a1a26 0%, #030306 75%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={420} y={170} width={1080} height={740} fill="#14141c" stroke="#e8c060" strokeWidth={5} />
                {Array.from({length: 9}, (_, i) => (
                  <line key={i} x1={470} y1={260 + i * 72} x2={1450} y2={260 + i * 72} stroke="#2a2a38" strokeWidth={2} />
                ))}
                <text x={480} y={330} fontFamily={FONT.brush} fontSize={48} fill="#8a8aa0">…</text>
                <text x={480} y={470} fontFamily={FONT.brush} fontSize={62} fill="#e8dcc0">BAI REN</text>
                <text x={900} y={470} fontFamily={FONT.brush} fontSize={44} fill="#ff4a5e">lamp: cannot be seen</text>
                <text x={560} y={590} fontFamily={FONT.brush} fontSize={56} fill="#e8c060" opacity={w}>Witnessed. Nine sects. Mount Hua.</text>
                <path d={`M560,610 L${560 + w * 760},610`} stroke="#e8c060" strokeWidth={3} />
                <circle cx={560 + w * 760} cy={600} r={10} fill="#ffe8a0" opacity={w > 0 && w < 1 ? 1 : 0} />
                <text x={480} y={760} fontFamily={FONT.brush} fontSize={40} fill="#6a6a80">…</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'audit_notice': {
      // Heaven's notice, gold ink on black paper
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #1a1a26 0%, #030306 75%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={500} y={190} width={920} height={710} fill="#14141c" stroke="#e8c060" strokeWidth={6} />
                <text x={960} y={275} textAnchor="middle" fontFamily={FONT.brush} fontSize={60} fill="#e8c060">HEAVEN'S AUDIT</text>
                {['A lamp Heaven cannot see', 'has been witnessed by nine sects.', 'Entry under review: BAI REN.', 'Recommended correction:'].map((l, i) => (
                  <text key={i} x={960} y={375 + i * 70} textAnchor="middle" fontFamily={FONT.brush} fontSize={44} fill="#e8dcc0" opacity={clamp((age - 10 - i * 8) / 10, 0, 1)}>{l}</text>
                ))}
                <text x={960} y={720} textAnchor="middle" fontFamily={FONT.brush} fontSize={72} fill="#ff4a5e" opacity={clamp((age - 50) / 10, 0, 1)}>SCRAPE</text>
                <text x={960} y={820} textAnchor="middle" fontFamily={FONT.brush} fontSize={38} fill="#e8c060" opacity={clamp((age - 62) / 10, 0, 1)}>In thirty days. — The Registrar</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'ledger_entry': {
      // Heaven's Ledger, a page of names; BAI REN glows; the gold brush comes down and draws the first stroke through it
      const down = clamp((age - 20) / 90, 0, 1);
      const cut = clamp((age - 110) / 60, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #3a2e1a 0%, #0a0806 78%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={440} y={210} width={1040} height={660} fill="#f6eedc" stroke="#7a5a2a" strokeWidth={6} />
                {['QIAO BAI', 'BAI LING', 'BAI REN', 'BAI SHU', 'BAI YUN'].map((n, i) => (
                  <g key={n}>
                    <text x={520} y={310 + i * 120} fontFamily={FONT.brush} fontSize={i === 2 ? 72 : 52} fill={i === 2 ? '#3a1a08' : '#8a7a5a'}>{n}</text>
                    <line x1={520} y1={330 + i * 120} x2={1400} y2={330 + i * 120} stroke="#d8c8a0" strokeWidth={2} />
                  </g>
                ))}
                <rect x={500} y={490} width={900} height={70} fill="#ffe08a" opacity={0.25 + 0.15 * Math.sin(t * 3)} />
                <text x={1380} y={540} textAnchor="end" fontFamily={FONT.brush} fontSize={40} fill="#c2311f">under review</text>
                <path d={`M510,520 L${510 + cut * 420},516`} stroke="#e8c060" strokeWidth={14} strokeLinecap="round" opacity={cut > 0 ? 1 : 0} />
                <g transform={`translate(${520 + cut * 420},${lerp(-120, 500, EASE(down))}) rotate(-28)`}>
                  <rect x={-14} y={-330} width={28} height={300} fill="#e8c060" stroke="#2a1a08" strokeWidth={4} />
                  <path d="M-20,-30 L20,-30 L8,50 L0,74 L-8,50 Z" fill="#14141c" stroke="#2a1a08" strokeWidth={4} />
                  <circle cx={0} cy={80} r={10} fill="#ffe8a0" opacity={cut > 0 ? 0.9 : 0.4} />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'green_ink': {
      // a witness line in Heaven's gold ink — and as it dries it turns the green of the sea, and one drop runs like seawater
      const dry = clamp((age - 40) / 90, 0, 1);
      const r = Math.round(lerp(232, 63, dry));
      const g = Math.round(lerp(192, 200, dry));
      const b = Math.round(lerp(96, 176, dry));
      const run = clamp((age - 130) / 80, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a2418 0%, #050403 78%)'}}>
          <Push k={k} from={1.04} to={1.16}>
            {svg(
              <>
                <rect x={400} y={260} width={1120} height={560} fill="#f2e8d2" stroke="#7a5a2a" strokeWidth={6} />
                <text x={460} y={380} fontFamily={FONT.brush} fontSize={44} fill="#8a7a5a">Witness, under her own name:</text>
                <text x={460} y={520} fontFamily={FONT.brush} fontSize={92} fill={`rgb(${r},${g},${b})`}>Mei Ruyi</text>
                <path d={`M470,545 L1100,545`} stroke={`rgb(${r},${g},${b})`} strokeWidth={6} />
                <ellipse cx={1090} cy={560 + run * 200} rx={10} ry={14 + run * 6} fill={`rgb(${r},${g},${b})`} opacity={run > 0 ? 1 : 0} />
                <path d={`M1090,548 L1090,${560 + run * 200}`} stroke={`rgb(${r},${g},${b})`} strokeWidth={5} opacity={run > 0 ? 0.8 : 0} />
                <text x={1460} y={760} textAnchor="end" fontFamily={FONT.brush} fontSize={40} fill="#3fb8a8" opacity={clamp((age - 160) / 20, 0, 1)}>it smells of salt</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'fading_roster': {
      // Moonwell's roster on the gate: names in ink, and the last one going pale, stroke by stroke
      const fade = clamp((age - 30) / 120, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #3a2a1a 0%, #0a0604 78%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={560} y={210} width={800} height={660} fill="#6a4426" stroke="#2a1608" strokeWidth={8} />
                <rect x={600} y={250} width={720} height={580} fill="#efe2c4" />
                <text x={960} y={330} textAnchor="middle" fontFamily={FONT.brush} fontSize={58} fill="#7a1a1a">MOONWELL</text>
                {['Hu Lan — Elder', 'Lu Jun — disciple', 'Feng Tai — guest', 'Bai Ren — Keeper'].map((n, i) => (
                  <text key={n} x={660} y={440 + i * 100} fontFamily={FONT.brush} fontSize={52} fill="#2a1a10" opacity={i === 3 ? 1 - fade * 0.85 : 1}>
                    {i === 3 ? n.slice(0, Math.max(0, Math.ceil(n.length * (1 - fade * 0.7)))) : n}
                  </text>
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'emei_record': {
      // Emei's register: YE QING, heir — DECEASED forty years. The word is struck out; gold writes: alive. witness.
      const strike = clamp((age - 50) / 40, 0, 1);
      const gold = clamp((age - 100) / 50, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a1e2e 0%, #060408 78%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={460} y={220} width={1000} height={640} fill="#f0e6e8" stroke="#6a4a6a" strokeWidth={6} />
                <text x={960} y={310} textAnchor="middle" fontFamily={FONT.brush} fontSize={54} fill="#6a3a7a">EMEI · REGISTER OF HEIRS</text>
                <text x={540} y={440} fontFamily={FONT.brush} fontSize={72} fill="#2a1a2a">YE QING</text>
                <text x={540} y={530} fontFamily={FONT.brush} fontSize={44} fill="#5a4a5a">heir — forty years ago</text>
                <text x={1000} y={440} fontFamily={FONT.brush} fontSize={58} fill="#8a1a2a">DECEASED</text>
                <path d={`M990,425 L${990 + strike * 290},420`} stroke="#14090c" strokeWidth={10} strokeLinecap="round" />
                <text x={540} y={700} fontFamily={FONT.brush} fontSize={64} fill="#c8a040" opacity={gold}>alive · witness for the Keeper</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'witness_burn': {
      // the witness list, six signatures — black flame eats it from the corners
      const burn = clamp((age - dur * 0.42) / (dur * 0.5), 0, 1);
      const names = ['Mei Ruyi', 'Hei Lang', 'Ye Qing', 'Qiao Bai', 'Feng Tai', 'Kong Jian'];
      return (
        <AbsoluteFill style={{background: '#050304'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <defs>
                  <clipPath id="wbClip">
                    <circle cx={960} cy={540} r={lerp(700, 0, burn)} />
                  </clipPath>
                </defs>
                <circle cx={960} cy={540} r={lerp(700, 0, burn) + 30} fill="#ff2a4a" opacity={burn > 0 && burn < 1 ? 0.35 : 0} />
                <g clipPath="url(#wbClip)">
                  <rect x={560} y={220} width={800} height={640} fill="#f2e8d2" />
                  <text x={960} y={300} textAnchor="middle" fontFamily={FONT.brush} fontSize={50} fill="#5a3a1a">WITNESSES FOR BAI REN</text>
                  {names.map((n, i) => (
                    <text key={n} x={640} y={390 + i * 78} fontFamily={FONT.brush} fontSize={50} fill="#3fb8a8">{i + 1}. {n}</text>
                  ))}
                </g>
                <circle cx={960} cy={540} r={lerp(700, 0, burn)} fill="none" stroke="#14090c" strokeWidth={18} opacity={burn > 0 && burn < 1 ? 1 : 0} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'margin_name': {
      // the Ledger's margin: a black brush writes, top to bottom — his own name, then ten small ones
      const w = clamp((age - 20) / (dur - 60), 0, 1);
      const lines = ['BAI REN · kept by his own hand', 'Mei Ruyi', 'Hei Lang', 'Ye Qing', 'Qiao Bai', 'Feng Tai', 'Kong Jian', 'the Patriarch', 'Lu Jun', 'Song Lian', 'Yin Yu'];
      const shown = w * lines.length;
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #3a2e1a 0%, #0a0806 78%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <rect x={420} y={200} width={1080} height={680} fill="#f6eedc" stroke="#7a5a2a" strokeWidth={6} />
                <line x1={760} y1={200} x2={760} y2={880} stroke="#c2311f" strokeWidth={3} />
                {Array.from({length: 8}, (_, i) => (
                  <path key={i} d={`M800,${260 + i * 80} L${1440 - (i % 3) * 60},${260 + i * 80}`} stroke="#bcae90" strokeWidth={3} strokeDasharray="12 6" />
                ))}
                {lines.map((l, i) => (
                  <text key={l} x={450} y={i === 0 ? 270 : 300 + i * 54} fontFamily={FONT.brush} fontSize={i === 0 ? 30 : 34} fill={i === 0 ? '#14090c' : '#3a1418'} opacity={clamp(shown - i, 0, 1)}>
                    {l}
                  </text>
                ))}
                <circle cx={600} cy={Math.min(860, 270 + Math.min(shown, lines.length - 0.01) * 54)} r={14} fill="#ff2a4a" opacity={w < 1 ? 0.8 : 0} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'lan_arrears': {
      // the Ledger: HU LAN — paid nineteen years to an unregistered lamp — ARREARS — COLLECTION BEGUN; her name thinning
      const fade = clamp((age - 120) / 120, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #1a1a26 0%, #030306 75%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                <rect x={460} y={210} width={1000} height={680} fill="#14141c" stroke="#e8c060" strokeWidth={6} />
                <text x={960} y={330} textAnchor="middle" fontFamily={FONT.brush} fontSize={88} fill="#e8dcc0" opacity={1 - fade * 0.7}>HU LAN</text>
                {['Paid: nineteen years', 'to: a lamp Heaven cannot see'].map((l, i) => (
                  <text key={l} x={960} y={450 + i * 70} textAnchor="middle" fontFamily={FONT.brush} fontSize={46} fill="#c8bca0" opacity={clamp((age - 20 - i * 15) / 15, 0, 1)}>{l}</text>
                ))}
                <text x={960} y={680} textAnchor="middle" fontFamily={FONT.brush} fontSize={76} fill="#ff4a5e" opacity={clamp((age - 70) / 15, 0, 1)}>ARREARS</text>
                <text x={960} y={800} textAnchor="middle" fontFamily={FONT.brush} fontSize={44} fill="#e8c060" opacity={clamp((age - 95) / 15, 0, 1)}>Collection: begun</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'forgotten_lamp': {
      // a new lamp on the lowest shelf, beside the nameless one; its tag is blank; a Keeper's taper lights it
      const lit = clamp((age - 60) / 30, 0, 1);
      const fl = 1 + 0.06 * Math.sin(t * 9);
      return (
        <AbsoluteFill style={{background: '#0a0806'}}>
          <Push k={k} from={1.02} to={1.14}>
            {svg(
              <>
                <rect x={-200} y={640} width={2320} height={40} fill="#3a2414" stroke="#120a06" strokeWidth={5} />
                <g transform="translate(700,640)" opacity={0.7}>
                  <path d="M-46,0 L46,0 L58,60 L-58,60 Z" fill="#2a1a10" />
                  <path d="M0,-60 C10,-40 10,-20 0,-8 C-10,-20 -10,-40 0,-60 Z" fill={P.amber} />
                  <path d="M0,-44 C5,-32 5,-22 0,-14 C-5,-22 -5,-32 0,-44 Z" fill="#1a0a0e" />
                  <rect x={-70} y={70} width={140} height={44} fill="#f1e6cc" />
                </g>
                <g transform="translate(1160,640)">
                  <path d="M-46,0 L46,0 L58,60 L-58,60 Z" fill="#5a3418" stroke="#000" strokeWidth={4} />
                  <circle cx={0} cy={-50} r={90} fill={P.amber} opacity={0.16 * lit} />
                  <g transform={`scale(${lit},${lit * fl})`}>
                    <path d="M0,-120 C20,-84 20,-36 0,-8 C-20,-36 -20,-84 0,-120 Z" fill={P.amber} />
                  </g>
                  <rect x={-80} y={70} width={160} height={52} fill="#f1e6cc" stroke="#3a1f0f" strokeWidth={4} />
                </g>
                <g transform={`translate(${1260 - lit * 40},${520 - lit * 30}) rotate(-40)`} opacity={1 - clamp((age - 120) / 30, 0, 1)}>
                  <rect x={-6} y={-200} width={12} height={200} fill="#e8d8b0" stroke="#3a2414" strokeWidth={3} />
                  <path d="M0,-226 C8,-212 8,-202 0,-196 C-8,-202 -8,-212 0,-226 Z" fill={P.amber} />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'gold_stair': {
      // dusk over Moonwell: the clouds open and a stair of gold light comes down into the yard
      const d = clamp((age - 20) / 120, 0, 1);
      return (
        <AbsoluteFill style={{background: 'linear-gradient(#1c2a5a 0%, #a86a6a 60%, #f4c890 100%)'}}>
          <Push k={k} from={1.02} to={1.1}>
            {svg(
              <>
                <ellipse cx={960} cy={180} rx={420} ry={110} fill="#fff4c8" opacity={0.5 * d} />
                {Array.from({length: 14}, (_, i) => {
                  const u = i / 14;
                  const show = clamp(d * 14 - i, 0, 1);
                  return (
                    <g key={i} opacity={show}>
                      <rect x={960 - 110 - u * 260} y={200 + u * 560} width={220 + u * 520} height={24 + u * 18} fill="#ffe8a0" stroke="#c8a040" strokeWidth={2} />
                    </g>
                  );
                })}
                <path d="M-100,820 Q300,760 640,800 L700,880 L-100,880 Z" fill="#2a2030" />
                <path d="M1280,800 Q1600,760 2020,820 L2020,880 L1220,880 Z" fill="#2a2030" />
                {[300, 520, 1400, 1640].map((x) => (
                  <path key={x} d={`M${x - 60},820 L${x},740 L${x + 60},820 Z`} fill="#3a2a3a" />
                ))}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    // ═══ ep14 — The Debt ═══
    case 'lan_tag': {
      // her lamp on the shelf, lower than anyone's; the name tag HU LAN losing its strokes one letter at a time
      const fade = clamp((age - 50) / 160, 0, 1);
      const fl = 1 + 0.07 * Math.sin(t * 8);
      const letters = 'HU LAN'.split('');
      return (
        <AbsoluteFill style={{background: '#0a0806'}}>
          <Push k={k} from={1.03} to={1.15}>
            {svg(
              <>
                <rect x={-200} y={620} width={2320} height={40} fill="#3a2414" stroke="#120a06" strokeWidth={5} />
                <g transform="translate(960,620)">
                  <path d="M-60,0 L60,0 L74,80 L-74,80 Z" fill="#5a3418" stroke="#000" strokeWidth={4} />
                  <circle cx={0} cy={-40} r={80} fill="#ff6a5a" opacity={0.12} />
                  <g transform={`scale(0.7,${0.55 * fl})`}>
                    <path d="M0,-120 C20,-84 20,-36 0,-8 C-20,-36 -20,-84 0,-120 Z" fill="#ff8a5a" />
                  </g>
                  <rect x={-190} y={100} width={380} height={96} fill="#f1e6cc" stroke="#3a1f0f" strokeWidth={4} />
                  {letters.map((ch, i) => (
                    <text key={i} x={-140 + i * 58} y={172} textAnchor="middle" fontFamily={FONT.brush} fontSize={70} fill="#2a160a"
                      opacity={1 - clamp(fade * 6 - (letters.length - 1 - i), 0, 1) * 0.92}>{ch}</text>
                  ))}
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'collection_notice': {
      // Heaven's notice, nailed to Moonwell's gate with an iron nail
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #3a2a1a 0%, #0a0604 80%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                {Array.from({length: 9}, (_, i) => (
                  <rect key={i} x={260 + i * 160} y={60} width={150} height={960} fill={i % 2 ? '#5a3418' : '#4a2a12'} stroke="#1a0c04" strokeWidth={4} />
                ))}
                <rect x={560} y={170} width={800} height={740} fill="#efe6d0" stroke="#5a5e66" strokeWidth={8} />
                <circle cx={960} cy={200} r={16} fill="#4a4c54" stroke="#000" strokeWidth={3} />
                <text x={960} y={290} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={46} fill="#3a3c44" letterSpacing={4}>NOTICE OF COLLECTION</text>
                {[['Debtor:', 'HU LAN'], ['Owed:', 'nineteen years'], ['Collection:', 'the tenth day, at midnight']].map(([a, b], i) => (
                  <g key={a} opacity={clamp((age - 30 - i * 30) / 20, 0, 1)}>
                    <text x={640} y={420 + i * 110} fontFamily={FONT.brush} fontSize={44} fill="#6a6a74">{a}</text>
                    <text x={900} y={420 + i * 110} fontFamily={FONT.brush} fontSize={i === 0 ? 64 : 46} fill={i === 0 ? '#8a1e1e' : '#2a2a32'}>{b}</text>
                  </g>
                ))}
                <g transform="translate(1210,800)" opacity={clamp((age - 130) / 15, 0, 1)}>
                  <rect x={-90} y={-60} width={180} height={120} fill="none" stroke="#5a5e66" strokeWidth={8} transform="rotate(-8)" />
                  <text x={0} y={14} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={30} fill="#5a5e66" transform="rotate(-8)">COLLECTOR</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'black_interest': {
      // the account nobody showed him: every black flame he ever burned, charged to her lamp
      const rows: [string, string][] = [['Night of the Ascension', '2 years'], ['The Conclave', '3 years'], ['The Court of the Ledger', '4 years'], ['The fever, age nine', '10 years']];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #1e1418 0%, #040203 78%)'}}>
          <Push k={k} from={1.03} to={1.13}>
            {svg(
              <>
                <rect x={380} y={130} width={1160} height={680} fill="#efe4cc" stroke="#3a1f0f" strokeWidth={6} />
                <text x={960} y={210} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={40} fill="#3a1f0f" letterSpacing={3}>ACCOUNT OF HU LAN · BLACK FLAME</text>
                {rows.map(([a, b], i) => (
                  <g key={a} opacity={clamp((age - 20 - i * 28) / 16, 0, 1)}>
                    <text x={460} y={300 + i * 96} fontFamily={FONT.brush} fontSize={46} fill="#2a160a">{a}</text>
                    <text x={1460} y={300 + i * 96} textAnchor="end" fontFamily={FONT.brush} fontSize={50} fill="#c8102e">− {b}</text>
                    <path d={`M460,${320 + i * 96} L1460,${320 + i * 96}`} stroke="#b8a888" strokeWidth={2} strokeDasharray="8 8" />
                  </g>
                ))}
                <text x={1460} y={750} textAnchor="end" fontFamily={FONT.brush} fontSize={64} fill="#c8102e" opacity={clamp((age - 150) / 15, 0, 1)}>total: nineteen years</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'crane_ring': {
      // the Patriarch's hand on his sword-hilt: a new gold ring set with an abacus bead, gold dust in the creases of his sleeve
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 45% 50%, #2a2a3a 0%, #06060a 80%)'}}>
          <Push k={k} from={1.05} to={1.18} ox={-20}>
            {svg(
              <>
                <path d="M-100,380 C300,340 600,380 820,460 L820,760 C600,800 300,820 -100,780 Z" fill="#f4f0e6" stroke="#000" strokeWidth={6} />
                <path d="M-100,560 C300,540 600,560 820,600" stroke="#d4c8b0" strokeWidth={5} fill="none" />
                {Array.from({length: 60}, (_, i) => (
                  <circle key={i} cx={100 + rand(i * 3) * 700} cy={420 + rand(i * 7) * 320} r={2 + rand(i) * 3} fill="#ffd860" opacity={0.5 + 0.4 * Math.sin(t * 3 + i)} />
                ))}
                <path d="M820,470 C900,440 1060,450 1160,500 C1240,540 1250,640 1180,690 C1080,760 900,760 820,740 Z" fill="#e8c8a8" stroke="#000" strokeWidth={6} />
                {[0, 1, 2].map((f) => (
                  <path key={f} d={`M${1000 + f * 50},${500 + f * 8} C${1060 + f * 40},${560} ${1060 + f * 40},${640} ${1010 + f * 40},${700}`} stroke="#b8987a" strokeWidth={4} fill="none" />
                ))}
                <g transform="translate(1060,640)">
                  <circle r={110} fill="#ffd860" opacity={0.18 + 0.08 * Math.sin(t * 4)} />
                  <ellipse rx={70} ry={28} fill="none" stroke="#e8c060" strokeWidth={18} />
                  <ellipse cx={0} cy={-24} rx={36} ry={22} fill="#c8932c" stroke="#000" strokeWidth={4} />
                  <path d="M-30,-24 L30,-24" stroke="#8a5a14" strokeWidth={4} />
                </g>
                <rect x={1180} y={560} width={700} height={44} fill="#5a5e66" stroke="#000" strokeWidth={5} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'auction_catalogue': {
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #3a2410 0%, #0a0604 80%)'}}>
          <Push k={k} from={1.03} to={1.12}>
            {svg(
              <>
                <rect x={460} y={140} width={1000} height={800} fill="#f4e6c4" stroke="#8a5a24" strokeWidth={8} />
                <text x={960} y={230} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={38} fill="#8a5a24" letterSpacing={6}>THE GOLDEN LEDGER</text>
                <text x={960} y={280} textAnchor="middle" fontFamily={FONT.brush} fontSize={34} fill="#8a7a5a">Debts Heaven could not collect · the ninth day</text>
                <text x={960} y={410} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={92} fill="#8a1e1e">LOT IX</text>
                {['One debt: nineteen years', 'Debtor: Hu Lan (slightly forgotten)', 'Reserve: nine years of oil'].map((l, i) => (
                  <text key={l} x={960} y={540 + i * 90} textAnchor="middle" fontFamily={FONT.brush} fontSize={50} fill="#2a160a" opacity={clamp((age - 25 - i * 25) / 15, 0, 1)}>{l}</text>
                ))}
                <text x={960} y={880} textAnchor="middle" fontFamily={FONT.brush} fontSize={34} fill="#3fb8a8" opacity={clamp((age - 120) / 20, 0, 1)}>payment in salt accepted</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'sale_record': {
      // the bank's own book: lot nine already sold, three days before it was listed; buyer's seal green; seller's seal torn off
      const glow = 0.6 + 0.4 * Math.sin(t * 3);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #10221e 0%, #020504 80%)'}}>
          <Push k={k} from={1.03} to={1.15}>
            {svg(
              <>
                <rect x={400} y={160} width={1120} height={760} fill="#efe4cc" stroke="#3a2a10" strokeWidth={6} />
                <text x={960} y={250} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={36} fill="#3a2a10" letterSpacing={4}>PRIVATE SALES · NOT FOR THE FLOOR</text>
                <text x={470} y={370} fontFamily={FONT.brush} fontSize={56} fill="#8a1e1e">Lot IX — SOLD</text>
                <text x={470} y={460} fontFamily={FONT.brush} fontSize={44} fill="#2a160a" opacity={clamp((age - 30) / 15, 0, 1)}>three days before the collection began</text>
                <text x={470} y={580} fontFamily={FONT.brush} fontSize={44} fill="#2a160a" opacity={clamp((age - 60) / 15, 0, 1)}>Buyer: below the waterline</text>
                <circle cx={1360} cy={570} r={54} fill="#3fb8a8" opacity={clamp((age - 60) / 15, 0, 1) * glow} stroke="#1e6a60" strokeWidth={5} />
                <text x={470} y={700} fontFamily={FONT.brush} fontSize={44} fill="#2a160a" opacity={clamp((age - 95) / 15, 0, 1)}>Seller:</text>
                <path d="M640,640 L760,700 L700,720 L820,760 L760,800 L900,820 L640,820 Z" fill="#050403" opacity={clamp((age - 95) / 15, 0, 1)} />
                <text x={1460} y={870} textAnchor="end" fontFamily={FONT.brush} fontSize={36} fill="#3fb8a8" opacity={clamp((age - 140) / 20, 0, 1)}>all payments to the holder</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'feng_pledge': {
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a2418 0%, #050403 78%)'}}>
          <Push k={k} from={1.03} to={1.14}>
            {svg(
              <>
                <rect x={440} y={150} width={1040} height={780} fill="#efe4cc" stroke="#3a2a10" strokeWidth={6} />
                <text x={960} y={250} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={48} fill="#3a2a10" letterSpacing={6}>PLEDGE</text>
                {['Feng Tai, heir of Iron Crane,', 'aged one year,', 'as collateral for the war debts', 'of the Iron Crane Clan.'].map((l, i) => (
                  <text key={l} x={960} y={360 + i * 76} textAnchor="middle" fontFamily={FONT.brush} fontSize={50} fill="#2a160a" opacity={clamp((age - 15 - i * 18) / 14, 0, 1)}>{l}</text>
                ))}
                <g transform="translate(700,780)">
                  <rect x={-80} y={-60} width={160} height={120} fill="#c83a2a" opacity={0.85} transform="rotate(-6)" />
                  <text x={0} y={14} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={30} fill="#fff0e0" transform="rotate(-6)">IRON CRANE</text>
                </g>
                <g transform="translate(1220,790)" opacity={clamp((age - 110) / 15, 0, 1)}>
                  <circle r={70} fill="#3fb8a8" opacity={0.85} />
                  <text x={0} y={-6} textAnchor="middle" fontFamily={FONT.brush} fontSize={28} fill="#062a26">sold to</text>
                  <text x={0} y={30} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={28} fill="#062a26">THE TIDE</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'receipt': {
      // the soaked note; amber writing crosses it stroke by stroke — RECEIVED, WITH THANKS — and the green seal lets go
      const w = clamp((age - 30) / 150, 0, 1);
      const txt = 'Received, with thanks.';
      const n = Math.floor(w * txt.length);
      const sealGo = clamp((age - 190) / 40, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, #1a140e 0%, #020101 80%)'}}>
          <Push k={k} from={1.03} to={1.16}>
            {svg(
              <>
                <rect x={420} y={180} width={1080} height={720} fill="#d8ccb0" stroke="#3a2a10" strokeWidth={6} />
                <text x={960} y={280} textAnchor="middle" fontFamily={FONT.brush} fontSize={58} fill="#4a3a2a">HU LAN owes nineteen years</text>
                <path d="M520,310 L1400,310" stroke="#8a7a5a" strokeWidth={3} />
                <circle cx={600} cy={800} r={56} fill="#c83a2a" opacity={0.8} />
                <circle cx={1320} cy={800} r={56} fill="#3fb8a8" opacity={0.85 * (1 - sealGo)} />
                {sealGo > 0 && <circle cx={1320} cy={800 + sealGo * 160} r={18 * (1 - sealGo) + 4} fill="#3fb8a8" opacity={1 - sealGo} />}
                <circle cx={960} cy={520} r={300} fill={P.amber} opacity={0.08 * w} />
                <text x={960} y={520} textAnchor="middle" fontFamily={FONT.brush} fontSize={92} fill="#ff9a2a" style={{filter: 'drop-shadow(0 0 12px #ffb347)'}}>{txt.slice(0, n)}</text>
                <text x={960} y={660} textAnchor="middle" fontFamily={FONT.brush} fontSize={72} fill="#ff9a2a" opacity={clamp((age - 180) / 20, 0, 1)} style={{filter: 'drop-shadow(0 0 10px #ffb347)'}}>— Bai Ren</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'dark_lamp': {
      // the nameless lamp: the ember a rice-grain of red, dimmer, gone; one thread of smoke
      const out = clamp((age - 70) / 90, 0, 1);
      return (
        <AbsoluteFill style={{background: '#070505'}}>
          <Push k={k} from={1.05} to={1.2}>
            {svg(
              <>
                <rect x={-200} y={640} width={2320} height={40} fill="#3a2414" stroke="#120a06" strokeWidth={5} />
                <g transform="translate(860,640)">
                  <path d="M-46,0 L46,0 L58,60 L-58,60 Z" fill="#2a1a10" stroke="#000" strokeWidth={4} />
                  <circle cx={0} cy={-14} r={60 * (1 - out)} fill="#ff2a4a" opacity={0.2 * (1 - out)} />
                  <circle cx={0} cy={-10} r={7 * (1 - out) + 1} fill={out < 1 ? '#ff4a5e' : '#3a2a2a'} />
                  {out > 0.6 && <path d={`M0,-14 C${-20 + Math.sin(t * 2) * 10},-90 ${30 + Math.sin(t * 1.4) * 10},-150 ${Math.sin(t) * 16},-260`} stroke="#8a8088" strokeWidth={4} fill="none" opacity={clamp((out - 0.6) * 2.5, 0, 0.7)} />}
                  <rect x={-70} y={70} width={140} height={44} fill="#f1e6cc" />
                </g>
                <g transform="translate(1160,640)" opacity={0.7}>
                  <path d="M-46,0 L46,0 L58,60 L-58,60 Z" fill="#5a3418" />
                  <path d="M0,-80 C14,-56 14,-26 0,-8 C-14,-26 -14,-56 0,-80 Z" fill={P.amber} />
                  <rect x={-80} y={70} width={160} height={52} fill="#f1e6cc" />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'sea_chair': {
      // the bottom of the sea: a stone chair among drowned lamps; a red ember sinks and settles into it
      const sink = clamp(age / 200, 0, 1);
      return (
        <AbsoluteFill style={{background: 'linear-gradient(#0e3a44 0%, #041418 70%, #020a0c 100%)'}}>
          <Push k={k} from={1.02} to={1.12}>
            {svg(
              <>
                {Array.from({length: 14}, (_, i) => (
                  <path key={i} d={`M${100 + i * 140},0 L${60 + i * 150},1080`} stroke="#6fe0d0" strokeWidth={30} opacity={0.03} />
                ))}
                {Array.from({length: 20}, (_, i) => (
                  <g key={i} transform={`translate(${rand(i * 7) * 1920},${880 + rand(i * 3) * 120})`} opacity={0.5}>
                    <path d="M-20,0 L20,0 L26,24 L-26,24 Z" fill="#1e3a3e" />
                  </g>
                ))}
                <g transform="translate(960,860)">
                  <path d="M-180,0 L-160,-300 L-120,-300 L-120,-140 L120,-140 L120,-300 L160,-300 L180,0 Z" fill="#1e2a2e" stroke="#000" strokeWidth={6} />
                  <path d="M-200,0 L200,0 L200,40 L-200,40 Z" fill="#14201e" stroke="#000" strokeWidth={6} />
                </g>
                <g transform={`translate(960,${lerp(120, 650, EASE(sink))})`}>
                  <circle r={110} fill="#ff2a4a" opacity={0.12} />
                  <circle r={22} fill="#ff4a5e" opacity={0.9} />
                </g>
                {Array.from({length: 16}, (_, i) => {
                  const ph = (t * 0.3 + rand(i * 5)) % 1;
                  return <circle key={i} cx={200 + rand(i * 11) * 1520} cy={1000 - ph * 1000} r={3 + rand(i) * 5} fill="#9ff0ff" opacity={0.5 * (1 - ph)} />;
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'sea_lamp': {
      // the bottom of the sea: a pale hand pours sea water into a lamp; it lights green-black
      const pour = clamp((age - 20) / 90, 0, 1);
      const lit = clamp((age - 110) / 40, 0, 1);
      return (
        <AbsoluteFill style={{background: 'linear-gradient(#0e3a44 0%, #041418 70%, #020a0c 100%)'}}>
          <Push k={k} from={1.04} to={1.16}>
            {svg(
              <>
                {Array.from({length: 12}, (_, i) => (
                  <path key={i} d={`M${120 + i * 160},0 L${70 + i * 170},1080`} stroke="#6fe0d0" strokeWidth={34} opacity={0.03} />
                ))}
                <rect x={760} y={760} width={400} height={60} fill="#14262a" stroke="#000" strokeWidth={5} />
                <g transform="translate(960,740)">
                  <path d="M-80,0 L80,0 L100,60 L-100,60 Z" fill="#2a2a2a" stroke="#000" strokeWidth={5} />
                  <circle cx={0} cy={-60} r={220 * lit} fill="#2fe0a0" opacity={0.14 * lit} />
                  <path d={`M0,-6 C-38,-60 -18,${-130 - Math.sin(t * 8) * 10} 0,${-170 - Math.sin(t * 6) * 12} C18,-130 38,-60 0,-6 Z`} fill="#2fe0a0" opacity={lit} />
                  <path d="M0,-24 C-14,-60 -8,-90 0,-110 C8,-90 14,-60 0,-24 Z" fill="#06140c" opacity={lit} />
                </g>
                {/* the hand and the pour */}
                <g transform={`translate(${1180 - pour * 60},${300})`}>
                  <path d="M0,0 C60,-20 140,-10 200,20 L190,70 C130,50 70,50 10,70 Z" fill="#dfe8e8" stroke="#1a2a2a" strokeWidth={4} />
                  <path d="M0,30 C-40,40 -60,60 -70,90" stroke="#dfe8e8" strokeWidth={26} strokeLinecap="round" fill="none" />
                </g>
                {pour > 0 && pour < 1 && (
                  <path d={`M${1110 - pour * 60},390 C${1060},${500} ${990},${600} 962,${680}`} stroke="#5fd6e8" strokeWidth={10} fill="none" opacity={0.8} />
                )}
                {Array.from({length: 18}, (_, i) => {
                  const ph = (t * 0.25 + rand(i * 5)) % 1;
                  return <circle key={i} cx={200 + rand(i * 11) * 1520} cy={1000 - ph * 1000} r={3 + rand(i) * 6} fill="none" stroke="#9ff0ff" strokeWidth={2} opacity={0.5 * (1 - ph)} />;
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'green_wick': {
      // Ren's open palm at night: a black flame lights by itself, and its core is the colour of the sea
      const on = clamp((age - 20) / 30, 0, 1);
      const g = clamp((age - 90) / 50, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 60%, #10161c 0%, #020304 75%)'}}>
          <Push k={k} from={1.05} to={1.18}>
            {svg(
              <>
                <path d="M640,1080 C660,900 700,820 760,780 L1160,780 C1220,820 1260,900 1280,1080 Z" fill="#c89878" stroke="#2a1a10" strokeWidth={6} />
                {[0, 1, 2, 3].map((i) => (
                  <path key={i} d={`M${780 + i * 110},790 C${770 + i * 110},700 ${800 + i * 110},640 ${830 + i * 108},630`} stroke="#c89878" strokeWidth={70} strokeLinecap="round" fill="none" />
                ))}
                <path d="M1180,820 C1260,760 1300,720 1330,700" stroke="#c89878" strokeWidth={70} strokeLinecap="round" fill="none" />
                <g transform="translate(960,700)" opacity={on}>
                  <circle cx={0} cy={-140} r={260} fill="#2a0a10" opacity={0.5} />
                  <path d={`M0,0 C-110,-120 -60,${-300 - Math.sin(t * 7) * 20} 0,${-400 - Math.sin(t * 5) * 30} C60,-300 110,-120 0,0 Z`} fill="#0a0406" stroke="#ff2a4a" strokeWidth={6} />
                  <path d={`M0,-40 C-50,-120 -30,-200 0,${-260 - Math.sin(t * 9) * 14} C30,-200 50,-120 0,-40 Z`} fill="#2fe0a0" opacity={g} />
                  <circle cx={0} cy={-150} r={140 * g} fill="#2fe0a0" opacity={0.12 * g} />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'crane_note': {
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a2418 0%, #050403 78%)'}}>
          <Push k={k} from={1.03} to={1.14}>
            {svg(
              <>
                <rect x={-200} y={760} width={2320} height={320} fill="#7a6a58" />
                <rect x={520} y={170} width={880} height={600} fill="#f3ead2" stroke="#3a2a10" strokeWidth={6} transform="rotate(-2,960,470)" />
                {['Gone to settle', "Iron Crane's account.", "Don't follow.", 'Mind the steps.'].map((l, i) => (
                  <text key={l} x={960} y={300 + i * 100} textAnchor="middle" fontFamily={FONT.brush} fontSize={64} fill="#2a160a" opacity={clamp((age - 15 - i * 25) / 14, 0, 1)}>{l}</text>
                ))}
                <text x={1320} y={720} textAnchor="end" fontFamily={FONT.brush} fontSize={44} fill="#5a4a3a" opacity={clamp((age - 120) / 20, 0, 1)}>— Father</text>
                <g transform="translate(1260,880)" opacity={0.9}>
                  <rect x={-260} y={-10} width={520} height={20} fill="#8a6234" transform="rotate(-8)" />
                  <path d="M250,-40 L360,-70 L370,40 L250,20 Z" fill="#d8b860" transform="rotate(-8)" />
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'sea_key': {
      // a gold key shaped like an abacus bead on a wet cord; a crescent tide-mark cut into the bit
      const drip = (t * 0.8) % 1;
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2a1e0e 0%, #050302 80%)'}}>
          <Push k={k} from={1.04} to={1.18}>
            {svg(
              <>
                <path d="M960,0 C950,200 970,320 960,420" stroke="#5a3a1a" strokeWidth={10} fill="none" />
                <g transform="translate(960,560) rotate(-8)">
                  <ellipse cx={0} cy={-90} rx={110} ry={70} fill="#e8c060" stroke="#5a3a0a" strokeWidth={8} />
                  <ellipse cx={0} cy={-90} rx={40} ry={24} fill="#2a1a0a" />
                  <rect x={-18} y={-30} width={36} height={300} fill="#e8c060" stroke="#5a3a0a" strokeWidth={7} />
                  <path d="M18,180 L110,180 L110,230 L60,230 L60,270 L18,270 Z" fill="#e8c060" stroke="#5a3a0a" strokeWidth={7} />
                  <path d="M70,196 a22,22 0 1,0 0,40 a16,16 0 1,1 0,-40" fill="#3fb8a8" />
                </g>
                <circle cx={1000} cy={860 + drip * 160} r={9} fill="#9fdcff" opacity={1 - drip} />
                <text x={960} y={1010} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#3fb8a8" opacity={clamp((age - 60) / 20, 0, 1)}>the Golden Ledger · below the waterline</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'old_letter': {
      // a letter three hundred years old, its seal unbroken; the courier breaks it; the lines come up one by one
      const open = clamp((age - 20) / 30, 0, 1);
      const lines = ['To Gao Chen, my successor.', 'If the nine come for me, run.', "Don't wait for me."];
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #241a26 0%, #050306 80%)'}}>
          <Push k={k} from={1.03} to={1.15}>
            {svg(
              <>
                <rect x={430} y={170} width={1060} height={720} fill="#d8c8a0" stroke="#4a3a20" strokeWidth={6} />
                {Array.from({length: 18}, (_, i) => (
                  <circle key={i} cx={460 + rand(i * 3) * 1000} cy={200 + rand(i * 7) * 660} r={10 + rand(i) * 30} fill="#8a7a50" opacity={0.12} />
                ))}
                {lines.map((l, i) => (
                  <text key={l} x={960} y={350 + i * 120} textAnchor="middle" fontFamily={FONT.brush} fontSize={66} fill="#1a0e0a" opacity={clamp((age - 50 - i * 45) / 18, 0, 1)}>{l}</text>
                ))}
                <text x={1380} y={800} textAnchor="end" fontFamily={FONT.brush} fontSize={58} fill="#8a1e2a" opacity={clamp((age - 210) / 20, 0, 1)}>— Tianmo</text>
                <g transform={`translate(${600 - open * 40},790) rotate(${-open * 30})`}>
                  <circle r={56} fill="#7a1420" stroke="#3a0a0e" strokeWidth={5} opacity={1 - open * 0.4} />
                  <path d="M-20,-20 C0,-34 20,-20 0,10 C-20,-20 -20,-20 -20,-20 Z" fill="#ff4a5e" opacity={0.7} />
                </g>
                <text x={960} y={250} textAnchor="middle" fontFamily={FONT.title} fontSize={26} fill="#6a5a3a" letterSpacing={6}>NIGHT COURIERS · UNDELIVERABLE · ADDRESS: THE SEA</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'ferry_toll': {
      // a ferry coin; a brush writes a name on it in pale ink; the Ferryman's thumb closes over it
      const w = clamp((age - 20) / 80, 0, 1);
      const nm = 'HU LAN';
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, #142230 0%, #02060a 80%)'}}>
          <Push k={k} from={1.04} to={1.18}>
            {svg(
              <>
                <circle cx={960} cy={520} r={300} fill="#8a7a5a" stroke="#3a3020" strokeWidth={10} />
                <circle cx={960} cy={520} r={250} fill="none" stroke="#5a4a32" strokeWidth={6} />
                <rect x={930} y={300} width={60} height={60} fill="#02060a" />
                <text x={960} y={590} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={110} fill="#eef4ff" style={{filter: 'drop-shadow(0 0 8px #9fdcff)'}}>{nm.slice(0, Math.floor(w * nm.length))}</text>
                <text x={960} y={720} textAnchor="middle" fontFamily={FONT.brush} fontSize={40} fill="#3a3020">held until the return crossing</text>
                <path d={`M${1500 - clamp((age - 140) / 40, 0, 1) * 300},420 C1400,420 1300,460 1260,520`} stroke="#c8a888" strokeWidth={90} strokeLinecap="round" fill="none" opacity={clamp((age - 140) / 20, 0, 1)} />
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'pledge_burn': {
      // Feng's pledge on a stone chair arm; a black flame with an amber heart takes it from the corner
      const b = clamp((age - 40) / 140, 0, 1);
      return (
        <AbsoluteFill style={{background: 'linear-gradient(#0e3a44 0%, #041418 75%)'}}>
          <Push k={k} from={1.03} to={1.15}>
            {svg(
              <>
                <rect x={300} y={700} width={1320} height={160} fill="#1c3a42" stroke="#000" strokeWidth={6} />
                <clipPath id="plBurn">
                  <rect x={480} y={180 + b * 560} width={960} height={600} />
                </clipPath>
                <g clipPath="url(#plBurn)">
                  <rect x={480} y={180} width={960} height={560} fill="#efe4cc" stroke="#3a2a10" strokeWidth={6} />
                  <text x={960} y={290} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={46} fill="#3a2a10" letterSpacing={6}>PLEDGE</text>
                  {['Feng Tai, heir of Iron Crane,', 'as collateral.'].map((l, i) => (
                    <text key={l} x={960} y={400 + i * 80} textAnchor="middle" fontFamily={FONT.brush} fontSize={54} fill="#2a160a">{l}</text>
                  ))}
                  <circle cx={1260} cy={640} r={56} fill="#3fb8a8" opacity={0.85} />
                </g>
                <path d={`M480,${180 + b * 560} ${Array.from({length: 12}, (_, i) => `L${480 + (i + 1) * 80},${180 + b * 560 + Math.sin(t * 10 + i) * 18 - 20}`).join(' ')}`} stroke="#ff2a4a" strokeWidth={12} fill="none" opacity={b > 0 && b < 1 ? 1 : 0} />
                <path d={`M480,${180 + b * 560} ${Array.from({length: 12}, (_, i) => `L${480 + (i + 1) * 80},${180 + b * 560 + Math.sin(t * 10 + i) * 18 - 20}`).join(' ')}`} stroke="#ffd08a" strokeWidth={4} fill="none" opacity={b > 0 && b < 1 ? 1 : 0} />
                {Array.from({length: 14}, (_, i) => {
                  const ph = (t * 0.5 + rand(i * 3)) % 1;
                  return <rect key={i} x={500 + rand(i * 9) * 900} y={160 + b * 560 - ph * 400} width={10} height={6} fill="#2a2a2a" opacity={(1 - ph) * (b > 0 ? 1 : 0)} />;
                })}
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'owners_record': {
      // the System's page of owners: four lines; the last is under a Moonwell seal, then the seal reads ALIVE
      const rows = [
        ['TIANMO', 'lit', '#ffd08a'],
        ['BAI REN', 'successor', '#f2e6dc'],
        ['GAO CHEN', 'revoked', '#6a6a6a'],
      ];
      const seal = clamp((age - 160) / 30, 0, 1);
      return (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #24161c 0%, #050203 80%)'}}>
          <Push k={k} from={1.03} to={1.14}>
            {svg(
              <>
                <rect x={420} y={150} width={1080} height={780} rx={18} fill="#140a0e" stroke="#c8283c" strokeWidth={6} />
                <text x={960} y={250} textAnchor="middle" fontFamily={FONT.brush} fontSize={56} fill="#ff4a5e">BLACK FLAME · OWNERS ON RECORD</text>
                <path d="M480,290 L1440,290" stroke="#c8283c" strokeWidth={3} />
                {rows.map(([n, s, c], i) => (
                  <g key={n} opacity={clamp((age - 20 - i * 35) / 15, 0, 1)}>
                    <text x={520} y={400 + i * 110} fontFamily={FONT.title} fontWeight={700} fontSize={56} fill={c} textDecoration={s === 'revoked' ? 'line-through' : undefined}>{n}</text>
                    <text x={1400} y={400 + i * 110} textAnchor="end" fontFamily={FONT.brush} fontSize={48} fill={c}>{s}</text>
                  </g>
                ))}
                <g opacity={clamp((age - 125) / 15, 0, 1)}>
                  <rect x={510} y={680} width={560} height={80} fill="#2a1a10" />
                  <text x={1400} y={740} textAnchor="end" fontFamily={FONT.brush} fontSize={48} fill="#ffd08a">eldest</text>
                  <g transform="translate(790,720)" opacity={0.95}>
                    <rect x={-120} y={-56} width={240} height={112} fill="#c8a24a" transform="rotate(-5)" />
                    <text x={0} y={14} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={40} fill="#3a2410" transform="rotate(-5)">MOONWELL</text>
                  </g>
                </g>
                <text x={960} y={870} textAnchor="middle" fontFamily={FONT.title} fontWeight={700} fontSize={64} fill="#ffd08a" opacity={seal} style={{filter: 'drop-shadow(0 0 12px #ffb347)'}}>STATUS: ALIVE</text>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    case 'well_lamp': {
      // looking straight down Moonwell's well: the water, then below it a ledge and a lamp burning with a tag
      const d = clamp(age / 220, 0, 1);
      return (
        <AbsoluteFill style={{background: '#020304'}}>
          <Push k={k} from={1.0} to={1.35}>
            {svg(
              <>
                {Array.from({length: 7}, (_, i) => (
                  <ellipse key={i} cx={960} cy={540} rx={900 - i * 110} ry={520 - i * 64} fill="none" stroke="#3a3a3a" strokeWidth={18 - i * 2} opacity={0.6} />
                ))}
                <ellipse cx={960} cy={540} rx={320} ry={190} fill="#0e2a36" opacity={0.9} />
                <ellipse cx={960 + Math.sin(t) * 10} cy={540} rx={300} ry={10} fill="#9ff0ff" opacity={0.12} />
                <g transform="translate(960,560)" opacity={0.4 + 0.6 * d}>
                  <rect x={-90} y={30} width={180} height={20} fill="#2a3a3e" />
                  <path d="M-30,0 L30,0 L38,30 L-38,30 Z" fill="#3a2414" />
                  <circle cx={0} cy={-16} r={90} fill="#ffd08a" opacity={0.18} />
                  <path d={`M0,-2 C-14,-24 -8,${-46 - Math.sin(t * 8) * 4} 0,${-58 - Math.sin(t * 6) * 6} C8,-46 14,-24 0,-2 Z`} fill="#ffd08a" />
                  <path d="M0,-10 C-5,-20 -3,-30 0,-36 C3,-30 5,-20 0,-10 Z" fill="#5fa8ff" />
                  <rect x={-70} y={52} width={140} height={34} fill="#f1e6cc" />
                  <text x={0} y={76} textAnchor="middle" fontFamily={FONT.brush} fontSize={22} fill="#2a160a">the First Keeper</text>
                </g>
              </>,
            )}
          </Push>
        </AbsoluteFill>
      );
    }
    default:
      return <AbsoluteFill style={{background: '#000'}} />;
  }
};
