"""
PART 4 audio for "I Got Transported Into a Manhua... But I'm Not the Main Character".

Continuity: reuses audio_pipeline.py helpers and the SAME voice IDs from voices.json (narrator,
protagonist, young_master, system, stranger_girl). Adds only AUTHOR (Voice Design; premade fallback
if the account can't use Voice Design). New files -> ./audio/part4 (cached, never regenerated).

DRAFT MODE: if the ElevenLabs account doesn't have enough credits left for ALL missing lines, no TTS
is requested (so credits aren't burned on half a script). Instead each line gets a temporary
"guide track" in .cache/part4_draft (estimated length, syllable-shaped envelope for lip sync, evenly
spaced word timings). Run again once credits are available: the real voices are generated, the
timeline is rebuilt from their true lengths and timings_part4.json is overwritten with real timings.
"""
import json
import os
import re
import subprocess
import sys
import wave

import numpy as np

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIRS = [os.path.join(HERE, "audio", d) for d in ("part3", "part2", "")] + [os.path.join(HERE, "..", "horror_useless", "audio")]
AUDIO4 = os.path.join(HERE, "audio", "part4")
DRAFT = os.path.join(HERE, ".cache", "part4_draft")
TIMINGS4 = os.path.join(HERE, "timings_part4.json")

AUTHOR = ("Author", "Tired adult male, 30s, sleepy and casual, mumbling to himself, slightly booming like a voice from the sky",
          ("CwhRBWXzGAHq8TQ4Fs17", "Roger"))

LINES = [
    ("r01", 0, "narrator", "[fast] Previously: I got a rock, the villain wants me dead, and the world froze. Also, I met a maid."),
    ("r02", 1, "narrator", "[nervous] So... why is everything frozen?"),
    ("r03", 1, "stranger_girl", "[deadpan] The author's on break. When he stops writing, the world stops. Extras like us can still move."),
    ("r04", 1, "narrator", "[panicked] How long are his breaks?"),
    ("r05", 1, "stranger_girl", "[sighs] Authors? Could be a week. Could be a year."),
    ("r06", 2, "narrator", "[whispers] There it is. My death. In pencil."),
    ("r07", 3, "stranger_girl", "[sighs] Figures. We're extras. Our edits don't count."),
    ("r08", 3, "narrator", "[frustrated] Then what's the point of us?!"),
    ("r09", 4, "narrator", "[slowly] Wait. The author gave me this rock for no reason. [pause] Authors don't do things for no reason."),
    ("r10", 4, "stranger_girl", "[surprised] A plot item... for an extra?"),
    ("r11", 4, "narrator", "[determined] Then it's MY plot item."),
    ("r12", 5, "author", "[yawns] Okay... break's over. Where was I? [pause] Ah, right. The sidekick's death scene."),
    ("r13", 5, "narrator", "[panicked] He's back! RUN!"),
    ("r14", 6, "stranger_girl", "[shouting] WHAT DID IT DO?!"),
]

BEATS = {
    0: [("wait", 0.2), ("line", "r01", 0.3)],
    1: [("wait", 1.2), ("line", "r02", 0.4), ("line", "r03", 0.4), ("line", "r04", 0.4), ("line", "r05", 0.6)],
    2: [("wait", 3.0), ("wait", 1.2), ("line", "r06", 0.7)],
    3: [("wait", 2.6), ("line", "r07", 0.4), ("line", "r08", 0.6)],
    4: [("wait", 1.0), ("line", "r09", 0.5), ("line", "r10", 0.4), ("line", "r11", 0.7)],
    5: [("wait", 1.6), ("line", "r12", 0.5), ("line", "r13", 0.4), ("wait", 2.0)],
    6: [("wait", 2.2), ("line", "r14", 0.4), ("wait", 0.5), ("wait", 3.6)],
}
SCENE_NAMES = {0: "Recap: previously...", 1: "Frozen battlefield: the author's break", 2: "Stairway to the author's sky",
               3: "Our edits don't count", 4: "MY plot item", 5: "The author returns: RUN!", 6: "The rock cracks / Part 5"}

# Part 4 uses only already-generated ElevenLabs SFX from the series (no new credits needed)
SFX_REUSE = ["recap_whoosh", "freeze_time", "dark_aura", "window_whoosh", "sword_reveal", "golden_shine", "stamp",
             "glitch", "page_flip", "aura_clash", "rock_drop", "running_whoosh", "aura_blast", "glass_crack",
             "dramatic_sting", "tbc_sting", "system_chime", "music_bg"]


def _est_duration(text):
    clean = re.sub(r"\[[^\]]*\]", "", text)
    words = clean.split()
    return 0.35 + len(words) * 0.36 + 0.55 * text.count("[pause]") + 0.25 * clean.count("...") + 0.3


def _make_guide(lid, spk, text):
    """Temporary guide track: quiet syllable-shaped noise (drives lip sync, never mixed) + even word timings."""
    os.makedirs(DRAFT, exist_ok=True)
    mp3, js = os.path.join(DRAFT, f"{lid}_{spk}.mp3"), os.path.join(DRAFT, f"{lid}_{spk}.json")
    if os.path.exists(mp3) and os.path.exists(js):
        return
    dur = _est_duration(text)
    SR = AP.SR
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(abs(hash(lid)) % 2**32)
    env = np.clip(np.sin(2 * np.pi * 4.2 * t + rng.uniform(0, 6)), 0, None) ** 1.5
    sig = (rng.normal(0, 1, n) * env * 0.3).astype(np.float32)
    wav = mp3[:-4] + ".wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(sig, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, mp3], check=True)
    os.remove(wav)
    # even word timings over the speaking part, character-level arrays like the real API
    chars, st, en = list(text), [0.0] * len(text), [0.0] * len(text)
    spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text))]
    total_len = sum(b - a for a, b in spans) or 1
    cur = 0.25
    speak = dur - 0.55
    for a, b in spans:
        wd = speak * (b - a) / total_len
        for i in range(a, b):
            st[i] = cur + wd * (i - a) / (b - a)
            en[i] = cur + wd * (i - a + 1) / (b - a)
        cur += wd
    with open(js, "w") as f:
        json.dump({"text": text, "chars": chars, "start": st, "end": en, "draft": True}, f)


def generate_all():
    os.makedirs(AUDIO4, exist_ok=True)
    client = AP.get_client()
    usage_path = os.path.join(AUDIO4, "elevenlabs_usage.json")
    usage = AP._load(usage_path, {"tts_characters": 0, "voice_design_preview_characters": 0, "sfx_seconds": 0.0})
    vj = AP._load(AP.VOICES_JSON, {})
    for role in ("narrator", "protagonist", "young_master", "system", "stranger_girl"):
        if role not in vj:
            sys.exit(f"STOP: voices.json has no '{role}' - earlier parts' voices are required for continuity.")
        print(f"  reuse   voice '{role}' -> {vj[role]['voice_id']} ({vj[role]['name']})")
    if "author" not in vj:
        name, desc, (fid, fname) = AUTHOR
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
            usage["voice_design_preview_characters"] += len(getattr(r, "text", "") or "")
            v = client.text_to_voice.create(voice_name=name, voice_description=desc,
                                            generated_voice_id=r.previews[0].generated_voice_id)
            vj["author"] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001
            print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{fname}' for author")
            vj["author"] = {"voice_id": fid, "name": fname, "description": desc,
                            "source": "premade fallback (Voice Design needs a paid ElevenLabs plan). Delete this entry "
                                      "and audio/part4/r*_author.* to regenerate with a designed voice."}
        AP._save(AP.VOICES_JSON, vj)
    print(f"  voice 'author' -> {vj['author']['voice_id']} ({vj['author']['name']})")

    missing = [(lid, spk, txt) for lid, _, spk, txt in LINES
               if not (os.path.exists(os.path.join(AUDIO4, f"{lid}_{spk}.mp3")) and os.path.exists(os.path.join(AUDIO4, f"{lid}_{spk}.json")))]
    need = sum(len(txt) for _, _, txt in missing)
    try:
        sub = client.user.subscription.get()
        left = sub.character_limit - sub.character_count
    except Exception:  # noqa: BLE001
        left = None
    draft = bool(missing) and (left is None or left < need)
    if draft:
        print(f"  DRAFT MODE: {need} characters needed for {len(missing)} lines, only {left} credits left. "
              "No TTS requested; temporary guide tracks are used. Re-run when credits are available.")
        for lid, spk, txt in missing:
            _make_guide(lid, spk, txt)
    else:
        AP.AUDIO, AP.LINES, AP.USAGE_JSON = AUDIO4, LINES, usage_path
        AP.ensure_lines(client, vj, usage)
    AP._save(usage_path, usage)
    return usage, {}, draft


def build_timeline(draft):
    AP.LINES, AP.BEATS, AP.SCENE_NAMES = LINES, BEATS, SCENE_NAMES
    # each line comes from audio/part4 if it exists there, else from the draft guide track
    real = {lid for lid, _, spk, _ in LINES if os.path.exists(os.path.join(AUDIO4, f"{lid}_{spk}.mp3"))}
    piper = {lid for lid, _, spk, _ in LINES if lid not in real and os.path.exists(os.path.join(AUDIO4, "piper", f"{lid}_{spk}.mp3"))}
    tmp = os.path.join(HERE, ".cache", "part4_mixed")
    os.makedirs(tmp, exist_ok=True)
    for lid, _, spk, _ in LINES:
        src = AUDIO4 if lid in real else (os.path.join(AUDIO4, "piper") if lid in piper else DRAFT)
        for ext in (".mp3", ".json"):
            dst = os.path.join(tmp, f"{lid}_{spk}{ext}")
            if os.path.lexists(dst):
                os.remove(dst)
            os.symlink(os.path.join(src, f"{lid}_{spk}{ext}"), dst)
    AP.AUDIO = tmp
    tl = AP.build_timeline()
    for L in tl["lines"].values():
        L["draft"] = L["id"] not in real and L["id"] not in piper
        L["tts"] = "elevenlabs" if L["id"] in real else ("piper" if L["id"] in piper else "draft")
        L["file"] = {"elevenlabs": "audio/part4/", "piper": "audio/part4/piper/", "draft": ".cache/part4_draft/"}[L["tts"]] \
            + os.path.basename(L["file"])
    tl["draft"] = any(L["draft"] for L in tl["lines"].values())
    return tl


def save_timings(tl):
    out = {"draft": tl["draft"],
           "note": ("DRAFT: estimated timings from guide tracks (ElevenLabs credits ran out). Re-run "
                    "manhua_extra_part4.py when credits are available to replace them with real word timings.")
           if tl["draft"] else ("Mixed voiceover: lines with tts=elevenlabs have real word timings from ElevenLabs "
                                "text-to-speech with timestamps; lines with tts=piper were voiced locally with Piper "
                                "(no timestamp output) and their word timings are spread over the voiced span."),
           "total_seconds": tl["total"], "scenes": tl["scenes"],
           "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]}
    AP._save(TIMINGS4, out)


def _sfx(name):
    for d in AUDIO_DIRS:
        p = os.path.join(d, f"sfx_{name}.mp3")
        if os.path.exists(p):
            return AP.decode(p)
    return AP.placeholder(name, 1.0)


def build_mix(tl, ev, out_wav):
    SR = AP.SR
    total = tl["total"]
    n = int(total * SR) + SR
    voice, fx, music = (np.zeros((2, n), np.float32) for _ in range(3))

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

    def echo(sig, taps):
        wet = np.pad(sig, ((0, 0), (0, int(max(d for d, _ in taps) * SR) + 1)))
        dry = wet.copy()
        for d_, g in taps:
            k = int(d_ * SR)
            wet[:, k:] += dry[:, :-k] * g
        return wet / max(1e-6, np.abs(wet).max()) * 0.85

    for L in tl["lines"].values():
        if L["draft"]:
            continue                                  # guide tracks are never mixed
        sig = AP.decode(os.path.join(HERE, L["file"]))
        sig = sig / max(1e-6, np.abs(sig).max()) * 0.85
        if L["speaker"] == "author":                  # booming voice from the sky
            sig = echo(sig, ((0.07, 0.4), (0.16, 0.3), (0.3, 0.2)))
        put(voice, sig, L["start"])

    sc = {s["scene"]: s for s in tl["scenes"]}
    put(fx, _sfx("recap_whoosh"), 0.1, 0.6)
    put(fx, _sfx("recap_whoosh"), 3.0, 0.5)
    put(fx, _sfx("freeze_time"), sc[1]["start"], 0.5)
    put(fx, _sfx("dark_aura"), sc[1]["start"] + 0.4, 0.25)
    for k in range(4):
        put(fx, _sfx("window_whoosh"), ev["climb"] + k * 0.7, 0.4)
    put(fx, _sfx("sword_reveal"), ev["page"], 0.6)
    put(fx, _sfx("dramatic_sting"), ev["death"], 0.5)
    put(fx, _sfx("page_flip"), ev["scribble1"], 0.5)
    put(fx, _sfx("glitch"), ev["slide1"], 0.5)
    put(fx, _sfx("page_flip"), ev["scribble2"], 0.5)
    put(fx, _sfx("glitch"), ev["slide2"], 0.5)
    put(fx, _sfx("golden_shine"), ev["glow"], 0.4)
    put(fx, _sfx("system_chime"), ev["myitem"], 0.6)
    put(fx, _sfx("aura_clash"), ev["rumble"], 0.7)
    for k in range(10):                              # TAP TAP typing
        put(fx, _sfx("rock_drop"), ev["typing"] + k * 0.28 + (0.1 if k % 3 == 0 else 0), 0.35)
    put(fx, _sfx("running_whoosh"), ev["run"], 0.6)
    put(fx, _sfx("golden_shine"), ev["color"], 0.5)
    put(fx, _sfx("aura_blast"), ev["unfreeze"], 0.7)
    put(fx, _sfx("glass_crack"), ev["crack"], 0.9)
    put(fx, _sfx("sword_reveal"), ev["crack"] + 0.1, 0.7)
    put(fx, _sfx("tbc_sting"), ev["final"], 0.7)

    put(music, _sfx("music_bg"), 0, 1.0, length=total, fade=1.0)
    a, b = int(sc[1]["start"] * SR), int(ev["color"] * SR)
    music[:, a:b] *= 0.15                            # world frozen: music almost silent
    c, d = int(ev["black"] * SR), int(ev["final"] * SR)
    music[:, c:d] = 0
    act = (np.abs(voice).max(axis=0) > 0.02).astype(np.float32)
    if act.any():
        k = int(0.3 * SR)
        act = np.clip(np.convolve(act, np.ones(k, np.float32) / k, mode="same") * 4, 0, 1)
        vrms = np.sqrt(np.mean(voice[:, act > 0.5] ** 2))
    else:
        vrms = 0.12
    mrms = np.sqrt(np.mean(music[:, :a] ** 2)) + 1e-9
    music *= vrms * 10 ** (-10 / 20) / mrms
    music *= 1 - (1 - 10 ** (-8 / 20)) * act          # about -18 dB re voice while someone speaks

    mix = voice + fx + music
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    mix = mix[:, :int(total * SR)]
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix.T * 32767).astype(np.int16).tobytes())


# ==========================================================================
# MIXED MODE (chosen by the user): the remaining ElevenLabs credits voice these short narrator lines
# with the series voice; every other line is voiced locally with Piper (free, no credits).
# ==========================================================================
ELEVEN_LINES = ("r02", "r04", "r06", "r08", "r11", "r13")       # 227 characters
PIPER_DIR = os.path.join(AUDIO4, "piper")
PIPER_MODELS = os.path.join(HERE, ".cache", "piper")
PIPER_VOICE = {"narrator": "en_US-joe-medium", "stranger_girl": "en_US-amy-medium", "author": "en_US-ryan-high"}


def generate_eleven_subset():
    client = AP.get_client()
    usage_path = os.path.join(AUDIO4, "elevenlabs_usage.json")
    usage = AP._load(usage_path, {"tts_characters": 0, "voice_design_preview_characters": 0, "sfx_seconds": 0.0})
    vj = AP._load(AP.VOICES_JSON, {})
    subset = [L for L in LINES if L[0] in ELEVEN_LINES]
    need = sum(len(L[3]) for L in subset if not os.path.exists(os.path.join(AUDIO4, f"{L[0]}_{L[2]}.mp3")))
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if need > left:
        sys.exit(f"STOP: {need} credits needed for the ElevenLabs subset, {left} left.")
    AP.AUDIO, AP.LINES, AP.USAGE_JSON = AUDIO4, subset, usage_path
    AP.ensure_lines(client, vj, usage)
    AP._save(usage_path, usage)
    return usage


def piper_line(lid, spk, text):
    """Voice one line with Piper (tags stripped). Word timings: words spread over the voiced span,
    proportional to their length (Piper has no timestamp output)."""
    os.makedirs(PIPER_DIR, exist_ok=True)
    mp3, js = os.path.join(PIPER_DIR, f"{lid}_{spk}.mp3"), os.path.join(PIPER_DIR, f"{lid}_{spk}.json")
    if os.path.exists(mp3) and os.path.exists(js):
        return
    clean = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", text)).strip()
    wav = mp3[:-4] + ".wav"
    model = os.path.join(PIPER_MODELS, PIPER_VOICE[spk] + ".onnx")
    length_scale = {"author": "1.15", "stranger_girl": "0.95"}.get(spk, "1.0")
    subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", wav, "--length-scale", length_scale],
                   input=clean.encode(), check=True, capture_output=True)
    pad = os.path.join(PIPER_DIR, "tmp_pad.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", "adelay=150|150,apad=pad_dur=0.25", "-ar", str(AP.SR), pad], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pad, "-b:a", "128k", mp3], check=True)
    os.remove(wav)
    os.remove(pad)
    sig = AP.decode(mp3).mean(axis=0)
    hop = AP.SR // 100
    e = np.array([np.sqrt(np.mean(sig[i:i + hop] ** 2)) for i in range(0, len(sig) - hop, hop)])
    on = np.where(e > e.max() * 0.06)[0]
    t0, t1 = (on[0] / 100, on[-1] / 100) if len(on) else (0.15, len(sig) / AP.SR - 0.25)
    masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
    spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", masked)]
    tot = sum(b - a + 1.5 for a, b in spans)
    chars, st, en = list(text), [0.0] * len(text), [0.0] * len(text)
    cur = t0
    for a, b in spans:
        wd = (t1 - t0) * (b - a + 1.5) / tot
        for i in range(a, b):
            st[i] = cur + wd * (i - a) / (b - a)
            en[i] = cur + wd * (i - a + 1) / (b - a)
        cur += wd
    with open(js, "w") as f:
        json.dump({"text": text, "chars": chars, "start": st, "end": en, "tts": "piper", "voice": PIPER_VOICE[spk]}, f)


def generate_mixed():
    usage = generate_eleven_subset()
    for lid, _, spk, txt in LINES:
        if lid not in ELEVEN_LINES and not os.path.exists(os.path.join(AUDIO4, f"{lid}_{spk}.mp3")):
            piper_line(lid, spk, txt)
    return usage
