# MODELS — что используем и почему (2026-12-08)

Ограничения окружения: без GPU (4 ядра CPU, 15 ГБ RAM), ≈9 ГБ свободного диска, Kaggle и Civitai заблокированы сетью,
Hugging Face доступен. Поэтому сейчас — только то, что реально считается на CPU.

## В работе (Путь «CPU»)
| Модель | Задача | Лицензия | Размер | Статус |
|---|---|---|---|---|
| [LTX-Video 2B 0.9.8 distilled](https://huggingface.co/Lightricks/LTX-Video) (Lightricks) | картинка → видео, первый+последний кадр | LTXV Open Weights License: коммерческое использование разрешено (для компаний с выручкой < $10 млн/год — проверить актуальный текст) | 6,3 ГБ | тест на CPU |
| T5-XXL encoder fp8 ([comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders)) | текстовый энкодер для LTX | Apache 2.0 (T5) | 4,9 ГБ | кодируем промпты партией, потом удаляем (не хватает диска держать вместе с LTX) |
| [Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0) | ключевые кадры в аниме-стиле | CreativeML Open RAIL++-M (коммерческое использование результатов разрешено) | 6,5 ГБ | уже стоит |
| IP-Adapter plus SDXL (h94) | постоянство персонажа по референсу | Apache 2.0 | 3,2 ГБ | уже стоит |
| Hyper-SD 8-step LoRA (ByteDance) | ускорение SDXL в 2,5× | MIT? (проверить) | 0,75 ГБ | уже стоит |
| Real-ESRGAN (realesr-animevideov3) | апскейл аниме-видео | BSD-3 | малый | уже стоит |
| RIFE | интерполяция кадров | MIT | малый | поставить при сборке |
| [Chatterbox-Nano](https://huggingface.co/ResembleAI/chatterbox-nano) (Resemble AI, 110M) | **озвучка**: клонирование тембра + теги эмоций ([sarcastic], [laugh], [sigh], [fear], [dramatic]…) | MIT | 1,9 ГБ | основной голос с серии 6, ~2× быстрее реального времени на CPU |
| Kokoro-82M | тембры-референсы для Chatterbox (am_liam, am_onyx, bm_fable, af_river, af_jessica, bf_alice) | Apache 2.0 | 0,3 ГБ | уже стоит |
| faster-whisper small | автопроверка реплик (распознаём и сверяем со сценарием) | MIT | 0,46 ГБ | уже стоит |
| ElevenLabs (free) | запасной вариант | сервис | — | больше не основной |

## Рассмотрены и отложены
| Модель | Почему не сейчас |
|---|---|
| Wan 2.2 I2V-A14B / Index-AniSora V3.2 | лучшие для аниме, но 14B: без GPU не считаются, на диск не помещаются. **Цель для Kaggle/GPU.** |
| Wan 2.2 TI2V-5B | 10 ГБ весов + 11 ГБ энкодера umT5; на CPU — часы на шот |
| Wan 2.2 Animate / S2V | GPU 24 ГБ+ |
| FramePack F1 | на базе HunyuanVideo 13B, GPU 6 ГБ+ |
| HunyuanVideo 1.5 | GPU 14 ГБ+ |
| CogVideoX-2B (Apache 2.0) | только текст → видео, без старта с картинки — персонаж «поплывёт» |
| LTX-2 / 2.3 | 19B+ с аудио, GPU 12–24 ГБ |

Источники обзора: [videodubber](https://videodubber.ai/blogs/best-opensource-ai-video-generator-2026/),
[vdf.ai](https://vdf.ai/blog/best-local-video-generation-models/), [thundercompute](https://www.thundercompute.com/blog/best-open-source-ai-video-generation-models).

## Что откроет настоящий уровень
Kaggle (бесплатно, 2× T4 16 ГБ, ~30 ч/нед): нужен аккаунт пользователя с подтверждённым телефоном + API-токен,
и разрешение сети на `www.kaggle.com`, `api.kaggle.com`, `storage.googleapis.com`. Тогда — Wan 2.2 / AniSora (fp8/GGUF).
