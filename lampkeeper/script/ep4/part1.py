# THE LAMP KEEPER RETURNS — Episode 4 "Jade Rain" — part 1 (hook → tomorrow → the broom → the Censor's nephew → three lies)
# speakers: Narrator Ren System SystemLan Lan Jun Tao YanShu Eel GuShan Kid YinYu Mother

# ───────────────────────── S01 HOOK — JADE RAIN ─────────────────────────
scene("s01", "Hook — Jade rain", "rain_yard", "hook")
B(1.4, "hk_rain", ["low_drone", "thunder"], cam="push", fx=["rain", "flicker"])
L("Narrator", "The rain stopped in the air. Every drop. Then every drop turned green.", "cold", v="hk_rain", cam="push",
  fx=["rain", "slowmo"])
L("Tao", "Step aside, Junior Brother. Please.", "soft", v="hk_tao", cam="push", fx=["rain"])
L("Ren", "You taught me to sweep this yard, Senior Brother. Every leaf.", "quiet", v="hk_ren", cam="push", fx=["rain"])
L("System", "Warning! Opponent: Tao Ming. Relationship: family. Recommended action... we're afraid we don't have one.", "cheerful",
  ["glitch"], v="hk_needles", fx=["glitch", "rain"], win={"kind": "warn", "title": "WARNING",
                                                         "rows": ["OPPONENT: TAO MING", "Relationship: family",
                                                                  "Recommended action: —"]})
L("Narrator", "The kindest man on the mountain had come to the kitchen with rain in his hands. And I was the one who invited him.", "heavy",
  v="hk_tao", cam="push", fx=["rain"])
B(0.8, "hk_needles", ["whoosh_heavy", "impact_big"], cam="shake", fx=["speed", "flash"])
B(0.8, "black", ["glass_fall"], fx=["fadeout"])

# ───────────────────────── S02 TITLE CARD ─────────────────────────
scene("s02", "Title card", "none", "none")
B(5.2, "title", ["bell", "flame_whoof"], cam="title")

# ───────────────────────── S03 TOMORROW ─────────────────────────
scene("s03", "Tomorrow", "mountain_day", "family")
B(1.6, "mn_gate", ["wind", "bell_far"], cam="pull", fx=["dust", "rays"], overlay={"text": "THREE DAYS LATER", "style": "day"})
L("Narrator", "Three days after the banquet, Moonwell was exactly the same. Same forty disciples. Same one well. Same four hundred and eleven lamps.", "dry",
  v="mn_gate", cam="pull", fx=["dust"])
L("Narrator", "Except one of them had a whole year in it.", "warm", v="mn_lanlamp", cam="push", fx=["glow"],
  lamp={"who": "HU LAN", "oil": "1 YEAR"})
L("Lan", "Brat. I said I'd kill you tomorrow. It's tomorrow.", "gruff", v="mn_lan", cam="push")
L("Ren", "Yes, Master.", "flat", v="mn_ren", cam="push")
L("Lan", "Unfortunately, I can't lift my arm above my shoulder. So instead, you're going to carry three hundred buckets from the well to the kitchen. One at a time.", "dry",
  v="mn_lan", cam="push")
L("Ren", "I can carry two at a time.", "flat", v="mn_ren")
L("Lan", "I know. That's why I said one.", "smug", v="mn_lan_smirk", cam="push")
L("Narrator", "That was how my master said thank you. Three hundred times, uphill.", "warm", v="mn_buckets", cam="pull",
  fx=["dust", "rays"])
L("Lan", "And brat. The Crane's heir sent a letter. He wants his horse back. He also says, and I quote, tell the lamp boy the Crane owes Moonwell one year, and the Crane does not forget.", "dry",
  v="mn_lan", cam="push")
L("Lan", "What did that peacock give, Ren? What exactly did he give?", "quiet", v="mn_lan_smirk", cam="push")
L("Ren", "Directions, Master. He gave very good directions.", "flat", v="mn_ren")
L("Narrator", "She knew I was lying. She let me. That was new.", "quiet", v="mn_lan", cam="push")
L("Jun", "Ren! Ren. Small problem. The horse is still in the kitchen.", "panic", v="mn_jun", cam="push")
L("Ren", "Feng Tai said she was a gift.", "flat", v="mn_ren")
L("Jun", "She ate Granny Su's radishes! All of them! Granny Su says if the horse is still here tomorrow, the horse is dinner!", "panic",
  v="mn_jun", fx=["dust"])
L("Narrator", "Moonwell is a very small sect. Every problem is the kitchen's problem eventually.", "dry", v="mn_horse", cam="push")
B(1.2, "mn_ren_well", ["splash"], cam="push", fx=["rays"])
L("Narrator", "I carried water. And I thought about a hand.", "quiet", v="mn_ren_well", cam="push")
L("Narrator", "The hand that poured my master's cup at the Iron Crane had worn a black glove. On our mountain, one man wears black gloves.", "cold",
  v="mn_glove_flash", cam="push", fx=["sepia", "slowmo"])
L("Tao", "Junior Brother! You're spilling. Here, let me take one.", "warm", v="mn_tao", cam="push", fx=["rays"])
L("Narrator", "Tao Ming. First disciple. Twenty-four. The man who taught me to read, to sweep, and to bandage a cut so it doesn't scar.", "quiet",
  v="mn_tao", cam="push", lamp={"who": "TAO MING", "oil": "41 YEARS"})
L("Narrator", "Forty-one years of oil. The longest lamp on the mountain. I used to think that was good news.", "quiet", v="mn_tao")
L("Narrator", "In my first life, he outlived all of us. He never smiled again. I used to think it was grief.", "heavy",
  v="mn_tao_close", cam="push")
L("Ren", "I've got it, Senior Brother. Master said one at a time.", "quiet", v="mn_ren", cam="push")
L("Tao", "She's punishing you because she loves you. You know that.", "warm", v="mn_tao_close")
L("Ren", "I know.", "quiet", v="mn_ren")
L("Tao", "And Ren. Whatever you did at the Crane... thank you. She looks younger.", "warm", v="mn_tao_close", cam="push")
L("Ren", "She looks tired.", "quiet", v="mn_ren")
L("Tao", "That's how she looks younger. She's finally sleeping.", "warm", v="mn_tao_close")
L("Narrator", "I couldn't tell her. Hu Lan would have walked into his room with her sword and asked him to his face. And whoever holds his leash would have known by nightfall.", "cold",
  v="mn_ren_well", cam="push")
L("Narrator", "I didn't have proof. I had a memory of a glove. In the dark. From a life that hadn't happened yet.", "cold",
  v="mn_ren_well")
L("System", "Main quest available! The Kindest Man. Find proof. Do not let him know you know. Your trust is very important to us!", "cheerful",
  ["chime"], v="mn_window", fx=["glow"], win={"kind": "quest", "title": "MAIN QUEST",
                                              "rows": ["THE KINDEST MAN", "Find proof.", "Do not let him know you know."]})
L("Ren", "Very important. Noted.", "flat", v="mn_ren", cam="push")
L("Narrator", "The System had once described my death as a temporary interruption of service. I'd learned to read its priorities carefully.", "dry",
  v="mn_window")

# ───────────────────────── S04 WORDLESS — THE BROOM ─────────────────────────
scene("s04", "The broom", "mountain_day", "family")
B(3.0, "xb_sweep", ["paper"], cam="push", fx=["petals", "rays"])
B(2.6, "xb_fall", ["thud"], cam="push", fx=["dust"])
B(2.8, "xb_up", [], cam="push", fx=["petals", "rays"])
B(3.2, "xb_flash", ["low_drone", "drip"], cam="push", fx=["sepia", "slowmo", "drips"])
B(2.6, "xb_ren", ["heartbeat"], cam="push", fx=["rays"])
B(3.0, "xb_bow", ["chime_soft"], cam="pull", fx=["petals", "rays"])

# ───────────────────────── S05 THE CENSOR'S NEPHEW ─────────────────────────
scene("s05", "The Censor's nephew", "mountain_day", "villain_light")
L("Narrator", "In my first life, Xiao Bo was seven when the water came. We found his broom. We never found him.", "heavy",
  v="xb_ren", cam="push")
L("Narrator", "He was five today. He'd fallen over four times. He got up four times.", "warm", v="xb_bow", cam="pull",
  fx=["petals"])
B(1.2, "gs_gate", ["bell_alarm", "crowd"], cam="pull", fx=["dust"])
L("GuShan", "Moonwell Sect! By order of the Martial Censorate of the Nine Peaks, you are under inspection.", "posh",
  v="gs_arrive", cam="pull", fx=["dust"])
L("Jun", "Ren. Ren. That's the Censor's nephew. If you hit him, they write it down. In a book. Forever.", "whisper", v="mn_jun",
  cam="push")
L("Ren", "Then let's give them something worth writing.", "flat", v="gs_ren", cam="push")
L("Narrator", "Gu Shan. Nephew of the Alliance Martial Censor. Twenty years old, Torch realm, and he'd never once been told no.", "dry",
  v="gs_close", cam="push", lamp={"who": "GU SHAN", "oil": "38 YEARS"})
L("GuShan", "Three days ago, a servant of this sect drank at the Iron Crane's table without rank, insulted its heir, and left before the last cup was cold.", "posh",
  v="gs_arrive", cam="push")
L("GuShan", "The Censorate fines Moonwell five hundred taels. And the servant's name will be struck from the Nine Peaks registry.", "smug",
  v="gs_close")
L("Lan", "His name isn't on your registry.", "cold", v="gs_lan", cam="push")
L("GuShan", "Then it will be, so we can strike it. Procedure, madam.", "smug", v="gs_close")
L("GuShan", "And you must be the famous Red Kite. The one who couldn't lift her sword at a banquet. My uncle says you used to be frightening.", "smug",
  v="gs_brush", cam="push")
L("Narrator", "The yard went quiet. Forty disciples looked at their shoes.", "cold", v="gs_crowd", cam="pull")
L("Ren", "Young Master Gu. I'm the servant.", "calm", v="gs_ren", cam="push", fx=["dust"])
L("GuShan", "With buckets.", "smug", v="gs_close")
L("Ren", "Two hundred and seventy-one left. You're standing on my path.", "calm", v="gs_ren")
L("System", "Opponent! Gu Shan. Torch realm, early. Realm difference: four. Technique: Censor's Brush. We recommend apologizing!", "cheerful",
  ["ui_tick"], v="gs_brush", win={"kind": "boss", "title": "OPPONENT",
                                   "rows": ["GU SHAN", "Torch realm · early", "Realm difference: 4"]})
L("GuShan", "Censor's Brush. Black Ink Verdict.", "posh", ["whoosh"], v="gs_strike", cam="pull", fx=["speed", "glow"])
B(0.8, "gs_ink", ["whoosh_heavy"], cam="shake", fx=["speed"])
L("Narrator", "He painted in the air. Every stroke became a blade of ink. But a brush has to go back to the inkstone between characters. Every single time.", "fast",
  v="gs_ink", cam="shake", fx=["speed"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="gs_wickstep", cam="panr", fx=["speed", "afterimage"])
B(0.7, "gs_buckets", ["splash"], cam="shake", fx=["speed"])
L("Narrator", "I didn't put the buckets down. Master said one at a time. She didn't say I couldn't fight with them.", "dry",
  v="gs_buckets", cam="push")
L("GuShan", "Stand still, servant! Verdict! Verdict!", "furious", ["whoosh"], v="gs_strike", cam="shake", fx=["speed"])
L("Ren", "Snuff.", "calm", ["snuff", "impact_big"], v="gs_snuff", cam="shake", fx=["flash", "glow"])
B(0.9, "gs_splash", ["splash", "impact"], cam="shake", fx=["flash", "drips"])
L("Narrator", "I pinched the brush at the tip. All the ink he'd gathered had nowhere to go. So it went home.", "dry",
  v="gs_splash", cam="push", fx=["drips"])
B(1.6, "gs_inked", ["silence"], cam="push", fx=["drips"])
L("Jun", "He's got... is that a word? On his forehead?", "delighted", v="gs_inked", cam="push")
L("Kid", "It says GUILTY! Backwards!", "excited", v="gs_kids", cam="push")
L("Narrator", "His own verdict. Stamped on his face in his own ink. The disciples stopped looking at their shoes.", "dry",
  v="gs_crowd_laugh", cam="pull", fx=["dust"])
L("GuShan", "You... you'll hear from the Censorate! This is an assault on procedure!", "furious", v="gs_inked", cam="push")
L("Lan", "Procedure is in the trough on your left, young master. Wash your face before you ride. Ink stings.", "dry",
  v="gs_lan", cam="push")
L("Lan", "Two hundred and seventy-one, brat. Didn't spill a drop. Good.", "gruff", v="gs_lan_proud", cam="push")
L("System", "Side quest complete! Ink Is Thicker Than Water. Reward: wick repaired three percent. Moonwell's fine: still pending!", "cheerful",
  ["chime"], v="gs_ren", win={"kind": "reward", "title": "SIDE QUEST COMPLETE",
                              "rows": ["INK IS THICKER THAN WATER", "Wick +3%", "Fine: still pending"]})

# ───────────────────────── S06 THREE LIES ─────────────────────────
scene("s06", "Three lies", "interior_dusk", "mystery")
L("Narrator", "That evening, I built a trap out of the only thing I had. A lie. Three of them, actually.", "cold", v="tl_desk", cam="push",
  fx=["flicker", "dust"])
L("Narrator", "Rule one of lamp keeping. If you want to know who's stealing oil, you leave out a lamp and watch who comes for it.", "cold",
  v="tl_lamp", cam="push", fx=["glow"])
B(1.6, "tl_label", ["paper"], cam="push", fx=["flicker"])
L("Narrator", "A clay lamp. Clean oil. A paper tag. Hu Lan, in my best imitation of my master's handwriting.", "quiet",
  v="tl_label", cam="push")
L("Narrator", "The real one was in my sleeve. Where it had been every night for three days.", "quiet", v="tl_sleeve", cam="push")
L("Narrator", "I'd stopped trusting the Hall. Every lamp in it was a name the Drowned Moon could read.", "cold", v="tl_sleeve")
L("Narrator", "At dinner, I told the first lie. To the kindest man on the mountain.", "cold", v="tl_dinner", cam="pull",
  fx=["flicker"])
L("Ren", "Senior Brother. I'm moving Master's lamp out of the Hall. After the banquet, it doesn't feel safe. The kitchen cellar. Under the rice barrels.", "whisper",
  v="tl_ren", cam="push")
L("Tao", "The cellar. Which side, Junior Brother? The cold side's damp. Oil doesn't like damp.", "soft", v="tl_tao", cam="push")
L("Ren", "The dry side.", "whisper", v="tl_ren")
L("Narrator", "He asked which side. Nobody asks which side.", "cold", v="tl_tao_close", cam="push", fx=["slowmo"])
L("Tao", "I'll check the barrels for mice tomorrow. Mice love lamp oil.", "warm", v="tl_tao", cam="push")
L("Narrator", "Then I watched his hands. He poured my tea with his left. He writes with his right. He's poured with his left since I was nine.", "cold",
  v="tl_pour", cam="push")
L("Lan", "Tao. Take those gloves off at my table. It's like eating with a magistrate.", "gruff", v="tl_lan", cam="push")
L("Tao", "I burned them on the medicine stove, Master. They're ugly.", "soft", v="tl_tao", cam="push")
L("Lan", "Ugly hands eat too.", "gruff", v="tl_lan")
L("Tao", "Then they'll eat in gloves.", "warm", v="tl_tao_smile", cam="push")
L("Narrator", "Outside, it started to drizzle. When the first drop hit the water barrel, he flinched. Just his shoulders. Just once.", "quiet",
  v="tl_barrel", cam="push", fx=["rain", "ripple"])
L("Narrator", "Later, washing bowls, he hummed. A lullaby from the river villages in the south. I'd heard it a thousand times. I'd never once asked whose song it was.", "quiet",
  v="tl_tao_smile", cam="push")
L("Narrator", "Proof is a strange thing. A black glove. A left hand. A question about damp. A flinch at the rain. Any one of them was nothing. Together, they were a man I loved, standing in the dark.", "heavy",
  v="tl_ren", cam="push")
L("Narrator", "The second lie was for Jun. Jun can't keep a secret. That was the point.", "dry", v="tl_jun", cam="push")
L("Ren", "Jun. Master's lamp is in the old bell tower now. Don't tell anyone.", "whisper", v="tl_ren")
L("Jun", "The bell tower. Got it. I'm a vault. I'm a locked vault at the bottom of a lake.", "whisper", v="tl_jun", cam="push")
L("Narrator", "He told three people before dessert. One of them was Senior Brother Tao.", "dry", v="tl_jun_tao", cam="push")
L("Narrator", "The third lie was the one I told myself. That whichever door got knocked on tonight, I'd be standing behind it.", "heavy",
  v="tl_ren_window", cam="push", fx=["rain"])
L("System", "Trap set! Bait: one lamp. Doors: two. Keeper: one. Please be aware that you cannot stand behind two doors.", "cheerful",
  ["ui_tick"], v="tl_ren_window", win={"kind": "info", "title": "TRAP SET",
                                       "rows": ["Bait: 1 lamp", "Doors: 2", "Keeper: 1"]})
L("Ren", "I only need one of them.", "cold", v="tl_ren_window")
