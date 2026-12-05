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

## Render pipeline (engine test)

```
npm run render  -- --ep test [--scene 1] [--format long|shorts|both] [--force]
npm run preview -- --ep test --scene 1        # 540p, every 2nd frame
npm run still   -- --ep test --format both --t 1.2,6.4
npm run srt     -- --ep test
```

- `episodes/<ep>/script.json` → scenes → shots (line + audio, camera framing/move, per-character pose/emotion/beats, fx, sfx, transition).
  Shot length = lead + audio duration + pad. `engine/node/plan.js` compiles a scene and adds per-frame lip-sync envelopes.
- `engine/runtime/scene.js` draws frame N = N/fps: parallax layers (`scenes/<location>.js`), characters on twos, camera + fx on ones,
  panel transitions, grade and burned subtitles. One scene, any aspect: `engine/runtime/camera.js` reframes for 9:16.
- `engine/node/render.js` streams JPEG frames from Chromium into ffmpeg (no frame files), muxes the scene mix
  (voices + ducked music + sfx, loudnorm −14 LUFS), skips scenes whose hash (script + assets + engine) is unchanged,
  concatenates scenes with `-c:v copy` into `out/<ep>/final.mp4` (+ `final_shorts.mp4`), writes `subtitles.srt` and 6 key frames.
