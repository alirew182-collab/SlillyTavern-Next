#!/usr/bin/env python3
"""Production script with real timecodes + per-shot image / animation prompts, and the YouTube package."""
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epcfg import EP, EPB, OUT, ROOT, SCRIPT as SDIR, all_shots  # noqa: E402

TL = json.loads((EPB / "audio" / "timeline.json").read_text())
SCRIPT = json.loads((SDIR / "script.json").read_text())
SHOTS = all_shots()
VIEWS = json.loads((SDIR / "views.json").read_text())
CAST = json.loads((ROOT / "script" / "cast.json").read_text())
MOOD = {"hook": "Hook theme — gong, low drone, solo erhu plays the Lamp motif (A-G-F-D-C-D), taiko heartbeat",
        "system": "System theme — bright guzheng arpeggios in D major pentatonic, music-box bells",
        "family": "Family theme — warm guzheng + dizi playing the Lamp motif in major",
        "villain_light": "Arrogance theme — plucked pipa bass walk, woodblock",
        "mystery": "Mystery — sparse guzheng harmonics, breathy dizi, low pad",
        "battle": "Battle theme — taiko 138 bpm, low string ostinato, erhu Lamp motif",
        "battle_dark": "Underwater battle — filtered taiko 120 bpm, muffled drone",
        "villain": "Villain theme — gong, low choir pad, slow erhu sighs (never loud)",
        "tension": "Tension — ticking woodblock, pulsing low strings, riser",
        "battle_final": "Final battle — taiko 144 bpm, choir swells growing with the fight, gongs every 16 beats",
        "resolve": "Aftermath — sad erhu Lamp motif, slow guzheng",
        "cliff": "Cliffhanger — music-box Lamp motif over drone, riser, hard cut to silence",
        "endcard": "End card — taiko + erhu Lamp motif", "none": "silence",
        "fight": "Battle theme — taiko 138 bpm, low string ostinato, erhu Lamp motif",
        "boss": "Final battle — taiko 144 bpm, choir swells growing with the fight, gongs every 16 beats",
        "journey": "Journey — guzheng chords, dizi Lamp motif in major, soft pulse drum",
        "lament": "Lament — solo erhu Lamp motif over a slow pad"}
STAGE = None
if (SDIR / "stage_src.py").exists():   # ep6+: rig animation staging
    _sp = importlib.util.spec_from_file_location("stage_src", SDIR / "stage_src.py")
    STAGE = importlib.util.module_from_spec(_sp)
    _sp.loader.exec_module(STAGE)


def rig_desc(v, cam, fx):
    """IMAGE + ANIMATION text for a rig-animated shot."""
    S = STAGE
    def pup(k):
        c, pr, _, face = S.PUP[k]
        return f"puppet `{k}` = [{CAST[c]['full']}], {pr}" + (" (+ replacement eyes half/closed, mouths mid/open)" if face else "")
    if v in S.STAGE:
        st = S.STAGE[v]
        img = f"background `{st['bg']}`: {S.BG[st['bg']][0]}"
        if st["actors"]:
            img += " · " + " · ".join(pup(a["p"]) + f" at x={a['x']:.2f}" + (" (mirrored)" if a["flip"] else "") for a in st["actors"])
        anim = (f"cut-out rig, {CAMW.get(cam, cam or 'auto framing on the speaker')}, light `{st['light']}`: breathing, blinks, "
                "lip flap from the voice on twos, head turns/nods, hair and cloth secondary motion")
    elif v in S.MOVE and S.MOVE[v]["kind"] in ("pose", "dash", "clash", "hit"):
        mv = S.MOVE[v]
        img = f"background `{mv['bg']}`: {S.BG[mv['bg']][0]} · " + " · ".join(pup(mv[n]["p"]) for n in ("a", "b", "c") if mv.get(n))
        anim = {"pose": "held key pose with drift", "dash": "key pose travelling with smear, afterimages and speed lines",
                "clash": "two key poses meet: impact frame, sparks, shake, recoil",
                "hit": "strike pose + victim knocked back with spin, impact frame, sparks"}[mv["kind"]]
    elif v in getattr(S, "LEDGER", {}):
        img, anim = "designed frame: the Moon Account ledger page (typeset, gold paper, red ink)", "slow push / reveal, lamp flicker"
    else:
        k = v if v in S.INS else (S.MOVE.get(v, {}).get("img") or S.MOVE.get(v, {}).get("bg") or v)
        src = S.INS.get(k) or S.BG.get(k)
        img = src[0] if src else f"designed frame `{v}`"
        anim = "insert, slow push-in" + (" (paper duck cut-out, scale-in + wobble + glow)" if "duck" in v or v == "f2_frog" else "")
    return img, anim + (f"; FX: {', '.join(fx)}" if fx else "")
CAMW = {"push": "slow push-in", "pull": "slow pull-out", "panl": "pan left", "panr": "pan right",
        "tiltup": "tilt up", "tiltdown": "tilt down", "drift": "gentle drift", "shake": "impact camera shake",
        "title": "slow scale", None: "slow drift"}


def tc(x):
    return f"{int(x // 60)}:{int(x % 60):02d}"


def expand(p):
    return re.sub(r"\{(\w+)\}", lambda m: f"[{CAST[m.group(1)]['full']}]", p)


def script_md():
    out = [f"# {SCRIPT['full_title']} — production script", "",
           f"Runtime {tc(TL['total'])} · {SCRIPT['word_count']} spoken words · 1920x1080 · 24 fps", "",
           "Format per scene: timecode · visuals · music/SFX · lines with emotion tags · image prompt and animation "
           "prompt per shot (character descriptions are written out in full every time).", ""]
    if STAGE is not None:
        out[2] = out[2].replace("Format", "Animation: 2D cut-out rig (src/rig), no AI video. Format")
    for sc in TL["scenes"]:
        lines = [l for l in TL["lines"] if l["scene"] == sc["scene"]]
        out += [f"## [{tc(sc['start'])}–{tc(sc['end'])}] {sc['scene'].upper()} — {sc['title']}", "",
                f"**Music:** {MOOD.get(sc['music'], sc['music'])} · **Ambience:** {sc['ambience']}", ""]
        seen = []
        for l in lines:
            if l["v"] not in seen:
                seen.append(l["v"])
        out.append("**Shots**")
        for v in seen:
            vw = VIEWS.get(v, {})
            src = vw.get("src", v)
            ls = [l for l in lines if l["v"] == v]
            cam = next((l.get("cam") for l in ls if l.get("cam")), None)
            fx = sorted({f for l in ls for f in l.get("fx", [])})
            if "prog" in vw:
                img = f"(designed frame: {vw['prog']})"
            elif STAGE is not None:
                img, anim = rig_desc(v, cam, fx)
                out += [f"- `{v}` @ {tc(ls[0]['start'])}", f"  - IMAGE: {img}", f"  - ANIMATION: {anim}"]
                continue
            else:
                img = expand(SHOTS[src]["prompt"])
                if src != v:
                    img += f" — framing: crop of `{src}` at center ({vw['cx']:.2f}, {vw['cy']:.2f}), zoom {vw['z']}" + \
                           (", mirrored" if vw.get("flip") else "") + (f", grade {vw['grade']}" if vw.get("grade") else "")
            anim = f"{CAMW.get(cam, cam)} with 2.5D depth parallax" + (f"; FX: {', '.join(fx)}" if fx else "")
            out += [f"- `{v}` @ {tc(ls[0]['start'])}", f"  - IMAGE: {img}", f"  - ANIMATION: {anim}"]
        out += ["", "**Lines**"]
        for l in lines:
            sfx = f" · SFX: {', '.join(l['sfx'])}" if l["sfx"] else ""
            if l["speaker"] == "none":
                out.append(f"- `{tc(l['start'])}` _[beat {l['dur']:.1f}s — {l['v']}]_{sfx}")
                continue
            extra = ""
            if l.get("win"):
                extra = f" · SYSTEM WINDOW: {l['win']['title']} | " + " / ".join(l["win"]["rows"])
            if l.get("lamp"):
                extra += f" · LIFE LAMP: {l['lamp']['who']} — OIL: {l['lamp']['oil']}"
            out.append(f"- `{tc(l['start'])}` **{l['speaker']}** *({l['emotion']})*: {l['text']}{sfx}{extra}")
        out.append("")
    (SDIR / f"episode{EP}_script.md").write_text("\n".join(out))


CHAPTERS = [("s01", "The Moon Altar"), ("s03", "Fifteen years back — The Lamp"), ("s04", "Forty-one days"),
            ("s05", "The Iron Crane at the gate"), ("s06", "Fight: Iron Crane Descends"),
            ("s07", "Bandages & names"), ("s08", "The key & the main quest"), ("s09", "Thunder duck"),
            ("s10", "The Night Courier"), ("s11", "Fight: the Moonwell"), ("s12", "The Patriarch reads ahead"),
            ("s13", "Every lamp reads zero"), ("s14", "The Drowning Night"), ("s15", "Fight: the Ferryman"),
            ("s16", "What it cost"), ("s17", "The 412th lamp")]


def youtube_md():
    st = {s["scene"]: s["start"] for s in TL["scenes"]}
    chapters = CHAPTERS
    pkg = None
    if EP > 1:
        sp = importlib.util.spec_from_file_location("package", SDIR / "package.py")
        pkg = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(pkg)
        chapters = pkg.CHAPTERS
    ch = "\n".join(f"{tc(0 if i == 0 else st[s])} {name}" for i, (s, name) in enumerate(chapters))
    if pkg:
        (OUT / "youtube.md").write_text(pkg.text(ch, int(TL["total"] - TL["scenes"][-1]["start"])))
        return
    text = f"""# YouTube package — Episode 1

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. He Came Back From Death. She Has 41 Days. | Lamp Keeper Returns Ep1  (67)
2. The Lamp Keeper Returns — Episode 1: Forty-One Days  (51)
3. Servant Goes Back 15 Years to Save His Master | Lamp Keeper Returns  (67)
4. His System Burns His Memories of the Future | Lamp Keeper Returns Ep1  (69)
5. Cracked-Dantian Servant Humiliates the Iron Crane Heir | Ep 1  (61)

**Pick → `He Came Back From Death. She Has 41 Days. | Lamp Keeper Returns Ep1`** — stakes + countdown + regression in one line, honest to the episode, series name for search.

## Description (paste as is)
He tended 411 soul lamps for fifteen years — and watched every one of them go out.
Bai Ren, a servant with a cracked dantian, burned his own life to kill the man who drowned his sect… and woke up fifteen years in the past, with a cheerful System that runs on his memories of the future.

The woman who raised him has forty-one days left. He knows exactly how she dies.
He knows every enemy's tell, every betrayal, every fight. But every time he changes the future, the Lamp takes its price.

📜 THE LAMP KEEPER RETURNS — an original murim / cultivation regression series.
New episodes weekly. Episode 2: “Nine Days”.

⏱ Chapters
{ch}

🔥 Subscribe and mind the flame, Keeper.
💬 Who do YOU think pays for Ren's flame? Comment your theory — I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #animerecap #system #donghua #TheLampKeeperReturns

Story, characters and world are original. Visuals, voices and music were made with AI tools and procedural audio, then written, edited and directed for this series.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, op mc, revenge story, time travel, second chance, sect, martial arts anime, the lamp keeper returns, lamp keeper, anime story, animated series, original series, fantasy story

## AI-content disclosure (YouTube Studio → Details → “Altered or synthetic content”)
Select **Yes**. The video contains realistic-looking synthetic voices and AI-generated images; YouTube requires disclosure for realistic synthetic media, and an animated fantasy story is low-risk but the voices are synthetic. Disclosure does not hurt reach. Keep the last line of the description as written.
Also: set **Made for kids → No** (fantasy violence), **Category → Film & Animation**, add the end screen elements over the end card (video on the left frame, subscribe on the circle, 0:{int(TL['total'] - TL['scenes'][-1]['start']):02d} long), and upload `episode1_en.srt` as English subtitles if you prefer closed captions over the burned-in ones.
"""
    (OUT / "youtube.md").write_text(text)


if __name__ == "__main__":
    script_md()
    youtube_md()
    print("docs ok")
