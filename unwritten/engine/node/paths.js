import path from 'path';
import { fileURLToPath } from 'url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
export const OUT = path.join(ROOT, 'out');
export const EPISODES = path.join(ROOT, 'episodes');
export const ASSETS = path.join(ROOT, 'assets');
// "3" / "03" -> ep03; non-numeric ids (e.g. "test") are used as-is
export const epName = (ep) => (/^\d+$/.test(String(ep)) ? `ep${String(ep).padStart(2, '0')}` : String(ep));
export const epDir = (ep) => path.join(EPISODES, epName(ep));
export const outDir = (ep) => path.join(OUT, epName(ep));
