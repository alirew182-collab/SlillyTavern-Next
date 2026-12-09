import {Easing, interpolate} from 'remotion';

export const FPS = 60;
/** Character drawings are held for 5 frames at 60 fps = 12 drawings per second ("on twos" of 24 fps). */
export const TWOS = 5;
export const onTwos = (f: number, hold = TWOS) => Math.floor(f / hold) * hold;

export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

const CL = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const EASE = Easing.inOut(Easing.cubic);
export const OUT = Easing.out(Easing.cubic);
export const IN = Easing.in(Easing.cubic);
export const BACK = Easing.out(Easing.back(1.8));

/** Keyframe track: frames[] → values[], clamped, one easing for every segment. */
export const track = (f: number, frames: number[], values: number[], easing = EASE) =>
  interpolate(f, frames, values, {...CL, easing});

export const ramp = (f: number, a: number, b: number, easing = EASE) => track(f, [a, b], [0, 1], easing);

/** Deterministic hash → [0,1). */
export const rand = (seed: number) => {
  const x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

/** Smooth 1D value noise in [-1,1]. */
export const noise1 = (t: number, seed = 0) => {
  const i = Math.floor(t);
  const fr = t - i;
  const u = fr * fr * (3 - 2 * fr);
  return lerp(rand(i + seed * 101.7), rand(i + 1 + seed * 101.7), u) * 2 - 1;
};

/** Wind: layered sines + slow gusts. t in seconds. Returns roughly [-1.3, 1.3]. */
export const wind = (t: number, phase = 0, gust = 1) =>
  Math.sin(t * 2.3 + phase) * 0.55 +
  Math.sin(t * 4.1 + phase * 1.7) * 0.25 +
  noise1(t * 0.7 + phase * 0.13, 3) * 0.5 * gust;

/** Damped spring response to a step at frame `at` (0 → 1 with overshoot). */
export const springStep = (f: number, at: number, stiffness = 14, damping = 0.18) => {
  const t = (f - at) / FPS;
  if (t <= 0) return 0;
  return 1 - Math.exp(-damping * stiffness * t) * Math.cos(stiffness * t);
};

/** Camera shake impulse that decays; returns {x,y,r}. */
export const shake = (f: number, at: number, power = 30, dur = 24) => {
  const k = f - at;
  if (k < 0 || k > dur) return {x: 0, y: 0, r: 0};
  const d = Math.pow(1 - k / dur, 2);
  return {
    x: (rand(k * 3.1 + at) * 2 - 1) * power * d,
    y: (rand(k * 7.7 + at) * 2 - 1) * power * d,
    r: (rand(k * 1.3 + at) * 2 - 1) * power * 0.03 * d,
  };
};

export const sumShake = (...s: {x: number; y: number; r: number}[]) =>
  s.reduce((a, b) => ({x: a.x + b.x, y: a.y + b.y, r: a.r + b.r}), {x: 0, y: 0, r: 0});

export const deg = (r: number) => (r * 180) / Math.PI;
export const rad = (d: number) => (d * Math.PI) / 180;
