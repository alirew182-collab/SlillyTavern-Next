# THE LAMP KEEPER RETURNS — Episode 6 "Nine Peaks: Qualifiers" — part 1
# (hook → title → six days → the letter → the road → the girl with the hawthorn → registration → skirmish: Gu Shan)
# v = staging key (rig/stage_src.py): background + puppets; the renderer frames the speaker automatically.
# cam: wide | two | close | push | pull | shake ; act = puppet action for that line.

# ───────────────────────── S01 HOOK — THE UNKNOWN SWORD ─────────────────────────
scene("s01", "Hook — The unknown sword", "arena_wind", "hook")
B(1.6, "hook_arena", ["wind", "crowd_far"], cam="pull", fx=["dust"])
L("Narrator", "In my first life, I fought in the Nine Peaks qualifiers. I remember every opponent. Every scar they gave me.", "cold",
  v="hook_arena", cam="push", fx=["dust"])
L("Narrator", "She wasn't one of them.", "cold", v="hook_xn", cam="close")
L("XueNing", "Three strikes, Keeper. That's what you're worth. I've already counted them.", "calm", v="hook_xn", cam="close")
B(0.9, "hook_clash", ["sword_draw", "whoosh"], cam="shake", fx=["speedlines"])
B(0.5, "hook_clash", ["impact_big"], fx=["impact"])
L("System", "Warning! Unknown variable detected. This person does not appear in our records!", "cheerful", ["glitch"], v="hook_xn",
  fx=["glitch"], win={"kind": "glitch", "title": "WARNING", "rows": ["UNKNOWN VARIABLE", "Record: not found", "Fate line: —"]})
L("Narrator", "The future I remembered had started lying to me. And the first lie had a sword.", "heavy", v="hook_arena", cam="pull",
  fx=["dust"])
B(0.8, "black", ["silence"], fx=["fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 SIX DAYS ─────────────────────────
scene("s03", "Six days", "interior_dawn", "family")
B(1.6, "kitchen", ["bell_far", "birds"], cam="pull", fx=["rays", "steam"],
  overlay={"text": "SIX DAYS", "style": "day"})
L("Narrator", "Six days. That's how long the System had given a little girl who folded paper boats for the dead.", "cold",
  v="kitchen", cam="wide", fx=["rays", "steam"])
L("Narrator", "Ah-Mei didn't know. She thought the glow in her palm was a gift from the sea.", "quiet", v="k_ahmei", cam="close")
L("AhMei", "Brother Ren, look. If I hold it to the window, it makes a little moon on the wall.", "bright", v="k_ahmei", cam="close",
  act="smile")
L("Ren", "It's a good moon. Keep it in your pocket today.", "quiet", v="k_ren_ahmei", cam="two")
L("AhMei", "Why?", "curious", v="k_ren_ahmei")
L("Ren", "Moons get stolen.", "flat", v="k_ren_ahmei", cam="close")
L("System", "Reminder! Upcoming Ascension. Ah-Mei, sixty-one years. Six days remaining. We look forward to serving you!", "cheerful",
  ["chime", "glitch"], v="k_ren_ahmei", win={"kind": "redink", "title": "REMINDER",
                                             "rows": ["UPCOMING ASCENSION", "AH-MEI · 61 YEARS", "Six days remaining"]})
L("Narrator", "I'd stopped answering it. It didn't seem to mind.", "cold", v="k_ren", cam="close")
L("Lan", "You're doing the face again, brat.", "gruff", v="k_lan", cam="close")
L("Ren", "I don't have a face, Master.", "flat", v="k_ren_lan", cam="two")
L("Lan", "You have exactly one face, and it's the one that ends with me sewing you back together.", "dry", v="k_lan", cam="close")
L("Jun", "Can we talk about the important thing? The qualifiers start tomorrow, and I have designed a new talisman.", "fast",
  v="k_jun", cam="close", act="talk")
L("Lan", "Is it a duck?", "dry", v="k_lan")
L("Jun", "It is a much more aggressive duck.", "proud", v="k_jun", cam="close")
L("Narrator", "Tao Ming poured the tea. Left hand. The gloves were new again. Grey this time, not black.", "quiet", v="k_tao", cam="close")
L("Narrator", "He'd started humming again. The same three notes his mother used to sing. I couldn't tell if that was good news.", "quiet",
  v="k_tao", act="hum")
L("Tao", "The Moonwell entry fee is paid, Master. I sold the old bronze bell.", "soft", v="k_tao", cam="close")
L("Lan", "That bell was older than me.", "gruff", v="k_lan")
L("Tao", "So was the debt.", "soft", v="k_tao", act="smile")

# ───────────────────────── S04 THE LETTER ─────────────────────────
scene("s04", "The letter", "interior_dawn", "mystery")
B(1.4, "k_window", ["paper_rustle", "wind"], cam="push", fx=["rays"])
L("Narrator", "The letter was on the windowsill. No courier had climbed the mountain. Yin Yu never needed to.", "quiet", v="ins_letter",
  cam="push")
L("Narrator", "The seal was a ferry oar. The handwriting was slow and heavy, like a man rowing.", "quiet", v="ins_letter")
L("WuShen", "Keeper. Heaven does not keep its own calendar. Men keep it for Heaven. Every Ascension is written down before it happens.", "gravel",
  v="ins_letter", fx=["glow"])
L("WuShen", "The book is called the Moon Account. It sleeps in the Ledger Tower on the ninth peak. Only finalists of the tournament may climb.", "gravel",
  v="ins_letter")
L("WuShen", "If you want to un-write a little girl, you will have to win the right to read about her. Row well.", "gravel", v="ins_letter")
L("Ren", "The Golden Ledger House.", "cold", v="k_ren", cam="close")
L("Narrator", "In my first life, the Ledger House had owned half the Alliance. I'd thought they just lent money.", "cold", v="k_ren")
L("Narrator", "I'd never asked what they were lending against.", "cold", v="k_ren", cam="push")
L("System", "New main quest! Nine Peaks: Qualifiers. Win a seat in the finals. Reward: Memory Oil, six months. Failure: please see Reminder.", "cheerful",
  ["chime"], v="k_ren", win={"kind": "quest", "title": "MAIN QUEST",
                             "rows": ["NINE PEAKS: QUALIFIERS", "Win a seat in the finals", "Reward: Memory Oil +6 months",
                                      "Failure: please see Reminder"]})
L("Lan", "Well? Are we going, or are you going to glare at a letter until it confesses?", "gruff", v="k_ren_lan", cam="two")
L("Ren", "We're going.", "hard", v="k_ren_lan", cam="close")
L("AhMei", "Can I come? I've never seen nine mountains.", "bright", v="k_ahmei", cam="close")
L("Narrator", "Leaving her behind meant leaving her alone with six days. I said yes before Master could say no.", "quiet", v="kitchen",
  cam="wide")

# ───────────────────────── S04b THE WELL ─────────────────────────
scene("s04b", "The well", "night_calm", "family")
B(1.6, "well", ["crickets", "wind"], cam="pull", fx=["fireflies"])
L("Narrator", "That night, Master found me at the well. She always found me at the well. I think she thought I was going to jump in again.", "quiet",
  v="well_two", cam="two", fx=["fireflies"])
L("Lan", "You were six the first time. You said you wanted to see where the moon goes in the daytime.", "warm", v="well_lan", cam="close")
L("Ren", "Did I find out?", "quiet", v="well_ren", cam="close")
L("Lan", "You found out that wells are cold and masters are loud. Educational night, all round.", "dry", v="well_lan", act="smile")
L("Lan", "Brat. Whatever you're carrying, it's too heavy for a sixteen-year-old. Put half of it down. I'll hold it.", "warm", v="well_lan",
  cam="close")
L("Narrator", "I wanted to tell her. That she'd died once at a banquet. That the oil I'd saved her with had to come from somewhere.", "quiet",
  v="well_ren", cam="close")
L("Narrator", "That somewhere had a name, and the name was eight years old.", "heavy", v="well_ren", cam="push")
L("Ren", "Your arm, Master. Does it still hurt?", "quiet", v="well_two", cam="two")
L("Lan", "Only when I lift it. So I lift the other one. That's what the other one is for.", "warm", v="well_lan", cam="close")
L("Lan", "Chin up, brat. Whatever it costs, we'll pay it together.", "warm", v="well_lan", cam="push", act="smile")
L("Narrator", "She meant it kindly. She had no idea how exact it was.", "quiet", v="well", cam="pull", fx=["fireflies"])

# ───────────────────────── S05 THE ROAD TO CLOUDSTEP ─────────────────────────
scene("s05", "The road to Cloudstep", "mountain_wind", "journey")
B(2.0, "road", ["wind", "cart_wheels"], cam="pan", fx=["clouds"])
L("Narrator", "The Nine Peaks are nine mountains that pretend to be friends. Every three years they meet at Cloudstep Terrace and decide who matters.", "dry",
  v="road", cam="pan", fx=["clouds"])
L("Jun", "There are flags. There are flags on the flags. Ren, someone has hung a flag on a goat.", "delighted", v="road_jun", cam="close")
L("Lan", "Iron Crane goat. They put their crest on everything that can't object.", "dry", v="road_two", cam="two")
L("Lan", "Rules, since none of you read them. Three bouts on the first day, two on the second. Out of the ring is out. Dead is also out.", "dry",
  v="road_two", cam="two")
L("Jun", "What if you're dead and still in the ring?", "curious", v="road_jun", cam="close")
L("Lan", "Then you've won, and you can explain it to the judges yourself.", "dry", v="road_two", cam="close")
L("Narrator", "In my first life, I lost in the second round of the finals to a man who cheated. Two years later, I killed him for something worse.", "cold",
  v="road", cam="pan", fx=["clouds"])
L("Narrator", "This time, I'd decided to win cleanly. That decision lasted about an hour.", "dry", v="road", fx=["clouds"])
L("Narrator", "Sixty-four small sects had come for nine seats. Most of them owed money to the same house.", "cold", v="gate", cam="tiltup",
  fx=["clouds", "banners"])
B(1.6, "gate", ["crowd", "drums_far"], cam="push", fx=["banners"])

# ───────────────────────── S06 THE GIRL WITH THE HAWTHORN (WORDLESS) ─────────────────────────
scene("s06", "The girl with the hawthorn", "market", "lament")
B(2.0, "mk_street", ["crowd", "bell_far"], cam="pan", fx=["lanterns"])
B(2.4, "mk_girl", ["crowd_muffle"], cam="push", act="laugh")
B(2.2, "mk_ren", ["heartbeat"], cam="close", act="freeze")
B(1.6, "ins_lamp_out", ["snuff", "water_rush"], cam="push", fx=["flash", "smoke"])
B(2.0, "mk_girl", ["crowd_muffle"], cam="close", act="laugh")
B(2.6, "mk_ren_buy", ["coins", "chime_soft"], cam="two", act="give")
B(2.4, "mk_girl", ["chime_soft"], cam="close", act="bow")
B(2.2, "mk_ren", ["wind"], cam="close", act="breathe")
B(1.8, "mk_street", ["crowd"], cam="pull", fx=["lanterns"])
L("Jun", "Who was that?", "curious", v="mk_jun_ren", cam="two")
L("Ren", "Nobody. Somebody who sold lanterns.", "quiet", v="mk_jun_ren", cam="close")
L("Narrator", "In my first life, she sold lanterns at the foot of Moonwell. The night the Hall flooded, her lamp was the ninth to go out.", "quiet",
  v="mk_ren", cam="close")
L("Narrator", "She had never come to Cloudstep. In this life, she had. Something I'd done had moved her here. I didn't know what.", "quiet",
  v="mk_street", cam="pull")

# ───────────────────────── S07 REGISTRATION ─────────────────────────
scene("s07", "Registration", "hall_crowd", "tension")
B(1.6, "reg", ["crowd", "brush"], cam="pull", fx=["dust"])
L("Announcer", "Moonwell Sect. Forty disciples. One well. Debt to the Golden Ledger House: three hundred taels. Next!", "official",
  v="reg_elder", cam="close")
L("GuShan", "Moonwell? The sect that sold its own bell to pay the entry fee?", "sneer", ["crowd_laugh"], v="reg_gushan", cam="close")
L("Narrator", "Gu Shan. Nephew of the Alliance's Martial Censor. Last spring, we'd embarrassed him at a banquet. He had the memory of a ledger.", "dry",
  v="reg_gushan", cam="push")
L("GuShan", "Master Hu Lan. They say you can't lift your sword arm anymore. Is that why you brought children?", "sneer", v="reg_gushan_lan",
  cam="two")
L("Lan", "I brought children because I didn't need adults.", "cold", v="reg_gushan_lan", cam="close")
L("GuShan", "Then let's settle it before the tournament wastes everyone's time. A friendly bout. If the servant boy wins, I'll pay Moonwell's debt myself.", "sneer",
  v="reg_gushan", cam="close")
L("GuShan", "If he loses, Moonwell withdraws. And the old woman bows to my uncle.", "sneer", v="reg_gushan")
L("JinHao", "Witnessed. The House loves a wager with clear terms.", "smooth", ["coins"], v="reg_jinhao", cam="close")
L("Narrator", "Jin Hao. Heir of the Golden Ledger House. The politest man I ever saw ruin a city.", "cold", v="reg_jinhao", cam="push")
L("Ren", "Accepted. One condition.", "flat", v="reg_ren", cam="close")
L("GuShan", "A servant with conditions.", "sneer", v="reg_gushan")
L("Ren", "If I don't draw my sword, you apologise to her as well.", "flat", v="reg_ren", cam="close")
L("System", "Side quest! Mind your manners. Defeat Gu Shan without drawing a blade. Reward: Wick plus one. Penalty: embarrassment, yours.", "cheerful",
  ["chime"], v="reg_ren", win={"kind": "quest", "title": "SIDE QUEST",
                               "rows": ["MIND YOUR MANNERS", "Win without drawing a blade", "Reward: Wick +1"]})

# ───────────────────────── S08 SKIRMISH — GU SHAN ─────────────────────────
scene("s08", "Skirmish — Gu Shan", "arena_wind", "fight")
B(1.2, "sk_wide", ["crowd_roar", "gong"], cam="pull", fx=["dust"])
L("GuShan", "Censor's Cloud Palm. Kneel, servant!", "shout", ["whoosh"], v="sk_gushan_atk", cam="push", fx=["speedlines"])
B(0.6, "sk_gushan_atk", ["whoosh"], cam="push", fx=["speedlines", "smear"])
B(0.5, "sk_dodge", ["cloth_snap"], cam="shake", fx=["afterimage"])
L("Narrator", "His palm was all wrist. Big wind, no root. I stepped into the gap in his breath.", "cold", v="sk_dodge", fx=["slowmo"])
B(0.6, "sk_gushan_atk2", ["whoosh", "whoosh"], fx=["smear"])
B(0.5, "sk_dodge2", ["cloth_snap"], cam="shake", fx=["afterimage"])
B(0.7, "sk_sheath_tap", ["wood_knock", "impact_small"], cam="shake", fx=["impact"])
L("GuShan", "Stand still and fight!", "shout", v="sk_gushan_mad", cam="close")
B(0.6, "sk_gushan_atk3", ["whoosh"], fx=["speedlines", "smear"])
B(0.8, "sk_trip", ["cloth_snap", "body_fall"], cam="shake", fx=["impact"])
B(1.0, "sk_vat", ["water_splash_big", "crowd_roar"], cam="shake", fx=["splash"])
L("Narrator", "The registration ink vat. Three feet deep, black as a debt.", "dry", v="sk_vat", cam="push")
B(1.2, "sk_gushan_ink", ["crowd_laugh"], cam="close", act="shock")
L("Ren", "You owe her an apology.", "flat", v="sk_ren_win", cam="close")
L("GuShan", "I... apologise, Master Hu.", "humiliated", v="sk_gushan_ink", cam="close")
L("Lan", "Louder. The goat didn't hear.", "smug", ["crowd_laugh"], v="sk_lan_smug", cam="close")
L("System", "Side quest complete! Wick plus one. Thank you for minding your manners!", "cheerful", ["chime"], v="sk_ren_win",
  win={"kind": "reward", "title": "SIDE QUEST COMPLETE", "rows": ["MIND YOUR MANNERS", "Reward: Wick +1"]})
L("JinHao", "Three hundred taels. Paid in full by the Censor's family. Moonwell is officially debt free.", "smooth", ["coins"], v="reg_jinhao",
  cam="close")
L("JinHao", "How strange. It's been a long time since anyone on our books had a balance of zero.", "smooth", v="reg_jinhao", cam="push",
  act="smile")
