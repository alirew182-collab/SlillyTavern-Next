# THE LAMP KEEPER RETURNS — Episode 7 — part 2
# (Ledger Tower banquet: the smart villain's offer → stair ambush (MEDIUM FIGHT, Lan's showcase) → the letter opened (MIDPOINT TWIST) → three lampless)

# ───────────────────────── S08 THE LEDGER TOWER ─────────────────────────
scene("s08", "The Ledger Tower", "teahouse", "villain")
B(1.8, "tower_ext", ["wind", "lanterns", "coins"], cam="tiltup", fx=["lanterns"])
L("Narrator", "The Ledger Tower had nine floors, and every one of them was lit. Someone was paying for that much oil. Someone always is.", "cold",
  v="tower_ext", cam="tiltup", fx=["lanterns"])
L("Narrator", "Ah-Mei held my hand the whole way up. Her name was on the guest list. Page one. I'd checked twice.", "quiet", v="bq_ren_ahmei",
  cam="two")
L("JinHao", "The Keeper and his little moon! Come in, come in. Mind the floors. They're polished with interest.", "smooth", ["coins"],
  v="bq_jinhao", cam="close", act="smile")
L("AhMei", "Brother Ren, everything here is gold.", "awed", v="bq_ahmei", cam="close")
L("JinHao", "Not everything, little one. Some of it is just very well accounted for.", "smooth", v="bq_jinhao", cam="close")
L("Narrator", "He sat us at the high table, between the sect elders and a man in a mask made of coins who didn't eat, and didn't speak, and didn't take his eyes off Ah-Mei.", "cold",
  v="bq_collector", cam="push")
L("Lan", "Who's the coin purse?", "dry", v="bq_lan", cam="close")
L("JinHao", "The House's champion. He'll be your opponent in the final, Keeper. We call him the Collector. He's very good at endings.", "smooth",
  v="bq_jinhao", cam="close")
L("JinHao", "Which brings me to business. You've read page one, so let me be plain.", "smooth", v="bq_jinhao_ren", cam="two")
L("JinHao", "Sixty-one years. The girl's. Recorded against your name. I can't forgive it, Keeper. Debts aren't forgiven. They're transferred.", "smooth",
  v="bq_jinhao", cam="close")
L("JinHao", "Lose the final, and I'll move the account to someone who won't miss it. A beggar. A criminal. A Lotus Pavilion heir, perhaps. The girl walks home.", "smooth",
  v="bq_jinhao", cam="close", act="smile")
L("Narrator", "At the far end of the table, Mo Qiu sat in a borrowed robe with his hair still damp. Jin Hao let his eyes rest on him a moment too long.", "cold",
  v="bq_moqiu", cam="push")
L("MoQiu", "Why is he looking at me like that?", "sputter", v="bq_moqiu", cam="close")
L("JinHao", "Because you lost to a sheath, young master, and your father hasn't paid for the robe. Accounts have a way of finding the people who can't afford them.", "smooth",
  v="bq_jinhao", cam="close", act="smile")
L("Narrator", "Mo Qiu went white. For a moment, I almost liked him. Then he glared at me as if it were my fault, and the moment passed.", "dry",
  v="bq_moqiu", cam="close")
L("Ren", "And if I win?", "flat", v="bq_ren", cam="close")
L("JinHao", "Then the account closes on schedule. With interest. Winners always pay more, Keeper. That's what makes it a prize.", "smooth",
  v="bq_jinhao", cam="close")
L("Narrator", "It was a beautiful offer. It was clean, and it was fair, and it put someone else's name in the dark instead of hers. That was what made it his.", "cold",
  v="bq_ren", cam="push")
L("Ren", "No.", "flat", v="bq_ren", cam="close")
L("JinHao", "You keep saying that word as if it were free.", "smooth", ["coins"], v="bq_jinhao", cam="close")
L("Narrator", "He tapped the table twice. Every lantern on the ninth floor went out at once.", "cold", v="bq_dark", cam="pull")
B(0.8, "bq_dark", ["snuff", "glass_ring"], fx=["flash"])

# ───────────────────────── S09 THE STAIRS (MEDIUM FIGHT) ─────────────────────────
scene("s09", "Nine floors down", "night_rain", "fight")
B(0.6, "st_dark", ["chain_whip", "whoosh"], cam="shake", fx=["speedlines"])
L("Eel", "Evening again, little Keeper. The House hired us for the stairs. Nine floors. We're billing by the step.", "grin", v="st_eel", cam="close")
L("Lan", "Ren. Take the girl. Tao, the side door. Jun, stop looking at the duck.", "gruff", v="st_lan", cam="close")
L("Narrator", "Tao Ming knew where the side door was. He'd never been in the tower. I filed that away too.", "cold", v="st_tao", cam="close")
B(0.5, "st_diver_dash", ["whoosh"], fx=["speedlines", "smear"])
B(0.45, "st_lan_cut1", ["sword_draw", "whoosh_thin"], cam="shake", fx=["smear"])
B(0.4, "st_lan_hit1", ["impact_med", "body_fall"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "Master had one working arm. She didn't seem to have been told.", "dry", v="st_lan_cut1", fx=["slowmo"])
B(0.45, "st_lan_kick", ["whoosh", "impact_big"], cam="shake", fx=["impact"])
B(0.4, "st_lan_hit2", ["wood_crash", "body_fall"], cam="shake", fx=["impact", "sparks"])
B(0.5, "st_lan_spin", ["cloth_snap", "whoosh"], fx=["afterimage", "speedlines"])
B(0.4, "st_lan_hit3", ["impact_med"], cam="shake", fx=["impact", "sparks"])
L("Lan", "Who's next? I've got another floor of patience.", "gruff", v="st_lan", cam="close")
B(0.5, "st_guard_rush", ["armor_clank", "whoosh"], cam="shake", fx=["speedlines"])
L("Narrator", "Tower guards, this time. Four of them, in lacquered armour, with spears long enough to make the stairwell feel small.", "cold",
  v="st_guard_rush", fx=["speedlines"])
B(0.45, "st_lan_parry", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.4, "st_lan_cut2", ["whoosh_thin", "wood_crash"], cam="shake", fx=["smear", "debris"])
B(0.4, "st_lan_hit4", ["impact_big", "armor_clank"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "She cut the spears, not the men. Four shafts, one stroke. The guards were left holding very expensive walking sticks.", "dry",
  v="st_lan_cut2", fx=["slowmo"])
L("Lan", "Go home. Tell Jin Hao the stairs were slippery.", "gruff", v="st_lan", cam="close")
B(0.5, "st_xn_flip", ["cloth_snap", "whoosh_thin"], fx=["afterimage", "speedlines"])
B(0.4, "st_xn_cut", ["whoosh_thin", "impact_small"], cam="shake", fx=["smear", "impact"])
L("XueNing", "Eight hundred and ninety-nine plus nothing. Stairs don't count.", "calm", ["bead_click"], v="st_xn", cam="close", act="click")
L("Narrator", "Xue Ning came down the outside of the tower, from balcony to balcony, and took two divers off the landing without drawing more than an inch of steel. She wasn't spending strokes. She was saving one.", "cold",
  v="st_xn", cam="push")
L("Narrator", "Floor eight. Floor seven. She went down the stairs like a landslide that had learned manners.", "dry", v="st_lan_run", cam="push")
B(0.5, "st_ren_dash", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.4, "st_ren_hit", ["wood_knock", "impact_small"], cam="shake", fx=["impact"])
B(0.5, "st_eel_whip", ["water_whip", "whoosh"], cam="shake", fx=["smear", "speedlines"])
L("Eel", "Black Undertow! The water remembers your face, Keeper!", "grin", v="st_eel_whip", fx=["speedlines"])
B(0.4, "st_ren_guard", ["water_splash_big", "impact_med"], cam="shake", fx=["impact", "splash"])
L("Narrator", "I had Ah-Mei on my back and a sword I couldn't swing without hitting a nine-year-old. So I folded the flame.", "cold",
  v="st_ren_fold", cam="push", fx=["glow"])
B(0.9, "st_ren_fold", ["flame_whoof", "glass_ring"], cam="push", fx=["glow"])
L("System", "Folded Flame, stage zero! Output: very small! Very hot!", "cheerful", ["chime"], v="st_ren_fold",
  win={"kind": "status", "title": "SKILL", "rows": ["Folded Flame · stage 0", "Output: very small", "Temperature: very hot"]})
B(0.4, "st_fold_hit", ["impact_big", "steam_hiss"], cam="shake", fx=["impact", "sparks", "flash"])
B(0.8, "st_eel_steam", ["steam_hiss", "water_collapse"], cam="shake", fx=["steam"])
L("Narrator", "Water doesn't remember anything when you boil it.", "dry", v="st_eel_steam", fx=["steam"])
L("Eel", "That... wasn't on the invoice.", "pained", v="st_eel", cam="close")
B(0.5, "st_diver_dash2", ["whoosh"], fx=["speedlines", "smear"])
B(0.4, "st_jun_throw", ["paper_rustle", "pop"], cam="shake", fx=["flash"])
B(0.6, "st_duck", ["duck_quack", "impact_big"], cam="shake", fx=["flash", "impact"])
L("Jun", "Second edition! Louder!", "delighted", v="st_jun", cam="close")
B(0.45, "st_tao_palm", ["jade_chime", "impact_big"], cam="shake", fx=["impact"])
B(0.4, "st_tao_hit", ["body_fall", "wood_crash"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "Tao Ming took the last two at the side door. Jade Rain Palm, third stage. He didn't lose in four moves this time. He didn't lose at all.", "cold",
  v="st_tao", cam="close")
B(0.9, "st_lan_last", ["sword_sheathe", "rain"], cam="push", act="breathe")
L("Lan", "Count heads.", "gruff", v="st_lan", cam="close")
L("Jun", "Five! Six with the duck.", "panting", v="st_jun", cam="close")
L("Narrator", "The Eel was gone. So were the two divers Tao had dropped at the door. Nobody had seen them leave. Tao had been standing in the doorway the whole time.", "cold",
  v="st_tao", cam="push")

# ───────────────────────── S10 THE HANDWRITING (MIDPOINT TWIST) ─────────────────────────
scene("s10", "The handwriting", "night_roof", "mystery")
B(1.6, "roof7", ["wind", "lanterns"], cam="pull", fx=["mist"])
L("Narrator", "We opened the letter on the inn roof. Xue Ning, Yin Yu, and me. Three people with nothing above their heads, and one envelope.", "quiet",
  v="roof_three", cam="wide")
L("XueNing", "Your hands are shaking, Keeper.", "calm", v="roof_xn", cam="close")
L("Ren", "It's cold.", "flat", v="roof_ren", cam="close")
B(1.2, "ins_letter7", ["paper_rustle"], cam="push", fx=["slowmo"])
L("Narrator", "It wasn't cold. I knew the handwriting from the first stroke. I'd been writing it for forty years.", "heavy", v="ins_letter7",
  cam="push")
L("Narrator", "It was mine.", "heavy", v="roof_ren", cam="close")
L("YinYu", "I told you that you wouldn't like it.", "quiet", v="roof_yinyu", cam="close")
L("Ren", "When did I write this? I don't remember writing this.", "tense", v="roof_ren", cam="close")
L("YinYu", "You wouldn't. You wrote it on the last night of your first life, on the Abyss Bridge, with your own blood for ink. Then you gave it to me and asked me to wait.", "quiet",
  v="roof_yinyu", cam="close")
L("YinYu", "I'm a courier, Keeper. I carry the letters people write when they know they won't get to say it themselves. I've been waiting forty years for this one to have someone to read it.", "quiet",
  v="roof_yinyu", cam="push")
L("XueNing", "Forty years. You don't look forty.", "calm", v="roof_xn", cam="close")
L("YinYu", "Couriers don't age while they're holding mail. It's the only perk of the job.", "amused", v="roof_yinyu", cam="close", act="smile")
L("Narrator", "Not this body's hand. The old one. The one that died on the Abyss Bridge with a burnt-out lamp and nobody left to bury him.", "cold",
  v="roof_ren", cam="push")
L("Narrator", "Xue Ning read it aloud, because I couldn't.", "quiet", v="roof_xn", cam="close")
L("XueNing", "To the sword with no lamp. When he looks above your head and sees nothing, tell him the truth he won't ask for.", "calm",
  v="ins_letter7", cam="close")
L("XueNing", "His new lamp was lit with borrowed oil. Sixty-one years of it. The girl's.", "calm", v="roof_xn", cam="close")
L("XueNing", "He is not her debtor. He is her debt. Every day he lives, she is paying for it.", "calm", v="roof_xn", cam="close")
B(1.4, "roof_ren", ["heartbeat", "glass_ring"], cam="push", fx=["glitch"])
L("System", "Correct! Account holder: Bai Ren. Funding source: Ah-Mei, sixty-one years. On the day of Ascension, the remainder transfers in full!", "cheerful",
  ["chime", "glitch"], v="roof_ren", fx=["glitch"],
  win={"kind": "redink", "title": "ACCOUNT", "rows": ["HOLDER: BAI REN", "FUNDED BY: AH-MEI", "Transfer on Ascension"]})
L("Narrator", "Six days, the System had said. I'd thought it was counting down to her death.", "cold", v="roof_ren", cam="close")
L("Narrator", "It was counting down to my life.", "heavy", v="roof_ren", cam="push")
L("XueNing", "There's a second page.", "calm", v="roof_xn", cam="close")
L("XueNing", "The ledger closes at the final bell of the finals. If the holder is standing when it rings, the transfer completes. If he isn't, it fails.", "calm",
  v="ins_letter7", cam="close")
L("YinYu", "So Jin Hao wasn't lying. Lose, and she lives.", "quiet", v="roof_yinyu", cam="close")
L("Ren", "He said he'd move the debt to someone else.", "flat", v="roof_ren", cam="close")
L("XueNing", "He would. And then he'd own two lamps instead of one. That's not a loss, Keeper. That's a merger.", "calm", v="roof_xn", cam="close")
L("Narrator", "The last line was written smaller, the way I write when I'm ashamed. Don't trust the hands that are always clean.", "cold",
  v="ins_letter7", cam="push")
B(1.0, "roof_tao_below", ["wind"], cam="tiltup", fx=["mist"])
L("Narrator", "Below us, in the courtyard, Tao Ming was washing his gloves in the well. Very carefully. Both pairs.", "cold", v="roof_tao_below",
  cam="push")

# ───────────────────────── S11 THE NIGHT BEFORE ─────────────────────────
scene("s11", "The night before", "night_calm", "family")
B(1.4, "inn_room_night", ["crickets", "wind"], cam="pull", fx=["lanterns"])
L("Narrator", "I didn't sleep. Ah-Mei did, with the crooked lantern on her pillow so I could find it.", "quiet", v="room_ahmei_sleep", cam="close")
L("Jun", "You've got the face again. The one Master says ends with somebody else's grave.", "quiet", v="night_jun", cam="close")
L("Ren", "Jun. If something happens tomorrow, the north stairs behind the arena go down to the river. Remember them.", "flat",
  v="night_two", cam="two")
L("Jun", "Why would I need the north stairs?", "confused", v="night_jun", cam="close")
L("Narrator", "Because in my first life, you held them alone at nineteen, and you didn't come back up.", "heavy", v="night_ren", cam="push")
L("Ren", "Just remember them.", "flat", v="night_ren", cam="close")
L("Jun", "Fine. North stairs. River. Duck. I'll write it on my sleeve.", "warm", v="night_jun", cam="close")
L("Narrator", "He actually did. In ink. Master made him scrub it off in the morning, and he refused, and that was the last ordinary argument our sect had for a long time.", "quiet",
  v="night_jun", cam="push")

# ───────────────────────── S11B THE MASTER'S ARM ─────────────────────────
scene("s11b", "The master's arm", "night_calm", "family")
B(1.4, "yard_night", ["crickets", "wind"], cam="pull", fx=["mist"])
L("Narrator", "Master was in the yard, practising with her left hand in the dark. She'd been doing it every night for eleven years. I'd never once seen her start.", "quiet",
  v="yard_lan_night", cam="close")
L("Lan", "Can't sleep either, brat?", "gruff", v="yard_lan_night", cam="close")
L("Ren", "Master. How did you lose the arm?", "quiet", v="yard_two_night", cam="two")
L("Lan", "I didn't lose it. I know exactly where it is. It's on the end of my shoulder, being useless.", "dry", v="yard_lan_night", cam="close")
L("Lan", "Golden Ledger House. Eleven years ago, Moonwell borrowed against its own future to buy medicine for a plague in the lower town. The House sent a man in a coin mask to collect.", "quiet",
  v="yard_lan_night", cam="push")
L("Lan", "I fought him on the Moonwell steps for a night and a day. He couldn't take the sect. So he took the arm instead. Called it interest.", "quiet",
  v="yard_lan_night", cam="close")
L("Narrator", "In my first life, she'd told me she fell off a roof. I'd believed her for twenty years.", "heavy", v="yard_ren_night", cam="close")
L("Ren", "The same man fights me tomorrow.", "flat", v="yard_two_night", cam="two")
L("Lan", "I know. I've known since the bracket went up. Listen to me. He can't be hurt by qi. His chains run on other people's years.", "gruff",
  v="yard_lan_night", cam="close")
L("Lan", "But fire that small, folded that tight, doesn't burn qi. It burns things. Chains are things.", "gruff", v="yard_lan_night", cam="close")
L("Ren", "You knew. When you taught me the Folded Flame. You knew who it was for.", "quiet", v="yard_ren_night", cam="close")
L("Lan", "I'm your master, brat. Knowing who things are for is the whole job.", "warm", v="yard_lan_night", cam="close", act="smile")
L("Narrator", "She ruffled my hair with her bad hand. It took her three tries to lift it that high. She didn't let me see that it hurt.", "quiet",
  v="yard_two_night", cam="push")
L("Lan", "And Ren. Watch the clean hands. In this sect, only one person has ever kept his gloves that clean.", "quiet", v="yard_lan_night", cam="close")
B(1.2, "yard_lan_night", ["wind"], cam="pull", fx=["mist"])
