// Subtitles from script.json timing (the same timeline the renderer uses) -> .srt
import fs from 'fs';
import { timeline } from './plan.js';

const ts = (t) => {
  const ms = Math.max(0, Math.round(t * 1000));
  const h = Math.floor(ms / 3600000), m = Math.floor((ms % 3600000) / 60000), s = Math.floor((ms % 60000) / 1000);
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(ms % 1000).padStart(3, '0')}`;
};

export function writeSrt(E, file, { names = true } = {}) {
  let off = 0, i = 0;
  const out = [];
  for (const sc of timeline(E)) {
    for (const sh of sc.shots) {
      if (!sh.line?.text) continue;
      i++;
      const text = names && sh.line.speaker ? `${sh.line.speaker}: ${sh.line.text}` : sh.line.text;
      out.push(`${i}\n${ts(off + sh.line.start)} --> ${ts(off + sh.line.end + 0.25)}\n${text}\n`);
    }
    off += sc.duration;
  }
  fs.writeFileSync(file, out.join('\n'));
  return file;
}
