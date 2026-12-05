// script.json -> compiled scene plans. Shot length comes from the line's audio (lead + audio + pad), fx and
// beats become absolute times, and every line gets a per-frame lip-sync envelope (RMS + zero-crossing rate).
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { execFileSync } from 'child_process';
import config from '../../config.js';
import { ROOT, epDir, outDir } from './paths.js';

export function probeDuration(file) {
  const out = execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', file]).toString().trim();
  return parseFloat(out);
}

/** Per-video-frame amplitude (0..1, normalised to the line's 95th percentile) and zero-crossing rate (Hz). */
export function envelope(file, fps, cacheDir) {
  const st = fs.statSync(file);
  const key = crypto.createHash('sha1').update(`${file}:${st.size}:${st.mtimeMs}:${fps}`).digest('hex').slice(0, 16);
  const cf = path.join(cacheDir, `env_${key}.json`);
  if (fs.existsSync(cf)) return JSON.parse(fs.readFileSync(cf, 'utf8'));
  const SR = 48000;
  const buf = execFileSync('ffmpeg', ['-v', 'error', '-i', file, '-ac', '1', '-ar', String(SR), '-f', 'f32le', '-'], { maxBuffer: 1 << 28 });
  const x = new Float32Array(buf.buffer, buf.byteOffset, buf.length / 4);
  const hop = SR / fps;
  const n = Math.ceil(x.length / hop);
  const rms = [], zcr = [];
  for (let i = 0; i < n; i++) {
    const a = Math.floor(i * hop), b = Math.min(x.length, Math.floor((i + 1) * hop));
    let s = 0, z = 0;
    for (let j = a; j < b; j++) { s += x[j] * x[j]; if (j > a && (x[j] >= 0) !== (x[j - 1] >= 0)) z++; }
    const len = Math.max(1, b - a);
    rms.push(Math.sqrt(s / len));
    zcr.push(Math.round((z / 2) * (SR / len)));
  }
  const sorted = [...rms].sort((p, q) => p - q);
  const p95 = sorted[Math.floor(sorted.length * 0.95)] || 1;
  // fast attack, slower release: mouths open on the consonant and do not flap shut between frames
  const amp = [];
  let prev = 0;
  for (const r of rms) {
    const v = Math.min(1, r / p95);
    prev = v > prev ? v : prev * 0.55 + v * 0.45;
    amp.push(+prev.toFixed(3));
  }
  const env = { amp, zcr };
  fs.mkdirSync(cacheDir, { recursive: true });
  fs.writeFileSync(cf, JSON.stringify(env));
  return env;
}

export function loadEpisode(ep) {
  const dir = epDir(ep);
  const file = path.join(dir, 'script.json');
  if (!fs.existsSync(file)) throw new Error(`no script: ${file}`);
  const script = JSON.parse(fs.readFileSync(file, 'utf8'));
  return { ep, dir, file, script, out: outDir(ep) };
}

/** Timing for every scene (no envelopes; cheap): used by render, srt and concat. */
export function timeline(E) {
  const { lead, pad } = config.shot;
  return E.script.scenes.map((sc, si) => {
    let t = 0;
    const shots = sc.shots.map((sh) => {
      const start = t;
      let line = null;
      let end;
      if (sh.line) {
        const audio = sh.line.audio ? path.join(E.dir, sh.line.audio) : null;
        const dur = audio ? probeDuration(audio) : (sh.line.dur || 2.5);
        const audioStart = start + (sh.lead ?? lead);
        line = { ...sh.line, audioFile: audio, audioStart, start: audioStart, end: audioStart + dur, dur };
        end = Math.max(line.end + (sh.pad ?? pad), start + (sh.dur || 0));
      } else end = start + (sh.dur || 2);
      t = end;
      return { ...sh, start, end, line };
    });
    return { ...sc, index: si + 1, shots, duration: t };
  });
}

/** Compiled plan for scene `si` (0-based) in `fmt`, consumed by engine/runtime/scene.js. */
export function compile(E, si, fmt, { preview = false } = {}) {
  const sc = timeline(E)[si];
  const F = config.formats[fmt];
  if (!F) throw new Error(`unknown format ${fmt}`);
  const k = preview ? config.preview.scale : 1;
  const fps = config.fps;
  const cache = path.join(E.out, 'cache');
  const shots = sc.shots.map((sh) => {
    const len = sh.end - sh.start;
    const fx = (sh.fx || []).map((f) => ({ ...f, at: sh.start + (f.at || 0), dur: f.dur === 'shot' ? len : (f.dur || 0.5) }));
    const sfx = (sh.sfx || []).map((f) => ({ ...f, at: sh.start + (f.at || 0) }));
    const line = sh.line ? { ...sh.line, env: sh.line.audioFile ? envelope(sh.line.audioFile, fps, cache) : null } : null;
    return { id: sh.id, start: sh.start, end: sh.end, camera: sh.camera, chars: sh.chars, fx, sfx, transition: sh.transition, line };
  });
  const pal = E.script.palette || 'palette.js';
  return {
    ep: E.ep, scene: sc.id, index: sc.index, format: fmt, preview, fps,
    W: Math.round(F.w * k / 2) * 2, H: Math.round(F.h * k / 2) * 2,
    frames: Math.ceil(sc.duration * fps), duration: sc.duration,
    location: sc.location, palette: `/${path.relative(ROOT, path.join(E.dir, pal)).split(path.sep).join('/')}`,
    music: sc.music, blocking: sc.blocking, shots,
    subtitles: { burn: config.subtitles.burn },
  };
}

// ---------- resume hash: script scene + referenced assets + engine source ----------
function hashFiles(h, dir, exts = ['.js', '.json', '.html']) {
  if (!fs.existsSync(dir)) return;
  for (const f of fs.readdirSync(dir).sort()) {
    const p = path.join(dir, f);
    if (fs.statSync(p).isDirectory()) { hashFiles(h, p, exts); continue; }
    if (exts.includes(path.extname(f))) h.update(f).update(fs.readFileSync(p));
  }
}

export function sceneHash(E, si, fmt, preview) {
  const h = crypto.createHash('sha1');
  const sc = E.script.scenes[si];
  h.update(JSON.stringify({ sc, fmt, preview, palette: E.script.palette, cfg: config }));
  for (const sh of sc.shots) if (sh.line?.audio) h.update(fs.readFileSync(path.join(E.dir, sh.line.audio)));
  const pal = path.join(E.dir, E.script.palette || 'palette.js');
  if (fs.existsSync(pal)) h.update(fs.readFileSync(pal));
  const mus = sc.music && path.join(ROOT, 'assets', 'music', `${sc.music.track || sc.music}.opus`);
  if (mus && fs.existsSync(mus)) h.update(fs.readFileSync(mus));
  for (const d of ['engine/runtime', 'engine/page.html', 'characters', 'fx', 'scenes']) {
    const p = path.join(ROOT, d);
    if (fs.existsSync(p) && fs.statSync(p).isFile()) h.update(fs.readFileSync(p)); else hashFiles(h, p);
  }
  return h.digest('hex');
}
