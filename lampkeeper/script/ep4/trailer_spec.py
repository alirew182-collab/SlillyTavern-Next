"""Episode 4 trailer — vertical YouTube Short (~80 s): frozen jade rain → the Censor's nephew gets his own verdict →
two doors → the bell tower → Jade Rain Palm vs Lampshade → "the kindest man… and I invited him" → title.
No spoilers: the brand, the fake lamp's hook and the hostage stay in the episode."""


def spec(S, card, ep):
    return [
        S("hk_rain", 4.6, "push", ["rain", "glow"], ep("Narrator", "The rain stopped in the air."), ["low_drone"]),
        S("hk_tao", 2.6, "push", ["rain"], ep("Tao", "Step aside, Junior Brother. Please."), []),
        S("hk_ren", 4.0, "push", ["rain"], ep("Ren", "You taught me to sweep this yard"), [], mark="ret"),
        S("black", 0.6, None, [], None, []),
        card("ONE SERVANT. TWO BUCKETS.", 1.5),
        S("gs_arrive", 4.6, "pull", ["dust"], ep("GuShan", "Moonwell Sect! By order"), ["bell_alarm"]),
        S("gs_ren", 3.4, "push", ["dust"], ep("Ren", "Two hundred and seventy-one left."), []),
        S("gs_strike", 2.4, "shake", ["speed", "glow"], ep("GuShan", "Censor's Brush. Black Ink Verdict."), ["whoosh"]),
        S("gs_buckets", 1.0, "shake", ["speed"], None, ["splash"]),
        S("gs_snuff", 1.0, "shake", ["flash", "glow"], ep("Ren", "Snuff."), ["impact_big"]),
        S("gs_inked", 1.6, "push", ["drips"], None, []),
        S("gs_crowd_laugh", 1.8, "push", [], ep("Kid", "It says GUILTY! Backwards!"), []),
        card("TWO DOORS", 1.4),
        S("rn_ren_roof", 4.4, "push", ["rain"], ep("System", "Both doors are being knocked on"), ["glitch"]),
        S("bt_jun", 3.6, "shake", ["rain", "drips"], ep("Jun", "Nine Heavens Thunder Talisman! Wait. It's wet."), []),
        S("bt_coils", 2.2, "shake", ["speed", "drips"], ep("Eel", "Black Undertow! Third Current!"), ["water_roar"]),
        S("bt_jun_head", 1.0, "shake", ["flash"], None, ["bell", "impact_big"]),
        S("bt_drop", 1.2, "shake", ["debris"], None, ["crash", "bell"]),
        card("JADE RAIN", 1.4),
        S("jr_palm", 1.8, "push", ["rain", "glow"], ep("Tao", "Jade Rain Palm."), ["low_boom"]),
        S("jr_stop", 1.6, "push", ["glow"], None, []),
        S("jr_needles", 1.0, "shake", ["speed", "flash"], None, ["glass_fall", "impact_big"]),
        S("jr_ren_down", 1.2, "shake", ["rain"], None, ["thud"]),
        S("jr_shade", 2.6, "pull", ["glow", "embers", "rain"], ep("Ren", "Form Four. Lampshade."), ["fire_roar"]),
        S("jr_storm", 1.0, "shake", ["speed", "flash"], None, ["glass_fall"]),
        S("black", 1.0, None, [], None, []),
        S("hk_tao", 6.4, "push", ["rain", "slowmo"], ep("Narrator", "The kindest man on the mountain"), ["heartbeat"]),
        S("title", 4.6, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]
