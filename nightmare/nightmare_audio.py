"""
Audio for "THE NIGHTMARE WORLD" (VOICE FIRST, stereo, built for headphones).

Voices: NARRATOR + MOTHER. ElevenLabs (Voice Design -> voices.json, eleven_v3 + timestamps) when the account
has enough credits for every line; otherwise local Piper voices (the series' fallback). The DOUBLE is never a
new voice: it is the narrator's audio pitched down slightly with a quiet reversed copy layered in (ffmpeg).
[whispers] lines are turned into real whispers with a noise-excited channel vocoder.

SFX: this account's existing ElevenLabs files are reused where they fit (horror sting x2, door, phone, breathing,
glass); everything else (drone, clock, drips, wet steps, humming, knife, heartbeat, bubbles, panned whispers)
is synthesised. Sound design rules: silence before each scare, hard L/R whisper panning, underwater muffling.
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
import audio_pipeline as AP  # noqa: E402

AUDIO = os.path.join(HERE, "audio")
VOICES_JSON = os.path.join(HERE, "voices.json")
TIMINGS_JSON = os.path.join(HERE, "timings.json")
PIPER = os.path.join(HERE, "..", "manhua_extra", ".cache", "piper")
OLD = [os.path.join(HERE, "..", "horror_useless", "audio"), os.path.join(HERE, "..", "manhua_extra", "audio", "part3")]
SR = AP.SR
TARGET = 142.0                      # final length (2:22), inside 2:12-2:30

VOICES = {
    "narrator": ("Nightmare Narrator", "Young male, 20s, quiet, shaky breathing, whispering inner monologue, close mic, "
                                       "getting more terrified over time", ("bIHbv24MWmeRgasZH58o", "Will"),
                 ("en_US-bryce-medium", 1.1)),
    "mother": ("Nightmare Mother", "Warm middle-aged woman, but speaking too slowly and too sweetly, unnaturally calm, "
                                   "uncanny, like something imitating a mother", ("XrExE9yKIg1WjnnlVkGX", "Matilda"),
               ("en_GB-jenny_dioco-medium", 1.5)),
}

# (id, voice, text, post-processing)
LINES = [
    ("h00", "narrator", "[whispers] Don't wake up.", "double+whisper"),
    ("n01", "narrator", "[whispers] I always have the same nightmare. [pause] Tonight, I think I didn't wake up from it.", "whisper"),
    ("n02", "narrator", "[breathing heavily] Everything is my house... but nothing is right.", "shaky"),
    ("m03", "mother", "[slowly] Sweetie... dinner's ready.", "uncanny"),
    ("n04", "narrator", "[whispers] Mom? What are you making?", "whisper"),
    ("m05", "mother", "[softly] Your favorite.", "uncanny"),
    ("n06", "narrator", "[breathing heavily] The stairs had twelve steps. I've counted fifty.", "shaky"),
    ("d07", "narrator", "[slowly] You know why you're here.", "double"),
    ("n08", "narrator", "[crying] I don't! I don't know!", "crying"),
    ("d09", "narrator", "[whispers] You do. You just made yourself forget.", "double+whisper"),
    ("d10", "narrator", "[softly] Every nightmare you ever had... I kept them. [pause] All of them. For you.", "double"),
    ("n11", "narrator", "[screams] Wake up. Wake up. WAKE UP!", "muffled"),
    ("n12", "narrator", "[softly] It was just a dream.", "shaky"),
    ("m13", "mother", "Sweetie... breakfast is ready.", "uncanny+far"),
    ("d14", "narrator", "[whispers] You never woke up.", "double+whisper"),
]
SPEAKER = {l[0]: ("double" if "double" in l[3] else l[1]) for l in LINES}

# ("wait", s) | ("flex", s) dread pause that stretches to hit TARGET | ("line", id) | ("mark", name) | ("until", t)
BEATS = [
    ("D", "Disclaimer (headphones)", [("mark", "disc"), ("wait", 2.0)]),
    ("H", "Hook: the bloody smile", [("mark", "hook"), ("wait", 0.35), ("line", "h00"), ("until", 4.0)]),
    ("1", "Bedroom, 3:33", [("flex", 2.2), ("line", "n01"), ("mark", "sleep"), ("flex", 2.6)]),
    ("2", "The wrong house", [("mark", "wake1"), ("flex", 2.6), ("line", "n02"), ("mark", "photos"), ("flex", 5.0)]),
    ("3", "Kitchen: Mother (SCARE 1)", [("mark", "kitchen"), ("flex", 3.0), ("line", "m03"), ("wait", 0.8), ("line", "n04"),
                                       ("wait", 1.0), ("line", "m05"), ("mark", "turn"), ("wait", 1.8), ("mark", "silence1"),
                                       ("wait", 1.0), ("mark", "scare1"), ("wait", 2.6)]),
    ("4", "The endless hallway", [("mark", "hall"), ("flex", 2.2), ("line", "n06"), ("flex", 4.0)]),
    ("5", "The mirror", [("mark", "mirror"), ("flex", 3.0), ("mark", "stopcopy"), ("wait", 1.5), ("line", "d07"), ("wait", 0.6),
                         ("line", "n08"), ("wait", 0.6), ("line", "d09"), ("flex", 2.0)]),
    ("6", "Phone call from ME + nightmares", [("mark", "ring"), ("wait", 2.6), ("mark", "answer"), ("wait", 2.2), ("line", "d10"),
                                             ("wait", 0.4), ("mark", "montage"), ("wait", 6.8)]),
    ("7", "The bathtub", [("mark", "tub"), ("flex", 3.2), ("line", "n11"), ("mark", "under"), ("wait", 3.4)]),
    ("8", "Morning... 3:33 (SCARE 2)", [("mark", "morning"), ("wait", 1.6), ("mark", "relief"), ("wait", 5.0), ("line", "n12"),
                                       ("wait", 1.2), ("line", "m13"), ("mark", "walk"), ("flex", 2.6), ("mark", "clock333"),
                                       ("wait", 2.2), ("mark", "turn2"), ("wait", 2.6), ("line", "d14"), ("mark", "silence2"),
                                       ("wait", 1.0), ("mark", "scare2"), ("wait", 1.3), ("mark", "black"), ("wait", 2.0),
                                       ("mark", "sleepwell"), ("wait", 3.4)]),
]


def _load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d


def _save(p, d):
    with open(p, "w") as f:
        json.dump(d, f, indent=2)


def _write(path, x):
    x = np.atleast_2d(x)
    tmp = path[:-4] + ".wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(x.shape[0])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x.T, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-b:a", "192k", path], check=True)
    os.remove(tmp)


# ==========================================================================
# Voices
# ==========================================================================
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
            vj[role] = {"voice_id": fid, "name": fname, "description": desc,
                        "source": "premade fallback (Voice Design needs a paid ElevenLabs plan)"}
    vj["double"] = {"same_as": "narrator", "note": "narrator audio pitched down + quiet reversed copy (ffmpeg), not a new voice"}
    _save(VOICES_JSON, vj)
    return vj


def _segments(text):
    parts = re.split(r"(\[long pause\]|\[pause\])", text)
    out = []
    for i in range(0, len(parts), 2):
        seg = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", parts[i])).strip()
        pause = (1.6 if parts[i + 1] == "[long pause]" else 0.7) if i + 1 < len(parts) else 0.0
        if seg:
            out.append((seg, pause))
        elif out:
            out[-1] = (out[-1][0], out[-1][1] + pause)
    return out


def piper_raw(lid, voice, text):
    """Raw Piper take (+ character timings spread over each spoken segment)."""
    raw, js = os.path.join(AUDIO, f"raw_{lid}.mp3"), os.path.join(AUDIO, f"{lid}.json")
    if os.path.exists(raw) and os.path.exists(js):
        return
    model, ls = VOICES[voice][3]
    pieces, spans, cur = [np.zeros(int(0.12 * SR), np.float32)], [], 0.12
    for k, (seg, pause) in enumerate(_segments(text)):
        wav = os.path.join(AUDIO, f"tmp_{lid}_{k}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", os.path.join(PIPER, model + ".onnx"), "-f", wav,
                        "--length-scale", str(ls)], input=seg.encode(), check=True, capture_output=True)
        sig = AP.decode(wav).mean(axis=0)
        os.remove(wav)
        nz = np.where(np.abs(sig) > np.abs(sig).max() * 0.02)[0]
        sig = sig[max(0, nz[0] - 300): nz[-1] + 300]
        spans.append((seg, cur, cur + len(sig) / SR))
        pieces += [sig.astype(np.float32)]
        cur += len(sig) / SR
        if pause:
            pieces.append(np.zeros(int(pause * SR), np.float32))
            cur += pause
    pieces.append(np.zeros(int(0.2 * SR), np.float32))
    _write(raw, np.concatenate(pieces))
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


def whisperize(x):
    """Channel vocoder with a noise carrier: turns voiced speech into a real whisper."""
    n = len(x)
    rng = np.random.default_rng(1)
    noise = rng.normal(0, 1, n).astype(np.float32)
    edges = np.geomspace(250, 7500, 17)
    out = np.zeros(n, np.float32)
    k = int(0.012 * SR)
    win = np.ones(k, np.float32) / k
    for lo, hi in zip(edges[:-1], edges[1:]):
        band = AP._bp(x, lo, hi)
        env = np.sqrt(np.convolve(band ** 2, win, mode="same"))
        out += AP._bp(noise, lo, hi) * env
    return out / max(1e-6, np.abs(out).max())


def process(lid, how):
    """Final voice file from the raw take: whisper / double / uncanny / muffled / crying / shaky."""
    out = os.path.join(AUDIO, f"{lid}.mp3")
    if os.path.exists(out):
        return
    raw = os.path.join(AUDIO, f"raw_{lid}.mp3")
    x = AP.decode(raw).mean(axis=0)
    t = np.arange(len(x)) / SR
    if "double" in how:                                         # pitched down + reversed copy, close and dry
        tmp = os.path.join(AUDIO, f"tmp_{lid}_dbl.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                        f"asetrate={int(SR * 0.88)},aresample={SR},atempo={1 / 0.88:.4f}", "-ac", "1", tmp], check=True)
        y = AP.decode(tmp).mean(axis=0)
        os.remove(tmp)
        y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
        x = y + y[::-1] * 0.16
    if "whisper" in how:
        x = whisperize(x) * 0.8 + x / max(1e-6, np.abs(x).max()) * 0.28
    if "uncanny" in how:                                        # a second, slightly detuned copy: "imitating a mother"
        tmp = os.path.join(AUDIO, f"tmp_{lid}_unc.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                        f"asetrate={int(SR * 1.025)},aresample={SR},atempo={1 / 1.025:.4f}", "-ac", "1", tmp], check=True)
        y = AP.decode(tmp).mean(axis=0)
        os.remove(tmp)
        y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
        x = x + np.roll(y, int(0.018 * SR)) * 0.45
    if "far" in how:
        x = AP._bp(x, 200, 2600)
        x = x + np.roll(x, int(0.21 * SR)) * 0.35 + np.roll(x, int(0.43 * SR)) * 0.2
    if "muffled" in how:
        x = AP._bp(x, 60, 650) * 2.5
    if "crying" in how:
        x = x * (0.75 + 0.25 * np.sin(2 * np.pi * 6.5 * t))
    if "shaky" in how:
        x = x * (0.85 + 0.15 * np.sin(2 * np.pi * 4.8 * t))
    _write(out, x / max(1e-6, np.abs(x).max()) * 0.85)


def generate_all():
    os.makedirs(AUDIO, exist_ok=True)
    client = AP.get_client()                        # stops with an exact fix if key/network are wrong
    vj = ensure_voices(client)
    usage = _load(os.path.join(AUDIO, "elevenlabs_usage.json"), {"tts_characters": 0, "sfx_seconds": 0.0, "engine": None})
    missing = [l for l in LINES if not os.path.exists(os.path.join(AUDIO, f"raw_{l[0]}.mp3"))]
    need = sum(len(l[2]) for l in missing)
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if missing and left >= need:
        for lid, voice, text, _ in missing:          # eleven_v3 with timestamps, same caching as the series
            import base64
            r = client.text_to_speech.convert_with_timestamps(voice_id=vj[voice]["voice_id"], text=text, model_id=AP.TTS_MODEL,
                                                             output_format="mp3_44100_128")
            open(os.path.join(AUDIO, f"raw_{lid}.mp3"), "wb").write(base64.b64decode(r.audio_base_64))
            a = r.alignment
            _save(os.path.join(AUDIO, f"{lid}.json"), {"text": text, "chars": list(a.characters), "tts": "elevenlabs",
                                                       "start": list(a.character_start_times_seconds),
                                                       "end": list(a.character_end_times_seconds)})
            usage["tts_characters"] += len(text)
        usage["engine"] = "elevenlabs"
    elif missing:
        print(f"  {need} characters needed, {left} ElevenLabs credits left -> Piper for {len(missing)} lines")
        for lid, voice, text, _ in missing:
            piper_raw(lid, voice, text)
        usage["engine"] = "piper (narrator: en_US-bryce-medium, mother: en_GB-jenny_dioco-medium)"
    for lid, _, _, how in LINES:
        process(lid, how)
    _save(os.path.join(AUDIO, "elevenlabs_usage.json"), usage)
    make_sfx()
    return usage


# ==========================================================================
# SFX
# ==========================================================================
def _old(name):
    for d in OLD:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return AP.decode(p)
    raise FileNotFoundError(name)


def make_sfx():
    rng = np.random.default_rng(7)
    t_ = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    reuse = {"sfx_sting.mp3": "sfx_jump_sting.mp3", "sfx_door_open.mp3": "sfx_closet_creak.mp3",
             "sfx_phone_src.mp3": "sfx_phone_ring.mp3", "sfx_breathing.mp3": "sfx_killer_breathing.mp3",
             "sfx_glass.mp3": "sfx_glass_crack.mp3"}
    for dst, src in reuse.items():
        p = os.path.join(AUDIO, dst)
        if not os.path.exists(p):
            _write(p, _old(src))
    synth = {}
    t = t_(12.0)
    synth["sfx_drone_synth.mp3"] = (np.sin(2 * np.pi * 36 * t) + 0.8 * np.sin(2 * np.pi * 36.4 * t) + 0.4 * np.sin(2 * np.pi * 54.3 * t)
                                    + AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 20, 120) * 2) * 0.25
    t = t_(1.0)
    tick = np.zeros(len(t), np.float32)
    for s0 in (0.0, 0.5):
        m = (t >= s0) & (t < s0 + 0.03)
        tick[m] = (np.sin(2 * np.pi * (2400 if s0 == 0 else 1900) * (t[m] - s0)) * np.exp(-(t[m] - s0) * 160)).astype(np.float32)
    synth["sfx_clock_synth.mp3"] = tick * 0.6
    t = t_(0.5)
    synth["sfx_drip_synth.mp3"] = np.sin(2 * np.pi * (900 + 1400 * np.exp(-t * 30)) * t) * np.exp(-t * 18) * 0.6
    t = t_(0.45)
    synth["sfx_wetstep_synth.mp3"] = (np.sin(2 * np.pi * 70 * t) * np.exp(-t * 18) + AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 300, 2500)
                                      * np.exp(-((t - 0.08) ** 2) / 0.002) * 0.6) * 0.7
    t = t_(0.5)
    synth["sfx_chop_synth.mp3"] = (np.sin(2 * np.pi * 110 * t) * np.exp(-t * 35) + AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 400, 3000)
                                   * np.exp(-((t - 0.05) ** 2) / 0.003) * 0.9) * 0.7
    # distant child humming an original lullaby (nasal 'mm' formant, vibrato), far away
    notes = [(587.3, .6), (659.3, .6), (587.3, .6), (493.9, 1.2), (440, .6), (493.9, .6), (587.3, 1.6), (0, .6),
             (493.9, .6), (440, .6), (392, 1.2), (440, .6), (493.9, 2.0)]
    hum = []
    for f, d in notes:
        tt = t_(d)
        if f == 0:
            hum.append(np.zeros(len(tt), np.float32))
            continue
        ph = 2 * np.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * tt))) / SR
        v = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * np.minimum(1, tt / 0.08) * np.minimum(1, (d - tt) / 0.12)
        hum.append(v.astype(np.float32))
    h = np.concatenate(hum)
    h = AP._bp(h, 200, 1800)
    h = h + np.roll(h, int(0.25 * SR)) * 0.4 + np.roll(h, int(0.55 * SR)) * 0.25
    synth["sfx_child_humming_synth.mp3"] = h * 0.4
    t = t_(1.0)
    beat = np.zeros(len(t), np.float32)
    for s0, a in ((0.0, 1.0), (0.24, 0.7)):
        m = t >= s0
        tt = t[m] - s0
        beat[m] += (np.sin(2 * np.pi * (45 + 25 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * a).astype(np.float32)
    synth["sfx_heartbeat_synth.mp3"] = beat * 0.9
    t = t_(4.0)
    bub = np.zeros(len(t), np.float32)
    for k in range(40):
        s0 = rng.uniform(0, 3.8)
        m = (t > s0) & (t < s0 + 0.08)
        tt = t[m] - s0
        bub[m] += (np.sin(2 * np.pi * rng.uniform(250, 700) * (1 + 3 * tt) * tt) * np.exp(-tt * 40)).astype(np.float32)
    synth["sfx_bubbles_synth.mp3"] = AP._bp(bub, 60, 900) * 0.8
    t = t_(3.0)
    birds = np.zeros(len(t), np.float32)
    for k in range(14):
        s0 = rng.uniform(0, 2.8)
        m = (t > s0) & (t < s0 + 0.09)
        tt = t[m] - s0
        birds[m] += (np.sin(2 * np.pi * (3200 + 9000 * tt) * tt) * np.sin(np.pi * tt / 0.09) * 0.3).astype(np.float32)
    synth["sfx_birds_synth.mp3"] = birds
    for name, x in synth.items():
        p = os.path.join(AUDIO, name)
        if not os.path.exists(p):
            _write(p, np.asarray(x, np.float32) / max(1e-6, np.abs(x).max()) * 0.8)
    # panned whispers: vocoded, reversed fragments of my own lines
    p = os.path.join(AUDIO, "sfx_whispers_synth.mp3")
    if not os.path.exists(p):
        a = AP.decode(os.path.join(AUDIO, "raw_n01.mp3")).mean(axis=0)
        b = AP.decode(os.path.join(AUDIO, "raw_d09.mp3")).mean(axis=0)
        wa, wb = whisperize(a[::-1]), whisperize(b)
        n = max(len(wa), len(wb))
        L = np.pad(wa, (0, n - len(wa)))
        R = np.pad(wb, (0, n - len(wb)))
        _write(p, np.stack([L * 0.7, R * 0.7]))


# ==========================================================================
# Timeline (flex pauses stretched so the video lands on TARGET seconds)
# ==========================================================================
def _line_dur(lid):
    return AP.decode(os.path.join(AUDIO, f"{lid}.mp3")).shape[1] / SR


def build_timeline():
    durs = {l[0]: _line_dur(l[0]) for l in LINES}
    fixed = flex = 0.0
    for _, _, beats in BEATS:
        for b in beats:
            if b[0] == "wait":
                fixed += b[1]
            elif b[0] == "flex":
                flex += b[1]
            elif b[0] == "line":
                fixed += durs[b[1]]
    fixed += max(0.0, 4.0 - (2.0 + 0.35 + durs["h00"]))
    scale = max(0.6, (TARGET - fixed) / flex)
    t = 0.0
    scenes, lines, marks = [], {}, {}
    for key, name, beats in BEATS:
        st = t
        for b in beats:
            if b[0] == "wait":
                t += b[1]
            elif b[0] == "flex":
                t += b[1] * scale
            elif b[0] == "until":
                t = max(t, b[1])
            elif b[0] == "mark":
                marks[b[1]] = round(t, 3)
            else:
                lid = b[1]
                al = _load(os.path.join(AUDIO, f"{lid}.json"), None)
                text = "".join(al["chars"])
                masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
                words = [{"word": m.group(0), "start": round(t + al["start"][m.start()], 3),
                          "end": round(t + al["end"][m.end() - 1], 3)} for m in re.finditer(r"\S+", masked)]
                sig = AP.decode(os.path.join(AUDIO, f"{lid}.mp3"))
                lines[lid] = {"id": lid, "scene": key, "speaker": SPEAKER[lid], "text": text, "file": f"audio/{lid}.mp3",
                              "start": round(t, 3), "duration": round(durs[lid], 3), "words": words,
                              "mouth": AP.mouth_envelope(sig)}
                t += durs[lid]
        scenes.append({"scene": key, "name": name, "start": round(st, 3), "end": round(t, 3)})
    return {"total": round(t, 3), "scenes": scenes, "lines": lines, "marks": marks, "flex_scale": round(scale, 3)}


def save_timings(tl, engine):
    _save(TIMINGS_JSON, {"voice_engine": engine, "total_seconds": tl["total"], "scenes": tl["scenes"], "marks": tl["marks"],
                         "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]})


# ==========================================================================
# Mix (stereo)
# ==========================================================================
def build_mix(tl, out_wav):
    m = tl["marks"]
    total = tl["total"]
    n = int(round(total * SR))
    bus = np.zeros((2, n), np.float32)

    def S(name):
        return AP.decode(os.path.join(AUDIO, name))

    def pan(x, p):                                   # equal-power pan, p in [-1, 1]
        mono = x.mean(axis=0) if x.ndim == 2 else x
        a = (p + 1) * np.pi / 4
        return np.stack([mono * np.cos(a), mono * np.sin(a)])

    def put(x, at, gain=1.0, length=None, fade=0.05):
        x = np.atleast_2d(x)
        if x.shape[0] == 1:
            x = np.vstack([x, x])
        s = int(at * SR)
        if length is not None:
            L = max(1, int(length * SR))
            x = np.tile(x, int(np.ceil(L / x.shape[1])))[:, :L].copy()
            f = int(fade * SR)
            if f and x.shape[1] > 2 * f:
                x[:, :f] *= np.linspace(0, 1, f)
                x[:, -f:] *= np.linspace(1, 0, f)
        e = min(n, s + x.shape[1])
        if e > s:
            bus[:, s:e] += x[:, :e - s] * gain

    # voices
    for L in tl["lines"].values():
        x = AP.decode(os.path.join(HERE, L["file"]))
        x = x / max(1e-6, np.abs(x).max())
        p = {"mother": 0.15, "double": -0.1}.get(L["speaker"], 0.0)
        if L["id"] == "h00":
            p = -0.6
        if L["id"] == "d14":                         # "very close": right in the left ear
            p = -0.75
        put(pan(x, p), L["start"], 0.9 if L["speaker"] != "mother" else 0.75)

    # drone bed with dynamics (quiet at the disclaimer, gone in the morning, back at the end)
    drone = S("sfx_drone_synth.mp3")
    put(drone, 0.0, 0.06, length=2.0, fade=0.2)
    put(drone, 2.0, 0.22, length=m["morning"] - 2.0, fade=0.6)
    put(drone, m["clock333"], 0.25, length=total - m["clock333"], fade=1.5)
    # disclaimer: one soft whisper travelling LEFT -> RIGHT
    w = S("sfx_whispers_synth.mp3").mean(axis=0)[: int(1.6 * SR)]
    ang = np.linspace(0, np.pi / 2, len(w))
    put(np.stack([w * np.cos(ang), w * np.sin(ang)]), 0.25, 0.55)
    # scene sounds
    put(S("sfx_clock_synth.mp3"), m["hook"] + 2.0, 0.35, length=m["wake1"] - m["hook"] - 2.0, fade=0.3)
    put(S("sfx_breathing.mp3"), m["sleep"] - 0.5, 0.25)
    for k in range(9):
        put(pan(S("sfx_drip_synth.mp3"), 0.4 if k % 2 else -0.3), m["photos"] - 3 + k * 0.9, 0.5)
    put(S("sfx_whispers_synth.mp3"), m["photos"] + 1.0, 0.45)                     # hard L / R
    for k in range(int((m["turn"] - m["kitchen"]) / 0.62)):                        # wet knife chopping
        put(pan(S("sfx_chop_synth.mp3"), 0.25), m["kitchen"] + 0.3 + k * 0.62, 0.7)
    put(S("sfx_sting.mp3"), m["scare1"], 1.0)
    put(S("sfx_heartbeat_synth.mp3"), m["scare1"] + 0.6, 0.6, length=2.0)
    for k in range(int((m["mirror"] - m["hall"]) / 0.42)):                         # running wet steps
        put(pan(S("sfx_wetstep_synth.mp3"), -0.2 if k % 2 else 0.2), m["hall"] + k * 0.42, 0.5)
    put(pan(S("sfx_child_humming_synth.mp3"), 0.85), m["hall"] + 0.8, 0.35)       # far, to the right
    put(S("sfx_breathing.mp3"), m["mirror"], 0.18, length=m["stopcopy"] - m["mirror"] + 1.0, fade=0.4)
    phone = S("sfx_phone_src.mp3")
    phone = np.stack([AP._bp(c, 300, 2500) for c in phone])
    phone = phone + np.roll(phone, int(0.3 * SR), axis=1) * 0.35                    # empty-house echo
    put(pan(phone, 0.5), m["ring"], 0.5, length=m["answer"] - m["ring"], fade=0.1)
    put(S("sfx_breathing.mp3"), m["answer"], 0.35, length=1.8)
    put(S("sfx_whispers_synth.mp3"), m["montage"], 0.4)
    for k in range(4):
        put(S("sfx_drip_synth.mp3"), m["montage"] + k * 1.7, 0.6)
    put(S("sfx_door_open.mp3"), m["tub"] - 0.2, 0.35)
    put(S("sfx_bubbles_synth.mp3"), m["under"] - 1.0, 0.7, length=m["morning"] - m["under"] + 1.0)
    for k in range(6):                                                             # heartbeat slowing down
        put(S("sfx_heartbeat_synth.mp3"), m["under"] + sum(0.7 + 0.15 * j for j in range(k)), 0.8 - 0.1 * k)
    put(S("sfx_birds_synth.mp3"), m["morning"] + 0.5, 0.35, length=m["clock333"] - m["morning"] - 0.5, fade=0.8)
    put(S("sfx_clock_synth.mp3"), m["clock333"], 0.45, length=m["silence2"] - m["clock333"], fade=0.2)
    put(S("sfx_sting.mp3"), m["scare2"], 1.0)
    put(S("sfx_glass.mp3"), m["scare2"] + 0.15, 0.8)
    # underwater muffling: everything low-passed while I'm pulled under
    a, b = int((m["under"] - 0.6) * SR), int(m["morning"] * SR)
    bus[:, a:b] = np.stack([AP._bp(c, 30, 500) for c in bus[:, a:b]]) * 1.8
    # silence is a weapon: 1 s of nothing right before each scare; hard black after scare 2 = drone only
    for key in ("silence1", "silence2"):
        bus[:, int(m[key] * SR):int((m[key] + 1.0) * SR)] = 0
    k = int(m["black"] * SR)
    tail = np.zeros((2, n - k), np.float32)
    dd = np.tile(drone, int(np.ceil((n - k) / drone.shape[1])))[:, : n - k]
    bus[:, k:] = dd * 0.2 * np.linspace(1, 0.6, n - k) + bus[:, k:] * 0 + tail
    bus = np.tanh(bus * 1.2) / np.tanh(1.2)
    bus *= 0.9 / max(1e-6, np.abs(bus).max())
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((bus.T * 32767).astype(np.int16).tobytes())
