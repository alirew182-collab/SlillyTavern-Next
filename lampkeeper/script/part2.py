# part 2 — family, the traitor's key, the roof, the courier, fight 2, midpoint

# ───────────────────────── S07 BANDAGES ─────────────────────────
scene("s07", "Bandages", "interior_day", "family")
L("Lan", "Hold still.", "gruff", v="b_bandage", cam="push", fx=["dust", "rays"])
L("Ren", "Ow.", "pained", v="b_bandage")
L("Lan", "Ow is what happens when you bet my sword on a peacock.", "gruff", v="b_bandage")
L("Lan", "Where did you learn to move like that? I didn't teach you that.", "suspicious", v="b_lan_look", cam="push")
L("Ren", "I watched people fight. For a long time.", "quiet", v="b_ren_down", cam="push")
L("Lan", "You're sixteen.", "soft", v="b_lan_look")
L("Ren", "I know.", "quiet", v="b_ren_down")
L("Lan", "Next time you want to throw your life away, ask me first. I'll say no. Then you'll sulk. It's a whole system.", "warm",
  v="b_lan_smile", cam="drift")
L("Ren", "Master. The Iron Crane banquet. Did they invite you?", "careful", v="b_ren_down")
L("Lan", "This morning. Fancy red envelope. Forty days from now, free wine, terrible music. Why?", "dry", v="b_lan_look")
L("Ren", "Don't go.", "quiet", v="b_ren_down", cam="push")
L("Lan", "Don't go? It's the Iron Crane. If I refuse, it's an insult, and they've been looking for one all spring.", "puzzled", v="b_lan_look")
L("Ren", "Then I'll go with you. And you don't drink anything I haven't touched first.", "serious", v="b_ren_down")
L("Lan", "Since when are you my food taster?", "amused", v="b_lan_smile")
L("Ren", "Since today.", "quiet", v="b_lan_smile")
L("Narrator", "I counted her breaths while she tied the knot. I couldn't help it. Lamp keepers count things.", "quiet",
  v="b_hands", cam="push", lamp={"who": "HU LAN", "oil": "41 DAYS"})
L("Lan", "There. Chin up, brat. It's only a wrist.", "warm", v="b_lan_smile", cam="push")


# ───────────────────────── S07b NAMES ─────────────────────────
scene("s07b", "Names", "interior_day", "family")
L("Narrator", "That afternoon I walked the Hall and said their names. Every lamp has one.", "quiet", v="n_rows", cam="panr", fx=["dust", "rays"])
L("Narrator", "Row one. Elder Gao, who snores through morning prayers and denies it.", "warm", v="n_rows", cam="push")
L("Narrator", "Row three. The Pei twins, who steal peaches from the kitchen and blame the monkeys. There are no monkeys.", "warm",
  v="n_lamp_close", cam="push", fx=["flicker"])
L("Narrator", "Row five. Granny Su, the cook. Seventy years old. She'll outlive us all, if somebody lets her.", "warm", v="n_lamp_close")
L("Narrator", "Row seven, number one hundred and twelve. A kitchen girl who showed up three days ago and won't tell anyone her name.", "quiet",
  v="n_girl", cam="push")
L("Narrator", "I knew her name. I'd learned it the worst possible way.", "heavy", v="n_girl")
L("Narrator", "Four hundred and eleven names. Last time, I said them all at once. Over the water.", "heavy", v="n_rows", cam="pull", fx=["dust"])

# ───────────────────────── S08 THE KINDEST MAN ON THE MOUNTAIN ─────────────────────────
scene("s08", "The key", "interior_dusk", "mystery")
L("Narrator", "The kindest man on the mountain brought me medicine at sunset.", "quiet", v="t_tao_door", cam="push", fx=["rays", "dust"])
L("Tao", "Little brother. That was very brave and very stupid. Drink it while it's hot.", "soft", v="t_tao_bowl", cam="push")
L("Ren", "Thank you, Senior Brother Tao.", "polite", v="t_tao_bowl")
L("Tao", "My mother used to make this for me. Bitter enough to wake the dead. She's not well these days, so I make it for everyone else.", "soft",
  v="t_tao_bowl")
L("Ren", "I'm sorry. About your mother.", "quiet", v="t_ren_eyes")
L("Tao", "Don't be. The healers say there's a cure. Somewhere. Expensive, but somewhere.", "soft", v="t_tao_smile")
L("Tao", "Master asked me to check the lamps tonight. Could I borrow the Hall key? Yours is the only one that doesn't stick.", "soft",
  v="t_glove_hand", cam="push")
B(2.2, "t_ren_eyes", ["heartbeat"], cam="push")
L("Ren", "Of course.", "flat", v="t_key", cam="push")
L("Tao", "Rest. Leave the lamps to me.", "soft", v="t_tao_smile", cam="drift")
B(1.8, "t_tao_lamp", ["lamp_chime"], cam="push", fx=["darkcore"], lamp={"who": "TAO MING", "oil": "38 YEARS"})
L("System", "Main quest issued! Forty-One Days. Keep Hu Lan's lamp burning past day forty-one.", "cheerful", ["chime"],
  v="t_ren_window", cam="push", fx=["glow"],
  win={"kind": "main", "title": "MAIN QUEST", "rows": ["FORTY-ONE DAYS", "Keep Hu Lan's lamp burning past day 41.",
                                                       "Reward: ???", "Failure: ALL remaining Memory Oil"]})
L("System", "Failure: all remaining Memory Oil.", "cheerful", v="t_ren_window")
L("Ren", "All of it.", "flat", v="t_ren_window", cam="push")
L("System", "We believe in you, Keeper! Statistically, we have to.", "cheerful", v="t_ren_window")
L("System", "And a hidden quest, because you've been such a good customer.", "cheerful", ["chime"], v="t_well",
  cam="push", win={"kind": "hidden", "title": "HIDDEN QUEST", "rows": ["THE FOUNDER'S WICK",
                                                                      "Take the Lampfire Scripture from the bottom of the Moonwell.",
                                                                      "Condition: do not be seen.", "Failure: −1 year of Memory Oil"]})
L("Narrator", "The Lampfire Scripture. Our founder hid it at the bottom of the well three hundred years ago.", "quiet", v="t_well", cam="pull")
L("Narrator", "In my old life, a cult scout stole it two years from now, and the sect never even knew it was gone.", "cold", v="t_well")
L("Narrator", "I was going to steal it first. Tonight.", "cold", v="t_well", cam="push")

# ───────────────────────── S09 THE ROOF ─────────────────────────
scene("s09", "Thunder duck", "night_roof", "family")
L("Jun", "Behold! The Nine Heavens Thunder Talisman!", "proud", v="r_jun_talisman", cam="push", fx=["fireflies"])
L("Ren", "That's a duck.", "dry", v="r_talisman", cam="push", overlay={"text": "duck", "style": "duck"})
L("Jun", "It's a thunder duck. Very rare. Very angry. You wouldn't understand.", "offended", v="r_jun_talisman")
L("Jun", "Seriously though. How did you do that today? You moved like you'd fought him a hundred times.", "curious",
  v="r_wide", cam="drift", fx=["fireflies"])
L("Ren", "I watched him. Carefully.", "quiet", v="r_ren_moon", cam="push")
L("Jun", "You watched him. Right. And I watched a fish once, but I still can't breathe underwater.", "dry", v="r_wide")
L("Jun", "Also, you hugged Master Lan this morning. You. Hugged. Do you have a fever? Are you possessed? Blink twice if a fox spirit ate you.", "suspicious",
  v="r_jun_talisman", cam="push")
L("Ren", "If a fox spirit ate me, would it sit on a roof with you?", "dry", v="r_ren_moon")
L("Jun", "A lonely fox would.", "dry", v="r_wide")
L("Ren", "What if I told you I've lived this day before?", "quiet", v="r_ren_moon", cam="push")
L("Jun", "Then you're a terrible liar. If you'd lived today before, you'd have bet on yourself and we'd be rich.", "dry", v="r_jun_moon")
L("Ren", "Fair point.", "dry", v="r_ren_moon")
L("Jun", "One day I'm going to be a Sword Saint. They'll carve my name on the Nine Peaks wall. Big letters. Gold.", "dreamy",
  v="r_jun_moon", cam="push", fx=["fireflies"])
L("Jun", "You think anyone would remember me? If I wasn't?", "quiet", v="r_jun_moon")
L("Narrator", "His lamp said seven hundred thirty-one days. I knew exactly where he'd spend the last one.", "heavy",
  v="r_jun_moon", lamp={"who": "LU JUN", "oil": "731 DAYS"})
L("Ren", "Jun. If anything ever happens on this mountain, promise me you'll run.", "serious", v="r_ren_moon", cam="push")
L("Jun", "Run? Ren. Running is my best technique. I'm incredibly fast. Ask anyone I owe money.", "proud", v="r_wide")
L("Ren", "Promise.", "serious", v="r_ren_moon")
L("Jun", "Fine. I promise. Weirdo.", "soft", v="r_wide", cam="pull", fx=["fireflies"])
L("Narrator", "He kept his promises the way he kept his talismans. Badly, and with enormous confidence.", "warm", v="r_wide")
L("Narrator", "Then I went to rob a well.", "dry", v="r_ren_moon", cam="push")

# ───────────────────────── S10 THE COURIER AT THE WELL ─────────────────────────
scene("s10", "The Night Courier", "night_mist", "mystery")
B(1.6, "y_well", ["wind"], cam="push", fx=["mist"])
L("YinYu", "You're early, Keeper.", "amused", v="y_yinyu", cam="push", fx=["mist"])
L("Ren", "Who are you?", "wary", v="y_ren", cam="push")
L("YinYu", "Night Courier Guild. We deliver what people didn't have time to say.", "amused", v="y_yinyu")
L("System", "Life Lamp reading. Error. Lamp not found. We apologize for the inconvenience.", "glitch", ["glitch"], v="y_yinyu",
  fx=["glitch"], lamp={"who": "???", "oil": "—"},
  win={"kind": "glitch", "title": "LIFE LAMP", "rows": ["TARGET: ???", "OIL: —", "ERROR: LAMP NOT FOUND"]})
L("YinYu", "Your little lamp can't read me. Don't take it personally. It can't read anyone who isn't in the book.", "amused",
  v="y_yinyu_close", cam="push")
L("Ren", "What book?", "wary", v="y_ren")
L("YinYu", "The one you're trying to rewrite. Careful. Ink runs when it gets wet.", "amused", v="y_yinyu_close")
L("YinYu", "There's something in the well tonight that wasn't there last time. Mind your breath, Keeper.", "quiet", v="y_yinyu_close")
L("Ren", "Last time?", "sharp", v="y_ren", cam="push")
L("Ren", "How many times have we done this?", "sharp", v="y_ren")
L("YinYu", "Enough that I stopped counting. You never do. It's sweet.", "soft", v="y_yinyu_close", cam="push")
L("YinYu", "You said that last time too.", "soft", ["wind"], v="y_empty", cam="drift", fx=["mist", "violet"])
B(1.4, "y_empty", ["wind"], fx=["mist", "violet"])
L("Narrator", "In fifteen years, I'd never met a girl in a fox mask. Which meant one of two things. Either my memory was wrong.",
  "quiet", v="y_rope", cam="tiltdown")
L("Narrator", "Or the future already was.", "cold", v="y_rope", cam="push")

# ───────────────────────── S11 FIGHT 2 — THE MOONWELL ─────────────────────────
scene("s11", "Fight — The Moonwell", "cave_water", "battle_dark")
B(2.0, "e_descend", ["rope", "drip"], cam="tiltdown", fx=["drips"])
L("Narrator", "Two hundred feet of stone. Then water. Then the founder's cave, where a lamp has burned for three hundred years without anyone filling it.",
  "quiet", v="e_cave", cam="push", fx=["caustics"])
B(1.4, "e_scroll", ["chime_soft"], cam="push", fx=["glow"])
B(1.0, "e_ripple", ["bubble"], cam="push")
L("Eel", "Little lamp boy. You're two years early. So am I.", "hiss", v="e_eel_rise", cam="push", fx=["caustics"])
L("Narrator", "The Drowned Moon's scout. In my old life, he came for the scripture two years from now. Somebody had told him to come tonight.",
  "cold", v="e_eel_close", cam="push")
L("Ren", "Who sent you?", "cold", v="e_ren_stance", cam="push")
L("Eel", "Same man who'll send your sect to the bottom of the sea. Give me the scroll, and I'll make your drowning quick.", "hiss", v="e_eel_close")
L("Ren", "Wick Step.", "strain", ["whoosh"], v="e_ren_stance", cam="panl", fx=["afterimage", "speed"])
B(0.6, "e_eel_strike", ["impact"], cam="shake", fx=["flash"])
L("Narrator", "Wick Step lets you move in the gaps of someone's breath. Underwater, nobody breathes. There were no gaps.", "strained", v="e_eel_strike")
L("Eel", "Black Undertow.", "hiss", ["water_surge"], v="e_undertow", cam="shake", fx=["speed"])
B(0.6, "e_drag", ["splash"], cam="shake", fx=["flash"])
B(1.8, "e_underwater", ["underwater", "heartbeat"], cam="drift", fx=["bubbles"])
L("System", "Warning! Flame at twelve percent. Please remember to breathe!", "cheerful_muffled", v="e_underwater", fx=["bubbles"],
  win={"kind": "warn", "title": "WARNING", "rows": ["FLAME: 12%", "Please remember to breathe!"]})
L("Narrator", "Undertow qi doesn't hit you. It holds you. It waits for you to run out of air.", "strained", v="e_hold",
  cam="push", fx=["bubbles"])
L("Narrator", "I had no realm, no qi worth naming, and maybe forty seconds of breath. So I stopped fighting the water and started looking at the walls.", "strained",
  v="e_hold", fx=["bubbles"])
B(1.2, "e_wall_lamps", ["heartbeat"], cam="panr", fx=["caustics"])
L("Narrator", "But a lamp keeper knows one thing about oil.", "strained", v="e_reach", cam="push", fx=["bubbles"])
L("Narrator", "It floats.", "cold", v="e_reach")
B(1.0, "e_smash", ["pot_smash"], cam="shake", fx=["slowmo"])
B(2.2, "e_oil", ["silence"], cam="drift", fx=["shimmer"])
L("Narrator", "The Undertow loosened. Even a cultist has to breathe. And the only air left in the cave was right under all that oil.", "cold",
  v="e_oil")
L("Eel", "What are you...", "gasp", v="e_eel_surface", cam="push")
L("Ren", "Mind the flame.", "cold", v="e_ren_lamp", cam="push", fx=["glow"])
B(0.5, "e_ren_lamp", ["whoosh"], cam="tiltdown", fx=["speed"])
B(1.8, "e_fire", ["fire_whoomp"], cam="shake", fx=["flash", "embers"])
B(1.0, "e_eel_burn", ["scream_fx"], cam="shake", fx=["embers"])
L("Ren", "Snuff!", "strain", ["snuff"], v="e_snuff", cam="push", fx=["glow"])
B(1.2, "e_flee", ["splash"], cam="panl", fx=["bubbles"])
B(1.4, "e_grab", ["chime_soft"], cam="push", fx=["embers"])
L("System", "Hidden quest complete! Reward: the Lampfire Scripture. First form: Kindle.", "cheerful", ["chime"], v="e_grab",
  win={"kind": "reward", "title": "HIDDEN QUEST COMPLETE", "rows": ["THE FOUNDER'S WICK",
                                                                    "LAMPFIRE SCRIPTURE — Form 1: KINDLE",
                                                                    "Borrow fire from any lamp you can see."]})
L("System", "However! Condition failed. You were seen. Penalty: one year of Memory Oil.", "cheerful", ["glitch"], v="e_grab",
  win={"kind": "penalty", "title": "PENALTY", "rows": ["Condition failed: YOU WERE SEEN", "Burning 1 year of Memory Oil...",
                                                       "YEAR 22 ▓▓▓▓▓▓▓▓▓▓ BURNED"]})
B(1.6, "e_burn", ["paper_burn", "glitch"], cam="push", fx=["embers", "glitch"])
L("Ren", "Year twenty-two. What happened in year twenty-two?", "shaken", v="e_ren_head", cam="push")
L("System", "Please don't reach for it, Keeper. There's nothing there now. That's what burning means.", "gentle", v="e_ren_head")
L("Narrator", "Something happened to me when I was twenty-two. Something that mattered enough to hurt. And I'll never know what.",
  "heavy", v="e_ember", cam="push", fx=["embers"])
L("Narrator", "That's the thing about this System. It doesn't take what you have. It takes what you were going to know.", "heavy",
  v="e_ember")

# ───────────────────────── S12 MIDPOINT — THE PATRIARCH ─────────────────────────
scene("s12", "The Patriarch reads ahead", "temple_water", "villain")
B(2.0, "v_temple", ["drip", "low_drone"], cam="pull", fx=["mist"])
L("Eel", "The boy knew, Patriarch. He knew where I'd be standing before I did.", "pained", v="v_eel_kneel", cam="push")
L("YanShu", "Sit up, Eel. You lost a scroll, not your spine.", "velvet", v="v_yanshu", cam="push", fx=["mist"])
L("YanShu", "Hold still. Fire is only water that forgot what it was.", "velvet", v="v_eel_kneel", cam="push", fx=["mist"])
L("YanShu", "Tell me exactly what he said. Not what he did. What he said.", "velvet", v="v_yanshu")
L("Eel", "He said, mind the flame.", "pained", v="v_eel_kneel")
L("YanShu", "A lamp keeper's prayer. Then he isn't guessing. He's reading.", "velvet", v="v_yanshu_close", cam="push")
L("YanShu", "Someone on that mountain has read ahead in the book.", "velvet", v="v_yanshu")
L("WuShen", "A servant with a cracked dantian, Patriarch.", "gravel", v="v_wushen", cam="push")
L("YanShu", "A servant who knew the Eel's route, the scripture's cave, and Feng Tai's left foot. By morning he'll know more.",
  "velvet", v="v_yanshu_close", cam="push")
L("YanShu", "When someone reads ahead, you don't race him to the next page.", "velvet", v="v_yanshu_close")
L("YanShu", "You skip to the last one.", "soft", ["low_boom"], v="v_moon_eye", cam="push")
L("WuShen", "The Drowning Night was set for two years from now.", "gravel", v="v_wushen")
L("YanShu", "The moon is a lantern, Wu Shen. It burns our lifespans for oil and calls it Heaven. Every day we wait, it burns a little more of us.", "velvet",
  v="v_moon_eye")
L("YanShu", "Now it's set for tonight. Take the Third Tide. Drown the Hall of Lamps.", "velvet", v="v_yanshu", cam="push")
L("WuShen", "And the children?", "quiet", v="v_wushen_close", cam="push")
L("YanShu", "Ferry them gently, Wu Shen. You always do.", "gentle", v="v_yanshu_close")
L("WuShen", "And if the boy is waiting in the Hall?", "gravel", v="v_wushen_close")
L("YanShu", "Then he'll learn what every lamp learns, sooner or later. Oil runs out.", "velvet", v="v_yanshu")
L("WuShen", "Their gate is warded. Their Hall is locked.", "gravel", v="v_wushen")
L("YanShu", "Our friend on the mountain will leave a door open. He always does, when he's frightened enough.", "velvet", v="v_yanshu")
B(1.8, "v_wushen_turn", ["water_rise"], cam="pull", fx=["mist"])

# ───────────────────────── S13 WET GLOVES / ZERO ─────────────────────────
scene("s13", "Every lamp reads zero", "night_corridor", "tension")
L("Narrator", "I climbed out of that well soaked, burned, and grinning like an idiot. I had the scripture. I had two years.", "warm",
  v="k_climb", cam="tiltup", fx=["drips"])
B(1.4, "k_corridor", ["footsteps"], cam="push")
L("Tao", "Out late, little brother?", "soft", v="k_tao", cam="push")
L("Ren", "Couldn't sleep.", "flat", v="k_ren", cam="push")
L("Tao", "Neither could the lamps. They've been flickering all evening. I trimmed every wick myself.", "soft", v="k_tao")
L("Tao", "Get some sleep, little brother. Big day tomorrow.", "soft", v="k_tao")
B(2.2, "k_glove", ["drip", "drip", "drip"], cam="push", fx=["slowmo"])
B(1.4, "k_tao_back", ["footsteps"], cam="drift")
L("System", "Updating Life Lamps.", "cheerful", ["ui_tick"], v="k_flicker", fx=["flicker"],
  win={"kind": "info", "title": "LIFE LAMPS", "rows": ["Updating..."]})
L("Narrator", "Every lamp on the mountain flickered at once.", "quiet", v="k_flicker", cam="push", fx=["flicker"])
L("Narrator", "Jun's. Seven hundred thirty-one days. Zero.", "dread", ["glitch"], v="k_jun_zero", cam="push",
  lamp={"who": "LU JUN", "oil": "0 DAYS", "roll": "731"})
L("Narrator", "Every disciple. Every cook. Every kid in the kitchen. Zero.", "dread", v="k_lamps_zero", cam="pull", fx=["flicker"])
L("Narrator", "The Drowning Night wasn't two years away. It was tonight. And I was the one who'd moved it.", "dread",
  v="k_ren_realize", cam="push", fx=["flicker"])
B(1.6, "k_bell", ["bell_alarm"], cam="shake")
L("Ren", "Master! They're coming. Tonight. Up the stairs.", "urgent", v="k_ren_run", cam="shake", fx=["speed"])
L("Lan", "Who's coming? Ren, who?", "urgent", v="k_lan_wake", cam="push")
L("Ren", "Everyone I couldn't stop last time.", "urgent", v="k_ren_run")
