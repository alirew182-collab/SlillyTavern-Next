# pipeline_template — заготовка для нового сериала

Шаблон без сюжета, персонажей и сценариев. Внутри озвучка, звуковой микс и генерация фонов.
Визуальную часть (персонажи, рендер, вставки, трейлер, обложки) для нового сериала нужно писать заново.

## Что внутри

| Файл | Что делает |
|---|---|
| `script/build_script.py` | Собирает `part*.py` по порядку в `script.json` и `script.md`. Строки длиннее 20 слов делятся на две. |
| `script/part1.py` | Пример сцены: `scene(id, title, ambience, music)` и `L(speaker, text, emotion, sfx, visual)`. |
| `src/voices.py` | Локальная озвучка Kokoro (`CAST`: персонаж → голос, скорость, язык) и цепочки эффектов голоса. Свои записи из `assets/voice/<id>.wav` подставляются вместо синтеза. |
| `src/voice_test.py` | По одной фразе на каждого персонажа, результат в `output/voice_test.mp3`. |
| `src/audio_mix.py` | Голоса → тайминги (`build/audio/timeline.json`) → синтезированные SFX, эмбиент и музыка → приглушение под речью → мастеринг −14 LUFS. |
| `src/sdxl.py` | Фоны Animagine XL 4.0 на CPU (1344×768), модель в `/home/user/models/animagine-xl-4.0-opt.safetensors`. |
| `src/effects.py` | Кадровые эффекты: зерно, виньетка, speed lines, импакт-кадры, тряска, вспышки, частицы, переходы. |
| `src/common.py` | Пути, палитра, шрифты, цвета и имена персонажей для субтитров. |
| `assets/fonts/` | Anton, Bangers, JetBrains Mono, Montserrat. |
| `assets/models/` | Kokoro v1.0 (onnx и голоса). Папка не попадает в git. |

## Быстрый старт

```bash
cd pipeline_template
python3 script/build_script.py        # script.json
python3 src/voice_test.py             # проверить голоса
python3 src/audio_mix.py              # озвучка и микс в build/audio/mix_master.wav
python3 src/sdxl.py bgs script/bg_prompts_xl.json   # фоны
```

Для нового сериала скопируйте папку, впишите своих персонажей в `CAST` (`src/voices.py`) и в `SPEAKER_COLOR`/`SPEAKER_NAME` (`src/common.py`), а сцены — в `script/part*.py`.
