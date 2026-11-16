"""
Audio for "DON'T TURN AROUND" (VOICE FIRST, binaural, stereo 48 kHz in the final file).

WHISPERER: ElevenLabs (Voice Design -> voices.json, eleven_v3 + timestamps) when the account has enough credits;
otherwise a local Piper female voice turned into a real close whisper with a noise-excited vocoder.
OTHER: never a new voice - the whisperer pitched down ~5 semitones, slowed slightly, plus a quiet reversed copy.

Binaural placement: the whisperer is centred and very close; creaks, footsteps and the OTHER come from behind-left
(hard left pan, small interaural delay, light lowpass, short room reverb). Footsteps get louder, drier and closer
each time. Real silence before key lines. A faint high ringing rises during the black-screen moment.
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
import nightmare_audio as NA  # noqa: E402  (whisper vocoder, writer, pause segmentation)

AUDIO = os.path.join(HERE, "audio")
VOICES_JSON = os.path.join(HERE, "voices.json")
TIMINGS_JSON = os.path.join(HERE, "timings.json")
PIPER_MODEL = os.path.join(HERE, "..", "manhua_extra", ".cache", "piper", "en_US-amy-medium.onnx")
OLD = [os.path.join(HERE, "..", "horror_useless", "audio"), os.path.join(HERE, "..", "nightmare", "audio")]
SR = AP.SR
TARGET = 88.0

WHISPERER = ("Whisperer", "Young adult female, extremely close ASMR whisper, soft, gentle, kind and calm, almost caring, "
                          "never raising her voice, slow pacing, intimate mic, slightly too calm", ("cgSgspJ2msm6clMCkdW9", "Jessica"))

LINES = [
    ("w01", "whisperer", "[whispers] Don't turn around."),
    ("w02", "whisperer", "[softly] Hi. [pause] You're watching this on your phone. [pause] It's late. [long pause] And it's quiet where you are."),
    ("w03", "whisperer", "[gently] You have your headphones in. [pause] That's good. [pause] It means you can't hear what's behind you."),
    ("w04", "whisperer", "[slowly] It doesn't move when you look at it. [pause] Only when you look away."),
    ("w05", "whisperer", "[softly] It's been standing there since the video started. [long pause] It likes the light from your screen."),
    ("w06", "whisperer", "[whispers] Look at your screen. [long pause] Do you see your face? [long pause] Now look over your shoulder. "
                         "[pause] In the reflection. [long pause] Not behind you. In the reflection."),
    ("o07", "other", "[slowly] ...hi."),
    ("w08", "whisperer", "[gently] It's okay. [pause] It's not here for you. [long pause] Not tonight. [pause] It just wanted to see your face."),
]

BEATS = [
    ("D", "Disclaimer (headphones, in the dark)", [("mark", "disc"), ("wait", 2.0)]),
    ("H", "Hook: \"Don't turn around.\"", [("mark", "hook"), ("wait", 0.3), ("line", "w01"), ("until", 4.0)]),
    ("1", "The bedroom, lit by your phone", [("mark", "bed"), ("flex", 1.6), ("line", "w02"), ("flex", 1.0)]),
    ("2", "The open door", [("mark", "door"), ("flex", 0.8), ("line", "w03"), ("mark", "creak"), ("flex", 2.2)]),
    ("3", "Something in the doorway", [("mark", "fig1"), ("flex", 1.2), ("line", "w04"), ("mark", "step1"), ("flex", 1.6)]),
    ("4", "Closer every cut", [("mark", "fig2"), ("wait", 2.4), ("mark", "blk1"), ("wait", 1.0), ("mark", "fig3"), ("line", "w05"),
                              ("wait", 0.5), ("mark", "blk2"), ("wait", 1.0), ("mark", "fig4"), ("wait", 2.4)]),
    ("5", "The reflection (pure black)", [("mark", "silence1"), ("wait", 1.5), ("mark", "black"), ("wait", 0.4), ("line", "w06"),
                                          ("wait", 1.2), ("mark", "silence2"), ("wait", 1.5)]),
    ("6", "It's right behind you: \"...hi.\"", [("mark", "behind"), ("wait", 1.0), ("line", "o07"), ("mark", "drop"), ("wait", 1.5)]),
    ("7", "\"It just wanted to see your face.\"", [("mark", "end"), ("line", "w08"), ("wait", 0.6), ("mark", "fade"), ("wait", 2.0),
                                                  ("mark", "saw"), ("wait", 2.8), ("mark", "face"), ("wait", 1.0)]),
]


def _load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d


def _save(p, d):
    with open(p, "w") as f:
        json.dump(d, f, indent=2)


# ==========================================================================
# Voice
# ==========================================================================
def ensure_voice(client):
    vj = _load(VOICES_JSON, {})
    if "whisperer" not in vj:
        name, desc, (fid, fname) = WHISPERER
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
            v = client.text_to_voice.create(voice_name=name, voice_description=desc, generated_voice_id=r.previews[0].generated_voice_id)
            vj["whisperer"] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001
            print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{fname}' recorded for the whisperer")
            vj["whisperer"] = {"voice_id": fid, "name": fname, "description": desc,
                               "source": "premade fallback (Voice Design needs a paid ElevenLabs plan)"}
        vj["other"] = {"same_as": "whisperer", "note": "whisperer -5 semitones, slowed, + quiet reversed copy (ffmpeg); not a new voice"}
        _save(VOICES_JSON, vj)
    return vj


def piper_raw(lid, text):
    raw, js = os.path.join(AUDIO, f"raw_{lid}.mp3"), os.path.join(AUDIO, f"{lid}.json")
    if os.path.exists(raw) and os.path.exists(js):
        return
    pieces, spans, cur = [np.zeros(int(0.12 * SR), np.float32)], [], 0.12
    for k, (seg, pause) in enumerate(NA._segments(text)):
        wav = os.path.join(AUDIO, f"tmp_{lid}_{k}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", PIPER_MODEL, "-f", wav, "--length-scale", "1.3",
                        "--noise-scale", "0.5"], input=seg.encode(), check=True, capture_output=True)
        sig = AP.decode(wav).mean(axis=0)
        os.remove(wav)
        nz = np.where(np.abs(sig) > np.abs(sig).max() * 0.02)[0]
        sig = sig[max(0, nz[0] - 300): nz[-1] + 300]
        spans.append((seg, cur, cur + len(sig) / SR))
        pieces.append(sig.astype(np.float32))
        cur += len(sig) / SR
        if pause:
            pieces.append(np.zeros(int(pause * 1.25 * SR), np.float32))          # slow pacing
            cur += pause * 1.25
    pieces.append(np.zeros(int(0.2 * SR), np.float32))
    NA._write(raw, np.concatenate(pieces))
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
    _save(js, {"text": text, "chars": chars, "start": st, "end": en, "tts": "piper", "voice": "en_US-amy-medium"})


def process(lid, voice):
    """Whisperer: close ASMR whisper (vocoder + a little voice). Other: -5 semitones, slower, reversed copy."""
    out = os.path.join(AUDIO, f"{lid}.mp3")
    if os.path.exists(out):
        return
    raw = os.path.join(AUDIO, f"raw_{lid}.mp3")
    x = AP.decode(raw).mean(axis=0)
    if voice == "other":
        f = 2 ** (-5 / 12)
        tmp = os.path.join(AUDIO, f"tmp_{lid}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"asetrate={int(SR * f)},aresample={SR},atempo={1 / f * 0.9:.4f}",
                        "-ac", "1", tmp], check=True)
        x = AP.decode(tmp).mean(axis=0)
        os.remove(tmp)
        x = x + x[::-1] * 0.15
    w = NA.whisperize(x)
    y = w * 0.85 + x / max(1e-6, np.abs(x).max()) * (0.22 if voice == "whisperer" else 0.35)
    y = AP._bp(y, 120, 9000)
    NA._write(out, y / max(1e-6, np.abs(y).max()) * 0.85)


def generate_all():
    os.makedirs(AUDIO, exist_ok=True)
    client = AP.get_client()                       # stops with an exact fix if key/network are wrong
    vj = ensure_voice(client)
    usage = _load(os.path.join(AUDIO, "elevenlabs_usage.json"), {"tts_characters": 0, "sfx_seconds": 0.0, "engine": None})
    missing = [l for l in LINES if not os.path.exists(os.path.join(AUDIO, f"raw_{l[0]}.mp3"))]
    need = sum(len(l[2]) for l in missing)
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if missing and left >= need:
        import base64
        for lid, voice, text in missing:
            r = client.text_to_speech.convert_with_timestamps(voice_id=vj["whisperer"]["voice_id"], text=text, model_id=AP.TTS_MODEL,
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
        for lid, _, text in missing:
            piper_raw(lid, text)
        usage["engine"] = "piper (en_US-amy-medium, whisper vocoder)"
    for lid, voice, _ in LINES:
        process(lid, voice)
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
    rng = np.random.default_rng(13)
    T = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    reuse = {"sfx_door_creak.mp3": "sfx_closet_creak.mp3", "sfx_sting.mp3": "sfx_jump_sting.mp3",
             "sfx_heartbeat.mp3": "sfx_heartbeat_synth.mp3", "sfx_drone.mp3": "sfx_drone_synth.mp3"}
    for dst, src in reuse.items():
        p = os.path.join(AUDIO, dst)
        if not os.path.exists(p):
            NA._write(p, _old(src))
    p = os.path.join(AUDIO, "sfx_footstep.mp3")
    if not os.path.exists(p):                                  # one single slow step, cut from the ElevenLabs footsteps
        x = _old("sfx_footsteps_leave.mp3").mean(axis=0)
        env = np.convolve(np.abs(x), np.ones(2000) / 2000, mode="same")
        i = int(np.argmax(env))
        seg = x[max(0, i - int(0.12 * SR)): i + int(0.6 * SR)]
        seg = seg * np.minimum(1, np.linspace(0, 8, len(seg))) * np.linspace(1, 0, len(seg)) ** 0.5
        NA._write(p, seg / np.abs(seg).max() * 0.9)
    synth = {}
    t = T(10.0)
    synth["sfx_room_tone_synth.mp3"] = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 40, 1200) * 0.4 + np.sin(2 * np.pi * 60 * t) * 0.02
    t = T(1.4)
    f = 380 + 140 * np.sin(2 * np.pi * 1.3 * t) + 40 * rng.normal(0, 1, len(t)).cumsum() / 400
    synth["sfx_floor_creak_synth.mp3"] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 1.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    t = T(2.6)
    br = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 300, 3500)
    envb = np.clip(np.sin(np.pi * t / 1.2), 0, None) ** 2 * (t < 1.2) + 0.7 * np.clip(np.sin(np.pi * (t - 1.3) / 1.2), 0, None) ** 2 * (t > 1.3)
    synth["sfx_breath_synth.mp3"] = br * envb
    t = T(12.0)
    synth["sfx_ringing_synth.mp3"] = np.sin(2 * np.pi * (7200 + 300 * t / 12) * t) * 0.5
    t = T(1.2)
    synth["sfx_rustle_synth.mp3"] = AP._bp(rng.normal(0, 1, len(t)).astype(np.float32), 1500, 8000) * np.abs(np.sin(2 * np.pi * 3 * t)) * np.sin(np.pi * t / 1.2)
    for name, x in synth.items():
        q = os.path.join(AUDIO, name)
        if not os.path.exists(q):
            x = np.asarray(x, np.float32)
            NA._write(q, x / max(1e-6, np.abs(x).max()) * 0.8)


# ==========================================================================
# Timeline (flex pauses stretched to TARGET)
# ==========================================================================
def build_timeline():
    durs = {l[0]: AP.decode(os.path.join(AUDIO, f"{l[0]}.mp3")).shape[1] / SR for l in LINES}
    fixed = flex = 0.0
    for _, _, beats in BEATS:
        for b in beats:
            if b[0] == "wait":
                fixed += b[1]
            elif b[0] == "flex":
                flex += b[1]
            elif b[0] == "line":
                fixed += durs[b[1]]
    fixed += max(0.0, 4.0 - (2.0 + 0.3 + durs["w01"]))
    scale = max(0.7, (TARGET - fixed) / flex)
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
                lines[lid] = {"id": lid, "scene": key, "speaker": "other" if lid.startswith("o") else "whisperer", "text": text,
                              "file": f"audio/{lid}.mp3", "start": round(t, 3), "duration": round(durs[lid], 3), "words": words}
                t += durs[lid]
        scenes.append({"scene": key, "name": name, "start": round(st, 3), "end": round(t, 3)})
    return {"total": round(t, 3), "scenes": scenes, "lines": lines, "marks": marks}


def save_timings(tl, engine):
    _save(TIMINGS_JSON, {"voice_engine": engine, "total_seconds": tl["total"], "scenes": tl["scenes"], "marks": tl["marks"],
                         "lines": list(tl["lines"].values())})


# ==========================================================================
# Binaural mix
# ==========================================================================
def place(x, where, wet=0.3, lp=4500):
    """Spatialise a mono signal. 'center' = very close; 'right' = right ear only; 'behind-left' = hard left,
    interaural delay, lowpass and a short room reverb (wet controls distance)."""
    x = x.mean(axis=0) if x.ndim == 2 else x
    if where == "center":
        return np.stack([x, x])
    if where == "right":
        return np.stack([x * 0.0, x])
    y = AP._bp(x, 40, lp)
    room = np.zeros(len(y) + int(0.2 * SR), np.float32)
    room[:len(y)] += y
    for d, g in ((0.017, 0.5), (0.029, 0.4), (0.047, 0.3), (0.071, 0.2), (0.11, 0.12)):
        k = int(d * SR)
        room[k:k + len(y)] += y * g * wet / 0.3
    itd = int(0.0007 * SR)
    L = room
    R = np.concatenate([np.zeros(itd, np.float32), room[:-itd]]) * 0.12
    return np.stack([L, R])


def build_mix(tl, out_wav):
    m = tl["marks"]
    total = tl["total"]
    n = int(round(total * SR))
    bus = np.zeros((2, n), np.float32)

    def S(name):
        return AP.decode(os.path.join(AUDIO, name)).mean(axis=0)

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

    # disclaimer: a soft breath travelling LEFT -> RIGHT
    br = S("sfx_breath_synth.mp3")[: int(1.8 * SR)]
    ang = np.linspace(0, np.pi / 2, len(br))
    put(np.stack([br * np.cos(ang), br * np.sin(ang)]), 0.1, 0.5)
    # voices
    for L in tl["lines"].values():
        x = S(os.path.basename(L["file"]))
        if L["id"] == "w01":
            put(place(x, "right"), L["start"], 0.9)                       # right ear only
        elif L["speaker"] == "other":
            put(place(x, "behind-left", wet=0.12, lp=6000), L["start"], 1.0)   # very close, behind your left shoulder
        else:
            put(place(x, "center"), L["start"], 0.85)
    # room tone + drone bed (story only)
    put(S("sfx_room_tone_synth.mp3"), m["bed"], 0.25, length=total - m["bed"], fade=1.0)
    put(S("sfx_drone.mp3"), m["door"], 0.18, length=total - m["door"], fade=2.0)
    # behind-left events: door creak, floorboards, footsteps (louder, drier, closer each time), fabric
    put(place(S("sfx_door_creak.mp3"), "behind-left", wet=0.6, lp=3000), m["creak"] - 1.2, 0.5)
    for i, (key, g, wet, lp) in enumerate((("step1", 0.35, 0.6, 2500), ("fig3", 0.55, 0.35, 4000), ("fig4", 0.8, 0.12, 7000))):
        put(place(S("sfx_footstep.mp3"), "behind-left", wet=wet, lp=lp), m[key] + (0.3 if key == "step1" else 0.0), g)
        put(place(S("sfx_floor_creak_synth.mp3"), "behind-left", wet=wet, lp=lp), m[key] + 0.5, g * 0.5)
    put(place(S("sfx_rustle_synth.mp3"), "behind-left", wet=0.05, lp=9000), m["behind"] + 0.2, 0.5)
    hb = S("sfx_heartbeat.mp3")
    put(np.stack([hb, hb]), m["fig3"], 0.55, length=m["silence1"] - m["fig3"], fade=2.0)          # heartbeat fades in, slow
    put(place(S("sfx_breath_synth.mp3"), "behind-left", wet=0.05, lp=8000), m["behind"] + 0.1, 0.35)
    # black-screen moment: faint high ringing, rising slowly
    ring = S("sfx_ringing_synth.mp3")
    L = int((m["silence2"] - m["black"]) * SR)
    ring = np.tile(ring, int(np.ceil(L / len(ring))))[:L] * np.linspace(0.0, 1.0, L) ** 2
    put(np.stack([ring, ring]), m["black"], 0.05)
    # the single sting, on the last frame
    put(np.stack([S("sfx_sting.mp3")] * 2), m["face"], 1.0)
    # real silence: before the key lines and after "...hi."
    for a, b in ((m["silence1"], m["black"]), (m["silence2"], m["behind"]), (m["drop"], m["drop"] + 1.5)):
        bus[:, int(a * SR):int(b * SR)] = 0
    # disclaimer + hook: nothing but the breath and the whisper (already placed)
    bus = np.tanh(bus * 1.15) / np.tanh(1.15)
    bus *= 0.9 / max(1e-6, np.abs(bus).max())
    bus[:, n - int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((bus.T * 32767).astype(np.int16).tobytes())
