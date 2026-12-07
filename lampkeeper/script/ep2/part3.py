# part 3 — day 6 (courier), day 7 (gloves), day 8 (fight 3: the Drowned Bride), day 9 (cliffhanger), end card

# ───────────────────────── S10b DAY SIX — CONFIRM? ─────────────────────────
scene("s10b", "Day six — Confirm?", "mountain_day", "tension")
B(1.4, "ft_town", ["crowd", "wheels"], cam="pull", fx=["dust"], overlay={"text": "DAY SIX", "style": "day"})
L("Narrator", "On the sixth day, the Iron Crane's procession passed through the market town at the foot of our mountain. I went down to watch.", "quiet",
  v="ft_town", cam="push")
L("Narrator", "I told Jun I needed lamp wicks. I didn't need lamp wicks.", "dry", v="ft_ren", cam="push")
L("Feng", "Well. If it isn't the lamp boy. Shopping for a new trough?", "smug", v="ft_feng", cam="push", fx=["dust"])
L("Ren", "Young Master Feng. How's the back? Three bows is a lot for a man your age.", "dry", v="ft_ren")
L("Feng", "Come to my banquet, lamp boy. I've saved you a seat. Very close to the kitchen.", "smug", v="ft_feng_close", cam="push")
L("Narrator", "He leaned down from his horse to sneer at me. Close. Close enough to touch.", "cold", v="ft_hand", cam="push", fx=["slowmo"])
L("System", "Transfer available! Donor: Feng Tai. Twenty-three years. Recipient: Hu Lan. Would you like to confirm, Keeper?", "cheerful",
  ["chime"], v="ft_hand", win={"kind": "hidden", "title": "OIL TRANSFER", "rows": ["DONOR: FENG TAI · 23 YEARS",
                                                                                  "RECIPIENT: HU LAN · 4 DAYS",
                                                                                  "[ CONFIRM ]     [ CANCEL ]"]})
B(2.6, "ft_ren_eyes", ["heartbeat"], cam="push", fx=["slowmo"])
L("Narrator", "One touch. Twenty-three years for her. A peacock with a bank behind him would go to sleep one night in his forties and not wake up.", "cold",
  v="ft_ren_eyes", cam="push")
L("Narrator", "Nobody would ever know. Not even him.", "cold", v="ft_ren_eyes")
L("Feng", "What's the matter, lamp boy? Forgot how to talk?", "smug", v="ft_feng_close")
B(1.4, "ft_hand", ["silence"], cam="push")
L("Ren", "Enjoy your banquet, Young Master.", "flat", v="ft_ren", cam="push")
L("System", "Transfer cancelled! Offer remains open. Oil is very patient, Keeper.", "cheerful", v="ft_ren")
L("Narrator", "I didn't cancel it because I was a good person. I cancelled it because my hand was shaking too hard to be sure.", "heavy",
  v="ft_ren_walk", cam="pull", fx=["dust"])

# ───────────────────────── S11 DAY SIX — THE COURIER ─────────────────────────
scene("s11", "Day six — The courier", "night_mist", "mystery")
B(1.4, "yy_well", ["wind"], cam="push", fx=["mist"])
L("YinYu", "You almost pressed confirm today, Keeper. I could hear your heartbeat from the well.", "amused", v="yy_yinyu", cam="push",
  fx=["mist", "violet"])
L("Ren", "Can it be done? Taking oil from someone who isn't dying?", "hard", v="yy_ren", cam="push")
L("YinYu", "It's been done once.", "quiet", v="yy_yinyu_close", cam="push")
L("Ren", "By who?", "sharp", v="yy_ren")
L("YinYu", "By a man who used to tend lamps, a long time ago. Before he decided the moon was the one who should pay.", "quiet",
  v="yy_yinyu_close")
L("YinYu", "He took one lamp to save one person. Then another. Then he stopped counting. You know him. He drowned your mountain.", "quiet",
  v="yy_moon", cam="pull", fx=["mist", "violet"])
B(1.6, "yy_ren", ["heartbeat"], cam="push")
L("Ren", "Yan Shu was a lamp keeper.", "whisper", v="yy_ren")
L("YinYu", "Everybody starts as somebody's keeper. Tomorrow I'll have a letter for you. Try not to open it angry.", "soft",
  v="yy_yinyu", cam="push", fx=["mist", "violet"])
L("Ren", "Why are you helping me?", "wary", v="yy_ren", cam="push")
L("YinYu", "I'm not. I'm delivering. Helping is what you do with what I deliver. Last time you helped very badly.", "amused", v="yy_yinyu_close")
L("Ren", "What happened last time?", "sharp", v="yy_ren")
L("YinYu", "You opened it angry.", "soft", v="yy_yinyu_close")
L("Ren", "Who's it from?", "wary", v="yy_ren")
L("YinYu", "Somebody who doesn't exist yet.", "soft", ["wind"], v="yy_empty", cam="drift", fx=["mist", "violet"])

# ───────────────────────── S12 DAY SEVEN — GLOVES ─────────────────────────
scene("s12", "Day seven — Gloves", "interior_dusk", "tension")
B(1.4, "gv_gate", ["footsteps"], cam="push", fx=["rays"], overlay={"text": "DAY SEVEN", "style": "day"})
L("Tao", "The Iron Crane received Master's reply. Young Master Feng sends his warmest regards. He seemed very excited about the seating.", "soft",
  v="gv_tao", cam="push", fx=["rays"])
L("Jun", "Brother Tao! Granny Su says try the soup. Extra salt. I've been carrying salt around all week, it's a whole thing.", "cheerful",
  v="gv_jun", cam="push")
B(1.6, "gv_bowl", ["silence"], cam="push", fx=["slowmo"])
L("Tao", "Later, Jun. I'm not hungry.", "soft", v="gv_tao")
L("Narrator", "He didn't touch the bowl. He didn't even look at it. He took one step back from it, like it was a snake.", "quiet",
  v="gv_glove", cam="push", fx=["slowmo"])
L("Narrator", "His gloves were wet again.", "cold", ["drip", "drip"], v="gv_glove")
B(1.8, "gv_lamp", ["lamp_chime"], cam="push", fx=["flicker"], lamp={"who": "HU LAN", "oil": "3 DAYS", "roll": "4"})
L("Narrator", "Day seven. Her lamp said three days.", "heavy", v="gv_lamp")
L("Narrator", "Two days to the Iron Crane. And one more night on this mountain that I didn't remember at all.", "cold", v="gv_ren", cam="push")

# ───────────────────────── S12b THE RED KITE ─────────────────────────
scene("s12b", "Why the Red Kite quit", "night_roof", "family")
L("Lan", "You want to know why I quit. You've wanted to ask since Feng Tai said it at the gate.", "quiet", v="rk_lan", cam="push", fx=["fireflies"])
L("Ren", "Forty duels. Undefeated. Then you ran up a mountain.", "quiet", v="rk_ren", cam="push")
L("Lan", "Forty-one duels. I won the last one too. The man I beat had a son. Six years old. He watched from a ditch by the road.", "quiet",
  v="rk_lan", cam="push")
B(2.2, "rk_lan_hands", ["wind"], cam="push", fx=["fireflies"])
L("Lan", "I went back for the boy. He was gone. Somebody else's ditch had a boy in it, so I took that one instead.", "quiet", v="rk_lan_hands")
L("Ren", "Me.", "whisper", v="rk_ren", cam="push")
L("Lan", "You. Worst bargain I ever made. Best one too.", "warm", v="rk_lan_smile", cam="push")
L("Lan", "So whatever you are now, brat, whatever you've seen, you don't get to carry it alone. That's the rule in this family.", "warm", v="rk_lan_smile")
L("Narrator", "In fifteen years, she never told me that story. In my old life, she didn't have time.", "heavy", v="rk_wide", cam="pull", fx=["fireflies"])

# ───────────────────────── S13 DAY EIGHT — FIGHT 3: THE DROWNED BRIDE ─────────────────────────
scene("s13", "Day eight — The Drowned Bride", "hall_flood", "battle_final")
B(1.6, "mb_hall", ["drip", "low_drone"], cam="push", fx=["flicker"], overlay={"text": "DAY EIGHT", "style": "day"})
L("Narrator", "I slept in the Hall that night. Lamp keepers usually do. I just hadn't told anyone why.", "quiet", v="mb_ren_sleep",
  cam="push", fx=["flicker"])
B(1.4, "mb_drain", ["water_rise", "bubble"], cam="push", fx=["caustics"])
L("Narrator", "The Moonwell runs under the whole mountain. Every drain in the Hall leads to it. Somebody had opened them all.", "cold",
  v="mb_flood", cam="pull", fx=["drips", "caustics"])
B(2.0, "mb_bride_rise", ["water_surge"], cam="push", fx=["mist", "drips"])
L("MoLing", "Which of you wasn't here last week, little keeper?", "whisper", v="mb_bride", cam="push", fx=["mist", "drips"])
L("System", "Warning! Enemy. Mo Ling, the Drowned Bride. Second Tide. Estimated survival: six percent! That's double last time!", "cheerful",
  ["chime"], v="mb_bride", win={"kind": "boss", "title": "WARNING — ENEMY", "rows": ["MO LING · THE DROWNED BRIDE",
                                                                                     "Second Tide · Realm: BONFIRE",
                                                                                     "Your realm: KINDLING", "Estimated survival: 6%"]})
B(1.4, "mb_lift", ["flame_out"], cam="push", fx=["mist"])
L("Narrator", "She walked the rows like a bride lifting veils. Every lamp she looked at went out.", "dread", v="mb_lift", cam="push")
L("Narrator", "If she reached the plinth, my lamp went out. And thirty-two days of my master's life went with it.", "dread", v="mb_plinth",
  cam="push", lamp={"who": "BAI REN", "oil": "32 DAYS"})
L("Ren", "Over here, bride. Kindle.", "cold", ["fire_roar"], v="mb_kindle", cam="pull", fx=["embers", "glow"])
B(0.8, "mb_fire", ["fire_whoomp"], cam="shake", fx=["flash", "embers"])
L("MoLing", "Fire is only water that forgot what it was.", "whisper", ["water_surge"], v="mb_veil", cam="shake", fx=["speed", "mist"])
B(0.7, "mb_douse", ["splash", "flame_out"], cam="shake", fx=["flash"])
L("Narrator", "His words. Yan Shu's. In her mouth. The Patriarch teaches all his children the same prayer.", "cold", v="mb_douse")
L("MoLing", "Do you know what it is to drown on the night before your wedding, little keeper? It's quiet. It's so quiet. Let me show you.", "whisper",
  v="mb_bride_close", cam="push", fx=["mist", "drips"])
L("Narrator", "Kindle borrows fire. You can't borrow from a lamp that's underwater. Every lamp she passed was one less I could use.", "fast",
  v="mb_lift", cam="panr")
L("MoLing", "Still Water.", "whisper", v="mb_wrap", cam="push", fx=["bubbles"])
B(1.6, "mb_wrap", ["underwater", "heartbeat"], cam="drift", fx=["bubbles"])
L("Narrator", "Her veil wasn't cloth. It was the river she'd drowned in. And it wrapped around me like it had been waiting.", "strained",
  v="mb_ren_under", cam="push", fx=["bubbles"])
L("System", "Flame at fifteen percent! Please hold your breath. Please also hold on.", "cheerful_muffled", v="mb_ren_under",
  fx=["bubbles"], win={"kind": "warn", "title": "WARNING", "rows": ["FLAME: 15%", "BREATH: 20 seconds"]})
L("MoLing", "The Patriarch said, find the lamp that wasn't there last week. And our friend told us exactly where it was.", "whisper",
  v="mb_bride_close", cam="push", fx=["mist"])
L("Narrator", "Our friend. Only one person had asked me about that lamp.", "cold", v="mb_ren_under", fx=["bubbles"])
L("Narrator", "I had twenty seconds of air and one thing she didn't know I had.", "cold", v="mb_ren_under")
L("Jun", "SALT!", "scream", ["door_bang"], v="mb_jun", cam="shake", fx=["speed"])
L("Jun", "I brought the salt! And the cook! Mostly the salt!", "panic", v="mb_jun_throw", cam="shake", fx=["speed"])
B(1.2, "mb_salt", ["hiss_salt", "splash"], cam="shake", fx=["sparks", "flash"])
L("Narrator", "The drowned can't cross salt. Every fisherman's widow on the coast knows that. Most cultivators never ask.", "fast",
  v="mb_salt", cam="push")
B(1.0, "mb_bride_hiss", ["water_recede"], cam="shake", fx=["mist"])
B(1.0, "mb_ren_free", ["splash"], cam="push", fx=["drips"])
L("MoLing", "Children with seasoning. The Patriarch will laugh.", "whisper", v="mb_bride_close", cam="push")
L("Narrator", "Salt would slow her down. It wouldn't stop a Bonfire realm. For that, I needed something only I had.", "cold", v="mb_ren_stand",
  cam="push")
L("Narrator", "Year twenty-seven of my old life. A river village called Willow Ferry. A grave with no body and a name cut into the stone.", "quiet",
  v="mb_memory", cam="drift", fx=["sepia"])
L("Narrator", "A bride. Seventeen. The river took her the night before the vows.", "quiet", v="mb_memory", cam="push", fx=["sepia"])
L("Narrator", "The Drowned forget their names. That's how the moon keeps them.", "cold", v="mb_ren_stand")
L("Ren", "Mo Ling. Of Willow Ferry.", "quiet", v="mb_ren_stand", cam="push")
B(1.6, "mb_bride_freeze", ["silence", "heartbeat"], cam="push", fx=["slowmo"])
L("MoLing", "Who told you that name?", "trembling", v="mb_bride_freeze")
L("Ren", "Your mother. She cut it into a stone so the river couldn't keep it.", "quiet", v="mb_ren_close", cam="push")
B(1.2, "mb_bride_tear", ["silence"], cam="push", fx=["slowmo", "drips"])
L("Narrator", "One breath of a girl remembering her mother. That's how long the river stopped listening to her.", "cold", v="mb_ren_close")
L("Ren", "Lantern Ward.", "strain", ["fire_roar"], v="mb_ward", cam="pull", fx=["embers", "glow"])
L("Narrator", "Three breaths of fire that water can't drown.", "fast", v="mb_ward", fx=["embers", "glow"])
L("Ren", "One.", "strain", v="mb_dash", cam="panr", fx=["speed", "embers"])
L("Ren", "Two.", "strain", v="mb_dash", cam="push", fx=["speed", "afterimage"])
L("Ren", "Snuff.", "roar", ["snuff", "impact_big"], v="mb_pin", cam="shake", fx=["flash", "impact", "freeze"])
B(1.4, "mb_collapse", ["water_splash_big", "crack"], cam="shake", fx=["debris", "drips"])
B(1.8, "mb_still", ["silence"], cam="push", fx=["drips", "steam"])
L("Narrator", "The silver pin in her hair was the wick of the whole technique. Without it, a river was just water on the floor.", "cold",
  v="mb_still", cam="push")
L("MoLing", "Mother.", "broken", v="mb_bride_kneel", cam="push")
B(1.6, "mb_ferry_bell", ["bell_far"], cam="push", fx=["mist"])
L("WuShen", "That's enough, Keeper.", "gravel", v="mb_wushen", cam="push", fx=["mist"])
L("WuShen", "The ferry owed you a crossing. Consider this a down payment.", "gravel", v="mb_wushen")
L("WuShen", "Come, child. I'll take you home. The real one.", "gentle", v="mb_wushen_bride", cam="push")
L("Ren", "Ferryman. The banquet.", "hard", v="mb_ren_close", cam="push")
L("WuShen", "The Patriarch sent the Iron Crane forty jars of Moon-Dew wine. Unsigned. He doesn't poison wine, boy. He doesn't have to.", "gravel",
  v="mb_wushen", cam="push")
L("WuShen", "Somebody at that table will be thirsty enough. Watch the hands, not the cups.", "gravel", v="mb_wushen")
B(1.8, "mb_boat", ["water_recede"], cam="pull", fx=["mist"])
L("System", "Your lamp survived, Keeper! Thirty-two days, intact. Oil is very important to us.", "cheerful", ["chime"], v="mb_plinth",
  win={"kind": "reward", "title": "LAMP INTACT", "rows": ["BAI REN · 32 DAYS", "Lamps lost tonight: 0"]})
L("Jun", "Zero lamps. Zero. I'm putting that on the wall too. Next to the duck.", "weak_grin", v="mb_jun_sit", cam="push")
L("Ren", "You brought the cook.", "weak", v="mb_ren_close")
L("Jun", "She brought herself. She hit the bride with a ladle. I'm not putting that on the wall. Nobody would believe it.", "weak_grin",
  v="mb_jun_sit")

# ───────────────────────── S14 DAY NINE — THE LETTER (CLIFFHANGER) ─────────────────────────
scene("s14", "Day nine — The letter", "dawn_after", "cliff")
B(1.4, "cf_dawn", ["wind"], cam="pull", fx=["mist", "rays"], overlay={"text": "DAY NINE", "style": "day"})
B(1.8, "cf_lanlamp", ["lamp_chime"], cam="push", fx=["flicker"], lamp={"who": "HU LAN", "oil": "1 DAY"})
L("Narrator", "Day nine. Her lamp said one day. The carriages were waiting at the gate.", "heavy", v="cf_lanlamp")
L("Narrator", "I'd made up my mind somewhere around midnight. At that table, beside her, there would be a lamp with twenty-three years in it.", "cold",
  v="cf_ren", cam="push")
L("Narrator", "Feng Tai would never miss a month or two.", "cold", v="cf_ren")
L("Lan", "Brat! Carriage! If you make me wait, I'm telling the Crane you're my servant and you'll eat in the kitchen!", "gruff",
  v="cf_lan_carriage", cam="push", fx=["rays"])
L("Ren", "Coming, Master.", "soft", v="cf_ren")
B(1.4, "cf_yinyu", ["wind"], cam="push", fx=["mist", "violet"])
L("YinYu", "Delivery, Keeper. Sign here. Or don't. Nobody ever does.", "soft", v="cf_yinyu", cam="push", fx=["mist", "violet"])
L("Ren", "Who's it from?", "wary", v="cf_ren")
L("YinYu", "I told you. Somebody who doesn't exist yet.", "soft", v="cf_yinyu_close", cam="push")
B(1.6, "cf_envelope", ["paper"], cam="push", fx=["slowmo"])
L("Narrator", "Plain paper. No seal. It smelled like lamp oil and old wood.", "quiet", v="cf_envelope")
B(1.2, "cf_open", ["paper"], cam="push")
L("Narrator", "I knew the handwriting before I read a word.", "quiet", v="cf_note", cam="push",
  overlay={"text": "Don't give it back.", "style": "note"})
L("Narrator", "Every keeper's hand is different. Mine leans left. From a broken wrist I haven't broken yet.", "dread", v="cf_note",
  overlay={"text": "Don't give it back.", "style": "note"})
B(1.6, "cf_note", ["heartbeat"], overlay={"text": "Don't give it back.", "style": "note"})
L("Narrator", "It was my handwriting.", "dread", v="cf_face", cam="push")
L("Narrator", "And I had never written it.", "dread", v="cf_face")
L("SystemLan", "Chin up, br...", "glitch_soft", ["glitch"], v="cf_face", fx=["glitch"],
  win={"kind": "redink", "title": "", "rows": ["chin up, br—"]})
L("System", "Mind the flame, Keeper. The carriages are waiting.", "cheerful", v="cf_flame", cam="push", fx=["glow"])
B(1.2, "black", ["flame_out"])

# ───────────────────────── S15 END CARD ─────────────────────────
scene("s15", "End card", "none", "endcard")
L("Narrator", "One day to save her. One letter telling me not to.", "cold", v="endcard", cam="title")
L("Narrator", "Next time, the Iron Crane banquet. Subscribe, and watch the hands, not the cups.", "warm", v="endcard")
B(9.0, "endcard")
