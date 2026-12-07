"""Episode 2 trailer (~80 s): Bride hook → the oil can't go back → nine days → Golden Ledger humiliation →
Hu Lan in the rain → rule four (the temptation) → Drowned Bride montage → cut at the peak → title.
No spoilers past day eight's opening; the letter twist stays in the episode."""


def spec(S, card, ep):
    return [
        # quiet, wet open
        S("hk_water", 3.0, "push", ["drips"], None, ["drip", "low_drone"]),
        S("hk_hall", 4.6, "push", ["mist", "flicker"], ep("Narrator", "There are two kinds of people"), []),
        S("hk_bride", 3.4, "push", ["mist"], ep("Narrator", "Keepers. And people who want"), []),
        S("hk_bride_close", 4.8, "push", ["drips"], ep("MoLing", "Which of you wasn't here"), []),
        S("black", 0.8, None, [], None, []),
        # the hook of the season: give it back
        S("d1_pour", 3.8, "push", ["glow"], ep("Narrator", "So I did the obvious thing."), ["chime_soft"], mark="ret"),
        S("d1_burn", 4.4, "push", ["glow"], ep("System", "Transfer denied!"), [],
          win={"kind": "warn", "title": "OIL TRANSFER", "rows": ["TRANSFER DENIED", "No returns at this time."]}),
        S("d1_window", 5.6, "drift", ["dust"], ep("System", "Main quest reminder! Nine Days."), [],
          win={"kind": "quest", "title": "MAIN QUEST", "rows": ["NINE DAYS", "Keep Hu Lan's lamp burning."]}),
        S("hw_lan_bed", 2.6, "push", ["rays"], None, ["lamp_chime"], lamp={"who": "HU LAN", "oil": "9 DAYS"}),
        # montage
        card("NINE DAYS", 1.4),
        S("gl_jin", 4.0, "pull", ["dust"], ep("JinHao", "Nine thousand taels."), ["crowd"]),
        S("gl_ren", 3.4, "push", ["petals"], ep("Ren", "Young Master Jin. Your abacus is wrong."), []),
        S("gl_jin_strike", 2.2, "shake", ["speed", "glow"], ep("JinHao", "You little gutter lamp."), ["whoosh"]),
        S("gl_beads", 1.2, "shake", ["speed", "sparks"], None, ["impact_big"]),
        S("gl_snuff", 1.1, "shake", ["flash"], None, ["impact_big"]),
        S("gl_jin_mud", 1.6, "push", ["debris"], None, ["splash"]),
        card("THE PRICE OF OIL", 1.4),
        S("dl_lan", 3.6, "push", ["rain"], ep("Lan", "I don't need to lift it above"), ["thunder"]),
        S("dl_tap", 1.1, "shake", ["rain", "flash"], None, ["impact_big"]),
        S("dl_ren_mud", 1.2, "shake", ["rain"], None, ["splash"]),
        S("r4_rule", 5.2, "push", ["glow"], ep("System", "Rule four. Oil is conserved."), [],
          win={"kind": "rule", "title": "RULE 4", "rows": ["OIL IS CONSERVED.", "A lamp can only be filled", "from another lamp."]}),
        S("r4_ren_face", 3.8, "push", ["dust"], ep("System", "Somebody always pays for oil"), []),
        S("r4_window", 5.4, "drift", ["glow"], ep("System", "Any lamp, Keeper!"), []),
        card("WHOSE OIL ARE YOU BURNING?", 1.5),
        S("mb_drain", 1.2, "push", ["drips"], None, ["water_surge"]),
        S("mb_veil", 1.6, "shake", ["speed", "drips"], None, ["splash", "whoosh"]),
        S("mb_kindle", 2.2, "pull", ["embers", "glow"], ep("Ren", "Over here, bride. Kindle."), ["fire_roar"]),
        S("mb_douse", 1.1, "shake", ["steam", "flash"], None, ["splash"]),
        S("mb_wrap", 1.8, "shake", ["bubbles"], ep("MoLing", "Still Water."), ["water_surge"]),
        S("mb_jun", 1.2, "shake", ["speed"], ep("Jun", "SALT!"), []),
        S("mb_salt", 1.1, "shake", ["steam", "sparks"], None, ["hiss_salt"]),
        S("mb_ward", 1.6, "pull", ["embers", "glow"], ep("Ren", "Lantern Ward."), ["fire_whoomp"]),
        S("mb_dash", 0.9, "panr", ["speed", "afterimage"], ep("Ren", "One."), ["whoosh"]),
        S("mb_pin", 0.9, "shake", ["flash", "glow"], ep("Ren", "Snuff."), ["impact_big"]),
        # cut at the peak
        S("black", 1.3, None, [], None, []),
        S("r4_ren", 3.8, "push", ["dust"], ep("Narrator", "That was the first time I thought it."), []),
        S("title", 6.0, "title", [], None, ["bell", "flame_whoof"]),
        S("black", 0.6, None, [], None, []),
    ]
