"""Episode 2 shot list → script/ep2/shots.json (new AI images) and views.json (script keys → image + framing).
Views may point at Episode 1 images (shared build/shots).  Character shots first, no-human shots last
(the no-human ones are also candidates for Hugging Face Z-Image while the local batch works on characters).

img(key, prompt, ref=None, scale=0.35, seed=None, neg="", z=None)   z = natural-language prompt for Z-Image
view(key, src, cx, cy, z, flip=False, grade=None)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP1 = json.loads((HERE.parent / "shots.json").read_text())
IMGS, VIEWS, ZP = {}, {}, {}
_seed = [700]
N1 = "multiple girls, multiple boys"
ZS = "Anime screencap, Chinese donghua wuxia style, cel shading, cinematic lighting. "


def img(key, prompt, ref=None, scale=0.35, seed=None, neg=N1, z=None):
    _seed[0] += 1
    IMGS[key] = {"prompt": prompt, "seed": seed or _seed[0] * 7, "ref": ref, "scale": scale if ref else 0, "neg": neg}
    VIEWS.setdefault(key, {"src": key, "cx": 0.5, "cy": 0.5, "z": 1.0})
    if z:
        ZP[key] = ZS + z


def view(key, src, cx=0.5, cy=0.5, z=1.0, flip=False, grade=None):
    VIEWS[key] = {"src": src, "cx": cx, "cy": cy, "z": z, "flip": flip, "grade": grade}


def prog(key, kind, **kw):
    VIEWS[key] = {"prog": kind, **kw}


# ═════════════ character shots (local SDXL + IP-Adapter) ═════════════
# S13 / hook — the Drowned Bride
img("mb_bride_rise", "{moling}, rising out of black water in a dark hall full of candles, veil floating, night, eerie, "
    "wide shot, mist", ref="moling", seed=9131,
    neg=N1 + ", thighs, side slit, cleavage, china dress, bare shoulders, off shoulder, bare legs")
img("mb_bride", "{moling}, standing in ankle-deep black water among candles, looking at viewer, eerie, cowboy shot, "
    "night, mist", ref="moling", neg=N1 + ", thighs, side slit, cleavage, china dress, bare shoulders, off shoulder, bare legs", seed=9121)
img("mb_bride_close", "{moling}, close-up, face, wet hair stuck to cheeks, water droplets, empty eyes, veil, "
    "candlelight, night", ref="moling")
img("mb_lift", "{moling}, from side, reaching a pale hand toward a candle on a shelf, the flame going out, smoke, "
    "dark hall, night", ref="moling")
img("mb_veil", "{moling}, upper body, arm outstretched, a long whip of black water lashing out from her sleeve like a "
    "veil, splash, dynamic, motion blur, night, dark hall", ref="moling",
    neg=N1 + ", thighs, side slit, cleavage, china dress, weapon, sword, bare shoulders, off shoulder", seed=9222)
img("mb_bride_kneel", "{moling}, kneeling in shallow water, long skirt spread on the water, veil fallen, crying, "
    "tears, sad, candlelight, night", ref="moling", neg=N1 + ", thighs, side slit, cleavage, china dress", seed=9303)
img("mb_ren_lamp", "{ren}, night, dark hall, holding a small glowing clay oil lamp in both hands against his chest, "
    "black water around his feet, candles in the dark background, determined, dark blue lighting", ref="ren",
    neg=N1 + ", daylight, window, bright", seed=9404)
img("mb_wrap", "{ren}, wrapped in ribbons of black water like a bridal veil, struggling, bubbles, dark, night",
    ref="ren")
img("mb_ren_stand", "{ren}, soaked, standing up in a dark candlelit hall, right arm bandaged and burned black, "
    "determined glare, water dripping, night", ref="ren")
img("mb_ren_close", "{ren}, close-up, wet hair, quiet sad expression, candlelight on face, night", ref="ren")
img("mb_ward", "{ren}, surrounded by a sphere of amber flame with a blue core, black water swirling around, "
    "glowing, night, dynamic", ref="ren")
img("mb_ren_sleep", "{ren}, asleep sitting against a wooden pillar in a hall full of candles, night, peaceful",
    ref="ren")
img("mb_jun", "{jun}, bursting through a doorway carrying a big clay jar, shouting, night, dynamic", ref="jun")
img("mb_jun_throw", "{jun}, throwing handfuls of white salt in a wide arc, sparkling crystals, night, dark hall, "
    "dynamic", ref="jun")
img("mb_jun_sit", "{jun}, sitting on a wet stone floor, exhausted, leaning on a clay jar, weak grin, candlelight",
    ref="jun")
img("mb_wushen", "{wushen}, standing in a small wooden boat in a flooded doorway, holding a lantern and an oar, "
    "mist, night, calm", ref="wushen")
img("mb_wushen_bride", "{wushen}, offering his hand down to someone kneeling in water, gentle expression, lantern, "
    "mist, night", ref="wushen")
# S03 / S03b
img("r4_ren_face", "{ren}, kneeling in a candlelit hall, tears, devastated expression, dawn light, close-up",
    ref="ren")
# S04 — brooms (wordless)
img("wl_yard", "1woman, red hair, red robe, 3 little boys in grey robes in the foreground holding wooden brooms like "
    "swords, the woman demonstrating a sword stance behind them, sunny courtyard, petals, wide shot, from behind the "
    "children", ref="lan", scale=0.2, neg="solo", seed=9505)
img("wl_ren_door", "{ren}, leaning in a doorway, watching, soft sad smile, teary eyes, sunlight, petals", ref="ren")
img("wl_lan_laugh", "{lan}, laughing, bandages under robe, sunny courtyard, petals, cowboy shot", ref="lan")
img("wl_kid_bow", "{kid}, bowing seriously, holding a broom like a sword, sunny courtyard, petals", ref="kid")
# S05 — the Golden Ledger
img("gl_jin", "{jinhao}, standing arrogantly at a mountain sect gate, guards behind, holding a golden abacus, "
    "cowboy shot, day", ref="jinhao")
img("gl_jin_abacus", "{jinhao}, close-up, flicking golden abacus beads with one finger, smug smile, day",
    ref="jinhao")
img("gl_jin_close", "{jinhao}, close-up, face, sneering, narrow eyes, gold ornament glinting, day", ref="jinhao")
img("gl_jin_strike", "{jinhao}, thrusting a palm forward, dozens of glowing golden beads flying, furious, dynamic, "
    "motion blur, day", ref="jinhao")
img("gl_mud", "{jinhao}, sitting in a mud puddle, mud splattered on face and ruined brocade robe, golden beads "
    "scattered around, shocked, wide eyes, open mouth, humiliated, day", ref="jinhao",
    neg=N1 + ", smile, smug, grin", seed=9606)
img("gl_ren", "{ren}, calm stare, right arm bandaged and burned black, mountain sect gate, petals, day", ref="ren")
img("gl_ren_contract", "{ren}, holding open an old paper contract scroll, reading calmly, sect gate, day", ref="ren")
# S07 roof
img("rf_jun", "{jun}, sitting on a tiled roof at night, proudly holding up many paper drawings, grin, moon, "
    "fireflies", ref="jun")
# S10 — the sleeve (rain)
img("dl_ren", "{ren}, standing in heavy rain in a stone training yard, soaked, determined, bandaged arm, night "
    "sky grey", ref="ren")
img("dl_lan", "{lan}, standing in heavy rain, holding a sheathed sword in one hand, stern, soaked, training yard",
    ref="lan")
img("dl_ren_dash", "{ren}, dashing forward through rain, water splashing, dynamic, motion blur", ref="ren")
img("dl_tap", "{lan}, striking with a sheathed sword, rain, splash, dynamic, impact", ref="lan")
img("dl_ren_mud", "{ren}, lying on his back in a puddle on a stone training yard, heavy rain, wincing, soaked, grey "
    "sky, from above", ref="ren", neg=N1 + ", grass, sunny", seed=9707)
img("dl_ren_blood", "{ren}, split lip, blood, rain on face, bloody bandage, defiant glare, close-up", ref="ren")
img("dl_lan_hum", "{lan}, eyes half closed, calm, humming, rain on face, sword lowered, close-up", ref="lan")
img("dl_lan_shock", "{lan}, surprised, wide eyes, rain on face, close-up", ref="lan")
img("dl_lan_walk", "{lan}, from behind, walking away in the rain, sword on back, training yard", ref="lan")
# S10b — the town
img("ft_ren", "{ren}, in a crowded market street, looking up, bandaged arm, day", ref="ren")
img("ft_feng", "{feng}, riding a white horse, looking down with a sneer, market street, day, cowboy shot", ref="feng")
# S12b — the Red Kite
img("rk_lan", "{lan}, sitting on a tiled roof at night, moonlight, gentle sad smile, telling a story, fireflies",
    ref="lan")
# S14
img("cf_lan_carriage", "{lan}, standing beside a carriage at dawn, arms crossed, impatient, sword on back",
    ref="lan")

# ═════════════ no-human shots (Z-Image candidates, local fallback) ═════════════
img("mb_hall", "no humans, scenery, indoors, dark chinese hall of candles at night, shallow black water covering the "
    "floor, mist, reflections", neg="",
    z="No people. A vast dark Chinese hall at night lined with wooden shelves of hundreds of small candles; shallow black "
      "water covers the stone floor, reflecting the flames; drifting mist; ominous.")
img("mb_drain", "no humans, close-up, stone floor drain with black water bubbling up, candlelight reflections, night",
    neg="", z="No people. Close-up of an old stone floor drain in a candlelit hall at night; black water bubbles up out "
              "of it and spreads across the stones, reflecting candle flames.")
img("mb_douse", "no humans, a wave of black water crashing over a burst of orange flame, steam, night, dark hall",
    neg="", z="No people. A wave of black water with silver foam crashes over a burst of orange fire inside a dark hall at "
              "night; clouds of steam; dramatic action shot.")
img("mb_salt", "no humans, a line of white salt on wet stone floor, black water recoiling and hissing, steam, sparks",
    neg="", z="No people. A line of white salt crystals scattered across a wet stone floor; black water recoils from it, "
              "hissing, with steam and tiny silver sparks; night; dramatic close-up.")
img("mb_memory", "no humans, small lonely grave stone by a river at dusk, willow trees, mist", neg="",
    z="No people. A small lonely grave stone on a riverbank at dusk, weeping willow trees, a little wooden ferry pier, "
      "mist on the water, melancholy.")
img("mb_pin", "extreme close-up, silver crescent moon hairpin stuck in wet black hair, a fingertip touching it, bright "
    "amber fire spark bursting from the hairpin, water droplets, dark background", seed=9808,
    neg="eye, eyes, face, multiple girls",
    z="Extreme close-up: a young man's fingers pinch a silver crescent-moon hairpin in a woman's wet black hair; a bright "
      "amber spark with a blue core bursts at the touch; water droplets; dynamic.")
img("mb_collapse", "no humans, a tower of black water collapsing onto a stone floor, huge splash, night", neg="",
    z="No people. A towering column of black water collapses onto a stone floor inside a dark hall, a huge splash with "
      "silver foam; night; epic action shot.")
img("mb_still", "no humans, quiet hall after a flood, puddles, steam, a few candles still lit, night", neg="",
    z="No people. A quiet Chinese hall after a flood at night: puddles on the stone floor, wisps of steam, a few candles "
      "still burning on wooden shelves, calm and sad.")
img("mb_ferry_bell", "no humans, small wooden ferry boat with a lantern and a bell gliding on dark water through mist",
    neg="", z="No people. A small wooden ferry boat with a paper lantern and a small bronze bell glides on dark still water "
              "through thick mist at night; quiet; mysterious.")
img("d1_pour", "close-up, hands tilting a small clay oil lamp over another clay lamp, golden oil pouring, candlelight",
    neg="", z="Close-up of two hands tilting a small clay oil lamp over another small clay oil lamp, golden oil pouring "
              "between them, warm candlelight, dark background.")
img("d1_list", "no humans, papers and an ink brush on a wooden desk beside a candle, night", neg="",
    z="No people. Scattered sheets of paper covered in blurry ink brush strokes, an ink stone and a brush on a wooden "
      "desk beside a single candle at night. No readable text.")
img("wl_hands", "close-up, hands only, two small child hands gripping a wooden broom handle like a sword hilt, a "
    "woman's hand in a red sleeve resting on top guiding them, sunlight, petals, bokeh", seed=9909,
    neg="face, multiple girls",
    z="Close-up: a woman's hand in a red sleeve gently adjusts a small child's grip on a wooden broom handle; warm "
      "morning sunlight, petals drifting; tender.")
img("gl_gate", "golden carriages with coin banners at a mountain sect gate, guards, crowd, day", neg="",
    z="A procession of gold-trimmed carriages with gold coin banners and armored guards arrives at the stone gate of a "
      "mountain sect; disciples in grey robes watch; daytime; wide shot.")
img("gl_kids", "4 little kids, small children aged 6, chibi proportions, short, grey robes, frightened, huddled "
    "together behind a stone pillar at a gate, day", seed=10101, neg="adult, woman, man, tall, mature",
    z="A group of frightened small children in grey disciple robes huddle together behind a stone pillar at a mountain "
      "sect gate; daytime; emotional.")
img("gl_beads", "no humans, dozens of glowing golden beads flying through the air, motion blur, sparks", neg="",
    z="No people. Dozens of glowing golden abacus beads fly through the air like bullets, motion blur and golden sparks, "
      "dynamic action shot, daylight.")
img("gl_burst", "no humans, golden abacus exploding into flying beads and wood splinters, flash", neg="",
    z="No people. A golden abacus explodes in mid-air into flying golden beads and wooden splinters, bright flash, "
      "dynamic action shot.")
img("gl_bead", "no humans, macro, a single golden bead cracked open, hollow inside, on stone", neg="",
    z="No people. Macro close-up of a single golden abacus bead lying on grey stone, cracked open to show it is hollow "
      "inside; dramatic lighting.")
img("gl_tao_glove", "close-up, black leather gloved hand holding a folded paper, wet stain on the paper", neg="",
    z="Close-up: a black leather gloved hand holds a folded old paper contract; the glove is wet and leaves a dark wet "
      "handprint on the paper; teal sleeve; daylight.")
img("vy_bowl", "no humans, black stone bowl of water reflecting a tiny flame and a full moon, dark temple", neg="",
    z="No people. A black stone bowl of still water in a dark temple; on its surface is the reflection of a tiny lamp "
      "flame beside a full moon; ominous; silver light.")
img("ic_jars", "no humans, rows of sealed clay wine jars with blue cloth tops in a lavish cellar, lanterns", neg="",
    z="No people. Rows of sealed clay wine jars with blue cloth tops in a lavish Chinese cellar, warm paper lanterns, "
      "dust in the light.")
img("ic_jar_close", "no humans, single sealed wine jar on a banquet table with red cloth, golden cups, candles",
    neg="", z="No people. A single sealed clay wine jar on a banquet table with a red tablecloth, golden cups and "
                  "candles; ominous mood; shallow depth of field.")
img("dl_yard", "no humans, stone training yard in heavy rain, wooden posts, sect buildings", neg="",
    z="No people. A stone training yard of a mountain sect in heavy rain, wooden training posts, puddles, curved tiled "
      "roofs, grey sky; wide shot.")
img("dl_incense", "no humans, still life, close-up, a single thin incense stick standing in a small bronze censer, a "
    "thin line of grey smoke, rain falling in the blurred background, stone yard", seed=10202,
    neg="fire, flames, burning roof, house",
    z="No people. Close-up of a single burning incense stick in a bronze holder under a tiny roof, heavy rain falling "
      "behind it, thin smoke curling.")
img("dl_touch", "extreme close-up, hands only, a hand wrapped in white bandages reaching out, index fingertip touching "
    "the edge of a wide red silk sleeve cuff, heavy rain, water droplets, dark grey background", seed=10303,
    neg="neck, chest, cleavage, breasts, skin, face",
    z="Extreme close-up: a bandaged fingertip lightly touches the edge of a red silk sleeve in heavy rain; water "
      "droplets frozen in the air; dramatic slow-motion moment.")
img("ft_town", "market town street with a procession of white horses and silver crane banners, crowd, day", neg="",
    z="A busy ancient Chinese market town street; a procession of riders on white horses with silver crane banners "
      "passes through the crowd; daytime; wide shot.")
img("ft_hand", "close-up, a bandaged hand reaching up toward a silver horse stirrup and a white boot, white horse "
    "flank, market street, day, low angle", seed=10404, neg="floor, table, wood",
    z="Close-up: a young man's bandaged hand reaches up toward the silver stirrup of a white horse's rider, fingers "
      "trembling, just inches away; tense moment; daylight.")
img("gv_bowl", "no humans, bowl of soup on a wooden table, salt jar beside it, steam", neg="",
    z="No people. A bowl of steaming soup on a wooden table, a small clay salt jar beside it, warm dusk light.")
img("cf_envelope", "no humans, still life, close-up, a single folded white paper letter lying in the center of old "
    "wooden floor planks, soft dawn light, shallow depth of field", seed=10505, neg="wall, door",
    z="No people. A plain folded paper letter without any seal lying on old wooden floor planks in soft dawn light.")
img("cf_open", "close-up, hands unfolding a plain paper letter, dawn light", neg="",
    z="Close-up: a young man's hands, one bandaged, unfold a plain paper letter in soft dawn light; the page is turned "
      "away so no writing is visible.")

# ═════════════ views ═════════════
# S01 hook
view("hk_water", "mb_drain", 0.5, 0.5, 1.15)
view("hk_hall", "mb_hall", 0.5, 0.5, 1.1, grade="cold")
view("hk_bride", "mb_bride_rise", 0.5, 0.45, 1.1)
view("hk_bride_close", "mb_bride_close", 0.5, 0.45, 1.15)
view("hk_ren_lamp", "mb_ren_lamp", 0.5, 0.45, 1.2)
view("hk_veil", "mb_veil", 0.5, 0.5, 1.1)
# S03 day one
view("d1_hall", "w_hall", 0.5, 0.5, 1.05, grade="dawn")
view("d1_plinth", "c_plinth", 0.5, 0.5, 1.05)
view("d1_lamp", "c_newlamp", 0.5, 0.5, 1.1)
view("d1_burn", "d1_pour", 0.5, 0.5, 1.5, grade="fire")
view("d1_ren", "c_face", 0.5, 0.45, 1.05)
view("d1_window", "t_ren_window", 0.5, 0.5, 1.05, grade="dawn")
# S03b
view("hw_lan_bed", "a_lan_bed", 0.5, 0.5, 1.05)
view("hw_ren", "b_ren_down", 0.5, 0.45, 1.1)
view("hw_lan_label", "c_newlamp", 0.5, 0.62, 1.7)
view("hw_lan_look", "a_lan_bed", 0.5, 0.38, 1.6)
# S04
view("wl_lan_kids", "wl_yard", 0.45, 0.45, 1.5)
view("wl_lan_look", "wl_lan_laugh", 0.5, 0.38, 1.4)
# S05
view("gl_crowd", "x_jun", 0.5, 0.45, 1.1)
view("gl_tao", "f_tao", 0.5, 0.5, 1.05)
view("gl_jin_freeze", "gl_jin_close", 0.5, 0.45, 1.3, grade="cold")
view("gl_wickstep", "x_wickstep", 0.5, 0.5, 1.05)
view("gl_snuff", "x_snuff", 0.5, 0.5, 1.15)
view("gl_jin_mud", "gl_mud", 0.5, 0.4, 1.4)
# S06
view("tm_hall", "n_rows", 0.5, 0.5, 1.05)
view("tm_tao", "k_tao", 0.5, 0.45, 1.05, grade="dawn")
view("tm_ren", "w_ren_side", 0.5, 0.45, 1.1)
view("tm_tao_plinth", "t_tao_door", 0.5, 0.45, 1.1)
view("tm_tao_smile", "k_tao", 0.55, 0.38, 1.4, grade="dawn")
view("tm_glove", "t_glove_hand", 0.5, 0.5, 1.15)
view("tm_tao_back", "k_tao", 0.5, 0.5, 1.15, flip=True, grade="dark")
# S07
view("rf_ren", "r_ren_moon", 0.5, 0.45, 1.05)
view("rf_wide", "r_wide", 0.5, 0.5, 1.0)
view("rf_jun_moon", "r_jun_moon", 0.5, 0.45, 1.05)
# S08
view("r4_hall", "w_hall", 0.5, 0.5, 1.1, grade="cold")
view("r4_ren", "w_ren_look", 0.5, 0.45, 1.1)
view("r4_window", "t_ren_window", 0.5, 0.5, 1.15, grade="cold")
view("r4_rule", "c_flame", 0.5, 0.5, 1.2)
view("r4_rows", "n_rows", 0.5, 0.5, 1.2, grade="cold")
view("r4_feng_memory", "f_feng", 0.5, 0.4, 1.2, grade="sepia")
# S09
view("vy_temple", "v_temple", 0.5, 0.5, 1.05)
view("vy_eel", "v_eel_kneel", 0.5, 0.5, 1.05)
view("vy_yanshu", "v_yanshu", 0.5, 0.5, 1.05)
view("vy_yanshu_close", "v_yanshu", 0.5, 0.33, 1.7)
view("vy_moon", "v_moon_eye", 0.5, 0.5, 1.05)
view("vy_bride", "mb_bride_rise", 0.5, 0.5, 1.05, grade="dark")
# S09b
view("ic_feng", "fb_feng", 0.5, 0.45, 1.05)
view("ic_feng_close", "f_feng_laugh", 0.5, 0.42, 1.2)
# S10
view("dl_lan_stand", "dl_lan", 0.5, 0.45, 1.2, flip=True)
view("dl_wickstep", "x_wickstep", 0.5, 0.5, 1.1, grade="cold")
view("dl_lan_turn", "dl_tap", 0.5, 0.5, 1.2, flip=True)
view("dl_lan_close", "dl_lan", 0.5, 0.33, 1.7)
view("dl_memory", "l_lan_smile", 0.5, 0.45, 1.1, grade="sepia")
view("dl_ren_eyes", "dl_ren", 0.5, 0.32, 1.9)
view("dl_lan_strike", "dl_tap", 0.5, 0.45, 1.35)
view("dl_slide", "dl_ren_dash", 0.5, 0.5, 1.15, flip=True)
view("dl_ren_close", "dl_ren_blood", 0.5, 0.45, 1.3)
view("dl_lan_smile", "l_lan_smile", 0.5, 0.45, 1.1, grade="cold")
view("dl_bandage", "b_bandage", 0.5, 0.5, 1.05, grade="cold")
# S10b
view("ft_feng_close", "ft_feng", 0.5, 0.35, 1.6)
view("ft_ren_eyes", "ft_ren", 0.5, 0.33, 1.8)
view("ft_ren_walk", "ft_ren", 0.5, 0.5, 1.0, flip=True, grade="dark")
# S11
view("yy_well", "t_well", 0.5, 0.5, 1.05)
view("yy_yinyu", "y_yinyu", 0.5, 0.5, 1.05)
view("yy_ren", "y_ren", 0.5, 0.45, 1.1)
view("yy_yinyu_close", "y_yinyu_close", 0.5, 0.45, 1.05)
view("yy_moon", "t_well", 0.52, 0.2, 1.8, grade="violet")
view("yy_empty", "t_well", 0.5, 0.55, 1.2, grade="violet")
# S12
view("gv_gate", "f_gate", 0.5, 0.5, 1.1, grade="dawn")
view("gv_tao", "f_tao", 0.5, 0.45, 1.2, grade="dawn")
view("gv_jun", "j_sheepish", 0.5, 0.45, 1.05)
view("gv_glove", "k_glove", 0.5, 0.5, 1.05)
view("gv_lamp", "n_lamp_close", 0.5, 0.5, 1.2, grade="cold")
view("gv_ren", "k_ren_realize", 0.5, 0.45, 1.05)
# S12b
view("rk_ren", "r_ren_moon", 0.5, 0.4, 1.3)
view("rk_lan_hands", "l_flash_ditch", 0.5, 0.5, 1.1, grade="sepia")
view("rk_lan_smile", "rk_lan", 0.5, 0.38, 1.5)
view("rk_wide", "r_wide", 0.5, 0.5, 1.0, grade="dark")
# S13
view("mb_flood", "mb_hall", 0.5, 0.6, 1.25)
view("mb_plinth", "mb_ren_lamp", 0.5, 0.55, 1.35)
view("mb_kindle", "w3_kindle", 0.5, 0.45, 1.05)
view("mb_fire", "e_fire", 0.5, 0.5, 1.05)
view("mb_ren_under", "e_underwater", 0.5, 0.5, 1.05)
view("mb_bride_hiss", "mb_bride", 0.5, 0.4, 1.35, grade="cold")
view("mb_ren_free", "e_ren_stance", 0.5, 0.5, 1.05)
view("mb_bride_freeze", "mb_bride_close", 0.5, 0.42, 1.4)
view("mb_bride_tear", "mb_bride_close", 0.5, 0.35, 1.9)
view("mb_dash", "x_wickstep", 0.5, 0.5, 1.15, grade="cold")
view("mb_boat", "mb_ferry_bell", 0.5, 0.5, 1.05)
# S14
view("cf_dawn", "a_dawn", 0.5, 0.5, 1.05)
view("cf_lanlamp", "n_lamp_close", 0.5, 0.5, 1.3, grade="dawn")
view("cf_ren", "gl_ren", 0.5, 0.4, 1.3, grade="dawn")
view("cf_yinyu", "y_yinyu", 0.5, 0.45, 1.15, grade="dawn")
view("cf_yinyu_close", "y_yinyu_close", 0.5, 0.45, 1.1, grade="dawn")
view("cf_note", "cf_open", 0.5, 0.5, 1.2, grade="dark")
view("cf_face", "c_face", 0.5, 0.45, 1.2)
view("cf_flame", "c_flame", 0.5, 0.5, 1.1)

# crop / substitute fixes after review
view("mb_bride_kneel", "mb_bride_kneel", 0.3, 0.38, 1.7)
view("gl_mud", "gl_mud", 0.3, 0.45, 2.0)
view("gl_jin_mud", "gl_mud", 0.3, 0.4, 2.0)
view("mb_pin", "x_snuff", 0.5, 0.5, 1.15, grade="cold")

prog("title", "title")
prog("black", "black")
prog("endcard", "endcard")

if __name__ == "__main__":
    (HERE / "shots.json").write_text(json.dumps(IMGS, indent=1))
    (HERE / "views.json").write_text(json.dumps(VIEWS, indent=1))
    (HERE / "zimage.json").write_text(json.dumps(ZP, indent=1))
    d = json.loads((HERE / "script.json").read_text())
    used = {l["v"] for l in d["lines"]}
    missing = sorted(used - set(VIEWS))
    bad_src = sorted({v["src"] for v in VIEWS.values() if "src" in v} - set(IMGS) - set(EP1))
    print("new images:", len(IMGS), "views:", len(VIEWS), "z candidates:", len(ZP), "missing:", missing, "bad src:", bad_src)
