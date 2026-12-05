// Emotion presets: what the face does. Called by name from script.json ("angry", "shocked", "smirk", ...).
// brow: inner/outer offsets (+ = up), browL/browR override per side (smirk); eye: openness, squint (lower lid up),
// iris scale (shock = small irises), look (gaze offset); mouth: curve (+ smile), base shape, teeth, asym (smirk);
// extras: blush, sweat, gloom (dark lines over the eyes), tear.

const E = {
  neutral: { brow: [0, 0], eye: 1, mouth: { curve: 0.1, base: 'closed' } },
  happy: { brow: [3, 4], eye: 0.86, squint: 0.3, mouth: { curve: 1, base: 'E' }, blush: 0.5, eyeClosedSmile: false },
  laugh: { brow: [4, 5], eye: 0, closedShape: 'smile', mouth: { curve: 1, base: 'A' }, blush: 0.6 },
  warm: { brow: [3, 2], eye: 0.88, squint: 0.25, mouth: { curve: 0.65, base: 'closed' }, blush: 0.3 },
  angry: { brow: [-10, 5], eye: 0.92, squint: 0.35, mouth: { curve: -0.6, base: 'closed', teeth: true }, iris: 0.9, gloom: 0.2 },
  shout: { brow: [-12, 6], eye: 1.05, mouth: { curve: -0.3, base: 'A', teeth: true }, iris: 0.82 },
  shocked: { brow: [10, 9], eye: 1.18, iris: 0.68, mouth: { curve: -0.2, base: 'O' }, sweat: 1 },
  scared: { brow: [9, 2], eye: 1.1, iris: 0.72, mouth: { curve: -0.5, base: 'I', teeth: true }, sweat: 1, gloom: 0.6 },
  smirk: { browL: [0, 1], browR: [6, 8], eye: 0.72, mouth: { curve: 0.55, base: 'closed', asym: 1 } },
  sad: { brow: [8, -4], eye: 0.8, look: [0, 0.35], mouth: { curve: -0.55, base: 'closed' } },
  serious: { brow: [-4, 1], eye: 0.9, mouth: { curve: -0.1, base: 'closed' } },
  determined: { brow: [-7, 3], eye: 0.95, squint: 0.2, mouth: { curve: -0.05, base: 'closed' } },
  deadpan: { brow: [-1, -1], eye: 0.6, mouth: { curve: -0.05, base: 'closed' } },
  thoughtful: { browL: [-2, 0], browR: [4, 3], eye: 0.82, look: [0.6, -0.4], mouth: { curve: 0, base: 'closed', asym: 0.4 } },
  curious: { browL: [1, 1], browR: [7, 7], eye: 1.05, look: [0.3, 0], mouth: { curve: 0.15, base: 'U' } },
  cold: { brow: [-3, -2], eye: 0.66, iris: 0.92, mouth: { curve: 0.05, base: 'closed' } },
  dread: { brow: [7, -2], eye: 1.02, iris: 0.74, mouth: { curve: -0.4, base: 'closed' }, gloom: 0.8, sweat: 0.6 },
  pain: { brow: [8, -6], eye: 0, closedShape: 'squeeze', mouth: { curve: -0.6, base: 'I', teeth: true }, sweat: 0.8 },
  awe: { brow: [8, 7], eye: 1.12, iris: 1.05, mouth: { curve: 0.1, base: 'O' }, blush: 0.3 },
  embarrassed: { brow: [6, 2], eye: 0.9, look: [-0.5, 0.3], mouth: { curve: -0.1, base: 'U' }, blush: 1, sweat: 0.6 },
  sleep: { brow: [1, 0], eye: 0, closedShape: 'relaxed', mouth: { curve: 0, base: 'closed' } },
};

// synonyms used by the legacy scripts and by writers
const ALIAS = {
  calm: 'neutral', idle: 'neutral', dry: 'deadpan', flat: 'deadpan', smile: 'happy', glad: 'happy', grin: 'happy',
  shock: 'shocked', surprised: 'shocked', panic: 'scared', afraid: 'scared', fear: 'scared', nervous: 'scared',
  mad: 'angry', furious: 'shout', yell: 'shout', suspicious: 'cold', serious_: 'serious', focused: 'determined',
  tender: 'warm', soft: 'warm', proud: 'smirk', teasing: 'smirk', amused: 'smirk', worried: 'sad', tired: 'deadpan',
  hurt: 'pain', wonder: 'awe', blush: 'embarrassed', asleep: 'sleep',
};

export function emotion(name) {
  const k = ALIAS[name] || name;
  return { name: k, ...(E[k] || E.neutral) };
}

export const EMOTIONS = Object.keys(E);
