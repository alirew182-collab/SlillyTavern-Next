// Debug stills from a bundle with one shared browser:
//   node tools/stills.mjs <bundleDir> <compId> <outDir> <frame>[:label] ...
import {openBrowser, renderStill, selectComposition} from '@remotion/renderer';
import path from 'node:path';
import fs from 'node:fs';

const [bundle, comp, outDir, ...frames] = process.argv.slice(2);
fs.mkdirSync(outDir, {recursive: true});
const serveUrl = path.resolve(bundle);
const browserExecutable = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const browser = await openBrowser('chrome', {browserExecutable, chromiumOptions: {gl: 'swiftshader'}});
const composition = await selectComposition({serveUrl, id: comp, puppeteerInstance: browser, browserExecutable});
for (const spec of frames) {
  const [f, label] = spec.split(':');
  const output = path.join(outDir, `${String(f).padStart(6, '0')}${label ? '_' + label : ''}.png`);
  await renderStill({serveUrl, composition, frame: Number(f), output, puppeteerInstance: browser, browserExecutable, scale: 0.5, imageFormat: 'png'});
  console.log('still', output);
}
await browser.close({silent: true});
