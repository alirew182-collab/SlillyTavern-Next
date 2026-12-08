"""Episode 5 trailer — vertical YouTube Short (~75 s): the ferry under the moon → the Whale Gate pays the tide →
stand on my boat → the moon mark → the Drowned Gate → "I would have paid anything not to know" → title.
No spoilers: the Drowned Hall's secret, the traitor at the harbor and the harvest stay in the episode."""


def spec(S, card, ep):
    return [
        S("h5_sea", 3.0, "pull", ["rain", "mist"], None, ["low_drone"]),
        S("h5_wushen", 4.8, "push", ["rain", "mist"], ep("WuShen", "Last chance to get off, Keeper."), []),
        S("h5_ren", 1.8, "push", ["rain"], ep("Ren", "Row."), [], mark="ret"),
        S("black", 0.5, None, [], None, []),
        card("ONE HARBOR. ONE BULLY.", 1.5),
        S("pl_arrive", 4.2, "push", ["dust"], ep("PeiLang", "Whose boat is this?"), ["crowd"]),
        S("pl_fist", 1.8, "shake", ["speed", "glow"], ep("PeiLang", "Whale Breaker Fist!"), ["whoosh_heavy"]),
        S("wf_snuff", 1.0, "shake", ["flash"], ep("Ren", "Snuff."), ["impact_big"]),
        S("pl_fall", 1.0, "shake", ["drips"], None, ["water_splash_big"]),
        S("pl_boats_head", 2.6, "push", ["drips"], ep("Jun", "He's got a paper boat on his head."), []),
        card("STAND ON MY BOAT", 1.4),
        S("ws_oar", 3.8, "push", ["mist"], ep("WuShen", "Ferryman's rule. The ferry doesn't carry"), []),
        S("sb_tilt", 1.2, "shake", ["drips"], None, ["water_splash_big"]),
        S("sb_snuff_boat", 1.2, "shake", ["flash", "glow"], None, ["impact_big"]),
        S("sb_lastcross_wave", 1.2, "shake", ["speed", "flash"], None, ["water_split"]),
        card("CHOSEN BY HEAVEN", 1.4),
        S("mk_palm", 3.2, "push", ["glow"], ep("WuShen", "A moon mark. Heaven chooses one in ten thousand."), ["heartbeat"]),
        S("mk_flash_scream", 2.0, "push", ["glow"], ep("WuShen", "She was screaming, Keeper."), []),
        card("THE DROWNED GATE", 1.4),
        S("dg_drowning", 1.4, "shake", ["speed"], ep("Eel", "Then drown with it."), ["water_roar"]),
        S("dg_bubble_burst", 1.0, "shake", ["bubbles"], None, ["water_surge"]),
        S("dg_shade", 2.6, "pull", ["glow", "embers", "bubbles"], ep("Ren", "Form Four. Lampshade."), ["fire_roar"]),
        S("dg_snuff", 1.0, "shake", ["flash"], None, ["impact_big"]),
        S("black", 0.8, None, [], None, []),
        S("h5_pillar", 5.6, "tiltup", ["glow", "slowmo"], ep("Narrator", "In this one, I would have paid anything"), ["low_boom"]),
        S("title", 4.6, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]
