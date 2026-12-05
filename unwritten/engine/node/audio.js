// Scene sound: voice lines placed on the timeline, music bed ducked under the voice (sidechain compressor),
// synthesized SFX (impact / whoosh), loudness-normalised (EBU R128 loudnorm) for delivery.
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import config from '../../config.js';
import { ASSETS } from './paths.js';

const ff = (args) => execFileSync('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: ['ignore', 'ignore', 'inherit'] });

const SFX = {
  impact: ['-f', 'lavfi', '-i', 'sine=frequency=50:duration=0.7', '-f', 'lavfi', '-i', 'anoisesrc=d=0.25:c=brown:a=0.9:seed=7',
    '-f', 'lavfi', '-i', 'sine=frequency=1900:duration=0.08',
    '-filter_complex', '[0]volume=1.6,afade=t=out:st=0.04:d=0.66:curve=exp[a];[1]lowpass=f=1200,afade=t=out:d=0.25:curve=exp[b];' +
    '[2]volume=0.35,afade=t=out:d=0.08[c];[a][b][c]amix=inputs=3:normalize=0,alimiter=limit=0.9', '-ar', '48000', '-ac', '2'],
  whoosh: ['-f', 'lavfi', '-i', 'anoisesrc=d=0.55:c=pink:a=0.8:seed=3',
    '-af', 'highpass=f=500,lowpass=f=6000,afade=t=in:d=0.3:curve=qsin,afade=t=out:st=0.3:d=0.25:curve=qsin,volume=0.45',
    '-ar', '48000', '-ac', '2'],
};

export function sfxFile(name) {
  const dir = path.join(ASSETS, 'sfx');
  const f = path.join(dir, `${name}.wav`);
  if (fs.existsSync(f)) return f;
  if (!SFX[name]) throw new Error(`unknown sfx ${name}`);
  fs.mkdirSync(dir, { recursive: true });
  ff([...SFX[name], f]);
  return f;
}

/** Pre-mix (not normalised) for one compiled scene plan -> wav. */
export function sceneMix(plan, file) {
  const A = config.audio;
  const D = plan.duration.toFixed(3);
  const inputs = [];
  const chains = [];
  const voices = [];
  for (const sh of plan.shots) {
    if (!sh.line?.audioFile) continue;
    const i = inputs.length;
    inputs.push('-i', sh.line.audioFile);
    const ms = Math.round(sh.line.audioStart * 1000);
    chains.push(`[${i / 2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${ms}:all=1[v${voices.length}]`);
    voices.push(`[v${voices.length}]`);
  }
  const fxs = [];
  const sfxEvents = [];
  plan.shots.forEach((sh, k) => {
    for (const s of sh.sfx || []) sfxEvents.push({ name: s.type, at: s.at, vol: s.volume ?? 0.9 });
    if (k > 0 && plan.shots[k - 1].transition?.type === 'panelSplit') sfxEvents.push({ name: 'whoosh', at: sh.start - 0.08, vol: 0.8 });
  });
  for (const e of sfxEvents) {
    const i = inputs.length / 2;
    inputs.push('-i', sfxFile(e.name));
    chains.push(`[${i}:a]volume=${e.vol},adelay=${Math.max(0, Math.round(e.at * 1000))}:all=1[s${fxs.length}]`);
    fxs.push(`[s${fxs.length}]`);
  }
  let vox = '[vox]';
  if (voices.length) chains.push(`${voices.join('')}amix=inputs=${voices.length}:normalize=0:duration=longest,apad,atrim=0:${D},asplit=2[vox][key]`);
  else { chains.push(`anullsrc=r=48000:cl=stereo,atrim=0:${D},asplit=2[vox][key]`); }
  const mus = plan.music && (plan.music.track || plan.music);
  let musicOut = null;
  if (mus) {
    const mf = path.join(ASSETS, 'music', `${mus}.opus`);
    const i = inputs.length / 2;
    inputs.push('-stream_loop', '-1', '-ss', String(plan.music.offset || 0), '-i', mf);
    chains.push(`[${i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:${D},asetpts=N/SR/TB,volume=${A.musicDb}dB,` +
      `afade=t=in:d=0.8,afade=t=out:st=${Math.max(0, plan.duration - 1.2).toFixed(3)}:d=1.2[mus]`);
    // duck: ~duckDb of gain reduction while anyone speaks
    const ratio = Math.max(2, Math.round(A.duckDb / 1.6));
    chains.push(`[mus][key]sidechaincompress=threshold=0.012:ratio=${ratio}:attack=12:release=380:knee=4[duck]`);
    musicOut = '[duck]';
  } else chains.push('[key]anullsink');
  const all = [vox, musicOut, ...fxs].filter(Boolean);
  chains.push(`${all.join('')}amix=inputs=${all.length}:normalize=0:duration=first,atrim=0:${D}[out]`);
  ff([...inputs, '-filter_complex', chains.join(';'), '-map', '[out]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', file]);
  return file;
}

export const loudnormFilter = () => `loudnorm=I=${config.audio.lufs}:TP=${config.audio.truePeak}:LRA=11`;
