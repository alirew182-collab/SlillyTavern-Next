# THE LAMP KEEPER RETURNS — Episode 6 — part 3
# (day two: Jun's duck, Tao's thrown bout → the seat match: Ren vs Xue Ning (FINALE FIGHT) → the price → no lamp (CLIFFHANGER) → end card)

# ───────────────────────── S13 DAY TWO ─────────────────────────
scene("s13", "Day two", "arena_wind", "journey")
B(1.6, "ar_wide", ["crowd", "gong"], cam="pull", fx=["dust"], overlay={"text": "FIVE DAYS", "style": "day"})
L("Narrator", "Five days. I didn't tell anyone about the page. I told Master I'd slept. She told me I was a terrible liar, and handed me a bun.", "quiet",
  v="ar_lan_ren", cam="two")
L("Announcer", "Ring three! Moonwell, Lu Jun, against Iron Crane, Shi Bao!", "official", v="ar_elder", cam="close")
L("Jun", "Behold! The Nine Heavens Thunder Talisman, second edition!", "proud", ["paper_rustle"], v="j_jun", cam="close", act="talk")
B(0.6, "j_duck", ["pop", "duck_quack"], cam="shake", fx=["flash"])
L("Narrator", "It was a duck. It was a very large duck. Shi Bao had never seen a duck that large. Nobody had.", "dry", v="j_duck", fx=["flash"])
B(0.8, "j_shibao_fall", ["body_fall", "crowd_roar"], cam="shake", fx=["dust"])
L("Announcer", "Shi Bao has... left the ring. Pursued by a duck. Moonwell advances.", "official", ["crowd_laugh"], v="ar_elder")
L("Jun", "Did you see? Did everyone see? Somebody write it down!", "delighted", v="j_jun", cam="close")
L("Announcer", "Ring five! Moonwell, Tao Ming, against Golden Ledger, Zhao Pin!", "official", v="ar_elder", cam="close")
L("Narrator", "Tao Ming was the best of us on paper. First disciple. Jade Rain Palm, third stage.", "cold", v="t_tao", cam="close")
B(0.6, "t_exchange", ["whoosh", "impact_small"], fx=["smear"])
B(0.6, "t_tao_fall", ["body_fall", "crowd_gasp"], cam="shake", fx=["dust"])
L("Narrator", "He lost in four moves. He'd beaten men twice Zhao Pin's size in two.", "cold", v="t_tao_fall", cam="push")
L("Narrator", "As Zhao Pin helped him up, Tao's gloved hand closed around his for a moment longer than a handshake. When it opened, it was empty.", "cold",
  v="t_handshake", cam="close", fx=["slowmo"])
L("Tao", "He was faster than me, Master. I'm sorry.", "soft", v="t_tao", cam="close")
L("Lan", "You're not sorry, you're soaked. Go and change your gloves.", "gruff", v="t_lan_tao", cam="two")
L("Narrator", "Master didn't see it. Or she did, and she decided not to. With Master, that was always the question.", "quiet", v="t_lan_tao")
L("Narrator", "I won my next bout against a Thunder Gate disciple who announced every technique before he used it. I thanked him for the warning.", "dry",
  v="ar_ren", cam="close")
B(0.5, "sk_dodge", ["cloth_snap"], cam="shake", fx=["afterimage"])
B(0.6, "sk_sheath_tap", ["wood_knock", "impact_small"], cam="shake", fx=["impact"])
L("Narrator", "The one after that was a Lotus Pavilion swordsman who'd been told to break my wrist. I could see the order in his shoulders. He left the ring holding his own.", "cold",
  v="ar_ren", cam="push")
L("System", "Notice! Your opponent was paid forty taels to injure you. Market rate for your wrist: rising!", "cheerful", ["chime"], v="ar_ren",
  win={"kind": "info", "title": "NOTICE", "rows": ["BOUNTY ON YOUR WRIST", "Forty taels", "Market rate: rising"]})
L("Narrator", "Somebody was buying my bracket. Then the board went up, and I saw what they'd bought.", "cold", v="ar_board", cam="tiltup", fx=["banners"])
L("Announcer", "The ninth seat. Moonwell, Bai Ren, against Golden Ledger House, Xue Ning!", "official", ["gong", "crowd_roar"], v="ar_elder",
  cam="close")
L("JinHao", "Ah. Now the numbers get interesting.", "smooth", ["coins"], v="jh_box", cam="close", act="smile")

# ───────────────────────── S14 THE NINTH SEAT (FINALE FIGHT) ─────────────────────────
scene("s14", "The ninth seat", "arena_wind", "boss")
B(2.0, "f3_wide", ["wind", "crowd_hush"], cam="pull", fx=["dust", "petals"])
L("XueNing", "Three strikes, Keeper. That's my quote. I've never had to revise one.", "calm", ["bead_click"], v="f3_xn", cam="close",
  act="click")
L("Ren", "Then don't start now.", "flat", v="f3_ren", cam="close")
L("Announcer", "Begin!", "shout", ["gong"], v="ar_elder", cam="close")
B(0.8, "f3_face", ["wind"], cam="push", fx=["dust"])
B(0.5, "f3_xn_dash", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.45, "f3_clash1", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.5, "f3_ren_wick", ["cloth_snap"], fx=["afterimage"])
L("Narrator", "Wick Step. I moved into the gap in her breath. There wasn't one.", "cold", v="f3_ren_wick", fx=["slowmo", "afterimage"])
B(0.4, "f3_xn_cut1", ["whoosh_thin", "cloth_tear"], fx=["smear", "speedlines"])
B(0.8, "f3_sleeve", ["cloth_tear"], cam="close", fx=["slowmo"])
L("XueNing", "One.", "calm", ["bead_click"], v="f3_xn_click", cam="close", act="click")
L("Narrator", "My sleeve, from shoulder to cuff. She could have taken the arm. She took the sleeve, because the quote said three.", "cold",
  v="f3_sleeve")
L("Jun", "Ren! She's cutting you like a tailor!", "panic", v="f3_jun", cam="close")
B(0.5, "f3_ren_dash", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.4, "f3_clash2", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f3_clash3", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f3_clash4", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "I went for her technique's wick. Every art has one. The point where the qi turns and can be pinched out.", "cold",
  v="f3_ren_snuff", fx=["slowmo", "glow"])
B(0.6, "f3_snuff_miss", ["snuff", "glass_ring"], cam="push", fx=["glow"])
L("Narrator", "Hers didn't turn. Every cut ended exactly where it began. Balanced. Like an account closed at zero.", "cold",
  v="f3_snuff_miss", fx=["glow"])
L("XueNing", "Ledger Sword. Every stroke pays for itself. There's nothing left over for you to steal.", "calm", v="f3_xn", cam="close")
B(0.4, "f3_xn_cut2", ["whoosh_thin"], fx=["smear", "speedlines"])
B(0.6, "f3_cheek", ["cut", "crowd_gasp"], cam="close", fx=["slowmo", "blood_drop"])
L("XueNing", "Two.", "calm", ["bead_click"], v="f3_xn_click", cam="close", act="click")
L("Narrator", "A line on my cheek. Exactly as deep as a warning.", "cold", v="f3_ren_cheek", cam="close")
L("Lan", "Chin up, brat!", "shout", v="f3_lan", cam="close")
L("SystemLan", "Chin up, br...", "glitch_soft", ["glitch"], v="f3_ren_cheek", fx=["glitch"])
L("Narrator", "Two voices. The same three words, a heartbeat apart. One from the crowd, one from inside my head.", "quiet",
  v="f3_ren_cheek", cam="push", fx=["glitch"])
L("Narrator", "I didn't have time to wonder why.", "cold", v="f3_ren_cheek")
L("XueNing", "You fight like you've done this before, Keeper. A very long time ago.", "calm", v="f3_xn", cam="close")
L("Ren", "You count like someone who's paid to.", "flat", v="f3_ren", cam="close")
L("XueNing", "Nine hundred strokes. That's my debt to the House. This is stroke eight hundred and ninety-nine.", "calm", v="f3_xn",
  cam="close")
L("Narrator", "She wasn't counting her victories. She was counting down.", "cold", v="f3_ren", cam="push")
B(0.5, "f3_xn_dash2", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.4, "f3_clash5", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f3_clash6", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.5, "f3_ren_jump", ["whoosh", "cloth_snap"], cam="tiltup", fx=["speedlines"])
B(0.5, "f3_xn_jump", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.45, "f3_air_clash", ["sword_clash", "impact_big"], cam="shake", fx=["impact", "sparks", "flash"])
B(0.9, "f3_land", ["land_heavy", "dust_burst"], cam="shake", fx=["dust"])
L("Narrator", "I gave her everything my sixteen-year-old body could carry. Wick Step, the Lampless feint, the low cut I'd learned from a dead man in the north.", "cold",
  v="f3_land", fx=["dust"])
L("Narrator", "She didn't block any of it. She simply wasn't where it landed. Like a sum that had already been done.", "cold", v="f3_xn", cam="close")
L("XueNing", "You're spending everything, Keeper. A good accountant never spends what isn't hers.", "calm", v="f3_xn", cam="close")
L("Ren", "It isn't mine either.", "flat", v="f3_ren", cam="close")
L("XueNing", "Then whose is it?", "calm", v="f3_xn", cam="close")
L("Narrator", "I didn't answer. I didn't know. That was the first time anyone had asked me out loud.", "cold", v="f3_ren", cam="push")
B(0.5, "f3_xn_dash", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.4, "f3_clash2", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.5, "f3_ren_wick", ["cloth_snap"], fx=["afterimage"])
B(0.4, "f3_clash6", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.5, "f3_ren_dash", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.4, "f3_clash3", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
L("Narrator", "Forty exchanges. Fifty. The crowd stopped cheering somewhere around thirty. They'd started counting with her.", "cold",
  v="f3_crowd", cam="pull", fx=["dust"])
L("JinHao", "Look at them, Xue Ning. Even the crowd has learned your arithmetic.", "smooth", v="jh_box", cam="close", act="smile")
L("Announcer", "Moonwell's disciple has not landed a single clean strike. Ledger House leads on every card.", "official", v="ar_elder",
  cam="close")
B(0.5, "f3_xn_dash2", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.4, "f3_clash4", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.8, "f3_ren_slide", ["foot_slide", "crowd_gasp"], cam="shake", fx=["dust"])
L("Narrator", "My arms were going numb. My lamp was fine. The body it lived in was sixteen and very tired.", "cold", v="f3_ren_cheek", cam="close")
L("System", "Notice! Flame at forty percent. Recommended: please stop being hit.", "cheerful", ["chime"], v="f3_ren_cheek",
  win={"kind": "status", "title": "STATUS", "rows": ["Flame: 40%", "Wick: strained", "Recommended: stop being hit"]})
B(0.4, "f3_clash7", ["sword_clash"], cam="shake", fx=["impact", "sparks"])
B(0.4, "f3_clash8", ["sword_clash", "impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.8, "f3_ren_slide", ["foot_slide", "crowd_gasp"], cam="shake", fx=["dust"])
L("Jun", "Ren, you've got one more cut before she's done! Do something clever!", "panic", v="f3_jun", cam="close")
L("Lan", "He is doing something clever, you idiot. He's thinking.", "gruff", v="f3_lan", cam="close")
L("Narrator", "And she couldn't count what I didn't do.", "cold", v="f3_ren_sheathe", cam="close")
B(1.2, "f3_ren_sheathe", ["sword_sheathe", "crowd_gasp"], cam="push", act="sheathe")
L("XueNing", "What are you doing?", "tense", v="f3_xn", cam="close")
L("Ren", "Paying in full.", "flat", v="f3_ren_still", cam="close")
B(1.6, "f3_standoff", ["wind", "heartbeat"], cam="push", fx=["dust", "petals"])
L("Narrator", "No strike to read. No breath to step into. Just a boy standing still in the middle of her sum.", "cold", v="f3_standoff",
  fx=["petals"])
L("XueNing", "Three!", "shout", v="f3_xn_final", cam="push")
B(0.5, "f3_xn_final", ["whoosh_thin", "whoosh"], fx=["speedlines", "smear"])
B(0.8, "f3_kindle", ["flame_whoof", "lamp_chime"], cam="tiltup", fx=["lamps_dim", "glow"])
L("Narrator", "Kindle. Every lantern around the arena dipped at once, like a crowd taking a breath. I borrowed it.", "cold", v="f3_kindle",
  fx=["lamps_dim", "glow"])
B(0.6, "f3_catch", ["impact_big", "flame_whoof"], cam="shake", fx=["impact", "glow"])
B(1.2, "f3_catch_hold", ["flame_roar"], cam="close", fx=["glow", "slowmo"])
L("Narrator", "I caught the third stroke between my palms. Pale amber, blue at the core. Her blade stopped a finger from my eyes.", "cold",
  v="f3_catch_hold", fx=["glow", "slowmo"])
L("Narrator", "Her hand moved to the abacus, to click the bead. That was the wick. The moment she turned the stroke into a number.", "cold",
  v="f3_xn_click", cam="close", fx=["slowmo"])
B(0.5, "f3_snuff_hit", ["snuff", "impact_big"], cam="shake", fx=["impact", "flash"])
B(0.9, "f3_abacus_burst", ["beads_scatter", "glass_ring"], cam="push", fx=["beads", "slowmo"])
L("Narrator", "Snuff. The abacus came apart. Nine hundred beads, raining on the stone.", "cold", v="f3_abacus_burst", fx=["beads"])
B(0.7, "f3_xn_step", ["foot_slide", "crowd_gasp"], cam="push", fx=["dust"])
B(1.0, "f3_ring_line", ["silence"], cam="close", fx=["slowmo"])
L("Announcer", "Xue Ning... is out of the ring. By one inch.", "official", ["gong"], v="ar_elder", cam="close")
L("Announcer", "The ninth seat goes to Moonwell!", "shout", ["crowd_roar", "drums"], v="ar_elder")
B(1.6, "f3_crowd", ["crowd_roar", "drums"], cam="pull", fx=["petals", "banners"])
L("XueNing", "You made me miscount. In eleven years, nobody's made me miscount.", "calm", v="f3_xn_close", cam="close", act="smile")
L("Ren", "Stroke eight hundred and ninety-nine was a good one.", "quiet", v="f3_two", cam="two")
L("XueNing", "Keep it. I'll come back for the nine hundredth.", "calm", v="f3_xn_close", cam="close", act="bow")
L("System", "Main quest complete! Nine Peaks: Qualifiers. Reward: Memory Oil, six months. Thank you for choosing violence responsibly!", "cheerful",
  ["chime"], v="f3_ren", win={"kind": "reward", "title": "MAIN QUEST COMPLETE",
                              "rows": ["NINE PEAKS: QUALIFIERS", "Seat nine · Moonwell", "Reward: Memory Oil +6 months"]})

# ───────────────────────── S15 THE PRICE ─────────────────────────
scene("s15", "The price", "arena_dusk", "tension")
B(1.4, "dusk", ["wind", "crowd_far"], cam="pull", fx=["dust"])
L("JinHao", "Congratulations, Keeper. The Ledger Tower opens in three days for the finalists' banquet.", "smooth", v="dk_jinhao", cam="close")
L("JinHao", "Do bring the little girl. She's already on the guest list. Page one.", "smooth", v="dk_jinhao", act="smile")
L("Ren", "If you touch her, I'll close your account.", "cold", v="dk_ren", cam="close")
L("JinHao", "Oh, Keeper. You still think you're the customer.", "smooth", v="dk_jinhao", cam="push")
L("Narrator", "He walked away humming. Three notes. The same three notes Tao Ming had hummed over the tea.", "cold", v="dk_jinhao_leave",
  cam="pull")
L("Lan", "Let me see that cheek. Hm. She cuts cleaner than my tailor.", "gruff", v="dk_lan_ren", cam="two")
L("Ren", "Master. Chin up, brat. Did you ever say that to anyone else?", "quiet", v="dk_ren", cam="close")
L("Lan", "Only to you. It's yours. Why, did somebody steal it?", "dry", v="dk_lan", cam="close")
L("Ren", "No. I just heard an echo.", "quiet", v="dk_ren", cam="close")
L("Narrator", "She looked at me for a long moment. Then she cuffed the back of my head, gently, and went to shout at Jun.", "quiet",
  v="dk_lan_ren", cam="two")
L("Narrator", "I looked for Tao in the crowd. He was already looking at me. He smiled, the kindest smile on the mountain, and pulled on a fresh pair of gloves.", "cold",
  v="dk_tao", cam="close", act="smile")

# ───────────────────────── S16 NO LAMP (CLIFFHANGER) ─────────────────────────
scene("s16", "No lamp", "night_roof", "cliff")
B(1.8, "cliff_roof", ["wind", "bell_far"], cam="pull", fx=["mist", "lanterns"])
L("Narrator", "That night, she found me on the roof of the inn. No sword. No abacus. Just a girl who'd lost a fight.", "quiet",
  v="cliff_two", cam="two")
L("XueNing", "You looked at me in the arena. Not at my sword. Above my head. Everyone who looks there sees a number.", "quiet",
  v="cliff_xn", cam="close")
L("XueNing", "The House bought me when I was seven. My village owed it a harvest, and the harvest failed. I was the collateral.", "quiet",
  v="cliff_xn", cam="close")
L("XueNing", "They taught me to count before they taught me to hold a sword. Nine hundred strokes, and I'd be free. You owe me one.", "quiet",
  v="cliff_xn", act="smile")
L("Ren", "Why tell me?", "quiet", v="cliff_two", cam="two")
L("XueNing", "Because their lamp-readers never could see me. And you looked at me the same way they did. Like a sum that doesn't add up.", "quiet",
  v="cliff_xn", cam="close")
L("XueNing", "What did you see, Keeper?", "quiet", v="cliff_xn", cam="close")
L("Narrator", "I looked again. And this time, the lamp finished loading.", "cold", v="cliff_lampsight", cam="push", fx=["glow"])
B(2.0, "cliff_lampsight", ["lamp_chime", "low_drone"], cam="push", fx=["glow"], lamp={"who": "XUE NING", "oil": "—"})
L("System", "Error. Customer not found. No lamp is registered to this person. Please contact...", "cheerful", ["glitch"], v="cliff_lampsight",
  fx=["glitch"], win={"kind": "glitch", "title": "ERROR", "rows": ["XUE NING", "NO LAMP REGISTERED", "Please contact █████"]})
L("Ren", "Nothing. There's nothing above you.", "quiet", v="cliff_ren", cam="close")
L("XueNing", "I thought so.", "quiet", v="cliff_xn", cam="close", act="smile")
L("XueNing", "There's nothing above you either, Keeper. Not a real one. Yours is new, isn't it? Someone lit it for you.", "quiet", v="cliff_xn",
  cam="push")
L("XueNing", "Mine was never lit at all.", "quiet", v="cliff_xn", cam="close")
B(1.6, "cliff_ren", ["heartbeat"], cam="close", act="shock")
L("YinYu", "Well. Now there are three of us.", "amused", v="cliff_yinyu", cam="close")
L("XueNing", "Who are you?", "tense", v="cliff_xn", cam="close")
L("YinYu", "A courier. I have a letter for you too, Xue Ning. It's been waiting for a very long time. You won't like the handwriting.", "amused",
  v="cliff_yinyu", cam="close", act="give")
L("Narrator", "She held it out. The envelope had no name on it. Just a small lamp, drawn in red ink, unlit.", "cold", v="cliff_yinyu", cam="push")
L("Narrator", "Three people with no lamp. One courier who remembers. One sword that was never written. And one keeper, burning someone else's oil.", "heavy",
  v="cliff_three", cam="pull", fx=["mist"])
L("System", "Reminder! Ah-Mei. Five days remaining. Mind the flame, Keeper.", "cheerful", ["bell", "glitch"], v="cliff_three",
  win={"kind": "redink", "title": "REMINDER", "rows": ["AH-MEI · 61 YEARS", "Five days remaining", "Mind the flame, Keeper"]})
B(1.0, "black", ["silence"])

# ───────────────────────── S17 END CARD ─────────────────────────
scene("s17", "End card", "none", "endcard")
L("Narrator", "One seat won. One debt discovered. One sword with no fate.", "cold", v="endcard", cam="title")
L("Narrator", "Next time, Nine Peaks: Finals. Subscribe, and mind the flame.", "warm", v="endcard")
B(9.0, "endcard")
