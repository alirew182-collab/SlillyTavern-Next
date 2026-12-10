import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Cam, CameraProvider, Layer} from '../lib/Camera';
import {clamp, EASE, FPS, lerp, noise1, onTwos, rand} from '../lib/anim';
import {LampTag, SystemWindow} from '../fx/SystemUI';
import {Actor, ACT, FullPose, GUARD_POSE, mix} from './Actor';
import {IDLE} from '../chars/Person';
import {SetBack, SetFront, SetSpec} from './Sets';
import {Insert} from './Inserts';
import {EEL_IDLE} from '../chars/Eel';
import {Line, LINES as LINES6} from '../gen/ep6_lines';

/** The dialogue timeline of the episode being rendered (mouth flaps, who is speaking).
 *  Each episode's root composition calls setActiveLines() before its scenes render. */
let LINES: Line[] = LINES6;
export const setActiveLines = (l: Line[]) => {
  LINES = l;
};

export type CastSpec = {x: number; face?: number; s?: number; look?: string; weapon?: string; pose?: string; fighter?: boolean; ghost?: number};
export type Ev = {k: string; f: number; [key: string]: unknown};
export type SceneData = {id: string; kind: string; from: number; to: number; set: SetSpec; cast: Record<string, CastSpec>; events: Ev[]; shots: Shot[]; moves?: Move[]; cam?: CamHint[]};
export type Shot = {type: string; from: number; to: number; who?: string; other?: string; what?: string};
export type Move = {a: string; k: string; f: number; d: number; x0: number; x1: number; h: number; face: number; name?: string};
export type CamHint = {m: string; f: number; d: number; who?: string};

export const GROUND = 900;
export const TALK_SCALE = 0.8;
const SPK: Record<string, string> = {SuQing: 'suqing', QiaoBai: 'qiao', AhMei: 'ahmei', YinYu: 'yinyu'};
export const speakerKey = (s: string) => SPK[s] ?? s.toLowerCase();

/** Mouth openness for a cast member at global frame g (on twos), from the voice envelope. */
export const mouthAt = (who: string, g: number) => {
  const cf = onTwos(g);
  const l = LINES.find((x) => speakerKey(x.speaker) === who && cf >= x.from && cf < x.to);
  if (!l) return {m: 0, talking: false};
  const v = l.mouth[Math.floor((cf - l.from) / 5)] ?? 0;
  return {m: v === 2 ? 0.75 : v === 1 ? 0.35 : 0, talking: true};
};

export const currentSpeaker = (g: number) => {
  const l = LINES.find((x) => g >= x.from && g < x.to);
  return l ? speakerKey(l.speaker) : undefined;
};

/** Project a point on the action plane (depth 1) to the screen. */
export const project = (cam: Cam, x: number, y: number, d = 1) => {
  const s = 1 + (cam.zoom - 1) * d;
  return {x: 960 + (x - 960 - cam.x * d) * s, y: 540 + (y - 540 - cam.y * d) * s};
};
/** Camera that puts world point (px,py) at screen (sx,sy) with the given zoom. */
export const aim = (px: number, py: number, zoom: number, sx = 960, sy = 540): Cam => ({x: px - 960 - (sx - 960) / zoom, y: py - 540 - (sy - 540) / zoom, zoom, rot: 0});

type ActorState = {x: number; face: number; pose: FullPose; walking: boolean};

/** Resolve each cast member's state at scene frame f from the act events (on twos). */
export const actorStates = (cast: Record<string, CastSpec>, events: Ev[], f: number, g0: number): Record<string, ActorState> => {
  const out: Record<string, ActorState> = {};
  const spk = currentSpeaker(g0 + f);
  for (const [id, c] of Object.entries(cast)) {
    let x = c.x;
    let face = c.face ?? 1;
    let act = c.pose ?? 'idle';
    let prevAct = act;
    let actF = -999;
    let walking = false;
    let explicitFace = false;
    for (const e of events) {
      if (e.k !== 'act' || e.who !== id || e.f > f) continue;
      const a = e.a as string;
      if (e.x !== undefined) {
        // walk from x to e.x at ~340 px/s
        const tx = e.x as number;
        const dur = Math.max(20, (Math.abs(tx - x) / 340) * FPS) * (a === 'run' ? 0.45 : 1);
        const u = clamp((f - e.f) / dur, 0, 1);
        if (u < 1) {
          walking = true;
          face = tx > x ? 1 : -1;
          explicitFace = true;
        }
        x = lerp(x, tx, u);
        if (u >= 1) act = 'idle';
        continue;
      }
      if (e.face !== undefined) {
        face = e.face as number;
        explicitFace = true;
      }
      if (a === 'turn') continue;
      prevAct = act;
      act = a;
      actF = e.f;
    }
    // listeners turn toward whoever is talking (unless they are busy with a desk / wall / sleep)
    if (!explicitFace && spk && spk !== id && cast[spk] && !['sleep', 'sleep_bed', 'desk', 'wall', 'kneel', 'palm', 'dissolve'].includes(act)) {
      const sx = cast[spk].x;
      if (Math.abs(sx - x) > 40) face = sx > x ? 1 : -1;
    }
    const k = clamp((f - actF) / 10, 0, 1);
    const fromP = {...GUARD_POSE, ...IDLE, grip: 0, rot: 0, dy: 0, ...(ACT[prevAct] ?? {})} as FullPose;
    const toP = {...GUARD_POSE, ...IDLE, grip: 0, rot: 0, dy: 0, ...(ACT[act] ?? {})} as FullPose;
    const pose = mix(fromP, toP, EASE(k));
    pose.stance = 0;
    out[id] = {x, face, pose, walking};
  }
  return out;
};

/** Living details: breathing, blinks, mouth flaps, small talk gestures, walk bob. */
export const livePose = (id: string, st: ActorState, g: number, cf: number, act?: string): FullPose => {
  const p = {...st.pose};
  const {m, talking} = mouthAt(id, g);
  if (p.mouth < 0.3) p.mouth = m;
  const seed = rand(id.length * 7.7 + id.charCodeAt(0)) * 300;
  if ((cf + seed) % 260 < 7 && p.blink < 1) p.blink = 1;
  if (talking) {
    const n = noise1(cf / 40 + seed);
    p.headTilt += n * 4 + m * 2;
    p.lean += n * 2;
    if (!act || act === 'idle') {
      p.armN = [p.armN[0] + Math.max(0, n) * 34, p.armN[1] + Math.max(0, n) * 30];
      if (n > 0.35) p.handN = 'palm';
    }
    p.brow = p.brow * 0.7 + noise1(cf / 30 + seed * 2) * 0.25;
  } else {
    p.look = p.look + noise1(cf / 90 + seed) * 0.2;
  }
  if (st.walking) {
    const ph = (cf / FPS) * 9;
    p.stance = 0.4 + Math.sin(ph) * 0.4;
    p.dy += -Math.abs(Math.sin(ph)) * 10;
    p.armN = [p.armN[0] + Math.sin(ph) * 16, p.armN[1]];
    p.armF = [p.armF[0] - Math.sin(ph) * 16, p.armF[1]];
    p.lean += 4;
  }
  return p;
};

const headY = (s: number) => GROUND - 560 * s;

/** Shot → camera. Every shot also drifts / pushes a little so nothing is ever a still. */
export const shotCam = (shot: Shot | undefined, f: number, st: Record<string, ActorState>, cast: Record<string, CastSpec>, seed: number): Cam => {
  const ids = Object.keys(st);
  const sOf = (id: string) => TALK_SCALE * (cast[id]?.s ?? 1) * (cast[id]?.look === 'eel' ? 1 : 1);
  const mid = ids.length ? ids.reduce((a, id) => a + st[id].x, 0) / ids.length : 960;
  if (!shot) return aim(mid, 600, 1, 960, 600);
  const k = clamp((f - shot.from) / Math.max(1, shot.to - shot.from), 0, 1);
  const dir = rand(seed) > 0.5 ? 1 : -1;
  const sway = Math.sin(f / 90 + seed) * 0.4;
  const who = shot.who && st[shot.who] ? shot.who : undefined;
  const other = shot.other && st[shot.other] ? shot.other : undefined;
  let c: Cam;
  switch (shot.type) {
    case 'establish':
      c = aim(mid + lerp(-260, 120, EASE(k)), 520, lerp(0.94, 1.0, k), 960, 560);
      break;
    case 'drift':
      c = aim(mid + dir * lerp(-140, 140, k), 560, 1.16 + k * 0.04, 960, 560);
      break;
    case 'mcu':
    case 'react':
    case 'cu': {
      const id = who ?? ids[0];
      if (!id) return aim(960, 540, 1);
      const s = sOf(id);
      const z = shot.type === 'cu' ? 2.5 : shot.type === 'react' ? 1.9 : 1.75;
      const facing = st[id].face;
      const hx = st[id].x + 4 * s * facing;
      const hy = headY(s) + st[id].pose.dy * s + st[id].pose.crouch * 46 * s + (shot.type === 'cu' ? 40 : 120) * s;
      c = aim(hx, hy, z * (1 + k * 0.035), 960 - facing * (shot.type === 'cu' ? 120 : 220), shot.type === 'cu' ? 520 : 470);
      break;
    }
    case 'two':
    case 'ots': {
      const a = who ?? ids[0];
      const b = other ?? ids.find((i) => i !== a) ?? a;
      if (!a) return aim(960, 540, 1);
      const xa = st[a].x;
      const xb = st[b].x;
      const span = Math.abs(xa - xb) + 520;
      let z = clamp(1700 / span, 1.05, 1.8);
      let cx = (xa + xb) / 2;
      if (shot.type === 'ots') {
        z = clamp(z * 1.25, 1.3, 2.1);
        cx = lerp(xb, xa, 0.62);
      }
      const s = Math.max(sOf(a), sOf(b));
      c = aim(cx + dir * k * 30, headY(s) + 200 * s, z * (1 + k * 0.03), 960, 500);
      break;
    }
    default: // wide
      c = aim(mid + dir * (k - 0.5) * 80, 600, 1.0 + k * 0.03, 960, 600);
  }
  c.rot = sway;
  return c;
};

export const TalkScene: React.FC<{s: SceneData}> = ({s}) => {
  const f = useCurrentFrame();
  const g = s.from + f;
  const cf = onTwos(f);
  const t = f / FPS;
  const tc = cf / FPS;
  const shot = s.shots.find((x) => f >= x.from && f < x.to) ?? s.shots[s.shots.length - 1];
  if (shot && shot.type === 'insert') {
    return (
      <AbsoluteFill>
        <Insert what={shot.what ?? ''} age={f - shot.from} dur={shot.to - shot.from} />
        <Overlays s={s} f={f} st={{}} cam={aim(960, 540, 1)} />
      </AbsoluteFill>
    );
  }
  const st = actorStates(s.cast, s.events, cf, s.from);
  const cam = shotCam(shot, f, st, s.cast, s.shots.indexOf(shot!) * 3.1 + s.id.length);
  const lanternRise = s.set.lanterns ? clamp((g - s.from) / 600 + (s.id === 'rite' ? 0 : 1), 0, 1) : 0;
  const deskX = s.cast.suqing ? s.cast.suqing.x : 1180;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <CameraProvider value={cam}>
        <SetBack set={s.set} t={t} tc={tc} rise={lanternRise} />
        <Layer depth={1}>
          <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{overflow: 'visible'}}>
            {s.set.thread && <g />}
            {Object.entries(s.cast).map(([id, c]) => {
              const a = st[id];
              const act = s.events.filter((e) => e.k === 'act' && e.who === id && e.f <= cf && !('x' in e)).slice(-1)[0]?.a as string | undefined;
              const pose = livePose(id, a, g, cf, act ?? c.pose);
              const dissolve = act === 'dissolve' ? clamp(1 - (cf - (s.events.find((e) => e.a === 'dissolve')?.f ?? 0)) / 60, 0, 1) : 1;
              const eel = (c.look ?? id) === 'eel' ? {...EEL_IDLE, kneel: 1, crouch: 0.2, palmOpen: act === 'palm', mark: act === 'palm' ? 1 : 0, maskCrack: 0.8, rise: dissolve, armF: act === 'palm' ? ([96, 20] as [number, number]) : EEL_IDLE.armF} : undefined;
              return (
                <Actor
                  key={id}
                  id={id}
                  look={c.look}
                  pose={pose}
                  t={tc}
                  x={a.x}
                  y={GROUND}
                  s={TALK_SCALE * (c.s ?? 1)}
                  face={a.face}
                  weapon={c.weapon && !(c.weapon === 'broom' && act === 'place_broom' && cf > 0) ? c.weapon : undefined}
                  eel={eel}
                  windAmt={s.set.kind === 'cliff' ? 1.4 : 0.8}
                  opacity={c.ghost ? c.ghost * (0.86 + 0.14 * Math.sin(t * 2.3)) : 1}
                />
              );
            })}
          </svg>
        </Layer>
        <SetFront set={s.set} t={t} rise={lanternRise} deskX={deskX} />
      </CameraProvider>
      <Overlays s={s} f={f} st={st} cam={cam} />
    </AbsoluteFill>
  );
};

/** Set by the vertical trailer: System windows sit outside its 9:16 crop, and their text is already the trailer's subtitle. */
export const HideSystemWindows = React.createContext(false);
/** Set by thumbnails: Life Lamp tags would collide with the big text (the badge repeats them anyway). */
export const HideLampTags = React.createContext(false);

/** System windows + Life Lamp tags of a scene (screen space). */
export const Overlays: React.FC<{s: SceneData; f: number; st: Record<string, ActorState>; cam: Cam}> = ({s, f, st, cam}) => {
  const hideSys = React.useContext(HideSystemWindows);
  const hideLamp = React.useContext(HideLampTags);
  return (
  <>
    {s.events
      .filter((e) => e.k === 'sys' && !hideSys && f >= e.f && f < e.f + (e.d as number))
      .map((e, i) => (
        <SystemWindow key={`s${i}`} title={e.title as string} lines={e.lines as string[]} age={f - e.f} dur={e.d as number} glitch={e.glitch as boolean} theme={e.theme as string | undefined} x={1380} y={230} w={820} scale={0.9} />
      ))}
    {s.events
      .filter((e) => e.k === 'lamp' && !hideLamp && f >= e.f && f < e.f + (e.d as number))
      .map((e, i) => {
        const who = e.who as string;
        const a = st[who];
        const sc = TALK_SCALE * (s.cast[who]?.s ?? 1);
        const p = a ? project(cam, a.x, GROUND - 700 * sc + a.pose.dy * sc) : {x: 960, y: 200};
        return <LampTag key={`l${i}`} name={e.name as string} oil={e.oil as string} age={f - e.f} dur={e.d as number} x={clamp(p.x, 260, 1660)} y={clamp(p.y, 150, 700)} red={e.red as boolean} />;
      })}
  </>
  );
};
