#!/usr/bin/env node
// npm run render -- --ep 03 [--scene 5] [--format long|shorts|both] [--force]
// npm run preview -- --ep 03 --scene 5          (540p, every 2nd frame)
// npm run sheet [-- --name Kai]                   (character sheets -> out/sheets)
import fs from 'fs';
import path from 'path';
import { studioPage, closeBrowser, dataUrlToBuffer } from './browser.js';
import { OUT } from './paths.js';

function args(argv) {
  const a = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const k = argv[i].slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
      a[k] = v;
    } else a._.push(argv[i]);
  }
  return a;
}

async function cmdSheet(a) {
  const page = await studioPage();
  const names = a.name ? String(a.name).split(',') : await page.evaluate(() => window.studio.cast());
  const dir = path.join(OUT, 'sheets');
  fs.mkdirSync(dir, { recursive: true });
  for (const n of names) {
    const t0 = Date.now();
    const url = await page.evaluate((n) => window.studio.renderSheet(n), n);
    const f = path.join(dir, `${n}.png`);
    fs.writeFileSync(f, dataUrlToBuffer(url));
    console.log(`sheet ${n} -> ${f} (${Date.now() - t0} ms)`);
  }
  await page.close();
}

const a = args(process.argv.slice(2));
const cmd = a._[0];
const table = { sheet: cmdSheet };
if (!table[cmd]) {
  console.error(`unknown command ${cmd}`);
  process.exit(2);
}
try {
  await table[cmd](a);
} finally {
  await closeBrowser();
}
