# THE LAMP KEEPER RETURNS — Episode 1 "Forty-One Days" — part 1 (hook → fight 1)
# speakers: Narrator Ren OldRen System SystemLan Lan Jun Feng Tao YinYu Eel YanShu WuShen

# ───────────────────────── S01 HOOK (0:00–0:30) ─────────────────────────
scene("s01", "Hook — The Moon Altar", "storm_sea", "hook")
L("Narrator", "Four hundred and eleven lamps.", "weary", ["flame_out"], v="h_lamps", cam="push", fx=["embers", "flicker"])
L("Narrator", "I tended every one of them for fifteen years. I watched every one of them go out.", "weary",
  v="h_lamp_drown", cam="push", fx=["water"])
L("Narrator", "Tonight, the man who drowned them watches mine.", "cold", ["thunder"], v="h_altar", cam="pull", fx=["rain"])
L("YanShu", "You're still standing, Keeper. That's almost rude.", "velvet", v="h_yanshu", cam="push", fx=["rain"])
L("OldRen", "I saved one lamp. For you.", "hoarse", v="h_oldren", cam="push", fx=["rain", "embers"])
L("YanShu", "You never had a lamp of your own, Bai Ren. So who do you think pays for your flame?", "velvet",
  v="h_yanshu_close", cam="push", fx=["rain"])
L("OldRen", "Last Light.", "whisper", ["riser"], v="h_oldren_glow", cam="push", fx=["glow", "embers"])
B(1.6, "h_nova", ["impact_big", "nova"], cam="shake", fx=["flash", "speed"])
L("Narrator", "It cost me everything I had left. It was worth it.", "weary", v="h_after", cam="drift", fx=["ash"])
L("Narrator", "That's what I thought. Right up until I opened my eyes.", "quiet", v="h_after", fx=["ash", "fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 WAKE-UP / THE LAMP ─────────────────────────
scene("s03", "The Hall of Lamps", "interior_dawn", "system")
B(1.4, "w_eye", ["heartbeat"], cam="push", fx=["flicker"])
L("Narrator", "Cold floor. A rag in my hand. The smell of lamp oil and old wood.", "quiet", v="w_floor", cam="drift", fx=["dust"])
L("Narrator", "And hands that were sixteen years old.", "quiet", v="w_hands", cam="push", fx=["dust"])
L("Ren", "No. No, no, no.", "shaken", v="w_reflect", cam="push", fx=["ripple"])
L("Narrator", "The Hall of Lamps. Moonwell Sect. Four hundred and eleven lamps, and every single one of them burning.", "awed",
  v="w_hall", cam="pull", fx=["dust", "flicker"])
L("Narrator", "I watched this room drown. Now it just smelled like somebody forgot to sweep.", "dry", v="w_hall", cam="panr")
L("System", "Good morning, Keeper! Welcome back. Your flame is very important to us.", "cheerful", v="w_ren_look", cam="push",
  fx=["glow"], win={"kind": "greet", "title": "THE LAMP", "rows": ["Good morning, Keeper!", "Welcome back."]})
L("Ren", "What are you?", "wary", v="w_ren_look", cam="push")
L("Ren", "Is this a dream? Am I dead?", "wary", v="w_ren_look")
L("System", "Dreams don't have customer service, Keeper. And the dead don't get a welcome message.", "cheerful", v="w_ren_look")
L("System", "I am the Lamp! I help Keepers keep things lit. Please keep your hands inside the flame at all times.", "cheerful",
  v="w_ren_window", cam="drift",
  win={"kind": "info", "title": "THE LAMP", "rows": ["I help Keepers keep things lit.",
                                                     "Please keep your hands inside the flame at all times."]})
L("System", "Displaying your status.", "cheerful", ["ui_tick"], v="w_ren_window", cam="push",
  win={"kind": "status", "title": "STATUS", "rows": ["NAME ........ Bai Ren", "AGE ......... 16",
                                                     "REALM ....... —  (dantian: CRACKED)", "FLAME ....... 34 / 100",
                                                     "WICK ........ CRACKED", "MEMORY OIL .. 15 YEARS",
                                                     "DATE ........ Year of the Ox · 3rd moon · day 9"]})
L("Narrator", "Year of the Ox. Third moon. Fifteen years before the end.", "quiet", v="w_ren_window")
L("Narrator", "Two years before the Drowning Night. Two whole years. I could work with two years.", "quiet",
  v="w_window_close", cam="push")
L("Narrator", "In my old life they called me the Lampless Blade. A servant with a broken dantian who learned to kill anyway. It took me fifteen years and everyone I loved.", "heavy",
  v="w_window_close")
L("Narrator", "This time I had a head start. And apparently, an assistant.", "dry", v="w_window_close")
L("System", "Rules of service!", "cheerful", v="w_rules", cam="drift",
  win={"kind": "rules", "title": "RULES OF SERVICE", "rows": ["1. Every quest has a reward.", "2. Every failure has a price.",
                                                              "3. The price is paid in Memory Oil.", "4. ██████████████"]})
L("System", "One: every quest has a reward. Two: every failure has a price. Three: the price is paid in Memory Oil.",
  "cheerful", v="w_rules")
L("Ren", "Memory oil.", "flat", v="w_ren_side", cam="push")
L("System", "Your memories of the future, Keeper! Fifteen years of them. They burn beautifully.", "cheerful", v="w_ren_side")
L("Ren", "And rule four?", "flat", v="w_ren_side")
L("System", "Rule four is... We'll get to rule four.", "glitch", ["glitch"], v="w_rules", fx=["glitch"],
  win={"kind": "glitch", "title": "RULE 4", "rows": ["██████ ██ ████████", "[ACCESS DENIED]"]})
L("Ren", "And when the oil runs out?", "flat", v="w_ren_side")
L("System", "Then you'll be just like everyone else, Keeper. Surprised!", "cheerful", v="w_ren_side")
L("Ren", "I've been surprised before. It's overrated.", "dry", v="w_ren_side")
L("Ren", "Who made you?", "wary", v="w_ren_side")
L("System", "I'm afraid that information is above your realm, Keeper! Currently, everything is above your realm.", "cheerful", v="w_ren_side")
L("System", "New feature unlocked: Life Lamps! Now you can see how much oil the people around you have left.", "cheerful",
  ["chime"], v="w_hall", cam="push", win={"kind": "info", "title": "NEW FEATURE", "rows": ["LIFE LAMPS", "See how much oil the people around you have left."]})

# ───────────────────────── S04 A LIVING PERSON WHO DIED (wordless) ─────────────────────────
scene("s04", "Forty-one days", "interior_dawn", "family")
B(1.2, "l_door", ["door_slide"], cam="push", fx=["dust", "rays"])
L("Lan", "Brat! Lamp Hall at dawn means at dawn. Not whenever the sun gets bored.", "scolding", v="l_lan_door", cam="push",
  fx=["dust", "rays"])
B(2.6, "l_ren_frozen", ["silence"], cam="push", fx=["dust"])
B(2.4, "l_lan_puzzled", [], cam="drift", fx=["dust", "rays"])
B(2.6, "l_lan_puzzled", ["lamp_chime"], cam="push", lamp={"who": "HU LAN", "oil": "41 DAYS"})
B(2.0, "l_rag", ["cloth_drop"], cam="tiltdown")
B(3.4, "l_hug", ["heartbeat"], cam="push", fx=["dust", "rays"])
L("Lan", "Did you hit your head on a lamp again?", "startled", v="l_hug")
L("Ren", "Something like that.", "muffled", v="l_hug")
L("Lan", "Chin up, brat. You look like you saw a ghost.", "warm", v="l_lan_smile", cam="push", fx=["dust", "rays"])
L("Narrator", "Hu Lan. My master. She pulled me out of a ditch when I was six and decided I was hers.", "warm",
  v="l_flash_ditch", cam="drift", fx=["rain", "sepia"])
L("Narrator", "She taught me to read, to sweep, and to never, ever bet on dice.", "warm", v="l_flash_ditch", cam="push")
L("Narrator", "In forty-one days, she drinks a cup of wine at the Iron Crane banquet.", "heavy", v="l_cup", cam="push")
L("Narrator", "She doesn't finish it.", "heavy", ["glass_fall"], v="l_cup", cam="push", fx=["slowmo"])
L("Jun", "Ren! Ren, Ren, Ren! Emergency! The Iron Crane brat is at the gate, and he brought a bank!", "panic",
  ["door_bang"], v="j_burst", cam="shake", fx=["speed"])
L("Jun", "Oh. Morning, Master Lan. I was meditating. Very loudly.", "sheepish", v="j_sheepish", cam="drift")
L("Lan", "Feng Tai.", "cold", ["sword_ring"], v="l_sword_grip", cam="push")
L("Narrator", "Lu Jun. My best friend. Professional coward.", "warm", v="j_sheepish", cam="push",
  lamp={"who": "LU JUN", "oil": "731 DAYS"})
L("Narrator", "Two years from now, he holds the north stairs alone for half an hour. Nobody remembers his name.", "heavy", v="j_sheepish")
L("Narrator", "I do.", "quiet", v="j_sheepish")
L("Lan", "Both of you, behind me. Nobody says a word to that boy. Especially you, Ren.", "command", v="l_sword_grip", cam="push")
L("Jun", "Why especially him? I'm the one with the mouth.", "offended", v="j_sheepish")
L("Lan", "Because he's got that look today. The one that ends with me paying for a window.", "dry", v="l_lan_smile")

# ───────────────────────── S05 THE IRON CRANE AT THE GATE ─────────────────────────
scene("s05", "The Iron Crane", "mountain_day", "villain_light")
B(1.6, "f_gate", ["crowd"], cam="pull", fx=["petals"])
L("Feng", "Moonwell Sect. Forty disciples, one well, and a debt to the Golden Ledger of nine thousand silver taels.", "posh",
  v="f_feng", cam="push", fx=["petals"])
L("Feng", "My future father-in-law sends his regards. And his invoice.", "smug", v="f_feng_scroll", cam="push")
L("Jun", "Does he practice that face in a mirror?", "whisper", v="f_crowd", cam="drift")
L("Ren", "Every morning.", "whisper", v="f_crowd")
L("Lan", "The debt's due after the tournament. Read your own paper, boy.", "cold", v="f_lan", cam="push")
L("Tao", "Young Master Feng, please. We're honest people. Give us until the tournament, and the Ledger will be paid in full, with interest.", "soft",
  v="f_tao", cam="push")
L("Feng", "Ah, the polite one. How refreshing. No.", "smug", v="f_feng_close")
L("Feng", "You know, my father told me stories about you, Instructor Hu. The Red Kite of the south. Undefeated in forty duels.", "smug", v="f_feng")
L("Feng", "Then one day, you just ran up a mountain and started teaching orphans to sweep. Lost your nerve?", "smug", v="f_feng_close")
L("Lan", "Found my sense.", "cold", v="f_lan")
L("Feng", "Due dates are for people with friends, Instructor Hu. Sign the well over to the Ledger, or lose your seat at Nine Peaks.", "smug",
  v="f_feng", cam="drift")
L("Feng", "Or draw that famous sword and give the Alliance a reason. Honestly, I'd enjoy either.", "smug", v="f_feng_close", cam="push")
L("Narrator", "If she drew, the Alliance would call it an attack on the Iron Crane. Moonwell would be ash by summer.", "quiet",
  v="f_lan_hand", cam="push")
L("Narrator", "Feng Tai. Nineteen. Heir to the Iron Crane. His lamp said twenty-three more years.", "dry", v="f_feng_close",
  lamp={"who": "FENG TAI", "oil": "23 YEARS"})
L("Narrator", "Unfortunately.", "dry", v="f_feng_close")
L("Ren", "I'll fight him.", "calm", v="f_ren_step", cam="push", fx=["petals"])
B(1.0, "f_crowd", ["crowd_gasp"], cam="shake")
L("Feng", "The lamp boy? The one with the cracked dantian? Ha!", "amused", v="f_feng_laugh", cam="push")
L("Ren", "If I win, you bow three times to my master, and the debt waits until after the tournament.", "calm", v="f_ren_step")
L("Feng", "And when you lose?", "amused", v="f_feng_close")
L("Ren", "You get her sword.", "calm", v="f_ren_close", cam="push")
L("Lan", "Ren...", "sharp", v="f_lan", cam="push")
L("Feng", "Done. I'll even let you keep your arm. Probably.", "smug", v="f_feng_laugh")
L("System", "Side quest! A Crane Has Fallen. Reward: wick repair. Failure: one year of Memory Oil. Good luck, Keeper!",
  "cheerful", ["chime"], v="f_ren_close", fx=["glow"],
  win={"kind": "quest", "title": "SIDE QUEST", "rows": ["A CRANE HAS FALLEN", "Defeat Feng Tai.",
                                                        "Reward: Wick repair +10%", "Failure: −1 year of Memory Oil"]})

# ───────────────────────── S06 FIGHT 1 — FENG TAI ─────────────────────────
scene("s06", "Fight — Iron Crane Descends", "mountain_day", "battle")
L("Feng", "Iron Crane Descends.", "bored", ["wind_burst"], v="x_feng_wings", cam="pull", fx=["wind", "glow"])
B(0.7, "x_feng_dive", ["whoosh"], cam="push", fx=["speed"])
B(0.5, "x_hit", ["impact_big"], cam="shake", fx=["flash", "impact"])
B(1.2, "x_ren_pillar", ["crash"], cam="shake", fx=["debris"])
L("Jun", "That's a lot of crane! That is so much crane!", "panic", v="x_jun", cam="shake")
L("Feng", "That was one wing, lamp boy. Cranes have two.", "smug", v="x_feng_wings", cam="push")
L("Narrator", "One palm. My cracked dantian lit up like a split lantern.", "pain", v="x_dantian", cam="push", fx=["glow"])
L("Narrator", "But I'd watched Feng Tai lose a leg at the Nine Peaks finals. I knew how he moved better than his own father did.",
  "cold", v="x_memory", cam="drift", fx=["sepia"])
L("Narrator", "Three wing beats. And before the third, his left foot plants. Every time.", "cold", v="x_memory", cam="push", fx=["sepia"])
L("Narrator", "Every fighter has a tell. His happened to cost him a leg. I only needed it to cost him his dignity.", "dry", v="x_memory")
L("Narrator", "But a calm Feng Tai doesn't make mistakes. So first, I had to make him angry.", "cold", v="x_ren_wipe", cam="push")
L("Ren", "How's your fiancée?", "cold", v="x_ren_wipe", cam="push")
B(1.1, "x_feng_freeze", ["silence"], cam="push")
L("Feng", "What did you say?", "furious", v="x_feng_freeze")
L("Ren", "The letter in your servant's sleeve. The one with the Golden Ledger seal.", "cold", v="x_ren_wipe", cam="push")
L("Feng", "Iron Crane DESCENDS!", "roar", ["wind_burst"], v="x_feng_wings2", cam="shake", fx=["wind", "speed"])
L("Jun", "He's doing the bird thing again! Ren, duck! Not like the talisman, like a real...", "panic", v="x_jun", cam="shake")
L("Narrator", "One.", "fast", ["whoosh"], v="x_wickstep", cam="panl", fx=["speed", "afterimage"])
L("Narrator", "Two.", "fast", ["whoosh"], v="x_wickstep", cam="panr", fx=["speed", "afterimage", "flip"])
B(0.9, "x_foot", ["heartbeat"], cam="push", fx=["slowmo"])
L("Ren", "Snuff.", "whisper", ["snuff"], v="x_snuff", cam="push", fx=["glow"])
B(1.2, "x_trough", ["splash", "impact_big"], cam="shake", fx=["flash", "freeze"])
B(1.0, "x_letter", ["paper"], cam="tiltdown", overlay={"text": "ANNULLED", "style": "seal"})
L("Jun", "He's in the trough. He's in the horse trough! Somebody write this down!", "delighted", v="x_crowd", cam="drift")
L("Narrator", "The letter landed face up. Everyone at the gate could read the word annulled.", "dry", v="x_letter",
  overlay={"text": "ANNULLED", "style": "seal"})
L("Lan", "Three bows, young master. I'm counting.", "dry", v="x_lan_smirk", cam="push")
L("Feng", "You'll regret this. The Iron Crane remembers.", "shaking", v="x_feng_bow")
L("Lan", "Good. Remember it bowing. One.", "dry", v="x_lan_smirk")
B(2.4, "x_feng_bow", ["thud", "thud", "thud"], cam="push")
L("Feng", "This isn't over, lamp boy.", "shaking", v="x_feng_bow")
L("Ren", "No. It isn't.", "calm", v="x_ren_wrist")
L("System", "Quest complete! Wick repaired: ten percent. Your flame is very important to us!", "cheerful", ["chime"],
  v="x_ren_wrist", win={"kind": "reward", "title": "QUEST COMPLETE", "rows": ["A CRANE HAS FALLEN", "Wick repaired: +10%"]})
L("Narrator", "My wrist was broken in two places. Worth it.", "dry", v="x_ren_wrist", cam="push")
L("Narrator", "Feng Tai would remember this day for the rest of his life. Twenty-three years of remembering. I'd made a very patient enemy.", "dry", v="x_feng_bow")

# ───────────────────────── S06b THE CRANE REMEMBERS ─────────────────────────
scene("s06b", "The crane remembers", "carriage", "villain_light")
B(1.4, "fb_carriage", ["wheels"], cam="drift")
L("Feng", "Write to my father.", "cold", v="fb_feng", cam="push")
L("Servant", "Young Master, about the annulment, I can explain...", "nervous", v="fb_feng")
L("Feng", "Not the annulment. The banquet. Tell him to move it up. And tell him to invite Instructor Hu personally.", "cold", v="fb_feng_close", cam="push")
L("Feng", "Seat her beside me. I want to watch her face when she drinks to my health.", "cold", v="fb_feng_close")
L("Feng", "And find out who the lamp boy talks to. Nobody knew about that letter. Nobody.", "cold", v="fb_feng", cam="push")
L("Narrator", "I didn't hear that conversation. I found out about it later. The hard way.", "heavy", v="fb_carriage", cam="pull")
