"""
PART 5 (finale) audio for "I Got Transported Into a Manhua... But I'm Not the Main Character".

Continuity: same voice IDs from voices.json (no new voices). VOICE FIRST: everything is generated before
any frame. New files -> ./audio/part5 (cached, never regenerated).

Voice engine: if the ElevenLabs account has enough credits for ALL missing lines, every line uses the
series voices (eleven_v3 + timestamps). Otherwise (the user chose this) every line is voiced locally with
Piper, like Part 4's fallback lines; "One bowl, please." reuses the real ElevenLabs clip from Part 2.
The warm ending music and the splash are synthesised (no Sound Effects credits left); other SFX are
reused ElevenLabs files from Parts 1-4.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import wave

import numpy as np

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO5 = os.path.join(HERE, "audio", "part5")
PIPER5 = os.path.join(AUDIO5, "piper")
PIPER_MODELS = os.path.join(HERE, ".cache", "piper")
TIMINGS5 = os.path.join(HERE, "timings_part5.json")
SFX_DIRS = [os.path.join(HERE, "audio", d) for d in ("part5", "part4", "part3", "part2", "")]

LINES = [
    ("s01", 0, "narrator", "[fast] Previously: my death is written in pencil, the author is back, and my rock just exploded."),
    ("s02", 1, "ancient_spirit", "[echoing] The author's eraser. It can change... one line."),
    ("s03", 1, "narrator", "[whispers] One line. Of the whole story."),
    ("s04", 2, "system", "[excited] Ding! Suggestion: erase 'sidekick', write 'main character'!"),
    ("s05", 2, "narrator", "[tempted] ...I could be the hero."),
    ("s06", 2, "stranger_girl", "[panting] Main characters get villains every chapter. Forever. [pause] Do you really want that?"),
    ("s07", 2, "narrator", "[pause] [softly] ...No. I really don't."),
    ("s08", 3, "narrator", "[determined] There. My one line."),
    ("s09", 4, "young_master", "[shocked] What?! [sniffs] ...Is that green onion?"),
    ("s10", 4, "protagonist", "[calm] Go, brother. Live your life."),
    ("s11", 5, "author", "[confused] Huh. I didn't write that. [long pause] ...Actually, I kind of like it. [yawns] Keeping it."),
    ("s12", 6, "protagonist", "[calm] One bowl, please."),
    ("s13", 6, "narrator", "[laughs] Coming right up."),
    ("s14", 6, "system", "[excited] Ding! New system activated! Host: you."),
    ("s15", 6, "narrator", "[softly] Nah. I'm good."),
    ("s16", 7, "young_master", "[sighs] ...This is my redemption arc?"),
]
REUSE = {"s12": os.path.join(HERE, "audio", "part2", "p03_protagonist")}     # identical line, series voice

BEATS = {
    0: [("wait", 0.2), ("line", "s01", 0.3)],
    1: [("wait", 3.0), ("line", "s02", 0.5), ("line", "s03", 0.8)],
    2: [("wait", 1.3), ("line", "s04", 0.4), ("line", "s05", 0.5), ("wait", 0.6), ("line", "s06", 0.4), ("line", "s07", 0.9)],
    3: [("wait", 4.4), ("line", "s08", 1.0)],
    4: [("wait", 1.4), ("line", "s09", 0.4), ("wait", 2.0), ("line", "s10", 0.9)],
    5: [("wait", 1.6), ("line", "s11", 1.1)],
    6: [("wait", 3.2), ("line", "s12", 0.4), ("line", "s13", 0.5), ("wait", 0.3), ("line", "s14", 0.4), ("wait", 0.9),
        ("line", "s15", 0.8), ("wait", 3.4)],
    7: [("wait", 6.2), ("wait", 0.8), ("line", "s16", 0.6), ("wait", 0.8)],
}
SCENE_NAMES = {0: "Recap: previously...", 1: "The author's eraser", 2: "Hero... or not?", 3: "My one line",
               4: "SPLASH: green onion", 5: "The author keeps it", 6: "The noodle shop / THE END",
               7: "Credits + post-credits"}

PIPER_VOICE = {"narrator": ("en_US-joe-medium", 1.0), "stranger_girl": ("en_US-amy-medium", 0.92),
               "author": ("en_US-ryan-high", 1.15), "protagonist": ("en_GB-alan-medium", 1.05),
               "young_master": ("en_US-bryce-medium", 0.95), "ancient_spirit": ("en_US-norman-medium", 1.3),
               "system": ("en_US-kristin-medium", 0.9)}


# ==========================================================================
# Voice generation
# ==========================================================================
def _segments(text):
    """Split at pause tags -> [(text, pause_after_seconds)]; other tags removed (Piper has no tags)."""
    parts = re.split(r"(\[long pause\]|\[pause\])", text)
    out = []
    for i in range(0, len(parts), 2):
        seg = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", parts[i])).strip()
        pause = 0.0
        if i + 1 < len(parts):
            pause = 1.1 if parts[i + 1] == "[long pause]" else 0.5
        if seg:
            out.append((seg, pause))
        elif out:
            out[-1] = (out[-1][0], out[-1][1] + pause)
    return out


def piper_line(lid, spk, text):
    os.makedirs(PIPER5, exist_ok=True)
    mp3, js = os.path.join(PIPER5, f"{lid}_{spk}.mp3"), os.path.join(PIPER5, f"{lid}_{spk}.json")
    if os.path.exists(mp3) and os.path.exists(js):
        return
    model, ls = PIPER_VOICE[spk]
    SR = AP.SR
    pieces, seg_spans = [np.zeros(int(0.15 * SR), np.float32)], []
    cur = 0.15
    for k, (seg, pause) in enumerate(_segments(text)):
        wav = os.path.join(PIPER5, f"tmp_{lid}_{k}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", os.path.join(PIPER_MODELS, model + ".onnx"), "-f", wav,
                        "--length-scale", str(ls)], input=seg.encode(), check=True, capture_output=True)
        sig = AP.decode(wav).mean(axis=0)
        os.remove(wav)
        e = np.abs(sig)
        nz = np.where(e > e.max() * 0.02)[0]
        sig = sig[max(0, nz[0] - 400): nz[-1] + 400] if len(nz) else sig
        seg_spans.append((seg, cur, cur + len(sig) / SR))
        pieces.append(sig.astype(np.float32))
        cur += len(sig) / SR
        if pause:
            pieces.append(np.zeros(int(pause * SR), np.float32))
            cur += pause
    pieces.append(np.zeros(int(0.25 * SR), np.float32))
    full = np.concatenate(pieces)
    tmpw = mp3[:-4] + ".wav"
    with wave.open(tmpw, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(full, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpw, "-b:a", "128k", mp3], check=True)
    os.remove(tmpw)
    # character-level timings: each segment's words spread over that segment's real span
    masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), text)
    spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", masked)]
    chars, st, en = list(text), [0.0] * len(text), [0.0] * len(text)
    wi = 0
    for seg, a0, a1 in seg_spans:
        n = len(seg.split())
        ws = spans[wi:wi + n]
        wi += n
        tot = sum(b - a + 1.5 for a, b in ws) or 1
        c = a0
        for a, b in ws:
            wd = (a1 - a0) * (b - a + 1.5) / tot
            for i in range(a, b):
                st[i] = c + wd * (i - a) / (b - a)
                en[i] = c + wd * (i - a + 1) / (b - a)
            c += wd
    with open(js, "w") as f:
        json.dump({"text": text, "chars": chars, "start": st, "end": en, "tts": "piper", "voice": model}, f)


def generate_all():
    os.makedirs(AUDIO5, exist_ok=True)
    client = AP.get_client()                       # stops with an exact fix if key/network are wrong
    usage_path = os.path.join(AUDIO5, "elevenlabs_usage.json")
    usage = AP._load(usage_path, {"tts_characters": 0, "sfx_seconds": 0.0, "engine": None})
    vj = AP._load(AP.VOICES_JSON, {})
    for role in ("narrator", "protagonist", "young_master", "system", "stranger_girl", "ancient_spirit", "author"):
        if role not in vj:
            sys.exit(f"STOP: voices.json has no '{role}'.")
    for lid, src in REUSE.items():                 # identical earlier line -> copy the ElevenLabs clip
        spk = [L[2] for L in LINES if L[0] == lid][0]
        for ext in (".mp3", ".json"):
            dst = os.path.join(AUDIO5, f"{lid}_{spk}{ext}")
            if not os.path.exists(dst):
                shutil.copy(src + ext, dst)
    missing = [L for L in LINES if not os.path.exists(os.path.join(AUDIO5, f"{L[0]}_{L[2]}.mp3"))
               and not os.path.exists(os.path.join(PIPER5, f"{L[0]}_{L[2]}.mp3"))]
    need = sum(len(L[3]) for L in missing)
    sub = client.user.subscription.get()
    left = sub.character_limit - sub.character_count
    if missing and left >= need:
        AP.AUDIO, AP.LINES, AP.USAGE_JSON = AUDIO5, missing, usage_path
        AP.ensure_lines(client, vj, usage)
        usage["engine"] = "elevenlabs"
    elif missing:
        print(f"  {need} characters needed, {left} ElevenLabs credits left -> Piper for {len(missing)} lines")
        for lid, _, spk, txt in missing:
            piper_line(lid, spk, txt)
            print(f"  piper   {lid}_{spk}.mp3 ({PIPER_VOICE[spk][0]})")
        usage["engine"] = "piper (+ reused ElevenLabs clip)"
    AP._save(usage_path, usage)
    synth_music_and_splash()
    return usage


# ==========================================================================
# Synthesised audio (no Sound Effects credits left)
# ==========================================================================
def synth_music_and_splash():
    SR = AP.SR
    music = os.path.join(AUDIO5, "music_calm_synth.mp3")
    if not os.path.exists(music):
        d, n = 24.0, int(24.0 * AP.SR)
        t = np.arange(n) / SR
        x = np.zeros(n, np.float32)
        rng = np.random.default_rng(47)
        pent = [293.66, 329.63, 392.0, 440.0, 493.88, 587.33, 659.25]
        beat = 60 / 66
        for b in range(int(d / beat)):                                   # soft guzheng plucks, no drums
            for sub, prob in ((0.0, 0.9), (0.5, 0.45)):
                if rng.random() < prob:
                    s0 = (b + sub) * beat
                    m = t >= s0
                    tt = t[m] - s0
                    f0 = pent[int(rng.integers(0, 7))] * (0.5 if rng.random() < 0.3 else 1)
                    x[m] += ((np.sin(2 * np.pi * f0 * tt) + 0.3 * np.sin(4 * np.pi * f0 * tt) + 0.12 * np.sin(6 * np.pi * f0 * tt))
                             * np.exp(-tt * 2.2) * 0.16).astype(np.float32)
        for i, f in enumerate((146.83, 220.0, 293.66)):                  # warm pad
            x += (np.sin(2 * np.pi * f * t) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 8 + i)) * 0.03).astype(np.float32)
        k = int(1.0 * SR)
        x[:k] *= np.linspace(0, 1, k)
        x[-k:] *= np.linspace(1, 0, k)
        _write_mp3(music, x / np.abs(x).max() * 0.7)
    splash = os.path.join(AUDIO5, "sfx_splash_synth.mp3")
    if not os.path.exists(splash):
        n = int(1.2 * SR)
        t = np.arange(n) / SR
        rng = np.random.default_rng(3)
        x = AP._bp(rng.normal(0, 1, n).astype(np.float32), 300, 6000) * np.exp(-t * 5)
        for k in range(25):                                                # droplets
            s0 = rng.uniform(0.1, 1.0)
            m = (t > s0) & (t < s0 + 0.05)
            x[m] += np.sin(2 * np.pi * rng.uniform(800, 2500) * (t[m] - s0)) * np.exp(-(t[m] - s0) * 60) * 0.5
        _write_mp3(splash, x / np.abs(x).max() * 0.8)


def _write_mp3(path, x):
    tmp = path[:-4] + ".wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(AP.SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-b:a", "160k", path], check=True)
    os.remove(tmp)


# ==========================================================================
# Timeline + timings
# ==========================================================================
def build_timeline():
    tmp = os.path.join(HERE, ".cache", "part5_lines")
    os.makedirs(tmp, exist_ok=True)
    src_of = {}
    for lid, _, spk, _ in LINES:
        src = AUDIO5 if os.path.exists(os.path.join(AUDIO5, f"{lid}_{spk}.mp3")) else PIPER5
        src_of[lid] = src
        for ext in (".mp3", ".json"):
            dst = os.path.join(tmp, f"{lid}_{spk}{ext}")
            if os.path.lexists(dst):
                os.remove(dst)
            os.symlink(os.path.join(src, f"{lid}_{spk}{ext}"), dst)
    AP.AUDIO, AP.LINES, AP.BEATS, AP.SCENE_NAMES = tmp, LINES, BEATS, SCENE_NAMES
    tl = AP.build_timeline()
    for L in tl["lines"].values():
        piper = src_of[L["id"]] == PIPER5
        L["tts"] = "piper" if piper else "elevenlabs"
        L["file"] = ("audio/part5/piper/" if piper else "audio/part5/") + os.path.basename(L["file"])
    return tl


def save_timings(tl):
    AP._save(TIMINGS5, {"note": "tts=elevenlabs: real word timings from ElevenLabs TTS with timestamps; tts=piper: "
                                "voiced locally with Piper (ElevenLabs credits exhausted), word timings spread over "
                                "each spoken segment.", "total_seconds": tl["total"], "scenes": tl["scenes"],
                        "lines": [{k: v for k, v in L.items() if k != "mouth"} for L in tl["lines"].values()]})


# ==========================================================================
# Mix
# ==========================================================================
def _sfx(name):
    for d in SFX_DIRS + [os.path.join(HERE, "..", "horror_useless", "audio")]:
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

    FX = {"protagonist": ((0.11, 0.35), (0.23, 0.2), (0.37, 0.1)), "system": ((0.012, 0.45),),
          "ancient_spirit": ((0.09, 0.5), (0.21, 0.4), (0.38, 0.3), (0.6, 0.2), (0.9, 0.12)),
          "author": ((0.07, 0.4), (0.16, 0.3), (0.3, 0.2))}
    for L in tl["lines"].values():
        sig = AP.decode(os.path.join(HERE, L["file"]))
        sig = sig / max(1e-6, np.abs(sig).max()) * 0.85
        if L["speaker"] in FX:
            sig = echo(sig, FX[L["speaker"]])
        put(voice, sig, L["start"])

    sc = {s["scene"]: s for s in tl["scenes"]}
    put(fx, _sfx("recap_whoosh"), 0.1, 0.6)
    put(fx, _sfx("recap_whoosh"), 3.0, 0.5)
    put(fx, _sfx("freeze_time"), sc[1]["start"], 0.6)
    put(fx, _sfx("glass_crack"), ev["shell"], 0.6)
    put(fx, _sfx("sword_reveal"), ev["eraser"], 0.7)
    put(fx, _sfx("system_chime"), ev["ding1"], 0.8)
    put(fx, _sfx("running_whoosh"), ev["girl"], 0.5)
    put(fx, _sfx("page_flip"), ev["erase"], 0.6)
    put(fx, _sfx("page_flip"), ev["write"], 0.5)
    put(fx, _sfx("golden_shine"), ev["there"], 0.7)
    put(fx, _sfx("aura_blast"), ev["snap"], 0.7)
    put(fx, AP.decode(os.path.join(AUDIO5, "sfx_splash_synth.mp3")), ev["splash"], 0.9)
    put(fx, _sfx("block_clang"), ev["strike"], 0.9)
    put(fx, _sfx("beast_fall"), ev["strike"] + 0.4, 0.5)
    for k in range(6):                                                 # typing... then it stops
        put(fx, _sfx("rock_drop"), sc[5]["start"] + k * 0.18, 0.3)
    put(fx, _sfx("shop_ambience"), sc[6]["start"], 0.3, length=ev["credits"] - sc[6]["start"], fade=0.8)
    put(fx, _sfx("door_bell"), sc[6]["start"] + 0.6, 0.4)
    put(fx, _sfx("system_chime"), ev["ding2"], 0.7)
    put(fx, _sfx("window_whoosh"), ev["close"], 0.5)
    put(fx, _sfx("golden_shine"), ev["theend"], 0.35)

    put(music, _sfx("music_bg"), 0, 1.0, length=sc[6]["start"] + 0.5, fade=1.0)
    a, b = int(sc[1]["start"] * SR), int(ev["snap"] * SR)
    music[:, a:b] *= 0.35                                              # slow-motion, hushed
    calm = AP.decode(os.path.join(AUDIO5, "music_calm_synth.mp3"))
    put(music, calm * 1.6, sc[6]["start"], 1.0, length=total - sc[6]["start"], fade=1.2)
    act = (np.abs(voice).max(axis=0) > 0.02).astype(np.float32)
    k = int(0.3 * SR)
    act = np.clip(np.convolve(act, np.ones(k, np.float32) / k, mode="same") * 4, 0, 1)
    vrms = np.sqrt(np.mean(voice[:, act > 0.5] ** 2))
    mrms = np.sqrt(np.mean(music[:, :a] ** 2)) + 1e-9
    music *= vrms * 10 ** (-10 / 20) / mrms
    music *= 1 - (1 - 10 ** (-8 / 20)) * act                           # about -18 dB re voice under speech

    mix = voice + fx + music
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    mix = mix[:, :int(total * SR)]
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix.T * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    u = generate_all()
    tl = build_timeline()
    save_timings(tl)
    print([(s["scene"], s["name"], s["start"], s["end"]) for s in tl["scenes"]], tl["total"], u)
