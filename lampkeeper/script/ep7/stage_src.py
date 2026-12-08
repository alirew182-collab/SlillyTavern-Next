"""Episode 7 staging for the cut-out rig renderer (src/rig/scene.py).

BG      key → (prompt, seed)            backgrounds with NO people (Animagine → ESRGAN plate)
PUP     key → (char, prompt, seed, face)  puppet drawings; face=True adds eye/mouth replacement drawings
INS     key → (prompt, seed)            object inserts (no people)
STAGE   key → {bg, actors:[A(...)], ...}  dialogue staging; the renderer frames the speaker from the line's cam
MOVE    key → {kind: pose|dash|clash|hit|insert, ...}  fight / action beats
Ep7 effect flags (scene.py): chains=True (gold coin chains from the Collector), seed=True (Folded Flame pinpoint),
stroke=True (stroke nine hundred), thread=True (red account thread), crack=True (split coin mask), coins_burst=True,
splash="water", steam=True.
Coordinates: x, y in fractions of the background plate (y = where the bottom of the drawing sits);
h = drawing height as a fraction of the plate height.
"""

TALK = "cowboy shot, standing, facing viewer, looking at viewer, arms at sides, closed mouth"
FULL = "full body, dynamic pose"

PUP = {
    # dialogue puppets (with eye + mouth replacements) — identical keys/prompts to Ep6 are reused from build/puppets
    "ren_talk": ("ren", TALK + ", calm", 6101, True),
    "lan_talk": ("lan", TALK + ", confident smirk, sword hilt over shoulder", 6102, True),
    "jun_talk": ("jun", TALK + ", cheerful, holding a paper talisman", 6103, True),
    "tao_talk": ("tao", TALK + ", gentle smile, hands folded", 6104, True),
    "ahmei_talk": ("ahmei", TALK + ", child, holding a paper boat", 6105, True),
    "yinyu_talk": ("yinyu", TALK + ", amused, holding a letter", 6106, True),
    "xuening_talk": ("xuening", TALK + ", calm expression, hand on sword hilt", 6107, True),
    "jinhao_talk": ("jinhao", TALK + ", narrow smile, holding a folding fan", 6108, True),
    "eel_talk": ("eel", TALK + ", hunched, menacing, plain white background", 6130, True),
    "elder_talk": ("elder", TALK + ", holding a scroll, stern", 6111, True),
    # new in Ep7
    "moqiu_talk": ("moqiu", TALK + ", smug smirk, holding a closed folding fan", 7101, True),
    "collector_talk": ("collector", "cowboy shot, standing, facing viewer, arms at sides, coin chains hanging from arms, plain white background", 7102, False),
    "feng_talk": ("feng", TALK + ", laughing, carefree, holding a cup of wine", 7103, True),
    # action poses (full body, no face replacements) — Ep6 poses reused
    "ren_guard": ("ren", FULL + ", fighting stance, sheathed sword held low, side view, facing right", 6221, False),
    "ren_dash": ("ren", FULL + ", lunging forward, palm strike, solo, facing right", 6212, False),
    "ren_dodge": ("ren", FULL + ", leaning back dodging, cloth flowing, facing right", 6203, False),
    "ren_tap": ("ren", FULL + ", striking with sheathed sword, one hand, facing right", 6204, False),
    "ren_jump": ("ren", FULL + ", jumping in midair, solo, robe flowing, facing right", 6215, False),
    "ren_snuff": ("ren", FULL + ", thrusting two fingers forward, solo, facing right", 6236, False),
    "ren_still": ("ren", "full body, standing still, eyes closed, sword sheathed at hip, wind", 6208, False),
    "ren_fold": ("ren", FULL + ", standing, one hand raised in front of chest, fingers pinched together, focused, solo, facing right", 7211, False),
    "ren_kneel": ("ren", FULL + ", kneeling on one knee, exhausted, hand on the ground, head down, solo, facing right", 7212, False),
    "ren_slash": ("ren", FULL + ", drawn sword, wide horizontal sword slash, solo, facing right", 7213, False),
    "xn_stance": ("xuening", FULL + ", sword held low, fighting stance, facing left", 6301, False),
    "xn_lunge": ("xuening", FULL + ", lunging thrust with thin sword, facing left", 6302, False),
    "xn_slash": ("xuening", FULL + ", sword slash follow-through, solo, facing left", 6323, False),
    "xn_jump": ("xuening", FULL + ", leaping in midair with sword raised, solo, facing left", 6314, False),
    "eel_lunge": ("eel", FULL + ", lunging forward, reaching hand, facing left", 6521, False),
    "eel_down": ("eel", FULL + ", knocked down on his back on the floor, whole body visible, wet black clothes, face visible", 6512, False),
    "diver_lunge": ("diver", FULL + ", lunging with a knife, facing left", 6601, False),
    "diver_fly": ("diver", FULL + ", man falling backwards, arms flailing, face visible, solo", 6622, False),
    "tao_palm": ("tao", FULL + ", open palm strike, facing left", 6721, False),
    "lan_kick": ("lan", FULL + ", high kick, one arm behind back, facing left", 6702, False),
    "lan_slash": ("lan", FULL + ", one-handed sword slash, other sleeve hanging empty, solo, facing left", 7231, False),
    "jun_throw": ("jun", FULL + ", throwing a paper talisman, facing right", 6703, False),
    "jun_brave": ("jun", FULL + ", standing firm, holding a sword in one hand and paper talismans in the other, determined, solo, facing right", 7241, False),
    "moqiu_fan": ("moqiu", FULL + ", attacking with an open folding fan, solo, facing left", 7251, False),
    "moqiu_fall": ("moqiu", FULL + ", falling backwards, arms flailing, shocked, solo", 7252, False),
    "coll_stance": ("collector", FULL + ", standing tall, chains hanging from both arms, solo, facing left", 7261, False),
    "coll_whip": ("collector", FULL + ", swinging a chain overhead with one arm, solo, facing left", 7262, False),
    "coll_leap": ("collector", FULL + ", jumping in midair, robe flowing, solo, facing left", 7263, False),
    "coll_hit": ("collector", FULL + ", staggering backwards, hit, solo, facing left", 7264, False),
    "coll_down": ("collector", FULL + ", kneeling on one knee, head bowed, defeated, solo", 7265, False),
    "guard_spear": ("guard", FULL + ", thrusting a long spear forward, solo, facing left", 7271, False),
    "guard_fly": ("guard", FULL + ", man falling backwards, arms flailing, solo", 7272, False),
    "tao_carry": ("tao", FULL + ", carrying a sleeping little girl in his arms, walking", 7281, False),
    "ahmei_fall": ("ahmei", FULL + ", little girl lying collapsed on her side on the ground, eyes closed", 7291, False),
}

NOH = "no humans, scenery, detailed background, anime background art"
BG = {
    "arena_night": (NOH + ", circular stone fighting ring on a mountain terrace at night, thousands of glowing red and gold paper lanterns hanging above on ropes, stands full of banners, dramatic", 7301),
    "inn": (NOH + ", small cramped inn room at night, four simple beds, oil lamp, leaking roof, rain outside", 7010),
    "inn_day": (NOH + ", small cramped inn room in the morning, four simple beds, paper lanterns drying on strings, sunlight through window", 7302),
    "yard": (NOH + ", small stone courtyard of a mountain inn at morning, wooden training post, plum tree, mist", 7303),
    "well": (NOH + ", old stone well in a mountain temple courtyard at night, fireflies, moonlight, lanterns", 7002),
    "gate_night": (NOH + ", wooden gate of an old mountain inn at night, two red lanterns, wet stone steps, mist", 7304),
    "lotus": (NOH + ", stone fighting platform beside a large lotus pond, pink lotus flowers, stone railings, pavilion, daytime", 7305),
    "river_market": (NOH + ", night river market, paper lanterns over the water, small boats, food stalls on a stone bridge, warm light", 7306),
    "tower_ext": (NOH + ", tall nine-story golden pagoda tower at night, every floor lit with lanterns, city below, dramatic low angle", 7307),
    "banquet": (NOH + ", luxurious banquet hall at the top of a tower, long table with gold dishes, red pillars, gold screens, lanterns, night", 7308),
    "stairs": (NOH + ", interior of a tall wooden tower, steep wooden staircase spiralling down, red lanterns, dark, night", 7309),
    "roof": (NOH + ", tiled rooftops of a mountain town at night, mist, moon, distant lanterns", 7012),
    "vip": (NOH + ", luxurious spectator box above an arena, gold and crimson silk, golden abacus on table", 7014),
    "north_stairs": (NOH + ", long steep stone staircase descending a cliff to a dark river at night, rain, mist, a few lanterns", 7310),
}

INS = {
    "j_duck": ("no humans, giant glowing yellow paper duck made of talisman paper, magic, simple background, white background", 7105),
    "ins_seal": ("no humans, close-up of a red envelope with a red wax seal stamped with a crescent moon, old paper, candlelight", 7401),
    "ins_letter7": ("no humans, close-up of an old letter with dark brown brush handwriting, chinese calligraphy, candlelight, night", 7402),
    "ins_tao_glove": ("close-up of a hand in a grey leather glove holding a small gold coin stamped with a crescent moon, dark background", 7403),
    "ns_boat": ("no humans, small black boat with a single crescent-shaped lantern waiting at the foot of stone stairs on a dark river, mist, rain, night", 7404),
    "f7_lantern_drop": ("no humans, a crooked hand-made paper lantern lying on stone steps of an arena, candle out, smoke, night", 7405),
}


def A(p, x, y=1.08, h=1.0, flip=False, z=0):
    return {"p": p, "x": x, "y": y, "h": h, "flip": flip, "z": z}


# light presets: tint multiplies the puppet, rim = edge light colour
LIGHT = {
    "dawn": {"tint": (1.0, 0.96, 0.9), "rim": (1.0, 0.85, 0.6), "rim_k": 0.35},
    "day": {"tint": (1.0, 1.0, 1.0), "rim": (1.0, 1.0, 0.95), "rim_k": 0.2},
    "dusk": {"tint": (1.0, 0.82, 0.68), "rim": (1.0, 0.6, 0.3), "rim_k": 0.5},
    "night": {"tint": (0.55, 0.62, 0.82), "rim": (0.6, 0.75, 1.0), "rim_k": 0.45},
    "lamp": {"tint": (0.78, 0.66, 0.55), "rim": (1.0, 0.7, 0.35), "rim_k": 0.5},
    "rain": {"tint": (0.5, 0.56, 0.72), "rim": (0.5, 0.65, 0.95), "rim_k": 0.4},
    "lantern": {"tint": (0.86, 0.68, 0.58), "rim": (1.0, 0.55, 0.25), "rim_k": 0.6},
    "gold": {"tint": (0.95, 0.82, 0.62), "rim": (1.0, 0.8, 0.4), "rim_k": 0.45},
}

SPEAKER_CHAR = {"MoQiu": "moqiu", "Collector": "collector", "Feng": "feng"}
OUTDOOR = {"arena_night", "yard", "gate_night", "lotus", "river_market", "tower_ext", "north_stairs"}
CHAR_COL = {"collector": (1.0, 0.78, 0.3), "coll": (1.0, 0.78, 0.3), "moqiu": (1.0, 0.6, 0.8), "guard": (1.0, 0.45, 0.3)}


def S(bg, actors, light="day", **kw):
    return {"bg": bg, "actors": actors, "light": light, **kw}


R, LN, J, T, AM = "ren_talk", "lan_talk", "jun_talk", "tao_talk", "ahmei_talk"
XN, YY, JH, EL, MQ, CO, FG, EE = ("xuening_talk", "yinyu_talk", "jinhao_talk", "elder_talk", "moqiu_talk", "collector_talk",
                                  "feng_talk", "eel_talk")


def one(bg, p, light, **kw):
    y = 1.06 if p in (XN, AM, EL) else 1.1
    h = 0.84 if p == AM else 1.0
    return S(bg, [A(p, 0.5, y, h)], light, **kw)


def two(bg, p1, p2, light, **kw):
    a1 = A(p1, 0.36 if p2 == AM else 0.33, 1.06 if p1 == AM else 1.1, 0.74 if p1 == AM else 1.0, z=1 if p1 == AM else 0)
    a2 = A(p2, 0.64 if p1 == AM else 0.67, 1.06 if p2 == AM else 1.1, 0.74 if p2 == AM else 0.97, flip=True)
    return S(bg, [a1, a2], light, **kw)


STAGE = {
    # S01 hook
    "hook_lanterns": S("arena_night", [A("ren_guard", 0.3, 1.0, 0.7), A("coll_stance", 0.7, 1.0, 0.76)], "lantern"),
    "hook_collector": one("arena_night", CO, "lantern"),
    # S03 four days
    "inn_room": S("inn_day", [A(J, 0.22, 1.1, 0.84), A(AM, 0.42, 1.06, 0.6, z=1), A(T, 0.62, 1.1, 0.86), A(R, 0.8, 1.1, 0.84, flip=True)], "dawn"),
    "room_ahmei": one("inn_day", AM, "dawn"),
    "room_ren_ahmei": two("inn_day", AM, R, "dawn"),
    "room_ren": one("inn_day", R, "dawn"),
    "room_jun": one("inn_day", J, "dawn"),
    "room_lan": one("inn_day", LN, "dawn"),
    "room_tao": one("inn_day", T, "dawn"),
    "room_lan_tao": two("inn_day", LN, T, "dawn"),
    # S04 fold the flame
    "yard": S("yard", [A(LN, 0.36, 1.1, 0.84), A(R, 0.62, 1.1, 0.82, flip=True)], "dawn"),
    "yard_ren": one("yard", R, "dawn"),
    "yard_lan": one("yard", LN, "dawn"),
    "yard_two": two("yard", LN, R, "dawn"),
    "yard_ren_fold": S("yard", [A("ren_fold", 0.5, 1.0, 0.92)], "dawn", seed=True),
    # S05 the letter
    "gate_night": S("gate_night", [A(XN, 0.36, 1.08, 0.72), A(R, 0.62, 1.1, 0.7, flip=True)], "lamp"),
    "gate_xn": one("gate_night", XN, "lamp"),
    "gate_two": two("gate_night", XN, R, "lamp"),
    "gate_ren": one("gate_night", R, "lamp"),
    "gate_tao": one("gate_night", T, "lamp"),
    # S06 lotus terrace
    "lotus": S("lotus", [A("ren_guard", 0.3, 0.98, 0.7), A("moqiu_fan", 0.7, 0.98, 0.72)], "day"),
    "lt_elder": one("lotus", EL, "day"),
    "lt_moqiu": one("lotus", MQ, "day"),
    "lt_ren": one("lotus", R, "day"),
    "lt_two": two("lotus", R, MQ, "day"),
    "lt_lan": one("lotus", LN, "day"),
    "lt_jun": one("lotus", J, "day"),
    "sk_mq_petals": one("lotus", MQ, "day"),
    "sk_mq_pond": S("lotus", [A(MQ, 0.5, 1.2, 1.0)], "day", wet=True),
    # S07 the man from the north (wordless)
    "river_market": S("river_market", [A(FG, 0.66, 1.1, 0.6), A(R, 0.28, 1.1, 0.72)], "lamp"),
    "rm_feng": one("river_market", FG, "lamp"),
    "rm_ren_still": one("river_market", R, "lamp"),
    "rm_feng_laugh": one("river_market", FG, "lamp"),
    "rm_ren_step": S("river_market", [A(R, 0.4, 1.1, 0.9), A(FG, 0.78, 1.1, 0.62, flip=True)], "lamp"),
    "rm_feng_gone": S("river_market", [], "lamp"),
    "rm_ren_low_cut": one("river_market", R, "lamp"),
    # S08 ledger tower
    "tower_ext": S("tower_ext", [], "night"),
    "bq_ren_ahmei": two("banquet", AM, R, "gold"),
    "bq_jinhao": one("banquet", JH, "gold"),
    "bq_ahmei": one("banquet", AM, "gold"),
    "bq_collector": S("banquet", [A(CO, 0.5, 1.1, 1.0)], "gold"),
    "bq_lan": one("banquet", LN, "gold"),
    "bq_jinhao_ren": two("banquet", JH, R, "gold"),
    "bq_moqiu": one("banquet", MQ, "gold"),
    "bq_ren": one("banquet", R, "gold"),
    "bq_dark": S("banquet", [A(R, 0.5, 1.1, 1.0)], "night", dark=True),
    # S09 stairs talk shots
    "st_eel": one("stairs", EE, "lamp"),
    "st_lan": one("stairs", LN, "lamp"),
    "st_tao": one("stairs", T, "lamp"),
    "st_xn": one("stairs", XN, "lamp"),
    "st_jun": one("stairs", J, "lamp"),
    "st_lan_last": one("stairs", LN, "lamp"),
    # S10 roof
    "roof7": S("roof", [], "night"),
    "roof_three": S("roof", [A(YY, 0.22, 1.1, 0.8), A(XN, 0.5, 1.1, 0.8), A(R, 0.78, 1.1, 0.8, flip=True)], "night"),
    "roof_xn": one("roof", XN, "night"),
    "roof_ren": one("roof", R, "night"),
    "roof_yinyu": one("roof", YY, "night"),
    "roof_tao_below": S("well", [A(T, 0.5, 1.1, 0.55)], "night"),
    # S11 night before
    "inn_room_night": S("inn", [A(J, 0.3, 1.1, 0.84), A(R, 0.7, 1.1, 0.84, flip=True)], "lamp"),
    "room_ahmei_sleep": S("inn", [A("ahmei_fall", 0.5, 1.02, 0.5)], "lamp"),
    "night_jun": one("inn", J, "lamp"),
    "night_two": two("inn", J, R, "lamp"),
    "night_ren": one("inn", R, "lamp"),
    # S11b master's arm
    "yard_night": S("well", [A("lan_slash", 0.5, 1.0, 0.8)], "night"),
    "yard_lan_night": one("well", LN, "night"),
    "yard_two_night": two("well", LN, R, "night"),
    "yard_ren_night": one("well", R, "night"),
    # S12 final day
    "ar_night": S("arena_night", [], "lantern"),
    "ar_elder": one("arena_night", EL, "lantern"),
    "pre_xn": one("arena_night", XN, "lantern"),
    "pre_ren": one("arena_night", R, "lantern"),
    "pre_two": two("arena_night", R, XN, "lantern"),
    "pre_xn_go": S("arena_night", [A(XN, 0.6, 1.08, 0.8)], "lantern", act="leave"),
    "pre_ahmei": one("arena_night", AM, "lantern"),
    "pre_ren_ahmei": two("arena_night", AM, R, "lantern"),
    "pre_jun": one("arena_night", J, "lantern"),
    "pre_lan": one("arena_night", LN, "lantern"),
    "pre_ahmei_tao": S("arena_night", [A(T, 0.4, 1.1, 1.0), A(AM, 0.62, 1.06, 0.74, z=1)], "lantern"),
    # S13 finale talk shots
    "f7_wide": S("arena_night", [A("ren_guard", 0.3, 0.98, 0.7), A("coll_stance", 0.7, 0.98, 0.76)], "lantern"),
    "f7_coll": one("arena_night", CO, "lantern"),
    "f7_ren": one("arena_night", R, "lantern", cheek=True),
    "f7_jun": one("arena_night", J, "lantern"),
    "f7_lan": one("arena_night", LN, "lantern"),
    "f7_ren_shock": one("arena_night", R, "lantern", cheek=True, act="shock"),
    "f7_mask_crack": one("arena_night", CO, "lantern", crack=True),
    "f7_bind": S("arena_night", [A("ren_kneel", 0.42, 1.0, 0.86), A("coll_whip", 0.8, 1.0, 0.8)], "lantern", chains_bind=True),
    "f7_ren_bound": one("arena_night", R, "lantern", cheek=True, chains_bind=True),
    "f7_ledger_glow": one("arena_night", R, "lantern", cheek=True, thread=True, chains_bind=True),
    "f7_thread": S("arena_night", [A(AM, 0.74, 1.06, 0.5, z=1), A("ren_kneel", 0.3, 1.0, 0.7)], "lantern", thread=True),
    "f7_jh_box": one("vip", JH, "lantern"),
    "f7_ren_kneel": S("arena_night", [A("ren_kneel", 0.5, 1.0, 0.9)], "lantern"),
    "f7_ahmei_stand": one("arena_night", AM, "lantern", lantern_held=True),
    "f7_ren_stand": S("arena_night", [A("ren_still", 0.5, 1.0, 0.95)], "lantern", seed=True),
    "f7_xn_enter": S("arena_night", [A("xn_stance", 0.5, 1.0, 0.92)], "lantern"),
    "f7_xn_draw": one("arena_night", XN, "lantern", act="click"),
    "f7_ren_win": one("arena_night", R, "lantern", cheek=True),
    "f7_coll_face": S("arena_night", [A(CO, 0.5, 1.1, 1.0)], "lantern", crack=True),
    "f7_xn_one": one("arena_night", XN, "lantern"),
    # S14 early collection
    "f7_ahmei_fall": S("arena_night", [A("ahmei_fall", 0.5, 1.02, 0.55)], "lantern"),
    "f7_tao_carry": S("arena_night", [A("tao_carry", 0.5, 1.0, 0.95)], "lantern"),
    "f7_tao_go": S("arena_night", [A("tao_carry", 0.55, 1.0, 0.7)], "lantern", act="leave"),
    "f7_yinyu": one("arena_night", YY, "lantern"),
    # S15 north stairs
    "north_stairs": S("north_stairs", [], "rain"),
    "ns_tao_pass": S("north_stairs", [A("tao_carry", 0.45, 1.0, 0.8)], "rain", act="leave"),
    "ns_jun_top": S("north_stairs", [A("jun_brave", 0.5, 1.0, 0.72)], "rain"),
    "ns_jun_sleeve": one("north_stairs", J, "rain"),
    "ns_eel": one("north_stairs", EE, "rain"),
    "ns_jun_stand": S("north_stairs", [A("jun_brave", 0.5, 1.0, 0.95)], "rain"),
    "ns_ren_run": one("north_stairs", R, "rain", cheek=True),
}

# ── action beats ──
P = lambda p, x, y=0.98, h=0.8, flip=False: {"p": p, "x": x, "y": y, "h": h, "flip": flip}
AN, LO, ST, LT = "arena_night", "lotus", "stairs", "lantern"
GOLD = (1.0, 0.78, 0.3)
FLAME = (1.0, 0.7, 0.3)
MOVE = {
    # S01 hook
    "hook_chain": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_whip", 0.85, h=0.85), "x1": 0.6, "chains": True,
                   "b": P("ren_guard", 0.25, h=0.8)},
    "hook_clash": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_tap", 0.22), "b": P("coll_whip", 0.78), "chains": True},
    "hook_ren_flame": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_fold", 0.45, h=0.95), "qi": FLAME, "seed": True, "zoom": 1.15},
    # S04 lesson
    "yard_lan_fold": {"kind": "pose", "bg": "yard", "light": "dawn", "a": P("lan_slash", 0.5, h=0.9), "seed": True, "zoom": 1.1},
    "yard_ren_fold": {"kind": "pose", "bg": "yard", "light": "dawn", "a": P("ren_fold", 0.5, h=0.92), "seed": True, "qi": FLAME, "zoom": 1.15},
    # S06 skirmish
    "sk_mq_fan": {"kind": "dash", "bg": LO, "a": P("moqiu_fan", 0.88, h=0.85), "x1": 0.45, "petals": True},
    "sk_mq_clash": {"kind": "clash", "bg": LO, "a": P("ren_tap", 0.22), "b": P("moqiu_fan", 0.78)},
    "sk_ren_wick": {"kind": "dash", "bg": LO, "a": P("ren_dodge", 0.3, h=0.85), "x1": 0.55, "b": P("moqiu_fan", 0.76, h=0.8)},
    "sk_ren_dodge2": {"kind": "dash", "bg": LO, "a": P("ren_dodge", 0.55, h=0.85), "x1": 0.3},
    "sk_mq_fan2": {"kind": "dash", "bg": LO, "a": P("moqiu_fan", 0.15, h=0.85, flip=True), "x1": 0.6, "petals": True},
    "sk_sheath_tap": {"kind": "hit", "bg": LO, "a": P("ren_tap", 0.38), "b": P("moqiu_fan", 0.62), "push": 0.03},
    "sk_heel_tap": {"kind": "hit", "bg": LO, "a": P("ren_tap", 0.36), "b": P("moqiu_fall", 0.62), "push": 0.28, "spin": -25},
    "sk_mq_splash": {"kind": "hit", "bg": LO, "a": None, "b": P("moqiu_fall", 0.5, y=0.92, h=0.72), "push": 0.2, "spin": -50,
                     "splash": "water"},
    # S09 stairs (medium fight)
    "st_dark": {"kind": "pose", "bg": ST, "light": "lamp", "a": P("diver_lunge", 0.6, h=0.85), "b": P("eel_lunge", 0.82, h=0.8), "drop": True},
    "st_diver_dash": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("diver_lunge", 0.9, h=0.85), "x1": 0.5},
    "st_lan_cut1": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.15, h=0.88, flip=True), "x1": 0.55, "qi": (1.0, 0.32, 0.28)},
    "st_lan_hit1": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.62), "b": P("diver_fly", 0.36, flip=True), "push": -0.32,
                    "spin": -22, "qi": (1.0, 0.32, 0.28)},
    "st_lan_kick": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("lan_kick", 0.85, h=0.88), "x1": 0.5},
    "st_lan_hit2": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("lan_kick", 0.62), "b": P("diver_fly", 0.34, flip=True), "push": -0.36,
                    "spin": -30, "qi": (1.0, 0.32, 0.28)},
    "st_lan_spin": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.2, h=0.88, flip=True), "x1": 0.72, "spin": 360},
    "st_lan_hit3": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.38, flip=True), "b": P("diver_fly", 0.64), "push": 0.32,
                    "spin": 25, "qi": (1.0, 0.32, 0.28)},
    "st_guard_rush": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("guard_spear", 0.95, h=0.88), "x1": 0.6, "b": P("guard_spear", 0.8, h=0.8)},
    "st_lan_parry": {"kind": "clash", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.22, flip=True), "b": P("guard_spear", 0.78)},
    "st_lan_cut2": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.85, h=0.9), "x1": 0.3, "qi": (1.0, 0.32, 0.28),
                    "b": P("guard_spear", 0.45, h=0.82, flip=True)},
    "st_lan_hit4": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.62), "b": P("guard_fly", 0.36, flip=True), "push": -0.35,
                    "spin": -28, "qi": (1.0, 0.32, 0.28)},
    "st_lan_run": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("lan_slash", 0.1, h=0.82, flip=True), "x1": 0.9},
    "st_xn_flip": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("xn_jump", 0.85, y=0.9, h=0.8), "x1": 0.45, "y1": 0.96},
    "st_xn_cut": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("xn_slash", 0.62), "b": P("diver_fly", 0.36, flip=True), "push": -0.28,
                  "spin": -18},
    "st_ren_dash": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("ren_dash", 0.1, h=0.85), "x1": 0.55},
    "st_ren_hit": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("ren_tap", 0.38), "b": P("diver_fly", 0.62), "push": 0.3, "spin": 18},
    "st_eel_whip": {"kind": "dash", "bg": ST, "light": "rain", "a": P("eel_lunge", 0.88, h=0.9), "x1": 0.5, "water": True},
    "st_ren_guard": {"kind": "clash", "bg": ST, "light": "lamp", "a": P("ren_guard", 0.24), "b": P("eel_lunge", 0.76), "water": True},
    "st_ren_fold": {"kind": "pose", "bg": ST, "light": "lamp", "a": P("ren_fold", 0.45, h=0.95), "qi": FLAME, "seed": True, "zoom": 1.15},
    "st_fold_hit": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("ren_snuff", 0.38), "b": P("eel_lunge", 0.64), "push": 0.12, "qi": FLAME,
                    "seed": True, "steam": True},
    "st_eel_steam": {"kind": "pose", "bg": ST, "light": "lamp", "a": P("eel_down", 0.5, y=1.0, h=0.6), "steam": True},
    "st_diver_dash2": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("diver_lunge", 0.92, h=0.85), "x1": 0.55},
    "st_jun_throw": {"kind": "pose", "bg": ST, "light": "lamp", "a": P("jun_throw", 0.4, h=0.9), "qi": (1.0, 0.95, 0.45)},
    "st_duck": {"kind": "duck", "bg": ST, "light": "lamp", "scale": 0.8},
    "st_tao_palm": {"kind": "dash", "bg": ST, "light": "lamp", "a": P("tao_palm", 0.85, h=0.88), "x1": 0.5, "qi": (0.45, 1.0, 0.7)},
    "st_tao_hit": {"kind": "hit", "bg": ST, "light": "lamp", "a": P("tao_palm", 0.62), "b": P("diver_fly", 0.36, flip=True), "push": -0.35,
                   "spin": -25, "qi": (0.45, 1.0, 0.7)},
    # S13 finale: Ren vs the Collector
    "f7_face": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_guard", 0.34, y=1.0, h=0.95), "b": P("coll_stance", 0.66, y=1.0, h=1.0),
                "chains_idle": True},
    "f7_chain1": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_whip", 0.88, h=0.88), "x1": 0.62, "chains": True,
                  "b": P("ren_guard", 0.22, h=0.8)},
    "f7_ren_wick": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_dodge", 0.3, h=0.85), "x1": 0.55, "b": P("coll_whip", 0.78, h=0.85),
                    "chains": True},
    "f7_chain2": {"kind": "hit", "bg": AN, "light": LT, "a": P("coll_whip", 0.7), "b": P("ren_dodge", 0.3, flip=False), "push": -0.06,
                  "chains": True, "miss": True},
    "f7_ren_dash": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_dash", 0.1, h=0.85), "x1": 0.5},
    "f7_clash1": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_tap", 0.2), "b": P("coll_whip", 0.8), "chains": True},
    "f7_chain_slow": {"kind": "pose", "bg": AN, "light": LT, "a": P("coll_whip", 0.55, h=1.0), "chains": True, "zoom": 1.2},
    "f7_chain3": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_whip", 0.15, h=0.86, flip=True), "x1": 0.45, "chains": True},
    "f7_clash2": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_dash", 0.2), "b": P("coll_whip", 0.8), "chains": True, "zoom": 1.15},
    "f7_clash3": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_tap", 0.22), "b": P("coll_stance", 0.78), "chains": True, "zoom": 1.25},
    "f7_ren_hit1": {"kind": "hit", "bg": AN, "light": LT, "a": P("coll_whip", 0.66, flip=False), "b": P("ren_dodge", 0.38, flip=False),
                    "push": -0.3, "spin": -20, "chains": True},
    "f7_ren_rise": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_kneel", 0.5, h=0.85), "land": True},
    "f7_ren_snuff": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_snuff", 0.4, h=0.92), "b": P("coll_stance", 0.72, h=0.88),
                     "qi": (1.0, 0.7, 0.3)},
    "f7_snuff_miss": {"kind": "hit", "bg": AN, "light": LT, "a": P("ren_snuff", 0.38), "b": P("coll_stance", 0.64), "push": 0.0,
                      "qi": (1.0, 0.85, 0.5), "miss": True},
    "f7_coll_spin": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_whip", 0.75, h=0.9), "x1": 0.55, "spin": 360, "chains": True},
    "f7_coinstorm": {"kind": "pose", "bg": AN, "light": LT, "a": P("coll_whip", 0.6, h=0.95), "chains": True, "coins_storm": True, "zoom": 1.05},
    "f7_ren_guard": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_guard", 0.24), "b": P("coll_whip", 0.78), "coins_storm": True},
    "f7_ren_cut": {"kind": "hit", "bg": AN, "light": LT, "a": P("coll_whip", 0.68, flip=False), "b": P("ren_dodge", 0.36), "push": -0.12,
                   "chains": True, "coins_storm": True},
    "f7_lanterns_fall": {"kind": "insert", "bg": AN, "light": LT, "lanterns_fall": True},
    "f7_ren_dash2": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_dash", 0.88, h=0.88, flip=True), "x1": 0.4, "lanterns_fall": True},
    "f7_clash4": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_tap", 0.2), "b": P("coll_whip", 0.8), "lanterns_fall": True, "zoom": 1.1},
    "f7_clash5": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_dash", 0.2), "b": P("coll_stance", 0.8), "lanterns_fall": True,
                  "zoom": 1.3},
    "f7_coll_hit1": {"kind": "hit", "bg": AN, "light": LT, "a": P("ren_tap", 0.38), "b": P("coll_hit", 0.62), "push": 0.18, "spin": 10,
                     "coins_burst": True},
    "f7_chain4": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_whip", 0.88, h=0.9), "x1": 0.66, "chains": True,
                  "b": P("ren_guard", 0.28, h=0.82)},
    "f7_ren_fold": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_fold", 0.45, h=0.95), "qi": FLAME, "seed": True, "zoom": 1.2,
                    "chains_bind": True},
    "f7_chain_melt": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_fold", 0.45, h=0.95), "qi": FLAME, "seed": True, "melt": True,
                      "zoom": 1.25},
    "f7_ren_free": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_dash", 0.2, h=0.88), "x1": 0.6, "qi": FLAME},
    "f7_fold_hit1": {"kind": "hit", "bg": AN, "light": LT, "a": P("ren_snuff", 0.38), "b": P("coll_hit", 0.62), "push": 0.16, "qi": FLAME,
                     "seed": True, "coins_burst": True},
    "f7_clash6": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_tap", 0.2), "b": P("coll_whip", 0.8), "qi": FLAME, "zoom": 1.2},
    "f7_fold_hit2": {"kind": "hit", "bg": AN, "light": LT, "a": P("ren_dash", 0.38), "b": P("coll_hit", 0.62), "push": 0.3, "spin": 12,
                     "qi": FLAME, "coins_burst": True},
    "f7_coll_skid": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_hit", 0.55, h=0.85), "x1": 0.8, "slide": True},
    "f7_coll_leap": {"kind": "dash", "bg": AN, "light": LT, "a": P("coll_leap", 0.75, y=1.0, h=0.8), "x1": 0.58, "y1": 0.84, "lanterns_fall": True},
    "f7_ren_jump": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_jump", 0.3, y=1.0, h=0.8), "x1": 0.45, "y1": 0.84, "lanterns_fall": True},
    "f7_air_clash": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_jump", 0.25, y=0.86, h=0.66), "b": P("coll_leap", 0.75, y=0.86, h=0.66),
                     "sky": True, "lanterns_fall": True},
    "f7_air_clash2": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_jump", 0.24, y=0.86, h=0.62), "b": P("coll_leap", 0.76, y=0.86, h=0.62),
                      "sky": True, "lanterns_fall": True, "chains": True},
    "f7_air_clash3": {"kind": "clash", "bg": AN, "light": LT, "a": P("ren_jump", 0.25, y=0.86, h=0.7), "b": P("coll_leap", 0.75, y=0.86, h=0.7),
                      "sky": True, "lanterns_fall": True, "qi": FLAME},
    "f7_ren_fall": {"kind": "hit", "bg": AN, "light": LT, "a": None, "b": P("ren_dodge", 0.45, y=0.98, h=0.8), "push": -0.25, "spin": -40,
                    "drop": True},
    "f7_ren_charge": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_dash", 0.1, h=0.9), "x1": 0.55, "qi": FLAME, "seed": True},
    "f7_bind2": {"kind": "hit", "bg": AN, "light": LT, "a": P("coll_whip", 0.7), "b": P("ren_kneel", 0.36), "push": -0.04, "chains": True,
                 "chains_bind": True},
    "f7_stroke900": {"kind": "pose", "bg": AN, "light": LT, "a": P("xn_slash", 0.5, h=1.0), "stroke": True, "zoom": 1.1},
    "f7_thread_cut": {"kind": "pose", "bg": AN, "light": LT, "a": P("ren_kneel", 0.36, h=0.85), "b": P("xn_slash", 0.68, h=0.9),
                      "thread_cut": True},
    "f7_ren_final": {"kind": "dash", "bg": AN, "light": LT, "a": P("ren_slash", 0.1, h=0.9), "x1": 0.55, "qi": FLAME, "seed": True},
    "f7_final_hit": {"kind": "hit", "bg": AN, "light": LT, "a": P("ren_slash", 0.38), "b": P("coll_hit", 0.62), "push": 0.38, "spin": 30,
                     "qi": FLAME, "coins_burst": True},
    "f7_coll_down": {"kind": "pose", "bg": AN, "light": LT, "a": P("coll_down", 0.55, h=0.75), "coins_burst": True, "land": True},
    "f7_bell": {"kind": "insert", "bg": AN, "light": LT, "lanterns_fall": True},
    # S14 / S15
    "ns_divers": {"kind": "pose", "bg": "north_stairs", "light": "rain", "a": P("diver_lunge", 0.62, h=0.8), "b": P("diver_lunge", 0.82, h=0.72),
                  "c": P("eel_lunge", 0.45, h=0.86), "water": True},
    "ns_jun_talisman": {"kind": "pose", "bg": "north_stairs", "light": "rain", "a": P("jun_brave", 0.45, h=0.95), "qi": (1.0, 0.95, 0.45),
                        "zoom": 1.1},
}
INSERT_MAP = {k: k for k in INS}
LEDGER = {}
THUMBS = (("A", "f7_stroke900", 0.55), ("B", "f7_air_clash", 0.45), ("C", "f7_coll_face", 0.5))
