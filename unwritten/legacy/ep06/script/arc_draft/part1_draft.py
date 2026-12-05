# UNWRITTEN Ep. 6 — part 1 (scenes 1–7). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: difficulty rising", "archive", "tension_pulse")
L("System", "Warning. Difficulty increased.", "cold", ["system_chime", "impact_big"], "difficulty | text:HARD")
L("System", "Difficulty increased.", "cold", ["impact_big", "glitch"], "difficulty | text:NIGHTMARE")
L("System", "Difficulty increased.", "glitch", ["impact_big", "glitch", "sub_drop"], "difficulty | text:HELL")
L("System", "Difficulty: maximum.", "glitch", ["impact_big", "glitch", "riser_short"], "difficulty | text:MAXIMUM")
L("Kai_inner", "Thirty days ago, I asked the System for one quiet week.", "deadpan", [],
  "system_world | kai:deadpan closeup")
L("Kai", "This is the opposite of a quiet week.", "panic", ["silence", "impact"],
  "system_world | kai:shock closeup | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "Let me tell you how a butler at level six ended up racing the end of the world.", "dry",
  ["whoosh", "page_turn"], "page_turn | title:THIRTY DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_quiet", "One quiet week", "garden_day", "light_ostinato")
L("Kai_inner", "One week after the Hollow attack, the Academy finally felt normal. Almost.", "calm",
  ["birds"], "academy | wide")
L("Kai_inner", "Aria made the whole party run laps at dawn. Rook bet against himself and lost.", "smirk",
  ["footsteps_run"], "training_yard | aria:smirk")
L("Rook", "I bet I'd finish last. I finished last. Technically, I won. Pay me.", "smirk", [],
  "training_yard | rook:smirk")
L("Aria", "Technically, you owe me forty laps.", "dry", [], "training_yard | aria:smirk closeup")
L("Kai_inner", "Finn brought breakfast. Dorian complained about breakfast. Then ate three breakfasts.", "smirk",
  ["cutlery"], "training_yard | finn:smile | dorian:smirk")
L("Kai_inner", "Lucien had a jam stain on his sleeve again. I'd stopped pointing it out. It felt like a tradition now.", "warm",
  [], "training_yard | lucien:smile")
L("Kai_inner", "And me? Margin Writer. Level six. The weakest member of the strongest party in the Academy.", "deadpan",
  ["ui_tick"], "training_yard | kai:deadpan | ui:level 6 cyan")
L("Seren", "Kai. You look relaxed. It's suspicious. Stop it.", "dry", [], "training_yard | seren:smirk")
L("Kai", "I'm allowed to be relaxed. The Hollows are gone. Nobody's tried to kill me in a whole week.", "smile",
  [], "training_yard | kai:smile")
L("Kai_inner", "Which was true. For the first time in my second life, I'd slept eight hours. Twice.", "smile",
  [], "training_yard | kai:smile closeup")
L("Seren", "That's exactly the kind of line that gets a character killed.", "serious", [],
  "training_yard | seren:serious closeup")
L("Kai_inner", "She was right. Every reader knows that line. And the story heard it too.", "tense",
  ["sub_drop"], "kai:closeup")
L("Kai_inner", "The sky went quiet. The birds stopped. Every bell in the city rang at once.", "dread",
  ["bell_distant", "silence"], "academy | wide | cracks")
L("System", "Attention, all characters. Plot deviation has exceeded safe limits.", "glitch",
  ["system_chime", "glitch", "impact_big"], "academy | ui:event red")
L("Kai_inner", "All characters. Not just me. For the first time, everyone could see the System.", "awed",
  [], "training_yard | aria:shock | rook:shock")
L("Finn", "Kai? Why is the sky talking? Is that normal? Tell me that's normal.", "panic", [],
  "training_yard | finn:shock")

# ---------------------------------------------------------------------------
scene("s03_difficulty", "The rules change", "archive", "tension_pulse")
L("System", "The story has detected forty-seven unauthorized changes. To restore balance, difficulty will rise.", "cold",
  ["system_chime", "riser_short"], "system_world | ui:event red")
L("System", "Difficulty increased to: hard.", "cold", ["impact_big"], "difficulty | text:HARD")
L("System", "Difficulty will increase again every few days. Final difficulty: maximum.", "cold",
  ["ui_tick_down"], "difficulty | text:HARD")
L("Kai_inner", "In games, difficulty is a setting. You pick it. Here, the story picked it for us.", "tense",
  [], "kai:tense closeup")
L("System", "Chapter three hundred ninety-nine ends in thirty days. There is no chapter four hundred.", "cold",
  ["system_chime", "sub_drop"], "system_world | ui:collapse 30")
L("System", "When the story ends, the world collapses.", "glitch", ["glitch", "impact_big"],
  "system_world | ui:collapse 30 | cracks")
L("Kai_inner", "Seren and I had known. The Footnotes told us. But hearing it from the sky made it real.", "dread",
  [], "training_yard | seren:serious")
L("System", "To survive the collapse, the Co-Author must reach level fifty.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:level 6 to 50 gold")
L("Kai", "Level fifty. I'm level six. I got level six from jam!", "panic", ["comedic_sting"],
  "training_yard | kai:shock closeup")
L("Rook", "Forty-four levels in thirty days. Those are terrible odds. I love terrible odds.", "smirk", [],
  "training_yard | rook:smirk")
L("Aria", "And if he doesn't make it?", "serious", [], "training_yard | aria:serious")
L("System", "Then no one will be left to write the margins. All characters will end with the story.", "cold",
  ["sub_drop"], "system_world | ui:collapse 30 | red_letters")
L("Kai_inner", "Nobody said anything for a long moment. Even Dorian.", "quiet", [], "training_yard | wide")
L("Lucien", "Then it's simple. We get you to level fifty.", "determined", ["magic_flare"],
  "training_yard | lucien:determined closeup | blue_flame")
L("Kai_inner", "He said it like it was a breakfast plan. Like the end of the world was a scheduling problem.", "warm",
  [], "training_yard | kai:calm")
L("System", "New rule. Co-op quests with main characters grant ten times experience.", "cold",
  ["system_chime"], "system_world | ui:quest gold")
L("Kai_inner", "Co-op quests. So I couldn't do this alone. I'd have to level up with them. Through them.", "thoughtful",
  [], "kai:closeup | rim_light cyan")

# ---------------------------------------------------------------------------
scene("s03b_author", "A message to the Author", "manor_night", "dark_pad")
L("Kai_inner", "Before anything else, I tried the obvious thing. I asked the Author for help.", "calm",
  ["keyboard"], "servant_room | kai:calm")
L("Kai_inner", "My phone was still at two percent. It had been at two percent for four episodes. I'd stopped asking why.", "deadpan",
  [], "servant_room | kai:deadpan")
L("Kai_inner", "I opened Crown of Ash. Chapter three hundred ninety-nine. And I wrote in the margin. A comment.", "thoughtful",
  ["keyboard"], "phone_comment | ch399")
L("Kai_inner", "Seconds later, a tiny word appeared under it.", "tense", ["ui_tick"],
  "phone_comment | ch399 | author_reply | text:Seen.")
L("Kai", "Seen? Just seen? The end of the world, and the Author left me on read?", "panic", ["comedic_sting"],
  "servant_room | kai:shock closeup")
L("Kai_inner", "Then, nothing. No reply. No new chapter. The phone stayed at two percent, like it was holding its breath.", "quiet",
  [], "servant_room | kai:calm")
L("Kai_inner", "In episode four, I learned the Author was just a person. A tired, sad person who stopped writing.", "quiet",
  [], "kai:closeup")
L("Kai_inner", "You can't force a tired person to finish a story. But maybe you can show them it's worth finishing.", "thoughtful",
  [], "kai:closeup | rim_light cyan")
L("Kai_inner", "So I closed the phone. If the Author wouldn't write chapter four hundred, we'd have to earn it.", "determined",
  [], "servant_room | kai:determined")

# ---------------------------------------------------------------------------
scene("s04_plan", "The training schedule", "manor_day", "investigation")
L("Kai_inner", "That night, the party took over Headmaster Corvin's office. He let us. Mostly.", "calm",
  ["door_creak"], "academy_hall | corvin:calm")
L("Corvin", "Please do not put your boots on the Library of Roles, Mister Rook.", "dry", [],
  "academy_hall | corvin:closeup")
L("Seren", "Okay. I made a schedule. Thirty days. Four teachers. One butler.", "serious", ["paper_rustle"],
  "academy_hall | seren:serious")
L("Seren", "Days one to five. Aria. The labyrinth under the Academy. Combat basics.", "serious", [],
  "academy_hall | seren:serious closeup")
L("Aria", "I'll make him dangerous. Or at least less embarrassing.", "smirk", [], "academy_hall | aria:smirk")
L("Seren", "Days six to twelve. The north. Duke Varn's war camp.", "serious", [],
  "academy_hall | seren:serious")
L("Kai", "The villain's boot camp. Of course. Why not.", "deadpan", [], "academy_hall | kai:deadpan")
L("Seren", "Days thirteen to twenty. Lucien and Rook. The Tower of Drafts.", "serious", [],
  "academy_hall | seren:serious")
L("Corvin", "The Tower of Drafts is where the Author's deleted pages fall. Nobody who enters comes back the same.", "serious",
  ["magic_hum"], "academy_hall | corvin:closeup")
L("Rook", "So we come back different. Better hair, maybe.", "smirk", [], "academy_hall | rook:smirk")
L("Seren", "Days twenty-one to twenty-six. Me and the Headmaster. Your skills. Margin Writer is useless if you can't write.", "serious",
  [], "academy_hall | seren:serious")
L("Seren", "And the last four days, all of us. A full party raid. Whatever the story throws at us.", "determined",
  [], "academy_hall | seren:determined closeup")
L("Elsa", "I'm coming to every single one of them.", "dry", [], "academy_hall | elsa:serious")
L("Kai", "Elsa, you don't have to.", "calm", [], "academy_hall | kai:calm")
L("Elsa", "Somebody has to make sure you eat. And sleep. And don't die. Those are separate jobs.", "dry",
  [], "academy_hall | elsa:smirk closeup")
L("Finn", "I'll carry the snacks! Dorian, you'll carry me when I get tired!", "smile", [],
  "academy_hall | finn:smile")
L("Dorian", "Absolutely not. Fine. Once.", "dry", [], "academy_hall | dorian:smirk")
L("Kai_inner", "I looked at all of them. Six months ago, I was a background butler with no name.", "warm",
  [], "kai:closeup")
L("Kai_inner", "Now I had a schedule written by a princess, signed by a future emperor, and guarded by a maid.", "warm",
  [], "academy_hall | wide")
L("Kai", "Okay. Day one. Let's get me to level fifty before the world ends.", "determined", ["magic_flare"],
  "academy_hall | kai:determined")

# ---------------------------------------------------------------------------
scene("s05_aria", "Days 1–5: the labyrinth", "archive", "climax")
L("Kai_inner", "Day one. The labyrinth under the Academy. Built three hundred years ago to train knights.", "calm",
  ["footsteps", "wind"], "dungeon | aria:serious")
L("Aria", "Rule one. Never fight fair. Rule two. Never fight alone. Rule three. Watch my feet, not my sword.", "serious",
  ["blade_draw"], "dungeon | aria:serious closeup")
L("Kai", "Why your feet?", "curious", [], "dungeon | kai:calm")
L("Aria", "Because swords lie. Feet tell you where people are going.", "serious", [],
  "dungeon | aria:smirk")
L("Kai_inner", "The first floor had rats. Big ones. Hard mode big. Rats with armor.", "deadpan", ["impact_soft"],
  "dungeon | kai:shock")
L("Kai_inner", "Floor four had a trap every three steps. Arrows. Spikes. A rolling boulder, because of course.", "deadpan",
  ["crash", "footsteps_run"], "dungeon | kai:shock | speed_lines")
L("Aria", "Feet, Kai! Watch the floor, not the boulder!", "shout", [], "dungeon | aria:shout")
L("Kai_inner", "The stones with traps were a tiny bit cleaner than the others. Somebody had stepped around them for three centuries.", "awed",
  [], "dungeon | kai:calm closeup")
L("Kai", "Clean stones are traps! Walk on the dirty ones!", "shout", [], "dungeon | kai:shout")
L("Aria", "...That's actually smart. Don't let it go to your head.", "smirk", [], "dungeon | aria:smirk closeup")
L("Kai_inner", "Aria cut through them like reading a sentence. One, two, three. Period.", "awed",
  ["blade_swing", "blade_swing", "impact"], "dungeon | aria:determined | speed_lines")
L("Aria", "Your turn. Margin note. Use it.", "serious", [], "dungeon | aria:serious")
L("Kai_inner", "A margin note adds one small truth to a scene. So I wrote one. The floor here is wet.", "thoughtful",
  ["quill"], "quill_write | text:The floor here is wet.")
L("Kai_inner", "Three armored rats charged. All three slipped. They slid past me into a wall like bowling pins.", "smirk",
  ["impact", "impact", "comedic_sting"], "dungeon | kai:smirk | speed_lines")
L("System", "Co-op quest progress. Experience gained. Level up.", "cold", ["system_chime", "impact_big"],
  "dungeon | levelup | ui:level 6 to 8 gold")
L("Aria", "...That was not combat. That was cheating.", "dry", [], "dungeon | aria:smirk closeup")
L("Kai", "Rule one. Never fight fair.", "smirk", [], "dungeon | kai:smirk")
L("Kai_inner", "Day two. Hard mode didn't stay in the labyrinth. It followed us home.", "deadpan",
  ["door_creak"], "dining_hall | wide")
L("Kai_inner", "The stairs to the dormitory had doubled. Not in a magic way. There were just twice as many stairs.", "deadpan",
  ["footsteps", "footsteps"], "stairs_shadow | kai:pain")
L("Kai_inner", "Breakfast fought back. Finn's egg rolled off the plate, across the table, and out the window.", "smirk",
  ["comedic_sting"], "dining_hall | finn:shock")
L("Finn", "Hard mode eggs! Kai, this is a crisis!", "panic", [], "dining_hall | finn:shock closeup")
L("Dorian", "My chair has a death flag. A chair. Look at it.", "angry", ["comedic_sting"],
  "dining_hall | dorian:angry")
L("Kai_inner", "It did. One tiny red flag. The chair broke ten seconds later. Dorian took it personally.", "deadpan",
  ["crash"], "dining_hall | dorian:pain")
L("Corvin", "Classes will continue as normal. Exams are now on hard mode. Please do not cry in the hallways.", "dry",
  ["bell_distant"], "academy_hall | corvin:smirk")
L("Kai_inner", "Even the headmaster's jokes felt harder. We laughed anyway. Laughing felt like a co-op quest too.", "warm",
  [], "dining_hall | wide")
L("Kai_inner", "Day three. Floor nine. A stone golem the size of a carriage. Aria went quiet. I'd never seen her quiet.", "tense",
  ["footsteps_slow", "impact_big"], "dungeon | aria:tense")
L("Aria", "In my family, you don't run. My father told me that every morning. Even on my birthday.", "quiet",
  [], "dungeon | aria:serious closeup")
L("Kai", "Your father isn't here. I am. And I'm extremely good at running.", "smile", [],
  "dungeon | kai:smile")
L("Kai_inner", "So we ran. Up the walls. Around the pillars. Until the golem tied itself in a knot.", "smirk",
  ["footsteps_run", "crash"], "dungeon | aria:smile | speed_lines")
L("Kai_inner", "Then Aria jumped off my shoulders, flipped once, and split it in half.", "awed",
  ["whoosh", "blade_swing", "impact_big"], "dungeon | aria:shout | impact_frame")
L("Aria", "I ran. And then I won. My father would hate that.", "smile", [], "dungeon | aria:smile")
L("Aria", "I think I love it.", "smile", [], "dungeon | aria:smile closeup")
L("Kai_inner", "That night we sat at the bottom of the stairs, too tired to climb all twice-as-many of them.", "calm",
  ["wind"], "dungeon | aria:calm")
L("Aria", "Butler. After my father canceled the wedding, he wrote me a letter. Do you want to know what it said?", "quiet",
  [], "dungeon | aria:calm closeup")
L("Kai", "Only if you want to tell me.", "calm", [], "dungeon | kai:calm")
L("Aria", "Train the butler well. He's the only one who made you laugh this year.", "smile", [],
  "dungeon | aria:smile closeup")
L("Kai_inner", "The knight commander. The scariest man in the kingdom. Asking his daughter to keep me alive.", "warm",
  [], "kai:closeup")
L("Aria", "So I will. Don't make my father wrong. He hates being wrong even more than I do.", "smirk",
  [], "dungeon | aria:smirk")
L("System", "Bond with Aria deepened. Level up.", "cold", ["system_chime", "magic_flare"],
  "dungeon | levelup | ui:level 8 to 11 gold")
L("Kai_inner", "Day five. Floor twenty. The bottom. A door with a sword carved on it. And a message.", "awed",
  ["door_creak"], "dungeon | wide")
L("Aria", "Only those who trust a partner may pass. Fine. Kai. Close your eyes.", "serious", [],
  "dungeon | aria:serious")
L("Kai_inner", "I closed them. She led me through a room full of blades by my hand. Not one cut.", "quiet",
  ["blade_ring"], "dungeon | kai:calm closeup")
L("System", "Labyrinth cleared. Level up. Kai is now level twelve.", "cold", ["system_chime", "impact_big"],
  "dungeon | levelup | ui:level 11 to 12 gold")
L("Kai_inner", "Five days. Six levels. Thirty-eight to go. And then the sky spoke again.", "tense",
  ["sub_drop"], "kai:tense closeup")

# ---------------------------------------------------------------------------
scene("s06_nightmare", "Day 6: nightmare", "manor_night", "dark_pad")
L("System", "Difficulty increased to: nightmare.", "glitch", ["impact_big", "glitch"], "difficulty | text:NIGHTMARE")
L("System", "Enemies strengthened tenfold. Death flags are now visible.", "cold", ["system_chime", "sub_drop"],
  "system_world | ui:flags 1 red")
L("Kai_inner", "Visible. I looked at my friends. Above every head, a small red flag. Fluttering.", "dread",
  ["wind"], "academy | lucien:tense | aria:tense")
L("Kai_inner", "Lucien had three. Aria had two. Rook had four. Rook always had more than everyone.", "dread",
  [], "academy | rook:tense")
L("Rook", "Four? Only four? I'm a little insulted.", "smirk", [], "academy | rook:smirk closeup")
L("Kai_inner", "That evening, a Hollow climbed the Academy wall. Just one. Nightmare mode one.", "tense",
  ["paper_rustle", "glitch"], "academy | hollow:closeup")
L("Kai_inner", "It moved faster than Aria. It went straight for Finn.", "panic", ["whoosh", "impact"],
  "academy | finn:shock")
L("Kai_inner", "Finn's flag turned from red to black. I'd read enough books to know what black meant.", "panic",
  ["heartbeat_fast"], "academy | finn:shock closeup")
L("Kai", "Margin note! Finn ducks!", "shout", ["quill", "magic_flare"], "quill_write | text:Finn ducks.")
L("Kai_inner", "He ducked. The claw missed his head by one finger. Elsa's broom did the rest.", "awed",
  ["whoosh", "impact_big"], "academy | elsa:angry | speed_lines")
L("Elsa", "Nobody touches the snack boy.", "angry", ["impact"], "academy | elsa:angry closeup")
L("Kai_inner", "Finn's flag went back to red. Then it was gone. I sat down on the stone. My hands wouldn't stop.", "quiet",
  [], "academy | kai:tense")
L("Finn", "Kai. You saved me. With a sentence. That's the coolest thing that's ever happened to me.", "smile",
  [], "academy | finn:smile")
L("Kai_inner", "It was one margin note. One small truth. And it only worked because I was fast enough.", "quiet",
  [], "kai:closeup")
L("Kai_inner", "Next time, I might not be. I needed levels. More than I needed sleep.", "determined",
  [], "kai:determined closeup")
L("Kai_inner", "So I stopped sleeping. Every night, I went to the training yard and swung a sword at a dummy.", "tense",
  ["blade_swing", "blade_swing"], "training_yard | kai:determined")
L("Kai_inner", "Experience gained: zero. Every night. The System was very consistent about that.", "deadpan",
  ["ui_tick_down"], "training_yard | ui:exp zero red")
L("Kai_inner", "On the third night, Elsa was waiting for me. Sitting on the dummy. Holding a cup of tea.", "calm",
  [], "training_yard | elsa:serious")
L("Elsa", "You can't level up alone, Kai. The sky said so. Out loud. To everyone.", "dry", [],
  "training_yard | elsa:serious closeup")
L("Kai", "I know. I just don't know how to stop being scared.", "quiet", [], "training_yard | kai:calm")
L("Elsa", "You don't stop. You drink the tea. And then you go to bed. And then tomorrow, you go north.", "warm",
  [], "training_yard | elsa:smirk")
L("Kai_inner", "I drank the tea. It was terrible. Elsa had learned to make tea from Lucien's jam recipe, I think.", "smirk",
  [], "training_yard | kai:smirk")

# ---------------------------------------------------------------------------
scene("s07_north", "Days 6–12: the north", "fire", "investigation")
L("Kai_inner", "Day six. The north. Snow up to my knees. Duke Varn's war camp at the edge of the map.", "calm",
  ["wind", "footsteps"], "north_camp | wide")
L("Varn", "You're late. The snow was waiting for you.", "cold", [], "north_camp | varn:calm")
L("Kai", "We came by carriage. The carriage froze.", "deadpan", [], "north_camp | kai:deadpan")
L("Varn", "Then today's lesson begins with walking back to get it.", "cold", [], "north_camp | varn:closeup")
L("Kai_inner", "Varn's training had no names. No techniques. Just three words. Again. Colder. Again.", "deadpan",
  ["wind", "impact_soft"], "north_camp | varn:calm")
L("Kai_inner", "He made me hold a shield in a blizzard until I couldn't feel my arms. Then one more hour.", "pain",
  ["wind", "impact"], "north_camp | kai:pain")
L("Varn", "Warmth makes you slow. Cold makes you honest. What do you want, butler? Honestly.", "cold",
  [], "north_camp | varn:closeup")
L("Kai", "I want everyone to live past chapter four hundred.", "determined", [], "north_camp | kai:determined")
L("Varn", "Good. That's an honest answer. Again.", "cold", ["impact"], "north_camp | varn:calm")
L("Kai_inner", "Day eight. Elsa trained with the soldiers. She knocked down eleven of them before breakfast.", "awed",
  ["impact", "impact", "impact"], "north_camp | elsa:determined | speed_lines")
L("Varn", "The maid fights like the Royal Guard. The old Royal Guard. The one that was disbanded.", "cold",
  [], "north_camp | varn:closeup")
L("Elsa", "Because I was in it, my Lord. Before I chose a broom.", "dry", [], "north_camp | elsa:serious")
L("Kai_inner", "I knew that from her hidden backstory. But hearing her say it to Varn was different. She said it proudly.", "warm",
  [], "north_camp | elsa:smirk closeup")
L("Elsa", "Kai. In hell mode, you'll be scared. That's fine. Scared people still sweep.", "serious", [],
  "north_camp | elsa:serious closeup")
L("Kai", "Is that an old Royal Guard saying?", "curious", [], "north_camp | kai:calm")
L("Elsa", "No. I made it up just now. It's still true.", "smirk", [], "north_camp | elsa:smirk")
L("System", "Bond with Elsa deepened. Level up.", "cold", ["system_chime", "magic_flare"],
  "north_camp | levelup | ui:level 12 to 14 gold")
L("Kai_inner", "Mira watched from the tent. Sometimes she'd say one word before anything happened.", "calm",
  [], "north_camp | mira:calm")
L("Mira", "Left.", "calm", [], "north_camp | mira:closeup")
L("Kai_inner", "And a snow wolf would jump from the left. Every single time.", "awed", ["whoosh", "impact"],
  "north_camp | kai:shock | speed_lines")
L("Kai_inner", "Day nine. Nightmare-mode wolves. Twenty of them. Elsa, Varn, and me, back to back.", "tense",
  ["wind", "heartbeat"], "north_camp | elsa:determined | varn:calm")
L("Elsa", "Broom formation three, Kai!", "shout", ["whoosh"], "north_camp | elsa:shout")
L("Varn", "You've given formations to brooms?", "cold", [], "north_camp | varn:closeup")
L("Elsa", "My Lord. With respect. Watch.", "dry", ["blade_swing", "impact", "impact"],
  "north_camp | elsa:smirk | speed_lines")
L("Kai_inner", "Elsa swept low. I swept high. Varn's sword came down between us like a falling star.", "awed",
  ["impact_big", "blade_swing"], "north_camp | varn:angry | impact_frame")
L("System", "Co-op quest cleared. Level up.", "cold", ["system_chime", "impact_big"],
  "north_camp | levelup | ui:level 14 to 17 gold")
L("Kai_inner", "That night, by the fire, Varn spoke more words than he had in six days combined.", "warm",
  ["fire_crackle"], "north_camp | varn:calm")
L("Varn", "In the original book, I die in chapter two hundred. Alone. In this snow.", "quiet", [],
  "north_camp | varn:closeup")
L("Varn", "Mira told me. She sees pages sometimes. She was afraid to say it for years.", "quiet",
  [], "north_camp | mira:sad")
L("Mira", "But the page changed. After you came to dinner. Now it just says: snow, fire, friends.", "smile",
  [], "north_camp | mira:smile closeup")
L("Varn", "So you'll survive this, butler. I'm not dying in the snow just to lose you in a library.", "cold",
  [], "north_camp | varn:closeup")
L("System", "Bond with Varn and Mira deepened. Level up.", "cold", ["system_chime", "magic_flare"],
  "north_camp | levelup | ui:level 17 to 21 gold")
L("Kai_inner", "Day twelve. Level twenty-one. And this time, the warning didn't come from the sky.", "tense",
  [], "kai:tense closeup")
L("Kai_inner", "It came from my own body.", "dread", ["sub_drop", "heartbeat"], "north_camp | kai:pain closeup")
