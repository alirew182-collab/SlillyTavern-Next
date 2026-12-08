# Pipeline notes (что работает, что нет)

## Порядок для серии (CPU, без GPU)
1. `episodes/epXX/build_shotlist.py` → `shotlist.json`, `script.md` (27 шотов ≈ 70 с).
2. `FAST=1 python3 tools/produce.py kf XX` — ключевые кадры 832×1216, Animagine + IP-Adapter (ref героя, scale 0.4). ~2,5 мин/кадр.
3. `python3 tools/ltx_encode.py ...` (через `chain_vid.sh`) — T5-XXL fp8 **читается потоком из HTTP прямо в память**, на диск не пишется (диска нет).
4. `python3 tools/produce.py vid XX` — LTX-Video 2B distilled, 576×1024, 8 шагов. 49 кадров ≈ 2 мин, 73 кадра ≈ 5,5 мин, 97 ≈ 8 мин.
5. `VOICE=eleven python3 tools/voice.py XX` (или `VOICE=kokoro` для черновых таймингов).
6. `python3 tools/edit.py XX` — склейка, апскейл до 1080×1920, окна Системы, штамп, субтитры, звук −14 LUFS, .srt.

Нельзя запускать SDXL (13 ГБ RAM) одновременно с T5 (9,5 ГБ) или LTX (~7 ГБ) — OOM.

## Находки
- LTX с одним первым кадром: движение настоящее (поворот, речь, моргание), но к концу 2–3 с лицо «плывёт».
  **Первый + последний ключевой кадр** (второй — с IP-Adapter от первого) держат лицо и причёску.
- T5 GGUF Q4_K_M через transformers дал эмбеддинги, сильно отличающиеся от fp8 (косинус 0,54 на токенах) —
  вероятно, ошибка конверсии. Не использовать; fp8 потоком — ок.
- Префикс `manhua, xianxia` в Animagine давал «живописный» стиль с призрачными лицами; `anime screencap, anime coloring` — чище.
- Промпт движения: конкретные глаголы (turns head, blinks, talks, leans, raises) + ветер в волосах/рукавах + камера.

## Идеи на следующие серии
- Шоты с сильной сменой позы — всегда с конечным кадром.
- Если вернётся GPU/Kaggle — Wan 2.2 / AniSora по тем же shotlist.json и ключевым кадрам.
