# THE LAMP KEEPER RETURNS — Episode 2 "Nine Days" — part 1 (hook → day 2 / fight 1)
# speakers: Narrator Ren System SystemLan Lan Jun Tao YinYu YanShu WuShen Eel JinHao MoLing Kid

# ───────────────────────── S01 HOOK — DAY EIGHT ─────────────────────────
scene("s01", "Hook — Day eight", "hall_flood", "hook")
B(1.4, "hk_water", ["water_rise"], cam="push", fx=["caustics"])
L("Narrator", "There are two kinds of people who walk into the Hall of Lamps at night.", "cold", v="hk_hall", cam="push",
  fx=["flicker", "drips"])
L("Narrator", "Keepers. And people who want the lights out.", "cold", ["flame_out"], v="hk_bride", cam="push", fx=["mist"])
L("MoLing", "Which of you wasn't here last week, little keeper?", "whisper", v="hk_bride_close", cam="push", fx=["mist", "drips"])
L("Narrator", "Day eight. She came for one lamp. Mine.", "cold", v="hk_ren_lamp", cam="push", fx=["glow", "drips"])
L("Narrator", "Which was a problem. Because the thirty-two days burning inside it didn't belong to me.", "heavy",
  v="hk_ren_lamp", lamp={"who": "BAI REN", "oil": "32 DAYS"})
L("MoLing", "Whose oil are you burning, keeper?", "whisper", ["water_surge"], v="hk_veil", cam="shake", fx=["speed"])
B(0.8, "hk_veil", ["impact_big"], cam="shake", fx=["flash"])
L("Narrator", "Good question. I'd been asking it for a week.", "dry", v="black", fx=["fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 DAY ONE — RETURNS ─────────────────────────
scene("s03", "Day one — No returns", "interior_dawn", "system")
B(1.6, "d1_hall", ["chime_soft"], cam="pull", fx=["dust", "rays"], overlay={"text": "DAY ONE", "style": "day"})
L("Narrator", "Seven days earlier.", "quiet", v="d1_hall", fx=["dust", "rays"])
L("Narrator", "Four hundred and twelve lamps. I'd counted them nine times since sunrise. The number didn't get smaller.", "weary",
  v="d1_plinth", cam="push", fx=["dust"])
L("Narrator", "The new one sat on the plinth that had been empty for three hundred years. Label in my master's handwriting. My name.", "quiet",
  v="d1_lamp", cam="push", fx=["glow"], overlay={"text": "Bai Ren", "style": "label"})
L("Narrator", "Thirty-two days of oil. Hers. The days she lost when the Ferryman's oar broke her ribs.", "heavy",
  v="d1_lamp", lamp={"who": "BAI REN", "oil": "32 DAYS"})
L("Narrator", "So I did the obvious thing. I tried to give them back.", "dry", v="d1_pour", cam="push")
B(1.6, "d1_pour", ["chime_soft"], cam="push", fx=["glow", "slowmo"])
B(0.7, "d1_pour", ["fire_whoomp"], cam="shake", fx=["flash"])
L("System", "Transfer denied! We're unable to process returns at this time.", "cheerful", ["glitch"], v="d1_burn", cam="push",
  fx=["glitch"], win={"kind": "penalty", "title": "TRANSFER DENIED", "rows": ["Returns are not accepted.",
                                                                         "Reason: RULE 4", "Your flame is very important to us!"]})
L("Ren", "It's her oil.", "hard", v="d1_ren", cam="push")
L("System", "It was her oil, Keeper. Now it's yours. Oil only goes one way. Like rivers. And time. And customers.", "cheerful",
  v="d1_ren")
L("Ren", "Then tell me rule four.", "hard", v="d1_ren", cam="push")
L("System", "Rule four is available to Keepers of the Kindling realm and above! You are currently... decorative.", "cheerful",
  v="d1_ren")
L("System", "Main quest reminder! Nine Days. Keep Hu Lan's lamp burning past day nine.", "cheerful", ["chime"], v="d1_window",
  cam="drift", fx=["glow"], win={"kind": "main", "title": "MAIN QUEST", "rows": ["NINE DAYS",
                                                                                  "Keep Hu Lan's lamp burning past day 9.",
                                                                                  "Failure: ALL remaining Memory Oil"]})
L("Narrator", "Nine days until the Iron Crane banquet. In my old life, my master drank one cup of wine there and never stood up again.", "heavy",
  v="d1_window")
L("Narrator", "I didn't know who poured it. I'd spent fifteen years trying to find out.", "cold", v="d1_ren", cam="push")
L("Narrator", "And somewhere in year twenty-two, a memory I'll never get back might have told me.", "heavy", v="d1_ren")
L("Narrator", "So I made a list. Everyone who'd sit at that table. Feng Tai. His father. Six Alliance elders. Forty servants. One wine steward with a limp.", "cold",
  v="d1_list", cam="push", fx=["dust"])
L("Narrator", "Last time, I'd suspected every one of them. I'd been wrong about at least forty-eight.", "dry", v="d1_list")
L("System", "Helpful tip, Keeper! Suspecting everyone is very efficient. You're bound to be right eventually!", "cheerful", v="d1_list")

# ───────────────────────── S03b HER HANDWRITING ─────────────────────────
scene("s03b", "Her handwriting", "interior_day", "family")
L("Lan", "Brat. Come here. What's this I hear about a lamp on the founder's plinth?", "gruff", v="hw_lan_bed", cam="push", fx=["dust", "rays"])
L("Ren", "It's mine. You made it. After the flood.", "careful", v="hw_ren", cam="push")
L("Lan", "I made it.", "flat", v="hw_lan_bed")
L("Ren", "The label's in your handwriting, Master.", "careful", v="hw_ren")
B(1.8, "hw_lan_label", ["silence"], cam="push", fx=["dust"])
L("Lan", "It is my handwriting. It's my stupid little hook on the R. I've never seen that lamp in my life.", "quiet", v="hw_lan_label", cam="push")
L("Lan", "Ren. I was lying in this bed with three broken ribs. I couldn't hold a brush.", "quiet", v="hw_lan_bed", cam="push")
L("Narrator", "She looked at me the way she'd looked at the ditch, ten years ago. Like she'd found something that wasn't supposed to be there.", "quiet",
  v="hw_lan_look", cam="push")
L("Lan", "Well. A lamp's a lamp. Keep it lit. And chin up. You're making that face again.", "warm", v="hw_lan_look")

# ───────────────────────── S04 WORDLESS — THE BROOM LESSON ─────────────────────────
scene("s04", "Brooms", "interior_day", "family")
B(2.4, "wl_yard", ["wind"], cam="pull", fx=["petals", "rays"])
B(2.8, "wl_lan_kids", [], cam="push", fx=["petals", "rays"])
B(2.6, "wl_hands", [], cam="push", fx=["petals"])
B(2.4, "wl_ren_door", ["heartbeat"], cam="push", fx=["dust", "rays"])
B(2.6, "wl_lan_laugh", [], cam="push", fx=["petals", "rays"], lamp={"who": "HU LAN", "oil": "9 DAYS"})
B(2.2, "wl_kid_bow", [], cam="drift", fx=["petals"])
B(2.6, "wl_ren_door", [], cam="push", fx=["dust", "rays"])
L("Lan", "Are you going to stand there like a coat rack, or are you going to sweep?", "warm", v="wl_lan_look", cam="push",
  fx=["petals", "rays"])
L("Ren", "Sweep, Master.", "soft", v="wl_ren_door")
L("Kid", "Senior Brother Ren, Master says a broom is just a sword that does chores!", "excited", v="wl_kid_bow", cam="push")
L("Lan", "And a sword is just a broom that does murder. Grip, Xiao Bo. Thumb on top.", "dry", v="wl_lan_kids", cam="push")
L("Narrator", "She taught me that exact grip when I was six. Same words. Same thumb.", "quiet", v="wl_hands", cam="push")
L("Narrator", "In my old life, I never got to watch her teach anyone else. There wasn't anyone else left.", "heavy", v="wl_lan_laugh")

# ───────────────────────── S05 DAY TWO — THE GOLDEN LEDGER ─────────────────────────
scene("s05", "Day two — The Golden Ledger", "mountain_day", "villain_light")
B(1.6, "gl_gate", ["crowd", "wheels"], cam="pull", fx=["dust"], overlay={"text": "DAY TWO", "style": "day"})
L("Narrator", "On the second day, the bank came up the mountain. Banks can smell a flood from three provinces away.", "dry",
  v="gl_gate", cam="push")
L("JinHao", "Moonwell Sect! Jin Hao, Golden Ledger House. I'm here about your little flood.", "posh", v="gl_jin", cam="push", fx=["dust"])
L("JinHao", "Clause nine. If the collateral is damaged, the debt is called. Your well flooded. Your hall flooded. Your instructor is flat on her back.", "smug",
  v="gl_jin_abacus", cam="push")
L("JinHao", "Nine thousand taels. Today. Or I'll take the deed to the well. Or, since you're short on coin, the little ones. The Ledger always needs apprentices.", "smug",
  v="gl_jin", cam="drift")
B(1.2, "gl_kids", ["crowd_gasp"], cam="push")
L("Jun", "He wants to buy children. With an abacus. Is that legal? That can't be legal.", "whisper", v="gl_crowd", cam="drift")
L("Ren", "It's legal in his ledger.", "whisper", v="gl_crowd")
L("Tao", "Young Master Jin, please. We buried twelve people this week. Give us until the tournament.", "soft", v="gl_tao", cam="push")
L("JinHao", "Grief isn't currency, Brother Tao. I checked.", "smug", v="gl_jin_close", cam="push")
L("Narrator", "Jin Hao. Heir of the Golden Ledger. In six years, an Alliance auditor finds a hidden bead in his abacus, and half the sects in the south discover their debts were invented.", "dry",
  v="gl_jin_abacus", cam="push")
L("Narrator", "But that was six years away. I needed it today.", "cold", v="gl_ren", cam="push")
L("Narrator", "And I knew something else. After the drowning, in my old life, I found Moonwell's loan contract in the mud. I read it a hundred times, wishing.", "quiet",
  v="gl_ren")
L("Narrator", "Clause fourteen.", "cold", v="gl_ren", cam="push")
L("Ren", "Young Master Jin. Your abacus is wrong.", "calm", v="gl_ren", cam="push")
B(1.0, "gl_jin_close", ["silence"], cam="push")
L("JinHao", "The lamp boy. The one who threw Feng Tai into a horse trough. I heard. I laughed.", "amused", v="gl_jin_close")
L("JinHao", "The Golden Abacus has never been wrong. It counted my grandfather's fortune. It will count your funeral.", "smug", v="gl_jin_abacus")
L("JinHao", "Look at that arm. Burned black. Did you lose a fight with a stove, lamp boy?", "amused", v="gl_jin_close", cam="push")
L("Jun", "He beat a Tide Lord with that arm. And a duck.", "offended", v="gl_crowd")
L("JinHao", "A duck. Moonwell's finest. Write that in the ledger, someone. Assets: one duck.", "smug", v="gl_jin_close")
L("Ren", "Third row. Seventh bead. It's hollow. It slides when you sneeze.", "calm", v="gl_ren", cam="push")
B(1.2, "gl_crowd", ["crowd"], cam="drift")
L("Narrator", "He didn't know I'd seen that bead before. In an auditor's hand, on a silk cloth, six years from now.", "dry",
  v="gl_jin_freeze", cam="push")
L("Narrator", "And he didn't know that clause fourteen was waiting for him to do exactly what he was about to do.", "cold",
  v="gl_jin_freeze")
L("JinHao", "You little gutter lamp. Golden Abacus Palm. Compound Interest!", "furious", ["wind_burst"], v="gl_jin_strike",
  cam="shake", fx=["speed", "glow"])
L("System", "Side quest! Paid in Full. Reward: wick repair. Failure: one year of Memory Oil.", "cheerful", ["chime"],
  v="gl_jin_strike", win={"kind": "quest", "title": "SIDE QUEST", "rows": ["PAID IN FULL", "Settle Moonwell's account.",
                                                                          "Reward: Wick repaired +5%",
                                                                          "Failure: −1 year of Memory Oil"]})
B(0.6, "gl_beads", ["whoosh"], cam="shake", fx=["speed", "sparks"])
L("Narrator", "Gold beads. Eighty-one of them. Each one hits harder than the last. That's the joke. Interest.", "fast",
  v="gl_beads", cam="shake", fx=["speed", "sparks"])
L("Ren", "Wick Step.", "strain", ["whoosh"], v="gl_wickstep", cam="panl", fx=["afterimage", "speed"])
B(0.6, "gl_wickstep", ["whoosh"], cam="panr", fx=["afterimage", "speed", "flip"])
L("Narrator", "Left hand only. My right arm was still black to the elbow. Luckily, you only need one finger to find a wick.", "dry",
  v="gl_snuff", cam="push")
L("Ren", "Snuff.", "whisper", ["snuff"], v="gl_snuff", cam="push", fx=["glow"])
B(1.0, "gl_burst", ["impact_big", "crack"], cam="shake", fx=["flash", "sparks", "freeze"])
B(1.4, "gl_mud", ["splash", "thud"], cam="shake", fx=["debris"])
L("Jun", "Compound interest! He's paying it! All of it! In the mud!", "delighted", v="gl_crowd", cam="drift")
L("Kid", "Senior Brother Ren beat the bank! With one hand!", "excited", v="gl_kids", cam="push")
B(1.2, "gl_bead", ["chime_soft"], cam="push", fx=["slowmo"])
L("Narrator", "The seventh bead in the third row rolled to my feet. Hollow. Everybody heard it rattle.", "dry", v="gl_bead")
L("Ren", "Clause fourteen. If the creditor raises a hand against the debtor on sect ground, the debt is void. Your grandfather wrote it. He was proud of it.", "calm",
  v="gl_ren_contract", cam="push")
L("Ren", "You raised both.", "calm", v="gl_ren_contract")
B(1.4, "gl_crowd", ["crowd"], cam="pull")
L("JinHao", "This isn't over. The Ledger never forgets a debt.", "shaking", v="gl_jin_mud", cam="push")
L("Ren", "Good. Then it'll remember this one's paid.", "cold", v="gl_ren_contract", cam="push")
L("System", "Quest complete! Wick repaired: five percent. We love a satisfied customer!", "cheerful", ["chime"], v="gl_ren_contract",
  win={"kind": "reward", "title": "QUEST COMPLETE", "rows": ["PAID IN FULL", "Wick repaired: +5%  (15%)"]})
B(1.6, "gl_tao_glove", ["paper"], cam="push", fx=["slowmo"])
L("Tao", "May I? I'll keep the contract safe in my room. You've had enough excitement for one week, little brother.", "soft",
  v="gl_tao", cam="push")
L("Narrator", "Tao Ming folded the contract into his sleeve. His glove left a wet print on the paper. It hadn't rained in two days.", "quiet",
  v="gl_tao_glove", cam="push")
