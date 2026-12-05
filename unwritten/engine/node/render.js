// Scene renderer: compiled plan -> headless Chromium canvas -> JPEG frames streamed through a pipe into
// ffmpeg (no PNG sequences on disk) -> H.264 + AAC. Finished scenes are skipped by hash (resumable).
import fs from 'fs';
import path from 'path';
import { spawn, execFileSync } from 'child_process';
import config from '../../config.js';
import { studioPage, dataUrlToBuffer } from './browser.js';
import { compile, sceneHash, timeline } from './plan.js';
import { sceneMix, loudnormFilter } from './audio.js';

const pad2 = (n) => String(n).padStart(2, '0');

export function sceneFile(E, si, fmt, preview) {
  const name = `scene_${pad2(si + 1)}`;
  if (preview) return path.join(E.out, 'preview', `${name}_${fmt}.mp4`);
  return fmt === 'long' ? path.join(E.out, `${name}.mp4`) : path.join(E.out, fmt, `${name}.mp4`);
}

function encoder(out, fps, audio) {
  const V = config.video, A = config.audio;
  const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(fps), '-i', '-',
    '-i', audio, '-map', '0:v', '-map', '1:a',
    '-c:v', V.codec, '-preset', V.preset, '-crf', String(V.crf), '-pix_fmt', V.pix, '-r', String(fps),
    '-af', loudnormFilter(), '-c:a', A.codec, '-b:a', A.bitrate, '-ar', String(A.rate),
    '-shortest', '-movflags', '+faststart', out];
  const p = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'inherit'] });
  const done = new Promise((res, rej) => p.on('close', (c) => (c === 0 ? res() : rej(new Error(`ffmpeg exited ${c}`)))));
  return { p, done };
}

const write = (stream, buf) => new Promise((res) => (stream.write(buf) ? res() : stream.once('drain', res)));

export async function renderScene(E, si, fmt, { preview = false, force = false, log = console.log } = {}) {
  const out = sceneFile(E, si, fmt, preview);
  const hashFile = `${out}.hash`;
  const hash = sceneHash(E, si, fmt, preview);
  if (!force && fs.existsSync(out) && fs.existsSync(hashFile) && fs.readFileSync(hashFile, 'utf8') === hash) {
    log(`  scene ${si + 1} [${fmt}${preview ? ' preview' : ''}] up to date, skipped`);
    return { out, skipped: true };
  }
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const plan = compile(E, si, fmt, { preview });
  const step = preview ? config.preview.step : 1;
  const fpsOut = plan.fps / step;
  const cache = path.join(E.out, 'cache');
  fs.mkdirSync(cache, { recursive: true });
  const mix = sceneMix(plan, path.join(cache, `scene_${pad2(si + 1)}.wav`));
  const t0 = Date.now();
  const page = await studioPage({ width: plan.W, height: plan.H });
  try {
    await page.evaluate((p) => window.studio.initScene(p), plan);
    const enc = encoder(out, fpsOut, mix);
    const total = Math.ceil(plan.frames / step);
    const batch = 6;
    for (let i = 0; i < total; i += batch) {
      const cnt = Math.min(batch, total - i);
      const urls = await page.evaluate(([a, c, s, q]) => window.studio.frames(a, c, s, 'image/jpeg', q),
        [i * step, cnt, step, config.video.jpegQuality]);
      for (const u of urls) await write(enc.p.stdin, dataUrlToBuffer(u));
      if (i % 60 === 0) log(`  scene ${si + 1} [${fmt}] frame ${i}/${total}`);
    }
    enc.p.stdin.end();
    await enc.done;
  } finally {
    await page.close();             // fresh page per scene keeps memory flat on long episodes
  }
  fs.writeFileSync(hashFile, hash);
  log(`  scene ${si + 1} [${fmt}${preview ? ' preview' : ''}] -> ${path.relative(process.cwd(), out)} ` +
    `(${plan.frames} frames, ${plan.duration.toFixed(2)} s, ${((Date.now() - t0) / 1000).toFixed(1)} s render)`);
  return { out, plan };
}

/** Join scene files without re-encoding video; audio is re-normalised over the whole episode. */
export function concatEpisode(E, fmt, nScenes) {
  const files = [];
  for (let si = 0; si < nScenes; si++) files.push(sceneFile(E, si, fmt, false));
  const list = path.join(E.out, 'cache', `concat_${fmt}.txt`);
  fs.writeFileSync(list, files.map((f) => `file '${f.replace(/'/g, "'\\''")}'`).join('\n'));
  const mixes = Array.from({ length: nScenes }, (_, i) => path.join(E.out, 'cache', `scene_${pad2(i + 1)}.wav`));
  const alist = path.join(E.out, 'cache', `concat_audio.txt`);
  fs.writeFileSync(alist, mixes.map((f) => `file '${f}'`).join('\n'));
  const final = fmt === 'long' ? path.join(E.out, 'final.mp4') : path.join(E.out, `final_${fmt}.mp4`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-f', 'concat', '-safe', '0', '-i', alist,
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', loudnormFilter(), '-c:a', config.audio.codec, '-b:a', config.audio.bitrate,
    '-ar', String(config.audio.rate), '-movflags', '+faststart', final], { stdio: ['ignore', 'ignore', 'inherit'] });
  return final;
}

/** Key frames for review: one per shot (at 40%), plus every fx/transition peak; at most `max`. */
export function keyFrameTimes(E, max = 6) {
  const out = [];
  let off = 0;
  for (const sc of timeline(E)) {
    for (const [k, sh] of sc.shots.entries()) {
      out.push({ t: off + sh.start + (sh.end - sh.start) * 0.4, why: `${sc.id}/${sh.id} ${sh.camera?.framing || ''}` });
      if (k === sc.shots.length - 1) out.push({ t: off + sh.start + (sh.end - sh.start) * 0.85, why: `${sc.id}/${sh.id} end` });
      const hit = (sh.fx || []).find((f) => ['impactFrame', 'zoomPunch', 'shake'].includes(f.type));
      if (hit) out.push({ t: off + sh.start + hit.at + 0.08, why: `${sh.id} hit` });
      if (sh.transition && sc.shots[k + 1]) out.push({ t: off + sc.shots[k + 1].start + sh.transition.dur * 0.45, why: `${sh.id} ${sh.transition.type}` });
    }
    off += sc.duration;
  }
  out.sort((a, b) => a.t - b.t);
  if (out.length <= max) return out;
  return Array.from({ length: max }, (_, i) => out[Math.round((i * (out.length - 1)) / (max - 1))]);
}

export function extractFrames(video, times, dir, prefix) {
  fs.mkdirSync(dir, { recursive: true });
  return times.map(({ t, why }, i) => {
    const f = path.join(dir, `${prefix}_${pad2(i + 1)}_${t.toFixed(2)}s.png`);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', t.toFixed(3), '-i', video, '-frames:v', '1', f]);
    return { f, t, why };
  });
}
