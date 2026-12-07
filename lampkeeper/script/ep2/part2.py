# part 2 — day 3 (Tao, roof), day 4 (rule four — midpoint), the Patriarch, day 5 (fight 2: the sleeve)

# ───────────────────────── S06 DAY THREE — THE KINDEST QUESTION ─────────────────────────
scene("s06", "Day three — A kind question", "interior_dusk", "mystery")
B(1.4, "tm_hall", ["footsteps"], cam="push", fx=["dust", "rays"], overlay={"text": "DAY THREE", "style": "day"})
L("Tao", "Little brother. Master asked me to carry her reply to the Iron Crane tomorrow. She's accepting the banquet.", "soft",
  v="tm_tao", cam="push", fx=["rays"])
L("Ren", "Of course she is.", "flat", v="tm_ren", cam="push")
L("Tao", "And I noticed something strange this morning. There's a new lamp on the founder's plinth. I've never seen anything on that plinth.", "soft",
  v="tm_tao_plinth", cam="push")
L("Tao", "Whose is it?", "soft", v="tm_tao")
B(1.8, "tm_ren", ["heartbeat"], cam="push")
L("Ren", "Mine. Master made it for me. After the flood. For luck.", "flat", v="tm_ren")
L("Tao", "That's lovely. She never made one for me.", "soft", v="tm_tao_smile", cam="push")
L("Tao", "Good news, by the way. A merchant from the coast wrote to me. He says he has the cure for my mother. He only wants a small favor.", "soft",
  v="tm_tao_smile")
L("Ren", "What kind of favor?", "careful", v="tm_ren")
L("Tao", "Directions, mostly. He's new to the mountain.", "soft", v="tm_tao_smile")
L("Narrator", "He asked it the way you ask about the weather.", "quiet", v="tm_glove", cam="push", fx=["slowmo"])
L("Narrator", "Nobody on a mountain asks about the weather. They just look up.", "cold", v="tm_glove")
B(1.4, "tm_tao_back", ["footsteps"], cam="drift", lamp={"who": "TAO MING", "oil": "38 YEARS"})

# ───────────────────────── S07 THE ROOF — SALT ─────────────────────────
scene("s07", "Salt", "night_roof", "family")
L("Jun", "Behold. Forty-two thunder ducks. The little ones drew them. I'm a legend, Ren. A legend with a duck.", "proud",
  v="rf_jun", cam="push", fx=["fireflies"])
L("Ren", "They're beautiful.", "dry", v="rf_ren", cam="push")
L("Jun", "That one's a horse.", "offended", v="rf_jun")
L("Jun", "Hey. Fifty-four years. That's what you said my lamp says. Fifty-four. I'm going to be so old. I'm going to be unbearable.", "delighted",
  v="rf_wide", cam="drift", fx=["fireflies"], lamp={"who": "LU JUN", "oil": "54 YEARS"})
L("Ren", "You're already unbearable.", "dry", v="rf_ren")
L("Jun", "Yes, but with wrinkles. Imagine the authority.", "proud", v="rf_wide")
L("Jun", "You're going to the banquet, aren't you? With Master. Everybody's whispering about it.", "quiet", v="rf_jun_moon", cam="push")
L("Ren", "Somebody has to taste the wine.", "dry", v="rf_ren")
L("Jun", "Ren. The Iron Crane hates us. You threw their heir in a trough. If they want you dead, they won't use a sword. They'll use a smile.", "quiet",
  v="rf_jun_moon")
L("Ren", "Then I'll smile back.", "dry", v="rf_ren")
L("Jun", "You don't know how. I've seen you try. It looks like a cat being sick.", "dry", v="rf_jun")
L("Ren", "Jun. One more promise.", "serious", v="rf_ren", cam="push")
L("Jun", "Last time I promised you something, I slapped a Tide Lord with a duck.", "dry", v="rf_jun")
L("Ren", "If water ever comes up through the floor of the Hall, don't fight it. Go to Granny Su's kitchen. Bring the salt. All of it.", "serious",
  v="rf_ren", cam="push")
L("Jun", "Salt.", "flat", v="rf_jun")
L("Ren", "Salt.", "serious", v="rf_ren")
L("Jun", "You've gone strange, you know that? Since the morning you hugged Master. Strange like an old man in a young man's coat.", "quiet",
  v="rf_jun_moon", cam="push")
L("Jun", "Fine. Salt. I'll bring the whole jar and the cook with it.", "soft", v="rf_jun_moon")
L("Narrator", "In my old life, Lu Jun died on the north stairs at nineteen. Now he gets fifty-four years.", "warm", v="rf_wide", cam="pull",
  fx=["fireflies"])
L("Narrator", "I'd been so happy about it. I never once asked where they came from.", "heavy", v="rf_ren", cam="push")

# ───────────────────────── S08 DAY FOUR — RULE FOUR (MIDPOINT) ─────────────────────────
scene("s08", "Day four — Rule four", "interior_dawn", "tension")
B(1.4, "r4_hall", ["chime_soft"], cam="push", fx=["dust"], overlay={"text": "DAY FOUR", "style": "day"})
L("Ren", "Lamp. Jun's fifty-four years. Where did they come from?", "hard", v="r4_ren", cam="push")
L("System", "Congratulations, Keeper! You have reached the Kindling realm. Your wick is fifteen percent less broken!", "cheerful", ["chime"],
  v="r4_window", cam="drift", fx=["glow"],
  win={"kind": "reward", "title": "REALM ADVANCE", "rows": ["SPARK  →  KINDLING", "Wick: 15%", "New clearance: RULE 4"]})
L("System", "New clearance unlocked. Displaying rule four.", "cheerful", ["ui_tick"], v="r4_window")
B(1.2, "r4_rule", ["low_boom"], cam="push", fx=["glow"],
  win={"kind": "hidden", "title": "RULES OF SERVICE", "rows": ["4. OIL IS CONSERVED.",
                                                              "A lamp can only be filled from another lamp."]})
L("System", "Rule four. Oil is conserved. A lamp can only be filled from another lamp.", "gentle", v="r4_rule")
L("Ren", "Another lamp.", "flat", v="r4_ren", cam="push")
L("System", "Twelve lamps went out on the Drowning Night, Keeper. Their remaining years had to go somewhere. Oil never just disappears.", "gentle",
  v="r4_rows", cam="panr", fx=["dust"],
  win={"kind": "info", "title": "TRANSFER RECORD", "rows": ["ELDER GAO · 11 yrs", "PEI LIN · 9 yrs", "PEI SHU · 9 yrs",
                                                            "GRANNY SU's grandson · 6 yrs", "… 8 more",
                                                            "→ LU JUN · 54 YEARS"]})
B(2.2, "r4_ren_face", ["heartbeat"], cam="push", fx=["slowmo"])
L("Narrator", "Elder Gao, who snored through prayers. The Pei twins, who blamed the monkeys.", "heavy", v="r4_rows", cam="push")
L("Narrator", "I didn't save Jun. I traded for him. Twelve for one, and nobody asked me to sign.", "heavy", v="r4_ren_face", cam="push")
L("System", "Somebody always pays for oil, Keeper. We did mention it.", "gentle", v="r4_ren_face")
L("Ren", "You knew. When I saved him, you knew what it would cost.", "hard", v="r4_ren", cam="push")
L("System", "You didn't ask, Keeper. You never ask what things cost. You just pay. It's one of your best qualities!", "gentle", v="r4_window")
L("Narrator", "Granny Su's grandson was six. He'd been sleeping in the room under the bell tower. I'd sent Jun to that bell tower.", "heavy",
  v="r4_rows", cam="push")
L("Narrator", "Nobody blamed me. Nobody knew to.", "heavy", v="r4_ren_face")
L("Ren", "And Master's thirty-two days? The ones in my lamp?", "hard", v="r4_ren", cam="push")
L("System", "Yours now! A lamp can only be filled from another lamp. Hers can be filled from any lamp you can touch.", "cheerful",
  v="r4_window", cam="push")
L("Ren", "Any lamp.", "quiet", v="r4_ren")
L("System", "Any lamp, Keeper! Friends. Strangers. Enemies. Oil doesn't check whose it was.", "cheerful", v="r4_window")
L("Narrator", "Feng Tai had twenty-three years. He'd be sitting right beside her at the banquet.", "cold", v="r4_feng_memory", cam="push",
  fx=["sepia"], lamp={"who": "FENG TAI", "oil": "23 YEARS"})
L("Narrator", "That was the first time I thought it. It wasn't the last.", "cold", v="r4_ren_face", cam="push")

# ───────────────────────── S09 THE PATRIARCH CHANGES THE QUESTION ─────────────────────────
scene("s09", "The Patriarch changes the question", "temple_water", "villain")
B(1.8, "vy_temple", ["drip", "low_drone"], cam="pull", fx=["mist"])
L("Eel", "Patriarch. The boy made the Golden Ledger kneel in mud. He knew the bead. He knew the clause.", "pained", v="vy_eel", cam="push")
L("YanShu", "Of course he did. He's not guessing, Eel. He's remembering.", "velvet", v="vy_yanshu", cam="push", fx=["mist"])
L("YanShu", "And a man who remembers the future has one weakness. He thinks the future is a road.", "velvet", v="vy_yanshu_close", cam="push")
L("YanShu", "Stop asking what he knows. Ask what he changed.", "velvet", v="vy_yanshu_close")
L("YanShu", "Keepers don't have lamps. They tend them. So if a new lamp appeared on that mountain last week...", "velvet",
  v="vy_bowl", cam="push", fx=["ripple"])
L("YanShu", "...the reader is sitting beside it.", "soft", ["low_boom"], v="vy_bowl")
L("Eel", "Our friend on the mountain says there's a new lamp. On the founder's plinth.", "hiss", v="vy_eel")
L("YanShu", "Then send the Bride. The Ferryman has gone home to his daughter. Let him row.", "velvet", v="vy_yanshu", cam="push")
L("Eel", "And if the Bride finds the lamp, Patriarch? Do we kill the reader?", "hiss", v="vy_eel")
L("YanShu", "Kill him? Eel. He's the first interesting thing that's happened in three hundred years.", "velvet", v="vy_yanshu_close", cam="push")
L("YanShu", "No. Frighten him. A frightened keeper reads the rules very carefully. And sooner or later, he finds rule four.", "velvet",
  v="vy_yanshu_close")
L("YanShu", "Every keeper who finds rule four makes the same choice I made. I'd like to watch him make it.", "soft", v="vy_moon", cam="push")
B(1.4, "vy_bride", ["water_rise"], cam="push", fx=["mist", "drips"])
L("YanShu", "And Eel. Send the Iron Crane a gift for their banquet. Forty jars of Moon-Dew. With my compliments. Unsigned.", "velvet",
  v="vy_yanshu_close", cam="push")
L("Eel", "Poisoned?", "hiss", v="vy_eel")
L("YanShu", "Eel. I don't poison wine. I just make sure someone thirsty is standing near it.", "velvet", v="vy_moon", cam="pull")

# ───────────────────────── S09b THE CRANE'S CELLAR ─────────────────────────
scene("s09b", "Forty jars", "interior_dusk", "villain_light")
B(1.4, "ic_jars", ["footsteps"], cam="push", fx=["dust", "rays"])
L("Servant", "Young Master. Forty jars of Moon-Dew arrived at the gate. No name. No seal. Only a note: for the honored guests.", "nervous",
  v="ic_feng", cam="push")
L("Feng", "Moon-Dew. That's a coastal wine. Nobody on the coast likes us.", "cold", v="ic_feng")
L("Servant", "Shall I send them back?", "nervous", v="ic_feng")
L("Feng", "And insult a friend I haven't met yet? No. Put the best jar on the high table.", "cold", v="ic_feng_close", cam="push")
L("Feng", "Beside Instructor Hu. A woman who survives a flood deserves a good drink.", "smug", v="ic_feng_close")
B(1.6, "ic_jar_close", ["silence"], cam="push", fx=["slowmo"])

# ───────────────────────── S10 DAY FIVE — FIGHT 2: THE SLEEVE ─────────────────────────
scene("s10", "Day five — Touch my sleeve", "rain_yard", "battle")
B(1.6, "dl_yard", ["thunder"], cam="pull", fx=["rain"], overlay={"text": "DAY FIVE", "style": "day"})
L("Ren", "Let me go to the banquet in your place, Master.", "serious", v="dl_ren", cam="push", fx=["rain"])
L("Lan", "No.", "flat", v="dl_lan", cam="push", fx=["rain"])
L("Ren", "You can't lift your arm above your shoulder.", "serious", v="dl_ren")
L("Lan", "I don't need to lift it above my shoulder to beat you, brat.", "dry", v="dl_lan")
L("Lan", "Fine. One chance. Touch my sleeve before this stick of incense burns out, and you carry my sword to the Iron Crane. Miss, and you stay home and sweep.", "command",
  v="dl_incense", cam="push", fx=["rain", "smoke"])
L("System", "Side quest! The Red Kite's Sleeve. Reward: Lampfire Scripture, Form Two. Failure: she goes to the banquet.", "cheerful",
  ["chime"], v="dl_incense", win={"kind": "quest", "title": "SIDE QUEST", "rows": ["THE RED KITE'S SLEEVE",
                                                                                   "Touch Hu Lan's sleeve.",
                                                                                   "Reward: Lampfire Scripture — Form 2",
                                                                                   "Failure: she goes to the banquet"]})
L("Narrator", "No Memory Oil penalty this time. The System had found something I'd hate losing more.", "cold", v="dl_ren", cam="push")
B(0.6, "dl_ren_dash", ["whoosh"], cam="panr", fx=["speed", "rain"])
B(0.5, "dl_tap", ["impact"], cam="shake", fx=["flash", "impact"])
B(1.2, "dl_ren_mud", ["splash"], cam="shake", fx=["rain"])
L("Lan", "One. You ran at me like a dog at a cart. I taught you better.", "dry", v="dl_lan_stand", cam="push", fx=["rain"])
L("Ren", "Wick Step.", "strain", ["whoosh"], v="dl_wickstep", cam="panl", fx=["afterimage", "speed", "rain"])
B(0.5, "dl_lan_turn", ["whoosh"], cam="panr", fx=["speed", "rain"])
B(0.6, "dl_tap", ["impact_big"], cam="shake", fx=["flash", "impact"])
B(1.0, "dl_ren_mud", ["splash"], cam="shake", fx=["rain"])
L("Lan", "Two. Stepping in the gap of my breath? Cute. I learned to breathe wrong on purpose when I was twelve.", "dry",
  v="dl_lan_stand", cam="push", fx=["rain"])
L("Narrator", "Half the incense was gone. My lip was split. My bad arm had opened again under the bandage.", "pain", v="dl_ren_blood",
  cam="push", fx=["rain"])
L("System", "Flame at forty percent. Pride at zero percent!", "cheerful", v="dl_ren_blood",
  win={"kind": "warn", "title": "WARNING", "rows": ["FLAME: 40%", "PRIDE: 0%"]})
L("Narrator", "She was faster than I remembered. Or I remembered her slower, because by the end, she was.", "heavy", v="dl_lan_close", cam="push",
  fx=["rain"])
L("Narrator", "But I had fifteen years of watching Hu Lan. And Hu Lan has a tell.", "cold", v="dl_memory", cam="drift", fx=["sepia"])
L("Narrator", "When she's about to finish a fight, she hums. Three notes. The same three notes, every time. She doesn't know she does it.", "quiet",
  v="dl_memory", cam="push", fx=["sepia"])
B(1.2, "dl_lan_hum", ["silence"], cam="push", fx=["rain", "slowmo"])
B(2.6, "dl_lan_hum", ["hum3"], cam="push", fx=["rain", "slowmo"])
L("Narrator", "I knew those notes. I'd heard them somewhere else, too. Somewhere I couldn't place.", "quiet", v="dl_ren_eyes", cam="push",
  fx=["rain"])
L("Narrator", "On the third note, she steps in. Always.", "cold", v="dl_ren_eyes")
B(0.6, "dl_lan_strike", ["sword_ring"], cam="shake", fx=["speed", "rain", "embers"])
B(1.0, "dl_slide", ["whoosh"], cam="panr", fx=["slowmo", "rain"])
B(1.6, "dl_touch", ["heartbeat"], cam="push", fx=["slowmo", "rain"])
B(1.4, "dl_lan_shock", ["silence"], cam="push", fx=["rain"])
L("Lan", "Where did you learn to read me?", "quiet", v="dl_lan_shock", cam="push")
L("Ren", "From you.", "quiet", v="dl_ren_close", cam="push")
L("Lan", "I don't remember teaching you that.", "quiet", v="dl_lan_shock")
L("Ren", "You will.", "quiet", v="dl_ren_close")
L("Lan", "I'll pretend that made sense. You carry my sword. I ride in the second carriage. And if I see you drink anything at that table, brat, I will kill you myself.", "gruff",
  v="dl_lan_smile", cam="push", fx=["rain"])
L("System", "Quest complete! Lampfire Scripture, Form Two: Lantern Ward. A flame that water cannot drown. Three breaths only.", "cheerful",
  [], v="dl_ren_close", win={"kind": "reward", "title": "QUEST COMPLETE", "rows": ["THE RED KITE'S SLEEVE",
                                                                                       "LAMPFIRE SCRIPTURE — Form 2: LANTERN WARD",
                                                                                       "A flame water cannot drown. 3 breaths."]})
B(2.0, "dl_lan_walk", ["chime3"], cam="pull", fx=["rain"])
L("Narrator", "The System's victory chime played. Three notes.", "quiet", v="dl_lan_walk", cam="pull", fx=["rain"])
L("Narrator", "I told myself it was a coincidence. Lamp keepers are terrible at telling themselves things.", "quiet", v="dl_lan_walk")
L("Lan", "Arm. Now. You bled on my favorite sleeve.", "gruff", v="dl_bandage", cam="push", fx=["rain"])
L("Ren", "You hit me eleven times.", "pained", v="dl_bandage")
L("Lan", "Twelve. You missed one. That's the one that worries me.", "gruff", v="dl_bandage")
L("Narrator", "Same knot as last week. Same knot as the last fifteen years. Her hands didn't shake once. Mine did.", "quiet", v="dl_bandage", cam="push")
