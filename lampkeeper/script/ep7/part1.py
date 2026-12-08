# THE LAMP KEEPER RETURNS — Episode 7 "Nine Peaks: Finals" — part 1
# (hook → title → four days → Lan's lesson → the letter (unopened) → lotus pond: Mo Qiu (SKIRMISH) → the man from the north (WORDLESS))
# v = staging key (script/ep7/stage_src.py); cam: wide | two | close | push | pull | shake | tiltup ; act = puppet action.

# ───────────────────────── S01 HOOK — THE LANTERN ARENA ─────────────────────────
scene("s01", "Hook — The lantern arena", "arena_wind", "hook")
B(1.8, "hook_lanterns", ["wind", "crowd_far", "fire_crackle"], cam="pull", fx=["embers"])
L("Narrator", "In my first life, the Nine Peaks finals had a winner. I watched him lift the cup from the cheap seats with a broken arm.", "cold",
  v="hook_lanterns", cam="push", fx=["embers"])
L("Narrator", "In this life, the arena was on fire before anyone got that far. And the man trying to kill me was wearing a mask made of coins.", "cold",
  v="hook_collector", cam="close")
L("Collector", "Bai Ren. Sixty-one years outstanding. Payment is due.", "deep", ["coins"], v="hook_collector", cam="close")
B(0.5, "hook_chain", ["chain_whip", "whoosh"], cam="shake", fx=["speedlines", "smear"])
B(0.45, "hook_clash", ["sword_clash", "impact_big"], cam="shake", fx=["impact", "sparks"])
B(0.5, "hook_ren_flame", ["flame_whoof"], cam="push", fx=["glow", "embers"])
L("System", "Warning! Debt collection in progress. Please do not resist the collector. Resistance is billed separately!", "cheerful",
  ["glitch"], v="hook_ren_flame", fx=["glitch"],
  win={"kind": "glitch", "title": "WARNING", "rows": ["DEBT COLLECTION", "Debtor: Bai Ren", "Resistance: billed separately"]})
L("Narrator", "Four days earlier, I still thought I was the one keeping the books.", "heavy", v="hook_lanterns", cam="pull", fx=["embers"])
B(0.8, "black", ["silence"], fx=["fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 FOUR DAYS ─────────────────────────
scene("s03", "Four days", "interior_dawn", "family")
B(1.6, "inn_room", ["rain_light", "birds"], cam="pull", fx=["rays"], overlay={"text": "FOUR DAYS", "style": "day"})
L("Narrator", "Four days. The rain had stopped, and Ah-Mei had started on paper lanterns, because she said boats were for summer.", "quiet",
  v="room_ahmei", cam="close")
L("AhMei", "Brother Ren, this one's yours. I made it crooked on purpose, so you can find it.", "bright", ["paper_rustle"], v="room_ahmei",
  cam="close", act="give")
L("Ren", "Why would I lose it?", "soft", v="room_ren_ahmei", cam="two")
L("AhMei", "Because you lose everything that isn't a sword.", "bright", v="room_ren_ahmei", cam="two")
L("Narrator", "She wasn't wrong. In my first life I lost a sect, a master, and a little girl I never learned the name of. I kept the sword.", "cold",
  v="room_ren", cam="close")
L("System", "Reminder! Ah-Mei. Four days remaining. Have you considered a farewell gift? Lanterns are popular this season!", "cheerful", ["chime"],
  v="room_ren", win={"kind": "redink", "title": "REMINDER", "rows": ["AH-MEI · 61 YEARS", "Four days remaining", "Lanterns are popular"]})
L("Narrator", "I'd started folding the System's reminders into very small squares in my head. It didn't help. They kept unfolding.", "quiet",
  v="room_ren", cam="push")
L("Jun", "Good news! I've improved the duck.", "proud", v="room_jun", cam="close")
L("Lan", "Is it smaller?", "dry", v="room_lan", cam="close")
L("Jun", "It's louder.", "proud", v="room_jun", cam="close")
L("Lan", "Heaven help the finals.", "dry", v="room_lan", cam="close")
L("Narrator", "Tao Ming laid out breakfast. Five bowls, five spoons, his gloves folded beside his own like a second pair of hands.", "quiet",
  v="room_tao", cam="close")
L("Narrator", "He'd hummed the three notes twice since the arena. Both times, he stopped when he saw me listening.", "cold", v="room_tao", cam="push")
L("Tao", "Master, the bracket's posted. Ren has the Lotus Pavilion heir in the morning. Mo Qiu.", "soft", v="room_tao", cam="close")
L("Lan", "The boy with the fan? I broke his grandfather's fan once. Over his grandfather.", "dry", v="room_lan", cam="close")
L("Tao", "He's heard. He's been telling everyone he'll return the favour.", "soft", v="room_lan_tao", cam="two")

# ───────────────────────── S04 LAN'S LESSON ─────────────────────────
scene("s04", "Fold the flame", "mountain_wind", "resolve")
B(1.6, "yard", ["wind", "bell_far"], cam="pull", fx=["leaves"])
L("Narrator", "Master found me in the yard before the bout, doing what I always did when I was frightened. Practising the thing I was already good at.", "quiet",
  v="yard_ren", cam="close")
L("Lan", "Stop that. You're polishing a knife you've already sharpened.", "gruff", v="yard_lan", cam="close")
L("Lan", "Xue Ning beat you because you spent everything at once. A lamp that burns all its oil in one breath is a torch. Torches go out.", "gruff",
  v="yard_two", cam="two")
L("Ren", "Then what do I do?", "flat", v="yard_ren", cam="close")
L("Lan", "Fold it.", "gruff", v="yard_lan", cam="close", act="talk")
B(1.2, "yard_lan_fold", ["flame_whoof", "paper_rustle"], cam="push", fx=["glow"])
L("Narrator", "She held up one hand, and the flame above her palm folded in on itself. Once. Twice. Like a paper lantern collapsing. It got smaller, and brighter.", "quiet",
  v="yard_lan_fold", fx=["glow"])
L("Lan", "Old Moonwell trick. Nobody uses it. It hurts, and it looks unimpressive until the moment it doesn't.", "gruff", v="yard_lan", cam="close")
L("Ren", "Who taught you?", "flat", v="yard_ren", cam="close")
L("Lan", "Someone who's dead. Chin up, brat. Again.", "gruff", v="yard_lan", cam="close")
L("Narrator", "Chin up. I listened for the echo inside my head. This time, there wasn't one. That frightened me more.", "cold", v="yard_ren", cam="push")
B(1.0, "yard_ren_fold", ["flame_whoof", "glass_ring"], cam="push", fx=["glow"])
L("System", "Skill draft detected! Folded Flame, stage zero. Warning: this technique is not in your catalogue.", "cheerful", ["chime"],
  v="yard_ren_fold", win={"kind": "status", "title": "NEW SKILL?", "rows": ["Folded Flame · stage 0", "Source: unknown", "Not in catalogue"]})

# ───────────────────────── S05 THE LETTER ─────────────────────────
scene("s05", "The letter", "night_mist", "mystery")
B(1.4, "gate_night", ["wind", "lanterns"], cam="pull", fx=["mist"])
L("Narrator", "Xue Ning came to our gate that evening with the red-lamp envelope in her hand, still sealed.", "quiet", v="gate_xn", cam="close")
L("XueNing", "I haven't opened it. The courier said I wouldn't like the handwriting. I thought you should be here when I find out why.", "calm",
  v="gate_two", cam="two")
L("Ren", "Why me?", "flat", v="gate_ren", cam="close")
L("XueNing", "Because it smells like your lamp. Smoke and someone else's oil.", "calm", v="gate_xn", cam="close")
L("Narrator", "She turned it over. In the corner of the seal, pressed into the red wax, was a crescent moon.", "cold", v="ins_seal", cam="push")
L("Ren", "That's the Golden Ledger mint.", "flat", v="gate_ren", cam="close")
L("XueNing", "No. The mint copies this. This is older.", "calm", v="gate_xn", cam="close")
L("XueNing", "Win your bout tomorrow, Keeper. If you lose to Mo Qiu, I'll have to open it alone, and I don't think I should.", "calm",
  v="gate_xn", cam="close")
L("Narrator", "She left. Tao Ming had been standing in the shadow of the gatehouse the whole time. I don't know how long.", "cold", v="gate_tao",
  cam="push")
L("Tao", "Cold night, Senior Brother. I brought you tea.", "soft", v="gate_tao", cam="close", act="give")
L("Narrator", "His gloves were dry. It hadn't rained in two days. I don't know why that was the thing that bothered me.", "cold", v="gate_tao")

# ───────────────────────── S06 LOTUS POND (SKIRMISH) ─────────────────────────
scene("s06", "The lotus heir", "market", "fight")
B(1.4, "lotus", ["crowd", "water_drip"], cam="pull", fx=["petals"])
L("Announcer", "Ring two, the Lotus Terrace! Lotus Pavilion, Mo Qiu, against Moonwell, Bai Ren!", "official", ["gong"], v="lt_elder", cam="close")
L("MoQiu", "Moonwell. The sect that pays its entry fees with church bells. Did you bring your master's fan? I'd like to break it back.", "smug",
  ["crowd_laugh"], v="lt_moqiu", cam="close", act="laugh")
L("Ren", "She'd let you.", "flat", v="lt_ren", cam="close")
L("MoQiu", "Lotus Pavilion doesn't fight on wet ground, little lamp boy. Kneel on the edge, and I'll make it quick and dignified.", "smug",
  v="lt_two", cam="two")
L("Narrator", "He was very handsome, very rich, and standing with his heels half a step from the pond. Someone should have told him that years ago.", "dry",
  v="lt_two", cam="two")
L("Announcer", "Begin!", "shout", ["gong"], v="lt_elder", cam="close")
B(0.5, "sk_mq_fan", ["fan_snap", "whoosh"], fx=["speedlines", "smear"])
B(0.45, "sk_mq_clash", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
L("MoQiu", "Hundred Petal Fan! Count them as they cut you!", "smug", ["whoosh_thin"], v="sk_mq_petals", fx=["petals", "speedlines"])
B(0.5, "sk_ren_wick", ["cloth_snap"], fx=["afterimage"])
B(0.4, "sk_ren_dodge2", ["whoosh"], cam="shake", fx=["afterimage", "speedlines"])
L("Narrator", "A hundred petals. Ninety-nine of them were decoration. I stepped around the one that wasn't.", "cold", v="sk_ren_wick", fx=["slowmo"])
B(0.4, "sk_mq_fan2", ["fan_snap", "whoosh_thin"], fx=["smear", "speedlines"])
B(0.4, "sk_sheath_tap", ["wood_knock", "impact_small"], cam="shake", fx=["impact"])
B(0.4, "sk_heel_tap", ["wood_knock", "impact_small"], cam="shake", fx=["impact"])
B(1.0, "sk_mq_splash", ["water_splash_big", "crowd_roar"], cam="shake", fx=["splash"])
L("Narrator", "One tap on the wrist for the fan. One on the heel for the dignity. The pond did the rest.", "dry", v="sk_mq_pond", cam="push")
B(1.0, "sk_mq_pond", ["crowd_laugh", "water_drip"], cam="close", act="shock")
L("MoQiu", "You... you can't... my father will...", "sputter", v="sk_mq_pond", cam="close")
L("Lan", "Tell your father the water's lovely. He can come and break my fan himself.", "dry", ["crowd_laugh"], v="lt_lan", cam="close", act="smile")
L("Announcer", "Mo Qiu has... left the ring. Wetly. Moonwell advances to the finals!", "official", ["crowd_roar"], v="lt_elder", cam="close")
L("Jun", "Somebody write it down! Two Moonwell victories involving water this week!", "delighted", v="lt_jun", cam="close")
L("System", "Achievement unlocked! Young Master Dunked. Reward: one enemy for life. Congratulations!", "cheerful", ["chime"], v="lt_ren",
  win={"kind": "info", "title": "ACHIEVEMENT", "rows": ["Young Master Dunked", "Reward: one lifelong enemy", "Congratulations!"]})

# ───────────────────────── S07 THE MAN FROM THE NORTH (WORDLESS) ─────────────────────────
scene("s07", "The man from the north", "market", "lament")
B(2.2, "river_market", ["crowd_far", "water_drip", "bell_far"], cam="pan", fx=["lanterns"])
B(2.6, "rm_feng", ["crowd_far"], cam="push", fx=["lanterns"])
B(2.4, "rm_ren_still", ["heartbeat"], cam="close", fx=["lanterns"])
B(2.6, "rm_feng_laugh", ["crowd_laugh"], cam="close", fx=["lanterns"])
B(2.2, "rm_ren_step", ["foot_slide"], cam="push")
B(2.0, "rm_feng_gone", ["crowd_far", "bell_far"], cam="pull", fx=["lanterns"])
B(2.4, "rm_ren_low_cut", ["wind"], cam="close", act="look_up")
B(1.4, "rm_ren_low_cut", ["silence"], fx=["fadeout"])
