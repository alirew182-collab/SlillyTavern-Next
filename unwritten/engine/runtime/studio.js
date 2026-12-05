// Browser entry point. The Node renderer drives everything through these functions (page.evaluate).
import { castOf, CAST } from '/characters/index.js';
import { sheet } from './sheet.js';

const canvas = () => document.getElementById('c');

export function cast() { return Object.keys(CAST); }

export function renderSheet(name) {
  const def = castOf(name);
  if (!def) throw new Error(`unknown character ${name}`);
  sheet(canvas(), def);
  return canvas().toDataURL('image/png');
}
