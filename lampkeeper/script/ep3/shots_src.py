"""Episode 3 shot list → script/ep3/shots.json (new images) and views.json (script keys → image + framing).
Views may point at Episode 1 / 2 images (shared build/shots).  Generated locally (Hyper-SD FAST mode).

img(key, prompt, ref=None, scale=0.35, seed=None, neg=N1)
view(key, src, cx, cy, z, flip=False, grade=None)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = set(json.loads((HERE.parent / "shots.json").read_text())) | set(json.loads((HERE.parent / "ep2" / "shots.json").read_text()))
IMGS, VIEWS = {}, {}
_seed = [1300]
N1 = "multiple girls, multiple boys"
NB = N1 + ", thighs, cleavage, bare shoulders, off shoulder, bare legs"
NH = "face, multiple girls, multiple boys"
PAT = ("1man, solo, old man, long white beard, long white hair, white and silver hanfu robes, silver crane crown, "
       "stern dignified face")


def img(key, prompt, ref=None, scale=0.35, seed=None, neg=N1):
    _seed[0] += 1
    IMGS[key] = {"prompt": prompt, "seed": seed or _seed[0] * 7, "ref": ref, "scale": scale if ref else 0, "neg": neg}
    VIEWS.setdefault(key, {"src": key, "cx": 0.5, "cy": 0.5, "z": 1.0})


def view(key, src, cx=0.5, cy=0.5, z=1.0, flip=False, grade=None):
    VIEWS[key] = {"src": src, "cx": cx, "cy": cy, "z": z, "flip": flip, "grade": grade}


def prog(key, kind, **kw):
    VIEWS[key] = {"prog": kind, **kw}


# ═════════════ character shots ═════════════
# S01 hook / S09 toast — banquet
img("bq_ren_cup", "{ren}, at a low banquet table at night, holding a small porcelain cup, cold calm eyes, red "
    "lanterns, upper body", ref="ren", seed=31301,
    neg=N1 + ", wine glass, stemware, goblet, chair, katana")
img("bq_feng_alarm", "{feng}, at a banquet table, leaning forward, alarmed, reaching out, worried frown, night, "
    "upper body", ref="feng", seed=31302, neg=N1 + ", smile, smirk, grin")
img("bq_drink", "{ren}, head tilted back, drinking from a small white porcelain cup, eyes closed, banquet hall at "
    "night, red lanterns, close-up", ref="ren")
img("fj_ren_seat", "{ren}, sitting cross-legged at a low banquet table, watchful eyes, sword lying beside him, golden "
    "cups, red lanterns, night, upper body", ref="ren")
img("fj_feng_seat", "{feng}, sitting at a low banquet table, holding a wine cup, glancing sideways, tired eyes, red "
    "lanterns, night, upper body", ref="feng")
img("fj_patriarch", PAT + ", seated on a high dais, raising a golden wine cup, banquet hall at night, red lanterns, "
    "white crane banners", neg=N1 + ", young, girl, woman")
img("fj_tao_pour", "{tao}, pouring tea from a teapot into a white cup with black gloved hands, gentle smile, banquet "
    "table, red lanterns, night, upper body", ref="tao")
img("fj_jin_wet", "{jinhao}, soaked, wet hair, wrapped in a grey blanket, sitting at a banquet table, sulking, "
    "glaring, red lanterns, night", ref="jinhao")
img("sh_ren_eyes", "{ren}, close-up, eyes, faint amber light reflected in his pupils, banquet lanterns blurred "
    "behind, night", ref="ren")
img("sh_ren_hands", "{ren}, looking down at his own open trembling hands, horrified, red lanterns, night, upper body",
    ref="ren")
img("ts_ren_stand", "{ren}, standing up from a banquet table, determined, sword on back, guests seated around, red "
    "lanterns, night, cowboy shot", ref="ren")
img("ts_poison", "{ren}, close-up, clutching his chest, dark veins on his neck, sweat, pale, gritted teeth, red "
    "lanterns, night", ref="ren")
img("ts_feng_stand", "{feng}, standing up from a banquet table, defiant, looking up, red lanterns, night, "
    "cowboy shot", ref="feng", seed=31303,
    neg=N1 + ", 2boys, other people, white hair child")
# S03 — inn at Crane Ford
img("in_lan", "{lan}, sitting at a wooden table in an old inn, chin on hand, teasing smile, sword leaning on the "
    "table, afternoon light, upper body", ref="lan", neg=NB)
img("in_ren", "{ren}, sitting at a wooden inn table, looking up worriedly, afternoon light, upper body", ref="ren")
img("in_flash_tao", "{tao}, holding out a small white cloth pouch in a black gloved hand, gentle smile, corridor, "
    "upper body", ref="tao")
img("in_jun", "{jun}, sitting at an inn table, leaning in, horrified, whispering, afternoon light, upper body",
    ref="jun")
img("in_lan_tea", "{lan}, holding a chipped clay tea cup in both hands, amused smile, old inn, afternoon light, "
    "upper body", ref="lan", neg=NB)
img("in_lan_drink", "{lan}, sipping from a small clay tea cup, eyes closed, old inn, afternoon light, close-up",
    ref="lan", neg=NB, seed=31304)
img("in_lan_sleepy", "{lan}, drowsy, half-closed eyes, soft smile, head resting on her hand, inn table, golden "
    "afternoon light, upper body", ref="lan", neg=NB)
img("in_lan_asleep", "{lan}, asleep in a bed under a blanket, peaceful face, crimson hair on the pillow, a sheathed "
    "sword beside the bed, inn room, dusk light", ref="lan", neg=NB)
img("in_jun_stairs", "{jun}, standing at the top of a wooden staircase in an inn, holding up yellow paper talismans "
    "and a broom handle, nervous determined grin, dusk", ref="jun")
# S04 wordless
img("rb_hands", "close-up, hands only, a young man's hands carefully untying a red silk tassel ribbon from a sword "
    "hilt, dusk light, rays", neg=NH)
img("rb_sword", "{ren}, from behind, slinging a sheathed sword with a red tassel onto his back, inn room, dusk "
    "light, rays", ref="ren")
img("rb_bow", "{ren}, bowing deeply toward a bed, fists together, inn room, dusk light, rays, side view", ref="ren")
img("rb_door", "{ren}, from behind, walking out through an open door, sword on back, dusk light, dust", ref="ren")
# S05 — the Iron Crane gate
img("cg_feng", "{feng}, standing on stone stairs at a fortress gate, arms crossed, tired cold eyes, day, "
    "cowboy shot", ref="feng")
img("cg_ren", "{ren}, standing on stone stairs at a fortress gate, a sheathed sword with a red tassel on his back, "
    "calm, day, cowboy shot", ref="ren")
img("cg_guards", "2boys, two burly chinese guards, black robes with gold trim, bald, gold knuckle dusters, charging, "
    "fortress gate, day, dynamic", neg="girl, woman, mecha, robot, helmet, knight, full armor", seed=31305)
img("cg_ren_stance", "{ren}, low stance, holding a sheathed sword like a broom, calm eyes, fortress gate, day, "
    "full body", ref="ren")
img("cg_sweep", "{ren}, swinging a long black scabbard low across the ground, sword in sheath, dust cloud, dynamic, "
    "day", ref="ren", seed=31306, neg=N1 + ", unsheathed, blade, drawn sword, glowing blade")
img("cg_guard_fly", "1boy, solo, burly guard in black and gold armor flying backward through the air, dust, impact, "
    "fortress courtyard, day, dynamic, motion blur", neg="girl, woman")
img("cg_tap", "{ren}, thrusting the end of a black scabbard forward, sword in sheath, calm, dust, day, dynamic",
    ref="ren", seed=31307, neg=N1 + ", unsheathed, blade, drawn sword, glowing blade")
img("cg_jin_pond", "{jinhao}, waist-deep in a koi pond, soaked, lotus leaf on head, shocked, open mouth, "
    "humiliated, day", ref="jinhao", neg=N1 + ", smile, smug")
img("cg_tao", "{tao}, standing beside gift carts at a fortress gate, gentle smile, black leather gloves, day, upper "
    "body", ref="tao")
# S10 — duel in the courtyard
img("fd_feng", "{feng}, drawing a sword in a moonlit stone courtyard, white feather cloak, determined, night, "
    "cowboy shot", ref="feng")
img("fd_wings_close", "{feng}, full body, flying, huge glowing wings of white light spreading from his back, "
    "sword raised, night sky, moon, low angle", ref="feng", seed=31308)
img("fd_ren_up", "{ren}, getting up from a stone floor, wiping blood from his lip, dark veins on his neck, pale, "
    "night, moonlit courtyard", ref="ren")
img("fd_feng_breath", "{feng}, close-up, inhaling sharply, mouth open, cold breath vapor, moonlight, night",
    ref="feng")
img("fd_sword_throat", "{feng}, close-up, the tip of a sword sheath pressed against his throat, frozen, sweat, wide "
    "eyes, moonlight, night", ref="feng")
img("fd_feng_kneel", "{feng}, kneeling on one knee in a moonlit courtyard, panting, wry smile, sword on the ground, "
    "night", ref="feng")
img("fd_feng_up", "{feng}, standing, throwing his white feather cloak over his shoulder, resolute, red lanterns, "
    "night, cowboy shot", ref="feng")
# S11 ride
img("rd_feng", "{feng}, on horseback, riding a white horse, horse head visible, galloping, night, moonlight, "
    "cowboy shot", ref="feng", seed=31309)
img("rd_ren", "{ren}, on horseback, riding a brown horse, horse head visible, galloping, night, moonlight, "
    "cowboy shot", ref="ren", seed=31310)
# S12 — the flooded inn
img("fi_jun_stairs", "{jun}, standing at the top of a wooden staircase at night, holding yellow paper talismans and "
    "a broom handle, bleeding lip, grinning, black water below", ref="jun")
img("fi_jun_throw", "{jun}, throwing a glowing yellow paper talisman, shouting, wooden stairs, night, dynamic, "
    "motion blur", ref="jun")
img("fi_ren_arrive", "{ren}, bursting through an inn door at night, soaked, sword on back, black water around his "
    "ankles, determined", ref="ren")
img("fi_eel", "{eel}, standing in a flooded inn at night, black water swirling around him, glaring, eel tattoo on "
    "throat, moonlight", ref="eel")
img("fi_trim_self", "{ren}, underwater, pressing two fingers to his own chest, amber flame glowing from his chest, "
    "bubbles, dark water", ref="ren")
img("fi_ren_rise", "{ren}, rising out of black water, soaked, faint amber glow around him, calm smirk, night, "
    "flooded inn", ref="ren")
img("fi_kindle", "{ren}, raising one palm in a flooded inn courtyard at night, small lamp flames streaming toward "
    "his hand like ribbons of fire, rain, determined", ref="ren")
img("fi_feng_hit", "{feng}, struck across the shoulder by a whip of black water, laughing, soaked, rain, night, "
    "dynamic", ref="feng")
img("fi_eel_flee", "{eel}, from behind, fleeing into black water and mist, river at night, moonlight", ref="eel")
# S13 — a Crane gives
img("rs_lan_grey", "{lan}, lying in bed, pale grey skin, bluish lips, eyes closed, ill, blanket, candlelight, night",
    ref="lan", neg=NB)
img("rs_trim", "{ren}, kneeling by a bed, two glowing amber fingertips touching a pale wrist, candlelight, night",
    ref="ren")
img("rs_ren", "{ren}, kneeling at a bedside, head bowed, hand on his own chest, sad, soaked, candlelight, night, "
    "upper body", ref="ren")
img("rs_feng", "{feng}, soaked, standing in a candlelit inn room, serious, white feather cloak dripping, night, upper "
    "body", ref="feng")
img("rs_feng_kneel", "{feng}, kneeling beside a bed, holding a woman's pale hand on the blanket, solemn, candlelight, "
    "night", ref="feng", seed=31311, neg=N1 + ", 2boys, other boy, white hair boy in bed")
img("rs_lan_wake", "{lan}, lying on her back in bed, face visible, eyes half open, annoyed glare, looking at "
    "viewer, candlelight, night", ref="lan", neg=NB, seed=31313)
img("rs_lan_smile", "{lan}, lying in bed, tired warm smile, candlelight, night, close-up", ref="lan", neg=NB)
# S14
img("bg_ren_roof", "{ren}, sitting alone on a tiled roof at dawn, holding a folded letter, river mist, "
    "thoughtful, upper body", ref="ren", seed=31312, neg=N1 + ", 2boys, other boy")

# ═════════════ no-human / hands shots ═════════════
img("bq_hall", "no humans, scenery, lavish chinese banquet hall at night, long low tables, red lanterns, golden cups, "
    "white crane banners, candles, wide shot", neg="")
img("in_inn_ext", "no humans, scenery, old wooden inn on a riverbank by a ford, willow trees, mountain road, "
    "afternoon sun, wide shot", neg="")
img("in_flash_pouch", "close-up, hands only, black leather gloved hand holding a small white cloth pouch tied with "
    "string, teal sleeve", neg=NH)
img("in_pinch", "close-up, hands only, fingers dropping a pinch of white powder into a chipped clay tea cup of hot "
    "tea, steam, wooden table, afternoon light", neg=NH)
img("rb_ribbon", "no humans, still life, close-up, red silk tassel ribbon on the hilt of a sheathed sword leaning "
    "against a bed, dusk light, rays, dust", neg="")
img("cg_fortress", "no humans, scenery, grey stone fortress on a cliff, long stone stairs, white crane banners, "
    "mountains, clouds, day, wide shot", neg="")
img("cg_pond", "no humans, ornamental koi pond with a huge splash, lotus leaves, koi fish, fortress garden, day",
    neg="")
img("cg_tao_glove", "close-up, hands only, pulling tight a black leather glove, teal sleeve, day", neg=NH)
img("fj_lamps", "banquet hall at night full of seated guests, a small glowing flame floating above every head, red "
    "lanterns, wide shot, from above", neg="")
img("fj_hands", "close-up, hands only, white gloved servant hands pouring wine from jugs into golden cups on a "
    "banquet table, candlelight", neg=NH)
img("fj_tao_thumb", "extreme close-up, black leather gloved thumb wiping the rim of a white porcelain tea cup, "
    "candlelight, banquet table", neg=NH)
img("fj_tao_cup", "no humans, still life, close-up, untouched white porcelain tea cup on a red tablecloth, a wet ring "
    "beside it, candlelight", neg="")
img("ts_hand", "close-up, hand wearing a black leather glove, black gloves, pouring wine from a jug into a white "
    "porcelain cup, darkness, single candle", neg=NH + ", white glove, bare hands, skin", seed=31314)
img("fd_courtyard", "no humans, scenery, stone fortress courtyard at night, white crane banners, red lanterns, full "
    "moon, wide shot", neg="")
img("fd_slash", "no humans, white steel qi slash carving a deep gash in a stone courtyard floor, sparks, debris, "
    "night, dynamic", neg="")
img("fd_wings_break", "no humans, wings of white wind qi shattering into glowing feathers, night sky, sparks, "
    "dynamic", neg="")
img("rd_horses", "two riders galloping on horses along a dark river road at night, moonlight, motion blur, wide shot, "
    "from behind", neg="")
img("rd_inn_far", "no humans, scenery, old wooden inn by a river at night, flooded with black water, silver foam, "
    "moonlight, wide shot", neg="")
img("fi_duck", "no humans, explosion of golden lightning shaped like a giant duck, sparks, black water splashing, "
    "wooden stairs, night", neg="")
img("fi_feng_blast", "no humans, white wind qi blast exploding through black water inside a wooden inn, debris, "
    "splinters, night, dynamic", neg="")
img("fi_trim_burst", "no humans, burst of amber and blue fire exploding upward through black water, steam, night, "
    "dynamic", neg="")
img("fi_coils", "no humans, three huge coils of black water like eels lashing through a flooded inn, silver foam, "
    "night, dynamic", neg="")
img("fi_whirl", "no humans, giant whirlpool of black water with silver foam in a flooded inn courtyard, rain, "
    "night, dynamic, from above", neg="")
img("rs_room", "no humans, scenery, small inn bedroom at night, single candle, wet floor, bed with red blanket",
    neg="")
img("rs_feng_hand", "close-up, hands only, a hand in a white sleeve gripping a bandaged wrist, stopping it, "
    "candlelight", neg=NH)
img("rs_transfer", "no humans, a ribbon of golden light flowing between two small oil lamp flames, embers, dark "
    "room", neg="")
img("bg_dawn", "no humans, scenery, roof of a riverside inn at dawn, mist on the river, pale golden sky", neg="")
img("bg_basin", "close-up, hands wearing black leather gloves, black gloves, washing in a bronze basin of clear "
    "water, dawn light", neg=NH + ", bare hands, skin, dark skin", seed=31315)
img("bg_basin_black", "close-up, bronze basin full of ink black water, black ink clouds swirling in the water, hands "
    "wearing black leather gloves, dark", neg=NH + ", bare hands, skin, gold water, orange water", seed=31316)

# ═════════════ views ═════════════
# S01
view("hk_hall", "bq_hall", 0.5, 0.5, 1.1)
view("hk_ren_cup", "bq_ren_cup", 0.5, 0.45, 1.1)
view("hk_cup", "l_cup", 0.5, 0.5, 1.15, grade="red")
view("hk_feng", "bq_feng_alarm", 0.5, 0.45, 1.1)
view("hk_drink", "bq_drink", 0.5, 0.45, 1.1)
# S03
view("in_road", "in_inn_ext", 0.35, 0.5, 1.35)
view("in_inn", "in_inn_ext", 0.5, 0.5, 1.05)
view("in_window", "t_ren_window", 0.5, 0.5, 1.05, grade="dawn")
view("in_jun_talisman", "in_jun_stairs", 0.5, 0.45, 1.1)
# S04
view("rb_lan_sleep", "in_lan_asleep", 0.5, 0.45, 1.15, grade="dawn")
# S05
view("cg_stairs", "cg_fortress", 0.5, 0.6, 1.3)
view("cg_feng_lamp", "cg_feng", 0.5, 0.3, 1.5)
view("cg_jin", "gl_jin", 0.5, 0.45, 1.05)
view("cg_jin_close", "gl_jin_close", 0.5, 0.45, 1.05)
view("cg_kid_flash", "wl_kid_bow", 0.5, 0.45, 1.1, grade="sepia")
view("cg_feng_laugh", "f_feng_laugh", 0.5, 0.45, 1.05)
# S06
view("fj_hall", "bq_hall", 0.5, 0.5, 1.0, grade="dawn")
view("fj_jar", "ic_jars", 0.5, 0.5, 1.05)
view("fj_feng_close", "fj_feng_seat", 0.5, 0.35, 1.5)
view("fj_transfer", "fj_feng_seat", 0.5, 0.3, 1.35, grade="fire")
# S07
view("sh_lanlamp", "c_newlamp", 0.5, 0.5, 1.15, grade="cold")
view("sh_ren_face", "c_face", 0.5, 0.45, 1.05)
view("sh_window", "k_flicker", 0.5, 0.5, 1.05)
view("sh_tea_flash", "in_pinch", 0.5, 0.5, 1.1, grade="sepia")
view("sh_lan_flash", "in_lan_drink", 0.5, 0.45, 1.1, grade="sepia")
view("sh_pouch", "in_flash_pouch", 0.5, 0.5, 1.2, grade="cold")
view("sh_ren_broken", "k_ren_realize", 0.5, 0.45, 1.05)
# S08
view("ys_temple", "v_temple", 0.5, 0.5, 1.05)
view("ys_eel", "v_eel_kneel", 0.5, 0.5, 1.05)
view("ys_yanshu", "v_yanshu", 0.5, 0.5, 1.05)
view("ys_yanshu_close", "v_yanshu", 0.5, 0.33, 1.7)
view("ys_bowl", "vy_bowl", 0.5, 0.5, 1.05)
view("ys_moon", "v_moon_eye", 0.5, 0.5, 1.05)
# S09
view("ts_patriarch", "fj_patriarch", 0.5, 0.4, 1.35, grade="cold")
view("ts_dark", "bq_hall", 0.5, 0.5, 1.15, grade="dark")
view("ts_hand", "ts_hand", 0.5, 0.5, 1.1, grade="dark")
view("ts_cup", "l_cup", 0.5, 0.5, 1.4, grade="red")
view("ts_window", "c_flame", 0.5, 0.5, 1.1)
view("ts_ren_cup", "bq_ren_cup", 0.5, 0.38, 1.4)
view("ts_feng", "bq_feng_alarm", 0.5, 0.4, 1.35)
# S10
view("fd_wings_close", "fd_wings_close", 0.33, 0.42, 1.45)
view("ts_poison", "ts_poison", 0.45, 0.3, 1.45)
view("fd_window", "fd_courtyard", 0.5, 0.5, 1.1, grade="cold")
view("fd_feng_wings", "x_feng_wings", 0.5, 0.45, 1.05, grade="dark")
view("fd_wickstep", "x_wickstep", 0.5, 0.5, 1.05, grade="dark")
view("fd_ren_hit", "x_ren_pillar", 0.5, 0.45, 1.05, grade="dark")
view("fd_count", "fd_ren_up", 0.5, 0.32, 1.8)
view("fd_snuff", "x_snuff", 0.5, 0.5, 1.15, grade="cold")
view("fd_ren_strain", "ts_poison", 0.45, 0.3, 1.45, grade="cold")
view("fd_patriarch", "fj_patriarch", 0.5, 0.45, 1.1, grade="cold")
# S11
view("rd_feng_close", "rd_feng", 0.5, 0.35, 1.6)
# S12
view("fi_inn", "rd_inn_far", 0.5, 0.5, 1.15)
view("fi_jun_memory", "d_jun_kids", 0.5, 0.45, 1.1, grade="sepia")
view("fi_jun_grin", "fi_jun_stairs", 0.5, 0.35, 1.6)
view("fi_feng_wings", "x_feng_wings", 0.5, 0.45, 1.1, grade="cold")
view("fi_feng", "rs_feng", 0.5, 0.45, 1.1)
view("fi_undertow", "e_undertow", 0.5, 0.5, 1.05)
view("fi_ren_under", "e_underwater", 0.5, 0.5, 1.05)
view("fi_wickstep", "x_wickstep", 0.5, 0.5, 1.15, grade="cold")
view("fi_snuff", "x_snuff", 0.5, 0.5, 1.3, grade="dark")
view("fi_water_fall", "mb_collapse", 0.5, 0.5, 1.05)
view("fi_wickstep2", "x_wickstep", 0.5, 0.5, 1.05, flip=True, grade="dark")
view("fi_ren_hit", "x_ren_pillar", 0.5, 0.45, 1.15, grade="cold")
view("fi_eel_tattoo", "fi_eel", 0.5, 0.55, 1.6, grade="cold")
view("fi_fire", "e_fire", 0.5, 0.5, 1.05)
# S13
view("rs_lan_grey", "rs_lan_grey", 0.5, 0.45, 1.05, grade="cold")
view("rs_lamp", "c_newlamp", 0.5, 0.5, 1.3, grade="cold")
view("rs_window", "rs_room", 0.5, 0.5, 1.1)
view("rs_ren_reach", "rs_trim", 0.5, 0.5, 1.3)
view("rs_hug", "l_hug", 0.5, 0.45, 1.05, grade="fire")
view("rs_jun", "j_sheepish", 0.5, 0.45, 1.05)
# S14
view("bg_hand_memory", "fj_hands", 0.5, 0.5, 1.1, grade="sepia")
view("bg_hand_black", "k_glove", 0.5, 0.5, 1.15, grade="cold")
view("bg_letter", "cf_open", 0.5, 0.5, 1.15, grade="dawn")
view("bg_ren_eyes", "bg_ren_roof", 0.5, 0.33, 1.8)
view("bg_glitch", "a_ren_freeze", 0.5, 0.45, 1.05)
view("bg_flame", "c_flame", 0.5, 0.5, 1.15)

prog("title", "title")
prog("black", "black")
prog("endcard", "endcard")

if __name__ == "__main__":
    (HERE / "shots.json").write_text(json.dumps(IMGS, indent=1))
    (HERE / "views.json").write_text(json.dumps(VIEWS, indent=1))
    d = json.loads((HERE / "script.json").read_text())
    used = {l["v"] for l in d["lines"]}
    missing = sorted(used - set(VIEWS))
    bad_src = sorted({v["src"] for v in VIEWS.values() if "src" in v} - set(IMGS) - OLD)
    unused = sorted(set(IMGS) - {v.get("src") for v in VIEWS.values()})
    print("new images:", len(IMGS), "views:", len(VIEWS), "missing:", missing, "bad src:", bad_src, "unused:", unused)
