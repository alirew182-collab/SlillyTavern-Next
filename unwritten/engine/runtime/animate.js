// Character performance over time. Pure functions of (plan, frame): seekable and deterministic.
//  - characters animate on twos (time quantised to 2-frame steps); camera / fx stay on ones
//  - pose changes: anticipation dip -> eased move -> overshoot -> settle (never linear)
//  - blinks every 2-5 s (+ a forced blink on every emotion change), breathing and hair sway come from the rig
//  - lip-sync: per-frame amplitude + zero-crossing rate of the line's audio -> visemes (closed A I U E O)
//  - listeners look at the speaker; the speaker's head bobs on stressed syllables
import { pose as poseOf, blendPose } from './rig/poses.js';
import { blinkAt, noise1 } from './rand.js';
import { clamp } from './draw.js';
import { emotion } from './rig/emotions.js';

const MOVE = 0.42;          // seconds for a pose change
const BLINK_ON_CHANGE = 0.17;

// anticipation (small move the wrong way) + back-out overshoot
export function antic(u) {
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  if (u < 0.22) return -0.09 * Math.sin((u / 0.22) * Math.PI / 2);
  const k = (u - 0.22) / 0.78, s = 1.9;
  const b = 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);
  return -0.09 + 1.09 * b;
}

/** Per-character keyframes from shots (+ in-shot beats). Times are absolute seconds. */
export function buildTimeline(plan) {
  const tl = {};
  for (const name of Object.keys(plan.blocking)) {
    const keys = [];
    let last = { pose: 'idle', emotion: 'neutral' };
    for (const sh of plan.shots) {
      const c = sh.chars?.[name];
      const k = { t: sh.start, pose: c?.pose || last.pose, emotion: c?.emotion || last.emotion, turn: c?.turn, look: c?.look };
      // hold the pose across a cut if it did not change; a changed pose starts moving slightly before the cut
      keys.push(k);
      last = k;
      for (const b of c?.beats || []) {
        const kb = { t: sh.start + b.at, pose: b.pose || last.pose, emotion: b.emotion || last.emotion, turn: b.turn ?? k.turn, look: b.look };
        keys.push(kb);
        last = kb;
      }
    }
    keys.sort((a, b) => a.t - b.t);
    tl[name] = keys;
  }
  return tl;
}

export function viseme(a, z) {
  if (a < 0.14) return 'closed';
  if (a > 0.62) return z < 650 ? 'O' : z > 1500 ? 'E' : 'A';
  if (a > 0.36) return z < 650 ? 'O' : z > 1500 ? 'E' : 'A';
  return z > 1900 ? 'I' : 'U';
}

function envAt(line, tc, fps) {
  if (!line || !line.env) return null;
  const i = Math.round((tc - line.audioStart) * fps);
  if (i < 0 || i >= line.env.amp.length) return null;
  return { a: line.env.amp[i], z: line.env.zcr[i], i };
}

/** Full draw state for `name` at frame n. */
export function charState(plan, tl, name, n, shot) {
  const fps = plan.fps;
  const tc = Math.floor(n / 2) * 2 / fps;            // on twos
  const keys = tl[name];
  let k = 0;
  while (k + 1 < keys.length && keys[k + 1].t <= tc + 1e-6) k++;
  const cur = keys[k], prev = keys[Math.max(0, k - 1)];
  const since = tc - cur.t;
  let P = poseOf(cur.pose);
  let lag = 0;
  if (k > 0 && prev.pose !== cur.pose && since < MOVE) {
    const u = clamp(since / MOVE, 0, 1);
    P = blendPose(poseOf(prev.pose), P, antic(u));
    lag = Math.sin(Math.PI * u) * 0.09;
  } else if (k > 0 && prev.pose !== cur.pose && since < MOVE + 0.3) {
    lag = -Math.sin(Math.PI * (since - MOVE) / 0.3) * 0.03;   // hair settles after the stop
  }
  const B = plan.blocking[name];
  const line = shot.line;
  const speaking = line && line.speaker === name;
  const e = speaking ? envAt(line, tc, fps) : null;
  const mouth = e ? viseme(e.a, e.z) : 'closed';
  // blink: schedule + forced blink on emotion change
  let blink = blinkAt(name, tc);
  if (k > 0 && prev.emotion !== cur.emotion && since < BLINK_ON_CHANGE) blink = Math.max(blink, since < 0.07 ? 1 : 0.5);
  // head: speaker bobs on loud syllables, everyone has a tiny idle drift
  let nod = 0, headTilt = noise1(`ht${name}`, tc * 0.3) * 1.5;
  if (e) {
    const prevA = envAt(line, tc - 2 / fps, fps)?.a ?? 0;
    nod = clamp(e.a - prevA, -0.4, 0.6) * 5 + e.a * 1.2;
    headTilt += noise1(`talk${name}`, tc * 0.9) * 2.2;
  }
  const look = cur.look || emotion(cur.emotion).look || (speaking ? [0.22, 0.02] : [0.32, 0.04]);
  return {
    pose: P, emotion: cur.emotion, turn: cur.turn ?? B.turn ?? 0.8, blink, mouth, talking: !!e,
    look, time: tc, energy: speaking ? 1.25 : 1, nod, headTilt, hairLag: lag,
  };
}
