"""Shot list → script/shots.json (AI images) and script/views.json (script keys → image + framing).

img(key, prompt, seed, ref=None, scale=0.35)      AI key frame (1344x768)
view(key, src, cx, cy, z, flip=False, grade=None) framing of an AI frame (center in 0..1, zoom >= 1)
prog(key, kind, **kw)                              programmatic frame (title, endcard, talisman, ember, black...)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMGS, VIEWS = {}, {}
_seed = [100]


def img(key, prompt, ref=None, scale=0.35, seed=None, neg=""):
    _seed[0] += 1
    IMGS[key] = {"prompt": prompt, "seed": seed or _seed[0] * 7, "ref": ref, "scale": scale, "neg": neg}
    VIEWS.setdefault(key, {"src": key, "cx": 0.5, "cy": 0.5, "z": 1.0})


def view(key, src, cx=0.5, cy=0.5, z=1.6, flip=False, grade=None):
    VIEWS[key] = {"src": src, "cx": cx, "cy": cy, "z": z, "flip": flip, "grade": grade}


def prog(key, kind, **kw):
    VIEWS[key] = {"prog": kind, **kw}


N1 = "multiple girls, multiple boys"   # negative for solo shots

# ── S01 hook
img("h_lamps", "no humans, hundreds of small clay oil lamps with tiny candle flames on wooden shelves, flooded dark hall, "
    "black water reflections, smoke, night", seed=4242)
view("h_lamp_drown", "h_lamps", 0.55, 0.62, 1.9)
img("h_altar", "2boys, tiny figures on a round stone altar in a stormy black sea, giant full moon, huge waves, rain, "
    "lightning, wide shot, epic scale")
img("h_yanshu", "{yanshu}, standing in rain, black sea behind, giant moon, silver light, looking down, cowboy shot, "
    "night, dramatic", ref="yanshu", neg=N1)
view("h_yanshu_close", "h_yanshu", 0.5, 0.33, 1.9)
img("h_oldren", "{oldren}, kneeling on wet stone altar, rain, blood, glaring up, white flame in clenched hand, night", ref="oldren", neg=N1)
view("h_oldren_glow", "h_oldren", 0.5, 0.42, 1.7)
img("h_nova", "no humans, blinding white and amber explosion of light on a stone altar over a black sea, shockwave, "
    "rain evaporating, god rays, epic")
view("h_after", "h_nova", 0.5, 0.5, 1.25, grade="whiteout")

# ── S03 wake
img("w_floor", "{ren}, lying on wooden floor, eyes open, holding a cloth rag, surrounded by oil lamps, dawn light, "
    "from above", ref="ren")
view("w_hands", "w_floor", 0.5, 0.6, 2.0)
img("w_reflect", "{ren}, close-up, looking down into a bronze basin of water, shocked, trembling, dawn light, "
    "from side", ref="ren", neg="2boys, multiple boys, twins, mirror", seed=9191)
img("w_hall", "no humans, scenery, indoors, ancient chinese hall, many candles, rows of candles on tiered wooden shelves, "
    "candlelight, dawn light rays, symmetrical")
view("w_rules", "w_hall", 0.5, 0.5, 1.3, grade="dark")
img("w_ren_look", "{ren}, sitting up on floor, looking up in shock, warm golden glow on face, candles behind, "
    "dawn, upper body", ref="ren", neg=N1)
view("w_eye", "w_ren_look", 0.52, 0.3, 3.2)
view("w_ren_window", "w_ren_look", 0.4, 0.45, 1.15)
view("w_window_close", "w_ren_look", 0.5, 0.35, 2.0)
img("w_ren_side", "{ren}, standing in a hall of candles, profile, side view, calm serious face, warm lamplight, "
    "dawn, upper body", ref="ren", neg=N1)

# ── S04 Lan
img("l_lan_door", "{lan}, standing in open sliding door, hands on hips, backlit by morning sun, "
    "annoyed, full body", ref="lan", neg=N1)
view("l_door", "l_lan_door", 0.5, 0.5, 1.0, grade="dark")
view("l_lan_puzzled", "l_lan_door", 0.5, 0.28, 2.3)
img("l_ren_frozen", "{ren}, close-up, tears welling in eyes, trembling lips, stunned, morning light, lamps blurred "
    "behind", ref="ren", neg=N1)
view("l_rag", "w_floor", 0.5, 0.62, 2.4)
img("l_hug", "{lan}, hug, being hugged by a black-haired boy seen from behind, surprised, wide eyes, upper body, "
    "morning light", ref="lan", scale=0.3, seed=5151, neg="multiple girls")
img("l_lan_smile", "{lan}, smiling warmly, ruffling hair of someone off screen, morning light, upper body, "
    "hall of candles", ref="lan", neg=N1)
img("l_flash_ditch", "1woman, 1boy, small child crying in the rain in a muddy ditch, tall woman with long crimson "
    "ponytail and red hanfu holding a red umbrella over him, night, rain", ref="lan", scale=0.25, seed=5252)
img("l_cup", "no humans, close-up of a small porcelain wine cup filled with red wine on a lavish banquet table, "
    "candles, gold, ominous shadows")
img("j_burst", "{jun}, bursting through a sliding door, panicking, paper talismans flying, motion blur, dynamic angle",
    ref="jun", neg=N1)
img("j_sheepish", "{jun}, sheepish grin, scratching back of head, sweat drop, standing in hall of candles, "
    "upper body, morning", ref="jun", neg=N1)
view("l_sword_grip", "f_lan", 0.6, 0.35, 2.0)

# ── S05 gate
img("f_gate", "no humans, grand mountain sect gate, stone stairs, wooden pillars, crowd of disciples in grey, "
    "white silk banners, spring day, petals, wide shot", neg="")
view("f_crowd", "f_gate", 0.5, 0.62, 1.6)
img("f_feng", "{feng}, standing at mountain gate, white feather cloak blowing, holding scroll, looking down, "
    "servants behind, day, cowboy shot", ref="feng", neg=N1)
view("f_feng_close", "f_feng", 0.5, 0.3, 2.0)
view("f_feng_scroll", "f_feng", 0.55, 0.5, 1.4)
img("f_feng_laugh", "{feng}, laughing mockingly, hand on face, head tilted back, day, upper body, petals", ref="feng", neg=N1)
img("f_lan", "{lan}, standing stern, arms crossed, cold glare, sect courtyard, day, cowboy shot", ref="lan", neg=N1)
view("f_lan_hand", "f_lan", 0.62, 0.3, 2.4)
img("f_tao", "{tao}, bowing politely with fists together, gentle smile, sect courtyard, day, upper body", ref="tao", neg=N1)
img("f_ren_step", "{ren}, stepping forward out of a crowd, calm cold eyes, wind in hair, courtyard, day, cowboy shot",
    ref="ren", neg=N1)
view("f_ren_close", "f_ren_step", 0.5, 0.3, 2.0)

# ── S06 fight 1
img("x_feng_wings", "{feng}, leaping into the air, huge wings of white steel wind qi spreading behind him, palm strike, "
    "dynamic angle, day", ref="feng", neg=N1)
view("x_feng_dive", "x_feng_wings", 0.5, 0.45, 1.7)
view("x_feng_wings2", "x_feng_wings", 0.5, 0.5, 1.2, flip=True)
img("x_ren_pillar", "{ren}, slammed against a cracked wooden pillar, blood from mouth, debris, wind, pain, day",
    ref="ren", neg=N1)
view("x_hit", "x_ren_pillar", 0.5, 0.45, 1.5, grade="impact")
view("x_dantian", "x_ren_pillar", 0.5, 0.6, 1.8, grade="xray")
img("x_jun", "{jun}, in a crowd, screaming, hands on head, shocked, day, upper body", ref="jun", neg=N1)
img("x_memory", "{feng}, kneeling in tournament arena, injured bleeding leg, crowd, defeat, sepia, flashback",
    ref="feng", neg=N1)
view("x_foot", "x_memory", 0.5, 0.78, 2.4)
img("x_ren_wipe", "{ren}, wiping blood from lip with thumb, cold half-lidded eyes, slight smirk, wind, day, upper body",
    ref="ren", neg=N1)
view("x_ren_wrist", "x_ren_wipe", 0.5, 0.55, 1.4)
img("x_feng_freeze", "{feng}, close-up, eyes wide in shock, sweat, gritted teeth, rage, day", ref="feng", neg=N1)
img("x_wickstep", "{ren}, sidestepping a strike, amber afterimages of himself, pale amber flame trails, speed lines, "
    "dynamic pose, day", ref="ren", neg=N1)
img("x_snuff", "close-up of two fingers pinching a wrist, bright amber and blue spark, white wind qi shattering, "
    "dynamic, impact")
img("x_trough", "{feng}, falling face first into a wooden water trough, huge splash, white feather cloak, comedic, day",
    ref="feng", neg=N1)
img("x_letter", "no humans, opened letter on muddy stone ground, red wax seal, golden coin emblem, scattered petals, "
    "close-up")
img("x_feng_bow", "{feng}, bowing deeply, soaked and muddy, humiliated, trembling, dripping hair, day", ref="feng", neg=N1)
view("x_crowd", "f_gate", 0.35, 0.6, 1.8)
view("x_lan_smirk", "f_lan", 0.5, 0.28, 2.0)

# ── S06b carriage
img("fb_feng", "{feng}, sitting in a dark carriage, muddy face, cold furious eyes, holding a letter, dim light", ref="feng", neg=N1)
view("fb_feng_close", "fb_feng", 0.5, 0.32, 1.9)
img("fb_carriage", "no humans, ornate white carriage with silver crane banners on a mountain road at dusk, wide shot")

# ── S07 bandages / names
img("b_bandage", "{lan}, sitting, wrapping a bandage around a boy's wrist, focused gentle face, the boy's "
    "grey sleeve, afternoon light, room", ref="lan", scale=0.3, seed=5353, neg="multiple girls")
view("b_lan_look", "b_bandage", 0.35, 0.35, 1.9)
view("b_hands", "b_bandage", 0.5, 0.65, 2.0)
img("b_ren_down", "{ren}, sitting, looking down, quiet sad smile, bandaged wrist, afternoon light, room, upper body",
    ref="ren", neg=N1)
view("b_lan_smile", "l_lan_smile", 0.5, 0.4, 1.3)
img("n_rows", "{ren}, from behind, walking slowly between tall shelves of oil lamps, hall, afternoon light rays, dust",
    ref="ren", neg=N1)
img("n_lamp_close", "no humans, close-up, row of small candles in clay dishes, paper tags, candlelight, warm, "
    "depth of field")
img("n_girl", "1girl, little girl, peeking out from behind large wooden rice barrels, ancient chinese kitchen, clay stove, "
    "frightened eyes, night, lamplight", neg="multiple girls, sink, faucet, modern", seed=6161)

# ── S08 Tao / quests
img("t_tao_door", "{tao}, standing in doorway holding a bowl of medicine, gentle smile, sunset light, upper body",
    ref="tao", neg=N1)
view("t_tao_bowl", "t_tao_door", 0.5, 0.55, 1.6)
view("t_tao_smile", "t_tao_door", 0.5, 0.3, 2.0)
view("t_tao_lamp", "t_tao_door", 0.5, 0.45, 1.2)
img("t_glove_hand", "close-up, black leather gloved hand held out palm up, white and teal sleeve, sunset light",
    neg="")
view("t_key", "t_glove_hand", 0.5, 0.5, 1.5)
img("t_ren_window", "{ren}, sitting on a bed, looking at glowing amber light in front of him, dusk, room, bandaged wrist",
    ref="ren", neg=N1)
view("t_ren_eyes", "t_ren_window", 0.5, 0.3, 2.6)
img("t_well", "no humans, ancient stone well in a moonlit courtyard, full moon reflected in water, mist, night, "
    "chinese sect buildings")
view("y_well", "t_well", 0.5, 0.55, 1.2)

# ── S09 roof
img("r_jun_talisman", "{jun}, on a tiled roof at night, proudly holding up a yellow paper talisman, grin, moon, "
    "upper body", ref="jun", neg=N1)
prog("r_talisman", "talisman")
img("r_wide", "2boys, from behind, two boys sitting on a curved tiled roof, one with black hair, one with brown "
    "hair and red headband, giant full moon, night, wide shot", seed=5454)
img("r_ren_moon", "{ren}, sitting on a roof at night, looking at the moon, profile, moonlight, upper body", ref="ren",
    neg=N1)
img("r_jun_moon", "{jun}, lying on a tiled roof, hands behind head, looking at stars, dreamy smile, night", ref="jun",
    neg=N1)
view("k_jun_zero", "r_jun_moon", 0.5, 0.4, 1.3, grade="cold")

# ── S10 Yin Yu
img("y_yinyu", "{yinyu}, sitting on the rim of an ancient stone well, swinging legs, moonlight, mist, night",
    ref="yinyu", neg=N1)
img("y_yinyu_close", "{yinyu}, close-up, fox mask, glowing violet eyes, head tilt, moonlight, mist", ref="yinyu", neg=N1)
img("y_ren", "{ren}, standing in a misty courtyard at night, wary, guarded stance, moonlight, upper body", ref="ren", neg=N1)
view("y_empty", "t_well", 0.5, 0.5, 1.4, grade="violet")
img("y_rope", "{ren}, tying a rope, looking down into a deep stone well, moonlight, night", ref="ren", neg=N1)

# ── S11 the well
img("e_descend", "{ren}, climbing down a rope in a deep narrow stone shaft, holding a small oil lamp, darkness, "
    "from above", ref="ren", neg=N1)
img("e_cave", "no humans, underground grotto with dark water, ancient stone altar with a glowing lamp and a scroll, "
    "old oil lamps on cave walls, caustics")
view("e_scroll", "e_cave", 0.5, 0.45, 2.2)
view("e_ripple", "e_cave", 0.5, 0.8, 1.8, grade="dark")
view("e_wall_lamps", "e_cave", 0.2, 0.4, 2.0)
img("e_eel_rise", "{eel}, rising from black water, black cloth mask, glaring eyes, silver foam, dark cave", ref="eel",
    neg=N1)
view("e_eel_close", "e_eel_rise", 0.5, 0.33, 1.9)
view("e_eel_surface", "e_eel_rise", 0.5, 0.45, 1.4, grade="fire")
img("e_ren_stance", "{ren}, fighting stance, knee-deep in dark water, cave, small lamp light, determined", ref="ren", neg=N1)
img("e_undertow", "1boy, black water tendrils wrapping around a teenage boy with black hair, dragging him down, "
    "silver foam, dark cave, splash")
view("e_eel_strike", "e_undertow", 0.4, 0.5, 1.4)
view("e_drag", "e_undertow", 0.5, 0.6, 1.8)
img("e_underwater", "{ren}, underwater, holding breath, bubbles, dark water, faint light above, desperate", ref="ren",
    neg=N1)
view("e_hold", "e_underwater", 0.5, 0.4, 1.6)
view("e_reach", "e_underwater", 0.6, 0.5, 1.4, flip=True)
img("e_oil", "no humans, golden oil film spreading across dark still water in a cave, glowing iridescent, reflections")
view("e_smash", "e_oil", 0.5, 0.5, 1.5, grade="impact")
img("e_ren_lamp", "{ren}, holding a small burning oil lamp above dark water, face lit from below, cold eyes, cave, wet",
    ref="ren", neg=N1)
view("e_snuff", "e_ren_lamp", 0.5, 0.4, 2.0, grade="fire")
img("e_fire", "no humans, entire surface of underground water bursting into flames, fire on water, cave lit orange, "
    "explosion")
view("e_eel_burn", "e_fire", 0.4, 0.5, 1.7)
view("e_flee", "e_fire", 0.7, 0.6, 1.6, grade="dark")
img("e_grab", "{ren}, soaked, grabbing an ancient scroll from a stone altar, firelight, panting, cave", ref="ren", neg=N1)
view("e_ren_head", "e_grab", 0.5, 0.3, 2.0)
prog("e_burn", "burning_page", text="YEAR 22")
prog("e_ember", "ember")

# ── S12 villain
img("v_temple", "no humans, vast dark temple with a floor of black water, huge round window with silver moon, "
    "pillars, mist, symmetrical, ominous")
img("v_eel_kneel", "{eel}, kneeling on black water floor, burned, bowing head, dark temple, silver moonlight", ref="eel",
    neg=N1)
img("v_yanshu", "{yanshu}, sitting on a throne above black water, chin on hand, moonlight behind, dark temple, "
    "calm", ref="yanshu", neg=N1)
view("v_yanshu_close", "v_yanshu", 0.5, 0.3, 2.0)
img("v_wushen", "{wushen}, standing in a dark temple, oar on shoulder, rain cape dripping, silver moonlight, "
    "cowboy shot", ref="wushen", neg=N1)
view("v_wushen_close", "v_wushen", 0.5, 0.28, 2.1)
view("v_wushen_turn", "v_wushen", 0.5, 0.5, 1.2, flip=True, grade="dark")
img("v_moon_eye", "extreme close-up of a calm grey eye with white eyelashes, full moon reflected in the iris, "
    "silver light")

# ── S13 zero
img("k_climb", "{ren}, climbing out of a stone well at night, soaked, scroll in mouth, moonlight, grinning", ref="ren",
    neg=N1)
img("k_tao", "{tao}, walking in a night corridor with paper lanterns, gentle smile, shadows", ref="tao", neg=N1)
view("k_corridor", "k_tao", 0.5, 0.5, 1.0, grade="dark")
view("k_tao_back", "k_tao", 0.5, 0.5, 1.15, flip=True, grade="dark")
view("k_ren", "y_ren", 0.5, 0.35, 1.5)
img("k_glove", "solo focus, close-up of a hand, black leather glove, water droplets dripping from gloved fingertips, "
    "teal sleeve cuff, dry stone floor, night, lantern light", neg="legs, feet, pants", seed=6262)
img("k_flicker", "no humans, scenery, indoors, dark chinese hall at night, many candles on shelves, flickering candlelight, wind, ominous")
view("k_lamps_zero", "k_flicker", 0.5, 0.5, 1.4, grade="cold")
img("k_ren_realize", "{ren}, horrified, eyes wide, lit by flickering lamps from below, night, close-up", ref="ren", neg=N1)
img("k_ren_run", "{ren}, running through a night corridor, motion blur, urgent, lanterns", ref="ren", neg=N1)
img("k_lan_wake", "{lan}, opening a door at night, white sleeping robe, sword in hand, crimson hair down, alarmed",
    ref="lan", neg=N1)
view("k_bell", "k_flicker", 0.5, 0.3, 1.6, grade="red")

# ── S14 Drowning Night
img("d_flood", "no humans, black sea water with silver foam rushing up long stone mountain stairs, night, rain, "
    "temple above, apocalyptic")
view("w3_recede", "d_flood", 0.5, 0.5, 1.2, grade="dawn")
img("d_cultists", "6+boys, cultists in black robes and silver crescent masks rising out of black water, rain, night, "
    "eerie")
img("d_lan", "{lan}, standing on courtyard stairs in rain, sword drawn, crimson aura, fierce, night", ref="lan", neg=N1)
view("d_lan_hero", "d_lan", 0.5, 0.35, 1.5)
img("d_jun_kids", "{jun}, leading a group of small children through rain at night, scared, bell tower behind",
    ref="jun", neg="")
view("d_bell_jun", "d_jun_kids", 0.4, 0.35, 1.8)
img("d_lan_dive", "{lan}, leaping high, diving sword strike, crimson kite-shaped qi wings, rain, night, dynamic angle",
    ref="lan", neg=N1)
img("d_lan_slash", "no humans, giant crimson sword arc slicing a wall of black water in half, rain, night, sparks, "
    "explosion")
img("d_wushen", "{wushen}, swinging a giant wooden oar, black water and silver foam, rain, night, dynamic", ref="wushen",
    neg=N1)
view("d_oar", "d_wushen", 0.6, 0.4, 1.8)
view("d_lan_hit", "d_wushen", 0.5, 0.5, 1.3, grade="impact")
img("d_ren_scream", "{ren}, screaming, reaching out, rain, night, anguish, upper body", ref="ren", neg=N1)
img("d_lan_down", "{lan}, lying in rubble of a broken stone pillar, wounded, blood, rain, night, gritting teeth",
    ref="lan", neg=N1)
view("d_pillar", "d_lan_down", 0.5, 0.4, 1.3, grade="impact")
img("d_hall_door", "{wushen}, from behind, walking toward huge doors of a lamp hall, black water following him, rain, "
    "night", ref="wushen", neg=N1)

# ── S15 the Ferryman
img("w3_enter", "{wushen}, standing in the doorway of a hall of lamps, dripping water, oar on shoulder, sad eyes, night",
    ref="wushen", neg=N1)
view("w3_bow", "w3_enter", 0.5, 0.35, 1.6)
view("w3_call", "w3_enter", 0.5, 0.5, 1.2, flip=True)
img("w3_ren_stance", "{ren}, fighting stance in a hall of candles, low angle, bandaged wrist, determined glare, night",
    ref="ren", neg=N1)
view("d_ren_doorway", "w3_ren_stance", 0.5, 0.5, 1.0)
view("w3_ren_rise", "w3_ren_stance", 0.5, 0.35, 1.7)
img("w3_lowtide", "no humans, wave of black water with silver foam sweeping across the floor of a hall of lamps, "
    "lamps toppling, night")
img("w3_dodge", "{ren}, leaping across the top of tall lamp shelves, dynamic, flames trailing, night, hall", ref="ren",
    neg=N1)
view("w3_wickstep", "w3_dodge", 0.5, 0.5, 1.3, flip=True)
img("w3_smash", "giant wooden oar smashing through wooden shelves, oil lamps flying, splinters, black water, night, "
    "impact", neg="")
view("w3_backhand", "w3_smash", 0.5, 0.5, 1.4, grade="impact")
view("w3_swat", "w3_smash", 0.4, 0.4, 1.6, grade="impact")
img("w3_lamps_out", "no humans, close-up, row of candles extinguished by dark water, smoke trails, dark hall, sad")
img("w3_wushen_close", "{wushen}, close-up, sad tired eyes, water dripping from hair, dim lamplight", ref="wushen", neg=N1)
view("w3_eyes", "w3_wushen_close", 0.5, 0.38, 2.0)
img("w3_ren_wall", "{ren}, collapsed against broken lamp shelves, coughing blood, wet, night, defiant smile",
    ref="ren", neg=N1)
view("w3_ren_blood", "w3_ren_wall", 0.5, 0.33, 1.8)
img("w3_blind", "{wushen}, eyes turned blank white, blind, black water falling around him, silver foam, night",
    ref="wushen", neg=N1)
view("w3_memory", "w3_blind", 0.5, 0.45, 1.2, grade="sepia")
img("w3_charge", "{wushen}, raising giant oar overhead, enormous spiral of black water and silver foam, hall "
    "shaking, night", ref="wushen", neg=N1)
img("w3_jun_run", "{jun}, running through a doorway, holding up a yellow paper talisman, screaming, brave, night",
    ref="jun", neg=N1)
img("w3_jun_slap", "{jun}, slapping a yellow paper talisman onto a giant wooden oar, eyes shut, night, hall",
    ref="jun", neg=N1)
view("w3_confused", "w3_jun_slap", 0.6, 0.4, 1.5)
prog("w3_duck", "talisman", oar=True)
img("w3_lastcross", "no humans, colossal blade of black water slicing a hall of lamps in half, floor splitting, "
    "explosion of water, night, epic")
view("w3_split", "w3_lastcross", 0.5, 0.65, 1.6)
view("w3_slide", "w3_lastcross", 0.3, 0.6, 1.8, flip=True)
img("w3_kindle", "{ren}, raising one palm, hundreds of lamp flames streaming toward his hand like rivers of fire, "
    "hall of lamps, night", ref="ren", neg=N1)
view("w3_palm", "w3_kindle", 0.5, 0.4, 1.6)
view("w3_stream", "w3_kindle", 0.3, 0.5, 1.5)
img("w3_arm", "{ren}, arm engulfed in amber and blue fire, glowing veins, gritted teeth, pain, night, close-up",
    ref="ren", neg=N1)
img("w3_strike", "{ren}, lunging, two fingers striking the center of a giant wooden oar, amber blue shockwave, "
    "cracks, night", ref="ren", neg=N1)
view("w3_snuff", "w3_strike", 0.5, 0.5, 1.5, grade="impact")
img("w3_standoff", "{ren}, palm pressed against the chest of a kneeling grey-haired man in a straw rain cape, "
    "steam, hall of candles, night", ref="ren", scale=0.3, seed=5555)
view("w3_collapse", "w3_standoff", 0.5, 0.5, 1.15, grade="dark")
img("w3_lamp_lift", "{ren}, holding up a small clay oil lamp in both hands, soft flame lighting his face, quiet, "
    "hall, night", ref="ren", neg=N1)
view("w3_ren_close", "w3_lamp_lift", 0.5, 0.35, 1.7)
img("w3_kneel", "{wushen}, kneeling, oar lying on the floor, head bowed, water dripping, hall of lamps, night",
    ref="wushen", neg=N1)
view("w3_shock", "w3_kneel", 0.5, 0.3, 1.9)
img("w3_collapse_ren", "{jun}, catching a collapsing black-haired boy in his arms, grinning, tired, dawn "
    "light, candlelit hall", ref="jun", scale=0.3, seed=5656)

# ── S16 aftermath
img("a_dawn", "no humans, mountain sect at dawn after a battle, broken pillars, wet stones, smoke, soft golden light")
view("a_hall", "w_hall", 0.5, 0.55, 1.15, grade="dawn")
img("a_jun", "{jun}, bandaged head, lying in infirmary bed, weak grin, thumbs up, morning", ref="jun", neg=N1)
img("a_lan_bed", "{lan}, lying in bed, bandaged, pale, eyes half open, faint smile, morning light", ref="lan", neg=N1)
img("a_bedside", "{ren}, sitting at a bedside, head bowed, right arm bandaged and burned black, morning light",
    ref="ren", neg=N1)
view("a_arm", "a_bedside", 0.6, 0.6, 1.8)
img("a_letter", "close-up, hands holding a red envelope with golden crane emblem, morning light", neg="")
view("a_yinyu", "y_yinyu", 0.5, 0.45, 1.25, grade="dawn")
img("a_ren_freeze", "{ren}, eyes wide, frozen, shocked, glitching red light on face, close-up", ref="ren", neg=N1)

# ── S17 cliffhanger
view("c_walk", "n_rows", 0.5, 0.5, 1.1, grade="dawn")
img("c_plinth", "no humans, scenery, indoors, end of a long candlelit hall, a single candle on an empty stone pedestal, "
    "light rays, dust, mysterious")
img("c_newlamp", "no humans, close-up, single small candle in a clay dish, paper tag tied on, candlelight, dark "
    "background, still life")
view("c_label", "c_newlamp", 0.5, 0.65, 1.8)
img("c_face", "{ren}, face lit from below by a small flame, shocked, dark background, close-up", ref="ren", neg=N1)
img("c_flame", "no humans, macro close-up of a single lamp flame, amber with blue core, black background, smoke")

prog("title", "title")
prog("black", "black")
prog("endcard", "endcard")
prog("h_oldren_white", "black")

if __name__ == "__main__":
    (HERE / "shots.json").write_text(json.dumps(IMGS, indent=1))
    (HERE / "views.json").write_text(json.dumps(VIEWS, indent=1))
    d = json.loads((HERE / "script.json").read_text())
    used = {l["v"] for l in d["lines"]}
    missing = sorted(used - set(VIEWS))
    print("images:", len(IMGS), "views:", len(VIEWS), "missing:", missing)
