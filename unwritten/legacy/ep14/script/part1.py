# UNWRITTEN Ep. 14 — part 1 (days 81–87: Maximum, zero, the first co-author, the old man, the thief). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: everyone in one room", "archive", "tension_pulse")
L("Kai_inner", "Day ninety-five. The last page of the deepest chapter. A throne room made of every draft the Author ever threw away.", "quiet",
  ["paper_rustle", "wind"], "ink_throne | kai:serious closeup flags4")
L("Kai_inner", "Everyone I love was standing behind me. Which, for the record, was the opposite of the plan.", "dry",
  [], "ink_throne | lucien:determined closeup flags1")
L("HollowKing", "Welcome, little butler. You brought the whole book. How generous. I only need one of them.", "threat",
  ["sub_drop"], "ink_throne_red | king:smirk closeup | red_light")
L("Kai", "Funny. I brought them so you'd get none.", "smirk", [], "ink_throne_red | kai:smirk closeup flags4")
L("HollowKing", "The chapter requires a sacrifice. It always has. Ask your prince. He's read his lines.", "threat",
  [], "ink_throne_red | king:calm closeup | red_light")
L("Kai_inner", "Lucien stepped forward. One step. Exactly like the book said he would.", "dread",
  ["heartbeat", "footsteps_slow"], "ink_throne_red | lucien:serious closeup flags1 | red_light")
L("System", "Level forty-nine. Experience gained: zero. World collapse in six days.", "cold", ["system_chime", "glitch"],
  "ink_throne_red | ui:collapse 6")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Fourteen days earlier.", "calm", ["page_turn"], "page_turn | title:FOURTEEN DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_max", "Day 81: Maximum", "manor_day", "tension_pulse")
L("Kai_inner", "Day eighty-one. I woke up at six. By seven, it was raining. By seven fifteen, it was autumn.", "dread",
  ["wind"], "garden_day | kai:shock closeup flags19")
L("Kai_inner", "Seren had warned me. After eighty-one, the chapters stop waiting. I hadn't understood she meant the weather.", "deadpan",
  [], "corridor_night | kai:deadpan closeup flags19")
L("Kai_inner", "Elsa poured me tea. By the time it reached my mouth, it was cold. She looked at it like it had betrayed her personally.", "deadpan",
  ["comedic_sting"], "kitchen | elsa:suspicious closeup")
L("Elsa", "I've boiled water in this kitchen for twenty years. It has never once dared to do that.", "angry",
  [], "kitchen | elsa:angry closeup")
L("Kai_inner", "Breakfast took four minutes. A whole chapter fit inside it. Somebody's cousin got engaged. I never found out whose.", "deadpan",
  [], "kitchen | kai:deadpan closeup flags19")
L("System", "Chapter eighty-one complete. Chapter eighty-two begins.", "cold", ["system_chime"], "kitchen | ui:level 42")
L("Kai", "It's eight in the morning.", "deadpan", [], "kitchen | kai:deadpan closeup flags19")
L("System", "Difficulty: Maximum. Death flags added overnight: five.", "cold", ["glitch", "sub_drop"], "system_world | ui:flags 24")
L("Kai_inner", "Twenty-four. I'd spent ten days getting rid of four, and the book gave me five back before breakfast.", "dread",
  ["heartbeat"], "kitchen | kai:shock closeup flags24")
L("Kai_inner", "Then the bell rang. Not the dinner bell. The other one. The one Corvin installed after the Hollows climbed the Academy walls.", "panic",
  ["bell_distant", "impact"], "garden_day | kai:panic closeup flags24 | speed_lines")
L("Kai_inner", "In the book, the Hollows come back on day one hundred and six. It was day eighty-one. Nine in the morning.", "panic",
  ["footsteps_run"], "garden_day | kai:shock closeup flags24")
L("Kai_inner", "Four of them, coming through the hedge like someone had crossed out the garden. Elsa got there first. Elsa always gets there first.", "tense",
  ["blade_draw"], "garden_day | elsa:determined closeup")
L("Kai_inner", "I swept one into the fountain with a broom. Hal took two. Elsa took the last one with a frying pan she had apparently been carrying all morning.", "smirk",
  ["impact", "blade_swing", "impact_big"], "garden_day | hal:determined closeup | impact_frame")
L("System", "Enemy defeated. Experience gained: zero.", "cold", ["system_chime"], "garden_day | ui:exp")
L("Kai", "Zero? I hit it with a broom. Into a fountain. That's at least a three.", "angry",
  [], "garden_day | kai:angry closeup flags24")
L("System", "Difficulty: Maximum. Experience gain: zero.", "cold", ["glitch"], "system_world | ui:exp")
L("Kai_inner", "So that was Maximum. The story ran twice as fast. The monsters came three weeks early. And I'd stopped growing.", "dread",
  [], "garden_day | kai:serious closeup flags24")

# ---------------------------------------------------------------------------
scene("s03_plan", "Day 81: the raid, as written", "manor_night", "investigation")
L("Kai_inner", "That night, everyone came to the study. Seren had pinned a map on the blackboard, over my homework.", "calm",
  ["door_creak", "footsteps"], "study | seren:serious closeup")
L("Seren", "Here's the book. Day ninety-five. The Hollow King opens his door at the bottom of the Archive. The Unwritten Chapter.", "serious",
  [], "study | seren:serious closeup")
L("Seren", "Everything the Author ever deleted goes down there. Every crossed-out page. Every hero she gave up on. That's where the Hollows come from.", "dread",
  [], "page_bridge | seren:serious closeup | red_light")
L("Corvin", "And the King?", "serious", [], "study | corvin:serious closeup")
L("Seren", "Nobody knows what he is. The book never says. It just says one line.", "dread",
  [], "study | seren:serious closeup")
L("Kai_inner", "She wrote it on the board. Not underlined. Seren doesn't underline the bad ones. She just lets them sit there.", "quiet",
  ["quill"], "letter | text:LUCIEN GOES ALONE.")
L("Seren", "Lucien goes alone. He goes down, he burns the King, and he doesn't come back. Chapter ninety-five. The end of part two.", "quiet",
  [], "study | seren:sad closeup")
L("Lucien", "To be fair, that's a very good ending for me. I'm admired by all. Very tragic. Excellent hair, presumably.", "smirk",
  [], "study | lucien:smirk closeup flags1")
L("Elsa", "Your Highness. If you make one more joke about dying in my presence, I will make it come true myself.", "cold",
  [], "study | elsa:angry closeup")
L("Kai", "It's a who-does-what. Who, Lucien. Does, goes. What, alone. We don't fight it. We give it somewhere better to go.", "determined",
  [], "study | kai:determined closeup flags24")
L("Kai", "Lucien doesn't go alone. Everybody goes.", "determined", [], "study | kai:determined closeup flags24 | gold_light")
L("Hal", "Good. I'm old. I'd hate to miss the last good fight because I was napping.", "smirk",
  [], "study | hal:smirk closeup")
L("Rook", "I go where Pip goes. Pip goes wherever she's told not to. So, yes.", "smirk", [], "study | rook:smirk closeup")
L("Pip", "I'm bringing the goat.", "smirk", ["comedic_sting"], "study | pip:smirk closeup")
L("Corvin", "Nobody is bringing the goat.", "deadpan", [], "study | corvin:deadpan closeup")
L("Kai_inner", "Then Seren went quiet. She does that before she says the thing she's been holding all evening.", "tense",
  [], "study | seren:serious closeup")
L("Seren", "There's a door, Kai. Into the Unwritten Chapter. Vesper says it only opens for a level forty-nine.", "serious",
  [], "study | seren:serious closeup")
L("Seren", "You're forty-two. And you just found out the book stopped paying you.", "dread",
  ["sub_drop"], "study | seren:serious closeup | red_light")
L("System", "Level forty-two. Experience to next level: infinite.", "cold", ["system_chime", "glitch"], "study | ui:level 42")
L("Kai_inner", "Seven levels. Fourteen days. Zero experience. I'd been bad at maths in two worlds. This one didn't need a calculator.", "dread",
  [], "study | kai:serious closeup flags24")

# ---------------------------------------------------------------------------
scene("s04_zero", "Days 82–83: grinding for nothing", "garden_day", "light_ostinato")
L("Kai_inner", "So I did what every reader yells at the hero to do. I grinded.", "determined",
  ["blade_draw"], "training_yard | kai:determined closeup flags24")
L("Kai_inner", "Day eighty-two. Three hundred sword swings with Hal. Forty Hollows at the north wall. One argument with a goose.", "determined",
  ["blade_swing", "impact", "blade_swing"], "training_yard | hal:serious closeup | speed_lines")
L("System", "Experience gained: zero.", "cold", ["system_chime"], "training_yard | ui:exp")
L("Kai_inner", "Day eighty-three. I read every book in the library that had the word strength in the title. One of them was a cookbook.", "deadpan",
  ["page_turn"], "library | kai:deadpan closeup flags24")
L("System", "Experience gained: zero.", "cold", ["system_chime"], "library | ui:exp")
L("Kai_inner", "I tried writing it. Kai gains a level. Who, Kai. Does, gains. What, a level. Perfect grammar.", "determined",
  ["quill"], "quill_write | text:Kai gains a level.")
L("Kai_inner", "The ink slid off the paper like the page was embarrassed for me.", "deadpan",
  ["comedic_sting"], "library | kai:shock closeup flags24")
L("Pip", "Have you tried being less bad?", "smirk", [], "training_yard | pip:smirk closeup")
L("Kai", "Thank you, Pip. Very helpful. Go and steal something.", "deadpan", [], "training_yard | kai:deadpan closeup flags24")
L("Pip", "I already did. It was your lunch. You're welcome.", "smirk", [], "training_yard | pip:smirk closeup")
L("Kai_inner", "That night I sat on the kitchen floor with the quill and the most useless skill in two worlds.", "quiet",
  ["clock"], "kitchen | kai:sad closeup flags24")
L("Kai_inner", "Eleven days left. And the only thing growing in this house was the number above my head.", "quiet",
  [], "kitchen | kai:sad closeup flags24")

# ---------------------------------------------------------------------------
scene("s05_elsa", "Day 84: the first co-author", "manor_night", "resolve")
L("Kai_inner", "Elsa found me there at midnight. She stepped over me like a piece of furniture she'd learned to tolerate.", "calm",
  ["footsteps"], "kitchen | elsa:deadpan closeup")
L("Elsa", "You've been writing on my kitchen floor for a week. Explain the quill. Short version. I have bread rising.", "dry",
  [], "kitchen | elsa:serious closeup")
L("Kai", "Small sentences. True ones. Who does what. If it's true enough, the story listens.", "quiet",
  [], "kitchen | kai:calm closeup flags24")
L("Elsa", "That's it? That's what you've been doing to my staff? Writing them little notes?", "suspicious",
  [], "kitchen | elsa:suspicious closeup")
L("Kai", "You slept eight hours that night. Remember? You thought it was the tea.", "smirk",
  [], "kitchen | kai:smirk closeup flags24")
L("Kai_inner", "She went very still. Then she held out her hand. Not for the cup. For the quill.", "quiet",
  ["magic_hum"], "kitchen | elsa:serious closeup")
L("Elsa", "Who does what. Fine. I've run a manor for twenty years. I can manage three words.", "dry",
  [], "kitchen | elsa:determined closeup")
L("Kai_inner", "She wrote in a maid's hand. Neat. Small. Every letter standing straight, like it was waiting to be inspected.", "warm",
  ["quill"], "quill_write | text:Kai sleeps tonight.")
L("Kai", "Elsa, that's not how it, it doesn't work if someone else...", "nervous", [], "kitchen | kai:shock closeup flags24")
L("System", "Sentence about you. Written by another hand. Co-author bonus.", "cold",
  ["system_chime", "magic_flare"], "kitchen | ui:level 43 | gold_light")
L("System", "Level forty-three. Death flags removed: three.", "cold", ["system_chime"], "kitchen | ui:flags 21 | levelup")
L("Kai_inner", "Level forty-three. Experience gained: zero. And a maid had just levelled me up with my own pen.", "awed",
  [], "kitchen | kai:shock closeup flags21 | gold_light")
L("Elsa", "Well. Don't stand there gawping. You heard the sentence. Bed.", "dry", [], "kitchen | elsa:smirk closeup")
L("Kai_inner", "I slept eight hours. Of course I did. Nobody argues with Elsa. Not even a book.", "warm",
  [], "servant_room | kai:calm closeup flags21 | gold_light")

# ---------------------------------------------------------------------------
scene("s06_rule", "Day 85: the rule", "manor_day", "investigation")
L("Seren", "Of course. Of course it's that. I'm such an idiot. It's in the book. It was in the book the whole time.", "shock",
  ["page_turn"], "study | seren:shock closeup")
L("Seren", "At Maximum, the hero stops growing. Everyone thinks that's a curse. It isn't. It's a handover.", "serious",
  [], "study | seren:serious closeup")
L("Seren", "He stops getting stronger by himself. From then on, the people around him write him.", "warm",
  [], "study | seren:warm closeup | gold_light")
L("Kai", "So I just, ask? Excuse me, could you write something nice about me, I'm trying to get into a monster's house?", "nervous",
  [], "study | kai:nervous closeup flags21")
L("Seren", "No. That's the catch. It has to be true. And they have to mean it with their life. If you ask, it's a favour. Favours don't count.", "serious",
  [], "study | seren:serious closeup")
L("Kai_inner", "So I couldn't ask. Six more levels, and the only way to get them was to not ask anyone for anything.", "quiet",
  [], "study | kai:serious closeup flags21")
L("Kai_inner", "I'd been a butler for eighty-five days. I'd never been so bad at a job.", "deadpan",
  [], "study | kai:deadpan closeup flags21")
L("System", "World collapse in sixteen days.", "cold", ["system_chime"], "study | ui:collapse 16")

# ---------------------------------------------------------------------------
scene("s07_hal", "Day 86: the last student", "garden_day", "light_ostinato")
L("Kai_inner", "Day eighty-six. Hal had me on the yard at dawn. He didn't care about levels. He cared about my left foot, which he called a tragedy.", "calm",
  ["blade_swing", "wind"], "training_yard | hal:serious closeup")
L("Hal", "Again. Your foot is lying to your sword. A sword can always tell.", "serious",
  ["blade_swing"], "training_yard | hal:serious closeup")
L("Kai_inner", "On the hundredth swing, he lowered his blade and sat down on the fence. Slowly. Like it cost him something.", "quiet",
  ["blade_lower"], "training_yard | hal:calm closeup")
L("Hal", "Six hundred and twelve students, boy. Princes. Generals. One very rude duke.", "calm",
  [], "training_yard | hal:calm closeup")
L("Hal", "And I never wrote a word about any of them. Not a letter. Not a line. I thought the sword would remember for me.", "sad",
  [], "training_yard | hal:sad closeup")
L("Kai_inner", "He didn't ask for the quill. He just held out his hand, the same way he holds out a hand for a sword that isn't his yet.", "warm",
  ["magic_hum"], "training_yard | kai:calm closeup flags21")
L("Kai_inner", "His letters were huge and shaky. The kind of handwriting that's been holding a sword for sixty years.", "warm",
  ["quill"], "quill_write | text:Kai is my last student.")
L("System", "Co-author bonus. Level forty-four. Death flags removed: three.", "cold",
  ["system_chime", "magic_flare"], "training_yard | ui:level 44 | gold_light | levelup")
L("Kai", "Last? Hal, you've got years. You've got, at least, the rest of this book.", "nervous",
  [], "training_yard | kai:nervous closeup flags18")
L("Hal", "I didn't say last because I'm dying, boy. I said last because nobody comes after you. You're the one I finish on.", "warm",
  [], "training_yard | hal:smile closeup | gold_light")
L("Hal", "Now. Your left foot. Again.", "dry", ["blade_swing"], "training_yard | hal:smirk closeup")

# ---------------------------------------------------------------------------
scene("s08_rook", "Day 87: the thief and the whisper", "manor_night", "dark_pad")
L("Kai_inner", "Day eighty-seven. I found Rook on the roof at night. Not with Pip. Alone. Rook is never alone on purpose.", "tense",
  ["wind"], "rooftop_night | rook:serious closeup")
L("Rook", "One of them talked to me again. At the north wall. The tall one. With the paper crown.", "quiet",
  [], "rooftop_night | rook:serious closeup")
L("Kai_inner", "Chapter three hundred. The chapter where Rook opens a door for the enemy. I'd been waiting for this conversation for eighty-seven days.", "dread",
  ["heartbeat"], "rooftop_night | kai:serious closeup flags18 | red_light")
L("Rook", "He said if I open the door from the inside, Pip gets a future. A real one. Written down. Not just lucky.", "quiet",
  [], "rooftop_night | rook:sad closeup")
L("Kai", "And?", "quiet", [], "rooftop_night | kai:calm closeup flags18")
L("Rook", "And I told him I already have someone writing her a future. He's terrible at it. His esses lean right.", "smirk",
  [], "rooftop_night | rook:smirk closeup")
L("Kai_inner", "He took the quill out of my pocket. I didn't notice. I never notice. That's sort of his whole thing.", "smirk",
  ["comedic_sting"], "rooftop_night | kai:shock closeup flags18")
L("Kai_inner", "He wrote it fast, like he was afraid he'd change his mind. He didn't change his mind.", "warm",
  ["quill"], "quill_write | text:Kai is family.")
L("System", "Co-author bonus. Level forty-five.", "cold", ["system_chime", "magic_flare"], "rooftop_night | ui:level 45 | gold_light | levelup")
L("Kai_inner", "Then a small voice from the chimney. Pip had been there the whole time. Pip is always there the whole time.", "smirk",
  [], "rooftop_night | pip:smirk closeup")
L("Pip", "My turn. Give it.", "smirk", [], "rooftop_night | pip:smirk closeup")
L("Kai_inner", "Pip wrote with her tongue sticking out. Big letters. Every single one of them true.", "warm",
  ["quill"], "quill_write | text:Kai owes me silver.")
L("System", "Sentence verified. True. Co-author bonus. Level forty-six. Death flags removed: four.", "cold",
  ["system_chime", "magic_flare"], "rooftop_night | ui:level 46 | gold_light | levelup")
L("Kai", "That doesn't count. That's not even about me. That's about your money.", "angry",
  [], "rooftop_night | kai:angry closeup flags14")
L("Pip", "It counted. The book says you owe me. So you have to live long enough to pay.", "smile",
  [], "rooftop_night | pip:smile closeup | gold_light")
L("Kai_inner", "Forty-six. Fourteen flags. And a twelve-year-old had found a loophole in the laws of narrative that Seren had missed.", "warm",
  [], "rooftop_night | kai:smile closeup flags14 | gold_light")
