"""
Audio pipeline for "I Got Trapped in a Horror Movie... But I'm the Useless One".

Voice FIRST: everything here runs before a single frame is drawn.
  1. Voice Design API -> three custom voices, IDs cached in voices.json
     (falls back to premade ElevenLabs voices if the account cannot use Voice Design)
  2. eleven_v3 text-to-speech WITH timestamps for every line (cached in ./audio)
  3. Sound Effects endpoint for every SFX + the background drone (cached in ./audio)
  4. Timeline: scene lengths from the real line lengths (+ breathing room),
     word times -> timings.json, per-frame mouth envelopes for lip sync
  5. Mix: voices + SFX + music ducked about -18 dB under the voice

The killer never speaks - only breathing and footsteps (SFX).
The API key is read from ELEVENLABS_API_KEY only - never hard-coded, never printed.
"""
import base64
import json
import os
import re

import subprocess
import sys
import wave
import zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(HERE, "audio")
VOICES_JSON = os.path.join(HERE, "voices.json")
TIMINGS_JSON = os.path.join(HERE, "timings.json")
USAGE_JSON = os.path.join(AUDIO, "elevenlabs_usage.json")
SR = 44100
FPS = 30
TTS_MODEL = "eleven_v3"
DESIGN_MODEL = "eleven_ttv_v3"

# --------------------------------------------------------------------------
# Cast (Voice Design prompts)
# --------------------------------------------------------------------------
VOICES = {
    "narrator": ("Useless Guy (Narrator)",
                 "Young male, 20s, nervous inner monologue, self-aware, voice cracks when scared, awkward humor, close mic"),
    "final_girl": ("Final Girl",
                   "Young female, calm, sharp, focused, brave, speaks fast and clearly under pressure"),
    "genius": ("The Genius",
               "Young male, nerdy, very confident, speaks quickly like he already solved everything"),
}

# Used only if the account cannot use Voice Design (premade ElevenLabs voices)
PREMADE_FALLBACK = {
    "narrator": ("bIHbv24MWmeRgasZH58o", "Will"),
    "final_girl": ("EXAVITQu4vr4xnSDxMaL", "Sarah"),
    "genius": ("TX3LPaxmHKxFdv7VOQHJ", "Liam"),
}

# --------------------------------------------------------------------------
# Script: (id, scene, speaker, text). Order = order on the timeline.
# --------------------------------------------------------------------------
LINES = [
    ("l01", 1, "narrator", "[nervous] I woke up inside a horror movie. [pause] It's fine. I've seen hundreds of these. Rule one: never split up."),
    ("l02", 1, "final_girl", "Okay, we split up."),
    ("l03", 1, "narrator", "[deadpan] Great."),
    ("l04", 2, "genius", "[fast] These symbols match a seventeenth-century ritual. If we reverse the circle and burn the salt at midnight, the curse breaks."),
    ("l05", 2, "final_girl", "Smart. Let's go."),
    ("l06", 2, "narrator", "[quietly] I was gonna suggest... running?"),
    ("l07", 3, "narrator", "[screams] AAAH! [pause] [embarrassed] ...Sorry. That was me. I tripped over the floor."),
    ("l08", 4, "narrator", "[whispers] [panicked] Not now, Mom. [pause] Why is my ringtone so loud?!"),
    ("l09", 6, "genius", "[shocked] How did YOU survive?"),
    ("l10", 6, "narrator", "[pause] [proud] ...Strategy."),
]

# Scene beats: ("wait", seconds) | ("line", id, breathing_room_after)
BEATS = {
    1: [("wait", 2.4), ("line", "l01", 0.5), ("line", "l02", 0.4), ("line", "l03", 1.4)],
    2: [("wait", 1.8), ("line", "l04", 0.5), ("line", "l05", 0.4), ("line", "l06", 1.2)],
    3: [("wait", 4.2), ("line", "l07", 1.6)],
    4: [("wait", 2.6), ("wait", 1.6), ("line", "l08", 3.0)],
    5: [("wait", 8.0)],
    6: [("wait", 2.6), ("line", "l09", 0.5), ("line", "l10", 1.0), ("wait", 6.5)],
}
SCENE_NAMES = {1: "Cabin: we split up", 2: "Basement ritual", 3: "Hallway: the trip", 4: "Closet: Mom calls",
               5: "Faint: killer leaves", 6: "Morning + credits"}

# name: (prompt, seconds, loop)
SFX = {
    "forest_night": ("Night forest ambience, wind through pine trees, distant owl, crickets, eerie and quiet", 8.0, True),
    "basement_hum": ("Dark basement ambience, dripping water, low electrical hum", 6.0, True),
    "jump_sting": ("Sudden horror movie jump scare, sharp violin string stab with deep hit", 1.5, False),
    "killer_breathing": ("Heavy slow menacing breathing behind a mask, close", 4.0, True),
    "trip_clatter": ("Person tripping and falling, metal flashlight clattering and rolling on a wooden floor", 1.6, False),
    "door_slam": ("Heavy wooden door slamming shut violently, loud", 1.2, False),
    "record_scratch": ("Comedic vinyl record scratch freeze", 0.8, False),
    "phone_ring": ("Very loud cheerful obnoxious smartphone ringtone melody", 3.0, False),
    "closet_creak": ("Closet door slowly creaking open, horror", 2.6, False),
    "body_thud": ("Body collapsing onto a wooden floor, soft heavy thud", 0.8, False),
    "poke": ("Small finger poke on cloth, light tap", 0.5, False),
    "footsteps_leave": ("Heavy boots footsteps slowly walking away on a creaky wooden floor", 4.0, False),
    "morning_sirens": ("Early morning birds, distant police radio chatter, police car idling", 7.0, True),
    "credits_sting": ("Short cheesy horror movie end credits sting, organ chord", 2.5, False),
    "music_bg": ("Dark horror ambient drone with tense low strings, slow, quiet, loopable", 15.0, True),
}


# ==========================================================================
# ElevenLabs client + caching
# ==========================================================================
def get_client():
    """Fail early and clearly if the key is missing or the API is unreachable."""
    if not os.environ.get("ELEVENLABS_API_KEY"):
        sys.exit("STOP: ELEVENLABS_API_KEY is not set.\n"
                 "  macOS/Linux:  export ELEVENLABS_API_KEY=\"your_key\"\n"
                 "  Windows:      $env:ELEVENLABS_API_KEY=\"your_key\"   (PowerShell)\n"
                 "Key permissions needed: Text to Speech, Voice Design / Voices (write), Sound Effects.")
    # HTTPS probe through whatever proxy the environment configures (an HTTP error = reachable)
    import urllib.error
    import urllib.request
    try:
        urllib.request.urlopen("https://api.elevenlabs.io/v1/models", timeout=15)
    except urllib.error.HTTPError as e:
        body = e.read(300).decode("utf-8", "ignore").lower()
        if "blocked" in body or "no rule allows host" in body:
            sys.exit("STOP: the network policy blocks api.elevenlabs.io.\n"
                     "Allow HTTPS to api.elevenlabs.io (firewall / proxy allowlist) and retry.")
    except (urllib.error.URLError, OSError) as e:
        sys.exit(f"STOP: cannot reach https://api.elevenlabs.io ({e}).\n"
                 "Allow outbound HTTPS to api.elevenlabs.io in your firewall/proxy/network policy and retry.")
    from elevenlabs.client import ElevenLabs
    return ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])


def _load(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default


def _save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def _err(e):
    body = getattr(e, "body", None)
    if isinstance(body, dict) and isinstance(body.get("detail"), dict):
        return body["detail"].get("message", str(e))
    return str(e)[:300]


def ensure_voices(client, usage):
    """Design each voice once; reuse the IDs from voices.json afterwards."""
    vj = _load(VOICES_JSON, {})
    for role, (name, desc) in VOICES.items():
        if role in vj:
            print(f"  cached  voice '{role}' -> {vj[role]['voice_id']}")
            continue
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=DESIGN_MODEL, auto_generate_text=True)
            usage["voice_design_preview_characters"] += len(getattr(r, "text", "") or "")
            prev = r.previews[0]
            v = client.text_to_voice.create(voice_name=name, voice_description=desc,
                                            generated_voice_id=prev.generated_voice_id)
            vj[role] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001 - key without voice_generation permission
            pid, pname = PREMADE_FALLBACK[role]
            print(f"  Voice Design unavailable ({_err(e)}) -> premade '{pname}' for {role}")
            vj[role] = {"voice_id": pid, "name": pname, "description": desc,
                        "source": "premade fallback (Voice Design permission missing). Delete this entry and "
                                  "the matching audio/lXX_*.mp3/json files to regenerate with a designed voice."}
        _save(VOICES_JSON, vj)
        _save(USAGE_JSON, usage)
        print(f"  voice '{role}' -> {vj[role]['voice_id']} ({vj[role]['name']})")
    return vj


def ensure_lines(client, voices, usage):
    for lid, _, spk, text in LINES:
        mp3, js = os.path.join(AUDIO, f"{lid}_{spk}.mp3"), os.path.join(AUDIO, f"{lid}_{spk}.json")
        if os.path.exists(mp3) and os.path.exists(js):
            print(f"  cached  {lid}_{spk}.mp3")
            continue
        r = client.text_to_speech.convert_with_timestamps(
            voice_id=voices[spk]["voice_id"], text=text, model_id=TTS_MODEL, output_format="mp3_44100_128")
        with open(mp3, "wb") as f:
            f.write(base64.b64decode(r.audio_base_64))
        a = r.alignment
        _save(js, {"text": text, "chars": list(a.characters), "start": list(a.character_start_times_seconds),
                   "end": list(a.character_end_times_seconds)})
        usage["tts_characters"] += len(text)
        _save(USAGE_JSON, usage)
        print(f"  created {lid}_{spk}.mp3 ({len(text)} chars)")


def ensure_sfx(client, usage):
    failed = {}
    for name, (prompt, dur, loop) in SFX.items():
        path = os.path.join(AUDIO, f"sfx_{name}.mp3")
        if os.path.exists(path):
            print(f"  cached  sfx_{name}.mp3")
            continue
        if failed and "permission" in next(iter(failed.values())):
            failed[name] = next(iter(failed.values()))
            continue
        try:
            kw = dict(text=prompt, duration_seconds=dur, prompt_influence=0.6, output_format="mp3_44100_128")
            if loop:
                kw["loop"] = True
            data = b"".join(client.text_to_sound_effects.convert(**kw))
            with open(path, "wb") as f:
                f.write(data)
            usage["sfx_seconds"] += dur
            _save(USAGE_JSON, usage)
            print(f"  created sfx_{name}.mp3")
        except Exception as e:  # noqa: BLE001
            failed[name] = _err(e)
            print(f"  FAILED  sfx_{name}.mp3: {failed[name]}")
    return failed


def generate_all():
    os.makedirs(AUDIO, exist_ok=True)
    client = get_client()
    usage = _load(USAGE_JSON, {"tts_characters": 0, "voice_design_preview_characters": 0, "sfx_seconds": 0.0})
    print("Voice design:")
    voices = ensure_voices(client, usage)
    print("Lines (eleven_v3 + timestamps):")
    ensure_lines(client, voices, usage)
    print("Sound effects:")
    failed = ensure_sfx(client, usage)
    return usage, failed


# ==========================================================================
# Decoding / analysis
# ==========================================================================
def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T.copy()


def line_words(lid, spk):
    al = _load(os.path.join(AUDIO, f"{lid}_{spk}.json"), None)
    text = "".join(al["chars"])
    clean = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
    out = []
    for m in re.finditer(r"\S+", clean):
        out.append({"word": m.group(0), "start": al["start"][m.start()], "end": al["end"][m.end() - 1]})
    return out


def mouth_envelope(sig):
    """Per-video-frame mouth opening (0..1) from the clip's RMS amplitude."""
    mono = np.abs(sig).mean(axis=0)
    hop = SR // FPS
    n = len(mono) // hop + 1
    rms = np.array([np.sqrt(np.mean(mono[i * hop:(i + 1) * hop] ** 2) + 1e-12) if len(mono[i * hop:(i + 1) * hop]) else 0.0
                    for i in range(n)])
    ref = np.percentile(rms[rms > 1e-4], 90) if (rms > 1e-4).any() else 1.0
    env = np.clip((rms / ref - 0.12) * 1.25, 0, 1)
    env = np.convolve(env, [0.25, 0.5, 0.25], mode="same")
    return env.tolist()


# ==========================================================================
# Timeline (built from the real audio)
# ==========================================================================
def build_timeline():
    spk_of = {lid: spk for lid, _, spk, _ in LINES}
    text_of = {lid: txt for lid, _, _, txt in LINES}
    t = 0.0
    scenes, lines = [], {}
    for sc in sorted(BEATS):
        start = t
        for beat in BEATS[sc]:
            if beat[0] == "wait":
                t += beat[1]
            else:
                _, lid, gap = beat
                spk = spk_of[lid]
                path = os.path.join(AUDIO, f"{lid}_{spk}.mp3")
                sig = decode(path)
                dur = sig.shape[1] / SR
                words = line_words(lid, spk)
                lines[lid] = {"id": lid, "scene": sc, "speaker": spk, "text": text_of[lid], "file": f"audio/{lid}_{spk}.mp3",
                              "start": round(t, 3), "duration": round(dur, 3),
                              "words": [{"word": w["word"], "start": round(t + w["start"], 3), "end": round(t + w["end"], 3)}
                                        for w in words],
                              "mouth": mouth_envelope(sig)}
                t += dur + gap
        scenes.append({"scene": sc, "name": SCENE_NAMES[sc], "start": round(start, 3), "end": round(t, 3)})
    return {"total": round(t, 3), "scenes": scenes, "lines": lines}


def word_at(tl, lid, word, which="start"):
    """Absolute time of the first word in line `lid` that starts with `word` (case-insensitive)."""
    for w in tl["lines"][lid]["words"]:
        if w["word"].lower().strip(".,?!…").startswith(word.lower()):
            return w[which]
    raise KeyError(f"{word!r} not in {lid}")


def save_timings(tl):
    out = {"total_seconds": tl["total"], "scenes": tl["scenes"],
           "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]}
    _save(TIMINGS_JSON, out)


# ==========================================================================
# Placeholder SFX (only used when the Sound Effects endpoint refused a file)
# ==========================================================================
def _bp(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)


def placeholder(name, d):
    n = int(d * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    nz = rng.normal(0, 1, n).astype(np.float32)
    sw = lambda f: np.sin(2 * np.pi * np.cumsum(f) / SR)  # noqa: E731
    dec = lambda k: np.exp(-t * k)  # noqa: E731
    if name == "courtyard_ambience":
        x = _bp(nz, 80, 900) * 0.6
        for k in range(10):
            st = rng.uniform(0, d - 0.5)
            m = (t > st) & (t < st + 0.12)
            x[m] += np.sin(2 * np.pi * (3000 + 9000 * (t[m] - st)) * (t[m] - st)) * 0.15
        for k in range(6):
            st = rng.uniform(0, d - 2)
            m = t > st
            x[m] += np.sin(2 * np.pi * rng.choice([1568, 1760, 2093, 2349]) * (t[m] - st)) * np.exp(-(t[m] - st) * 3) * 0.08
    elif name == "power_whoosh":
        x = _bp(nz, 300, 5000) * np.sin(np.pi * np.clip(t / 0.7, 0, 1)) * (t < 0.7) + sw(200 + 800 * t) * dec(3) * 0.3
    elif name == "crickets":
        x = np.zeros(n, np.float32)
        for st in np.arange(0.1, d, 0.55):
            m = (t > st) & (t < st + 0.18)
            x[m] += np.sin(2 * np.pi * 4500 * t[m]) * (np.sin(2 * np.pi * 60 * t[m]) > 0) * 0.3
    elif name == "crow_caw":
        x = np.zeros(n, np.float32)
        for st in (0.1, 0.6):
            m = (t > st) & (t < st + 0.35)
            tt = t[m] - st
            x[m] += _bp(rng.normal(0, 1, m.sum()).astype(np.float32), 600, 2500) * np.sin(2 * np.pi * 9 * tt) ** 2 * np.sin(np.pi * tt / 0.35)
            x[m] += np.sign(np.sin(2 * np.pi * (520 - 200 * tt) * tt)) * 0.25 * np.sin(np.pi * tt / 0.35)
        x += _bp(nz, 100, 600) * np.abs(np.sin(2 * np.pi * 4 * t)) * 0.3
    elif name == "stamp":
        x = sw(90 + 200 * dec(40)) * dec(14) + _bp(nz, 200, 3000) * dec(40) * 0.5
    elif name == "golden_shine":
        x = _bp(nz, 200, 2000) * np.sin(np.pi * t / d) * 0.5
        for f0 in (523.25, 659.25, 783.99, 1046.5):
            x += np.sin(2 * np.pi * f0 * t) * np.minimum(1, t / 0.8) * dec(0.8) * 0.18
        for k in range(30):
            st = rng.uniform(0.2, d - 0.3)
            m = t >= st
            x[m] += np.sin(2 * np.pi * rng.uniform(2500, 6000) * (t[m] - st)) * np.exp(-(t[m] - st) * 10) * 0.12
    elif name == "fan_flourish":
        x = _bp(nz, 1500, 7000) * dec(8) * (t < 0.3) + _bp(nz, 300, 2000) * np.exp(-np.abs(t - 0.3) * 40) * 0.8
    elif name == "aura_blast":
        x = _bp(nz, 60, 1500) * np.minimum(1, t / 0.6) * (t < 0.7) * 0.6 + sw(80 + 500 * np.clip(t / 0.7, 0, 1)) * 0.3 * (t < 0.7)
        m = t >= 0.7
        x[m] += (_bp(nz, 40, 4000)[m] * 1.2 + sw(60 + 0 * t)[m]) * np.exp(-(t[m] - 0.7) * 3)
    elif name == "wall_boom":
        x = sw(45 + 120 * dec(12)) * dec(3) * 1.2 + _bp(nz, 80, 5000) * dec(5)
        for k in range(14):
            st = rng.uniform(0.2, d - 0.2)
            m = (t > st) & (t < st + 0.05)
            x[m] += _bp(rng.normal(0, 1, m.sum()).astype(np.float32), 800, 6000) * 0.4
    elif name == "crowd_gasp":
        x = np.zeros(n, np.float32)
        for k in range(12):
            st = rng.uniform(0, 0.15)
            f0 = rng.uniform(400, 1200)
            x += _bp(nz, f0, f0 * 2.5) * np.clip((t - st) / 0.25, 0, 1) * np.exp(-np.clip(t - st - 0.25, 0, None) * 4) * 0.25
    elif name == "slap":
        x = _bp(nz, 800, 9000) * dec(45) * 1.5 + sw(180 + 0 * t) * dec(30) * 0.4
    elif name == "page_flip":
        x = np.zeros(n, np.float32)
        for st in np.arange(0.0, d - 0.1, 0.11):
            m = (t > st) & (t < st + 0.09)
            x[m] += _bp(rng.normal(0, 1, m.sum()).astype(np.float32), 1500, 8000) * np.sin(np.pi * (t[m] - st) / 0.09) * 0.5
    elif name == "dramatic_sting":
        x = sum(np.sin(2 * np.pi * f * t) for f in (65.4, 92.5, 98.0, 138.6)) * dec(1.5) * 0.4 + _bp(nz, 30, 300) * dec(3)
    elif name == "running_whoosh":
        x = _bp(nz, 400, 4000) * np.sin(np.pi * t / d) * 0.4
        for st in np.arange(0.0, d, 0.13):
            m = (t > st) & (t < st + 0.06)
            x[m] += np.sin(2 * np.pi * 110 * (t[m] - st)) * np.exp(-(t[m] - st) * 60) * 0.8
    elif name == "tbc_sting":
        x = (sum(np.sin(2 * np.pi * f * t) * rng.uniform(0.5, 1) for f in (180, 263, 347, 512, 701))
             * dec(1.2) * 0.25 + _bp(nz, 100, 3000) * dec(6) * 0.4)
        for i, f0 in enumerate((587.33, 659.25, 783.99, 880.0)):
            st = 0.15 + i * 0.09
            m = t >= st
            x[m] += np.sin(2 * np.pi * f0 * (t[m] - st)) * np.exp(-(t[m] - st) * 8) * 0.3
    elif name == "music_bg":
        x = np.zeros(n, np.float32)
        beat = 60 / 90
        pent = [293.66, 329.63, 392.0, 440.0, 493.88, 587.33, 659.25]
        for b in range(int(d / beat)):
            st = b * beat
            m = t >= st
            tt = t[m] - st
            if b % 2 == 0:                                       # taiko
                x[m] += np.sin(2 * np.pi * (70 + 60 * np.exp(-tt * 25)) * tt) * np.exp(-tt * 7) * 0.7
            for sub in (0, 0.5):                                 # guzheng plucks
                if rng.random() < 0.75:
                    s2 = st + sub * beat
                    m2 = t >= s2
                    t2 = t[m2] - s2
                    f0 = pent[int(rng.integers(0, len(pent)))]
                    x[m2] += (np.sin(2 * np.pi * f0 * t2) + 0.35 * np.sin(4 * np.pi * f0 * t2)
                              + 0.15 * np.sin(6 * np.pi * f0 * t2)) * np.exp(-t2 * 3.5) * 0.18
        x += sum(np.sin(2 * np.pi * f * t) for f in (73.4, 110.0)) * 0.05
    else:
        x = np.zeros(n, np.float32)
    x = x / max(1e-6, np.abs(x).max()) * 0.8
    return np.stack([x, x]).astype(np.float32)


# ==========================================================================
# Mix
# ==========================================================================
def build_mix(tl, ev, failed, out_wav):
    total = tl["total"]
    n = int(total * SR) + SR
    voice = np.zeros((2, n), np.float32)
    fx = np.zeros((2, n), np.float32)
    music = np.zeros((2, n), np.float32)

    def put(buf, sig, at, gain=1.0, length=None, fade=0.05):
        s = int(at * SR)
        if length is not None:
            L = max(1, int(length * SR))
            sig = np.tile(sig, int(np.ceil(L / sig.shape[1])))[:, :L].copy()
            f = int(fade * SR)
            if f and sig.shape[1] > 2 * f:
                sig[:, :f] *= np.linspace(0, 1, f)
                sig[:, -f:] *= np.linspace(1, 0, f)
        e = min(n, s + sig.shape[1])
        if e > s:
            buf[:, s:e] += sig[:, :e - s] * gain

    for L in tl["lines"].values():
        sig = decode(os.path.join(HERE, L["file"]))
        sig = sig / max(1e-6, np.abs(sig).max()) * 0.85
        if L["speaker"] == "protagonist":              # anime-hero echo
            wet = sig.copy()
            for d_, g in ((0.11, 0.35), (0.23, 0.2), (0.37, 0.1)):
                k = int(d_ * SR)
                wet[:, k:] += sig[:, :-k] * g
            sig = wet / max(1e-6, np.abs(wet).max()) * 0.85
        put(voice, sig, L["start"])

    S = {}
    for k in SFX:
        p = os.path.join(AUDIO, f"sfx_{k}.mp3")
        S[k] = decode(p) if os.path.exists(p) else placeholder(k, SFX[k][1])
        if not os.path.exists(p):
            failed.setdefault(k, "missing")
    sc = {s["scene"]: s for s in tl["scenes"]}
    put(fx, S["forest_night"], 0, 0.35, length=sc[2]["start"], fade=0.5)
    put(fx, S["record_scratch"], ev["freeze1"], 0.7)
    put(fx, S["basement_hum"], sc[2]["start"], 0.3, length=sc[3]["start"] - sc[2]["start"], fade=0.4)
    put(fx, S["jump_sting"], ev["killer"], 0.9)                       # killer appears on "running?"
    put(fx, S["killer_breathing"], sc[3]["start"] + 0.3, 0.45, length=ev["slam"] - sc[3]["start"] - 0.3, fade=0.3)
    put(fx, S["trip_clatter"], ev["trip"], 0.7)
    put(fx, S["record_scratch"], ev["freeze2"], 0.6)
    put(fx, S["door_slam"], ev["slam"], 1.0)                          # trap slams on "floor"
    put(fx, S["phone_ring"], ev["ring"], 1.0, length=ev["ring_end"] - ev["ring"], fade=0.02)
    put(fx, S["closet_creak"], ev["creak"], 0.8)                      # door starts opening on "loud"
    put(fx, S["jump_sting"], ev["reveal"], 0.8)
    put(fx, S["body_thud"], ev["faint"], 0.9)
    put(fx, S["poke"], ev["poke1"], 0.7)
    put(fx, S["poke"], ev["poke2"], 0.7)
    put(fx, S["killer_breathing"], ev["faint"] + 0.6, 0.35, length=2.6, fade=0.3)
    put(fx, S["footsteps_leave"], ev["leave"], 0.8)
    put(fx, S["morning_sirens"], sc[6]["start"], 0.35, length=ev["credits"] - sc[6]["start"], fade=0.5)
    put(fx, S["credits_sting"], ev["credits"], 0.7)

    # music: whole video, ducked under the voices
    put(music, S["music_bg"], 0, 1.0, length=total, fade=1.0)
    s4, e4 = int(sc[4]["start"] * SR), int(ev["ring"] * SR)          # total silence in the closet
    music[:, s4:e4] *= 0.0
    music[:, e4:int(ev["faint"] * SR)] *= 0.6
    act = (np.abs(voice).max(axis=0) > 0.02).astype(np.float32)
    k = int(0.3 * SR)
    act = np.clip(np.convolve(act, np.ones(k, np.float32) / k, mode="same") * 4, 0, 1)
    vrms = np.sqrt(np.mean(voice[:, act > 0.5] ** 2))
    mrms = np.sqrt(np.mean(music ** 2)) + 1e-9
    music *= vrms * 10 ** (-10 / 20) / mrms                    # bed -10 dB re voice in pauses
    music *= 1 - (1 - 10 ** (-8 / 20)) * act                   # ~ -18 dB re voice while someone speaks

    mix = voice + fx + music
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    mix = mix[:, :int(total * SR)]
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix.T * 32767).astype(np.int16).tobytes())
    return failed


if __name__ == "__main__":
    usage, failed = generate_all()
    tl = build_timeline()
    save_timings(tl)
    print(json.dumps(tl["scenes"], indent=1), "total", tl["total"])
    print("usage", usage, "failed sfx:", len(failed))
