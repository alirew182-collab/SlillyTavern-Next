// Global render configuration. Formats are the only place resolutions live: one scene renders to any of them.
export default {
  fps: 30,
  formats: {
    long: { w: 1920, h: 1080 },
    shorts: { w: 1080, h: 1920 },
  },
  defaultFormats: ['long'],
  preview: { scale: 0.5, step: 2 },           // 540p, every 2nd frame
  video: { codec: 'libx264', preset: 'medium', crf: 18, pix: 'yuv420p', jpegQuality: 0.93 },
  audio: { codec: 'aac', bitrate: '192k', rate: 48000, lufs: -14, truePeak: -1.5, musicDb: -17, duckDb: 11 },
  shot: { pad: 0.28, lead: 0.12 },             // silence after / before each line (s)
  subtitles: { burn: true },
  workers: 2,                                  // scenes rendered in parallel (one browser page each)
};
