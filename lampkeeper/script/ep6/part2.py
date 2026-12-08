# THE LAMP KEEPER RETURNS — Episode 6 — part 2
# (the Abacus Sword → the banker's offer → the inn at night: ambush (medium fight) → Tao's gloves → the Moon Account page (MIDPOINT TWIST))

# ───────────────────────── S09 THE ABACUS SWORD ─────────────────────────
scene("s09", "The Abacus Sword", "arena_wind", "tension")
B(1.4, "ar_wide", ["crowd", "gong"], cam="pull", fx=["dust"])
L("Announcer", "Ring seven! Golden Ledger House, Xue Ning, against Black Pine Sect, Hong Dao!", "official", v="ar_elder", cam="close")
L("Narrator", "Black Pine's champion was a big man with a big axe and a big reputation. I remembered him. He'd reached the finals in my first life.", "cold",
  v="ar_xn_hong", cam="two")
B(0.8, "ar_xn_hong", ["crowd_roar"], cam="push")
B(0.5, "xn_draw", ["sword_draw"], cam="close", fx=["glint"])
B(0.35, "xn_flash", ["whoosh_thin"], fx=["speedlines", "smear"])
B(0.4, "xn_flash", ["impact_small"], fx=["impact"])
B(1.6, "ar_hong_down", ["body_fall", "crowd_gasp"], cam="shake", fx=["dust"])
L("XueNing", "One.", "calm", ["bead_click"], v="xn_abacus", cam="close", act="click")
L("Narrator", "She didn't count her victories. She counted her strokes. An abacus on her belt, one bead for each cut.", "cold", v="xn_abacus",
  cam="push")
L("Jun", "That's not fair. He had an axe. Axes are supposed to win.", "panic", v="ar_jun_ren", cam="two")
L("Ren", "She cut the strap of his axe first. Then his belt. Then she let him fall over his own trousers.", "flat", v="ar_jun_ren",
  cam="close")
L("Jun", "That's three strokes. She only clicked one bead.", "curious", v="ar_jun_ren")
L("Ren", "Exactly.", "cold", v="ar_ren", cam="close")
L("Narrator", "I looked at her the way I look at everyone. With the lamp.", "cold", v="xn_close", cam="push", fx=["glow"])
L("System", "Scanning... Scanning... Please wait. Your patience is very important to us.", "cheerful", ["glitch"], v="xn_close",
  fx=["glitch"], win={"kind": "info", "title": "SCANNING", "rows": ["XUE NING", "Oil: loading...", "Please wait"]})
L("Narrator", "It never finished loading. She was already walking toward me.", "cold", v="xn_close")
L("XueNing", "You're the servant who put a censor's nephew in the ink. The House has a file on you now.", "calm", v="xn_ren_meet", cam="two")
L("Ren", "Is it thick?", "flat", v="xn_ren_meet", cam="close")
L("XueNing", "It's one page. Your numbers don't add up. The House hates that more than it hates losing.", "calm", v="xn_close", cam="close")
L("XueNing", "If we meet in the bracket, don't take it personally. I'm paid by the stroke.", "calm", v="xn_close", act="turn")

# ───────────────────────── S10 THE BANKER'S OFFER ─────────────────────────
scene("s10", "The banker's offer", "teahouse", "villain")
B(1.6, "th_wide", ["teapot", "rain_light"], cam="pull", fx=["steam", "lanterns"])
L("Narrator", "Jin Hao invited me to tea. You don't refuse the Golden Ledger. You just count your fingers afterwards.", "dry", v="th_two",
  cam="two")
L("JinHao", "Sit, Keeper. Oh, don't look surprised. A boy who pays his sect's debt with someone else's money is either a genius or a fraud.", "smooth",
  v="th_jinhao", cam="close")
L("JinHao", "And frauds don't make my ledgers bleed.", "smooth", v="th_jinhao", act="smile")
L("Ren", "Your ledgers bleed?", "flat", v="th_ren", cam="close")
L("JinHao", "Three months ago, a woman named Hu Lan was supposed to die at a banquet. A cult hall was supposed to drown. A mother was supposed to stay at the bottom of the sea.", "smooth",
  v="th_jinhao", cam="close")
L("JinHao", "Every one of those was written down, Keeper. Paid for in advance. And every one of them went wrong around you.", "smooth", v="th_jinhao",
  cam="push")
L("Narrator", "He wasn't guessing. He was reading.", "cold", v="th_ren", cam="close")
L("JinHao", "So here is my offer. The little girl you brought. The one with the glowing hand. Sell me her contract.", "smooth", v="th_jinhao")
L("JinHao", "I'll move her date, not cancel it. Ten more years. She'd grow up. Isn't that what you want?", "smooth", v="th_jinhao",
  act="lean")
L("Ren", "And what do you want?", "cold", v="th_ren", cam="close")
L("JinHao", "To know who's paying for your miracles. Because it isn't you, and it certainly isn't Heaven.", "smooth", v="th_jinhao", cam="close")
L("Ren", "No.", "hard", v="th_ren", cam="close")
L("JinHao", "Of course not. Not today. Prices only go up, Keeper. Enjoy the tea. It's on the House.", "smooth", ["coins"], v="th_jinhao",
  act="smile")
L("Narrator", "I didn't touch the tea. On the way out, I noticed his abacus. Gold beads. One of them was black.", "cold", v="ins_black_bead",
  cam="push", fx=["glow"])

# ───────────────────────── S11 THE INN AT NIGHT (MEDIUM FIGHT) ─────────────────────────
scene("s11", "The inn at night", "night_rain", "fight")
B(1.8, "inn_ext", ["rain", "thunder_far"], cam="pull", fx=["rain"])
L("Narrator", "The Cloudstep inns were full of sects pretending not to be afraid of each other. Ours had one room, four beds and a leaking roof.", "dry",
  v="inn_room", cam="wide", fx=["rain"])
L("AhMei", "Brother Jun, fold me a frog.", "sleepy", v="inn_ahmei_jun", cam="two")
L("Jun", "This is a frog. It's a thunder frog. It's very dangerous. Go to sleep before it explodes.", "whisper", v="inn_ahmei_jun",
  cam="close")
L("Narrator", "Tao Ming checked the shutters twice. His gloves were wet. It had been raining for an hour. I told myself that was why.", "quiet",
  v="inn_tao", cam="close", fx=["rain"])
B(1.2, "inn_roof", ["drip", "silence"], cam="tiltup")
B(0.6, "inn_roof", ["drip"], cam="push")
L("Narrator", "The leak stopped. Rain doesn't stop. Someone was standing on the hole.", "cold", v="inn_ren_up", cam="close", act="look_up")
B(0.6, "inn_crash", ["wood_crash", "water_splash_big"], cam="shake", fx=["impact", "splash"])
L("Eel", "Evening, little Keeper. We've come to collect the moon girl. Early pickup.", "hiss", v="inn_eel", cam="close")
L("Ren", "Jun. The girl.", "hard", v="inn_ren", cam="close")
L("Jun", "Got her! Thunder frog, deploy!", "shout", ["paper_rustle"], v="inn_jun_ahmei", cam="push")
B(0.5, "f2_frog", ["pop", "duck_quack"], cam="shake", fx=["flash"])
L("Narrator", "It was a duck. It was always a duck. But it was a very bright duck.", "dry", v="f2_frog", fx=["flash"])
B(0.6, "f2_divers", ["water_rush", "whoosh"], cam="pull", fx=["splash"])
L("Narrator", "Four cult divers and the Eel. Black Undertow, water that moves like a hand.", "cold", v="f2_divers", fx=["splash"])
B(0.6, "f2_ren_dash", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.45, "f2_hit1", ["impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.6, "f2_diver_fly", ["body_fall", "wood_crash"], cam="shake", fx=["dust"])
B(0.5, "f2_water_whip", ["water_whip"], fx=["smear", "splash"])
L("Narrator", "Wick Step. You move in the gutter of their breath, where the technique hasn't decided yet.", "cold", v="f2_ren_dash",
  fx=["slowmo", "afterimage"])
B(0.5, "f2_ren_dash2", ["whoosh"], fx=["speedlines", "afterimage"])
B(0.45, "f2_hit2", ["impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.45, "f2_hit3", ["impact_med"], cam="shake", fx=["impact", "sparks"])
B(0.7, "f2_tao_palm", ["jade_chime", "impact_big"], cam="shake", fx=["jade_rain", "impact"])
L("Narrator", "Tao Ming moved before I asked him to. Jade Rain Palm. He put two divers through the wall.", "cold", v="f2_tao_palm", fx=["jade_rain"])
L("Narrator", "He'd known which side of the room they'd come from. I filed that away.", "cold", v="f2_tao_look", cam="close")
B(0.6, "f2_lan_kick", ["whoosh", "impact_big"], cam="shake", fx=["impact", "crimson"])
L("Lan", "One arm is plenty for a bathtub with legs.", "fierce", v="f2_lan_kick", cam="close")
B(0.5, "f2_eel_lunge", ["water_rush"], fx=["smear", "speedlines"])
L("Eel", "The girl first, then the brats!", "hiss", v="f2_eel_lunge", cam="push")
B(0.6, "f2_eel_grab", ["water_whip", "child_gasp"], cam="shake", fx=["splash"])
L("AhMei", "Brother Ren!", "scared", v="f2_ahmei_grab", cam="close")
B(0.6, "f2_ren_snuff", ["snuff", "flame_whoof"], cam="push", fx=["glow", "slowmo"])
L("Narrator", "Snuff. Every technique has a wick, a point where the qi turns. Pinch it, and the flame goes out.", "cold", v="f2_ren_snuff",
  fx=["slowmo", "glow"])
B(0.5, "f2_snuff_hit", ["impact_big", "water_collapse"], cam="shake", fx=["impact", "splash"])
B(0.8, "f2_eel_drop", ["water_splash_big", "body_fall"], cam="shake", fx=["splash"])
L("Eel", "Doesn't matter, Keeper. She's written down. You can't hide a name from the book.", "hiss", v="f2_eel_drop", cam="close")
B(0.6, "f2_eel_escape", ["water_rush", "wood_crash"], cam="pull", fx=["splash", "rain"])
L("Narrator", "He went out through the window like spilled water. Something rolled across the floor where he'd been.", "cold",
  v="ins_coin", cam="push")
L("Narrator", "A gold coin. Golden Ledger mint. Stamped on the back with a crescent moon.", "cold", v="ins_coin", cam="push", fx=["glow"])
L("Lan", "Bankers and drowners. Lovely. Now I've seen everything.", "gruff", v="inn_lan_ren", cam="two")
L("Ren", "Not yet, Master.", "cold", v="inn_lan_ren", cam="close")
L("Ren", "Senior Brother. You went to the east wall before they came through it.", "quiet", v="inn_tao", cam="close")
L("Tao", "Did I? I heard the tiles move. My mother's house had the same roof. You learn which way the rain comes in.", "soft", v="inn_tao",
  cam="close", act="smile")
L("Narrator", "A good answer. Tao Ming always had good answers. That was the problem with him. In my first life, I'd believed every one of them.", "cold",
  v="inn_tao", cam="push")
L("Narrator", "He peeled off the wet gloves and pulled on dry ones, his back to the lamp. I didn't see his hands. I never saw his hands.", "cold",
  v="inn_tao", act="turn")
L("Narrator", "Ah-Mei hadn't cried. She'd folded a boat out of Jun's ruined talisman and put it on the floor where the Eel had stood. For the divers, she said.", "quiet",
  v="inn_ahmei_boat", cam="push")

# ───────────────────────── S12 THE MOON ACCOUNT (MIDPOINT TWIST) ─────────────────────────
scene("s12", "The Moon Account", "night_roof", "mystery")
B(1.6, "roof", ["wind", "rain_light"], cam="pull", fx=["mist"])
L("YinYu", "You fight very loudly for someone called the Lamp Keeper.", "amused", v="roof_yinyu", cam="close")
L("Ren", "You were watching.", "flat", v="roof_two", cam="two")
L("YinYu", "I'm a courier. I deliver. I don't interrupt.", "amused", v="roof_yinyu", cam="close", act="smile")
L("YinYu", "Delivery for Bai Ren. One page, torn from the Moon Account. The sender asked to remain unborn.", "quiet", v="roof_yinyu", act="give")
L("Narrator", "Gold paper. Columns of names, and next to each name, a number of years, and a date.", "cold", v="ins_ledger", cam="push",
  fx=["glow"])
L("Narrator", "The page was headed Moonwell. At the top, in red ink, someone had written the word deficit.", "cold", v="ins_ledger")
L("Narrator", "Hu Lan. Saved. One year, thirty-two days, withdrawn. Lu Jun. Saved. Lamp Hall. Thirty-one lives, withdrawn.", "cold",
  v="ins_ledger_rows", cam="push", fx=["glow"])
L("Narrator", "Tao Mei-Lin. Returned. Fourteen years, withdrawn.", "cold", v="ins_ledger_rows")
L("Narrator", "And at the bottom of the column, a line in a different hand. Deficit to be settled by collection.", "heavy", v="ins_ledger_rows")
L("Narrator", "Ah-Mei. Sixty-one years. Debtor: Bai Ren.", "heavy", v="ins_ledger_debtor", cam="push", fx=["glow", "slowmo"])
B(1.8, "ren_shock", ["heartbeat", "low_boom"], cam="close", fx=["slowmo"], act="shock")
L("Narrator", "Oil is conserved. I'd known that rule for months. I'd just never read the bill.", "heavy", v="ren_shock", cam="close")
L("Narrator", "She wasn't scheduled because Heaven chose her. She was scheduled because I kept saying no.", "heavy", v="ren_shock",
  cam="push")
L("System", "We're so sorry! That information is outside your service tier.", "cheerful", ["glitch"], v="ren_shock", fx=["glitch"],
  win={"kind": "glitch", "title": "ACCESS DENIED", "rows": ["MOON ACCOUNT", "Outside your service tier", "Mind the flame, Keeper"]})
L("YinYu", "You said the same thing last time, you know. Exactly that face.", "quiet", v="roof_yinyu", cam="close")
L("Ren", "There wasn't a last time with this.", "hard", v="roof_two", cam="two")
L("YinYu", "There's always a last time with me.", "amused", v="roof_yinyu", cam="close", act="turn")
L("Narrator", "When I looked up, the roof was empty. The page was still warm.", "quiet", v="roof", cam="pull", fx=["mist"])

# ───────────────────────── S12b PAPER BOATS ─────────────────────────
scene("s12b", "Paper boats", "dawn_calm", "lament")
B(1.6, "steps", ["birds", "wind"], cam="pull", fx=["rays", "mist"])
L("Narrator", "I didn't sleep. At dawn, Ah-Mei found me on the inn steps and sat down next to me, the way children sit next to dogs.", "quiet",
  v="steps_two", cam="two", fx=["rays"])
L("AhMei", "Papa says paper boats take the dead home. Do you think the divers got home?", "curious", v="steps_ahmei", cam="close")
L("Ren", "I think they got somewhere.", "quiet", v="steps_ren", cam="close")
L("AhMei", "That's what Papa says when he doesn't know.", "bright", v="steps_ahmei", cam="close", act="smile")
L("Narrator", "Ten more years, Jin Hao had said. She'd be eighteen. She'd fold boats for her own children. And then they'd take her anyway.", "heavy",
  v="steps_ren", cam="push")
L("Narrator", "Or I could keep saying no. And somebody else's name would appear at the bottom of the column.", "heavy", v="steps_ren")
L("AhMei", "Brother Ren, you're doing the face Master Lan talks about.", "curious", v="steps_ahmei", cam="close")
L("Ren", "Which face?", "flat", v="steps_two", cam="two")
L("AhMei", "The goose face.", "bright", v="steps_ahmei", cam="close", act="laugh")
L("Narrator", "I laughed. I hadn't heard myself do that in this life. It sounded younger than I expected.", "quiet", v="steps_ren", cam="close",
  act="smile")
L("Jun", "Is this a private sad, or can anyone join?", "fast", v="steps_jun", cam="close")
L("Ren", "Jun. If you ever had to choose between a door and your life, which would you choose?", "quiet", v="steps_jun_ren", cam="two")
L("Jun", "Depends. Who's behind the door?", "curious", v="steps_jun", cam="close")
L("Ren", "Me.", "quiet", v="steps_ren", cam="close")
L("Jun", "Then the door, obviously. And I'd hold it with a duck. Why are you asking me weird questions at dawn?", "fast", v="steps_jun",
  cam="close", act="talk")
L("Narrator", "In my first life, Lu Jun held the north stairs alone at nineteen. He didn't have a duck. He didn't have me.", "heavy",
  v="steps_jun", cam="push")
L("Ren", "No reason. Go and win your match.", "quiet", v="steps_jun_ren", cam="two")
L("System", "Hidden quest detected! Settle the account. Details: classified. Reward: classified. Price: classified. Have a lovely day!", "cheerful",
  ["chime", "glitch"], v="steps_ren", win={"kind": "redink", "title": "HIDDEN QUEST",
                                          "rows": ["SETTLE THE ACCOUNT", "Details: classified", "Price: classified"]})
