"""
Audio for "I Noclipped Into the Backrooms... But There's Only One Level" (VOICE FIRST).

1. Voice: ONE narrator voice. ElevenLabs (Voice Design -> voices.json, eleven_v3 + timestamps) when the
   account has enough credits; otherwise the lines are voiced locally with Piper (the user's chosen
   fallback in this series). The ECHO is never a new voice: it is the narrator's own audio, sliced by word
   timings and pushed far away with ffmpeg (lowpass + long reverb + lower volume).
2. SFX: ElevenLabs files already generated for this account are reused where they fit (door creak, low
   hum, footsteps); the fluorescent buzz and the marker squeak are synthesised (no Sound Effects credits).
3. Timeline from the real clip lengths + deliberate silences; word timings -> timings.json.
4. Mix: buzz + hum bed, no music; the end flows back into the start (room-tone seam) for a perfect loop.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "manhua_extra"))
import audio_pipeline as AP  # noqa: E402  (series helpers: client, decode, filters, TTS caching)

AUDIO = os.path.join(HERE, "audio")
VOICES_JSON = os.path.join(HERE, "voices.json")
TIMINGS_JSON = os.path.join(HERE, "timings.json")
USAGE_JSON = os.path.join(AUDIO, "elevenlabs_usage.json")
PIPER_MODEL = os.path.join(HERE, "..", "manhua_extra", ".cache", "piper", "en_US-bryce-medium.onnx")
HORROR_SFX = os.path.join(HERE, "..", "horror_useless", "audio")
SR = AP.SR

NARRATOR = ("Noclip Narrator", "Young male, 20s, quiet and breathy, recorded on a cheap camcorder mic, calm at first, "
                               "slowly losing hope, close and intimate", ("bIHbv24MWmeRgasZH58o", "Will"))

# narrator lines (generated); echo lines are slices of these
LINES = [
    ("b01", "[nervous] I leaned on my wall... and fell through it."),
    ("b02", "[calm] Okay. I know this place. The Backrooms. [pause] There's always an exit. You just have to keep walking."),
    ("b03", "[whispers] That's my arrow. [long pause] I walked in a straight line."),
    ("b05", "[breathing] Hello?! Someone's here!"),
    ("b07", "[long pause] [softly] ...That's my handwriting."),
    ("b08", "[laughs nervously] Okay. One more."),
]
ECHOES = {  # id: (source line, first word, last word)
    "e04": ("b01", 0, None),                  # "I leaned on my wall... and fell through it."
    "e06": ("b02", "There's", "exit."),       # "There's always an exit."
    "e09": ("b01", 0, "wall..."),             # "I leaned on my wall..."
}

# Timeline: ("wait", s) | ("line", id) | ("mark", name) ; scenes keyed 1..6, "tail" = loop seam
BEATS = {
    1: [("wait", 1.2), ("mark", "lean"), ("line", "b01"), ("wait", 0.25)],
    2: [("wait", 3.6), ("line", "b02"), ("wait", 3.2)],
    3: [("mark", "h6"), ("wait", 2.6), ("mark", "draw"), ("wait", 3.0), ("mark", "h19"), ("wait", 3.0), ("mark", "d3"),
        ("wait", 2.6), ("mark", "found"), ("wait", 0.8), ("line", "b03"), ("wait", 2.6)],
    4: [("wait", 2.0), ("line", "e04"), ("wait", 0.7), ("line", "b05"), ("mark", "run"), ("wait", 2.8), ("mark", "door"),
        ("wait", 2.0), ("mark", "same"), ("wait", 0.9), ("line", "e06"), ("wait", 1.8)],
    5: [("mark", "note"), ("wait", 2.8), ("line", "b07"), ("wait", 3.0)],
    6: [("wait", 1.2), ("line", "b08"), ("mark", "tally"), ("wait", 1.4), ("mark", "pull"), ("wait", 4.0), ("mark", "forever"),
        ("wait", 2.2), ("line", "e09"), ("wait", 0.8)],
}
SCENE_NAMES = {1: "Bedroom: fell through the wall", 2: "HOUR 1: the Backrooms", 3: "Montage: my arrow",
               4: "DAY ???: the voice, the door", 5: "The note + tally walls", 6: "One more / LEVEL 0. FOREVER."}
TAIL = 1.0          # last second = the bedroom just before frame 0 (seamless loop)


# ==========================================================================
# Voice
# ==========================================================================
def _load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d


def _save(p, d):
    with open(p, "w") as f:
        json.dump(d, f, indent=2)


def ensure_voice(client, usage):
    vj = _load(VOICES_JSON, {})
    if "narrator" in vj:
        return vj
    name, desc, (fid, fname) = NARRATOR
    try:
        r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
        v = client.text_to_voice.create(voice_name=name, voice_description=desc, generated_voice_id=r.previews[0].generated_voice_id)
        vj["narrator"] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
    except Exception as e:  # noqa: BLE001
        print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{fname}' recorded for the narrator")
        vj["narrator"] = {"voice_id": fid, "name": fname, "description": desc,
                          "source": "premade fallback (Voice Design needs a paid ElevenLabs plan)"}
    vj["echo"] = {"same_as": "narrator", "note": "not a voice: narrator audio + ffmpeg lowpass/reverb/volume"}
    _save(VOICES_JSON, vj)
    return vj


def _segments(text):
    parts = re.split(r"(\[long pause\]|\[pause\])", text)
    out = []
    for i in range(0, len(parts), 2):
        seg = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", parts[i])).strip()
        pause = (1.6 if parts[i + 1] == "[long pause]" else 0.6) if i + 1 < len(parts) else 0.0
        if seg:
            out.append((seg, pause))
        elif out:
            out[-1] = (out[-1][0], out[-1][1] + pause)
        else:
            out.append(("", pause))
    return out


def piper_line(lid, text):
    """Narrator line with Piper: pauses inserted for [pause]/[long pause]; word timings spread per segment."""
    mp3, js = os.path.join(AUDIO, f"{lid}_narrator.mp3"), os.path.join(AUDIO, f"{lid}_narrator.json")
    if os.path.exists(mp3) and os.path.exists(js):
        return
    pieces, spans, cur = [np.zeros(int(0.15 * SR), np.float32)], [], 0.15
    for k, (seg, pause) in enumerate(_segments(text)):
        if seg:
            wav = os.path.join(AUDIO, f"tmp_{lid}_{k}.wav")
            subprocess.run([sys.executable, "-m", "piper", "-m", PIPER_MODEL, "-f", wav, "--length-scale", "1.12",
                            "--noise-scale", "0.75"], input=seg.encode(), check=True, capture_output=True)
            sig = AP.decode(wav).mean(axis=0)
            os.remove(wav)
            nz = np.where(np.abs(sig) > np.abs(sig).max() * 0.02)[0]
            sig = sig[max(0, nz[0] - 400): nz[-1] + 400]
            spans.append((seg, cur, cur + len(sig) / SR))
            pieces.append(sig.astype(np.float32))
            cur += len(sig) / SR
        if pause:
            pieces.append(np.zeros(int(pause * SR), np.float32))
            cur += pause
    pieces.append(np.zeros(int(0.2 * SR), np.float32))
    _write(mp3, np.concatenate(pieces))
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
    _save(js, {"text": text, "chars": chars, "start": st, "end": en, "tts": "piper", "voice": "en_US-bryce-medium"})


def _write(path, x, channels=1):
    tmp = path[:-4] + ".wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-b:a", "160k", path], check=True)
    os.remove(tmp)


def words_of(lid):
    al = _load(os.path.join(AUDIO, f"{lid}_narrator.json"), None)
    text = "".join(al["chars"])
    masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
    return [{"word": m.group(0), "start": al["start"][m.start()], "end": al["end"][m.end() - 1]}
            for m in re.finditer(r"\S+", masked)]


def make_echoes():
    """ECHO = my own voice: slice the narrator line by word timings, then lowpass + long reverb + quieter."""
    for eid, (src, a, b) in ECHOES.items():
        mp3, js = os.path.join(AUDIO, f"{eid}_echo.mp3"), os.path.join(AUDIO, f"{eid}_echo.json")
        if os.path.exists(mp3) and os.path.exists(js):
            continue
        ws = words_of(src)
        i0 = a if isinstance(a, int) else [w["word"] for w in ws].index(a)
        i1 = len(ws) - 1 if b is None else [w["word"] for w in ws].index(b)
        t0, t1 = max(0.0, ws[i0]["start"] - 0.05), ws[i1]["end"] + 0.12
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AUDIO, f"{src}_narrator.mp3"), "-ss", f"{t0:.3f}",
                        "-to", f"{t1:.3f}", "-af",
                        "highpass=f=180,lowpass=f=1300,apad=pad_dur=2.2,aecho=0.8:0.88:420|880|1500|2300:0.45|0.35|0.25|0.15,"
                        "volume=0.5", "-ar", str(SR), "-b:a", "160k", mp3], check=True)
        sub = ws[i0:i1 + 1]
        text = " ".join(w["word"] for w in sub)
        chars, st, en, pos = list(text), [0.0] * len(text), [0.0] * len(text), 0
        for w in sub:
            for k in range(len(w["word"])):
                st[pos + k] = w["start"] - t0 + (w["end"] - w["start"]) * k / len(w["word"])
                en[pos + k] = w["start"] - t0 + (w["end"] - w["start"]) * (k + 1) / len(w["word"])
            pos += len(w["word"]) + 1
        _save(js, {"text": text, "chars": chars, "start": st, "end": en, "echo_of": src})


def generate_all():
    os.makedirs(AUDIO, exist_ok=True)
    client = AP.get_client()                      # stops with an exact fix if key/network are wrong
    usage = _load(USAGE_JSON, {"tts_characters": 0, "sfx_seconds": 0.0, "engine": None})
    vj = ensure_voice(client, usage)
    missing = [(lid, t) for lid, t in LINES if not os.path.exists(os.path.join(AUDIO, f"{lid}_narrator.mp3"))]
    need = sum(len(t) for _, t in missing)
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if missing and left >= need:
        AP.AUDIO, AP.LINES, AP.USAGE_JSON = AUDIO, [(lid, 0, "narrator", t) for lid, t in missing], USAGE_JSON
        AP.ensure_lines(client, vj, usage)
        usage["engine"] = "elevenlabs"
    elif missing:
        print(f"  {need} characters needed, {left} ElevenLabs credits left -> Piper for {len(missing)} lines")
        for lid, t in missing:
            piper_line(lid, t)
        usage["engine"] = "piper (en_US-bryce-medium)"
    _save(USAGE_JSON, usage)
    make_echoes()
    make_sfx()
    return usage


# ==========================================================================
# SFX: reuse this account's ElevenLabs files where they fit, synthesise the rest
# ==========================================================================
def make_sfx():
    rng = np.random.default_rng(0)
    reuse = {"sfx_door_creak.mp3": "sfx_closet_creak.mp3", "sfx_distant_hum_src.mp3": "sfx_basement_hum.mp3",
             "sfx_footsteps_src.mp3": "sfx_footsteps_leave.mp3"}
    for dst, src in reuse.items():
        if not os.path.exists(os.path.join(AUDIO, dst)):
            shutil.copy(os.path.join(HORROR_SFX, src), os.path.join(AUDIO, dst))
    buzz = os.path.join(AUDIO, "sfx_fluorescent_buzz_synth.mp3")
    if not os.path.exists(buzz):                  # 8 s seamless loop: mains hum harmonics + ballast crackle
        n = int(8.0 * SR)
        t = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * 120 * k * t + k) / k ** 1.2 for k in range(1, 14)).astype(np.float32) * 0.18
        crack = AP._bp(rng.normal(0, 1, n).astype(np.float32), 2000, 9000) * 0.05
        x += crack * (0.5 + 0.5 * np.sin(2 * np.pi * 0.125 * t))
        _write(buzz, x / np.abs(x).max() * 0.6)
    squeak = os.path.join(AUDIO, "sfx_marker_squeak_synth.mp3")
    if not os.path.exists(squeak):
        n = int(1.2 * SR)
        t = np.arange(n) / SR
        f = 1800 + 500 * np.sin(2 * np.pi * 3 * t)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.abs(np.sin(2 * np.pi * 2.5 * t)) ** 3) * 0.4
        x += AP._bp(rng.normal(0, 1, n).astype(np.float32), 3000, 9000) * 0.15 * np.abs(np.sin(2 * np.pi * 2.5 * t))
        _write(squeak, x)


# ==========================================================================
# Timeline
# ==========================================================================
def build_timeline():
    t = 0.0
    scenes, lines, marks = [], {}, {}
    for sc in sorted(BEATS):
        start = t
        for b in BEATS[sc]:
            if b[0] == "wait":
                t += b[1]
            elif b[0] == "mark":
                marks[b[1]] = round(t, 3)
            else:
                lid = b[1]
                kind = "echo" if lid.startswith("e") else "narrator"
                f = os.path.join(AUDIO, f"{lid}_{kind}.mp3")
                sig = AP.decode(f)
                al = _load(os.path.join(AUDIO, f"{lid}_{kind}.json"), None)
                text = "".join(al["chars"])
                masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
                words = [{"word": m.group(0), "start": round(t + al["start"][m.start()], 3),
                          "end": round(t + al["end"][m.end() - 1], 3)} for m in re.finditer(r"\S+", masked)]
                dur = sig.shape[1] / SR if kind == "narrator" else (al["end"][-1] + 0.3)
                lines[lid] = {"id": lid, "scene": sc, "speaker": kind, "text": text, "file": f"audio/{lid}_{kind}.mp3",
                              "start": round(t, 3), "duration": round(dur, 3), "words": words,
                              "mouth": AP.mouth_envelope(sig)}
                t += dur
        scenes.append({"scene": sc, "name": SCENE_NAMES[sc], "start": round(start, 3), "end": round(t, 3)})
    scenes.append({"scene": 7, "name": "Loop seam: back in the bedroom", "start": round(t, 3), "end": round(t + TAIL, 3)})
    return {"total": round(t + TAIL, 3), "scenes": scenes, "lines": lines, "marks": marks}


def save_timings(tl, engine):
    _save(TIMINGS_JSON, {"voice_engine": engine, "total_seconds": tl["total"], "scenes": tl["scenes"], "marks": tl["marks"],
                         "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]})


# ==========================================================================
# Mix (loopable: the last TAIL seconds flow into the first ones)
# ==========================================================================
def build_mix(tl, ev, out_wav):
    total = tl["total"]
    n = int(round(total * SR))
    out = np.zeros((2, n), np.float32)

    def put(sig, at, gain=1.0, length=None, fade=0.05):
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
            out[:, s:e] += sig[:, :e - s] * gain

    def camcorder(sig):                        # cheap mic: bandpass + a little hiss
        m = sig.mean(axis=0)
        m = AP._bp(m, 140, 7000)
        m = m / max(1e-6, np.abs(m).max()) * 0.8
        return np.stack([m, m])

    for L in tl["lines"].values():
        sig = AP.decode(os.path.join(HERE, L["file"]))
        put(camcorder(sig) if L["speaker"] == "narrator" else sig / max(1e-6, np.abs(sig).max()) * 0.5, L["start"],
            1.0 if L["speaker"] == "narrator" else 0.8)

    sc = {s["scene"]: s for s in tl["scenes"]}
    yellow0, cut_end = ev["fall"], sc[7]["start"]
    buzz = AP.decode(os.path.join(AUDIO, "sfx_fluorescent_buzz_synth.mp3"))
    seg = cut_end - yellow0
    bz = np.tile(buzz, int(np.ceil(seg * SR / buzz.shape[1])))[:, :int(seg * SR)].copy()
    tt = np.arange(bz.shape[1]) / SR
    grow = 0.11 * (1 + 1.4 * np.clip((tt - (ev["pull"] - yellow0)) / 8.0, 0, 1))      # buzz gets louder at the end
    flick = np.ones_like(tt)
    for k in range(40):                                                                 # occasional flicker dropouts
        c = (k * 37 % 97) / 97 * seg
        flick[(tt > c) & (tt < c + 0.08)] = 0.35
    bz *= grow * flick
    put(bz, yellow0, 1.0)
    hum = AP.decode(os.path.join(AUDIO, "sfx_distant_hum_src.mp3"))
    hum = np.stack([AP._bp(hum.mean(axis=0), 30, 220)] * 2)
    hum = hum / max(1e-6, np.abs(hum).max())
    put(hum, yellow0, 0.12, length=seg, fade=0.6)
    steps = AP.decode(os.path.join(AUDIO, "sfx_footsteps_src.mp3"))
    steps = np.stack([AP._bp(steps.mean(axis=0), 60, 900)] * 2)                       # damp carpet: muffled
    steps = steps / max(1e-6, np.abs(steps).max())
    for a, b, g in ev["walking"]:
        put(steps, a, g, length=b - a, fade=0.3)
    put(AP.decode(os.path.join(AUDIO, "sfx_marker_squeak_synth.mp3")), ev["draw"] + 0.4, 0.5)
    put(AP.decode(os.path.join(AUDIO, "sfx_marker_squeak_synth.mp3")), ev["tally"] + 0.2, 0.5)
    put(AP.decode(os.path.join(AUDIO, "sfx_door_creak.mp3")), ev["door"] + 0.3, 0.7)
    # glitch noise when I fall through the wall
    g = np.random.default_rng(5).uniform(-1, 1, int(0.5 * SR)).astype(np.float32)
    g = np.round(g * 4) / 4 * np.linspace(1, 0, len(g))
    put(np.stack([g, g]), ev["fall"] - 0.35, 0.25)
    # room-tone seam: one 2-s room tone; its 2nd second opens the video, its 1st second closes it
    rt = AP._bp(np.random.default_rng(9).normal(0, 1, 2 * SR).astype(np.float32), 60, 2000) * 0.012
    put(np.stack([rt[SR:], rt[SR:]]), 0.0, 1.0)
    put(np.stack([rt[:SR], rt[:SR]]), total - 1.0, 1.0)
    put(np.stack([rt[SR:], rt[SR:]]) * 0, 0, 1.0)
    out[:, int(cut_end * SR):] = out[:, int(cut_end * SR):] * 0 + np.stack([rt[:SR], rt[:SR]])[:, :n - int(cut_end * SR)]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    out *= 0.89 / max(1e-6, np.abs(out).max())
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((out.T * 32767).astype(np.int16).tobytes())
