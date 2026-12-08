# THE LAMP KEEPER RETURNS — Episode 7 — part 3
# (stroke nine hundred → the lantern arena: Ren vs the Collector (FINALE FIGHT) → the early collection (TWIST) → the north stairs (CLIFFHANGER) → end card)

# ───────────────────────── S12 STROKE NINE HUNDRED ─────────────────────────
scene("s12", "Stroke nine hundred", "arena_wind", "journey")
B(1.6, "ar_night", ["crowd", "fire_crackle", "gong"], cam="pull", fx=["embers"], overlay={"text": "FINAL DAY", "style": "day"})
L("Narrator", "The finals were held at night, under four thousand paper lanterns. The House paid for every one. It wanted the whole city to see the books close.", "cold",
  v="ar_night", cam="tiltup", fx=["embers"])
L("XueNing", "I've done the arithmetic, Keeper. Win, and she pays. Lose, and Jin Hao buys her twice.", "calm", ["bead_click"], v="pre_xn", cam="close")
L("Ren", "There's a third column. There always is. You told me so.", "flat", v="pre_ren", cam="close")
L("XueNing", "The chain. When the Collector binds you, he'll show you the account. It's real. It can be cut.", "calm", v="pre_two", cam="two")
L("XueNing", "One stroke can cut it. A stroke that was never owed to anyone.", "calm", v="pre_xn", cam="close")
L("Ren", "Your nine hundredth.", "quiet", v="pre_ren", cam="close")
L("XueNing", "If I give it to the House, I'm free. If I give it to you, I start again at one. Eleven more years, maybe twelve.", "calm", v="pre_xn",
  cam="close", act="smile")
L("Ren", "Why would you do that?", "quiet", v="pre_two", cam="two")
L("XueNing", "Because it's the only stroke I'll ever get to choose. And I've never once been asked what I wanted to buy.", "quiet", v="pre_xn",
  cam="push")
L("Narrator", "She bowed, the House's way, hands flat, and went to stand with the House's people. Nobody watching would have known she'd just put her whole life on my side of the table.", "quiet",
  v="pre_xn_go", cam="pull")
L("AhMei", "Brother Ren! I'll hold the lantern up the whole time. Even if my arms get tired. Even if you're winning.", "bright", v="pre_ahmei",
  cam="close")
L("Ren", "Especially if I'm winning.", "soft", v="pre_ren_ahmei", cam="two", act="smile")
L("AhMei", "Why especially?", "bright", v="pre_ren_ahmei", cam="two")
L("Ren", "Because that's when I forget to look up.", "soft", v="pre_ren_ahmei", cam="two")
L("Narrator", "She looked tired. Paler than yesterday. The System had stopped sending reminders that morning, and somehow that was worse.", "quiet",
  v="pre_ahmei", cam="push")
L("Jun", "Ren. I've got the sleeve. North stairs. River. Duck. I didn't forget.", "warm", v="pre_jun", cam="close")
L("Ren", "Good. Now forget it until I tell you.", "flat", v="pre_jun", cam="close")
L("Lan", "Brat. Whatever you're planning, plan it with your chin up.", "gruff", v="pre_lan", cam="close")
L("Narrator", "I looked for Ah-Mei in the stands. She was holding the crooked lantern over her head with both arms, so I could find her. Tao Ming was sitting right behind her.", "quiet",
  v="pre_ahmei_tao", cam="push")
L("Announcer", "The final of the Nine Peaks! Moonwell, Bai Ren, against the champion of Golden Ledger House... the Collector!", "official",
  ["gong", "crowd_roar"], v="ar_elder", cam="close")

# ───────────────────────── S13 THE LANTERN ARENA (FINALE FIGHT) ─────────────────────────
scene("s13", "The lantern arena", "arena_wind", "boss")
B(2.0, "f7_wide", ["wind", "crowd_hush", "fire_crackle"], cam="pull", fx=["embers", "lanterns"])
L("Collector", "Bai Ren. Sixty-one years outstanding. I am not here to win. I am here to collect.", "deep", ["coins"], v="f7_coll", cam="close")
L("Ren", "Then you'll want a receipt.", "flat", v="f7_ren", cam="close")
L("Announcer", "Begin!", "shout", ["gong"], v="ar_elder", cam="close")
B(0.8, "f7_face", ["wind", "coins"], cam="push", fx=["embers"])
# — exchange one: the chains
B(0.5, "f7_chain1", ["chain_whip", "whoosh"], cam="shake", fx=["speedlines", "smear"])
B(0.45, "f7_ren_wick", ["cloth_snap"], fx=["afterimage"])
B(0.4, "f7_chain2", ["chain_whip", "stone_crack"], cam="shake", fx=["impact", "debris"])
B(0.45, "f7_ren_dash", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.4, "f7_clash1", ["sword_clash", "coins"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "Twelve chains, each strung with the House's coins. Every coin was a debt somebody had died still owing. They sang when they moved.", "cold",
  v="f7_chain_slow", fx=["slowmo", "embers"])
B(0.4, "f7_chain3", ["chain_whip", "whoosh_thin"], fx=["smear", "speedlines"])
B(0.4, "f7_clash2", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f7_clash3", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.5, "f7_ren_hit1", ["impact_big", "body_fall"], cam="shake", fx=["impact", "debris"])
L("Collector", "Interest.", "deep", ["coins"], v="f7_coll", cam="close")
L("Jun", "Ren! Get up! The chains are cheating!", "panic", v="f7_jun", cam="close")
B(0.6, "f7_ren_rise", ["foot_slide", "wind"], cam="tiltup", act="breathe")
L("Narrator", "I went for the wick of his art. The point where the qi turns. I found it, and pinched it, and nothing happened.", "cold",
  v="f7_ren_snuff", fx=["slowmo", "glow"])
B(0.6, "f7_snuff_miss", ["snuff", "coins"], cam="push", fx=["glow"])
L("Narrator", "It wasn't his qi. The chains were paid for by four hundred other people's years. You can't snuff a flame that's burning on someone else's oil.", "cold",
  v="f7_snuff_miss", fx=["glow"])
L("Narrator", "I knew that better than anyone, now.", "heavy", v="f7_ren", cam="close")
# — exchange two: the coin storm
B(0.5, "f7_coll_spin", ["chain_whip", "whoosh"], cam="shake", fx=["speedlines", "smear"])
L("Collector", "Ledger Art. Compound Interest.", "deep", ["coins", "low_drone"], v="f7_coinstorm", fx=["coins", "speedlines"])
B(0.9, "f7_coinstorm", ["coin_rain", "whoosh", "impact_med"], cam="shake", fx=["coins", "speedlines"])
B(0.45, "f7_ren_guard", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f7_ren_cut", ["cut", "crowd_gasp"], cam="shake", fx=["impact", "blood_drop"])
L("System", "Warning! Your balance is being collected! Current health: overdrawn! Please consider paying in full!", "cheerful", ["glitch"],
  v="f7_ren_cut", fx=["glitch"],
  win={"kind": "glitch", "title": "WARNING", "rows": ["HEALTH: OVERDRAWN", "Collection: 31%", "Please pay in full"]})
B(0.6, "f7_lanterns_fall", ["fire_crackle", "wood_crash"], cam="tiltup", fx=["embers", "lanterns"])
L("Narrator", "The coins cut the lantern ropes. Four thousand paper lanterns started coming down, one at a time, burning.", "cold",
  v="f7_lanterns_fall", fx=["embers", "lanterns"])
B(0.45, "f7_ren_dash2", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.4, "f7_clash4", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f7_clash5", ["sword_clash", "coins"], cam="shake", fx=["impact", "sparks"])
B(0.45, "f7_coll_hit1", ["impact_big", "coins"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "One cut landed. A coin on his mask split down the middle. Under it, there was skin. Old skin. Older than his voice.", "cold",
  v="f7_mask_crack", cam="close", fx=["slowmo"])
L("Collector", "Good. Your old life hit like that too. I remember the bridge.", "deep", v="f7_coll", cam="close")
B(1.0, "f7_ren_shock", ["heartbeat", "glass_ring"], cam="push", act="shock")
L("Narrator", "He remembered the bridge. Nobody alive remembered the bridge.", "cold", v="f7_ren_shock", cam="close")
# — exchange three: the binding
B(0.5, "f7_chain4", ["chain_whip", "whoosh"], cam="shake", fx=["speedlines", "smear"])
B(0.5, "f7_bind", ["chain_rattle", "impact_med"], cam="shake", fx=["impact"])
L("Narrator", "Three chains around my arms. One around my throat. And then he showed me the account.", "cold", v="f7_bind", cam="close")
B(1.2, "f7_ledger_glow", ["lamp_chime", "low_drone"], cam="push", fx=["glow"], lamp={"who": "AH-MEI", "oil": "61y → BAI REN"})
L("System", "Displaying account! Holder, Bai Ren. Funding, Ah-Mei. Transfer at the final bell. Time remaining: three minutes!", "cheerful", ["chime"],
  v="f7_ledger_glow", win={"kind": "redink", "title": "ACCOUNT", "rows": ["HOLDER: BAI REN", "FUNDED BY: AH-MEI", "Final bell: 3:00"]})
L("Narrator", "A thin red thread ran from my chest, up through the burning lanterns, into the stands. To a girl holding a crooked lantern over her head.", "heavy",
  v="f7_thread", cam="tiltup", fx=["glow", "embers"])
L("Collector", "There it is. You can still lose, Keeper. Kneel, and she keeps her years. The House keeps you.", "deep", v="f7_coll", cam="close")
L("Narrator", "It was the same offer, in a worse voice. Jin Hao never made you an offer only once.", "cold", v="f7_jh_box", cam="close")
L("JinHao", "Take your time, Keeper. The bell is very patient. I pay it to be.", "smooth", ["coins"], v="f7_jh_box", cam="close", act="smile")
# — exchange four: the Folded Flame
L("Lan", "Chin up!", "shout", v="f7_lan", cam="close")
L("Narrator", "No echo, this time. Only Master. I'd have to be enough on my own.", "quiet", v="f7_ren_bound", cam="close")
B(1.0, "f7_ren_fold", ["flame_whoof", "heartbeat"], cam="push", fx=["glow"])
L("Narrator", "Folded Flame. Don't make the fire bigger. Make it smaller. Fold it until it's the size of a seed, and then fold it again.", "cold",
  v="f7_ren_fold", fx=["glow", "slowmo"])
L("System", "Folded Flame, stage one! Output: still small! Temperature: please step back!", "cheerful", ["chime"], v="f7_ren_fold",
  win={"kind": "status", "title": "SKILL", "rows": ["Folded Flame · stage 1", "Output: small", "Temperature: step back"]})
B(0.5, "f7_chain_melt", ["steam_hiss", "metal_snap"], cam="shake", fx=["flash", "sparks"])
B(0.45, "f7_ren_free", ["chain_rattle", "whoosh"], cam="shake", fx=["afterimage", "embers"])
B(0.4, "f7_fold_hit1", ["impact_big", "flame_whoof"], cam="shake", fx=["impact", "flash"])
B(0.4, "f7_clash6", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f7_fold_hit2", ["impact_big", "coins"], cam="shake", fx=["impact", "debris"])
B(0.5, "f7_coll_skid", ["foot_slide", "stone_crack"], cam="shake", fx=["debris"])
L("Narrator", "Three chains melted. The coins on them ran like candle wax. Somewhere, I hoped, three debts had just been forgiven by accident.", "dry",
  v="f7_coll_skid", cam="push")
L("Collector", "You burn well, Keeper. Whose oil is that?", "deep", v="f7_coll", cam="close")
L("Narrator", "He knew. He wanted me to say it.", "cold", v="f7_ren", cam="close")
# — exchange five: the air
B(0.5, "f7_coll_leap", ["whoosh", "chain_whip"], cam="tiltup", fx=["speedlines"])
B(0.5, "f7_ren_jump", ["whoosh"], cam="tiltup", fx=["speedlines", "afterimage"])
B(0.6, "f7_air_clash", ["sword_clash", "impact_big"], cam="shake", fx=["impact", "sparks", "flash"])
L("Narrator", "We met in the middle of the falling lanterns, forty feet above the stone.", "cold", v="f7_air_clash", fx=["slowmo", "embers"])
B(0.4, "f7_air_clash2", ["sword_clash", "coins"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f7_air_clash3", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.7, "f7_ren_fall", ["whoosh", "impact_big"], cam="shake", fx=["impact", "debris"])
L("System", "Time remaining: one minute! The holder is standing! The transfer is on schedule! Thank you for your business!", "cheerful",
  ["chime", "glitch"], v="f7_ren_fall", win={"kind": "redink", "title": "ACCOUNT", "rows": ["Final bell: 1:00", "Holder: STANDING", "Transfer: on schedule"]})
L("Narrator", "I could lie down. That was all it would take. Lie down on the stone, and let the House own her instead of me.", "heavy",
  v="f7_ren_kneel", cam="push")
L("Narrator", "Or stand, and drink her life.", "heavy", v="f7_ren_kneel", cam="close")
B(1.2, "f7_ahmei_stand", ["crowd_hush", "heartbeat"], cam="push", fx=["lanterns"])
L("Narrator", "In the stands, Ah-Mei was still holding up the crooked lantern. Both arms. Shaking. So I could find her.", "quiet",
  v="f7_ahmei_stand", cam="close")
L("Narrator", "So I stood up. And I gave the Collector the only thing he couldn't account for.", "cold", v="f7_ren_stand", cam="tiltup")
# — exchange six: stroke nine hundred
B(0.6, "f7_ren_charge", ["whoosh", "flame_whoof"], cam="shake", fx=["speedlines", "glow", "afterimage"])
B(0.5, "f7_bind2", ["chain_whip", "chain_rattle"], cam="shake", fx=["impact"])
L("Collector", "Your account is closed.", "deep", ["bell_far"], v="f7_coll", cam="close")
L("Narrator", "He pulled the last chain tight. And somebody else stepped into the space between us. Somebody the System couldn't see.", "cold",
  v="f7_xn_enter", fx=["slowmo"])
B(0.8, "f7_xn_enter", ["cloth_snap", "crowd_gasp"], cam="push", fx=["slowmo", "afterimage"])
L("XueNing", "Nine hundred.", "calm", ["bead_click"], v="f7_xn_draw", cam="close", act="click")
B(1.4, "f7_stroke900", ["sword_draw", "glass_ring", "impact_big"], cam="shake", fx=["flash", "impact", "slowmo"])
B(0.8, "f7_thread_cut", ["metal_snap", "glass_ring"], cam="push", fx=["sparks", "glow"])
L("Narrator", "It wasn't fast. It was perfectly balanced. It cut exactly one thing, and left nothing over. The red thread parted like a hair.", "cold",
  v="f7_thread_cut", fx=["slowmo", "glow"])
B(0.5, "f7_ren_final", ["whoosh", "flame_whoof"], cam="shake", fx=["speedlines", "glow", "afterimage"])
B(0.6, "f7_final_hit", ["impact_big", "stone_crack", "coins"], cam="shake", fx=["impact", "flash", "debris"])
B(1.2, "f7_coll_down", ["body_fall", "coin_rain", "crowd_roar"], cam="pull", fx=["coins", "embers"])
L("Narrator", "Folded Flame, through the gap the cut had left. The Collector's mask came apart in nine hundred coins.", "cold", v="f7_coll_down",
  fx=["coins", "embers"])
B(1.6, "f7_bell", ["bell", "crowd_roar"], cam="pull", fx=["lanterns", "embers"])
L("Announcer", "The bell! The holder of the ninth seat... Moonwell, Bai Ren, is champion of the Nine Peaks!", "official", ["crowd_roar", "gong"],
  v="ar_elder", cam="close")
L("System", "Main quest complete! Nine Peaks: Finals. Account severed! Transfer failed! Reward... calculating... calculating...", "cheerful",
  ["chime", "glitch"], v="f7_ren_win", fx=["glitch"],
  win={"kind": "reward", "title": "MAIN QUEST COMPLETE", "rows": ["NINE PEAKS: FINALS", "Account severed", "Reward: calculating..."]})
L("Collector", "You fought well, Keeper. As well as you did on the bridge. I'm sorry I was the one sent to collect.", "deep", v="f7_coll_face",
  cam="close", act="bow")
L("Narrator", "He had no face under the mask. Just coins, all the way down. And on every one of them, a little crescent.", "cold", v="f7_coll_face",
  cam="push")
L("XueNing", "One.", "quiet", ["bead_click"], v="f7_xn_one", cam="close", act="smile")
L("Narrator", "She'd already started counting again.", "quiet", v="f7_xn_one", cam="push")

# ───────────────────────── S14 THE EARLY COLLECTION (TWIST) ─────────────────────────
scene("s14", "Early collection", "arena_wind", "villain")
B(1.2, "f7_jh_box", ["coins", "crowd_far"], cam="close", act="smile")
L("JinHao", "Bravo. Truly. A severed account. Do you know what the ledger does with a severed account, Keeper?", "smooth", v="f7_jh_box", cam="close")
L("JinHao", "It doesn't cancel it. It calls it in. All at once. Today.", "smooth", ["coins"], v="f7_jh_box", cam="push", act="smile")
L("System", "Correction! Account severed. Outstanding balance called in full. Collecting now. Thank you for your patience!", "cheerful",
  ["glitch", "bell"], v="f7_ren_win", fx=["glitch"],
  win={"kind": "glitch", "title": "CORRECTION", "rows": ["ACCOUNT SEVERED", "Balance: called in full", "Collecting now"]})
B(1.4, "f7_lantern_drop", ["paper_rustle", "heartbeat"], cam="push", fx=["slowmo"])
L("Narrator", "In the stands, the crooked lantern fell.", "heavy", v="f7_lantern_drop", cam="close")
B(1.6, "f7_ahmei_fall", ["crowd_gasp", "heartbeat"], cam="push", fx=["slowmo"])
L("Narrator", "I was across the arena, and up the stands, and I still wasn't fast enough. Tao Ming already had her.", "cold", v="f7_tao_carry",
  cam="close")
L("Tao", "She's breathing. The physician's tent, behind the north gate. I'll take her, Ren. Keep your chin up.", "soft", v="f7_tao_carry",
  cam="close")
L("Narrator", "Master's words, in his mouth. He'd never said them before.", "cold", v="f7_tao_carry", cam="push")
B(1.4, "ins_tao_glove", ["coins"], cam="push", fx=["slowmo"])
L("Narrator", "As he turned, his glove opened around her wrist for a moment. There was a coin in it. A small coin with a crescent stamped on its face.", "cold",
  v="ins_tao_glove", cam="close", fx=["slowmo"])
B(1.0, "f7_tao_go", ["crowd_far", "wind"], cam="pull")
L("Lan", "Tao Ming! The physician's tent is south!", "shout", v="f7_lan", cam="close")
L("Narrator", "He didn't turn around.", "cold", v="f7_tao_go", cam="pull")
L("Ren", "Jin Hao!", "shout", v="f7_ren_win", cam="close")
L("JinHao", "Don't look at me, Keeper. I didn't take her. I only lend the money. I never touch the goods.", "smooth", v="f7_jh_box", cam="close")
L("JinHao", "Congratulations on the cup, by the way. It's solid gold. You'll find the House holds the note on that, too.", "smooth", ["coins"],
  v="f7_jh_box", cam="push", act="smile")
L("Narrator", "He was telling the truth. That was the worst part about Jin Hao. He almost always was.", "cold", v="f7_jh_box", cam="close")
L("YinYu", "Keeper. The letter had a third page. It says the House doesn't collect years. It collects people.", "quiet", v="f7_yinyu", cam="close")

# ───────────────────────── S15 THE NORTH STAIRS (CLIFFHANGER) ─────────────────────────
scene("s15", "The north stairs", "night_rain", "lament")
B(1.8, "north_stairs", ["rain", "wind"], cam="tiltup", fx=["mist"])
L("Narrator", "The north stairs go down to the river. In my first life, they were the last thing my little brother ever held.", "heavy",
  v="north_stairs", cam="push", fx=["mist"])
B(1.4, "ns_tao_pass", ["foot_slide", "rain"], cam="close", fx=["mist"])
L("Narrator", "Tao Ming went down them with Ah-Mei in his arms, and at the bottom there was a boat with a crescent lantern, and it was waiting.", "cold",
  v="ns_boat", cam="pull", fx=["mist"])
B(1.6, "ns_jun_top", ["rain", "heartbeat"], cam="tiltup", fx=["mist"])
L("Jun", "North stairs. River. Duck.", "quiet", v="ns_jun_sleeve", cam="close")
L("Narrator", "He'd remembered. Of course he had. He'd written it on his sleeve.", "heavy", v="ns_jun_sleeve", cam="push")
L("Eel", "Well, look at that. The talisman boy. All alone.", "grin", v="ns_eel", cam="close")
B(0.8, "ns_divers", ["water_splash_big", "chain_rattle"], cam="shake", fx=["splash"])
L("Narrator", "Twenty divers came up out of the river and onto the stairs. And my brother, at sixteen, three years early, stepped in front of them.", "heavy",
  v="ns_jun_stand", cam="tiltup", fx=["mist"])
L("Jun", "This is Moonwell's staircase. You can take the long way round.", "brave", ["paper_rustle"], v="ns_jun_stand", cam="close")
L("Eel", "Brave. Your big brother teach you that?", "grin", v="ns_eel", cam="close")
L("Jun", "No. He taught me where the stairs were. I worked out the brave part on my own.", "brave", v="ns_jun_stand", cam="close")
B(0.8, "ns_jun_talisman", ["paper_rustle", "wind"], cam="push", fx=["glow"])
L("Narrator", "He had three talismans left, a borrowed sword, and a sleeve covered in ink. In my first life, at nineteen, he'd had more than that, and it hadn't been enough.", "heavy",
  v="ns_jun_talisman", cam="close")
L("System", "Notice! Lu Jun has entered an event with a recorded outcome. Previous result: did not return. Would you like to watch?", "cheerful",
  ["glitch", "bell"], v="ns_ren_run", fx=["glitch"],
  win={"kind": "glitch", "title": "NOTICE", "rows": ["LU JUN · NORTH STAIRS", "Previous result: did not return", "Watch? [YES] [YES]"]})
B(1.4, "ns_ren_run", ["heartbeat", "whoosh"], cam="shake", fx=["speedlines"])
L("Narrator", "I was four hundred steps away. I started running.", "heavy", v="ns_ren_run", cam="push")
B(1.2, "black", ["silence"])

# ───────────────────────── S16 END CARD ─────────────────────────
scene("s16", "End card", "none", "endcard")
L("Narrator", "One cup won. One chain cut. One girl taken, and one brother on the stairs.", "cold", v="endcard", cam="title")
L("Narrator", "Next time, The North Stairs. Subscribe, and mind the flame.", "warm", v="endcard")
B(9.0, "endcard")
