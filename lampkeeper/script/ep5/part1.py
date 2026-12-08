# THE LAMP KEEPER RETURNS — Episode 5 "The Ferry Goes Back" — part 1 (hook → eight days → the paper boat → Willow Ferry → the ferryman's daughter)
# speakers: Narrator Ren System SystemLan Lan Jun Tao YinYu YanShu WuShen Eel AhMei PeiLang Boatman Mother

# ───────────────────────── S01 HOOK — THE FERRY ─────────────────────────
scene("s01", "Hook — The ferry", "storm_sea", "hook")
B(1.4, "h5_sea", ["low_drone", "water_splash_big"], cam="pull", fx=["mist", "rain"])
L("WuShen", "Last chance to get off, Keeper. Past the third buoy, the water learns your name.", "gravel", v="h5_wushen", cam="push",
  fx=["rain", "mist"])
L("Ren", "Row.", "cold", v="h5_ren", cam="push", fx=["rain"])
L("Narrator", "The Third Tide of the Drowned Moon, rowing me to the bottom of the sea. A month ago, he'd tried to drown everyone I loved.", "cold",
  v="h5_sea", cam="pull", fx=["rain", "mist"])
L("System", "Notice! You are now leaving Heaven's sight. Your flame is very imp...", "cheerful", ["glitch"], v="h5_moon",
  fx=["glitch"], win={"kind": "glitch", "title": "NOTICE",
                      "rows": ["LEAVING HEAVEN'S SIGHT", "Signal: weak", "Your flame is very imp█"]})
L("Narrator", "The Ferryman had offered me the truth about the moon. In my old life, I never asked.", "cold", v="h5_moon",
  cam="push", fx=["mist"])
L("Narrator", "In this one, I would have paid anything not to know.", "heavy", v="h5_pillar", cam="tiltup", fx=["rays", "glow"])
B(1.0, "h5_pillar", ["nova", "low_boom"], cam="shake", fx=["flash", "glow"])
B(0.8, "black", ["silence"], fx=["fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 EIGHT DAYS ─────────────────────────
scene("s03", "Eight days", "interior_dawn", "family")
B(1.6, "ed_dawn", ["bell_far", "wind"], cam="pull", fx=["mist", "rays"],
  overlay={"text": "EIGHT DAYS TO THE QUALIFIERS", "style": "day"})
L("Narrator", "Eight days until the Nine Peaks qualifiers. Eight days until a woman I'd never met woke up at the bottom of the sea. Once.", "cold",
  v="ed_dawn", cam="pull", fx=["mist"])
L("Narrator", "Every morning since the jade rain, Tao Ming poured the tea. Left hand. New gloves. He'd stopped humming.", "quiet",
  v="mt_pour", cam="push", fx=["rays"])
L("Lan", "Brat. You've got the face.", "gruff", v="ed_lan", cam="push")
L("Ren", "What face, Master?", "flat", v="ed_ren")
L("Lan", "The one you make right before you do something stupid and noble. You made it at six, right before you fought a goose.", "dry",
  v="ed_lan", cam="push")
L("Jun", "He lost to the goose.", "delighted", v="ed_jun", cam="push")
L("Ren", "It was a big goose.", "flat", v="ed_ren")
L("Lan", "It was a duckling, brat.", "smug", v="mt_lan", cam="push")
L("Narrator", "She ate with her left hand too. Her right still wouldn't rise above her shoulder. A year of borrowed oil doesn't give you back your arm.", "quiet",
  v="ed_lan_arm", cam="push", lamp={"who": "HU LAN", "oil": "1 YEAR"})
L("Jun", "Big news. I've solved the wet talisman problem. I waxed it. Nine Heavens Thunder Talisman. Waterproof edition.", "proud",
  v="ed_jun_wax", cam="push")
L("Lan", "That's a candle, Jun.", "flat", v="mt_lan")
L("Jun", "It's a candle with a duck on it. Which makes it a weapon.", "proud", v="ed_jun_wax")
L("Lan", "And the qualifiers, brat. Seven days. The Censorate withdrew the fine, the Crane sent a letter of support, and somebody has paid our entry fee anonymously. Somebody with a very large horse.", "dry",
  v="ed_lan", cam="push")
L("Ren", "Feng Tai.", "flat", v="ed_ren")
L("Lan", "I said anonymously. Which means you'll thank him in person and pretend you don't know.", "smug", v="mt_lan")
B(1.4, "ed_well", ["drip", "wind"], cam="push", fx=["mist"])
L("Narrator", "After breakfast I found Tao at the well, rinsing cups that were already clean.", "quiet", v="ed_tao_well", cam="push")
L("Ren", "Eight days, Senior Brother.", "quiet", v="ed_ren_well")
L("Tao", "Seven and a half. I count in halves now. It makes it feel longer.", "soft", v="ed_tao_well")
L("Ren", "Where is she? Exactly.", "hard", v="ed_ren_well", cam="push")
L("Tao", "The Drowned Hall. Under the sea past Willow Ferry, where the cliffs go down forever. Nobody swims there. You can only be carried.", "soft",
  v="ed_tao_close", cam="push")
L("Tao", "One boat makes that crossing. It belongs to the Third Tide.", "soft", v="ed_tao_close")
L("Ren", "The Ferryman.", "cold", v="ed_ren_well")
L("Tao", "He's loyal, Ren. The only truly loyal man the Patriarch has. He'd never row you down there.", "soft", v="ed_tao_close")
L("Ren", "He owes me a crossing.", "cold", v="ed_ren_well", cam="push")
L("Narrator", "Tao dried a cup. Then the same cup again. His gloves left a damp ring on the stone.", "quiet", v="ed_gloves", cam="push",
  fx=["drips"])
L("Narrator", "Damp gloves. I noticed it, and I filed it away. That's what you do with the people you've already forgiven.", "cold",
  v="ed_gloves")
L("System", "New main quest! The Ferry Goes Back. Bring Tao Mei-Lin home. Time limit: eight days. Failure: we'd rather not say!", "cheerful",
  ["chime"], v="ed_window", win={"kind": "main", "title": "MAIN QUEST",
                                 "rows": ["THE FERRY GOES BACK", "Bring Tao Mei-Lin home", "Time limit: 8 days",
                                          "Failure: we'd rather not say"]})

# ───────────────────────── S04 THE PAPER BOAT ─────────────────────────
scene("s04", "The paper boat", "night_mist", "mystery")
B(1.6, "pb_well", ["drip", "low_drone"], cam="push", fx=["mist", "ripple"])
B(1.6, "pb_boat", ["bell_far"], cam="push", fx=["mist", "glow"])
L("Narrator", "That night, something came up the well. Against the current. Wells don't have currents.", "cold", v="pb_boat", cam="push",
  fx=["mist"])
B(1.4, "pb_open", ["paper"], cam="push")
L("Narrator", "A paper boat, folded by small hands. Inside, in an old man's careful brush:", "quiet", v="pb_open")
L("WuShen", "The ferry still owes one crossing. Willow Ferry. Tomorrow's evening tide. Come alone. Bring salt.", "gravel",
  v="pb_letter", cam="push", fx=["mist"])
L("Narrator", "I hadn't written to him. I hadn't told anyone where I wanted to go. Anyone but Tao.", "cold", v="pb_ren", cam="push")
B(1.2, "k_tao", ["footsteps"], cam="push", fx=["flicker"])
L("Ren", "Senior Brother. I'm going to Willow Ferry. The day after tomorrow, on the dawn tide.", "quiet", v="pb_tao", cam="push")
L("Tao", "Why are you telling me this?", "soft", v="pb_tao")
L("Ren", "Because he'll ask you. And if you lie to him, she pays for it. So don't lie. Tell him exactly what I said.", "quiet",
  v="pb_ren_tao", cam="push")
L("Narrator", "Tao looked at me for a long time. Then he did something I hadn't seen since the jade rain. He smiled with his eyes.", "quiet",
  v="pb_tao_smile", cam="push")
L("Tao", "The day after tomorrow. The dawn tide. I'll remember it exactly.", "soft", v="pb_tao_smile")
L("Narrator", "The paper boat said tomorrow evening. I've never been a good liar. But I'd learned to be precise.", "cold", v="pb_ren")
B(1.2, "pb_salt", ["paper", "footsteps"], cam="push", fx=["dust"])
L("Lan", "Going somewhere with four bags of my kitchen salt, brat?", "dry", v="pb_lan_door", cam="push")
L("Ren", "Fishing, Master.", "flat", v="pb_ren_bag")
L("Lan", "Fishing. With salt. You're going to pickle them alive?", "dry", v="pb_lan_door")
L("Lan", "Take the idiot. He's useless here and dangerous on his own. And if you're not back for the qualifiers, I'm entering you in the cooking contest.", "gruff",
  v="pb_lan_door", cam="push")
L("Narrator", "She didn't ask where. She never asked where. She just stood in the doorway until I was out of sight, so I'd know she was standing there.", "warm",
  v="pb_lan_watch", cam="pull", fx=["mist"])

# ───────────────────────── S05 WILLOW FERRY ─────────────────────────
scene("s05", "Willow Ferry", "mountain_day", "villain_light")
B(1.6, "wf_harbor", ["wind", "crowd", "bell_far"], cam="pull", fx=["mist", "rays"], overlay={"text": "WILLOW FERRY", "style": "day"})
L("Narrator", "Willow Ferry. A river mouth, forty boats and one rich family. The last time I came here, I was twenty-seven, and I came for a grave.", "quiet",
  v="wf_harbor", cam="pull", fx=["mist"])
L("Jun", "Remind me why we're dressed as salt merchants?", "whisper", v="wf_jun", cam="push")
L("Ren", "Because we're carrying salt.", "flat", v="wf_ren")
L("Jun", "That's not a disguise. That's just a description.", "whisper", v="wf_jun")
B(1.2, "wf_kick", ["crash", "crowd_gasp"], cam="shake", fx=["dust"])
L("PeiLang", "Whose boat is this? No flag, no rent. The Whale Gate owns this harbor, old man. Even the tide pays us.", "smug",
  v="pl_arrive", cam="push")
L("Boatman", "Young Master Pei, please. It's my brother's boat. He drowned last spring. I'm only keeping it dry for him.", "pleading",
  v="wf_boatman", cam="push")
L("PeiLang", "Then your brother owes two seasons. Pay, or sink.", "smug", v="pl_close", cam="push")
B(1.0, "pl_slap", ["slap", "crowd_gasp"], cam="shake", fx=["impact"])
B(1.4, "wf_paperboats", ["paper", "splash"], cam="push", fx=["drips"])
L("Narrator", "He kicked a basket into the water. It was full of paper boats. A little girl in blue watched them sink, one by one.", "cold",
  v="wf_paperboats", cam="push")
L("Ren", "Pick them up.", "cold", v="wf_ren_step", cam="push")
L("PeiLang", "Excuse me?", "smug", v="pl_close")
L("Ren", "The boats. Pick them up. All of them.", "cold", v="wf_ren_step")
L("PeiLang", "Do you know who my father is, salt boy?", "smug", v="pl_close", cam="push")
L("Ren", "Pei Hong. Master of the Whale Gate. In nine years, he sells this harbor to the Drowned Moon for one string of black pearls.", "cold",
  v="wf_ren_step", cam="push")
L("Ren", "Tell him not to.", "cold", v="wf_ren_step")
L("System", "Opponent! Pei Lang, Whale Gate Sect. Ember Bone realm, upper. Ego: Torch realm.", "cheerful", ["ui_tick"], v="pl_stance",
  win={"kind": "boss", "title": "OPPONENT", "rows": ["PEI LANG", "Whale Gate · Ember Bone realm", "Ego: Torch realm"]})
L("PeiLang", "Whale Breaker Fist!", "shout", ["whoosh_heavy"], v="pl_fist", cam="shake", fx=["speed", "glow"])
L("Narrator", "A whale fist is a big fist. Big fists have big wind-ups. I could see his breath gutter like a candle in a doorway.", "fast",
  v="pl_fist", fx=["slowmo"])
L("Ren", "Wick Step.", "quiet", ["whoosh"], v="wf_wickstep", cam="panr", fx=["speed", "afterimage"])
B(0.8, "pl_miss", ["whoosh_heavy", "crack"], cam="shake", fx=["debris"])
L("PeiLang", "Stand still! Whale Breaker Fist, second form! Breaching Whale!", "shout", ["whoosh_heavy"], v="pl_angry", cam="push",
  fx=["speed"])
B(0.8, "pl_miss", ["crash", "crowd_gasp"], cam="shake", fx=["debris", "dust"])
L("Narrator", "The second form is the first form, but louder. He put a hole in a fish stall. The fish seller didn't look surprised. He'd been paying rent too.", "dry",
  v="wf_crowd", cam="push")
L("Ren", "Snuff.", "quiet", ["snuff", "impact"], v="wf_snuff", cam="shake", fx=["flash", "impact"])
B(1.0, "pl_fall", ["water_splash_big"], cam="shake", fx=["drips"])
B(1.6, "pl_mud", ["drip", "crowd"], cam="push", fx=["drips"])
L("Narrator", "The whale went into the water. The harbor mud at Willow Ferry is famous. Knee-deep, black, and it smells like four hundred years of fish.", "dry",
  v="pl_mud", cam="push")
B(1.4, "pl_boats_head", ["paper", "crowd"], cam="push", fx=["drips"])
L("Jun", "He's got a paper boat on his head. He's got a paper boat on his head!", "delighted", v="wf_jun_laugh", cam="push")
L("Boatman", "Heh. First time the Whale Gate ever paid the tide.", "dry", v="wf_boatman")
L("PeiLang", "You're dead, salt boy! The Whale Gate will be at the qualifiers. I'll find you!", "furious", v="pl_mud", cam="push")
L("Ren", "Bring the boats when you come.", "flat", v="wf_ren_turn")
L("System", "Side quest complete! Low Tide Rent. Reward: one harbor's worth of goodwill. Also, a lifelong enemy! Two for one!", "cheerful",
  ["chime"], v="wf_ren_turn", win={"kind": "reward", "title": "SIDE QUEST COMPLETE",
                                   "rows": ["LOW TIDE RENT", "Reward: harbor goodwill", "Bonus: a lifelong enemy"]})

# ───────────────────────── S06 THE FERRYMAN'S DAUGHTER (wordless) ─────────────────────────
scene("s06", "The ferryman's daughter", "night_mist", "family")
B(1.8, "am_girl", ["drip", "wind"], cam="push", fx=["mist", "rays"])
B(1.8, "am_hand", ["chime_soft"], cam="push", fx=["glow"])
B(2.2, "am_face", ["heartbeat"], cam="push", fx=["slowmo", "rays"], lamp={"who": "AH-MEI", "oil": "61 YEARS"})
B(2.0, "w3_lamp_lift", ["bell_far"], cam="push", fx=["sepia", "flicker"], lamp={"who": "AH-MEI", "oil": "0 DAYS"})
B(2.2, "am_ren_boat", ["heartbeat"], cam="push", fx=["slowmo"])
B(1.8, "am_girl_smile", ["chime_soft"], cam="push", fx=["rays"])
B(1.6, "am_ren_kneel", ["silence"], cam="push", fx=["mist"])
L("WuShen", "She makes them for the dead. So they have something to ride.", "gravel", v="am_wushen", cam="push", fx=["mist"])
L("Narrator", "Row seven. Number one hundred and twelve. In my old life, her lamp went out in a kitchen, under the rice barrels, waiting for her father.", "quiet",
  v="am_girl_smile")
L("Narrator", "In this one, she'd just given me a boat.", "warm", v="am_ren_boat", cam="push")
L("AhMei", "You knocked the whale man in the mud. Papa says I'm not allowed to laugh at people in the mud. So I laughed inside.", "delighted",
  v="am_close", cam="push")
L("WuShen", "Ah-Mei. Go and fold. Eleven more before the tide.", "gentle", v="am_wushen")
L("AhMei", "Eleven. Yes, Papa.", "tiny", v="am_run")
L("WuShen", "Keeper.", "gravel", v="ws_bow", cam="push")
L("Ren", "Ferryman. You wrote before I asked.", "cold", v="ws_ren")
L("WuShen", "Everyone on your mountain talks near water. Wells. Basins. Tea. The Patriarch hears most of it. I hear the rest.", "gravel",
  v="ws_close", cam="push")
L("WuShen", "A son asking how to reach his mother. A boy saying he's owed a crossing. It isn't hard to put together.", "gravel",
  v="ws_close")
L("Ren", "Then you know what I want.", "hard", v="ws_ren", cam="push")
L("WuShen", "The Drowned Hall isn't a crossing, boy. It's a funeral with a long walk in front of it.", "gravel", v="ws_close")
L("WuShen", "Ferryman's rule. The ferry doesn't carry anyone who can't stand on it.", "gravel", v="ws_oar", cam="push")
L("WuShen", "Get on my boat. Stay on it until the incense burns down. Then we'll talk about funerals.", "gravel", v="ws_oar")
