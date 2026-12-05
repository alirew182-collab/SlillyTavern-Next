// Browser entry point. The Node renderer drives everything through these functions (page.evaluate).
import { castOf, CAST } from '/characters/index.js';
import { sheet } from './sheet.js';
import * as scene from './scene.js';

const canvas = () => document.getElementById('c');

export function cast() { return Object.keys(CAST); }

export function renderSheet(name) {
  const def = castOf(name);
  if (!def) throw new Error(`unknown character ${name}`);
  sheet(canvas(), def);
  return canvas().toDataURL('image/png');
}

export async function initScene(plan) { return scene.init(plan, canvas()); }

/** Render frames [n0, n0+count) with stride; returns JPEG (or PNG) data URLs. */
export function frames(n0, count, step = 1, type = 'image/jpeg', q = 0.93) {
  const out = [];
  for (let i = 0; i < count; i++) {
    scene.frame(n0 + i * step);
    out.push(canvas().toDataURL(type, q));
  }
  return out;
}
