"""
PART 2 audio for "I Got Transported Into a Manhua... But I'm Not the Main Character".

Continuity: reuses audio_pipeline.py (Part 1) helpers and the SAME voice IDs from voices.json for
narrator / protagonist / young_master. Only ONE new voice is created (SYSTEM, via Voice Design; if
the account can't use Voice Design, a premade voice is recorded in voices.json instead).
New files go to ./audio/part2 (cached, never regenerated). Part 1 music + matching SFX are reused.
"""
import json
import os
import sys

import numpy as np

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO1 = os.path.join(HERE, "audio")
AUDIO2 = os.path.join(HERE, "audio", "part2")
TIMINGS2 = os.path.join(HERE, "timings_part2.json")

SYSTEM_VOICE = ("System", "Robotic cheerful female AI voice, bright, slightly glitchy, like a game notification")
SYSTEM_FALLBACK = ("cgSgspJ2msm6clMCkdW9", "Jessica")   # premade: playful, bright, young female

LINES = [
    ("p01", 0, "narrator", "[fast] Previously: no system, no cheats, I die in chapter three. So I ran."),
    ("p02", 1, "narrator", "[relaxed] Day ten. No plot. No villains. Just noodles. [pause] I've never been this happy."),
    ("p03", 2, "protagonist", "[calm] One bowl, please."),
    ("p04", 2, "narrator", "[whispers] [panicked] No. No no no. Plot detected."),
    ("p05", 3, "system", "[excited] Ding! System activated!"),
    ("p06", 3, "narrator", "[excited] FINALLY! My cheat!"),
    ("p07", 3, "system", "[excited] Welcome, Host... [glitch] ...protagonist."),
    ("p08", 3, "narrator", "[pause] [deadpan] ...It was for him."),
    ("p09", 4, "young_master", "[laughs] So THIS is where you hide!"),
    ("p10", 4, "narrator", "[screams] MY NOODLES!"),
    ("p11", 5, "narrator", "[panicked] Oh no. It's chapter three. This is my death scene."),
    ("p12", 5, "protagonist", "[calm] He's with me. He's my brother."),
    ("p13", 6, "narrator", "[relieved] I survived! [pause] Wait. Brother? [slowly] [horrified] I'm the sidekick now. [pause] Sidekicks die in chapter fifty."),
]

BEATS = {
    0: [("wait", 0.3), ("line", "p01", 0.3)],
    1: [("wait", 2.0), ("line", "p02", 0.6)],
    2: [("wait", 2.2), ("line", "p03", 0.4), ("line", "p04", 0.6)],
    3: [("wait", 0.3), ("line", "p05", 0.3), ("line", "p06", 0.4), ("line", "p07", 0.5), ("wait", 1.8), ("line", "p08", 0.6)],
    4: [("wait", 0.6), ("line", "p09", 0.5), ("wait", 2.3), ("line", "p10", 0.6)],
    5: [("wait", 0.6), ("line", "p11", 0.5), ("wait", 1.8), ("line", "p12", 0.6)],
    6: [("wait", 0.3), ("line", "p13", 0.6), ("wait", 4.5)],
}
SCENE_NAMES = {0: "Recap: previously...", 1: "Noodle shop, day ten", 2: "The protagonist orders",
               3: "Ding! System (not mine)", 4: "Young Master: shop explodes", 5: "Chapter three: blocked",
               6: "Twist: sidekick"}

# New SFX for Part 2 (Part 1 files are reused where they fit: music, golden shine, stamp, sting, gong)
SFX2 = {
    "recap_whoosh": ("Fast page scrolling swipes, quick whooshes", 1.5, False),
    "shop_ambience": ("Cozy small noodle shop ambience, broth bubbling, light kitchen clatter", 6.0, True),
    "door_bell": ("Small shop door bell jingle", 1.0, False),
    "system_chime": ("Bright soft game notification chime, level up ding", 1.2, False),
    "glitch": ("Short digital glitch stutter", 0.8, False),
    "window_whoosh": ("Soft magical user interface panel sliding whoosh", 1.0, False),
    "door_kick": ("Wooden door kicked open violently and crashing", 1.2, False),
    "aura_clash": ("Two powerful energy auras clashing, rumbling crackling energy", 2.0, False),
    "shop_explosion": ("Big explosion destroying a small wooden shop, debris flying", 2.5, False),
    "block_clang": ("Energy attack blocked by a sword, metallic clang shockwave", 1.2, False),
    "record_scratch": ("Comedic vinyl record scratch freeze", 0.8, False),
}


# ==========================================================================
# Generation (all cached)
# ==========================================================================
def generate_all():
    os.makedirs(AUDIO2, exist_ok=True)
    client = AP.get_client()                       # stops with exact fix if key/network is wrong
    usage = AP._load(os.path.join(AUDIO2, "elevenlabs_usage.json"),
                     {"tts_characters": 0, "voice_design_preview_characters": 0, "sfx_seconds": 0.0})
    usage_path = os.path.join(AUDIO2, "elevenlabs_usage.json")

    # voices: reuse the three Part 1 IDs, add only SYSTEM
    vj = AP._load(AP.VOICES_JSON, {})
    for role in ("narrator", "protagonist", "young_master"):
        if role not in vj:
            sys.exit(f"STOP: voices.json has no '{role}' - Part 1 voices are required for continuity.")
        print(f"  reuse   voice '{role}' -> {vj[role]['voice_id']} ({vj[role]['name']})")
    if "system" not in vj:
        name, desc = SYSTEM_VOICE
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
            usage["voice_design_preview_characters"] += len(getattr(r, "text", "") or "")
            v = client.text_to_voice.create(voice_name=name, voice_description=desc,
                                            generated_voice_id=r.previews[0].generated_voice_id)
            vj["system"] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001
            print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{SYSTEM_FALLBACK[1]}' for system")
            vj["system"] = {"voice_id": SYSTEM_FALLBACK[0], "name": SYSTEM_FALLBACK[1], "description": desc,
                            "source": "premade fallback (Voice Design needs a paid ElevenLabs plan). Delete this "
                                      "entry and audio/part2/p*_system.* to regenerate with a designed voice."}
        AP._save(AP.VOICES_JSON, vj)
    print(f"  voice 'system' -> {vj['system']['voice_id']} ({vj['system']['name']})")

    # lines (eleven_v3 + timestamps)
    AP.AUDIO, AP.LINES = AUDIO2, LINES
    AP.USAGE_JSON = usage_path
    AP.ensure_lines(client, vj, usage)
    # new SFX only
    AP.SFX = SFX2
    failed = AP.ensure_sfx(client, usage)
    AP._save(usage_path, usage)
    return usage, failed


def build_timeline():
    AP.AUDIO, AP.LINES, AP.BEATS, AP.SCENE_NAMES = AUDIO2, LINES, BEATS, SCENE_NAMES
    tl = AP.build_timeline()
    for L in tl["lines"].values():
        L["file"] = "audio/part2/" + os.path.basename(L["file"])
    return tl


def save_timings(tl):
    AP.TIMINGS_JSON = TIMINGS2
    AP.save_timings(tl)


# ==========================================================================
# Mix
# ==========================================================================
def build_mix(tl, ev, failed, out_wav):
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

    for L in tl["lines"].values():
        sig = AP.decode(os.path.join(HERE, L["file"]))
        sig = sig / max(1e-6, np.abs(sig).max()) * 0.85
        if L["speaker"] == "protagonist":            # same anime-hero echo as Part 1
            wet = sig.copy()
            for d_, g in ((0.11, 0.35), (0.23, 0.2), (0.37, 0.1)):
                k = int(d_ * SR)
                wet[:, k:] += sig[:, :-k] * g
            sig = wet / max(1e-6, np.abs(wet).max()) * 0.85
        if L["speaker"] == "system":                 # slight digital shimmer
            k = int(0.012 * SR)
            wet = sig.copy()
            wet[:, k:] += sig[:, :-k] * 0.45
            sig = wet / max(1e-6, np.abs(wet).max()) * 0.8
        put(voice, sig, L["start"])

    def S(name):
        p2 = os.path.join(AUDIO2, f"sfx_{name}.mp3")
        p1 = os.path.join(AUDIO1, f"sfx_{name}.mp3")
        if os.path.exists(p2):
            return AP.decode(p2)
        if os.path.exists(p1):
            return AP.decode(p1)
        failed.setdefault(name, "missing")
        return AP.placeholder(name, 1.0)

    sc = {s["scene"]: s for s in tl["scenes"]}
    put(fx, S("recap_whoosh"), 0.1, 0.6)
    put(fx, S("recap_whoosh"), 2.6, 0.5)
    put(fx, S("shop_ambience"), sc[1]["start"], 0.35, length=ev["kick"] - sc[1]["start"], fade=0.3)
    put(fx, S("stamp"), ev["day10"], 0.5)
    put(fx, S("door_bell"), ev["bell"], 0.7)
    put(fx, S("golden_shine"), ev["bell"] + 0.2, 0.45)
    put(fx, S("dramatic_sting"), ev["plot"], 0.45)
    put(fx, S("system_chime"), ev["ding"], 0.8)
    put(fx, S("glitch"), ev["glitch"], 0.7)
    put(fx, S("window_whoosh"), ev["float"], 0.6)
    put(fx, S("record_scratch"), ev["forhim"] - 0.15, 0.5)
    put(fx, S("door_kick"), ev["kick"], 0.9)
    put(fx, S("fan_flourish"), ev["kick"] + 0.6, 0.5)
    put(fx, S("aura_clash"), ev["clash"], 0.8)
    put(fx, S("shop_explosion"), ev["boom"], 1.0)
    put(fx, S("running_whoosh"), ev["boom"] + 0.4, 0.4)
    put(fx, S("dramatic_sting"), ev["ch3"], 0.6)
    put(fx, S("aura_blast"), ev["aim"], 0.6)
    put(fx, S("block_clang"), ev["block"], 1.0)
    put(fx, S("record_scratch"), ev["freeze"], 0.6)
    put(fx, S("stamp"), ev["sidekick"], 0.6)
    put(fx, S("dramatic_sting"), ev["fifty"], 0.5)
    put(fx, S("tbc_sting"), ev["tbc"], 0.7)

    # Part 1 music bed, ducked under the voices (about -18 dB re voice while someone speaks)
    put(music, S("music_bg"), 0, 1.0, length=total, fade=1.0)
    a, b = int(ev["boom"] * SR), int((ev["boom"] + 1.2) * SR)
    music[:, a:b] *= np.linspace(1, 0.3, b - a)          # dip under the explosion
    act = (np.abs(voice).max(axis=0) > 0.02).astype(np.float32)
    k = int(0.3 * SR)
    act = np.clip(np.convolve(act, np.ones(k, np.float32) / k, mode="same") * 4, 0, 1)
    vrms = np.sqrt(np.mean(voice[:, act > 0.5] ** 2))
    mrms = np.sqrt(np.mean(music ** 2)) + 1e-9
    music *= vrms * 10 ** (-10 / 20) / mrms
    music *= 1 - (1 - 10 ** (-8 / 20)) * act

    mix = voice + fx + music
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    mix = mix[:, :int(total * SR)]
    import wave
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix.T * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    usage, failed = generate_all()
    tl = build_timeline()
    save_timings(tl)
    print(json.dumps([(s["scene"], s["name"], s["start"], s["end"]) for s in tl["scenes"]]), "total", tl["total"])
    print("usage", usage, "failed", failed)
