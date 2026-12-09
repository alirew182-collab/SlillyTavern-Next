import {getInputProps} from 'remotion';

/** Render-time switches for profiling / draft renders: --props='{"noBlur":true,"noBlend":true,"noGrain":true}' */
const p = getInputProps() as Record<string, unknown>;
export const PERF = {
  // per-frame CSS blur on big layers costs ~2.5x render time on a CPU-only server; off unless asked (stills / thumbnails)
  noBlur: !p.blur,
  noBlend: !p.blend,
  // grain is added in the final ffmpeg pass (noise filter) — compositing it here costs ~40% render time
  noGrain: !p.grain,
};
