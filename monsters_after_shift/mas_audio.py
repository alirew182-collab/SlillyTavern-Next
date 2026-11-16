"""
Audio for "Horror Monsters After Their Shift" (VOICE FIRST, stereo).

Voices: GARY, MOTHER, LOST GUY, BOSS. ElevenLabs (Voice Design -> voices.json, eleven_v3 + timestamps) when the
account has enough credits; otherwise distinct local Piper voices (the series' fallback). The group scream is all
four voices layered. SFX: record scratch + zoom whoosh reuse this account's ElevenLabs files; the rest
(light click, microwave hum/ding, coffee pour, ba-dum-tss, slide whistle, kitten meow, break-room ambience,
jazzy elevator loop) is synthesised. Comedy timing: pauses before punchlines, stings on the punchline word.
"""
import json
import os
import re
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "manhua_extra"))
sys.path.insert(0, os.path.join(HERE, "..", "nightmare"))
import audio_pipeline as AP  # noqa: E402
import nightmare_audio as NA  # noqa: E402

AUDIO = os.path.join(HERE, "audio")
VOICES_JSON = os.path.join(HERE, "voices.json")
TIMINGS_JSON = os.path.join(HERE, "timings.json")
PIPER = os.path.join(HERE, "..", "manhua_extra", ".cache", "piper")
OLD = [os.path.join(HERE, "..", "manhua_extra", "audio", "part2"), os.path.join(HERE, "..", "manhua_extra", "audio"),
       os.path.join(HERE, "..", "nightmare", "audio")]
SR = AP.SR
TARGET = 68.0

VOICES = {   # role: (name, Voice Design prompt, premade fallback, (piper model, length scale, pitch factor))
    "gary": ("Gary", "Deep, slow, extremely tired middle-aged male, sounds like an office worker on his fifth coffee, monotone",
             ("pqHfZKP75CvOlQylNhV4", "Bill"), ("en_US-ryan-high", 1.35, 0.86)),
    "mother": ("Mother", "Warm middle-aged woman, sweet and slow like a horror mom, but gossipy and chatty",
               ("XrExE9yKIg1WjnnlVkGX", "Matilda"), ("en_GB-jenny_dioco-medium", 1.1, 1.0)),
    "lost": ("Lost Guy", "Young male, 20s, nervous, fast-talking, a bit confused, apologizes a lot",
             ("bIHbv24MWmeRgasZH58o", "Will"), ("en_US-bryce-medium", 0.82, 1.04)),
    "boss": ("Boss", "Older male, cheerful corporate manager voice, way too enthusiastic, fake positive",
             ("JBFqnCBsd6RMkjVDRZzb", "George"), ("en_GB-alan-medium", 0.92, 1.08)),
}

LINES = [   # (id, voice, text, fx)
    ("g01", "gary", "[sighs] Stood behind a guy for three hours last night.", ""),
    ("m02", "mother", "[excited] Ooh! Did he turn around?", ""),
    ("g03", "gary", "He was watching cooking videos. [pause] I learned how to make lasagna.", ""),
    ("m04", "mother", "[sweetly] I told my kid, 'Dinner's ready.' [pause] He said, 'What is it?' I said, 'Your favorite.'", ""),
    ("g05", "gary", "[deadpan] Classic.", ""),
    ("m06", "mother", "[annoyed] He said, 'Nuggets?' [pause] So now I have to buy nuggets.", ""),
    ("l07", "lost", "[nervous] Sorry, sorry, sorry, I'm late, I got lost!", ""),
    ("g08", "gary", "[deadpan] You're always lost.", ""),
    ("l09", "lost", "...It's literally my whole thing, Gary.", ""),
    ("b10", "boss", "[excited] Team! Performance review! [pause] Scares this month: zero. [pause] BUT! The comments say...", ""),
    ("b11", "boss", "Not scary, but the mom is kinda cute.", ""),
    ("m12", "mother", "[flattered] Oh, stop.", ""),
    ("g13", "gary", "[sighs] I have been haunting for three hundred years.", ""),
    ("l15", "lost", "[whispers] ...Is it gone?", "whisper"),
    ("g16", "gary", "[whispers] I'm calling in sick tomorrow.", "halfwhisper"),
]
PUNCH = {"g03": ["lasagna."], "g05": ["Classic."], "m06": ["nuggets."], "g08": ["lost."], "l09": ["Gary."],
         "b10": ["zero."], "b11": ["cute."], "g13": ["three", "hundred", "years."], "g16": ["sick"]}

BEATS = [
    ("H", "Hook: Gary in the doorway (light on)", [("mark", "hook"), ("mark", "click"), ("wait", 2.0)]),
    ("1", "Break room: 'I learned how to make lasagna'", [("mark", "room"), ("flex", 0.7), ("line", "g01"), ("wait", 0.5), ("line", "m02"),
                                                         ("wait", 1.0), ("line", "g03"), ("wait", 0.25), ("mark", "badum1"), ("flex", 1.1)]),
    ("2", "Mother at the microwave: nuggets", [("mark", "micro"), ("flex", 0.8), ("line", "m04"), ("wait", 0.6), ("line", "g05"),
                                             ("wait", 0.7), ("line", "m06"), ("mark", "nuggets"), ("flex", 1.1)]),
    ("3", "Lost Guy bursts in", [("mark", "burst"), ("wait", 0.7), ("line", "l07"), ("wait", 0.4), ("line", "g08"), ("wait", 0.9),
                                 ("line", "l09"), ("mark", "freeze1"), ("wait", 1.4)]),
    ("4", "Boss: performance review", [("mark", "boss"), ("wait", 0.6), ("line", "b10"), ("wait", 0.7), ("line", "b11"), ("wait", 0.2),
                                      ("line", "m12"), ("wait", 0.8), ("line", "g13"), ("flex", 1.0)]),
    ("5", "A kitten. Everybody screams.", [("mark", "flicker"), ("wait", 1.6), ("mark", "turn"), ("wait", 1.0), ("mark", "kitten"),
                                          ("wait", 0.9), ("line", "a14"), ("mark", "table"), ("wait", 1.0)]),
    ("6", "Calling in sick / MONSTERS ARE PEOPLE TOO", [("mark", "freeze2"), ("wait", 0.4), ("line", "l15"), ("wait", 0.6), ("line", "g16"),
                                                       ("mark", "badum2"), ("wait", 0.7), ("mark", "title"), ("wait", 2.3), ("mark", "post"),
                                                       ("wait", 2.0)]),
]


def _load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d


def _save(p, d):
    with open(p, "w") as f:
        json.dump(d, f, indent=2)


def ensure_voices(client):
    vj = _load(VOICES_JSON, {})
    for role, (name, desc, (fid, fname), _) in VOICES.items():
        if role in vj:
            continue
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
            v = client.text_to_voice.create(voice_name=name, voice_description=desc, generated_voice_id=r.previews[0].generated_voice_id)
            vj[role] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001
            print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{fname}' recorded for {role}")
            vj[role] = {"voice_id": fid, "name": fname, "description": desc, "source": "premade fallback (Voice Design needs a paid plan)"}
    _save(VOICES_JSON, vj)
    return vj


def piper_line(lid, voice, text, fx):
    """Piper take with [pause] gaps + segment-spread word timings; pitch factor per character; whisper fx."""
    out, js = os.path.join(AUDIO, f"{lid}.mp3"), os.path.join(AUDIO, f"{lid}.json")
    if os.path.exists(out) and os.path.exists(js):
        return
    model, ls, pitch = VOICES[voice][3]
    pieces, spans, cur = [np.zeros(int(0.1 * SR), np.float32)], [], 0.1
    for k, (seg, pause) in enumerate(NA._segments(text)):
        wav = os.path.join(AUDIO, f"tmp_{lid}_{k}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", os.path.join(PIPER, model + ".onnx"), "-f", wav, "--length-scale", str(ls)],
                       input=seg.encode(), check=True, capture_output=True)
        if pitch != 1.0:
            w2 = wav[:-4] + "_p.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", f"aresample={SR},asetrate={int(SR * pitch)},aresample={SR},atempo={1 / pitch:.4f}",
                            "-ac", "1", w2], check=True)
            os.replace(w2, wav)
        sig = AP.decode(wav).mean(axis=0)
        os.remove(wav)
        nz = np.where(np.abs(sig) > np.abs(sig).max() * 0.02)[0]
        sig = sig[max(0, nz[0] - 300): nz[-1] + 300]
        spans.append((seg, cur, cur + len(sig) / SR))
        pieces.append(sig.astype(np.float32))
        cur += len(sig) / SR
        if pause:
            pieces.append(np.zeros(int(pause * SR), np.float32))
            cur += pause
    pieces.append(np.zeros(int(0.15 * SR), np.float32))
    x = np.concatenate(pieces)
    if fx == "whisper":
        x = NA.whisperize(x) * 0.8 + x / np.abs(x).max() * 0.25
    elif fx == "halfwhisper":
        x = NA.whisperize(x) * 0.55 + x / np.abs(x).max() * 0.5
    NA._write(out, x / max(1e-6, np.abs(x).max()) * 0.85)
    masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
    ws = [(m.start(), m.end()) for m in re.finditer(r"\S+", masked)]
    chars, st, en = list(text), [0.0] * len(text), [0.0] * len(text)
    wi = 0
    for seg, a0, a1 in spans:
        sub = ws[wi:wi + len(seg.split())]
        wi += len(seg.split())
        tot = sum(b - a + 1.5 for a, b in sub) or 1
        c = a0
        for a, b in sub:
            wd = (a1 - a0) * (b - a + 1.5) / tot
            for i in range(a, b):
                st[i], en[i] = c + wd * (i - a) / (b - a), c + wd * (i - a + 1) / (b - a)
            c += wd
    _save(js, {"text": text, "chars": chars, "start": st, "end": en, "tts": "piper", "voice": model})


def group_scream():
    """ALL: four voices screaming at once (layered, slightly detuned)."""
    out, js = os.path.join(AUDIO, "a14.mp3"), os.path.join(AUDIO, "a14.json")
    if os.path.exists(out) and os.path.exists(js):
        return
    layers = []
    for role in VOICES:
        model, _, pitch = VOICES[role][3]
        wav = os.path.join(AUDIO, f"tmp_scream_{role}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", os.path.join(PIPER, model + ".onnx"), "-f", wav, "--length-scale", "2.2"],
                       input="Aaaaaaaaaaah!".encode(), check=True, capture_output=True)
        s = AP.decode(wav).mean(axis=0)
        os.remove(wav)
        layers.append(s / max(1e-6, np.abs(s).max()))
    n = max(len(s) for s in layers)
    x = sum(np.pad(s, (0, n - len(s))) for s in layers)
    t = np.arange(n) / SR
    x = x * (1 + 0.25 * np.sin(2 * np.pi * 7 * t))
    NA._write(out, x / np.abs(x).max() * 0.9)
    text = "[screams] AAAAAAAH!"
    st = [0.1] * len(text)
    en = [n / SR - 0.1] * len(text)
    _save(js, {"text": text, "chars": list(text), "start": st, "end": en, "tts": "piper (4 voices layered)"})


def generate_all():
    os.makedirs(AUDIO, exist_ok=True)
    client = AP.get_client()                       # stops with an exact fix if key/network are wrong
    vj = ensure_voices(client)
    usage = _load(os.path.join(AUDIO, "elevenlabs_usage.json"), {"tts_characters": 0, "sfx_seconds": 0.0, "engine": None})
    missing = [l for l in LINES if not os.path.exists(os.path.join(AUDIO, f"{l[0]}.mp3"))]
    need = sum(len(l[2]) for l in missing) + 20
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if missing and left >= need:
        import base64
        for lid, voice, text, fx in missing:
            r = client.text_to_speech.convert_with_timestamps(voice_id=vj[voice]["voice_id"], text=text, model_id=AP.TTS_MODEL,
                                                             output_format="mp3_44100_128")
            open(os.path.join(AUDIO, f"{lid}.mp3"), "wb").write(base64.b64decode(r.audio_base_64))
            a = r.alignment
            _save(os.path.join(AUDIO, f"{lid}.json"), {"text": text, "chars": list(a.characters), "tts": "elevenlabs",
                                                       "start": list(a.character_start_times_seconds), "end": list(a.character_end_times_seconds)})
            usage["tts_characters"] += len(text)
        usage["engine"] = "elevenlabs"
    elif missing:
        print(f"  {need} characters needed, {left} ElevenLabs credits left -> Piper for {len(missing)} lines")
        for lid, voice, text, fx in missing:
            piper_line(lid, voice, text, fx)
        usage["engine"] = "piper (gary: ryan, mother: jenny_dioco, lost guy: bryce, boss: alan)"
    group_scream()
    _save(os.path.join(AUDIO, "elevenlabs_usage.json"), usage)
    make_sfx()
    return usage


# ==========================================================================
# SFX
# ==========================================================================
def make_sfx():
    rng = np.random.default_rng(21)
    T = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731

    def old(name):
        for d in OLD:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return AP.decode(p)
        raise FileNotFoundError(name)
    for dst, src in {"sfx_record_scratch.mp3": "sfx_record_scratch.mp3", "sfx_zoom.mp3": "sfx_window_whoosh.mp3",
                     "sfx_drone.mp3": "sfx_drone_synth.mp3"}.items():
        p = os.path.join(AUDIO, dst)
        if not os.path.exists(p):
            NA._write(p, old(src))
    S = {}
    t = T(10.0)
    S["sfx_breakroom_synth.mp3"] = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 60, 900) * 0.3 + np.sin(2 * np.pi * 120 * t) * 0.04
    t = T(0.5)
    S["sfx_light_click_synth.mp3"] = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 1500, 8000) * np.exp(-t * 90) + \
        np.sin(2 * np.pi * 120 * t) * 0.3 * (t > 0.05) * np.exp(-(t - 0.05) * 3)
    t = T(2.0)
    S["sfx_microwave_synth.mp3"] = (np.sign(np.sin(2 * np.pi * 120 * t)) * 0.12 + AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 200, 1500) * 0.3) * (t < 1.5) + \
        np.sin(2 * np.pi * 2093 * t) * np.exp(-np.clip(t - 1.5, 0, None) * 5) * (t >= 1.5)
    t = T(1.6)
    S["sfx_coffee_synth.mp3"] = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 400, 3000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * t / 1.6)
    t = T(1.4)
    bd = np.zeros(len(t), np.float32)
    for s0, f0 in ((0.0, 190), (0.18, 140)):
        m = t >= s0
        tt = t[m] - s0
        bd[m] += np.sin(2 * np.pi * (f0 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
    m = t >= 0.42
    bd[m] += AP._bp(rng.normal(0, 1, m.sum()).astype(np.float32), 5000, 12000) * np.exp(-(t[m] - 0.42) * 3.5) * 0.8
    S["sfx_badumtss_synth.mp3"] = bd
    t = T(0.95)
    f = np.interp(t, [0, 0.35, 0.95], [700, 1700, 500])
    S["sfx_slide_whistle_synth.mp3"] = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))) / SR) * np.sin(np.pi * t / 0.95)
    t = T(0.6)
    f = np.interp(t, [0, 0.15, 0.6], [650, 950, 520])
    ph = 2 * np.pi * np.cumsum(f) / SR
    S["sfx_meow_synth.mp3"] = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * np.sin(np.pi * t / 0.6) ** 0.7 * 0.6
    # cheerful jazzy elevator loop (quiet): Cmaj7 Am7 Dm7 G7, electric piano + walking bass + brushes, 100 bpm
    beat = 0.6
    t = T(beat * 16)
    x = np.zeros(len(t), np.float32)
    chords = [(261.6, 329.6, 392.0, 493.9), (220.0, 261.6, 329.6, 392.0), (293.7, 349.2, 440.0, 523.3), (196.0, 246.9, 293.7, 349.2)]
    bass = [130.8, 164.8, 196.0, 220.0, 110.0, 130.8, 164.8, 146.8, 146.8, 174.6, 220.0, 196.0, 98.0, 123.5, 146.8, 174.6]
    for b in range(16):
        s0 = b * beat
        m = t >= s0
        tt = t[m] - s0
        x[m] += np.sin(2 * np.pi * bass[b] * tt) * np.exp(-tt * 4) * 0.35
        if b % 4 in (0, 2):
            for fr in chords[b // 4]:
                x[m] += (np.sin(2 * np.pi * fr * tt) + 0.3 * np.sin(4 * np.pi * fr * tt)) * np.exp(-tt * 2.5) * 0.08
        s1 = s0 + beat * 0.66
        m2 = t >= s1
        x[m2] += AP._bp(rng.normal(0, 1, m2.sum()).astype(np.float32), 6000, 12000) * np.exp(-(t[m2] - s1) * 30) * 0.15
    S["sfx_elevator_jazz_synth.mp3"] = x
    for name, x in S.items():
        p = os.path.join(AUDIO, name)
        if not os.path.exists(p):
            x = np.asarray(x, np.float32)
            NA._write(p, x / max(1e-6, np.abs(x).max()) * 0.8)


# ==========================================================================
# Timeline + timings
# ==========================================================================
def build_timeline():
    ids = [l[0] for l in LINES] + ["a14"]
    durs = {i: AP.decode(os.path.join(AUDIO, f"{i}.mp3")).shape[1] / SR for i in ids}
    fixed = flex = 0.0
    for _, _, beats in BEATS:
        for b in beats:
            if b[0] == "wait":
                fixed += b[1]
            elif b[0] == "flex":
                flex += b[1]
            elif b[0] == "line":
                fixed += durs[b[1]]
    scale = max(0.5, (TARGET - fixed) / flex)
    voice_of = {l[0]: l[1] for l in LINES}
    voice_of["a14"] = "all"
    t = 0.0
    scenes, lines, marks = [], {}, {}
    for key, name, beats in BEATS:
        st = t
        for b in beats:
            if b[0] == "wait":
                t += b[1]
            elif b[0] == "flex":
                t += b[1] * scale
            elif b[0] == "mark":
                marks[b[1]] = round(t, 3)
            else:
                lid = b[1]
                al = _load(os.path.join(AUDIO, f"{lid}.json"), None)
                text = "".join(al["chars"])
                masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
                words = [{"word": m.group(0), "start": round(t + al["start"][m.start()], 3), "end": round(t + al["end"][m.end() - 1], 3),
                          "punch": m.group(0) in PUNCH.get(lid, [])} for m in re.finditer(r"\S+", masked)]
                sig = AP.decode(os.path.join(AUDIO, f"{lid}.mp3"))
                lines[lid] = {"id": lid, "scene": key, "speaker": voice_of[lid], "text": text, "file": f"audio/{lid}.mp3",
                              "start": round(t, 3), "duration": round(durs[lid], 3), "words": words, "mouth": AP.mouth_envelope(sig)}
                t += durs[lid]
        scenes.append({"scene": key, "name": name, "start": round(st, 3), "end": round(t, 3)})
    punch = sorted(w["start"] for L in lines.values() for w in L["words"] if w["punch"])
    first = {}
    for L in lines.values():
        ps = [w["start"] for w in L["words"] if w["punch"]]
        if ps:
            first[L["id"]] = ps[0]
    return {"total": round(t, 3), "scenes": scenes, "lines": lines, "marks": marks, "punch": punch, "punch_by_line": first}


def save_timings(tl, engine):
    _save(TIMINGS_JSON, {"voice_engine": engine, "total_seconds": tl["total"], "scenes": tl["scenes"], "marks": tl["marks"],
                         "punchlines": tl["punch_by_line"],
                         "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]})


# ==========================================================================
# Mix
# ==========================================================================
def build_mix(tl, out_wav):
    m, P = tl["marks"], tl["punch_by_line"]
    total = tl["total"]
    n = int(round(total * SR))
    bus = np.zeros((2, n), np.float32)
    music = np.zeros((2, n), np.float32)

    def S(name):
        return AP.decode(os.path.join(AUDIO, name)).mean(axis=0)

    def put(x, at, gain=1.0, length=None, fade=0.03, pan=0.0, target=None):
        target = bus if target is None else target
        x = x.mean(axis=0) if x.ndim == 2 else x
        s = int(at * SR)
        if length is not None:
            L = max(1, int(length * SR))
            x = np.tile(x, int(np.ceil(L / len(x))))[:L].copy()
            f = int(fade * SR)
            if f and len(x) > 2 * f:
                x[:f] *= np.linspace(0, 1, f)
                x[-f:] *= np.linspace(1, 0, f)
        a = (pan + 1) * np.pi / 4
        st = np.stack([x * np.cos(a) * 1.414, x * np.sin(a) * 1.414]) * 0.7
        e = min(n, s + st.shape[1])
        if e > s:
            target[:, s:e] += st[:, :e - s] * gain

    pans = {"gary": -0.35, "mother": 0.35, "lost": -0.15, "boss": 0.15, "all": 0.0}
    for L in tl["lines"].values():
        put(S(os.path.basename(L["file"])), L["start"], 1.0, pan=pans[L["speaker"]])
    # hook: creepy drone -> light click -> record scratch (drone stops)
    put(S("sfx_drone.mp3"), 0.0, 0.6, length=1.45, fade=0.2)
    put(S("sfx_light_click_synth.mp3"), 1.0, 0.8)
    put(S("sfx_record_scratch.mp3"), 1.45, 0.8)
    # break room bed + quiet elevator jazz under the dialogue
    put(S("sfx_breakroom_synth.mp3"), 2.0, 0.25, length=total - 2.0, fade=0.5)
    put(S("sfx_elevator_jazz_synth.mp3"), 2.0, 0.22, length=m["flicker"] - 2.0, fade=0.4, target=music)
    put(S("sfx_elevator_jazz_synth.mp3"), m["title"] - 0.2, 0.25, length=total - m["title"] + 0.2, fade=0.4, target=music)
    # gags
    put(S("sfx_coffee_synth.mp3"), m["room"] + 0.2, 0.4, pan=-0.3)
    put(S("sfx_badumtss_synth.mp3"), m["badum1"], 0.8)
    put(S("sfx_zoom.mp3"), P["g03"] - 0.05, 0.5)
    put(S("sfx_microwave_synth.mp3"), m["micro"] - 1.4, 0.55, pan=0.4)
    put(S("sfx_zoom.mp3"), P["g05"] - 0.05, 0.5)
    put(S("sfx_zoom.mp3"), P["m06"] - 0.05, 0.5)
    put(S("sfx_zoom.mp3"), P["g08"] - 0.05, 0.4)
    put(S("sfx_slide_whistle_synth.mp3"), m["freeze1"] - 0.2, 0.7)
    put(S("sfx_zoom.mp3"), P["b10"] - 0.05, 0.5)
    put(S("sfx_zoom.mp3"), P["b11"] - 0.05, 0.5)
    put(S("sfx_zoom.mp3"), P["g13"] - 0.05, 0.4)
    put(S("sfx_drone.mp3"), m["flicker"], 0.6, length=m["turn"] - m["flicker"], fade=0.3)
    for k in range(4):
        put(S("sfx_light_click_synth.mp3"), m["flicker"] + 0.2 + k * 0.33, 0.4)
    put(S("sfx_meow_synth.mp3"), m["kitten"] + 0.15, 0.7, pan=0.2)
    put(S("sfx_slide_whistle_synth.mp3"), m["freeze2"] - 0.1, 0.5)
    put(S("sfx_badumtss_synth.mp3"), m["badum2"], 0.8)
    # pauses before punchlines: music only (no room tone)
    for lid in ("g03", "l09"):
        a = P[lid] - 0.6
        bus[:, int(a * SR):int((a + 0.5) * SR)] *= 0.15
    # 1 s of silence before the kitten
    bus[:, int(m["turn"] * SR):int(m["kitten"] * SR)] = 0
    music[:, int(m["flicker"] * SR):int(m["title"] * SR) - int(0.2 * SR)] *= 0
    # duck music under voices
    vox = np.zeros(n, np.float32)
    for L in tl["lines"].values():
        a, b = int(L["start"] * SR), int((L["start"] + L["duration"]) * SR)
        vox[a:b] = 1
    k = int(0.25 * SR)
    vox = np.clip(np.convolve(vox, np.ones(k) / k, mode="same"), 0, 1)
    out = bus + music * (1 - 0.6 * vox)
    out = np.tanh(out * 1.1) / np.tanh(1.1)
    out *= 0.9 / max(1e-6, np.abs(out).max())
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((out.T * 32767).astype(np.int16).tobytes())
