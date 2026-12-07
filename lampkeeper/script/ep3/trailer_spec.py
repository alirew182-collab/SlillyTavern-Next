"""Episode 3 trailer — vertical YouTube Short (~80 s): poisoned cup hook → the inn (her tea) → Iron Crane gate,
broom forms, heir into the pond → Feng's Fourth Wing → Jun holds the stairs, the Eel → "So I drank it." → title.
No spoilers: the Drowned Lily reveal, Feng's gift and the black glove stay in the episode."""


def spec(S, card, ep):
    return [
        # hook — the cup
        S("hk_hall", 2.0, "push", ["flicker", "dust"], None, ["low_drone"]),
        S("hk_ren_cup", 5.0, "push", ["flicker"], ep("Narrator", "Tonight I took her seat."), []),
        S("hk_cup", 5.6, "push", ["glow"], ep("System", "Warning! Lethal oil detected"), ["chime_soft"], mark="ret",
          win={"kind": "warn", "title": "WARNING", "rows": ["LETHAL OIL DETECTED", "Do not drink."]}),
        S("hk_feng", 3.6, "push", ["flicker"], ep("Feng", "Lamp boy. Your lips are already blue."), []),
        S("black", 0.7, None, [], None, []),
        # the inn
        S("in_lan", 4.4, "push", ["rays", "dust"], ep("Lan", "Brat. You've been staring"), []),
        S("in_ren", 2.4, "push", ["dust"], ep("Ren", "There's a lamp on it, Master."), [],
          lamp={"who": "HU LAN", "oil": "1 DAY"}),
        card("ONE BANQUET. ONE CUP.", 1.5),
        # the gate
        S("cg_fortress", 2.0, "pull", ["mist"], None, ["wind"]),
        S("cg_jin", 3.4, "push", ["dust"], ep("JinHao", "Well, well. The lamp boy."), []),
        S("cg_sweep", 2.0, "shake", ["speed", "dust"], ep("Ren", "Broom Form. Sweeping."), ["whoosh"]),
        S("cg_guard_fly", 1.1, "shake", ["debris"], None, ["impact_big"]),
        S("cg_jin_close", 3.0, "push", [], ep("JinHao", "That's a sheathed sword!"), []),
        S("cg_pond", 1.4, "shake", ["drips"], ep("Ren", "Mopping."), ["splash"]),
        S("cg_jin_pond", 1.8, "push", ["drips"], None, []),
        card("THE CRANE DESCENDS", 1.4),
        S("fd_feng", 3.2, "push", ["embers"], ep("Feng", "I've been practicing since the trough"), []),
        S("fd_wings_close", 1.6, "shake", ["speed", "glow"], ep("Feng", "Fourth Wing!"), ["whoosh"]),
        S("fd_slash", 1.0, "shake", ["sparks", "flash"], None, ["impact_big"]),
        S("fd_count", 2.2, "push", ["slowmo"], ep("Ren", "One. Two. Three."), ["heartbeat"]),
        S("fd_snuff", 1.0, "shake", ["flash", "glow"], ep("Ren", "Snuff."), ["impact_big"]),
        S("fd_wings_break", 1.4, "pull", ["sparks"], None, ["glass_fall"]),
        card("HOLD THE STAIRS", 1.4),
        S("fi_jun_throw", 3.6, "shake", ["speed", "sparks"], ep("Jun", "Nobody gets past! I'm a wall!"), []),
        S("fi_duck", 1.0, "shake", ["flash", "sparks"], None, ["quack", "impact_big"]),
        S("fi_eel", 4.4, "push", ["drips", "mist"], ep("Eel", "Little keeper. You're late."), []),
        S("fi_undertow", 1.4, "shake", ["bubbles"], ep("Eel", "Black Undertow!"), ["water_surge"]),
        # cut at the peak
        S("black", 1.0, None, [], None, []),
        S("hk_drink", 2.6, "push", ["slowmo", "flicker"], ep("Narrator", "So I drank it."), ["heartbeat"]),
        S("title", 4.6, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]
