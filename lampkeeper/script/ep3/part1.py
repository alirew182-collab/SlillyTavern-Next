# THE LAMP KEEPER RETURNS — Episode 3 "The Iron Crane Banquet" — part 1 (hook → the inn → the gate / fight 1)
# speakers: Narrator Ren System SystemLan Lan Jun Tao YanShu Eel JinHao Feng Patriarch Servant

# ───────────────────────── S01 HOOK — THE CUP ─────────────────────────
scene("s01", "Hook — The cup", "interior_dusk", "hook")
B(1.4, "hk_hall", ["low_drone"], cam="push", fx=["flicker", "dust"])
L("Narrator", "In my first life, my master drank one cup of wine at the Iron Crane banquet. She was dead by sunrise.", "cold",
  v="hk_hall", cam="push", fx=["flicker"])
L("Narrator", "Tonight I took her seat. Her sword on my back. Her cup in my hand.", "cold", v="hk_ren_cup", cam="push",
  fx=["glow"])
L("System", "Warning! Lethal oil detected in your cup, Keeper. We strongly recommend not drinking it.", "cheerful",
  ["glitch"], v="hk_cup", cam="push", fx=["glitch"], win={"kind": "warn", "title": "WARNING",
                                                        "rows": ["LETHAL OIL DETECTED", "Source: your cup",
                                                                 "Recommendation: do not drink"]})
L("Feng", "Lamp boy. Your lips are already blue. Put it down.", "sharp", v="hk_feng", cam="push")
L("Narrator", "I knew exactly what was in it.", "quiet", v="hk_ren_cup", cam="push", fx=["slowmo"])
B(1.0, "hk_drink", ["heartbeat"], cam="push", fx=["slowmo", "glow"])
L("Narrator", "So I drank it.", "cold", ["glass_fall"], v="hk_drink", cam="shake", fx=["flash"])
B(0.8, "black", ["impact_big"], fx=["fadeout"])
L("Narrator", "Let me explain. It was, at the time, a very good plan.", "dry", v="black")

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 THE INN AT CRANE FORD ─────────────────────────
scene("s03", "Day nine — The tea", "carriage", "family")
B(1.6, "in_road", ["wheels", "wind"], cam="pull", fx=["dust", "rays"], overlay={"text": "DAY NINE", "style": "day"})
L("Narrator", "Day nine. Noon. Two carriages, one master, one sword, and one lamp with a single day of oil left in it.", "weary",
  v="in_road", cam="pull", fx=["dust"])
L("Narrator", "The Iron Crane fortress was four hours north. The inn at Crane Ford was halfway. That was where my plan began.", "dry",
  v="in_inn", cam="push", fx=["dust"])
L("Narrator", "Rule one of lamp keeping. A flame you can't reach can't be blown out.", "cold", v="in_inn", cam="push")
L("Lan", "Brat. You've been staring at my head the whole road. Is there a bird on it?", "gruff", v="in_lan", cam="push",
  lamp={"who": "HU LAN", "oil": "1 DAY"})
L("Ren", "There's a lamp on it, Master.", "quiet", v="in_ren", cam="push")
L("Lan", "There's a lamp on everything with you. Sit. Eat. You look like a ghost who forgot where he left his body.", "gruff",
  v="in_lan")
L("Narrator", "Three days earlier, I'd asked Senior Brother Tao for something to help her sleep. Her ribs kept her up at night.", "quiet",
  v="in_flash_tao", cam="push", fx=["sepia"])
L("Tao", "Moonflower root. Two pinches in hot tea, and she'll sleep till noon tomorrow. Don't tell her it was me.", "soft",
  v="in_flash_pouch", cam="push", fx=["sepia"])
L("Narrator", "He'd handed me the pouch with his gloves on. I remember thinking he was always kind about small things.", "quiet",
  v="in_flash_pouch", fx=["sepia"])
B(1.6, "in_pinch", ["paper"], cam="push", fx=["slowmo", "steam"])
L("Narrator", "Two pinches. Hot tea. Her favorite cup, the chipped one.", "quiet", v="in_pinch", cam="push", fx=["steam"])
L("Jun", "Ren. What did you just put in Master's tea.", "nervous", v="in_jun", cam="push")
L("Ren", "Sleep.", "flat", v="in_ren")
L("Jun", "You drugged Hu Lan. The Red Kite. The woman who once punched a bear for looking at her lunch.", "panic", v="in_jun",
  cam="shake")
L("Ren", "If she sleeps through the banquet, she can't drink at it.", "hard", v="in_ren", cam="push")
L("Jun", "And when she wakes up?", "nervous", v="in_jun")
L("Ren", "Then she wakes up. That's the whole point, Jun.", "quiet", v="in_ren")
L("Lan", "What are you two whispering about? If it's a girl, Jun, the answer is no. She's too good for you.", "amused",
  v="in_lan_tea", cam="push", fx=["steam"])
L("Jun", "It's... a duck, Master. A different duck.", "sheepish", v="in_jun")
L("Lan", "Of course it is.", "dry", v="in_lan_tea")
B(1.4, "in_lan_drink", ["chime_soft"], cam="push", fx=["steam", "slowmo"])
L("Lan", "Mm. Bitter. You let it steep too long again, brat. Twelve years and you still can't make tea.", "gruff",
  v="in_lan_drink", cam="push")
L("Ren", "I'll learn, Master.", "quiet", v="in_ren", cam="push")
L("Lan", "You were six the first time you made me tea. You used salt instead of sugar and cried when I drank all of it anyway.", "warm",
  v="in_lan_tea", cam="push", fx=["steam", "rays"])
L("Ren", "You said it was the best tea you'd ever had.", "quiet", v="in_ren")
L("Lan", "It was the worst tea I'd ever had. But you'd made it with both hands, like it was treasure. That counts for something, brat.", "warm",
  v="in_lan_tea", fx=["steam"])
L("Lan", "You'd better. When I'm old and cranky, I'm going to want tea every morning. Proper tea. Not this swamp.", "warm",
  v="in_lan_sleepy", cam="push", fx=["rays"])
L("Lan", "And chin up. You're making that face again. The one where you're about to...", "dreamy", v="in_lan_sleepy",
  cam="push", fx=["rays"])
B(2.4, "in_lan_asleep", ["cloth_drop"], cam="push", fx=["rays", "dust"])
L("Jun", "She's going to kill you.", "whisper", v="in_jun", cam="push")
L("Ren", "Tomorrow. If she has a tomorrow.", "quiet", v="in_ren", cam="push")
L("System", "Main quest updated! The Iron Crane Banquet. Keep Hu Lan's lamp burning until dawn.", "cheerful", ["chime"],
  v="in_window", cam="drift", fx=["glow"], win={"kind": "main", "title": "MAIN QUEST",
                                               "rows": ["THE IRON CRANE BANQUET", "Keep Hu Lan's lamp burning until dawn.",
                                                        "Reward: ???", "Failure: ALL remaining Memory Oil"]})
L("Ren", "Jun. Nobody brings her food. Nobody brings her water. Nobody touches her. Not the innkeeper. Not a cat.", "command",
  v="in_ren", cam="push")
L("Jun", "What if it's a very small cat?", "nervous", v="in_jun")
L("Ren", "Especially a small cat.", "flat", v="in_ren")
L("Jun", "Right. Hold the stairs. Nobody gets past. I can do that. I'm basically a wall. A thin wall. With talismans.", "nervous",
  v="in_jun_talisman", cam="push", fx=["dust"])

# ───────────────────────── S04 WORDLESS — THE RIBBON ─────────────────────────
scene("s04", "The ribbon", "interior_dusk", "family")
B(3.0, "rb_lan_sleep", ["low_drone"], cam="push", fx=["dust", "rays"])
B(3.2, "rb_ribbon", [], cam="push", fx=["rays", "slowmo"])
B(2.6, "rb_hands", ["cloth_drop"], cam="push", fx=["rays"])
B(3.0, "rb_sword", ["sword_ring"], cam="push", fx=["glow"])
B(2.8, "rb_bow", ["chime_soft"], cam="pull", fx=["dust", "rays"])
B(2.6, "rb_door", ["footsteps"], cam="pull", fx=["dust"])

# ───────────────────────── S05 THE IRON CRANE GATE ─────────────────────────
scene("s05", "The Iron Crane gate", "mountain_day", "villain_light")
B(1.8, "cg_fortress", ["wind", "bell_far"], cam="pull", fx=["wind", "mist"])
L("Narrator", "The Iron Crane fortress sits on a cliff where the wind never stops. They say the clan learned its palm art by arguing with it.", "dry",
  v="cg_fortress", cam="pull", fx=["wind"])
L("Narrator", "I'd been here once before. As a servant. I carried my master's body down these stairs.", "heavy", v="cg_stairs",
  cam="push", fx=["wind"])
L("Feng", "The Moonwell sends a servant to my father's table. With a sword that isn't his. Should I be insulted, or impressed?", "posh",
  v="cg_feng", cam="push", fx=["wind"])
L("Ren", "She sent her sword, Young Master. The servant just carries it.", "calm", v="cg_ren", cam="push")
L("Feng", "Hm. You've learned manners since the horse trough.", "dry", v="cg_feng", lamp={"who": "FENG TAI", "oil": "23 YEARS"})
L("Narrator", "Feng Tai. Heir of the Iron Crane. Twenty-three years of oil over his head.", "cold", v="cg_feng_lamp", cam="push",
  fx=["glow"])
L("Narrator", "Nine days ago, I had decided to take a little of it. He'd never miss a month or two.", "heavy", v="cg_feng_lamp")
L("Narrator", "He looked tired. Somebody had cancelled his engagement the week before. In my old life, he never said why.", "quiet",
  v="cg_feng", cam="push")
L("JinHao", "Well, well. The lamp boy. And look, he brought a sword. Is that for me, or are you selling it?", "smug",
  ["footsteps"], v="cg_jin", cam="push")
L("Narrator", "And then there was Jin Hao. Still a little damp from day two.", "dry", v="cg_jin", cam="push")
L("JinHao", "Clause twenty of the Ledger code. An insult to an heir may be settled by the heir's guards. In public. Painfully.", "smug",
  v="cg_jin_close", cam="push")
L("Feng", "Jin Hao. He's my father's guest.", "cold", v="cg_feng")
L("JinHao", "And I'm your sister's fiance's cousin. Family outranks guests, Feng. Look it up.", "smug", v="cg_jin_close")
L("Feng", "I'd rather not.", "dry", v="cg_feng")
L("JinHao", "Ledger guards! Collect.", "command", ["whoosh"], v="cg_guards", cam="shake", fx=["speed"])
B(0.6, "cg_guards", ["sword_ring"], cam="shake", fx=["flash"])
L("Narrator", "Two Ledger guards. Seventh-rank Ember Bone. Gold knuckles. They'd charge me in a straight line, because the Ledger teaches its people that money always goes straight.", "fast",
  v="cg_ren_stance", cam="push", fx=["wind"])
L("Narrator", "I didn't draw her sword. Drawing the Red Kite at the Crane's gate would have been a declaration of war.", "fast",
  v="cg_ren_stance")
L("Narrator", "But a little boy in grey robes once told me something very wise.", "dry", v="cg_ren_stance", cam="push")
L("Kid", "A broom is just a sword that does chores!", "excited", v="cg_kid_flash", cam="push", fx=["sepia", "petals"])
L("Ren", "Broom Form. Sweeping.", "calm", ["whoosh_heavy"], v="cg_sweep", cam="panr", fx=["speed", "afterimage"])
B(0.7, "cg_sweep", ["impact"], cam="shake", fx=["flash", "dust"])
B(0.6, "cg_guard_fly", ["thud"], cam="shake", fx=["dust", "debris"])
L("Ren", "Dusting.", "calm", ["slap"], v="cg_tap", cam="shake", fx=["impact"])
B(0.7, "cg_guard_fly", ["thud", "crowd_gasp"], cam="shake", fx=["dust"])
L("JinHao", "That's a sheathed sword! You're hitting them with a sheathed sword!", "furious", v="cg_jin_close", cam="shake")
L("Ren", "Mopping.", "calm", ["water_splash_big"], v="cg_pond", cam="shake", fx=["speed"])
B(1.2, "cg_jin_pond", ["splash"], cam="shake", fx=["drips", "flash"])
L("Narrator", "The Iron Crane keeps forty koi in the pond by the gate. They're very old and very expensive. They were not happy to meet Jin Hao.", "dry",
  v="cg_jin_pond", cam="push", fx=["drips"])
L("JinHao", "My robe! This is Shu silk! This is three hundred taels of Shu silk!", "furious", v="cg_jin_pond", cam="push",
  fx=["drips"])
L("Feng", "Hah. Ha ha ha.", "amused", v="cg_feng_laugh", cam="push")
L("Narrator", "Feng Tai laughed. In fifteen years, I'd never heard him laugh at anything that wasn't me.", "quiet",
  v="cg_feng_laugh", cam="push")
L("System", "Side quest complete! Spring Cleaning. Reward: wick repaired five percent. Your sweeping is very important to us!", "cheerful",
  ["chime"], v="cg_ren", win={"kind": "reward", "title": "SIDE QUEST COMPLETE",
                              "rows": ["Spring Cleaning", "Wick +5%", "Jin Hao: soaked (again)"]})
L("Feng", "Come inside, Moonwell. Before you clean anything else.", "dry", v="cg_feng", cam="push")
L("Tao", "Junior Brother. I came with the gift carts. Is Master resting?", "soft", ["footsteps"], v="cg_tao", cam="push")
L("Ren", "Sleeping. At the inn. Your root worked.", "quiet", v="cg_ren")
L("Tao", "Good. That's good. She needs the rest.", "soft", v="cg_tao_glove", cam="push")
L("Narrator", "He was pulling his gloves tighter. Finger by finger. He did that when he was cold.", "quiet", v="cg_tao_glove",
  cam="push")
L("Narrator", "It wasn't cold.", "cold", v="cg_tao_glove")
