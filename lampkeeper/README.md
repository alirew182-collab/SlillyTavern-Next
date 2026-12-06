# The Lamp Keeper Returns — production pipeline

Original murim / cultivation regression series (English). `bible.md` = world, cultivation realms, the System,
characters, the mystery and its answer, the 10-episode plan. Videos are not committed (build/ and output/ are ignored).

| Step | Command | Result |
|---|---|---|
| Script | `python3 script/build_script.py` | `script/script.json` from `part*.py` (scene / line / beat, emotion tags, SFX, shot keys, System windows, life lamps) |
| Shot list | `python3 script/shots_src.py` | `shots.json` (AI key frames) + `views.json` (script shot → frame + crop/grade) |
| Character refs | `python3 src/gen.py refs` / `sheets` | `build/refs/<char>.png` portraits (IP-Adapter references) + full-body sheets |
| Key frames | `python3 src/run_all.py [keys]` | Animagine XL 4.0 + IP-Adapter-plus (char refs) → `build/shots`, ESRGAN-anime + Depth-Anything → `build/plates`, `build/depth` |
| Audio | `python3 src/audio.py` | Kokoro voices (`src/voices.py` = voice bible), procedural wuxia score + SFX, −14 LUFS master |
| Video | `RENDER_WORKERS=3 python3 src/render.py` | depth-parallax camera, particles, impact FX, animated System windows, life lamps, burned subs → `output/episode1_master.mp4` + `.srt` |
| Trailer | `python3 src/trailer.py` | `output/trailer.mp4` |
| Thumbnails | `python3 src/thumbs.py` | `output/thumb_A/B/C.jpg` |
| Docs | `python3 src/docs.py` | `script/episode1_script.md` (timecodes + image/animation prompts), `output/youtube.md` |

Rules: quality tags first in prompts (CLIP cuts at 77 tokens); never run the SDXL batch together with the audio mix or a
multi-worker render (15 GB RAM — OOM). For episode 2 reuse `cast.json`, `build/refs`, `src/voices.py` unchanged.
