// Deterministic randomness: every random value is a pure function of (seed, key, index).
export function hashStr(s) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h >>> 0;
}

export function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export const rng = (key) => mulberry32(hashStr(String(key)));

// stateless: same (key, i) -> same value in [0,1)
export const rand = (key, i = 0) => mulberry32(hashStr(`${key}#${i}`))();

// smooth 1D value noise in [-1,1], deterministic
export function noise1(key, t) {
  const i = Math.floor(t), f = t - i;
  const a = rand(key, i) * 2 - 1, b = rand(key, i + 1) * 2 - 1;
  const u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
}

/** Blink schedule: random interval 2-5 s per character, double-blinks sometimes. Returns 0 open .. 1 closed. */
export function blinkAt(key, t) {
  // walk the schedule from 0 (cheap: intervals are cached per key)
  const sched = blinkAt._c[key] || (blinkAt._c[key] = []);
  let last = sched.length ? sched[sched.length - 1] : 0.6 + rand(key, 999) * 1.5;
  if (!sched.length) sched.push(last);
  while (last < t + 6) {
    const k = sched.length;
    const gap = 2 + rand(key, k) * 3;
    last += rand(key, k + 5000) < 0.15 ? 0.28 : gap;       // 15 %: quick double blink
    sched.push(last);
  }
  // find nearest blink start <= t
  let lo = 0, hi = sched.length - 1;
  while (lo < hi) {
    const m = (lo + hi + 1) >> 1;
    if (sched[m] <= t) lo = m; else hi = m - 1;
  }
  const d = t - sched[lo];
  if (d < 0 || d > 0.2) return 0;
  // close fast (60 ms), hold, open slower (110 ms)
  if (d < 0.06) return d / 0.06;
  if (d < 0.09) return 1;
  return 1 - (d - 0.09) / 0.11;
}
blinkAt._c = {};
