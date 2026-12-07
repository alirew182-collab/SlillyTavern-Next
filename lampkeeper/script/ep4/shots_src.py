"""Episode 4 shot list → script/ep4/shots.json (new images) and views.json (script keys → image + framing).
Views may point at Episode 1-3 images (shared build/shots).  Generated locally (Hyper-SD FAST mode).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = set(json.loads((HERE.parent / "shots.json").read_text()))
for e in ("ep2", "ep3"):
    OLD |= set(json.loads((HERE.parent / e / "shots.json").read_text()))
IMGS, VIEWS = {}, {}
_seed = [1500]
N1 = "multiple girls, multiple boys"
NB = N1 + ", thighs, cleavage, bare shoulders, off shoulder, bare legs"
NH = "face, multiple girls, multiple boys"


def img(key, prompt, ref=None, scale=0.35, seed=None, neg=N1):
    _seed[0] += 1
    IMGS[key] = {"prompt": prompt, "seed": seed or _seed[0] * 7, "ref": ref, "scale": scale if ref else 0, "neg": neg}
    VIEWS.setdefault(key, {"src": key, "cx": 0.5, "cy": 0.5, "z": 1.0})


def view(key, src, cx=0.5, cy=0.5, z=1.0, flip=False, grade=None):
    VIEWS[key] = {"src": src, "cx": cx, "cy": cy, "z": z, "flip": flip, "grade": grade}


def prog(key, kind, **kw):
    VIEWS[key] = {"prog": kind, **kw}


# ═════════════ characters ═════════════
# S03 tomorrow
img("mn_lan", "{lan}, standing in a sunny courtyard, arms crossed, teasing smile, day, cowboy shot", ref="lan", neg=NB)
img("mn_ren", "{ren}, carrying two wooden buckets on a shoulder pole, sunny courtyard, day, upper body", ref="ren")
img("mn_buckets", "solo, {ren}, carrying a yoke with two wooden water buckets, walking up stone stairs, mountain sect, "
    "day, full body, from side", ref="ren", seed=1813, neg=N1 + ", 2boys, twins")
img("mn_jun", "{jun}, panicking, running toward viewer, waving arms, kitchen yard, day", ref="jun")
img("mn_ren_well", "{ren}, pulling a rope bucket up from a stone well, thoughtful, day, upper body", ref="ren")
img("mn_tao", "{tao}, smiling warmly, reaching out a gloved hand, sunny courtyard, day, upper body", ref="tao")
# S04 wordless
img("xb_sweep", "{kid}, sweeping a sunny stone courtyard with a big broom, petals, day, full body", ref="kid")
img("xb_fall", "{kid}, fallen on his bottom in a courtyard, holding a broom, pouting, petals, day", ref="kid")
img("xb_up", "{kid}, standing up, determined, holding a broom like a sword, petals, day", ref="kid")
img("xb_ren", "{ren}, standing under a tree, watching, teary eyes, soft smile, petals, day, upper body", ref="ren")
# S05 the Censor's nephew
img("gs_arrive", "{gushan}, standing at a mountain sect gate, holding a long calligraphy brush, day, "
    "cowboy shot", ref="gushan")
img("gs_brush", "{gushan}, close-up, twirling a calligraphy brush, smug sneer, day", ref="gushan")
img("gs_ren", "{ren}, two wooden buckets on a shoulder pole, calm cold stare, sect courtyard, day, cowboy shot",
    ref="ren")
img("gs_strike", "{gushan}, slashing a giant calligraphy brush, arcs of black ink flying, dynamic, day", ref="gushan")
img("gs_buckets", "{ren}, spinning with two water buckets on a shoulder pole, dodging, dynamic, motion blur, day",
    ref="ren")
img("gs_inked", "{gushan}, face splattered with black ink, ink dripping, shocked, humiliated, open mouth", ref="gushan", seed=1777,
    neg=N1 + ", smile, smug")
img("gs_crowd", "6+boys, young disciples in grey robes looking down at their feet, outdoors, stone courtyard, blue sky, day", seed=1779, neg="woman, indoors")
img("gs_crowd_laugh", "6+boys, young disciples in grey robes laughing, pointing, sect courtyard, day", neg="woman")
# S06 three lies
img("tl_ren", "{ren}, leaning in, whispering, dinner table, lantern light, evening, upper body", ref="ren")
img("tl_tao", "{tao}, at a dinner table, listening, gentle smile, lantern light, evening, upper body", ref="tao")
img("tl_lan", "{lan}, at a dinner table, holding chopsticks, scolding, lantern light, evening, upper body", ref="lan",
    neg=NB)
img("tl_jun", "{jun}, whispering, hand beside mouth, conspiratorial, dinner table, lantern light, upper body",
    ref="jun")
img("tl_jun_tao", "2boys, brown-haired boy in green whispering to a smiling long-haired man in white and teal, dinner "
    "table, lantern light", neg="girl, woman")
# S07 the kindest man
img("th_tao", "{tao}, kneeling before a black stone bowl of water at night, sad, candlelight, bare hands", ref="tao")
# S08 two doors
img("rn_ren_roof", "{ren}, crouching on a tiled roof in the rain at night, watching, soaked, upper body", ref="ren")
img("rn_jun_tower", "{jun}, sitting in a wooden bell tower at night, hugging knees, holding talismans, shivering, "
    "lantern", ref="jun")
img("rn_ren_jump", "{ren}, leaping across rooftops in heavy rain at night, dynamic, motion blur", ref="ren")
# S09 the bell tower
img("bt_jun", "{jun}, panicking, holding soggy paper talismans, wooden bell tower, black water, night", ref="jun")
img("bt_grab", "{ren}, throwing his arm upward, dynamic, wooden tower stairs, black water, night, motion blur",
    ref="ren")
img("bt_jun_up", "{jun}, clinging to a wooden ladder high in a bell tower, grinning, night", ref="jun")
img("bt_ren", "{ren}, standing on wooden tower stairs, soaked, determined, black water below, night", ref="ren")
img("bt_climb", "{ren}, climbing the outside wall of a wooden tower in heavy rain at night", ref="ren")
img("bt_jun_head", "{jun}, headbutting a giant bronze bell, eyes shut, comedic, shockwave, night", ref="jun")
img("bt_jun_sit", "{jun}, sitting on top of a huge bronze temple bell, arms crossed, proud grin, full body, night",
    ref="jun", seed=1783)
# S10 courier
img("yr_yinyu", "{yinyu}, sitting on a tiled roof in the rain at night, swinging legs, violet glow", ref="yinyu")
# S11 jade rain
img("jr_tao", "{tao}, standing in heavy rain at night, holding a small clay oil lamp, sad gentle eyes, soaked",
    ref="tao")
img("jr_ren", "{ren}, standing in heavy rain at night, soaked, determined, sad eyes, upper body", ref="ren")
img("jr_palm", "{tao}, thrusting open palm forward, frozen raindrops glowing jade green, rain yard, night", ref="tao", seed=1785,
    neg=N1 + ", weapon, holding, staff, crystal, lantern")
img("jr_hit", "{ren}, hit by green jade needles, wincing, blood, rain, night, dynamic", ref="ren")
img("jr_kindle_fail", "{ren}, raising a palm, a tiny flame fizzling out in heavy rain, steam, night", ref="ren")
img("jr_ren_down", "solo, {ren}, lying on his back in mud in the rain, wounded, night, from above, full body",
    ref="ren", seed=1787, neg=N1 + ", 2boys, twins")
img("jr_ren_rise", "{ren}, rising to his feet in the rain, glowing amber eyes, night, upper body", ref="ren")
img("jr_shade", "{ren}, standing inside a translucent glowing orange hemisphere of flame, shield, rain bouncing off, night",
    ref="ren", scale=0.25, seed=1815)
img("jr_palm3", "{tao}, crying, thrusting both palms, wall of glowing jade green needles, rain, night, dynamic",
    ref="tao")
img("jr_tao_kneel", "{tao}, kneeling in mud in the rain, bare hands held out palms up, crying, night", ref="tao")
# S12
img("af_tao_smile", "{tao}, soaked, tired sad smile, rain, night, close-up", ref="tao")
img("af_lantern", "{lan}, white sleeping robe, holding a paper lantern and a sword, rain, night, stern", ref="lan",
    neg=NB)
# S13 morning tea
img("mt_pour", "{tao}, holding a clay teapot, pouring tea into a cup, black gloves, morning sunlight, gentle smile",
    ref="tao", seed=1791, neg=N1 + ", sword, weapon")
img("mt_ren_watch", "solo, {ren}, sitting at a breakfast table, holding a tea cup, watching, morning sunlight, upper body",
    ref="ren", seed=1793)
img("mt_lan", "{lan}, at a breakfast table, amused smile, morning sunlight, upper body", ref="lan", neg=NB)
img("mt_jun", "{jun}, proud, exhausted, dark circles under eyes, breakfast table, morning, upper body", ref="jun")
img("mt_lan_sip", "{lan}, sipping tea, eyes closed, smiling, morning sunlight, close-up", ref="lan", neg=NB)
# S14 cliff
img("cl_tao", "{tao}, bare hands in a bronze basin, desperate, candlelight, night, upper body", ref="tao")
img("cl_mother", "1woman, solo, old woman, grey hair bun, plain robe, asleep in a bubble of air at the bottom of a dark "
    "sea, holding a small glowing lamp", neg="young, girl, child, man")

# ═════════════ no humans / hands ═════════════
img("mn_horse", "no humans, animal focus, a white horse, horse head, eating radishes from a basket, rustic kitchen, day", seed=1795,
    neg="cabbage, human")
img("xb_flash", "no humans, a small straw broom floating on dark black water, unlit candles, night, still water", seed=1797,
    neg="human")
img("gs_ink", "no humans, blades of black ink flying through the air, splatter, motion blur, day", neg="")
img("gs_splash", "no humans, burst of black ink exploding, splatter, day, dynamic", neg="")
img("tl_label", "close-up, hand writing on a small paper tag with an ink brush, clay oil lamp, candlelight", neg=NH)
img("tl_sleeve", "close-up, hand holding a tiny glowing oil lamp half hidden inside a wide grey robe sleeve, night", seed=1799,
    neg=NH + ", bowl, water")
img("tl_dinner", "dinner at a long wooden table in a simple dining hall, disciples eating, lanterns, evening, wide shot",
    neg="")
img("tl_pour", "close-up, black gloved hand pouring tea from a clay teapot, dinner table, lantern light", neg=NH)
img("tl_barrel", "no humans, raindrops hitting a wooden water barrel, ripples, evening", neg="")
img("th_room", "no humans, small bedroom at night, rain on a paper window, candle, medicine stove", neg="")
img("th_gloves", "close-up, hands pulling off black leather gloves, candlelight, night", neg=NH)
img("th_brand", "close-up, two open palms facing up, black circle scar burned into the center of each palm, candlelight",
    seed=1801, neg=NH + ", ring, jewelry")
img("rn_tower", "no humans, old wooden bell tower at night in rain, single lantern light in window", neg="")
img("rn_cellar", "no humans, wooden cellar hatch opening in a rainy courtyard at night, dim light", neg="")
img("bt_stairs", "no humans, dark flood water rushing up narrow wooden stairs, splashing waves, night, rain", seed=1803,
    neg="cloud, smoke, human")
img("bt_ink", "no humans, soggy paper talismans in black water, grey ink clouds spreading, night", neg="")
img("bt_bell", "no humans, huge bronze bell in an old wooden bell tower, night, rain", neg="")
img("bt_burst", "no humans, sound shockwave rings blasting black water apart in a bell tower, night", neg="")
img("bt_drop", "no humans, giant bronze bell falling, snapped rope, night, dynamic", neg="")
img("bt_bell_down", "no humans, large bronze bell upside down on a wet wooden floor, black water seeping, night",
    neg="")
img("yr_green", "no humans, outdoors, rooftops, glowing green raindrops falling from a dark sky, night", seed=1805,
    neg="indoors, room, human")
img("jr_yard", "no humans, kitchen courtyard at night, heavy rain, rain barrels, vegetable beds, one lantern", neg="")
img("jr_stop", "no humans, outdoors, rain stopped in midair, tiny glowing green raindrops, frozen time, stone courtyard, lantern, "
    "night, wide shot", seed=1817, neg="indoors, room, beam, pillar, human, blob, slime")
img("jr_needles", "no humans, storm of glowing jade green needles flying, night rain, motion blur", neg="")
img("jr_glove_burn", "close-up, black leather gloves burning away into embers, fingers pinching a wrist, rain",
    neg=NH)
img("af_label", "still life, close-up, small clay oil lamp with a paper label tag, brush calligraphy, wet, rain, night", seed=1809,
    neg=NH)
img("af_tao_hands", "close-up, two human hands hiding behind a teal robe sleeve, black scar on palm, rain, night", seed=1811,
    neg=NH)
img("mt_table", "no humans, morning breakfast table, teapot and cups, sunlight through a window", neg="")

# ═════════════ views ═════════════
# S01 hook
view("hk_rain", "jr_stop", 0.5, 0.5, 1.1)
view("hk_tao", "jr_tao", 0.5, 0.4, 1.3)
view("hk_ren", "jr_ren", 0.5, 0.4, 1.2)
view("hk_needles", "jr_needles", 0.5, 0.5, 1.1)
# S03
view("mn_gate", "f_gate", 0.5, 0.5, 1.05, grade="dawn")
view("mn_lanlamp", "c_newlamp", 0.5, 0.5, 1.1, grade="dawn")
view("mn_lan_smirk", "mn_lan", 0.5, 0.35, 1.5)
view("mn_glove_flash", "k_glove", 0.5, 0.5, 1.1, grade="sepia")
view("mn_tao_close", "mn_tao", 0.5, 0.35, 1.5)
view("mn_window", "c_flame", 0.5, 0.5, 1.1)
# S04
view("xb_bow", "wl_kid_bow", 0.5, 0.45, 1.05)
# S05
view("gs_gate", "f_gate", 0.5, 0.5, 1.1)
view("gs_close", "gs_arrive", 0.5, 0.3, 1.5)
view("gs_lan", "f_lan", 0.5, 0.4, 1.15)
view("gs_wickstep", "x_wickstep", 0.5, 0.5, 1.05)
view("gs_snuff", "x_snuff", 0.5, 0.5, 1.15)
view("gs_kids", "gl_kids", 0.5, 0.5, 1.05)
view("gs_lan_proud", "wl_lan_laugh", 0.5, 0.4, 1.2)
# S06
view("tl_desk", "d1_list", 0.5, 0.5, 1.05)
view("tl_lamp", "c_newlamp", 0.5, 0.5, 1.2)
view("tl_tao_close", "tl_tao", 0.5, 0.35, 1.5)
view("tl_tao_smile", "tl_tao", 0.5, 0.4, 1.3)
view("tl_ren_window", "t_ren_window", 0.5, 0.5, 1.05, grade="cold")
# S07
view("th_bowl", "vy_bowl", 0.5, 0.5, 1.05)
view("th_yanshu", "v_yanshu", 0.5, 0.5, 1.05)
view("th_yanshu_close", "v_yanshu", 0.5, 0.33, 1.7)
view("th_moon", "v_moon_eye", 0.5, 0.5, 1.05)
view("th_tao_close", "th_tao", 0.5, 0.35, 1.5)
view("th_gloves_on", "th_gloves", 0.5, 0.5, 1.1, flip=True)
view("th_corridor", "k_tao", 0.5, 0.5, 1.05, grade="dark")
# S08
view("rn_water", "d_flood", 0.5, 0.5, 1.1)
view("rn_ren_close", "rn_ren_roof", 0.5, 0.35, 1.5)
# S09
view("bt_eel", "fi_eel", 0.5, 0.45, 1.1)
view("bt_undertow", "e_undertow", 0.5, 0.5, 1.05)
view("bt_wickstep", "x_wickstep", 0.5, 0.5, 1.05, grade="dark")
view("bt_coils", "fi_coils", 0.5, 0.5, 1.05)
view("bt_ring", "bt_bell", 0.5, 0.45, 1.25, grade="fire")
view("bt_snuff", "x_snuff", 0.5, 0.5, 1.15, grade="cold")
# S10
view("yr_roof", "yr_yinyu", 0.5, 0.5, 1.0, grade="violet")
view("yr_ren", "rn_ren_roof", 0.5, 0.4, 1.25)
view("yr_yinyu_close", "y_yinyu_close", 0.5, 0.45, 1.05, grade="cold")
# S11
view("jr_tao_lamp", "jr_tao", 0.5, 0.55, 1.4)
view("jr_tao_close", "jr_tao", 0.5, 0.35, 1.6)
view("jr_wickstep", "x_wickstep", 0.5, 0.5, 1.05, grade="cold")
view("jr_palm2", "jr_palm", 0.5, 0.5, 1.1, flip=True)
view("jr_count", "jr_ren_down", 0.5, 0.4, 1.6)
view("jr_window", "c_flame", 0.5, 0.5, 1.1)
view("jr_flash", "l_flash_ditch", 0.5, 0.5, 1.05, grade="sepia")
view("jr_ren_walk", "jr_shade", 0.5, 0.45, 1.3)
view("jr_storm", "jr_needles", 0.5, 0.5, 1.3, flip=True)
view("jr_wickstep2", "x_wickstep", 0.5, 0.5, 1.1, flip=True, grade="cold")
view("jr_snuff", "x_snuff", 0.5, 0.5, 1.3, grade="cold")
view("jr_brand", "th_brand", 0.5, 0.5, 1.15, grade="cold")
view("jr_fall", "jr_yard", 0.5, 0.5, 1.15, grade="cold")
# S12
view("af_tao_kneel", "jr_tao_kneel", 0.5, 0.45, 1.15)
view("af_ren", "jr_ren", 0.5, 0.45, 1.05)
view("af_tao_close", "af_tao_smile", 0.5, 0.45, 1.15)
view("af_memory", "in_lan_drink", 0.5, 0.45, 1.1, grade="sepia")
view("af_lan", "af_lantern", 0.5, 0.4, 1.25)
view("af_lan_turn", "af_lantern", 0.5, 0.5, 1.05, flip=True)
view("af_tao_look", "af_tao_smile", 0.5, 0.4, 1.35)
view("af_ren_close", "jr_ren", 0.5, 0.35, 1.5)
view("af_yard_empty", "jr_yard", 0.5, 0.5, 1.05, grade="dark")
# S13
view("mt_hands", "tl_pour", 0.5, 0.5, 1.15, grade="dawn")
view("mt_tao_smile", "mt_pour", 0.5, 0.35, 1.5)
# S14
view("cl_basin", "bg_basin", 0.5, 0.5, 1.05)
view("cl_black", "bg_basin_black", 0.5, 0.5, 1.05)
view("cl_yanshu", "v_yanshu", 0.5, 0.45, 1.1, grade="cold")
view("cl_mother_close", "cl_mother", 0.5, 0.45, 1.5)
view("cl_tao_close", "cl_tao", 0.5, 0.35, 1.5)
view("cl_yanshu_close", "v_yanshu", 0.5, 0.33, 1.8, grade="cold")
view("cl_flame", "c_flame", 0.5, 0.5, 1.2)

prog("title", "title")
prog("black", "black")
prog("endcard", "endcard")


def _tokens():
    try:
        from transformers import CLIPTokenizer
        t = CLIPTokenizer.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0", subfolder="tokenizer",
                                          local_files_only=True)
    except Exception:
        return []
    cast = json.loads((HERE.parent / "cast.json").read_text())
    pre = "masterpiece, high score, great score, absurdres, anime screencap, wuxia, "
    out = []
    for k, v in IMGS.items():
        p = pre + re.sub(r"\{(\w+)\}", lambda m: cast[m.group(1)]["tag"], v["prompt"])
        n = len(t(p)["input_ids"])
        if n > 77:
            out.append((k, n))
    return out


if __name__ == "__main__":
    (HERE / "shots.json").write_text(json.dumps(IMGS, indent=1))
    (HERE / "views.json").write_text(json.dumps(VIEWS, indent=1))
    d = json.loads((HERE / "script.json").read_text())
    used = {l["v"] for l in d["lines"]}
    missing = sorted(used - set(VIEWS))
    bad_src = sorted({v["src"] for v in VIEWS.values() if "src" in v} - set(IMGS) - OLD)
    clash = sorted(set(IMGS) & OLD)
    unused = sorted(set(IMGS) - {v.get("src") for v in VIEWS.values()})
    print("new images:", len(IMGS), "views:", len(VIEWS), "missing:", missing, "bad src:", bad_src,
          "clash:", clash, "unused:", unused, "over77:", _tokens())
