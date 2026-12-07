# part 3 — fight 2 (Feng Tai, the honourable door) → the ride → fight 3 (the inn) → voluntary oil → black gloves

# ───────────────────────── S10 FIGHT 2 — THE CRANE COURTYARD ─────────────────────────
scene("s10", "Duel: the honourable door", "night_mist", "battle")
B(1.6, "fd_courtyard", ["wind", "crowd"], cam="pull", fx=["wind", "mist"])
L("Narrator", "The Crane courtyard at night. Torches bending in the wind. A hundred guests on the balconies, hoping to see a servant die politely.", "fast",
  v="fd_courtyard", cam="pull", fx=["wind"])
L("System", "Opponent! Feng Tai. Hearth realm, peak. Realm difference: three. Poison in your flame: spreading. Estimated survival: twenty-two percent!", "cheerful",
  ["chime"], v="fd_window", win={"kind": "boss", "title": "OPPONENT", "rows": ["FENG TAI · IRON CRANE HEIR",
                                                                             "Realm: Hearth (peak)", "Your flame: 58% ▼",
                                                                             "Estimated survival: 22%"]})
L("Feng", "I've been practicing since the trough, lamp boy. Every night. You told me my left foot plants early.", "hard",
  v="fd_feng", cam="push", fx=["wind"])
L("Feng", "It doesn't anymore.", "hard", ["wind_burst"], v="fd_feng_wings", cam="pull", fx=["wind", "glow"])
L("Feng", "Iron Crane Descends. Fourth Wing.", "roar", ["whoosh_heavy"], v="fd_feng_wings", cam="pull",
  fx=["wind", "glow", "speed"])
L("Narrator", "Four wing-beats instead of three. White steel qi, sharp enough to shave the torches. He'd fixed the flaw I'd beaten him with.", "fast",
  v="fd_wings_close", cam="push", fx=["wind", "speed"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="fd_wickstep", cam="panr", fx=["speed", "afterimage"])
B(0.6, "fd_slash", ["impact_big"], cam="shake", fx=["flash", "debris"])
L("Narrator", "First wing. I stepped into the gap of his breath. Second wing, I was a hair too slow. The poison made my feet heavy.", "fast",
  v="fd_slash", cam="shake", fx=["speed"])
B(0.6, "fd_ren_hit", ["impact"], cam="shake", fx=["flash"])
L("System", "Flame at fifty percent! Please stop getting hit. It's very bad for business.", "cheerful", v="fd_ren_hit",
  win={"kind": "status", "title": "STATUS", "rows": ["FLAME: 50% ▼", "Poison: spreading"]})
L("Feng", "Get up. I didn't fix my foot for three weeks to beat a sick man in two moves.", "hard", v="fd_feng", cam="push")
L("Narrator", "Three wing-beats and a fourth. The fourth was new. So the fourth had a new flaw. New things always do.", "fast",
  v="fd_ren_up", cam="push", fx=["wind"])
L("Narrator", "To make four beats, he had to breathe twice between the third and the fourth. Once in. And once, very quickly, out.", "fast",
  v="fd_feng_breath", cam="push", fx=["slowmo"])
L("Feng", "Fourth Wing!", "roar", ["wind_burst", "whoosh_heavy"], v="fd_feng_wings", cam="shake", fx=["wind", "speed"])
B(0.5, "fd_slash", ["whoosh"], cam="shake", fx=["speed"])
B(0.5, "fd_wickstep", ["whoosh"], cam="panl", fx=["speed", "afterimage"])
L("Ren", "One. Two. Three.", "calm", v="fd_count", cam="push", fx=["slowmo"])
L("Narrator", "Out.", "cold", v="fd_count", fx=["slowmo"])
L("Ren", "Snuff.", "calm", ["snuff", "impact_big"], v="fd_snuff", cam="shake", fx=["flash", "glow"])
B(0.8, "fd_wings_break", ["glass_fall", "wind"], cam="shake", fx=["sparks", "wind"])
B(1.0, "fd_sword_throat", ["sword_ring"], cam="push", fx=["slowmo"])
L("Narrator", "Her sheath rested on his throat. I never drew it. I wasn't going to draw the Red Kite in the Crane's house.", "quiet",
  v="fd_sword_throat", cam="push")
L("Feng", "The breath. Of course. You see breaths. What are you, lamp boy?", "strained", v="fd_feng_kneel", cam="push")
L("Ren", "Late.", "strained", v="fd_ren_strain", cam="push")
L("Feng", "Then don't be later. Take my horse. The white one. She's faster than anything in my father's stable.", "hard",
  v="fd_feng_kneel", cam="push")
L("Feng", "And I'm coming with you. No guest of the Crane rides into the dark alone. That's also law. I just made it up.", "dry",
  v="fd_feng_up", cam="push")
L("Patriarch", "Tai. If you leave this table, you leave it as a guest of Moonwell. Not my heir.", "cold", ["crowd_gasp"],
  v="fd_patriarch", cam="push")
L("Feng", "Then for tonight, Father, I'm a guest of Moonwell.", "hard", v="fd_feng_up")
L("System", "Duel won! Hidden achievement: The Honourable Door. Reward: Feng Tai's horse. And, possibly, Feng Tai.", "cheerful",
  ["chime"], v="fd_feng_up", win={"kind": "reward", "title": "DUEL WON",
                                  "rows": ["The Honourable Door", "Reward: a white horse", "Bonus: one heir (temporary)"]})

# ───────────────────────── S11 THE RIDE ─────────────────────────
scene("s11", "The ride", "night_mist", "tension")
B(1.6, "rd_horses", ["wind", "footsteps"], cam="panr", fx=["speed", "mist"])
L("Narrator", "Two horses down a cliff road in the dark. Three hours of poison in my flame. Five hours of oil in hers.", "fast",
  v="rd_horses", cam="panr", fx=["speed", "mist"])
L("Feng", "You knew what was in that cup.", "hard", v="rd_feng", cam="push", fx=["wind"])
L("Ren", "Yes.", "strained", v="rd_ren", cam="push", fx=["wind"])
L("Feng", "And you drank it. In front of my father. In front of six elders.", "hard", v="rd_feng")
L("Ren", "She drank it this afternoon. From my hand. I needed to know how it burns.", "strained", v="rd_ren")
L("Feng", "You're insane.", "hard", v="rd_feng")
L("Ren", "I'm a lamp keeper. It's similar.", "strained", v="rd_ren")
L("Feng", "My engagement was cancelled last week. Do you know why? Because the Golden Ledger found a better match. Somebody more useful.", "quiet",
  v="rd_feng_close", cam="push")
L("Feng", "My father agreed in one breath. Nobody in that hall would drink a cup of poison for me, lamp boy.", "quiet",
  v="rd_feng_close")
L("Ren", "You didn't have to fight me tonight.", "strained", v="rd_ren")
L("Feng", "Yes, I did. It was the only door in that room. Ride faster.", "hard", v="rd_feng")
L("Narrator", "In my first life, Feng Tai lost his left leg at the Nine Peaks finals. A rigged judge, a cheap blade, and nobody in his clan said a word.", "heavy",
  v="rd_feng_close", cam="push", fx=["mist"])
L("Narrator", "I watched him ride beside me in the dark, and I wondered when I was supposed to tell him. And how.", "quiet",
  v="rd_horses", cam="panr", fx=["speed", "mist"])
L("System", "Flame at forty-one percent! The inn is ahead. Also, the inn appears to be flooded. That's new!", "cheerful",
  ["glitch"], v="rd_inn_far", cam="push", fx=["mist"], win={"kind": "warn", "title": "WARNING",
                                                             "rows": ["FLAME: 41% ▼", "Destination: flooded",
                                                                      "HU LAN · 2 HOURS"]})

# ───────────────────────── S12 FIGHT 3 — THE INN AT CRANE FORD ─────────────────────────
scene("s12", "Fight: the inn at Crane Ford", "flood_night", "battle_final")
B(1.8, "fi_inn", ["water_roar", "low_drone"], cam="pull", fx=["rain", "mist"])
L("Narrator", "The river had come up through the inn's well. Black water with silver foam, knee-deep in the courtyard. Three Drowned on the stairs.", "fast",
  v="fi_inn", cam="pull", fx=["rain"])
L("Narrator", "And at the top of the stairs, with a fistful of paper and a broom handle, a boy who was basically a wall.", "fast",
  v="fi_jun_stairs", cam="push", fx=["rain"])
L("Jun", "Nobody gets past! I'm a wall! I'm a very angry wall! Nine Heavens Thunder Talisman!", "shout", ["quack", "impact"],
  v="fi_jun_throw", cam="shake", fx=["flash", "sparks"])
B(0.8, "fi_duck", ["quack", "impact_big"], cam="shake", fx=["flash", "sparks"])
B(2.2, "fi_jun_stairs", ["heartbeat"], cam="push", fx=["slowmo", "rain"])
B(2.4, "fi_jun_memory", ["low_drone"], cam="push", fx=["sepia", "rain", "slowmo"])
B(1.6, "fi_jun_grin", ["heartbeat"], cam="push", fx=["rain"])
L("Jun", "Ren! I held the stairs! Like a legend! Please help, I'm out of ducks!", "panic", v="fi_jun_grin", cam="push",
  fx=["rain"])
L("Narrator", "In my first life, Lu Jun held the north stairs of Moonwell alone for an hour. He was nineteen. They found him sitting up, still holding a talisman with a duck on it.", "heavy",
  v="fi_jun_memory", cam="push", fx=["sepia", "rain"])
L("Narrator", "He was seventeen tonight. Bleeding from the lip. Grinning like an idiot. Alive.", "quiet", v="fi_jun_grin",
  cam="push", fx=["rain"])
L("Ren", "You did good, Jun. Stay on the stairs. Nobody goes up.", "hard", v="fi_ren_arrive", cam="push", fx=["rain", "steam"])
L("Jun", "Nobody's gone up! Two tried! One fell in the well! The other one's still apologizing!", "excited", v="fi_jun_stairs",
  fx=["rain"])
L("Eel", "Little keeper. You're late. Her lamp is almost cold. And yours... is drowning.", "hiss", ["water_surge"],
  v="fi_eel", cam="push", fx=["rain", "drips"])
L("Feng", "Iron Crane Descends!", "roar", ["wind_burst", "whoosh_heavy"], v="fi_feng_wings", cam="pull",
  fx=["wind", "glow", "speed"])
B(0.8, "fi_feng_blast", ["water_splash_big", "impact_big"], cam="shake", fx=["speed", "drips", "flash"])
L("Narrator", "Feng Tai blew the three Drowned through the inn's front wall. The innkeeper would later send the Iron Crane a very long bill.", "fast",
  v="fi_feng_blast", cam="shake", fx=["drips"])
L("Feng", "The eel is yours, lamp boy. I don't touch slimy things.", "posh", v="fi_feng", cam="push", fx=["rain"])
L("Eel", "Black Undertow.", "hiss", ["water_roar"], v="fi_undertow", cam="shake", fx=["speed", "drips"])
B(0.8, "fi_undertow", ["water_surge", "impact"], cam="shake", fx=["flash", "speed"])
B(1.2, "fi_ren_under", ["underwater", "heartbeat"], cam="shake", fx=["bubbles", "caustics", "darkcore"])
L("Narrator", "He dragged me into the flooded well. Black water outside. Drowned Lily inside. The same river, twice.", "strained",
  v="fi_ren_under", cam="push", fx=["bubbles", "caustics"])
L("System", "Flame at twenty-four percent! Drowning from both directions! This is a first for us!", "cheerful", ["glitch"],
  v="fi_ren_under", fx=["glitch", "bubbles"], win={"kind": "status", "title": "STATUS",
                                                    "rows": ["FLAME: 24% ▼", "Drowning: outside + inside",
                                                             "WICK TRIM: ready"]})
L("Narrator", "Wick Trim. You don't fight a drowned flame. You find where the black oil sits in the wick, and you cut that part away.", "strained",
  v="fi_trim_self", cam="push", fx=["glow", "bubbles"])
L("Ren", "Wick Trim.", "strained", ["fire_whoomp"], v="fi_trim_self", cam="push", fx=["glow", "embers", "bubbles"])
B(1.0, "fi_trim_burst", ["fire_roar", "water_split"], cam="shake", fx=["flash", "embers", "steam"])
L("Narrator", "It burned like swallowing a lantern. Black water boiled out of my skin as steam. My flame came back blue at the core.", "fierce",
  v="fi_trim_burst", cam="push", fx=["embers", "steam"])
L("System", "Poison removed! Flame at fifty-two percent! Wick Trim mastered. You did that very well, Keeper. It looked awful.", "cheerful",
  ["chime"], v="fi_ren_rise", win={"kind": "reward", "title": "FORM THREE MASTERED",
                                   "rows": ["WICK TRIM", "Poison removed", "FLAME: 52% ▲"]})
B(1.2, "fi_ren_rise", ["water_splash_big"], cam="pull", fx=["steam", "embers"])
L("Eel", "Impossible. Nobody comes up from the Lily.", "hiss", v="fi_eel", cam="push", fx=["rain"])
L("Ren", "I already drank it twice in one life, Eel. It's starting to taste like tea.", "cold", v="fi_ren_rise", cam="push",
  fx=["steam"])
L("Eel", "The Patriarch said you'd come stubborn. He said a keeper who won't take oil is a keeper who hasn't been thirsty long enough.", "hiss",
  v="fi_eel", cam="push", fx=["rain"])
L("Ren", "Your Patriarch talks a lot about thirst for a man who lives in a lake.", "cold", v="fi_ren_rise", cam="push")
L("Eel", "Black Undertow! Second Current!", "hiss", ["water_roar"], v="fi_undertow", cam="shake", fx=["speed"])
B(0.7, "fi_coils", ["water_surge", "impact"], cam="shake", fx=["speed", "drips"])
L("Narrator", "Three ropes of black water this time. One for my feet, one for my throat, one for the stairs behind me.", "fast",
  v="fi_coils", cam="shake", fx=["speed", "drips"])
L("Narrator", "The third one was for Jun.", "cold", v="fi_coils", cam="push")
L("Jun", "Not today, noodle! Nine Heavens Thunder Talisman, Second Duck!", "shout", ["quack", "impact_big"], v="fi_duck",
  cam="shake", fx=["flash", "sparks"])
B(0.8, "fi_duck", ["quack", "water_split"], cam="shake", fx=["flash", "sparks", "drips"])
L("Narrator", "It was, as always, a drawing of a duck. But Jun had soaked it in lamp oil from the inn's kitchen. It burned like a small, angry sun.", "fast",
  v="fi_duck", cam="push", fx=["sparks"])
L("Feng", "Is he always like this?", "posh", v="fi_feng", fx=["rain"])
L("Ren", "Every day of his life.", "calm", v="fi_ren_rise")
L("Narrator", "The Eel stopped playing. He sank into the flood until only his eyes were above the water, and the whole courtyard began to turn.", "fast",
  ["water_roar"], v="fi_whirl", cam="pull", fx=["rain", "speed"])
B(1.0, "fi_whirl", ["water_surge", "low_boom"], cam="shake", fx=["speed", "drips"])
L("System", "Warning! Whirlpool detected! Recommended action: be somewhere else!", "cheerful", ["glitch"], v="fi_whirl",
  fx=["glitch", "rain"], win={"kind": "warn", "title": "WARNING", "rows": ["WHIRLPOOL DETECTED", "Recommended: be elsewhere"]})
L("Ren", "Wick Step.", "calm", ["whoosh"], v="fi_wickstep2", cam="panl", fx=["speed", "afterimage", "rain"])
L("Narrator", "I went in low. He was waiting for that. A blade of black water came up out of the whirl and found my ribs.", "fast",
  ["impact_big"], v="fi_ren_hit", cam="shake", fx=["flash", "drips"])
B(0.8, "fi_ren_hit", ["water_splash_big", "impact"], cam="shake", fx=["speed", "drips"])
L("Feng", "Lamp boy! Left!", "roar", v="fi_feng", cam="push", fx=["rain"])
L("Feng", "Iron Crane. Third Beat!", "roar", ["wind_burst", "whoosh_heavy"], v="fi_feng_wings", cam="pull",
  fx=["wind", "glow", "speed"])
L("Narrator", "Feng's wind cut the water blade in half. The other half went for him instead. He took it across the shoulder, didn't fall, and laughed.", "fast",
  ["water_splash_big"], v="fi_feng_hit", cam="shake", fx=["drips", "rain"])
L("Feng", "I said I don't touch slimy things. I never said they couldn't touch me.", "posh", v="fi_feng_hit", cam="push",
  fx=["rain"])
L("Eel", "Heir of the Crane. Your father will drown in grief.", "hiss", v="fi_eel", cam="push", fx=["rain", "drips"])
L("Feng", "My father will send you a bill.", "posh", v="fi_feng", fx=["rain"])
L("Narrator", "Every lamp in the inn was still burning. The kitchen. The hallway. The little shrine by the well. Twelve small flames, and every one could spare me a minute.", "fast",
  v="fi_kindle", cam="push", fx=["embers", "rain"])
L("Ren", "Kindle.", "hard", ["fire_roar"], v="fi_kindle", cam="pull", fx=["embers", "glow", "speed"])
B(1.0, "fi_fire", ["fire_roar", "water_split"], cam="shake", fx=["flash", "embers", "steam"])
L("Narrator", "Fire on black water. The whirlpool hissed and slowed, and for one breath the Eel had to come up for air. Borrowed flame, not oil. I gave every one of them back before the water settled.", "fast",
  v="fi_fire", cam="push", fx=["embers", "steam"])
L("Eel", "Black Undertow!", "hiss", ["water_roar"], v="fi_undertow", cam="shake", fx=["speed"])
L("Narrator", "Black Undertow pulls with the tattoo on his throat. The eel's mouth. That's the wick.", "fast", v="fi_eel_tattoo",
  cam="push", fx=["slowmo"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="fi_wickstep", cam="panr", fx=["speed", "afterimage", "rain"])
L("Ren", "Snuff.", "calm", ["snuff", "impact_big"], v="fi_snuff", cam="shake", fx=["flash", "glow"])
B(1.0, "fi_water_fall", ["water_recede", "splash"], cam="shake", fx=["drips", "flash"])
L("Narrator", "The river forgot why it had come. It went back down the well like a dog that heard its name.", "fast",
  v="fi_water_fall", cam="push", fx=["drips"])
L("Eel", "The Patriarch will hear of this, little keeper.", "hiss", v="fi_eel_flee", cam="push", fx=["rain"])
L("Ren", "Tell him I poured my own cup.", "cold", v="fi_ren_rise", cam="push")
B(1.0, "fi_eel_flee", ["splash"], cam="pull", fx=["rain", "drips"])

# ───────────────────────── S13 THE OIL ─────────────────────────
scene("s13", "A Crane gives", "interior_dusk", "resolve")
B(1.6, "rs_room", ["footsteps", "heartbeat"], cam="push", fx=["dust"])
L("Narrator", "She was grey. Her lips were the color of the river. The chipped cup was still on the table where I'd left it.", "broken",
  v="rs_lan_grey", cam="push", fx=["slowmo"])
L("Narrator", "Nine minutes.", "cold", ["heartbeat"], v="rs_lamp", cam="push", fx=["glow"],
  lamp={"who": "HU LAN", "oil": "9 MINUTES", "darkcore": True})
L("Ren", "Wick Trim.", "strained", ["fire_whoomp"], v="rs_trim", cam="push", fx=["glow", "embers", "steam"])
B(2.0, "rs_trim", ["fire_roar", "hiss_salt"], cam="push", fx=["embers", "steam", "glow"])
L("Narrator", "The black came out of her like smoke from a wet log. Slowly. Unwillingly. Then all at once.", "quiet",
  v="rs_trim", cam="push", fx=["steam"])
L("System", "Poison removed! Wonderful! Unfortunately, the oil it drank is gone. Hu Lan has four minutes. Rule four, Keeper. A lamp can only be filled from another lamp.", "cheerful",
  v="rs_window", win={"kind": "warn", "title": "LIFE LAMP", "rows": ["HU LAN · 4 MINUTES", "Poison: removed",
                                                                    "Refill required. Source?"]})
L("Narrator", "My lamp had thirty-two days in it. Hers, once. The letter in my sleeve said don't give it back. In my handwriting.", "heavy",
  v="rs_ren", cam="push")
L("Narrator", "I didn't care what my handwriting thought.", "cold", v="rs_ren_reach", cam="push", fx=["glow"])
L("Feng", "Stop.", "hard", v="rs_feng_hand", cam="push")
L("Feng", "You were going to take it from me tonight. At the table. I saw your eyes on my head all evening. Like a man looking at a purse.", "quiet",
  v="rs_feng", cam="push")
L("Ren", "Yes.", "quiet", v="rs_ren")
L("Feng", "Why didn't you?", "quiet", v="rs_feng")
L("Ren", "You told me about the sword she gave back.", "quiet", v="rs_ren")
L("Feng", "Hm. Then listen, lamp boy. A Crane doesn't get robbed. A Crane gives.", "hard", v="rs_feng", cam="push")
L("Feng", "How do I do it? Do I hold her hand? Do I say something?", "awkward", v="rs_feng_kneel", cam="push")
L("System", "Oh! Voluntary transfer detected! Donor: Feng Tai. Please confirm the amount.", "cheerful", ["chime"],
  v="rs_window", fx=["glow"], win={"kind": "hidden", "title": "VOLUNTARY TRANSFER",
                                   "rows": ["DONOR: FENG TAI · 23 YEARS", "RECIPIENT: HU LAN · 4 MINUTES",
                                            "Amount: ?"]})
L("Feng", "A year. She let my father keep his sword. That's worth a year.", "quiet", v="rs_feng_kneel", cam="push")
B(2.4, "rs_transfer", ["lamp_chime", "flame_whoof"], cam="push", fx=["glow", "embers", "slowmo"])
L("Narrator", "A thread of white-steel light went from his lamp to hers. It didn't look like theft. That's how I knew.", "quiet",
  v="rs_transfer", cam="push", fx=["glow", "embers"])
B(1.6, "rs_lamp", ["lamp_chime"], cam="push", fx=["glow"], lamp={"who": "HU LAN", "oil": "1 YEAR"})
L("Ren", "You can do that? Voluntary transfers?", "shaken", v="rs_window")
L("System", "Of course! Voluntary transfers have always been permitted. We didn't mention it because nobody ever asks.", "cheerful",
  v="rs_window", win={"kind": "info", "title": "TRANSFER COMPLETE", "rows": ["HU LAN · 1 YEAR", "FENG TAI · 22 YEARS",
                                                                           "Thank you for giving!"]})
L("Feng", "Your spirit is a terrible person, lamp boy.", "dry", v="rs_feng")
L("Ren", "I know.", "weak_grin", v="rs_ren")
B(1.8, "rs_lan_wake", ["cloth_drop"], cam="push", fx=["rays", "dust"])
L("Lan", "Brat.", "weak", v="rs_lan_wake", cam="push")
L("Ren", "Master.", "shaken", v="rs_ren", cam="push")
L("Lan", "Did you put something in my tea?", "weak", v="rs_lan_wake")
L("Ren", "Yes.", "quiet", v="rs_ren")
L("Lan", "And is that the Crane's heir? In my room? Soaking wet?", "weak", v="rs_lan_wake")
L("Feng", "Good evening, Instructor Hu. I'm told I'm a guest of Moonwell.", "posh", v="rs_feng")
L("Lan", "I'm going to kill you, brat. Tomorrow. When I can lift my arm.", "weak_grin", v="rs_lan_smile", cam="push",
  fx=["rays"])
L("Ren", "Tomorrow. Yes, Master. Tomorrow.", "broken", v="rs_hug", cam="push", fx=["rays", "dust"])
B(3.0, "rs_hug", ["chime_soft"], cam="push", fx=["rays", "slowmo"])
L("Jun", "Can someone tell me why there's a horse in the kitchen?", "confused", v="rs_jun", cam="push")
L("Feng", "That would be my horse.", "posh", v="rs_feng")
L("System", "Main quest complete! The Iron Crane Banquet. Hu Lan's lamp: one year. Reward: Memory Oil restored, one year. Mind the flame, Keeper!", "cheerful",
  ["chime3"], v="rs_window", win={"kind": "reward", "title": "MAIN QUEST COMPLETE",
                                  "rows": ["The Iron Crane Banquet", "HU LAN · 1 YEAR", "Memory Oil +1 year"]})

# ───────────────────────── S14 CLIFFHANGER — BLACK GLOVES ─────────────────────────
scene("s14", "Black gloves", "dawn_after", "cliff")
B(1.6, "bg_dawn", ["wind"], cam="pull", fx=["mist", "rays"])
L("Narrator", "Dawn. She was alive past the day she died. For the first time in two lives, I didn't know what tomorrow looked like.", "quiet",
  v="bg_dawn", cam="pull", fx=["mist"])
L("Narrator", "I should have slept. Instead I kept seeing the toast. The dark hall. The hand filling her cup.", "cold",
  v="bg_ren_roof", cam="push", fx=["mist"])
B(1.4, "bg_hand_memory", ["heartbeat"], cam="push", fx=["slowmo", "glow"])
L("Narrator", "Every servant of the Iron Crane wears white gloves. I'd counted forty pairs.", "cold", v="bg_hand_memory",
  cam="push", fx=["slowmo"])
L("Narrator", "The hand that poured that cup wore black.", "cold", ["low_boom"], v="bg_hand_black", cam="push",
  fx=["slowmo", "darkcore"])
L("Narrator", "I took out the letter again. Don't give it back. In my handwriting.", "quiet", v="bg_letter", cam="push",
  fx=["mist"])
L("Narrator", "I hadn't. Somebody else had given instead. Somehow, a version of me that doesn't exist yet had known that would happen.", "quiet",
  v="bg_letter", cam="push")
L("Narrator", "Which meant he probably knew about the next part too.", "cold", v="bg_ren_roof", cam="push")
L("Narrator", "On our mountain, only one man wears black gloves.", "cold", v="bg_ren_eyes", cam="push")
B(1.6, "bg_basin", ["drip", "low_drone"], cam="push", fx=["ripple"])
B(2.2, "bg_basin_black", ["water_rise"], cam="push", fx=["ripple", "darkcore"])
L("SystemLan", "Chin up, br...", "glitch_soft", ["glitch"], v="bg_glitch", fx=["glitch"],
  win={"kind": "glitch", "title": "", "rows": ["Chin up, br—"]})
L("System", "Mind the flame, Keeper. The rain is coming. The jade kind.", "cheerful", v="bg_flame", cam="push",
  fx=["glow"])
B(1.0, "black", ["silence"])

# ───────────────────────── S15 END CARD ─────────────────────────
scene("s15", "End card", "none", "endcard")
L("Narrator", "One year of borrowed oil. One black glove.", "cold", v="endcard", cam="title")
L("Narrator", "Next time, Jade Rain. Subscribe, and mind the flame.", "warm", v="endcard")
B(9.0, "endcard")
