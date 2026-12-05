// Headless Chromium with the project served from a virtual origin (ES modules need http, not file://).
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { ROOT } from './paths.js';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const ORIGIN = 'http://studio.local';
const TYPES = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.ttf': 'font/ttf',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.css': 'text/css', '.svg': 'image/svg+xml' };

let _browser = null;
export async function browser() {
  if (!_browser) {
    _browser = await chromium.launch({ args: ['--disable-gpu', '--disable-dev-shm-usage', '--js-flags=--max-old-space-size=2048'] });
  }
  return _browser;
}

export async function closeBrowser() {
  if (_browser) await _browser.close();
  _browser = null;
}

/** New page with the studio loaded; caller must close it (we close pages between scenes to keep memory flat). */
export async function studioPage({ width = 1920, height = 1080 } = {}) {
  const b = await browser();
  const page = await b.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => console.error('[page error]', e.message));
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.error('[page]', m.text()); });
  await page.route(`${ORIGIN}/**`, async (route) => {
    const u = new URL(route.request().url());
    const p = path.join(ROOT, decodeURIComponent(u.pathname));
    if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) return route.fulfill({ status: 404, body: 'not found' });
    route.fulfill({ status: 200, body: fs.readFileSync(p), headers: { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream',
      'cache-control': 'no-store' } });
  });
  await page.goto(`${ORIGIN}/engine/page.html`);
  await page.waitForFunction(() => window.studioReady === true, null, { timeout: 30000 });
  return page;
}

export const dataUrlToBuffer = (u) => Buffer.from(u.slice(u.indexOf(',') + 1), 'base64');
