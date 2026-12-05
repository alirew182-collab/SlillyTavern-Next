#!/usr/bin/env node
// npm run render -- --ep 03 [--scene 5] [--format long|shorts|both] [--force]
// npm run preview -- --ep 03 --scene 5          (540p, every 2nd frame)
// npm run sheet [-- --name Kai]                   (character sheets -> out/sheets)
import fs from 'fs';
import path from 'path';
import { studioPage, closeBrowser, dataUrlToBuffer } from './browser.js';
import { OUT } from './paths.js';
import config from '../../config.js';
import { loadEpisode, timeline } from './plan.js';
import { renderScene, concatEpisode, keyFrameTimes, extractFrames } from './render.js';
import { writeSrt } from './srt.js';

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

const formatsOf = (a) => (a.format === 'both' ? Object.keys(config.formats) : a.format ? String(a.format).split(',') : config.defaultFormats);

async function cmdRender(a, preview = false) {
  if (!a.ep) throw new Error('--ep is required');
  const E = loadEpisode(a.ep);
  const scenes = timeline(E);
  const pick = a.scene ? String(a.scene).split(',').map((s) => parseInt(s, 10) - 1) : scenes.map((_, i) => i);
  const fmts = formatsOf(a);
  console.log(`episode ${E.ep}: ${scenes.length} scene(s), ${scenes.reduce((s, x) => s + x.duration, 0).toFixed(1)} s; ` +
    `formats ${fmts.join(', ')}${preview ? ' (preview)' : ''}`);
  for (const fmt of fmts) {
    for (const si of pick) await renderScene(E, si, fmt, { preview, force: !!a.force });
    if (preview || a.scene) continue;
    const final = concatEpisode(E, fmt, scenes.length);
    console.log(`final [${fmt}] -> ${path.relative(process.cwd(), final)}`);
    const frames = extractFrames(final, keyFrameTimes(E, 6), path.join(E.out, 'frames'), fmt);
    for (const f of frames) console.log(`  key frame ${path.basename(f.f)}  (${f.why})`);
  }
  if (!preview && !a.scene) console.log(`subtitles -> ${path.relative(process.cwd(), writeSrt(E, path.join(E.out, 'subtitles.srt')))}`);
}

// quick single frames without encoding: npm run still -- --ep test --format shorts --t 1.2,3.5
async function cmdStill(a) {
  const E = loadEpisode(a.ep);
  const si = (parseInt(a.scene || 1, 10)) - 1;
  const { compile } = await import('./plan.js');
  const dir = path.join(E.out, 'stills');
  fs.mkdirSync(dir, { recursive: true });
  for (const fmt of formatsOf(a)) {
    const plan = compile(E, si, fmt);
    const page = await studioPage({ width: plan.W, height: plan.H });
    await page.evaluate((p) => window.studio.initScene(p), plan);
    for (const t of String(a.t || '0').split(',').map(Number)) {
      const n = Math.round(t * plan.fps);
      const t0 = Date.now();
      const [u] = await page.evaluate((n) => window.studio.frames(n, 1, 1, 'image/png'), n);
      const f = path.join(dir, `${fmt}_${t.toFixed(2)}.png`);
      fs.writeFileSync(f, dataUrlToBuffer(u));
      console.log(`${f} (${Date.now() - t0} ms)`);
    }
    await page.close();
  }
}

async function cmdSrt(a) {
  const E = loadEpisode(a.ep);
  fs.mkdirSync(E.out, { recursive: true });
  console.log(writeSrt(E, path.join(E.out, 'subtitles.srt')));
}

const a = args(process.argv.slice(2));
const cmd = a._[0];
const table = { sheet: cmdSheet, render: (a) => cmdRender(a, false), preview: (a) => cmdRender(a, true), srt: cmdSrt, still: cmdStill };
if (!table[cmd]) {
  console.error(`unknown command ${cmd}`);
  process.exit(2);
}
try {
  await table[cmd](a);
} finally {
  await closeBrowser();
}
