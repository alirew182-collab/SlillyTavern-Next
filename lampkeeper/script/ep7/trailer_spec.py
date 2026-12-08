"""Episode 7 trailer — vertical YouTube Short (~70 s), cut from the rig-animated episode:
the lantern arena → the coin mask → the lotus pond → the banker's offer → nine floors of stairs → the chains →
the Folded Flame → stroke nine hundred → title. No spoilers: the handwriting, the early collection and the north stairs
stay in the episode."""


def spec(S, card, ep):
    return [
        S("hook_lanterns", 2.4, "pull", ["embers"], None, ["wind", "fire_crackle"]),
        S("hook_lanterns", 5.2, "push", ["embers"], ep("Narrator", "In this life, the arena was on fire"), []),
        S("hook_collector", 4.2, "close", [], ep("Collector", "Bai Ren. Sixty-one years outstanding."), ["coins"], mark="ret"),
        card("HE COLLECTS DEBTS IN YEARS", 1.5),
        S("lt_moqiu", 3.4, "close", [], ep("MoQiu", "Lotus Pavilion doesn't fight on wet ground"), ["crowd_laugh"]),
        S("sk_mq_fan", 0.8, None, ["speedlines", "smear"], None, ["fan_snap", "whoosh"]),
        S("sk_ren_wick", 0.8, None, ["afterimage"], None, ["cloth_snap"]),
        S("sk_sheath_tap", 0.6, None, ["impact"], None, ["wood_knock", "impact_small"]),
        S("sk_heel_tap", 0.6, None, ["impact"], None, ["wood_knock", "impact_small"]),
        S("sk_mq_splash", 1.1, None, ["splash"], None, ["water_splash_big", "crowd_roar"]),
        card("THE BANKER MAKES AN OFFER", 1.5),
        S("bq_jinhao", 4.6, "close", [], ep("JinHao", "Lose the final, and I'll move the account"), []),
        S("bq_ren", 1.4, "close", [], ep("Ren", "No."), []),
        S("bq_dark", 1.0, None, ["flash"], None, ["snuff", "glass_ring"]),
        S("st_lan_cut1", 0.6, None, ["smear"], None, ["sword_draw", "whoosh_thin"]),
        S("st_lan_hit1", 0.6, None, ["impact", "sparks"], None, ["impact_med", "body_fall"]),
        S("st_lan_hit2", 0.6, None, ["impact", "sparks"], None, ["wood_crash", "body_fall"]),
        S("st_lan_cut2", 0.8, None, ["slowmo"], None, ["whoosh_thin", "wood_crash"]),
        S("st_lan", 2.6, "close", [], ep("Lan", "Who's next?"), []),
        card("THE FINAL", 1.2),
        S("f7_chain1", 0.7, None, ["speedlines", "smear"], None, ["chain_whip", "whoosh"]),
        S("f7_clash1", 0.6, None, ["impact", "sparks"], None, ["sword_clash", "coins"]),
        S("f7_coinstorm", 1.2, None, ["coins", "speedlines"], None, ["coin_rain", "whoosh"]),
        S("f7_ren_cut", 0.7, None, ["impact"], None, ["cut", "crowd_gasp"]),
        S("f7_lanterns_fall", 1.6, "tiltup", ["embers"], None, ["fire_crackle", "wood_crash"]),
        S("f7_air_clash", 1.0, None, ["impact", "sparks", "flash"], None, ["sword_clash", "impact_big"]),
        S("f7_ren_fold", 2.0, "push", ["glow"], None, ["flame_whoof", "heartbeat"]),
        S("f7_chain_melt", 0.8, None, ["flash", "sparks"], None, ["steam_hiss", "metal_snap"]),
        S("f7_fold_hit2", 0.7, None, ["impact"], None, ["impact_big", "coins"]),
        S("f7_xn_draw", 1.6, "close", [], ep("XueNing", "Nine hundred."), ["bead_click"]),
        S("f7_stroke900", 1.6, None, ["flash"], None, ["sword_draw", "glass_ring", "impact_big"]),
        S("black", 0.6, None, [], None, []),
        S("title", 4.6, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]
