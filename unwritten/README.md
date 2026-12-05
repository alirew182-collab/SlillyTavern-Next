# UNWRITTEN studio — TV-anime / motion-comic engine

Canvas + GSAP scenes rendered by headless Chromium (Playwright), frames piped into ffmpeg.
One scene renders to both 16:9 (long) and 9:16 (shorts); the camera reframes.

```
engine/runtime/   browser side: draw.js (cel shading, ink, ribbons), rig/ (face, hair, body, poses, emotions)
engine/node/      node side: cli, browser driver, ffmpeg, audio, srt
characters/       one module per character (design only; the shared rig draws it)
fx/               named effects (speedLines, impactFrame, shake, flash, zoomPunch, particles, panelSplit, sfxText)
scenes/           backgrounds / locations (parallax layers)
episodes/epXX/    script.json, palette.js, audio/
assets/           fonts, music, optional PNGs
legacy/           previous Python pipeline (ep02-ep13), kept untouched
```

Commands: `npm run sheet`, `npm run render -- --ep 13 [--scene 5]`, `npm run preview -- --ep 13 --scene 5`.
