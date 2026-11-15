"""
PART 3 audio for "I Got Transported Into a Manhua... But I'm Not the Main Character".

Continuity: reuses audio_pipeline.py helpers and the SAME voice IDs from voices.json for narrator,
protagonist, young_master and system. Only TWO new voices are added (ancient_spirit, stranger_girl)
via Voice Design; if the account can't use Voice Design, a premade voice is recorded instead.
New files go to ./audio/part3 (cached, never regenerated). Series music + matching SFX are reused.
"""
import json
import os
import sys
import wave

import numpy as np

import audio_pipeline as AP

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO1 = os.path.join(HERE, "audio")
AUDIO2 = os.path.join(HERE, "audio", "part2")
AUDIO3 = os.path.join(HERE, "audio", "part3")
TIMINGS3 = os.path.join(HERE, "timings_part3.json")

NEW_VOICES = {
    "ancient_spirit": ("Ancient Spirit", "Very old wise male voice, deep, slow, echoing like inside a cave, mystical",
                       ("pqHfZKP75CvOlQylNhV4", "Bill")),
    "stranger_girl": ("Stranger Girl", "Young female, 20s, sarcastic and tired, casual modern way of speaking, dry humor",
                      ("FGY2WhTYpPnrIDTdsKH5", "Laura")),
}

LINES = [
    ("q01", 0, "narrator", "[fast] Previously: the system wasn't mine, my shop exploded, and now I'm the sidekick. Sidekicks die in chapter fifty."),
    ("q02", 1, "protagonist", "[calm] Brother, follow me. Great treasures await."),
    ("q03", 1, "narrator", "[deadpan] Great. Three chapters to live."),
    ("q04", 2, "ancient_spirit", "[echoing] Chosen one. Take my inheritance."),
    ("q05", 2, "ancient_spirit", "[echoing] [unsure] And you... take... this."),
    ("q06", 2, "system", "[excited] Ding! Item obtained: Stone. Rarity: Stone."),
    ("q07", 2, "narrator", "[pause] ...Thanks."),
    ("q08", 3, "narrator", "[screams] I DIDN'T AIM!"),
    ("q09", 3, "protagonist", "[impressed] Brother... you were hiding your strength."),
    ("q10", 3, "narrator", "[whispers] I was not."),
    ("q11", 4, "young_master", "[laughs] To break the hero, I'll kill his precious brother first!"),
    ("q12", 4, "narrator", "[deadpan] Of course. [panicked] Of COURSE."),
    ("q13", 5, "stranger_girl", "[sighs] You too, huh? Not the main character?"),
    ("q14", 5, "narrator", "[shocked] Wait. You're from Earth?!"),
    ("q15", 5, "stranger_girl", "[deadpan] I'm the villainess's maid. I die in chapter twelve. [pause] Of the sequel."),
    ("q16", 6, "stranger_girl", "Want to survive this story together?"),
    ("q17", 6, "narrator", "[pause] [hopeful] ...Yeah."),
]

BEATS = {
    0: [("wait", 0.2), ("line", "q01", 0.3)],
    1: [("wait", 1.8), ("line", "q02", 0.5), ("line", "q03", 0.7)],
    2: [("wait", 1.0), ("line", "q04", 0.5), ("wait", 0.6), ("line", "q05", 0.4), ("line", "q06", 0.4), ("line", "q07", 0.7)],
    3: [("wait", 3.2), ("line", "q08", 0.9), ("line", "q09", 0.4), ("line", "q10", 0.7)],
    4: [("wait", 1.4), ("line", "q11", 0.5), ("line", "q12", 0.7)],
    5: [("wait", 1.8), ("line", "q13", 0.4), ("line", "q14", 0.4), ("line", "q15", 0.7)],
    6: [("wait", 0.3), ("line", "q16", 0.4), ("line", "q17", 0.6), ("wait", 1.2), ("wait", 3.6)],
}
SCENE_NAMES = {0: "Recap: previously...", 1: "Secret Realm, chapter 47", 2: "Inheritance... and a rock",
               3: "Spirit beast: BONK x3", 4: "Chapter 50: the Young Master", 5: "Time freezes: the maid",
               6: "Survive together / Part 4"}

# Only new SFX are generated; music and other matching sounds come from Parts 1-2
SFX3 = {
    "realm_hum": ("Mystical crystal cave ambience, shimmering hum, distant water drips", 6.0, True),
    "sword_reveal": ("Legendary sword appearing, holy choir shimmer", 2.0, False),
    "rock_drop": ("Small plain rock dropped into a hand, dull clack", 0.6, False),
    "beast_roar": ("Giant spirit beast roaring, monstrous and echoing", 2.0, False),
    "bonk": ("Cartoon bonk, rock bouncing off a stone wall", 0.5, False),
    "beast_fall": ("Huge creature collapsing to the ground, heavy thud", 1.5, False),
    "dark_aura": ("Dark evil aura surging, ominous deep whoosh", 1.5, False),
    "freeze_time": ("Time freezing, sudden crystalline whoosh then silence", 1.5, False),
    "mop_squeak": ("Mop squeaking on a wet wooden floor", 1.0, False),
    "glass_crack": ("Glass cracking and then shattering", 2.0, False),
}


def generate_all():
    os.makedirs(AUDIO3, exist_ok=True)
    client = AP.get_client()                       # stops with an exact fix if key/network are wrong
    usage_path = os.path.join(AUDIO3, "elevenlabs_usage.json")
    usage = AP._load(usage_path, {"tts_characters": 0, "voice_design_preview_characters": 0, "sfx_seconds": 0.0})
    vj = AP._load(AP.VOICES_JSON, {})
    for role in ("narrator", "protagonist", "young_master", "system"):
        if role not in vj:
            sys.exit(f"STOP: voices.json has no '{role}' - earlier parts' voices are required for continuity.")
        print(f"  reuse   voice '{role}' -> {vj[role]['voice_id']} ({vj[role]['name']})")
    for role, (name, desc, (fid, fname)) in NEW_VOICES.items():
        if role in vj:
            print(f"  cached  voice '{role}' -> {vj[role]['voice_id']}")
            continue
        try:
            r = client.text_to_voice.design(voice_description=desc, model_id=AP.DESIGN_MODEL, auto_generate_text=True)
            usage["voice_design_preview_characters"] += len(getattr(r, "text", "") or "")
            v = client.text_to_voice.create(voice_name=name, voice_description=desc,
                                            generated_voice_id=r.previews[0].generated_voice_id)
            vj[role] = {"voice_id": v.voice_id, "name": name, "description": desc, "source": "voice_design"}
        except Exception as e:  # noqa: BLE001
            print(f"  Voice Design unavailable ({AP._err(e)}) -> premade '{fname}' for {role}")
            vj[role] = {"voice_id": fid, "name": fname, "description": desc,
                        "source": "premade fallback (Voice Design needs a paid ElevenLabs plan). Delete this entry and "
                                  f"audio/part3/q*_{role}.* to regenerate with a designed voice."}
        AP._save(AP.VOICES_JSON, vj)
        print(f"  voice '{role}' -> {vj[role]['voice_id']} ({vj[role]['name']})")
    AP.AUDIO, AP.LINES, AP.USAGE_JSON = AUDIO3, LINES, usage_path
    AP.ensure_lines(client, vj, usage)
    AP.SFX = SFX3
    failed = AP.ensure_sfx(client, usage)
    AP._save(usage_path, usage)
    return usage, failed


def build_timeline():
    AP.AUDIO, AP.LINES, AP.BEATS, AP.SCENE_NAMES = AUDIO3, LINES, BEATS, SCENE_NAMES
    tl = AP.build_timeline()
    for L in tl["lines"].values():
        L["file"] = "audio/part3/" + os.path.basename(L["file"])
    return tl


def save_timings(tl):
    AP.TIMINGS_JSON = TIMINGS3
    AP.save_timings(tl)


def _sfx(name, failed):
    for d in (AUDIO3, AUDIO2, AUDIO1):
        p = os.path.join(d, f"sfx_{name}.mp3")
        if os.path.exists(p):
            return AP.decode(p)
    failed.setdefault(name, "missing")
    return AP.placeholder(name, 1.0)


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

    def echo(sig, taps):
        wet = np.pad(sig, ((0, 0), (0, int(max(d for d, _ in taps) * SR) + 1)))
        dry = wet.copy()
        for d_, g in taps:
            k = int(d_ * SR)
            wet[:, k:] += dry[:, :-k] * g
        return wet / max(1e-6, np.abs(wet).max()) * 0.85

    for L in tl["lines"].values():
        sig = AP.decode(os.path.join(HERE, L["file"]))
        sig = sig / max(1e-6, np.abs(sig).max()) * 0.85
        if L["speaker"] == "protagonist":            # same anime-hero echo as before
            sig = echo(sig, ((0.11, 0.35), (0.23, 0.2), (0.37, 0.1)))
        elif L["speaker"] == "system":               # same digital shimmer as Part 2
            sig = echo(sig, ((0.012, 0.45),))
        elif L["speaker"] == "ancient_spirit":       # cave echo
            sig = echo(sig, ((0.09, 0.5), (0.21, 0.4), (0.38, 0.3), (0.6, 0.2), (0.9, 0.12)))
        put(voice, sig, L["start"])

    S = lambda k: _sfx(k, failed)  # noqa: E731
    sc = {s["scene"]: s for s in tl["scenes"]}
    put(fx, S("recap_whoosh"), 0.1, 0.6)
    put(fx, S("recap_whoosh"), 3.0, 0.5)
    put(fx, S("realm_hum"), sc[1]["start"], 0.35, length=sc[4]["start"] - sc[1]["start"], fade=0.5)
    put(fx, S("stamp"), ev["ch47"], 0.6)
    put(fx, S("stamp"), ev["three"], 0.5)
    put(fx, S("sword_reveal"), ev["inherit"] - 0.2, 0.7)
    put(fx, S("rock_drop"), ev["this"], 0.8)
    put(fx, S("system_chime"), ev["ding"], 0.8)
    put(fx, S("record_scratch"), ev["thanks"] - 0.1, 0.4)
    put(fx, S("beast_roar"), ev["roar"], 0.8)
    put(fx, S("aura_clash"), ev["roar"] + 1.2, 0.4)
    for k in ("bonk1", "bonk2", "bonk3"):
        put(fx, S("bonk"), ev[k], 0.8)
    put(fx, S("bonk"), ev["aim"], 1.0)
    put(fx, S("beast_fall"), ev["aim"] + 0.5, 0.9)
    put(fx, S("golden_shine"), ev["impressed"], 0.35)
    put(fx, S("stamp"), ev["ch50"], 0.6)
    put(fx, S("dark_aura"), ev["ch50"] + 0.4, 0.6)
    put(fx, S("dark_aura"), ev["kill"], 0.8)
    put(fx, S("dramatic_sting"), ev["course2"], 0.5)
    put(fx, S("freeze_time"), ev["freeze"], 0.8)
    put(fx, S("mop_squeak"), ev["freeze"] + 0.8, 0.6)
    put(fx, S("stamp"), ev["twelve"], 0.5)
    put(fx, S("glass_crack"), ev["crack"], 0.9)
    put(fx, S("tbc_sting"), ev["tbc"], 0.7)

    # series music, silent while time is frozen (scene 5-6 until the crack), ducked under voices
    put(music, S("music_bg"), 0, 1.0, length=total, fade=1.0)
    a, b = int(ev["freeze"] * SR), int(ev["crack"] * SR)
    music[:, a:b] *= 0.12
    act = (np.abs(voice).max(axis=0) > 0.02).astype(np.float32)
    k = int(0.3 * SR)
    act = np.clip(np.convolve(act, np.ones(k, np.float32) / k, mode="same") * 4, 0, 1)
    vrms = np.sqrt(np.mean(voice[:, act > 0.5] ** 2))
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


if __name__ == "__main__":
    usage, failed = generate_all()
    tl = build_timeline()
    save_timings(tl)
    print(json.dumps([(s["scene"], s["name"], s["start"], s["end"]) for s in tl["scenes"]]), "total", tl["total"])
    print("usage", usage, "failed", failed)
