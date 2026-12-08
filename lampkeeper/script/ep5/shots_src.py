"""Episode 5 shot list → script/ep5/shots.json (new images) and views.json (script keys → image + framing).
Views may point at Episode 1-4 images (shared build/shots).  Generated locally (Hyper-SD FAST mode).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = set(json.loads((HERE.parent / "shots.json").read_text()))
for e in ("ep2", "ep3", "ep4"):
    OLD |= set(json.loads((HERE.parent / e / "shots.json").read_text()))
IMGS, VIEWS = {}, {}
_seed = [2000]
N1 = "multiple girls, multiple boys"
NB = N1 + ", thighs, cleavage, bare shoulders, off shoulder, bare legs"
NH = "face, multiple girls, multiple boys"
GAO = "1man, solo, old man, fisherman, bald, grey stubble, brown patched clothes"
OLDW = "1woman, solo, old woman, grey hair bun, plain grey robe"


def img(key, prompt, ref=None, scale=0.35, seed=None, neg=N1):
    _seed[0] += 1
    IMGS[key] = {"prompt": prompt, "seed": seed or _seed[0] * 7, "ref": ref, "scale": scale if ref else 0, "neg": neg}
    VIEWS.setdefault(key, {"src": key, "cx": 0.5, "cy": 0.5, "z": 1.0})


def view(key, src, cx=0.5, cy=0.5, z=1.0, flip=False, grade=None):
    VIEWS[key] = {"src": src, "cx": cx, "cy": cy, "z": z, "flip": flip, "grade": grade}


def prog(key, kind, **kw):
    VIEWS[key] = {"prog": kind, **kw}


# ═════════════ S01 hook ═════════════
img("h5_sea", "no humans, small wooden ferry boat with a lantern on a black sea at night, giant full moon, waves, rain, wide shot", neg="")
img("h5_wushen", "{wushen}, rowing a boat with a giant oar, rain, night, full moon behind, cowboy shot",
    ref="wushen")
img("h5_ren", "{ren}, standing at the bow of a small boat at sea, rain, night, determined, wind in hair, upper body", ref="ren")
img("h5_moon", "no humans, huge bright white full moon, glowing, dark clouds parting, black sea below, night", seed=2911,
    neg="eclipse, black moon, dark moon")
img("h5_pillar", "no humans, vertical beam of white light shooting from the horizon straight up into the full moon, calm sea, night, wide shot",
    seed=2913, neg="")
# ═════════════ S03 eight days ═════════════
img("ed_lan", "{lan}, at a breakfast table, raised eyebrow, teasing smile, morning sunlight, upper body", ref="lan", neg=NB)
img("ed_lan_arm", "{lan}, right arm in a white sling, holding chopsticks in her left hand, morning light, close-up", ref="lan",
    neg=NB)
img("ed_jun_wax", "{jun}, proudly holding up a yellow wax candle with a duck drawn on it, grin, morning light, upper body",
    ref="jun")
img("ed_tao_well", "{tao}, rinsing a white tea cup at a stone well, black gloves, sad smile, morning, upper body", ref="tao")
img("ed_gloves", "close-up, black leather gloved hands drying a white tea cup with a cloth, wet stone, morning", neg=NH)
# ═════════════ S04 paper boat ═════════════
img("pb_boat", "no humans, small white paper boat floating on dark water inside a stone well, faint glow, night, from above",
    neg="")
img("pb_letter", "no humans, unfolded paper with brush calligraphy and a small drawing of an oar, candlelight, close-up", neg="")
img("pb_ren", "{ren}, holding an unfolded paper note, suspicious, candlelight, night, upper body", ref="ren")
img("pb_tao", "{tao}, standing in a night corridor, surprised, paper lantern light, upper body", ref="tao")
img("pb_salt", "no humans, four cloth sacks of salt on a wooden floor, spilled white salt, lantern light, night", neg="")
img("pb_lan_door", "{lan}, leaning on a door frame at night, arms crossed, raised eyebrow, lantern light, cowboy shot", ref="lan",
    neg=NB)
# ═════════════ S05 Willow Ferry ═════════════
img("wf_harbor", "no humans, scenery, river harbor town, many wooden fishing boats, willow trees, morning mist, wide shot", neg="")
img("wf_jun", "{jun}, wearing a straw hat, carrying a salt sack, whispering, harbor, day, upper body", ref="jun")
img("wf_ren", "{ren}, wearing a straw hat, carrying a salt sack, deadpan, harbor, day, upper body", ref="ren")
img("pl_arrive", "{peilang}, standing on a harbor dock, hands on hips, arrogant laugh, day, cowboy shot", ref="peilang")
img("wf_boatman", GAO + ", kneeling on a wooden dock, pleading, harbor, day, upper body")
img("wf_paperboats", "no humans, many small white paper boats sinking in harbor water, overturned basket, day, close-up", neg="")
img("wf_ren_step", "{ren}, stepping forward, cold stare, straw hat on his back, harbor dock, day, upper body", ref="ren")
img("pl_stance", "{peilang}, fighting stance, fists raised, golden aura, harbor, day, cowboy shot", ref="peilang")
img("pl_fist", "{peilang}, punching forward, huge glowing whale-shaped qi fist, dynamic angle, day", ref="peilang")
img("pl_miss", "no humans, smashed wooden fish stall, splinters, fish flying, harbor, day, dynamic", neg="")
img("pl_angry", "{peilang}, furious, shouting, veins on forehead, harbor, day, upper body", ref="peilang")
img("pl_fall", "{peilang}, falling backwards off a dock into the sea, huge water splash, shocked face, flailing arms, day", ref="peilang",
    seed=2917, neg=N1 + ", smile, smirk")
img("pl_mud", "{peilang}, sitting in black mud, splattered with mud all over, soaked, furious, humiliated, day", ref="peilang",
    seed=2921, neg=N1 + ", smile, smirk, clean")
img("pl_boats_head", "{peilang}, close-up, folded white paper boat on top of his head, mud on face, humiliated",
    ref="peilang", scale=0.25, seed=2923, neg=N1 + ", hat, crown, smile")
img("wf_jun_laugh", "{jun}, laughing hard, pointing, tears in eyes, harbor, day, upper body", ref="jun")
img("wf_ren_turn", "{ren}, from behind, walking away along a harbor dock, straw hat, salt sack, day", ref="ren")
# ═════════════ S06 the ferryman's daughter ═════════════
img("am_girl", "{ahmei}, sitting on a wooden jetty at dusk, drying paper boats beside her, mist, full body", ref="ahmei")
img("am_hand", "close-up, small child's hand holding out a white paper boat, dusk light, mist", neg=NH)
img("am_face", "{ahmei}, close-up, bright smile, dusk light, mist", ref="ahmei")
img("am_ren_boat", "{ren}, close-up, trembling hands holding a small paper boat, tears in eyes, dusk", ref="ren")
img("am_girl_smile", "{ahmei}, laughing, holding paper boats, wooden jetty, dusk, upper body", ref="ahmei")
img("am_ren_kneel", "{ren}, kneeling on a wooden jetty, gentle expression, dusk, mist, upper body", ref="ren")
img("am_wushen", "{wushen}, standing on a jetty at dusk, oar on shoulder, gentle eyes, mist, cowboy shot", ref="wushen")
img("ws_oar", "{wushen}, planting a giant wooden oar on a jetty, stern, dusk, mist, cowboy shot", ref="wushen")
# ═════════════ S07 stand on my boat ═════════════
img("sb_incense", "no humans, one thin incense stick in a small bronze holder, thin trail of smoke, wooden boat, sea at dusk, close-up",
    seed=2925, neg="fire, flames, burning")
img("sb_wushen", "{wushen}, standing on a small boat at sea, holding a giant oar, dusk, mist, cowboy shot", ref="wushen")
img("sb_ren", "solo, {ren}, balancing on a small boat at sea, fighting stance, dusk, mist, cowboy shot", ref="ren", seed=2927,
    neg=N1 + ", 2boys, twins")
img("sb_tilt", "no humans, small wooden boat tipped up vertically on a huge wave, sea spray, dusk, dynamic", neg="")
img("sb_wick", "{ren}, leaping across a tilting boat, afterimage, sea spray, dusk, dynamic", ref="ren")
img("sb_ren_hang", "{ren}, hanging off the side of a wooden boat, gripping the edge, soaked, sea, dusk", ref="ren")
img("sb_oar_close", "no humans, close-up, blade of a giant wooden oar dripping black water and silver foam, dusk", neg="")
img("sb_snuff_boat", "{ren}, two fingers pressed to the wooden hull of a boat, amber blue shockwave, splash, dynamic", ref="ren")
img("sb_touch", "close-up, two fingers gently touching a giant wooden oar, mist, dusk, soft light", neg=NH)
img("sb_wushen_smile", "{wushen}, faint smile, tired eyes, sitting in a boat, dusk, mist, upper body", ref="wushen")
# ═════════════ S08 the moon mark ═════════════
img("mk_jetty", "no humans, wooden jetty at night, paper lanterns, calm sea, clouds over the moon, fireflies", neg="")
img("mk_jun_ahmei", "{jun}, sitting on a jetty at night, folding paper boats with a little girl, lantern light, smiling",
    ref="jun", neg="")
img("mk_ahmei_fold", "{ahmei}, folding a paper boat, concentrating, lantern light, night, upper body", ref="ahmei")
img("mk_wushen", "{wushen}, sitting on a jetty at night, looking at the sea, lantern light, upper body", ref="wushen")
img("mk_palm", "close-up, small child's open palm with a glowing white crescent mark, night, glow", neg=NH)
img("mk_flash_wife", "1girl, solo, young woman in a white dress, glowing white crescent on her palm, reaching out, jetty, sepia",
    neg="multiple girls")
img("mk_flash_pillar", "woman rising into the sky inside a pillar of white light, villagers kneeling below, night, sepia",
    neg="")
img("mk_flash_scream", "1girl, solo, young woman in white, terrified face, screaming, tears, floating up in white light, upper body, sepia",
    seed=2931, neg="multiple girls, teeth, mouth focus")
# ═════════════ S09 the tide hour ═════════════
img("ty_boatman", GAO + ", kneeling over a bucket of black water, pleading, night, candle, upper body")
img("ty_tao_gloves", "{tao}, pulling a wet black leather glove onto his hand, sad, candlelight, night, upper body", ref="tao",
    seed=2933)
# ═════════════ S10 the crossing ═════════════
img("cr_jun", "{jun}, standing on a jetty at night, waving, holding a candle, lantern light, mist, cowboy shot", ref="jun")
img("cr_boatman_walk", GAO + ", walking around a white line of salt on a jetty, night, mist, full body")
img("cr_blue_lantern", "no humans, single blue paper lantern glowing on a dark harbor at night, mist", neg="")
img("cr_yinyu_buoy", "{yinyu}, sitting on a floating buoy at sea at night, mist, violet glow, full body", ref="yinyu", neg=NB)
img("cr_sleeve", "close-up, faint warm glow inside a grey robe sleeve, cold mist, night", neg=NH)
img("cr_descend", "no humans, small wooden boat descending a spiral staircase of water into the deep sea, bubbles, moonlight",
    neg="")
# ═════════════ S11 the Drowned Gate ═════════════
img("dg_gate", "no humans, giant gate of black coral at the bottom of the sea inside a huge air bubble, silver light", neg="")
img("dg_drowned", "6+boys, grey-skinned drowned men with blank eyes rising from black water, cave, silver light", neg="")
img("dg_kindle_fail", "{ren}, holding up a palm with a dying wisp of smoke, steam, wet hair, cave, upper body", ref="ren")
img("dg_eel_sleeve", "{eel}, close-up, leaning in, sniffing, glaring eyes, dark cave", ref="eel")
img("dg_sleeve_grab", "close-up, webbed black glove grabbing a grey robe sleeve, warm glow inside the sleeve", neg=NH)
img("dg_ren_headbutt", "{ren}, headbutting, impact star, cave, dynamic, motion blur", ref="ren")
img("dg_drowning", "{eel}, arms spread, giant vortex of black water and silver foam, cave, dynamic", ref="eel")
img("dg_bubble_burst", "no humans, huge air bubble bursting at the bottom of the sea, water crashing in, dynamic", neg="")
img("dg_ren_sink", "{ren}, sinking underwater, eyes closed, last bubbles, dark sea, faint light above", ref="ren")
img("dg_shade", "{ren}, underwater, inside a glowing orange dome of fire, bubbles, dark sea", ref="ren", scale=0.25)
img("dg_eel_water", "{eel}, swimming underwater, mocking, breathing out bubbles, dark sea", ref="eel")
img("dg_wick_water", "{ren}, darting underwater, amber afterimage, bubbles, dynamic", ref="ren")
img("dg_snuff", "{ren}, underwater, two glowing fingers striking forward, shockwave, bubbles, dynamic", ref="ren")
img("dg_road", "ocean split in two, huge vertical walls of blue sea water on left and right, wet sand path in middle, two tiny figures, waterfall, night",
    seed=2951, neg="rock, cliff, mountain, spire, fire, day")
img("dg_wushen_grabbed", "{wushen}, held by grey hands of drowned men, black water, cave, sad eyes, upper body", ref="wushen",
    neg="")
img("dg_drowned_fade", "no humans, ghostly grey figures dissolving into silver light underwater, peaceful", neg="")
# ═════════════ S12 the Drowned Hall ═════════════
img("dh_hall", "no humans, vast underwater hall, hundreds of floating air bubbles, rows of small oil lamps, silver light",
    neg="")
img("dh_sleepers", "rows of large transparent bubbles, a sleeping person curled inside each bubble, underwater hall, lanterns, silver light",
    seed=2943, neg="jellyfish")
img("dh_ren", "{ren}, inside an underwater hall, awed, lamplight, silver light, upper body", ref="ren")
img("dh_brother", GAO + ", asleep inside an air bubble, peaceful, underwater, small lamp above")
img("dh_avatar", "{yanshu}, made of black water, rising from the floor, translucent, silver moonlight, underwater hall",
    ref="yanshu")
img("dh_avatar_close", "{yanshu}, close-up, face of flowing black water, calm smile, silver light", ref="yanshu")
# ═════════════ S13 the surface ═════════════
img("su_mother_wake", OLDW + ", waking up in a wooden boat, wrapped in a coat, moonlight, night, upper body")
img("su_ren_kneel", "{ren}, kneeling in a boat, soaked, gentle smile, moonlight, night, upper body", ref="ren")
img("su_tao_run", "{tao}, running along a jetty at night, bare hands, desperate, tears, moonlight", ref="tao")
img("su_hug", "1boy, 1woman, {tao}, hugging an old woman with a grey hair bun, both kneeling, crying, jetty, moonlight", ref="tao",
    scale=0.25, seed=2945, neg="")
img("su_gao", GAO + ", standing at the end of a jetty holding an unlit blue lantern, guilty, moonlight, night")
# ═════════════ S14 the harvest ═════════════
img("hv_north", "no humans, dark coastline at night, distant fishing village with tiny lights, calm sea, mist", neg="")
img("hv_ren_eyes", "{ren}, close-up, glowing amber eyes, reflecting white light, night", ref="ren")
img("hv_lamp_drain", "no humans, thin thread of glowing oil flowing from a small lamp up into the sky toward a full moon, night",
    neg="")
img("hv_lamp_out", "no humans, extinguished small clay oil lamp, last wisp of smoke, moonlight, night", neg="")
img("hv_ahmei_sleep", "{ahmei}, asleep on a coat on a wooden jetty, holding a paper boat, moonlight, night", ref="ahmei")

# ═════════════ views (reuse + crops) ═════════════
for k in ("mt_pour", "mt_lan", "k_tao", "w3_lamp_lift", "th_tao", "v_temple", "v_yanshu", "v_moon_eye", "y_yinyu_close",
          "fi_coils", "e_underwater", "cl_mother"):
    view(k, k)
view("ed_ren", "mt_ren_watch")
view("ed_well", "t_well", grade="dawn")
view("ed_ren_well", "mn_ren_well")
view("ed_tao_close", "ed_tao_well", 0.5, 0.35, 1.5)
view("ed_window", "c_flame", 0.5, 0.5, 1.1)
view("pb_well", "t_well", 0.5, 0.5, 1.15, grade="cold")
view("pb_ren_tao", "y_ren", 0.5, 0.45, 1.15, grade="dark")
view("pb_tao_smile", "k_tao", 0.5, 0.35, 1.5)
view("pb_lan_watch", "pb_lan_door", 0.5, 0.5, 1.0, flip=True, grade="cold")
view("pl_close", "pl_arrive", 0.5, 0.3, 1.6)
view("wf_wickstep", "x_wickstep", 0.5, 0.5, 1.05)
view("wf_snuff", "x_snuff", 0.5, 0.5, 1.05)
view("wf_crowd", "wf_harbor", 0.4, 0.6, 1.6)
view("am_close", "am_girl_smile", 0.5, 0.35, 1.5)
view("ws_close", "w3_wushen_close", 0.5, 0.5, 1.05, grade="dawn")
view("sb_lowtide", "d_wushen", 0.5, 0.5, 1.05)
view("sb_wushen_close", "w3_wushen_close", 0.5, 0.5, 1.1, grade="cold")
view("sb_wave", "sb_tilt", 0.5, 0.5, 1.2, flip=True)
view("sb_ren_eyes", "sb_ren", 0.5, 0.3, 1.8)
view("sb_lastcross", "w3_charge", 0.5, 0.5, 1.05)
view("sb_lastcross_wave", "w3_lastcross", 0.5, 0.5, 1.05)
view("sb_ren_run", "sb_wick", 0.5, 0.5, 1.15, flip=True)
view("sb_blind", "w3_blind", 0.5, 0.5, 1.05)
view("sb_incense_out", "sb_incense", 0.5, 0.5, 1.4, grade="cold")
view("sb_window", "c_flame", 0.5, 0.5, 1.1)
view("mk_moon", "h5_moon", 0.5, 0.5, 1.2, grade="cold")
view("mk_wushen_close", "w3_wushen_close", 0.5, 0.5, 1.15)
view("mk_ren_think", "r_ren_moon")
view("mk_wushen_lamp", "mk_wushen", 0.5, 0.4, 1.3)
view("mk_window", "c_flame", 0.5, 0.5, 1.2)
view("cr_depart", "mb_ferry_bell")
view("cr_jun_ahmei", "cr_jun")
view("cr_sea_night", "h5_sea", 0.5, 0.5, 1.2, grade="cold")
view("dg_eel_wait", "fi_eel", 0.5, 0.45, 1.1, grade="cold")
view("dg_wushen", "v_wushen", 0.5, 0.45, 1.1, grade="cold")
view("dg_wushen_sweep", "d_wushen", 0.5, 0.5, 1.15, flip=True)
view("dg_eel_coils", "e_eel_rise", 0.5, 0.5, 1.05)
view("dg_eel_reel", "dg_eel_sleeve", 0.5, 0.5, 1.15, flip=True)
view("dg_shade_in", "dg_shade", 0.5, 0.4, 1.5)
view("dg_eel_bubbles", "dg_eel_water", 0.5, 0.4, 1.6)
view("dg_eel_miss", "dg_eel_water", 0.5, 0.5, 1.15, flip=True)
view("dg_tattoo", "fi_eel", 0.5, 0.55, 1.8)
view("dg_wushen_last", "w3_charge", 0.5, 0.5, 1.15, flip=True)
view("dg_split", "w3_lastcross", 0.5, 0.5, 1.15, flip=True)
view("dg_eel_down", "v_eel_kneel", 0.5, 0.5, 1.05, grade="cold")
view("dg_wushen_names", "dg_wushen_grabbed", 0.5, 0.35, 1.5)
view("dg_window", "c_flame", 0.5, 0.5, 1.1)
view("dh_wushen", "w3_wushen_close", 0.5, 0.5, 1.0, grade="cold")
view("dh_mother_close", "cl_mother", 0.5, 0.4, 1.5)
view("su_jetty", "mk_jetty", 0.5, 0.5, 1.15)
view("su_ren_gao", "su_ren_kneel", 0.5, 0.4, 1.3)
view("su_tao_laugh", "af_tao_smile", 0.5, 0.5, 1.05, grade="cold")
view("su_jun", "cr_jun", 0.5, 0.4, 1.4)
view("su_window", "c_flame", 0.5, 0.5, 1.1)
view("hv_pillar", "h5_pillar", 0.5, 0.5, 1.1)
view("hv_wushen", "mk_wushen", 0.5, 0.5, 1.1, grade="cold")
view("hv_moon", "h5_moon", 0.5, 0.45, 1.4)
view("hv_window", "c_flame", 0.5, 0.5, 1.1)
view("hv_ren_close", "hv_ren_eyes", 0.5, 0.45, 1.25)
view("hv_ahmei_palm", "mk_palm", 0.5, 0.5, 1.2)
view("hv_glitch", "c_flame", 0.5, 0.5, 1.3, grade="violet")
view("ed_dawn", "f_gate", 0.5, 0.5, 1.05, grade="dawn")
view("ed_jun", "wf_jun_laugh", 0.5, 0.5, 1.05, grade="dawn")
view("pb_open", "pb_letter", 0.5, 0.5, 1.0)
view("pb_ren_bag", "wf_ren_turn", 0.5, 0.5, 1.1, grade="cold")
view("wf_kick", "pl_miss", 0.5, 0.5, 1.2, flip=True)
view("pl_slap", "pl_fist", 0.5, 0.5, 1.3, flip=True)
view("am_run", "am_girl", 0.5, 0.5, 1.1, flip=True)
view("ws_bow", "am_wushen", 0.5, 0.4, 1.3)
view("ws_ren", "am_ren_kneel", 0.5, 0.4, 1.2)
view("sb_boat_wide", "h5_sea", 0.5, 0.5, 1.0, grade="dawn")
view("sb_oar_sweep", "d_wushen", 0.5, 0.5, 1.4)
view("sb_flat", "mb_ferry_bell", 0.5, 0.5, 1.05, grade="dawn")
view("mk_ren", "r_ren_moon", 0.5, 0.4, 1.3)
view("ty_bucket", "vy_bowl", 0.5, 0.5, 1.1, grade="dark")
view("cr_salt", "pb_salt", 0.5, 0.5, 1.4)
view("dg_ren", "fd_ren_up", 0.5, 0.45, 1.1, grade="cold")
view("dg_ren_dodge", "dg_wick_water", 0.5, 0.5, 1.15, flip=True)
view("dg_hit", "x_ren_pillar", 0.5, 0.5, 1.1, grade="cold")
view("dg_collapse", "fi_coils", 0.5, 0.5, 1.2, flip=True, grade="cold")
view("dh_avatar_fall", "dg_bubble_burst", 0.5, 0.5, 1.3)
view("su_surface", "h5_sea", 0.5, 0.6, 1.3, grade="cold")
view("su_tao_cry", "jr_tao_kneel", 0.5, 0.4, 1.3)
view("hv_wide", "h5_pillar", 0.5, 0.5, 1.0, grade="cold")
view("dh_palm", "mk_palm", 0.5, 0.5, 1.1, grade="cold")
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
