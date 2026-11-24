#!/usr/bin/env python3
"""Аудиоверсия урока физики (9 класс) «Закон всемирного тяготения».

Примеры:
    python make_audio.py --samples                 # пробы голосов по ~15 с
    python make_audio.py                           # полный урок, голос Светлана
    python make_audio.py --voice dmitry            # тот же урок голосом Дмитрия
    python make_audio.py --voice dmitry --music    # + тихая фоновая музыка
    python make_audio.py --engine silero --voice xenia

Конвейер: подготовка текста (числа и символы словами, ударения, поправки
произношения) -> синтез каждой «Части» отдельно (edge-tts, при недоступности
Silero v4_ru) -> паузы (1,5 с между частями, 5 с перед «Ответами") ->
склейка ffmpeg -> loudnorm -16 LUFS -> MP3 128 кбит/с -> проверка Whisper.
"""
import argparse
import asyncio
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SR = 44100
FINAL_NAME = "Урок_закон_всемирного_тяготения.mp3"
PAUSE_PARTS = 1.5        # секунды между частями
PAUSE_ANSWERS = 5.0      # перед блоком «Ответы»
PAUSE_HEADER = 0.7       # после заголовка части
TARGET_LUFS = -16.0
MUSIC_PEAK_DB = -32.0    # пик музыки, dBFS (требование: не выше -30 dB)

EDGE_VOICES = {
    "svetlana": "ru-RU-SvetlanaNeural",
    "dmitry": "ru-RU-DmitryNeural",
    "dariya": "ru-RU-DariyaNeural",
}
SILERO_VOICES = {"xenia", "baya", "kseniya", "aidar", "eugene"}

# --------------------------------------------------------------------------
# 1. Подготовка текста
# --------------------------------------------------------------------------
# Ударения в трудных словах (знак U+0301 после ударной гласной; для Silero
# превращается в «+»). Проверка Whisper показала, что edge-tts знак U+0301
# НЕ понимает и рвёт слово («у скорения», «подставлять мягкий знак»), а сами
# эти слова голоса Microsoft и так произносят верно. Поэтому для edge ударения
# не ставятся (STRESS_ENGINES), а для Silero — ставятся.
STRESS = {
    "тяготения": "тяготе́ния",
    "всемирного": "всеми́рного",
    "центростремительное": "центростреми́тельное",
    "гравитационная": "гравитацио́нная",
    "гравитационную": "гравитацио́нную",
    "гравитационной": "гравитацио́нной",
    "перемножаются": "перемножа́ются",
    "перемножаем": "перемножа́ем",
    "знаменателе": "знамена́теле",
    "стоит": "стои́т",            # «стоит в знаменателе», а не «сто́ит»
    "сократим": "сократи́м",
    "приравняем": "приравня́ем",
    "кривизны": "кривизны́",
    "оборота": "оборо́та",
    "орбиты": "орби́ты",
    "сформулировал": "сформули́ровал",
    "ощутима": "ощути́ма",
    "ускорение": "ускоре́ние",
    "ускорения": "ускоре́ния",
    "одинаково": "одина́ково",
    "одинаковым": "одина́ковым",
    "шестьсот": "шестьсо́т",
    "сотых": "со́тых",
    "десятых": "деся́тых",
    "миллионной": "миллио́нной",
    "подставлять": "подставля́ть",
    "окружности": "окру́жности",
}

STRESS_ENGINES = {"silero"}

# Поправки произношения: то, что движок/Whisper показали искажённым.
# Ключ — исходная фраза, значение — как её отдать синтезатору.
# Заполнено по результатам проверки Whisper (см. verify_report.txt).
PRONUNCIATION_FIXES = {
    # «гэ эм» сливалось в «гм» — отделяем буквы запятой (короткая пауза).
    # «выводу: на яблоко» -> Whisper слышал «Улока»: даём паузу-точку.
    "edge": {"гэ эм, делённое": "гэ, эм, делённое",
             "выводу: на яблоко": "выводу. На яблоко"},
    "silero": {"гэ эм, делённое": "гэ, эм, делённое"},
}

SYMBOLS = {
    "=": " равно ", "+": " плюс ", "×": " умноженное на ", "·": " умноженное на ",
    "*": " умноженное на ", "/": " делённое на ", "÷": " делённое на ",
    "²": " в квадрате", "³": " в кубе", "√": " корень из ", "π": " пи ",
    "%": " процентов", "≈": " примерно ", "−": " минус ", "–": " — ",
}
SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")

_UNITS = ["ноль", "один", "два", "три", "четыре", "пять", "шесть", "семь",
          "восемь", "девять", "десять", "одиннадцать", "двенадцать",
          "тринадцать", "четырнадцать", "пятнадцать", "шестнадцать",
          "семнадцать", "восемнадцать", "девятнадцать"]
_TENS = ["", "", "двадцать", "тридцать", "сорок", "пятьдесят", "шестьдесят",
         "семьдесят", "восемьдесят", "девяносто"]
_HUND = ["", "сто", "двести", "триста", "четыреста", "пятьсот", "шестьсот",
         "семьсот", "восемьсот", "девятьсот"]
_SCALES = [("", "", "", False), ("тысяча", "тысячи", "тысяч", True),
           ("миллион", "миллиона", "миллионов", False),
           ("миллиард", "миллиарда", "миллиардов", False)]


def _triple(n, fem):
    words = []
    words.append(_HUND[n // 100])
    n %= 100
    if n < 20:
        if n:
            w = _UNITS[n]
            if fem and n in (1, 2):
                w = "одна" if n == 1 else "две"
            words.append(w)
    else:
        words.append(_TENS[n // 10])
        u = n % 10
        if u:
            w = _UNITS[u]
            if fem and u in (1, 2):
                w = "одна" if u == 1 else "две"
            words.append(w)
    return [w for w in words if w]


def _plural(n, one, few, many):
    n %= 100
    if 11 <= n <= 19:
        return many
    n %= 10
    return one if n == 1 else few if 2 <= n <= 4 else many


def int_to_words(n):
    """Целое число -> слова (именительный падеж). Хватает для учебного текста."""
    if n == 0:
        return "ноль"
    if n < 0:
        return "минус " + int_to_words(-n)
    parts, i = [], 0
    while n and i < len(_SCALES):
        n, t = divmod(n, 1000)
        if t:
            one, few, many, fem = _SCALES[i]
            w = _triple(t, fem)
            if one:
                w.append(_plural(t, one, few, many))
            parts.insert(0, " ".join(w))
        i += 1
    return " ".join(parts)


def verbalize(text):
    """Символы и цифры -> слова. Возвращает (текст, список замен)."""
    changes = []
    t = text.translate(SUPERSCRIPT)
    # степень: 10^-11 или 10-11 после перевода надстрочных
    def power(m):
        base, exp = m.group(1), int(m.group(2))
        changes.append(m.group(0))
        return f"{int_to_words(int(base))} в степени {int_to_words(exp)}"
    t = re.sub(r"(\d+)\^(-?\d+)", power, t)
    # десятичные дроби
    def dec(m):
        a, b = m.group(1), m.group(2)
        changes.append(m.group(0))
        denom = {1: "десятых", 2: "сотых", 3: "тысячных"}.get(len(b), "")
        whole = int(a)
        return (f"{int_to_words(whole)} {_plural(whole, 'целая', 'целых', 'целых')} "
                f"{int_to_words(int(b))} {denom}")
    t = re.sub(r"(\d+)[.,](\d{1,3})\b", dec, t)
    def num(m):
        changes.append(m.group(0))
        return int_to_words(int(m.group(0)))
    t = re.sub(r"\d+", num, t)
    for s, w in SYMBOLS.items():
        if s in t:
            changes.append(s)
            t = t.replace(s, w)
    t = re.sub(r"[ \t]+", " ", t)
    return t, changes


def apply_stress(text):
    def repl(m):
        w = m.group(0)
        s = STRESS.get(w.lower())
        if not s:
            return w
        return s[0].upper() + s[1:] if w[0].isupper() else s
    return re.sub(r"[А-Яа-яЁё]+", repl, text)


def apply_fixes(text, engine):
    for src, dst in PRONUNCIATION_FIXES.get(engine, {}).items():
        text = text.replace(src, dst)
    return text


def prepare(text, engine):
    t, changes = verbalize(text)
    t = apply_fixes(t, engine)
    if engine in STRESS_ENGINES:
        t = apply_stress(t)
    return t, changes


# --------------------------------------------------------------------------
# Разбор урока на части
# --------------------------------------------------------------------------
ORD = ["первая", "вторая", "третья", "четвёртая", "пятая", "шестая",
       "седьмая", "восьмая", "девятая", "десятая"]


def short_title(header):
    """«Часть первая. Главный вопрос.» -> «Главный_вопрос» (коротко для имени)."""
    m = re.match(r"Часть \S+\.\s*(.*)", header)
    name = (m.group(1) if m else header).strip().rstrip(".?!")
    name = name.split(",")[0]
    words = re.findall(r"[А-Яа-яЁё]+", name)
    return "_".join(words[:4]) or "Часть"


def parse_lesson(path):
    lines = [l.strip() for l in Path(path).read_text(encoding="utf-8").splitlines()]
    title = next(l for l in lines if l)
    sections, cur = [], None
    for l in lines[lines.index(title) + 1:]:
        if not l:
            continue
        if l.startswith("Часть ") or l.rstrip(".") == "Ответы":
            cur = {"header": l, "body": []}
            sections.append(cur)
        elif cur is not None:
            cur["body"].append(l)
    # Первая строка (название урока) озвучивается в начале первой части,
    # «Урок окончен. Молодец!» уже входит в тело блока «Ответы».
    sections[0]["intro"] = title
    for i, s in enumerate(sections, 1):
        if s["header"].rstrip(".") == "Ответы":
            s["slug"] = "Ответы"
            s["answers"] = True
        else:
            s["slug"] = short_title(s["header"])
            s["answers"] = False
        s["num"] = i
        s["file"] = f"{i:02d}_{s['slug']}.mp3"
    return title, sections


# --------------------------------------------------------------------------
# 2. Синтез
# --------------------------------------------------------------------------
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Команда упала: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(path)])
    return float(r.stdout.strip())


def edge_available():
    try:
        import edge_tts  # noqa: F401
        return True
    except ImportError:
        return False


async def _edge_save(text, voice, rate, out):
    import edge_tts
    kw = {}
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if proxy:
        kw["proxy"] = proxy
    c = edge_tts.Communicate(text, voice, rate=rate, **kw)
    await c.save(str(out))


def synth_edge(text, voice, rate, out_wav, tmp):
    mp3 = tmp / (out_wav.stem + ".edge.mp3")
    for attempt in range(4):
        try:
            asyncio.run(_edge_save(text, voice, rate, mp3))
            if mp3.exists() and mp3.stat().st_size > 1000:
                break
        except Exception as e:  # сеть / сервис
            err = e
    else:
        raise RuntimeError(f"edge-tts не смог озвучить фрагмент: {err!r}")
    run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ac", "1", "-ar", str(SR),
         out_wav])


_SILERO = {}


def silero_model():
    if "m" not in _SILERO:
        import torch
        local = HERE / ".cache" / "silero_v4_ru.pt"
        if not local.exists():
            local.parent.mkdir(parents=True, exist_ok=True)
            torch.hub.download_url_to_file(
                "https://models.silero.ai/models/tts/ru/v4_ru.pt", str(local))
        m = torch.package.PackageImporter(str(local)).load_pickle("tts_models", "model")
        m.to(torch.device("cpu"))
        _SILERO["m"] = m
    return _SILERO["m"]


def silero_stress(text):
    # «тяготе́ния» -> «тягот+ения»: Silero ждёт «+» перед ударной гласной.
    out = []
    for ch in unicodedata.normalize("NFC", text):
        if ch == "\u0301" and out:
            v = out.pop()
            out.append("+" + v)
        else:
            out.append(ch)
    return "".join(out)


def synth_silero(text, voice, rate, out_wav, tmp):
    import numpy as np
    import soundfile as sf
    m = silero_model()
    text = silero_stress(text)
    # Silero держит ~900 символов за вызов — режем по предложениям.
    sents = re.split(r"(?<=[.!?…])\s+", text)
    chunks, cur = [], ""
    for s in sents:
        if len(cur) + len(s) > 800 and cur:
            chunks.append(cur)
            cur = ""
        cur = (cur + " " + s).strip()
    if cur:
        chunks.append(cur)
    audio = []
    for c in chunks:
        a = m.apply_tts(text=c, speaker=voice, sample_rate=48000,
                        put_accent=True, put_yo=True)
        audio.append(a.numpy())
        audio.append(np.zeros(int(0.25 * 48000), dtype=np.float32))
    raw = tmp / (out_wav.stem + ".silero.wav")
    sf.write(raw, np.concatenate(audio), 48000)
    # темп: rate «-10%» -> atempo 0.9
    pct = int(rate.rstrip("%"))
    tempo = max(0.5, min(2.0, 1 + pct / 100))
    run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"atempo={tempo}",
         "-ac", "1", "-ar", str(SR), out_wav])


def synth(engine, text, voice, rate, out_wav, tmp):
    if engine == "edge":
        synth_edge(text, voice, rate, out_wav, tmp)
    else:
        synth_silero(text, voice, rate, out_wav, tmp)


def silence(sec, out):
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         f"anullsrc=r={SR}:cl=mono", "-t", f"{sec}", out])


def concat_wavs(wavs, out):
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{w.resolve()}'\n" for w in wavs), encoding="utf-8")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
         "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "1", out])


def loudnorm(inp, out, codec_args):
    """Двухпроходный loudnorm до -16 LUFS (линейный режим, без «качания»)."""
    flt = f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(inp), "-af",
                        flt + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    flt2 = (f"{flt}:measured_I={js['input_i']}:measured_TP={js['input_tp']}"
            f":measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}"
            f":offset={js['target_offset']}:linear=true")
    run(["ffmpeg", "-y", "-v", "error", "-i", inp, "-af", flt2, "-ar", str(SR),
         *codec_args, out])


def measure_lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af",
                        "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(i[-1]) if i else float("nan")


MP3 = ["-c:a", "libmp3lame", "-b:a", "128k", "-ac", "1"]


# --------------------------------------------------------------------------
# Фоновая музыка: синтезируется здесь же (своя, без авторских прав)
# --------------------------------------------------------------------------
def make_music(seconds, out):
    import numpy as np
    sr = SR
    n = int(seconds * sr)
    t = np.arange(n) / sr
    # Медленная смена спокойных аккордов (C - Am - F - G), мягкие синусы.
    chords = [[261.63, 329.63, 392.00], [220.00, 261.63, 329.63],
              [174.61, 220.00, 261.63], [196.00, 246.94, 293.66]]
    seg = 8.0
    music = np.zeros(n, dtype=np.float64)
    idx = (t // seg).astype(int) % len(chords)
    phase_in_seg = (t % seg) / seg
    env = np.sin(np.pi * phase_in_seg) ** 1.5  # плавные переходы аккордов
    for k in range(3):
        freqs = np.array([c[k] for c in chords])[idx] / 2  # октавой ниже — мягче
        ph = 2 * np.pi * np.cumsum(freqs) / sr
        music += np.sin(ph) * (0.5 if k == 0 else 0.3)
        music += 0.08 * np.sin(2 * ph)
    music *= env
    music *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t)  # лёгкое «дыхание»
    fade = int(3 * sr)
    music[:fade] *= np.linspace(0, 1, fade)
    music[-fade:] *= np.linspace(1, 0, fade)
    peak = 10 ** (MUSIC_PEAK_DB / 20)
    music = music / (np.abs(music).max() + 1e-9) * peak
    pcm = (music * 32767).astype("<i2").tobytes()
    run_in = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar",
                             str(sr), "-ac", "1", "-i", "-", str(out)],
                            input=pcm, capture_output=True)
    if run_in.returncode:
        sys.exit(run_in.stderr.decode()[-1000:])


# --------------------------------------------------------------------------
# 4. Проверка Whisper
# --------------------------------------------------------------------------
def norm_words(text):
    t = unicodedata.normalize("NFD", text.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.replace("ё", "е").replace("й", "й")
    t = unicodedata.normalize("NFC", t).replace("ё", "е")
    return re.findall(r"[а-яa-z0-9]+", t)


# Whisper часто пишет числа цифрами, буквы-переменные латиницей и т.п.
# Такие расхождения — особенность распознавания, а не ошибка произношения.
WHISPER_EQUIV = [
    r"\d", r"[a-z]",
]


LETTER_NAMES = {"эф": "ф", "гэ": "г", "эр": "р", "жэ": "ж", "эм": "м",
                "аш": "аж", "пи": "п"}


def benign(a, b):
    # буквы-переменные: Whisper пишет «г», «р», «гм» вместо «гэ», «эр», «гэ эм»
    if a and all(w in LETTER_NAMES for w in a):
        short = "".join(LETTER_NAMES[w] for w in a)
        if "".join(b) in (short, "".join(a)) or (len(b) == len(a) and all(
                LETTER_NAMES[x] == y for x, y in zip(a, b))):
            return True
    joined_b = " ".join(b)
    if any(re.search(p, w) for w in b for p in WHISPER_EQUIV):
        return True
    ja, jb = "".join(a), "".join(b)
    if ja == jb:            # «во-первых» / «во первых», слитно/раздельно
        return True
    # одна и та же основа (окончание расслышано иначе) — не искажение
    if len(a) == len(b) == 1 and len(ja) > 4 and ja[:-2] == jb[:-2]:
        return True
    return False


def decode16k(path):
    """MP3 -> float32 16 кГц моно через ffmpeg (не зависим от версии PyAV)."""
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le",
                        "-ac", "1", "-ar", "16000", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def verify(sections, outdir, report_path):
    # Xet-сервер HF бывает закрыт прокси — качаем модель обычным HTTP.
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    from faster_whisper import WhisperModel
    print("\n== Проверка Whisper (small, ru) ==")
    model = WhisperModel("small", device="cpu", compute_type="int8")
    lines, problems = [], []
    total_ref = total_err = 0
    for s in sections:
        segs, _ = model.transcribe(decode16k(outdir / s["file"]), language="ru",
                                   beam_size=5, vad_filter=False)
        hyp = " ".join(x.text for x in segs)
        ref_text = " ".join(([s["intro"]] if s.get("intro") else [])
                            + [s["header"]] + s["body"])
        ref, h = norm_words(ref_text), norm_words(hyp)
        sm = difflib.SequenceMatcher(a=ref, b=h, autojunk=False)
        errs = 0
        lines.append(f"\n### {s['file']}\nРАСПОЗНАНО: {hyp.strip()}\n")
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            a, b = ref[i1:i2], h[j1:j2]
            ctx = " ".join(ref[max(0, i1 - 3):i1])
            tag = "≈" if benign(a, b) else "!!"
            if tag == "!!":
                errs += max(len(a), len(b))
                problems.append((s["file"], " ".join(a), " ".join(b), ctx))
            lines.append(f"  {tag} [{op}] …{ctx} | текст: «{' '.join(a)}» → "
                         f"услышано: «{' '.join(b)}»")
        total_ref += len(ref)
        total_err += errs
        print(f"  {s['file']:<45} слов {len(ref):4d}, значимых расхождений {errs}")
    wer = total_err / max(1, total_ref) * 100
    summary = (f"\nИтого: {total_ref} слов, значимых расхождений {total_err} "
               f"(≈{wer:.1f}%)")
    print(summary)
    if problems:
        print("\nМеста, которые стоит проверить на слух:")
        for f, a, b, ctx in problems:
            print(f"  {f}: …{ctx} «{a}» → «{b}»")
    report_path.write_text("Отчёт сверки Whisper (small, ru)\n"
                           "≈ — расхождение распознавания (цифры, латиница, "
                           "окончания), !! — проверить\n" + "\n".join(lines)
                           + summary + "\n", encoding="utf-8")
    print(f"Подробный отчёт: {report_path}")
    return problems


# --------------------------------------------------------------------------
def resolve_engine(args):
    engine = args.engine
    if engine == "auto":
        engine = "edge" if edge_available() else "silero"
    if engine == "edge":
        voice = EDGE_VOICES.get(args.voice.lower(), args.voice)
        if voice in SILERO_VOICES:
            sys.exit("Голос xenia/baya — это Silero: добавьте --engine silero")
    else:
        voice = args.voice.lower()
        if voice in EDGE_VOICES:
            voice = "baya" if voice in ("svetlana", "dariya") else "aidar"
    return engine, voice


def synth_with_fallback(engine, voice, text, rate, out, tmp, args):
    try:
        synth(engine, text, voice, rate, out, tmp)
        return engine, voice
    except Exception as e:
        if engine == "edge" and args.engine == "auto":
            print(f"  edge-tts недоступен ({e}); переключаюсь на Silero v4_ru (xenia)")
            synth("silero", text, "xenia", rate, out, tmp)
            return "silero", "xenia"
        raise


def make_samples(args, title, sections, outdir, tmp):
    print("== Пробы голосов (~15 с) ==")
    # Фрагмент с формулой — по нему лучше всего слышно, как голос читает урок.
    s2 = sections[1]
    text = s2["header"] + " " + " ".join(s2["body"][:2])
    pairs = ([("Светлана", "edge", "ru-RU-SvetlanaNeural"),
              ("Дмитрий", "edge", "ru-RU-DmitryNeural")]
             if args.engine in ("auto", "edge") else
             [("Ксения", "silero", "xenia"), ("Бая", "silero", "baya")])
    for name, eng, voice in pairs:
        prepared, _ = prepare(text, eng)
        wav = tmp / f"sample_{name}.wav"
        synth(eng, prepared, voice, args.rate, wav, tmp)
        out = outdir / f"Проба_голоса_{name}.mp3"
        run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-t", "15", "-af",
             "afade=t=out:st=14:d=1", "-ar", str(SR), *MP3, out])
        print(f"  {out.name}: {duration(out):.1f} с ({voice})")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", default="svetlana",
                    help="svetlana | dmitry | dariya | полное имя edge-голоса | "
                         "xenia | baya (Silero)")
    ap.add_argument("--engine", default="auto", choices=["auto", "edge", "silero"])
    ap.add_argument("--rate", default="-10%", help="темп речи, по умолчанию -10%%")
    ap.add_argument("--lesson", default=str(HERE / "lesson.txt"))
    ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--music", action="store_true",
                    help="добавить тихую фоновую музыку (пик -32 dBFS)")
    ap.add_argument("--samples", action="store_true",
                    help="только пробы обоих голосов по 15 секунд")
    ap.add_argument("--no-verify", action="store_true", help="без проверки Whisper")
    ap.add_argument("--verify-only", action="store_true",
                    help="только проверка Whisper уже собранных файлов")
    args = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"Нужен {tool}")

    title, sections = parse_lesson(args.lesson)
    engine, voice = resolve_engine(args)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    tmp = outdir / ".tmp"
    tmp.mkdir(exist_ok=True)

    if args.verify_only:
        verify(sections, outdir, outdir / "verify_report.txt")
        return

    if args.samples:
        make_samples(args, title, sections, outdir, tmp)
        return

    print(f"== Подготовка текста ({engine}, голос {voice}, темп {args.rate}) ==")
    for s in sections:
        raw = " ".join(([s["intro"]] if s.get("intro") else []) + [s["header"]]
                       + s["body"])
        _, changes = verbalize(raw)
        left = re.findall(r"[=²³·⁻×÷√π%^*/\d]", raw)
        state = ("ок, символов и цифр нет" if not changes else
                 f"переведено в слова: {', '.join(sorted(set(changes)))}")
        print(f"  {s['file']:<45} {state}")
        assert not re.findall(r"[=²³·⁻×÷√π%^*/\d]", verbalize(raw)[0]), left

    print("\n== Синтез по частям ==")
    sil_parts = tmp / "sil_parts.wav"
    sil_ans = tmp / "sil_answers.wav"
    sil_head = tmp / "sil_header.wav"
    silence(PAUSE_PARTS, sil_parts)
    silence(PAUSE_ANSWERS, sil_ans)
    silence(PAUSE_HEADER, sil_head)

    part_wavs = []
    for s in sections:
        pieces = []
        if s.get("intro"):
            t, _ = prepare(s["intro"], engine)
            w = tmp / f"{s['num']:02d}_intro.wav"
            engine, voice = synth_with_fallback(engine, voice, t, args.rate, w, tmp, args)
            pieces += [w, sil_parts]
        t, _ = prepare(s["header"], engine)
        w = tmp / f"{s['num']:02d}_head.wav"
        engine, voice = synth_with_fallback(engine, voice, t, args.rate, w, tmp, args)
        pieces += [w, sil_head]
        t, _ = prepare(" ".join(s["body"]), engine)
        w = tmp / f"{s['num']:02d}_body.wav"
        engine, voice = synth_with_fallback(engine, voice, t, args.rate, w, tmp, args)
        pieces.append(w)
        part = tmp / f"{s['num']:02d}_part.wav"
        concat_wavs(pieces, part)
        part_wavs.append(part)
        # Отдельный MP3 части, нормализованный до -16 LUFS.
        loudnorm(part, outdir / s["file"], MP3)
        print(f"  {s['file']}")

    # Склейка: 1,5 с между частями, 5 с перед «Ответами».
    seq = []
    for i, (s, w) in enumerate(zip(sections, part_wavs)):
        if i:
            seq.append(sil_ans if s["answers"] else sil_parts)
        seq.append(w)
    full = tmp / "full.wav"
    concat_wavs(seq, full)
    voice_norm = tmp / "full_norm.wav"
    loudnorm(full, voice_norm, ["-c:a", "pcm_s16le", "-ac", "1"])

    final = outdir / FINAL_NAME
    if args.music:
        music = tmp / "music.wav"
        make_music(duration(voice_norm) + 1, music)
        run(["ffmpeg", "-y", "-v", "error", "-i", voice_norm, "-i", music,
             "-filter_complex",
             "[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84",
             "-ar", str(SR), *MP3, final])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", voice_norm, "-ar", str(SR),
             *MP3, final])

    print("\n== Длительности ==")
    total = 0.0
    for s in sections:
        d = duration(outdir / s["file"])
        total += d
        print(f"  {s['file']:<45} {int(d // 60)}:{d % 60:04.1f}")
    fd = duration(final)
    print(f"  {'сумма частей (без пауз)':<45} {int(total // 60)}:{total % 60:04.1f}")
    print(f"  {FINAL_NAME:<45} {int(fd // 60)}:{fd % 60:04.1f}  "
          f"({measure_lufs(final):.1f} LUFS)")

    if not args.no_verify:
        verify(sections, outdir, outdir / "verify_report.txt")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
