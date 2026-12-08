# Style guide

## Look
Modern TV-anime screencap look on a xianxia/manhua world: clean lineart, cel shading, soft painted backgrounds,
warm daylight for comedy, purple/black for the Young Master, gold light for the Protagonist, white paper sky for
the Author. Vertical 9:16 framing: characters centred, faces in the upper third, room for subtitles at the bottom.

## Keyframes (Animagine XL 4.0, `tools/keyframe.py`)
- Prefix (auto): `masterpiece, high score, great score, absurdres, anime screencap, anime coloring, xianxia`
- Size: 832×1216 (vertical). Hyper-SD 8 steps (`FAST=1`), ~105 s per frame on CPU.
- Character tags (put first, ≤77 CLIP tokens total):
  - #47: `1boy, solo, young man, black hair, messy hair bun, brown eyes, tired, half-closed eyes, plain grey-blue hanfu`
  - Protagonist: `1boy, solo, young man, very long black hair, high ponytail, golden eyes, white hanfu with gold trim, glowing aura`
  - Young Master: `1boy, solo, young man, purple hanfu with gold embroidery, small gold crown, violet eyes, smug`
  - Maid: `1girl, solo, young woman, brown hair in low ponytail, plain servant hanfu, white apron, holding mop, deadpan`
- Use IP-Adapter refs from `series_bible/characters/<key>/ref.png` (scale 0.3–0.45) once refs exist.
- Negative (auto): text, watermark, lowres, bad anatomy, bad hands, extra fingers, deformed, 3d, sketch …

## Motion (LTX-Video 2B distilled, `tools/ltx_i2v.py`)
Always describe **concrete motion**: who moves, what part, which direction, what the camera does.
Template: `2D anime animation. <who + look>. <action verbs: turns head, blinks, talks, raises hand, steps forward>.
<secondary motion: wind in hair and sleeves, dust, petals>. <camera: static / slow push in / pan left>.
Clean lineart, cel shading, consistent face.`
Negative: `worst quality, inconsistent motion, blurry, jittery, distorted, deformed face, extra fingers, static image`.

## Banned (slideshow)
Ken Burns zoom on a still, cut-out parallax, crossfade-only scene changes, pasted mouth on a frozen face,
shake effects to hide no motion. Every shot must contain real generated movement (min: blink, breathing, wind).

## Text on screen
System windows: blue glass UI, white text, "DING!" — added in edit, not generated.
Subtitles: burned in, bottom third, white with black outline; .srt alongside.
