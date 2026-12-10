import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Cam, CameraProvider, Layer} from '../lib/Camera';
import {clamp, EASE, FPS, lerp, OUT, onTwos, rand, shake, sumShake} from '../lib/anim';
import {SpeedLines} from '../fx/Fx';
import {Debris, Shockwave, WaterWhip, whipPoints} from '../fx/Combat';
import {Actor, ACT, eelHandWorld, eelMove, FullPose, GUARD_POSE, movePose} from './Actor';
import {SetBack, SetFront, MoonThread} from './Sets';
import {aim, GROUND, HideSystemWindows, mouthAt, Move, Overlays, project, SceneData} from './TalkScene';
import {FONT} from '../lib/fonts';
import {IDLE} from '../chars/Person';
import {P} from '../lib/palette';

export const FIGHT_SCALE = 0.86;
const svgP = {width: '100%', height: '100%', viewBox: '0 0 1920 1080', style: {overflow: 'visible' as const}};

type FState = {x: number; y: number; face: number; pose: FullPose; kind: string; u: number; m?: Move};

const easeFor = (k: string) => (k === 'dash' || k === 'hit' || k === 'fall' || k === 'slide' ? OUT : k === 'jump' ? EASE : EASE);

/** Where a fighter is and what they are doing at scene frame cf (characters on twos). */
export const fighterState = (s: SceneData, id: string, cf: number): FState => {
  const c = s.cast[id];
  const ms = (s.moves ?? []).filter((m) => m.a === id);
  let cur: Move | undefined;
  let prev: Move | undefined;
  for (const m of ms) {
    if (m.f <= cf) {
      prev = cur;
      cur = m;
    } else break;
  }
  if (!cur) {
    const base = c.pose && ACT[c.pose] ? ({...GUARD_POSE, ...IDLE, grip: 0, rot: 0, dy: 0, ...ACT[c.pose]} as FullPose) : GUARD_POSE;
    return {x: c.x, y: 0, face: c.face ?? 1, pose: {...base}, kind: c.pose ?? 'guard', u: 0};
  }
  const u = clamp((cf - cur.f) / cur.d, 0, 1);
  const done = cf > cur.f + cur.d;
  const x = lerp(cur.x0, cur.x1, easeFor(cur.k)(u));
  let y = 0;
  if (cur.k === 'jump') y = -cur.h * 4 * u * (1 - u);
  else if ((cur.k === 'reach' || cur.k === 'snuff') && cur.h) y = -cur.h;
  else if (cur.k === 'fall' && prev && prev.h && (prev.k === 'snuff' || prev.k === 'reach')) y = -prev.h * (1 - EASE(u));
  let kind = cur.k;
  let pu = u;
  if (done && !['fall', 'slide', 'reach', 'caught'].includes(kind)) {
    kind = 'guard';
    pu = 0;
  }
  if (c.fighter === false) {
    const base = {...GUARD_POSE, ...IDLE, grip: 0, rot: 0, dy: 0, ...(ACT[c.pose ?? 'idle'] ?? {})} as FullPose;
    if (cur.k === 'caught') {
      return {x: c.x, y: 0, face: c.face ?? 1, pose: {...base, ...ACT.float, dy: lerp(-200, 0, EASE(u)), blink: 1}, kind: 'caught', u};
    }
    return {x: c.x, y: 0, face: c.face ?? 1, pose: base, kind: c.pose ?? 'idle', u: 0};
  }
  const from = prev ? movePose(prev.k, 1) : GUARD_POSE;
  const pose = movePose(kind, pu, kind === 'guard' ? undefined : from);
  // breathing guard: weight shifts
  if (kind === 'guard' || kind === 'step') {
    pose.crouch += Math.sin(cf / 14 + id.length) * 0.04;
    if (kind === 'step' || Math.abs(cur.x1 - cur.x0) > 10) pose.stance = 0.5 + Math.sin(cf / 6) * 0.35;
  }
  return {x, y, face: cur.face, pose, kind, u: pu, m: cur};
};

const fighters = (s: SceneData) => Object.keys(s.cast).filter((k) => s.cast[k].fighter !== false);

/** Auto camera: frames the fighters, smoothed over the last ~half second; hints punch / slow / tilt. */
const camTarget = (s: SceneData, fr: number): Cam => {
  const cf = onTwos(Math.max(0, fr));
  const ids = fighters(s);
  const st = ids.map((id) => fighterState(s, id, cf));
  // frame only the fighters on stage (someone waiting to make an entrance stays off-camera)
  const onStage = st.filter((a) => a.x > -520 && a.x < 2440);
  const xs = (onStage.length ? onStage : st).map((a) => a.x);
  const mid = xs.reduce((a, b) => a + b, 0) / Math.max(1, xs.length);
  const span = xs.length > 1 ? Math.max(...xs) - Math.min(...xs) : 400;
  const air = Math.min(...st.map((a) => a.y), 0);
  let c = aim(mid, GROUND - 300 + air * 0.6, clamp(1500 / (span + 620), 0.92, 1.5), 960, 560);
  const h = (s.cam ?? []).filter((x) => fr >= x.f && fr < x.f + x.d).slice(-1)[0];
  if (h) {
    const who = h.who ? st[ids.indexOf(h.who)] : undefined;
    if (h.m === 'wide') c = aim(mid, GROUND - 340, 0.88, 960, 560);
    else if (h.m === 'talk' && who) c = aim(who.x + 30 * who.face, GROUND - 470 * FIGHT_SCALE + who.y, 1.6, 960 - who.face * 200, 470);
    else if (h.m === 'slow' && who) c = aim(who.x + 80 * who.face, GROUND - 420 * FIGHT_SCALE + who.y, 2.0, 960 - who.face * 120, 500);
    else if (h.m === 'low') c = {...aim(mid, GROUND - 260 + air * 0.8, 1.12, 960, 720), rot: -3};
    else if (h.m === 'track' && h.who) {
      const a = fighterState(s, h.who, cf);
      c = aim(a.x, GROUND - 260, 1.1, 960, 600);
    } else if (h.m === 'thread') c = aim(1800, GROUND - 640, 0.82, 960, 540);
  }
  return c;
};

const fightCam = (s: SceneData, f: number): Cam => {
  const N = 8;
  let x = 0, y = 0, z = 0, r = 0, w = 0;
  for (let i = 0; i < N; i++) {
    const wt = 1 - i / N;
    const c = camTarget(s, f - i * 4);
    x += c.x * wt;
    y += c.y * wt;
    z += c.zoom * wt;
    r += c.rot * wt;
    w += wt;
  }
  const fxs = s.events.filter((e) => e.k === 'fx' && f >= e.f && f < e.f + 60);
  const shakes = fxs.map((e) => {
    const p = e.fx === 'blast' ? 40 : e.fx === 'heavy' ? 30 : e.fx === 'snuffwave' ? 22 : e.fx === 'hit' ? 12 : e.fx === 'clash' ? 5 : 0;
    return shake(f, e.f, p, p > 20 ? 30 : 16);
  });
  const sh = sumShake(...shakes);
  const punch = (s.cam ?? []).filter((x) => x.m === 'punch' && f >= x.f && f < x.f + 24).reduce((a, x) => a + 0.16 * (1 - (f - x.f) / 24), 0);
  return {x: x / w + sh.x, y: y / w + sh.y, zoom: z / w + punch, rot: r / w + sh.r};
};

// ───────────────────────────── FX ─────────────────────────────
const Burst: React.FC<{x: number; y: number; age: number; c: string; n?: number; p?: number; seed?: number}> = ({x, y, age, c, n = 18, p = 1, seed = 1}) => {
  const t = age / FPS;
  return (
    <g>
      {Array.from({length: n}, (_, i) => {
        const a = rand(i * 1.3 + seed) * Math.PI * 2;
        const sp = (500 + rand(i * 2.9 + seed) * 1200) * p;
        const life = Math.max(0, 1 - t / (0.3 + rand(i * 5.1 + seed) * 0.35));
        if (life <= 0) return null;
        const d = sp * t * (1 - t);
        const px = x + Math.cos(a) * d;
        const py = y + Math.sin(a) * d + 500 * t * t;
        return <line key={i} x1={px} y1={py} x2={px - Math.cos(a) * 46 * life} y2={py - Math.sin(a) * 46 * life} stroke={i % 3 ? c : '#ffffff'} strokeWidth={4 * life + 1} strokeLinecap="round" opacity={life} />;
      })}
    </g>
  );
};

const Star: React.FC<{x: number; y: number; r: number; o: number; c?: string}> = ({x, y, r, o, c = '#fff'}) =>
  o > 0 ? <path d={`M${x},${y - r} L${x + r * 0.16},${y - r * 0.16} L${x + r},${y} L${x + r * 0.16},${y + r * 0.16} L${x},${y + r} L${x - r * 0.16},${y + r * 0.16} L${x - r},${y} L${x - r * 0.16},${y - r * 0.16} Z`} fill={c} opacity={o} /> : null;

const Crescent: React.FC<{x: number; y: number; dir: number; s: number; c: string; o: number; foam?: boolean}> = ({x, y, dir, s, c, o, foam}) => (
  <g transform={`translate(${x},${y}) scale(${dir * s},${s})`} opacity={o}>
    <path d="M-40,-200 C120,-140 160,140 -40,200 C60,120 70,-120 -40,-200 Z" fill={c} opacity={0.35} transform="scale(1.3)" />
    <path d="M-40,-200 C120,-140 160,140 -40,200 C60,120 70,-120 -40,-200 Z" fill={foam ? '#05070d' : c} stroke={foam ? '#cfd8ea' : '#ffffff'} strokeWidth={6} />
    <path d="M-10,-150 C80,-90 90,90 -10,150" stroke="#ffffff" strokeWidth={8} fill="none" opacity={0.8} />
  </g>
);

const FxView: React.FC<{s: SceneData; f: number; cf: number}> = ({s, f, cf}) => {
  const out: React.ReactNode[] = [];
  const snuffs = s.events.filter((e) => e.k === 'fx' && e.fx === 'snuffwave').map((e) => e.f);
  s.events.forEach((e, i) => {
    if (e.k !== 'fx') return;
    const age = f - e.f;
    const d = (e.d as number) ?? 0;
    if (age < 0 || age > Math.max(d, 0) + 70) return;
    const x = e.x as number;
    const y = GROUND + ((e.y as number) ?? -320);
    const c = (e.c as string) ?? '#fff';
    const p = (e.p as number) ?? 1;
    const k = `fx${i}`;
    switch (e.fx) {
      case 'clash':
        if (age < 26)
          out.push(
            <g key={k}>
              <Burst x={x} y={y} age={age} c={c} n={16} p={0.8 * p} seed={i} />
              <Star x={x} y={y} r={110 * p * (1 - age / 26)} o={1 - age / 26} />
              <Shockwave x={x} y={y} age={age / FPS} color={c} size={0.28 * p} squash={0.9} />
            </g>,
          );
        break;
      case 'hit':
      case 'heavy': {
        const big = e.fx === 'heavy';
        if (age < 60)
          out.push(
            <g key={k}>
              <Shockwave x={x} y={y} age={age / FPS} color={c} size={(big ? 0.75 : 0.42) * p} squash={0.8} />
              <Burst x={x} y={y} age={age} c={c} n={big ? 30 : 18} p={p} seed={i} />
              <Star x={x} y={y} r={(big ? 260 : 150) * (1 - age / 18)} o={1 - age / 18} />
              {big && <Debris x={x} y={GROUND} age={age / FPS} seed={i} count={10} power={0.6} />}
            </g>,
          );
        break;
      }
      case 'blast':
        if (age < 70)
          out.push(
            <g key={k}>
              <circle cx={x} cy={y} r={260 * p * OUT(clamp(age / 14, 0, 1))} fill={c} opacity={0.5 * (1 - age / 40)} />
              <Shockwave x={x} y={y} age={age / FPS} color={c} size={0.9 * p} squash={0.6} />
              <Burst x={x} y={y} age={age} c={c} n={34} p={1.2 * p} seed={i * 3} />
              <Debris x={x} y={GROUND} age={age / FPS} seed={i} count={16} power={0.9} />
            </g>,
          );
        break;
      case 'dash':
        if (age < 18)
          out.push(
            <g key={k} opacity={1 - age / 18}>
              {Array.from({length: 7}, (_, j) => (
                <line key={j} x1={x - (e.dir as number) * (60 + j * 30)} y1={GROUND - 80 - j * 52} x2={x - (e.dir as number) * (320 + j * 40 + age * 20)} y2={GROUND - 80 - j * 52} stroke={j % 2 ? c : '#ffffff'} strokeWidth={5} strokeLinecap="round" />
              ))}
            </g>,
          );
        break;
      case 'aura': {
        const L = d;
        if (age < L) {
          const o = Math.min(1, age / 10) * (1 - clamp((age - L + 12) / 12, 0, 1));
          const pulse = 1 + Math.sin(age / 4) * 0.05;
          out.push(
            <g key={k} opacity={o}>
              <ellipse cx={x} cy={GROUND - 260} rx={240 * pulse * p} ry={380 * pulse * p} fill={c} opacity={0.22} />
              <ellipse cx={x} cy={GROUND - 260} rx={150 * pulse} ry={300 * pulse} fill={c} opacity={0.2} />
              <ellipse cx={x} cy={GROUND + 6} rx={260 * p} ry={30} fill="none" stroke={c} strokeWidth={6} opacity={0.8} />
              {Array.from({length: 16}, (_, j) => {
                const yy = GROUND - ((age * (5 + rand(j) * 7) + rand(j * 3) * 500) % 560);
                return <ellipse key={j} cx={x + (rand(j * 7) - 0.5) * 300} cy={yy} rx={5} ry={26} fill={j % 2 ? c : '#ffffff'} opacity={0.75} />;
              })}
            </g>,
          );
        }
        break;
      }
      case 'wave':
      case 'whipwave':
      case 'ledger': {
        const tx = e.tx as number;
        const u = clamp(age / Math.max(1, d), 0, 1.4);
        if (u < 1.35) {
          const dir = tx > x ? 1 : -1;
          const px = lerp(x, tx + dir * 200, u);
          const o = u < 1 ? 1 : 1 - (u - 1) / 0.35;
          out.push(
            <g key={k}>
              {[0.3, 0.18, 0.08].map((back, j) => (
                <Crescent key={j} x={px - dir * back * 600} y={GROUND - 330} dir={dir} s={0.8 * p * (1 - j * 0.2)} c={c} o={o * (0.25 + j * 0.05)} foam={e.fx === 'whipwave'} />
              ))}
              <Crescent x={px} y={GROUND - 330} dir={dir} s={0.9 * p} c={c} o={o} foam={e.fx === 'whipwave'} />
              {e.fx === 'ledger' &&
                Array.from({length: 10}, (_, j) => (
                  <text key={j} x={px - dir * (40 + j * 60)} y={GROUND - 520 + j * 40 + Math.sin(age / 3 + j) * 14} fontFamily={FONT.title} fontWeight={700} fontSize={54 - j * 2} fill={c} opacity={o * (1 - j / 12)}>
                    {['−', '4', '0', '+', '9', '1', '−', '7', '=', '0'][j]}
                  </text>
                ))}
            </g>,
          );
        }
        break;
      }
      case 'wick': {
        if (age < d + 6) {
          const pulse = 0.7 + 0.3 * Math.sin(age / 3);
          out.push(
            <g key={k}>
              <circle cx={x} cy={y} r={90 * pulse} fill={c} opacity={0.25} />
              <Star x={x} y={y} r={60 * pulse} o={0.95} c="#ffffff" />
              <circle cx={x} cy={y} r={12} fill="#ffffff" />
              <circle cx={x} cy={y} r={40 + (age % 30) * 4} fill="none" stroke="#ffffff" strokeWidth={3} opacity={1 - (age % 30) / 30} />
            </g>,
          );
        }
        break;
      }
      case 'snuffwave':
        if (age < 50)
          out.push(
            <g key={k}>
              <circle cx={x} cy={y} r={60 + age * 40} fill="none" stroke="#ffffff" strokeWidth={30 * (1 - age / 50)} opacity={1 - age / 50} />
              <circle cx={x} cy={y} r={30 + age * 22} fill="none" stroke={P.amber} strokeWidth={14 * (1 - age / 50)} opacity={1 - age / 50} />
              {Array.from({length: 10}, (_, j) => (
                <circle key={j} cx={x + Math.cos(j) * age * 6} cy={y - age * (2 + rand(j) * 3)} r={20 + age * 1.2} fill="#c8ccd8" opacity={0.3 * (1 - age / 50)} />
              ))}
            </g>,
          );
        break;
      case 'dragon': {
        const cut = snuffs.find((sf) => sf > e.f);
        const fade = cut !== undefined ? clamp(1 - (f - cut) / 16, 0, 1) : 1;
        if (age < d && fade > 0) {
          const grow = clamp(age / 90, 0, 1);
          const tx = e.tx as number;
          const pts = Array.from({length: 36}, (_, j) => {
            const u = j / 35;
            return {
              x: lerp(x, lerp(x, tx, 0.75), u) + Math.sin(u * 7 - age / 9) * 90 * grow,
              y: GROUND - 200 - Math.sin(u * Math.PI) * 520 * grow - u * 140 * grow + Math.cos(u * 5 + age / 12) * 40,
            };
          }).slice(0, Math.max(2, Math.floor(36 * grow)));
          // tapered ribbon body: offset the spine along its normals (tail at the caster, head at the tip)
          const n = pts.length;
          const W = (j: number) => (10 + Math.sin(Math.min(1, (j / Math.max(1, n - 1)) * 1.15) * Math.PI * 0.5) * 62) * grow;
          const nrm = pts.map((p, j) => {
            const a = pts[Math.max(0, j - 1)];
            const b = pts[Math.min(n - 1, j + 1)];
            const dx = b.x - a.x;
            const dy = b.y - a.y;
            const l = Math.hypot(dx, dy) || 1;
            return {x: -dy / l, y: dx / l};
          });
          const edge = (sgn: number, k2: number) => pts.map((p, j) => `${(p.x + nrm[j].x * W(j) * k2 * sgn).toFixed(1)},${(p.y + nrm[j].y * W(j) * k2 * sgn).toFixed(1)}`);
          const ribbon = (k2: number) => `M${edge(1, k2).join(' L')} L${edge(-1, k2).reverse().join(' L')} Z`;
          const head = pts[n - 1];
          const hd = nrm[n - 1];
          const ang = (Math.atan2(hd.x, -hd.y) * 180) / Math.PI;
          const jaw = 0.5 + 0.5 * Math.sin(age / 7);
          out.push(
            <g key={k} opacity={fade}>
              <path d={ribbon(1.7)} fill={c} opacity={0.16} />
              <path d={ribbon(1)} fill={c} stroke="#dff2ff" strokeWidth={4} strokeLinejoin="round" opacity={0.92} />
              <path d={ribbon(0.45)} fill="#bfe8ff" opacity={0.45} />
              {pts.map((p, j) =>
                j % 3 === 1 && j < n - 2 ? (
                  <path key={`s${j}`} d={`M${p.x + nrm[j].x * W(j) * 0.85},${p.y + nrm[j].y * W(j) * 0.85} Q${p.x + (pts[j + 1].x - p.x) * 1.4},${p.y + (pts[j + 1].y - p.y) * 1.4} ${p.x - nrm[j].x * W(j) * 0.85},${p.y - nrm[j].y * W(j) * 0.85}`} stroke="#eaf8ff" strokeWidth={3} fill="none" opacity={0.55} />
                ) : null,
              )}
              {pts.map((p, j) =>
                j % 4 === 2 && j < n - 3 ? (
                  <path key={`f${j}`} d={`M${p.x + nrm[j].x * W(j)},${p.y + nrm[j].y * W(j)} l${nrm[j].x * 46 * grow - (pts[j + 1].x - p.x) * 0.8},${nrm[j].y * 46 * grow - (pts[j + 1].y - p.y) * 0.8} L${pts[j + 1].x + nrm[j + 1].x * W(j + 1)},${pts[j + 1].y + nrm[j + 1].y * W(j + 1)} Z`} fill="#eaf8ff" opacity={0.8} />
                ) : null,
              )}
              {pts.map((p, j) =>
                j % 2 === 0 ? <circle key={`d${j}`} cx={p.x + Math.sin(j * 7 + age / 5) * W(j) * 1.4} cy={p.y + Math.cos(j * 5 + age / 6) * W(j) * 1.2} r={4 + (j % 3) * 2} fill="#ffffff" opacity={0.7} /> : null,
              )}
              {n > 2 && (
                <g transform={`translate(${head.x},${head.y}) rotate(${ang}) scale(${0.7 + grow * 0.6})`}>
                  <path d="M-46,-30 C-10,-60 70,-46 118,-14 L60,-6 C40,-14 10,-16 -40,-4 Z" fill={c} stroke="#dff2ff" strokeWidth={5} strokeLinejoin="round" />
                  <path d={`M-40,4 C10,${16 + jaw * 26} 50,${22 + jaw * 30} 100,${18 + jaw * 34} L56,8 C30,6 0,6 -40,4 Z`} fill="#2a7ad0" stroke="#dff2ff" strokeWidth={4} strokeLinejoin="round" />
                  <path d="M-30,-44 C-60,-90 -100,-96 -130,-80 M-10,-50 C-30,-104 -64,-120 -96,-112" stroke="#eaf8ff" strokeWidth={8} strokeLinecap="round" fill="none" />
                  <path d="M60,-6 L68,8 L76,-4 L84,10 L92,-2" stroke="#ffffff" strokeWidth={4} fill="none" />
                  <ellipse cx={30} cy={-30} rx={12} ry={8} fill="#ffffff" />
                  <circle cx={33} cy={-30} r={4} fill="#06202a" />
                  <path d="M100,-16 C130,-40 150,-30 170,-50 M96,20 C130,40 150,30 176,48" stroke="#dff2ff" strokeWidth={4} fill="none" opacity={0.8} />
                </g>
              )}
            </g>,
          );
        }
        break;
      }
      case 'rain':
        if (age < d)
          out.push(
            <g key={k} opacity={Math.min(1, (d - age) / 20)}>
              {Array.from({length: 70}, (_, j) => {
                const rx = -200 + rand(j * 3) * 2400;
                const ry = ((age * (18 + rand(j) * 10) + rand(j * 7) * 1200) % 1300) - 200;
                return <line key={j} x1={rx} y1={ry} x2={rx - 6} y2={ry + 40} stroke={c} strokeWidth={3} opacity={0.6} />;
              })}
            </g>,
          );
        break;
      case 'splash':
        if (age < 60)
          out.push(
            <g key={k}>
              {Array.from({length: 14}, (_, j) => {
                const a = -Math.PI * (0.15 + rand(j) * 0.7);
                const sp = 500 + rand(j * 3) * 700;
                const tt = age / FPS;
                return <circle key={j} cx={x + Math.cos(a) * sp * tt} cy={GROUND + Math.sin(a) * sp * tt + 1200 * tt * tt} r={10 + rand(j * 5) * 16} fill={c} opacity={1 - age / 60} />;
              })}
              <ellipse cx={x} cy={GROUND} rx={120 + age * 6} ry={20 + age} fill="none" stroke="#dff2ff" strokeWidth={6} opacity={1 - age / 60} />
            </g>,
          );
        break;
      case 'duck': {
        const tx = e.tx as number;
        const u = clamp(age / Math.max(1, d), 0, 1);
        if (age < d) {
          const px = lerp(x, tx, u);
          const py = GROUND - 360 - Math.sin(u * Math.PI) * 280;
          out.push(
            <g key={k} transform={`translate(${px},${py}) rotate(${age * 14})`}>
              <circle r={60} fill={c} opacity={0.25} />
              <path d="M-40,10 C-40,-30 0,-40 20,-20 C30,-44 60,-40 56,-20 L76,-16 L58,-6 C60,20 30,34 0,32 C-24,32 -40,24 -40,10 Z" fill="#f2d65a" stroke={P.line} strokeWidth={4} />
              <circle cx={40} cy={-24} r={5} fill={P.line} />
              <path d="M-14,0 l8,14 l-8,14" stroke="#c2311f" strokeWidth={4} fill="none" />
            </g>,
          );
        }
        break;
      }
      case 'kindle':
        if (age < d)
          out.push(
            <g key={k} opacity={Math.min(1, age / 12) * Math.min(1, (d - age) / 12)}>
              {Array.from({length: 40}, (_, j) => {
                const sx = -300 + rand(j * 3) * 2500;
                const sy = 60 + rand(j * 5) * 400;
                const u = ((age / 50 + rand(j * 7)) % 1);
                const hx = x + 20;
                const hy = GROUND - 620;
                const cx1 = lerp(sx, hx, 0.5) + (rand(j) - 0.5) * 500;
                const px = (1 - u) * (1 - u) * sx + 2 * (1 - u) * u * cx1 + u * u * hx;
                const py = (1 - u) * (1 - u) * sy + 2 * (1 - u) * u * (sy - 200) + u * u * hy;
                return (
                  <g key={j}>
                    <circle cx={px} cy={py} r={16} fill={c} opacity={0.3} />
                    <circle cx={px} cy={py} r={6} fill="#fff2c0" />
                  </g>
                );
              })}
              <ellipse cx={x} cy={GROUND - 300} rx={300} ry={460} fill={c} opacity={0.2 + 0.08 * Math.sin(age / 3)} />
            </g>,
          );
        break;
      case 'beamclash':
        if (age < d) {
          const c2 = (e.c2 as string) ?? '#fff';
          const j = Math.sin(age * 1.7) * 18;
          out.push(
            <g key={k}>
              <ellipse cx={x - 160} cy={GROUND - 330} rx={260} ry={180 + j} fill={c} opacity={0.45} />
              <ellipse cx={x + 160} cy={GROUND - 330} rx={260} ry={180 - j} fill={c2} opacity={0.45} />
              <path d={`M${x},${GROUND - 560} L${x + 20 + j},${GROUND - 460} L${x - 14},${GROUND - 380} L${x + 24 - j},${GROUND - 300} L${x - 10},${GROUND - 200} L${x + 6},${GROUND - 100}`} stroke="#ffffff" strokeWidth={10} fill="none" />
              <Burst x={x} y={GROUND - 330} age={age % 20} c={c} n={14} p={0.9} seed={age % 7} />
              <Burst x={x} y={GROUND - 330} age={(age + 10) % 20} c={c2} n={14} p={0.9} seed={age % 5 + 9} />
            </g>,
          );
        }
        break;
      case 'wings':
        if (age < d) {
          const o = Math.min(1, age / 8) * Math.min(1, (d - age) / 14);
          const flap = Math.sin(age / 5) * 14;
          out.push(
            <g key={k} opacity={o}>
              {[-1, 1].map((sd) => (
                <g key={sd} transform={`translate(${x},${GROUND - 420}) scale(${sd},1) rotate(${-flap})`}>
                  {Array.from({length: 7}, (_, j) => (
                    <path key={j} d={`M0,0 L${180 + j * 60},${-200 + j * 50} L${200 + j * 50},${-150 + j * 50} Z`} fill={j % 2 ? '#e8f2ff' : '#b8c8e0'} stroke="#ffffff" strokeWidth={3} opacity={0.9} />
                  ))}
                </g>
              ))}
            </g>,
          );
        }
        break;
      case 'land':
      case 'dust':
        if (age < 30)
          out.push(
            <g key={k} opacity={1 - age / 30}>
              <ellipse cx={x} cy={GROUND + 4} rx={60 + age * 10} ry={12 + age * 1.4} fill={e.fx === 'land' ? c : '#d8d0c0'} opacity={0.5} />
              {e.fx === 'land' && <Star x={x} y={GROUND - 20} r={200 * (1 - age / 30)} o={0.9} c={c} />}
            </g>,
          );
        break;
      default:
        break;
    }
  });
  return <>{out}</>;
};

/** Ghost afterimages for dodges (Wick Step) — translucent copies left behind. */
const Ghosts: React.FC<{s: SceneData; f: number}> = ({s, f}) => (
  <>
    {s.events
      .filter((e) => e.k === 'fx' && e.fx === 'ghost' && f >= e.f && f < e.f + 22)
      .map((e, i) => (
        <g key={i} opacity={0.45 * (1 - (f - e.f) / 22)}>
          <Actor id={e.who as string} look={s.cast[e.who as string]?.look} pose={GUARD_POSE} t={0} x={e.x as number} y={GROUND} s={FIGHT_SCALE * (s.cast[e.who as string]?.s ?? 1)} face={1} weapon={s.cast[e.who as string]?.weapon} />
        </g>
      ))}
  </>
);

/** Technique name callout in brush lettering. */
const Callout: React.FC<{s: SceneData; f: number}> = ({s, f}) => {
  // the vertical trailer crops the 16:9 frame, so it shows technique names as its own captions
  const hide = React.useContext(HideSystemWindows);
  const m = (s.moves ?? []).filter((x) => x.name && f >= x.f && f < x.f + 80).slice(-1)[0];
  if (!m || hide) return null;
  const a = f - m.f;
  const o = Math.min(1, a / 6) * (1 - clamp((a - 60) / 20, 0, 1));
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 170, textAlign: 'center', opacity: o, transform: `translateX(${(1 - Math.min(1, a / 10)) * 80}px) skewX(-6deg)`}}>
      <span style={{fontFamily: FONT.brush, fontSize: 92, color: '#fff6e0', textShadow: `0 0 24px ${P.amber}, 4px 4px 0 #000, -2px -2px 0 #000`}}>{m.name}</span>
    </div>
  );
};

export const FightScene: React.FC<{s: SceneData}> = ({s}) => {
  const f = useCurrentFrame();
  const g = s.from + f;
  const cf = onTwos(f);
  const t = f / FPS;
  const tc = cf / FPS;
  const cam = fightCam(s, f);
  const crackFx = s.events.find((e) => e.k === 'fx' && e.fx === 'crack');
  const crack = crackFx && f >= crackFx.f ? 1 : 0;
  const thread = s.set.thread;
  const cutFx = s.events.find((e) => e.k === 'fx' && e.fx === 'threadcut');
  const cut = cutFx && f >= cutFx.f ? (f - cutFx.f) / 40 : 0;
  const kindleFx = s.events.find((e) => e.k === 'fx' && e.fx === 'kindle');
  const kindled = kindleFx && f >= kindleFx.f;
  const drain = kindled ? clamp((f - kindleFx!.f) / 200, 0, 0.75) : 0;
  const ids = Object.keys(s.cast);
  const heavy = s.events.filter((e) => e.k === 'fx' && (e.fx === 'heavy' || e.fx === 'blast') && f >= e.f && f < e.f + 3).length > 0;
  const slow = (s.cam ?? []).some((h) => h.m === 'slow' && f >= h.f && f < h.f + h.d);
  const punchLines = (s.cam ?? []).filter((h) => h.m === 'punch' && f >= h.f && f < h.f + 20)[0];
  const ahmei = s.cast.ahmei;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden', filter: heavy ? 'grayscale(1) invert(1) contrast(3) brightness(1.1)' : undefined}}>
      <CameraProvider value={cam}>
        <SetBack set={s.set} t={t} tc={tc} rise={s.set.lanterns ? 1 : 0} drain={drain} crack={crack} cut={cut} />
        {thread && ahmei && (
          <Layer depth={1}>
            <MoonThread t={t} x={ahmei.x} y={GROUND - 260} k={clamp(f / 300 + 0.4, 0, 1)} cut={cut} />
          </Layer>
        )}
        <Layer depth={1}>
          <svg {...svgP}>
            <Ghosts s={s} f={f} />
            {ids.map((id) => {
              const c = s.cast[id];
              const st = fighterState(s, id, cf);
              const pose = {...st.pose};
              const mo = mouthAt(id, g);
              if (mo.talking) pose.mouth = Math.max(pose.mouth * 0.5, mo.m);
              if ((cf + id.length * 53) % 240 < 6) pose.blink = 1;
              const isEel = (c.look ?? id) === 'eel';
              const sc = FIGHT_SCALE * (c.s ?? 1);
              let whip: {x: number; y: number}[] = [];
              const eelP = isEel ? eelMove(st.kind, st.u) : undefined;
              if (isEel && eelP && ['lash', 'swing', 'swing2', 'thrust'].includes(st.kind)) {
                const other = ids.find((o) => o !== id && s.cast[o].fighter !== false)!;
                const os = fighterState(s, other, cf);
                const hand = eelHandWorld(eelP, st.x, GROUND + st.y, sc, st.face);
                const ext = st.u < 0.4 ? 0 : st.u < 0.7 ? (st.u - 0.4) / 0.3 : 1 - (st.u - 0.7) / 0.3;
                whip = whipPoints(hand, {x: os.x - st.face * -40, y: GROUND - 330}, clamp(ext, 0.05, 1), t, 50, -110, 26);
              }
              return (
                <g key={id}>
                  {c.weapon === 'broom' && kindled && <ellipse cx={st.x} cy={GROUND - 280 + st.y} rx={170} ry={300} fill={P.amber} opacity={0.15 + 0.05 * Math.sin(f / 4)} />}
                  <Actor id={id} look={c.look} pose={pose} t={tc} x={st.x} y={GROUND + st.y} s={sc} face={st.face} weapon={c.weapon} glow={kindled && id === 'ren' ? P.amber : undefined} eel={eelP} windAmt={1.2} opacity={c.ghost ? c.ghost * (0.86 + 0.14 * Math.sin(t * 2.3)) : 1} />
                  {whip.length > 1 && <WaterWhip pts={whip} t={t} />}
                </g>
              );
            })}
            <FxView s={s} f={f} cf={cf} />
          </svg>
        </Layer>
        <SetFront set={s.set} t={t} rise={s.set.lanterns ? 1 : 0} drain={drain} />
      </CameraProvider>
      {punchLines && (
        <SpeedLines cx={960} cy={520} f={f} amount={1 - (f - punchLines.f) / 20} inner={260} />
      )}
      {slow && <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 40%, rgba(10,20,60,0.55) 100%)'}} />}
      <Callout s={s} f={f} />
      <Overlays
        s={s}
        f={f}
        st={Object.fromEntries(ids.map((id) => {
          const fs = fighterState(s, id, cf);
          return [id, {x: fs.x, face: fs.face, pose: fs.pose, walking: false}];
        }))}
        cam={cam}
      />
    </AbsoluteFill>
  );
};

export {project};
