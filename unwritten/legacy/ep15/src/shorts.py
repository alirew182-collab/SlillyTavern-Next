#!/usr/bin/env python3
"""Vertical 9:16 shorts for OLD episodes, re-made in the episode-13 anime style.

Moments come from each episode's curated output/trailer_moments.json. Lines are re-voiced with the
ep13 Kokoro cast, staged with each line's original location + character visual, and rendered by the
ep13 anime renderer through trailer.py (beat-synced cuts, karaoke captions, music, hits).

    python src/shorts.py plan 7        # what anime characters / AI backgrounds the short needs
    python src/shorts.py bgs 7         # paint the missing AI backgrounds
    python src/shorts.py build 7       # -> legacy/ep07/output/short_anime.mp4
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import renderer as R  # noqa: E402
import trailer as T  # noqa: E402
import voices as V  # noqa: E402
from common import BUILD, CACHE, write_wav  # noqa: E402

LEGACY = Path(__file__).resolve().parents[2]
AI_CHARS = CACHE / "rig_ai"

# AI background prompts for every (kind, variant) the renderer knows; ep13 already painted some of them
BG_PROMPTS = {
    "room_servant": "small servant bedroom in a manor, narrow bed, wooden wardrobe, candle, small window, night, cozy",
    "room_kitchen": "old kitchen, stone fireplace, copper pots, wooden table, bread, warm lamplight",
    "room_office": "head maid office, desk with ledgers, keys on hooks, shelves, oil lamp, warm light",
    "room_tavern": "medieval tavern interior, wooden tables, mugs, fireplace, warm light, lively",
    "room_infirmary": "medieval infirmary, white beds in a row, curtains, herbs, soft daylight",
    "room_north": "cold tower room, stone walls, frost on the window, fur blankets, candle, blue night",
    "room_cellar": "dark cellar door, stone steps going down, iron door, torch light",
    "corridor_day": "long manor corridor, red carpet, tall windows, portraits, daylight",
    "corridor_night": "long manor corridor at night, moonlight through tall windows, candles, shadows",
    "corridor_fire": "manor corridor on fire, flames, smoke, orange glow, dramatic",
    "corridor_dungeon": "stone dungeon corridor, iron bars, torches, chains, dark",
    "hall_day": "grand dining hall, long table, chandeliers, tall windows, daylight",
    "hall_night": "grand hall at night, chandeliers, marble floor, moonlight, candles",
    "hall_fire": "grand hall on fire, burning curtains, embers, red glow, dramatic",
    "hall_academy": "magic academy great hall, banners, stained glass, students benches, daylight",
    "hall_cathedral": "gothic cathedral interior, stained glass windows, candles, light rays",
    "hall_casino": "fantasy casino hall, card tables, gold chandeliers, red velvet, warm light",
    "garden_day": "manor garden, hedges, roses, fountain, blue sky, sunny",
    "garden_night": "manor garden at night, hedges, fountain, lanterns, moon, stars",
    "garden_dawn": "manor garden at dawn, mist, pink sky, sunrise",
    "garden_forest": "deep fantasy forest, tall trees, light rays, path, ferns",
    "garden_yard": "training yard, dirt ground, wooden fence, weapon racks, stone castle walls, blue sky",
    "garden_festival": "town festival at night, lanterns, stalls, string lights, crowd silhouettes far away",
    "garden_snow": "snowy northern army camp, tents, banners, snowfall, grey sky, campfires",
    "garden_town": "medieval lower town street, timber houses, market stalls, daylight",
    "garden_town_night": "medieval lower town street at night, lanterns, wet cobblestones",
    "garden_town_snow": "medieval town street in snow, lanterns, snowfall, evening",
    "garden_lark": "small fishing village by a lake, wooden boats, reeds, sunset",
    "garden_lark_bridge": "old stone bridge over a river, lanterns, sunset, reeds",
    "manor_ext_gate_day": "grand manor iron gate, gravel road, trees, blue sky",
    "manor_ext_gate_night": "grand manor iron gate at night, lanterns, moon, fog",
    "manor_ext_night": "huge manor house at night, lit windows, moon, stars, gardens",
    "manor_ext_fire": "manor burning at night, flames from windows, smoke, red sky",
    "manor_ext_academy": "magic academy castle, towers, blue sky, banners",
    "library_night": "huge library at night, tall bookshelves, ladders, candles, moonlight",
    "library_archive": "endless archive, bookshelves to the ceiling, floating papers, teal light",
    "library_archive_red": "endless archive, bookshelves, red light, crimson glow, ominous",
    "library_archive_gold": "endless archive, bookshelves, golden light, floating pages, holy glow",
    "library_restricted": "dark library, iron gate, chained books, stone stairs going down, candles",
    "library_study": "study room, blackboard with chalk, wooden desk, books, coffee cups, window, morning sunlight",
    "tower_day": "top of a stone tower, battlements, wide sky, clouds, wind",
    "tower_night": "top of a stone tower at night, battlements, stars, moon",
    "belltower_day": "inside a bell tower, huge bronze bell, wooden beams, light through arches",
    "belltower_sunset": "bell tower at sunset, huge bronze bell, orange sky through arches",
    "carriage_day": "inside a luxury carriage, velvet seats, window with countryside, daylight",
    "modern_": "small modern bedroom at night, desk, laptop glow, posters, messy bed",
}


def effective_visual(lines, i):
    """Line visual with its location made explicit (old scripts inherit the scene's last location)."""
    vis = lines[i]["visual"]
    head = vis.split("|")[0].strip().split()[0] if vis.strip() else ""
    if head in R.BG_MAP or head in R.INSERT_MAP or ":" not in head:
        return vis
    for j in range(i - 1, -1, -1):
        if lines[j]["scene"] != lines[i]["scene"]:
            break
        h = lines[j]["visual"].split("|")[0].strip().split()[0] if lines[j]["visual"].strip() else ""
        if h in R.BG_MAP:
            return f"{h} | {vis}"
    return vis


def load(ep):
    src = LEGACY / f"ep{ep:02d}"
    script = json.loads((src / "script" / "script.json").read_text())
    lines = script["lines"]
    idx = {l["id"]: i for i, l in enumerate(lines)}
    moments = json.loads((src / "output" / "trailer_moments.json").read_text())
    picked = []
    for m in moments:
        i = idx[m["id"]]
        ln = dict(lines[i])
        ln["visual"] = effective_visual(lines, i)
        picked.append(ln)
    return src, script, picked


def needs(picked):
    chars, bgs = set(), set()
    for ln in picked:
        v = R.parse_visual(ln["visual"])
        for name, words in v["chars"]:
            chars.add(name)
        if v["bg"]:
            bgs.add("_".join(v["bg"]))
    missing_c = sorted(c for c in chars if not (AI_CHARS / f"{c}_torso.png").exists())
    missing_b = sorted(b for b in bgs if not (CACHE / "bg_ai" / f"{b}.png").exists())
    return sorted(chars), sorted(bgs), missing_c, missing_b


def voice(ep, picked):
    d = BUILD / "shorts" / f"ep{ep:02d}"
    (d / "vox").mkdir(parents=True, exist_ok=True)
    for ln in picked:
        out = d / "vox" / f"{ln['id']}.wav"
        if not out.exists():
            raw, _ = V.synth_raw(f"ep{ep:02d}_{ln['id']}", ln["speaker"], ln["text"], ln.get("emotion", "neutral"))
            write_wav(out, V.process(raw, ln["speaker"]))
    return d


def spec_for(ep, script, picked):
    title = script.get("title", "").upper()
    items = []
    for k, ln in enumerate(picked):
        opts = {}
        if k == 0 or k % 3 == 2 or "!" in ln["text"]:
            opts["hit"] = True
        if k == len(picked) - 2:
            opts["riser"] = True
        items.append(("clip", ln["text"], opts))
    items.append(("tail", 2.2, {"text": ["FULL EPISODE", "ON THE CHANNEL"]}))
    words = title.split()
    # headline: two short rows
    half = (len(words) + 1) // 2
    head = [f"UNWRITTEN · EPISODE {ep}", " ".join(words)] if len(title) <= 18 else [" ".join(words[:half]), " ".join(words[half:])]
    return {"headline": head, "items": items}


def build(ep):
    src, script, picked = load(ep)
    _, _, mc, mb = needs(picked)
    if mc or mb:
        print(f"warning: no anime art for {mc}, no AI background for {mb} (flat fallback)", flush=True)
    d = voice(ep, picked)
    T.AUDIO = d
    T.TR = d / "tr"
    T.TR.mkdir(parents=True, exist_ok=True)
    T.OUT = src / "output"
    by_text = {ln["text"]: ln for ln in picked}
    T.lines_by_text = lambda: (by_text, None)
    return T.build("short_anime", spec_for(ep, script, picked))


if __name__ == "__main__":
    cmd, eps = sys.argv[1], [int(x) for x in sys.argv[2].split(",")]
    for ep in eps:
        src, script, picked = load(ep)
        if cmd == "plan":
            ch, bg, mc, mb = needs(picked)
            print(f"ep{ep:02d} {script['title']!r}: chars {ch} bgs {bg}\n   missing chars {mc}\n   missing bgs {mb}")
        elif cmd == "bgs":
            import anime
            for i, b in enumerate(needs(picked)[3]):
                anime.make_bg(b, BG_PROMPTS.get(b, b.replace("_", " ")), seed=300 + i)
                print("bg", b, flush=True)
        elif cmd == "build":
            build(ep)
