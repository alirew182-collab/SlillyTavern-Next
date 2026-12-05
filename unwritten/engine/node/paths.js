import path from 'path';
import { fileURLToPath } from 'url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
export const OUT = path.join(ROOT, 'out');
export const EPISODES = path.join(ROOT, 'episodes');
export const ASSETS = path.join(ROOT, 'assets');
export const epDir = (ep) => path.join(EPISODES, `ep${String(ep).padStart(2, '0')}`);
export const outDir = (ep) => path.join(OUT, `ep${String(ep).padStart(2, '0')}`);
