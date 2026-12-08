"""Episode 6 staging for the cut-out rig renderer (src/rig/scene.py).

BG      key → (prompt, seed)            backgrounds with NO people (Animagine → ESRGAN plate)
PUP     key → (char, prompt, seed, face)  puppet drawings; face=True adds eye/mouth replacement drawings
INS     key → (prompt, seed)            object inserts (no people)
STAGE   key → {bg, actors:[A(...)], ...}  dialogue staging; the renderer frames the speaker from the line's cam
MOVE    key → {kind: pose|dash|clash|hit|insert|ledger, ...}  fight / action beats
Coordinates: x, y in fractions of the background plate (y = where the bottom of the drawing sits);
h = drawing height as a fraction of the plate height.
"""

TALK = "cowboy shot, standing, facing viewer, looking at viewer, arms at sides, closed mouth"
FULL = "full body, dynamic pose"

PUP = {
    # dialogue puppets (with eye + mouth replacements)
    "ren_talk": ("ren", TALK + ", calm", 6101, True),
    "lan_talk": ("lan", TALK + ", confident smirk, sword hilt over shoulder", 6102, True),
    "jun_talk": ("jun", TALK + ", cheerful, holding a paper talisman", 6103, True),
    "tao_talk": ("tao", TALK + ", gentle smile, hands folded", 6104, True),
    "ahmei_talk": ("ahmei", TALK + ", child, holding a paper boat", 6105, True),
    "yinyu_talk": ("yinyu", TALK + ", amused, holding a letter", 6106, True),
    "xuening_talk": ("xuening", TALK + ", calm expression, hand on sword hilt", 6107, True),
    "jinhao_talk": ("jinhao", TALK + ", narrow smile, holding a folding fan", 6108, True),
    "gushan_talk": ("gushan", TALK + ", arrogant sneer, chin raised", 6109, True),
    "eel_talk": ("eel", TALK + ", hunched, menacing", 6110, True),
    "elder_talk": ("elder", TALK + ", holding a scroll, stern", 6111, True),
    "girl_talk": ("lanterngirl", TALK + ", child, smiling, holding candied hawthorn", 6112, True),
    # action poses (full body, no face replacements)
    "ren_guard": ("ren", FULL + ", fighting stance, sheathed sword held low, side view, facing right", 6201, False),
    "ren_dash": ("ren", FULL + ", lunging forward, palm strike, solo, facing right", 6212, False),
    "ren_dodge": ("ren", FULL + ", leaning back dodging, cloth flowing, facing right", 6203, False),
    "ren_tap": ("ren", FULL + ", striking with sheathed sword, one hand, facing right", 6204, False),
    "ren_jump": ("ren", FULL + ", jumping in midair, solo, robe flowing, facing right", 6215, False),
    "ren_snuff": ("ren", FULL + ", thrusting two fingers forward, glowing amber fingertips, facing right", 6206, False),
    "ren_catch": ("ren", FULL + ", catching a sword blade between both palms, amber flame on hands, facing right", 6207, False),
    "ren_still": ("ren", "full body, standing still, eyes closed, sword sheathed at hip, wind", 6208, False),
    "xn_stance": ("xuening", FULL + ", sword held low, fighting stance, facing left", 6301, False),
    "xn_lunge": ("xuening", FULL + ", lunging thrust with thin sword, facing left", 6302, False),
    "xn_slash": ("xuening", FULL + ", sword slash follow-through, facing left", 6303, False),
    "xn_jump": ("xuening", FULL + ", leaping in midair with sword raised, solo, facing left", 6314, False),
    "xn_out": ("xuening", FULL + ", stumbling backwards, off balance, surprised, facing left", 6305, False),
    "gushan_palm": ("gushan", FULL + ", palm strike, wind effect, facing left", 6401, False),
    "gushan_fall": ("gushan", FULL + ", tripping and falling backwards, surprised", 6402, False),
    "eel_lunge": ("eel", FULL + ", lunging forward, reaching hand, black water swirling, facing left", 6501, False),
    "eel_down": ("eel", FULL + ", knocked down on his back on the floor, whole body visible, wet black clothes, face visible", 6512, False),
    "diver_lunge": ("diver", FULL + ", lunging with a knife, facing left", 6601, False),
    "diver_fly": ("diver", FULL + ", knocked back, flying backwards, pain", 6602, False),
    "tao_palm": ("tao", FULL + ", jade green palm strike, glowing green, facing left", 6701, False),
    "lan_kick": ("lan", FULL + ", high kick, one arm behind back, facing left", 6702, False),
    "jun_throw": ("jun", FULL + ", throwing a paper talisman, facing right", 6703, False),
    "hong_stand": ("hong", FULL + ", standing, holding a big battle axe on shoulder, smug grin, facing right", 6804, False),
    "hong_fall": ("hong", FULL + ", falling backwards, holding up loose trousers, shocked", 6801, False),
    "shibao_flee": ("shibao", FULL + ", running away in panic, looking back, scared", 6802, False),
    "zhaopin_stand": ("zhaopin", "full body, standing, fighting stance, facing left", 6803, False),
}

NOH = "no humans, scenery, detailed background, anime background art"
BG = {
    "kitchen": (NOH + ", rustic chinese temple kitchen interior, morning light through window, steam, wooden table, clay pots", 7001),
    "well": (NOH + ", old stone well in a mountain temple courtyard at night, fireflies, moonlight, lanterns", 7002),
    "road": (NOH + ", mountain road with colorful sect flags, nine mountain peaks in the distance, clouds, sunny", 7003),
    "gate": (NOH + ", huge stone gate of a martial arts tournament terrace on a mountain, many banners, crowds tents, clouds", 7004),
    "market": (NOH + ", busy chinese market street with paper lanterns and stalls, candied hawthorn stall, daytime", 7005),
    "hall": (NOH + ", large registration hall, long wooden desks, scrolls, big black ink vat, banners, daylight", 7006),
    "arena": (NOH + ", circular stone fighting ring on a cloud terrace, stands with banners, mountains, daytime, lanterns on poles", 7007),
    "arena_dusk": (NOH + ", circular stone fighting ring on a cloud terrace at sunset, orange sky, banners, lanterns", 7008),
    "teahouse": (NOH + ", luxurious private tea room, gold screens, lanterns, rain outside the round window, night", 7009),
    "inn": (NOH + ", small cramped inn room at night, four simple beds, oil lamp, leaking roof, rain outside", 7010),
    "inn_ext": (NOH + ", old wooden inn on a mountain at night in heavy rain, glowing windows", 7011),
    "roof": (NOH + ", tiled rooftops of a mountain town at night, mist, moon, distant lanterns", 7012),
    "steps": (NOH + ", wooden steps of an old inn at dawn, mist, mountains, soft light", 7013),
    "vip": (NOH + ", luxurious spectator box above an arena, gold and crimson silk, golden abacus on table", 7014),
    "board": (NOH + ", huge wooden tournament bracket board with names on wooden plaques, banners, crowd area", 7015),
}

INS = {
    "ins_letter": ("no humans, close-up of a folded letter on a windowsill with a wax seal shaped like a boat oar, morning light", 7101),
    "ins_lamp_out": ("no humans, close-up of a small soul lamp going out in dark flood water, smoke, night, sad", 7102),
    "ins_black_bead": ("no humans, close-up of a golden abacus, one black bead among golden beads, dark wood table", 7103),
    "ins_coin": ("no humans, close-up of a gold coin with a crescent moon stamp on a wet wooden floor, night", 7104),
    "j_duck": ("no humans, giant glowing yellow paper duck made of talisman paper, magic, simple background, white background", 7105),
    "t_handshake": ("close-up of two hands shaking, one hand in a grey leather glove, the other in a black and gold sleeve, arena floor", 7106),
    "ins_abacus": ("no humans, close-up of a small gold abacus hanging from a black belt, sword hilt", 7107),
    "k_window": ("no humans, wooden window of a temple kitchen at dawn, letter on the sill, mist outside", 7108),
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
}


def S(bg, actors, light="day", **kw):
    return {"bg": bg, "actors": actors, "light": light, **kw}


R, LN, J, T, AM = "ren_talk", "lan_talk", "jun_talk", "tao_talk", "ahmei_talk"
STAGE = {
    # S01 hook
    "hook_arena": S("arena_dusk", [A("ren_guard", 0.3, 1.0, 0.78), A("xn_stance", 0.7, 1.0, 0.8)], "dusk"),
    "hook_xn": S("arena_dusk", [A("xuening_talk", 0.5, 1.06, 1.0)], "dusk"),
    # S03 kitchen
    "kitchen": S("kitchen", [A(LN, 0.2, 1.1, 0.92), A(T, 0.38, 1.1, 0.9), A(AM, 0.52, 1.06, 0.66, z=1), A(R, 0.66, 1.1, 0.9),
                             A(J, 0.84, 1.1, 0.9)], "dawn"),
    "k_ahmei": S("kitchen", [A(AM, 0.5, 1.04, 0.8)], "dawn"),
    "k_ren_ahmei": S("kitchen", [A(AM, 0.36, 1.06, 0.74, z=1), A(R, 0.64, 1.1, 1.0, flip=True)], "dawn"),
    "k_ren": S("kitchen", [A(R, 0.5, 1.1, 1.0)], "dawn"),
    "k_lan": S("kitchen", [A(LN, 0.5, 1.1, 1.0)], "dawn"),
    "k_ren_lan": S("kitchen", [A(LN, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "dawn"),
    "k_jun": S("kitchen", [A(J, 0.5, 1.1, 1.0)], "dawn"),
    "k_tao": S("kitchen", [A(T, 0.5, 1.1, 1.0)], "dawn"),
    # S04b well
    "well": S("well", [A(LN, 0.36, 1.1, 0.86), A(R, 0.62, 1.1, 0.84, flip=True)], "night"),
    "well_two": S("well", [A(LN, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "night"),
    "well_lan": S("well", [A(LN, 0.5, 1.1, 1.0)], "night"),
    "well_ren": S("well", [A(R, 0.5, 1.1, 1.0)], "night"),
    # S05 road
    "road": S("road", [A(J, 0.3, 1.1, 0.7), A(R, 0.48, 1.1, 0.7), A(LN, 0.66, 1.1, 0.72)], "day"),
    "road_jun": S("road", [A(J, 0.5, 1.1, 1.0)], "day"),
    "road_two": S("road", [A(LN, 0.33, 1.1, 1.0), A(J, 0.67, 1.1, 0.97, flip=True)], "day"),
    "gate": S("gate", [], "day"),
    # S06 wordless
    "mk_street": S("market", [A("girl_talk", 0.62, 1.05, 0.55), A(R, 0.3, 1.1, 0.8)], "day"),
    "mk_girl": S("market", [A("girl_talk", 0.5, 1.05, 0.85)], "day"),
    "mk_ren": S("market", [A(R, 0.5, 1.1, 1.0)], "day"),
    "mk_ren_buy": S("market", [A("girl_talk", 0.4, 1.05, 0.72, z=1), A(R, 0.66, 1.1, 1.0, flip=True)], "day"),
    "mk_jun_ren": S("market", [A(J, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "day"),
    # S07 registration
    "reg": S("hall", [A("elder_talk", 0.5, 1.0, 0.62), A("gushan_talk", 0.22, 1.1, 0.8), A("jinhao_talk", 0.8, 1.1, 0.8, flip=True),
                      A(R, 0.36, 1.12, 0.78), A(LN, 0.64, 1.12, 0.8, flip=True)], "day"),
    "reg_elder": S("hall", [A("elder_talk", 0.5, 1.08, 1.0)], "day"),
    "reg_gushan": S("hall", [A("gushan_talk", 0.5, 1.1, 1.0)], "day"),
    "reg_gushan_lan": S("hall", [A("gushan_talk", 0.33, 1.1, 1.0), A(LN, 0.67, 1.1, 1.0, flip=True)], "day"),
    "reg_jinhao": S("hall", [A("jinhao_talk", 0.5, 1.1, 1.0)], "day"),
    "reg_ren": S("hall", [A(R, 0.5, 1.1, 1.0)], "day"),
    # S08 skirmish talk shots
    "sk_gushan_mad": S("arena", [A("gushan_talk", 0.5, 1.1, 1.0)], "day", shake=True),
    "sk_gushan_ink": S("hall", [A("gushan_talk", 0.5, 1.1, 1.0, z=0)], "day", ink=True),
    "sk_ren_win": S("arena", [A(R, 0.5, 1.1, 1.0)], "day"),
    "sk_lan_smug": S("arena", [A(LN, 0.5, 1.1, 1.0)], "day"),
    # S09
    "ar_wide": S("arena", [], "day"),
    "ar_elder": S("arena", [A("elder_talk", 0.5, 1.08, 1.0)], "day"),
    "ar_xn_hong": S("arena", [A("xn_stance", 0.68, 0.98, 0.72), A("hong_stand", 0.3, 0.98, 0.8)], "day"),
    "xn_abacus": S("arena", [A("xuening_talk", 0.5, 1.06, 1.0)], "day"),
    "ar_jun_ren": S("arena", [A(J, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "day"),
    "ar_ren": S("arena", [A(R, 0.5, 1.1, 1.0)], "day"),
    "xn_close": S("arena", [A("xuening_talk", 0.5, 1.06, 1.0)], "day"),
    "xn_ren_meet": S("arena", [A(R, 0.33, 1.1, 1.0), A("xuening_talk", 0.67, 1.08, 0.97, flip=True)], "day"),
    # S10 tea
    "th_wide": S("teahouse", [A("jinhao_talk", 0.34, 1.1, 0.82), A(R, 0.68, 1.1, 0.8, flip=True)], "lamp"),
    "th_two": S("teahouse", [A("jinhao_talk", 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "lamp"),
    "th_jinhao": S("teahouse", [A("jinhao_talk", 0.5, 1.1, 1.0)], "lamp"),
    "th_ren": S("teahouse", [A(R, 0.5, 1.1, 1.0, flip=True)], "lamp"),
    # S11 inn
    "inn_ext": S("inn_ext", [], "rain"),
    "inn_room": S("inn", [A(J, 0.28, 1.1, 0.84), A(AM, 0.42, 1.06, 0.6, z=1), A(T, 0.62, 1.1, 0.86), A(R, 0.8, 1.1, 0.84, flip=True)], "lamp"),
    "inn_ahmei_jun": S("inn", [A(AM, 0.4, 1.06, 0.74, z=1), A(J, 0.66, 1.1, 1.0, flip=True)], "lamp"),
    "inn_tao": S("inn", [A(T, 0.5, 1.1, 1.0)], "lamp"),
    "inn_roof": S("inn", [], "lamp"),
    "inn_ren_up": S("inn", [A(R, 0.5, 1.1, 1.0)], "lamp", act="look_up"),
    "inn_eel": S("inn", [A("eel_talk", 0.5, 1.1, 1.0)], "rain"),
    "inn_ren": S("inn", [A(R, 0.5, 1.1, 1.0)], "lamp"),
    "inn_jun_ahmei": S("inn", [A(AM, 0.38, 1.06, 0.72, z=1), A(J, 0.62, 1.1, 1.0)], "lamp"),
    "f2_ahmei_grab": S("inn", [A(AM, 0.5, 1.04, 0.84)], "rain", shake=True),
    "f2_tao_look": S("inn", [A(T, 0.5, 1.1, 1.0)], "lamp"),
    "inn_lan_ren": S("inn", [A(LN, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "lamp"),
    "inn_ahmei_boat": S("inn", [A(AM, 0.5, 1.04, 0.84)], "lamp"),
    # S12 roof
    "roof": S("roof", [A("yinyu_talk", 0.36, 1.08, 0.7), A(R, 0.62, 1.1, 0.7, flip=True)], "night"),
    "roof_two": S("roof", [A("yinyu_talk", 0.33, 1.08, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "night"),
    "roof_yinyu": S("roof", [A("yinyu_talk", 0.5, 1.08, 1.0)], "night"),
    "ren_shock": S("roof", [A(R, 0.5, 1.1, 1.0)], "night", act="shock"),
    # S12b steps
    "steps": S("steps", [A(AM, 0.4, 1.06, 0.6, z=1), A(R, 0.6, 1.1, 0.78, flip=True)], "dawn"),
    "steps_two": S("steps", [A(AM, 0.36, 1.06, 0.74, z=1), A(R, 0.64, 1.1, 1.0, flip=True)], "dawn"),
    "steps_ahmei": S("steps", [A(AM, 0.5, 1.04, 0.84)], "dawn"),
    "steps_ren": S("steps", [A(R, 0.5, 1.1, 1.0)], "dawn"),
    "steps_jun": S("steps", [A(J, 0.5, 1.1, 1.0)], "dawn"),
    "steps_jun_ren": S("steps", [A(J, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "dawn"),
    # S13 day two
    "ar_lan_ren": S("arena", [A(LN, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "day"),
    "j_jun": S("arena", [A(J, 0.5, 1.1, 1.0)], "day"),
    "t_tao": S("arena", [A(T, 0.5, 1.1, 1.0)], "day"),
    "t_lan_tao": S("arena", [A(LN, 0.33, 1.1, 1.0), A(T, 0.67, 1.1, 0.97, flip=True)], "day"),
    "ar_board": S("board", [], "day"),
    "jh_box": S("vip", [A("jinhao_talk", 0.5, 1.1, 1.0)], "day"),
    # S14 finale talk shots
    "f3_wide": S("arena", [A("ren_guard", 0.3, 0.98, 0.7), A("xn_stance", 0.7, 0.98, 0.72)], "day"),
    "f3_face": S("arena", [A("ren_guard", 0.36, 1.0, 0.95), A("xn_stance", 0.64, 1.0, 0.97)], "day"),
    "f3_xn": S("arena", [A("xuening_talk", 0.5, 1.06, 1.0)], "day"),
    "f3_ren": S("arena", [A(R, 0.5, 1.1, 1.0)], "day"),
    "f3_xn_click": S("arena", [A("xuening_talk", 0.5, 1.06, 1.0)], "day", act="click"),
    "f3_jun": S("arena", [A(J, 0.5, 1.1, 1.0)], "day"),
    "f3_lan": S("arena", [A(LN, 0.5, 1.1, 1.0)], "day"),
    "f3_ren_cheek": S("arena", [A(R, 0.5, 1.1, 1.0)], "day", cheek=True),
    "f3_cheek": S("arena", [A(R, 0.5, 1.1, 1.0)], "day", cheek=True, slash=True),
    "f3_sleeve": S("arena", [A(R, 0.5, 1.1, 1.0)], "day", sleeve=True, cheek=False),
    "f3_ren_sheathe": S("arena", [A("ren_still", 0.5, 1.0, 0.95)], "day"),
    "f3_ren_still": S("arena", [A(R, 0.5, 1.1, 1.0)], "day", cheek=True, act="freeze"),
    "f3_standoff": S("arena", [A("ren_still", 0.34, 0.98, 0.74), A("xn_stance", 0.68, 0.98, 0.74)], "day"),
    "f3_xn_close": S("arena", [A("xuening_talk", 0.5, 1.06, 1.0)], "day"),
    "f3_two": S("arena", [A(R, 0.33, 1.1, 1.0), A("xuening_talk", 0.67, 1.08, 0.97, flip=True)], "day", cheek=True),
    "f3_crowd": S("arena", [], "day"),
    "f3_ring_line": S("arena", [A("xn_out", 0.5, 0.98, 0.9)], "day"),
    # S15
    "dusk": S("arena_dusk", [], "dusk"),
    "dk_jinhao": S("arena_dusk", [A("jinhao_talk", 0.5, 1.1, 1.0)], "dusk"),
    "dk_ren": S("arena_dusk", [A(R, 0.5, 1.1, 1.0)], "dusk", cheek=True),
    "dk_lan": S("arena_dusk", [A(LN, 0.5, 1.1, 1.0)], "dusk"),
    "dk_lan_ren": S("arena_dusk", [A(LN, 0.33, 1.1, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "dusk", cheek=True),
    "dk_jinhao_leave": S("arena_dusk", [A("jinhao_talk", 0.6, 1.1, 0.8)], "dusk", act="leave"),
    "dk_tao": S("arena_dusk", [A(T, 0.5, 1.1, 1.0)], "dusk"),
    # S16 cliff
    "cliff_roof": S("roof", [A("xuening_talk", 0.38, 1.08, 0.66), A(R, 0.62, 1.1, 0.66, flip=True)], "night"),
    "cliff_two": S("roof", [A("xuening_talk", 0.33, 1.08, 1.0), A(R, 0.67, 1.1, 0.97, flip=True)], "night"),
    "cliff_xn": S("roof", [A("xuening_talk", 0.5, 1.06, 1.0)], "night"),
    "cliff_lampsight": S("roof", [A("xuening_talk", 0.5, 1.06, 1.0)], "night", lampsight=True),
    "cliff_ren": S("roof", [A(R, 0.5, 1.1, 1.0)], "night", cheek=True),
    "cliff_yinyu": S("roof", [A("yinyu_talk", 0.5, 1.08, 1.0)], "night"),
    "cliff_three": S("roof", [A("yinyu_talk", 0.22, 1.1, 0.8), A("xuening_talk", 0.5, 1.1, 0.8), A(R, 0.78, 1.1, 0.8, flip=True)], "night"),
}

# ── action beats ──
# pose: one drawing held with drift; dash: a travels x0→x1; clash: a and b meet; hit: a strikes, b flies;
# insert: object close-up; ledger: procedural ledger page; duck: the duck talisman.
P = lambda p, x, y=0.98, h=0.8, flip=False: {"p": p, "x": x, "y": y, "h": h, "flip": flip}
MOVE = {
    "hook_clash": {"kind": "clash", "bg": "arena_dusk", "light": "dusk", "a": P("ren_tap", 0.22), "b": P("xn_lunge", 0.78)},
    "sk_wide": {"kind": "pose", "bg": "arena", "a": P("ren_guard", 0.32, h=0.72), "b": P("gushan_palm", 0.7, h=0.74)},
    "sk_gushan_atk": {"kind": "dash", "bg": "arena", "a": P("gushan_palm", 0.85, h=0.85), "x1": 0.45},
    "sk_gushan_atk2": {"kind": "dash", "bg": "arena", "a": P("gushan_palm", 0.8, h=0.85), "x1": 0.4},
    "sk_gushan_atk3": {"kind": "dash", "bg": "arena", "a": P("gushan_palm", 0.82, h=0.9), "x1": 0.35},
    "sk_dodge": {"kind": "dash", "bg": "arena", "a": P("ren_dodge", 0.5, h=0.85), "x1": 0.3},
    "sk_dodge2": {"kind": "dash", "bg": "arena", "a": P("ren_dodge", 0.45, h=0.85), "x1": 0.68},
    "sk_sheath_tap": {"kind": "hit", "bg": "arena", "a": P("ren_tap", 0.38), "b": P("gushan_palm", 0.62), "push": 0.03},
    "sk_trip": {"kind": "hit", "bg": "arena", "a": P("ren_dodge", 0.36), "b": P("gushan_fall", 0.6), "push": 0.25, "spin": -25},
    "sk_vat": {"kind": "hit", "bg": "hall", "a": None, "b": P("gushan_fall", 0.35, y=0.9, h=0.7), "push": 0.35, "spin": -60, "splash": "ink"},
    "xn_draw": {"kind": "pose", "bg": "arena", "a": P("xn_stance", 0.5, h=0.95), "zoom": 1.25},
    "xn_flash": {"kind": "dash", "bg": "arena", "a": P("xn_slash", 0.8, h=0.8), "x1": 0.25},
    "ar_hong_down": {"kind": "hit", "bg": "arena", "a": P("xn_slash", 0.7, h=0.72), "b": P("hong_fall", 0.36, h=0.82, flip=True), "push": -0.12, "spin": 20},
    "inn_crash": {"kind": "pose", "bg": "inn", "light": "rain", "a": P("eel_lunge", 0.5, y=0.75, h=0.8), "drop": True, "water": True},
    "f2_frog": {"kind": "duck", "bg": "inn", "light": "lamp", "scale": 0.6},
    "j_duck": {"kind": "duck", "bg": "arena", "scale": 1.0},
    "j_shibao_fall": {"kind": "dash", "bg": "arena", "a": P("shibao_flee", 0.6, h=0.8), "x1": 1.25, "duck_chase": True},
    "f2_divers": {"kind": "pose", "bg": "inn", "light": "rain", "a": P("diver_lunge", 0.62, h=0.8), "b": P("diver_lunge", 0.82, h=0.74),
                  "c": P("eel_lunge", 0.45, h=0.86)},
    "f2_ren_dash": {"kind": "dash", "bg": "inn", "light": "lamp", "a": P("ren_dash", 0.15, h=0.85), "x1": 0.6},
    "f2_ren_dash2": {"kind": "dash", "bg": "inn", "light": "lamp", "a": P("ren_dash", 0.85, h=0.85, flip=True), "x1": 0.35},
    "f2_hit1": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("ren_dash", 0.38), "b": P("diver_fly", 0.62), "push": 0.3, "spin": 15},
    "f2_hit2": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("ren_tap", 0.4), "b": P("diver_fly", 0.62), "push": 0.3, "spin": 20},
    "f2_hit3": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("ren_dash", 0.62, flip=True), "b": P("diver_fly", 0.38, flip=True),
                "push": -0.3, "spin": -20},
    "f2_diver_fly": {"kind": "dash", "bg": "inn", "light": "lamp", "a": P("diver_fly", 0.5, h=0.8), "x1": 1.1, "spin": 40},
    "f2_water_whip": {"kind": "pose", "bg": "inn", "light": "rain", "a": P("eel_lunge", 0.6, h=0.9), "water": True},
    "f2_tao_palm": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("tao_palm", 0.62, flip=False), "b": P("diver_fly", 0.36, flip=True),
                    "push": -0.35, "spin": -25, "qi": (0.3, 1.0, 0.6)},
    "f2_lan_kick": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("lan_kick", 0.62), "b": P("diver_fly", 0.34, flip=True),
                    "push": -0.35, "spin": -30, "qi": (1.0, 0.35, 0.2)},
    "f2_eel_lunge": {"kind": "dash", "bg": "inn", "light": "rain", "a": P("eel_lunge", 0.85, h=0.9), "x1": 0.45, "water": True},
    "f2_eel_grab": {"kind": "pose", "bg": "inn", "light": "rain", "a": P("eel_lunge", 0.55, h=1.0), "water": True, "zoom": 1.2},
    "f2_ren_snuff": {"kind": "pose", "bg": "inn", "light": "lamp", "a": P("ren_snuff", 0.42, h=0.95), "qi": (1.0, 0.7, 0.3), "zoom": 1.15},
    "f2_snuff_hit": {"kind": "hit", "bg": "inn", "light": "lamp", "a": P("ren_snuff", 0.36), "b": P("eel_lunge", 0.64), "push": 0.08,
                     "qi": (1.0, 0.7, 0.3)},
    "f2_eel_drop": {"kind": "pose", "bg": "inn", "light": "rain", "a": P("eel_down", 0.5, y=1.0, h=0.6)},
    "f2_eel_escape": {"kind": "insert", "bg": "inn_ext", "light": "rain"},
    "t_exchange": {"kind": "clash", "bg": "arena", "a": P("tao_palm", 0.25, flip=True), "b": P("zhaopin_stand", 0.75)},
    "t_tao_fall": {"kind": "hit", "bg": "arena", "a": P("zhaopin_stand", 0.65), "b": P("tao_palm", 0.38, flip=True), "push": -0.15, "spin": -15},
    "f3_xn_dash": {"kind": "dash", "bg": "arena", "a": P("xn_lunge", 0.9, h=0.85), "x1": 0.5},
    "f3_xn_dash2": {"kind": "dash", "bg": "arena", "a": P("xn_lunge", 0.1, h=0.85, flip=True), "x1": 0.55},
    "f3_clash1": {"kind": "clash", "bg": "arena", "a": P("ren_tap", 0.2), "b": P("xn_slash", 0.8)},
    "f3_clash2": {"kind": "clash", "bg": "arena", "a": P("ren_dash", 0.2), "b": P("xn_lunge", 0.8)},
    "f3_clash3": {"kind": "clash", "bg": "arena", "a": P("ren_tap", 0.22), "b": P("xn_slash", 0.78), "zoom": 1.2},
    "f3_clash4": {"kind": "clash", "bg": "arena", "a": P("ren_dash", 0.2), "b": P("xn_slash", 0.8), "zoom": 1.1},
    "f3_clash5": {"kind": "clash", "bg": "arena", "a": P("ren_tap", 0.2), "b": P("xn_lunge", 0.8), "zoom": 1.25},
    "f3_clash6": {"kind": "clash", "bg": "arena", "a": P("ren_dash", 0.22), "b": P("xn_slash", 0.78)},
    "f3_clash7": {"kind": "clash", "bg": "arena", "a": P("ren_tap", 0.2), "b": P("xn_lunge", 0.8), "zoom": 1.15},
    "f3_clash8": {"kind": "clash", "bg": "arena", "a": P("ren_dash", 0.2), "b": P("xn_slash", 0.8), "zoom": 1.3},
    "f3_ren_wick": {"kind": "dash", "bg": "arena", "a": P("ren_dodge", 0.3, h=0.85), "x1": 0.55, "b": P("xn_stance", 0.75, h=0.8)},
    "f3_xn_cut1": {"kind": "dash", "bg": "arena", "a": P("xn_slash", 0.85, h=0.85), "x1": 0.3},
    "f3_xn_cut2": {"kind": "dash", "bg": "arena", "a": P("xn_slash", 0.15, h=0.85, flip=True), "x1": 0.7},
    "f3_ren_dash": {"kind": "dash", "bg": "arena", "a": P("ren_dash", 0.1, h=0.85), "x1": 0.5},
    "f3_ren_snuff": {"kind": "pose", "bg": "arena", "a": P("ren_snuff", 0.4, h=0.92), "b": P("xn_slash", 0.72, h=0.85), "qi": (1.0, 0.7, 0.3)},
    "f3_snuff_miss": {"kind": "hit", "bg": "arena", "a": P("ren_snuff", 0.38), "b": P("xn_stance", 0.64), "push": 0.0, "qi": (1.0, 0.85, 0.5),
                      "miss": True},
    "f3_ren_jump": {"kind": "dash", "bg": "arena", "a": P("ren_jump", 0.3, y=1.0, h=0.8), "x1": 0.45, "y1": 0.55},
    "f3_xn_jump": {"kind": "dash", "bg": "arena", "a": P("xn_jump", 0.75, y=1.0, h=0.8), "x1": 0.58, "y1": 0.55},
    "f3_air_clash": {"kind": "clash", "bg": "arena", "a": P("ren_jump", 0.25, y=0.6), "b": P("xn_jump", 0.75, y=0.6), "sky": True},
    "f3_land": {"kind": "pose", "bg": "arena", "a": P("ren_guard", 0.3, h=0.75), "b": P("xn_stance", 0.72, h=0.76), "land": True},
    "f3_ren_slide": {"kind": "dash", "bg": "arena", "a": P("ren_guard", 0.5, h=0.8), "x1": 0.22, "slide": True},
    "f3_xn_final": {"kind": "dash", "bg": "arena", "a": P("xn_lunge", 0.9, h=0.9), "x1": 0.55, "b": P("ren_still", 0.3, h=0.85)},
    "f3_kindle": {"kind": "pose", "bg": "arena", "a": P("ren_catch", 0.5, h=0.95), "qi": (1.0, 0.7, 0.3), "lamps": True, "zoom": 1.1},
    "f3_catch": {"kind": "clash", "bg": "arena", "a": P("ren_catch", 0.3), "b": P("xn_lunge", 0.72), "stop": 0.62, "qi": (1.0, 0.7, 0.3)},
    "f3_catch_hold": {"kind": "pose", "bg": "arena", "a": P("ren_catch", 0.4, h=1.15, y=1.18), "b": P("xn_lunge", 0.66, h=1.15, y=1.18),
                      "qi": (1.0, 0.7, 0.3), "zoom": 1.1},
    "f3_snuff_hit": {"kind": "hit", "bg": "arena", "a": P("ren_snuff", 0.4), "b": P("xn_out", 0.62), "push": 0.06, "qi": (1.0, 0.7, 0.3)},
    "f3_abacus_burst": {"kind": "insert", "bg": "arena", "img": "ins_abacus", "beads": True},
    "f3_xn_step": {"kind": "dash", "bg": "arena", "a": P("xn_out", 0.55, h=0.85), "x1": 0.78, "slide": True},
}
INSERT_MAP = {"ins_letter": "ins_letter", "ins_lamp_out": "ins_lamp_out", "ins_black_bead": "ins_black_bead", "ins_coin": "ins_coin",
              "t_handshake": "t_handshake", "k_window": "k_window", "f2_eel_escape": None}
LEDGER = {"ins_ledger": "page", "ins_ledger_rows": "rows", "ins_ledger_debtor": "debtor"}
