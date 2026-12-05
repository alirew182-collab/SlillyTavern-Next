# UNWRITTEN Ep. 6 — part 1. Arc "Level Up", episode 1 of 10 (days 1–10). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: one hundred days", "archive", "tension_pulse")
L("System", "Warning. Difficulty increased.", "cold", ["system_chime", "impact_big"], "difficulty | text:HARD")
L("System", "World collapse in one hundred days.", "glitch", ["impact_big", "glitch", "sub_drop"],
  "system_world | ui:collapse 100 | cracks")
L("System", "Required level to survive: fifty.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:level 6 to 50 gold")
L("Kai_inner", "One week ago, I asked the System for one quiet month.", "deadpan", [],
  "system_world | kai:deadpan closeup")
L("Kai", "This is the opposite of a quiet month.", "panic", ["silence", "impact"],
  "system_world | kai:shock closeup | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "Let me tell you how a butler at level six started racing the end of the world.", "dry",
  ["whoosh", "page_turn"], "page_turn | title:ONE WEEK EARLIER")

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
L("Kai_inner", "Elsa watched us from the fence with a cup of tea. Like a general. Or a mother. Or both.", "warm",
  [], "training_yard | elsa:smirk")
L("Kai_inner", "And me? Margin Writer. Level six. The weakest member of the strongest party in the Academy.", "deadpan",
  ["ui_tick"], "training_yard | kai:deadpan | ui:level 6 cyan")
L("Seren", "Kai. You look relaxed. It's suspicious. Stop it.", "dry", [], "training_yard | seren:smirk")
L("Kai", "I'm allowed to be relaxed. The Hollows are gone. Nobody's tried to kill me in a whole week.", "smile",
  [], "training_yard | kai:smile")
L("Kai_inner", "Which was true. For the first time in my second life, I'd slept eight hours. Twice.", "smile",
  [], "training_yard | kai:smile closeup")
L("Kai_inner", "I was still a butler, by the way. Co-Author by night. Silverware by day. Somebody has to polish it.", "smirk",
  ["cutlery"], "dining_hall | kai:smirk")
L("Kai_inner", "My only maxed skill. Polishing silverware, level three. I could see my own face in every spoon. It looked tired.", "deadpan",
  [], "dining_hall | kai:deadpan closeup")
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
L("Dorian", "It's not normal. Nothing about the butler has ever been normal.", "dry", [],
  "training_yard | dorian:smirk")

# ---------------------------------------------------------------------------
scene("s03_difficulty", "The rules change", "archive", "tension_pulse")
L("System", "The story has detected forty-seven unauthorized changes. To restore balance, difficulty will rise.", "cold",
  ["system_chime", "riser_short"], "system_world | ui:event red")
L("System", "Difficulty increased to: hard.", "cold", ["impact_big"], "difficulty | text:HARD")
L("System", "Difficulty will increase every twenty days. Final difficulty: maximum.", "cold",
  ["ui_tick_down"], "difficulty | text:HARD")
L("Kai_inner", "In games, difficulty is a setting. You pick it. Here, the story picked it for us.", "tense",
  [], "kai:tense closeup")
L("System", "Chapter three hundred ninety-nine ends in one hundred days. There is no chapter four hundred.", "cold",
  ["system_chime", "sub_drop"], "system_world | ui:collapse 100")
L("System", "When the story ends, the world collapses.", "glitch", ["glitch", "impact_big"],
  "system_world | ui:collapse 100 | cracks")
L("Kai_inner", "Seren and I had known. The Footnotes told us. But hearing it from the sky made it real.", "dread",
  [], "training_yard | seren:serious")
L("System", "To survive the collapse, the Co-Author must reach level fifty.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:level 6 to 50 gold")
L("Kai", "Level fifty. I'm level six. I got level two from jam!", "panic", ["comedic_sting"],
  "training_yard | kai:shock closeup")
L("Rook", "Forty-four levels in a hundred days. Those are bad odds. I love bad odds.", "smirk", [],
  "training_yard | rook:smirk")
L("Aria", "And if he doesn't make it?", "serious", [], "training_yard | aria:serious")
L("System", "Then no one will be left to write the margins. All characters will end with the story.", "cold",
  ["sub_drop"], "system_world | ui:collapse 100 | red_letters")
L("Kai_inner", "Nobody said anything for a long moment. Even Dorian.", "quiet", [], "training_yard | wide")
L("Lucien", "Then it's simple. We get you to level fifty.", "determined", ["magic_flare"],
  "training_yard | lucien:determined closeup | blue_flame")
L("Kai_inner", "He said it like a breakfast plan. Like the end of the world was a scheduling problem.", "warm",
  [], "training_yard | kai:calm")
L("System", "New rule. Co-op quests with main characters grant ten times experience.", "cold",
  ["system_chime"], "system_world | ui:quest gold")
L("System", "New rule. Main characters not yet met may join the story early.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:quest gold")
L("Kai_inner", "Main characters not yet met. I knew what that meant. Seren knew too. She went pale.", "tense",
  [], "training_yard | seren:shock")
L("Kai_inner", "Crown of Ash had more heroes than the ones in this courtyard. The late chapters were full of them.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "And now the story was sending them early. Ready or not.", "tense", ["riser_short"],
  "kai:tense closeup | rim_light cyan")
L("Kai_inner", "Then the System did something it had never done. It opened my status screen. For everyone.", "panic",
  ["system_chime"], "training_yard | ui:stats cyan")
L("Kai_inner", "Strength, three. Magic, zero. Luck, ninety-nine. Plot armor, one. In the sky. In giant letters.", "deadpan",
  ["comedic_sting"], "system_world | ui:stats cyan")
L("Rook", "Luck ninety-nine? Brother. Marry me. I mean, gamble with me. Same thing.", "smirk", [],
  "training_yard | rook:smirk closeup")
L("Dorian", "Strength three. I've met kittens with strength four.", "dry", [], "training_yard | dorian:smirk")
L("Aria", "Strength three. I'll fix that. I'll fix that by Friday.", "determined", [], "training_yard | aria:determined")
L("Kai_inner", "Somewhere in the city, two hundred people learned that their Co-Author had the arms of a kitten. Great start.", "deadpan",
  [], "kai:deadpan closeup")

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
scene("s03c_roof", "The protagonist on the roof", "manor_night", "resolve")
L("Kai_inner", "That night I couldn't sleep. So I went where I always go when I can't sleep. The roof.", "calm",
  ["wind", "footsteps_slow"], "tower_top | kai:calm")
L("Kai_inner", "Lucien was already there. Of course he was. With bread. And jam. Of course.", "warm", [],
  "tower_top | lucien:calm")
L("Lucien", "You know what I hated most today? Not the sky. Not the countdown.", "quiet", [],
  "tower_top | lucien:calm closeup")
L("Lucien", "I hated that everyone looked at you. Like you were the only one who had to grow.", "quiet", [],
  "tower_top | lucien:serious")
L("Kai", "I'm the one who's level six, Lucien. You're the protagonist. You're already strong.", "calm", [],
  "tower_top | kai:calm")
L("Lucien", "In the original, I got strong because everyone around me died. I read that in your face, the day we met.", "quiet",
  [], "tower_top | lucien:sad closeup")
L("Lucien", "I don't want to get strong that way. I want to get strong next to you. Slowly. With bad jam.", "warm",
  [], "tower_top | lucien:smile")
L("Kai_inner", "The future emperor of Crown of Ash, asking to level up with a butler.", "warm", [], "kai:closeup")
L("Kai", "Deal. But you're buying better jam.", "smirk", [], "tower_top | kai:smirk")
L("Lucien", "Never. This jam is the only thing in this world that's still exactly the way it was written.", "smile",
  [], "tower_top | lucien:smile closeup")
L("System", "Bond with Lucien deepened.", "cold", ["system_chime"], "tower_top | ui:quest gold")
L("Kai_inner", "We sat there until the bells stopped ringing. The future emperor and his butler, eating terrible jam above a city that had a hundred days left.", "warm",
  ["wind"], "tower_top | wide")
L("Kai_inner", "It should have felt like the end of the world. It felt like the start of a very long training arc.", "smirk",
  [], "tower_top | kai:smirk closeup")

# ---------------------------------------------------------------------------
scene("s04_plan", "One hundred days", "manor_day", "investigation")
L("Kai_inner", "The next morning, the party took over Headmaster Corvin's office. He let us. Mostly.", "calm",
  ["door_creak"], "academy_hall | corvin:calm")
L("Corvin", "Please do not put your boots on the Library of Roles, Mister Rook.", "dry", [],
  "academy_hall | corvin:closeup")
L("Seren", "Okay. I made a plan. One hundred days. Five difficulties. One butler.", "serious", ["paper_rustle"],
  "academy_hall | seren:serious")
L("Seren", "Hard for twenty days. Then nightmare. Then hell. Then maximum. Every twenty days, the world gets meaner.", "serious",
  [], "academy_hall | seren:serious closeup")
L("Seren", "So we don't rush. We build. A few levels at a time. One friend at a time.", "serious", [],
  "academy_hall | seren:serious")
L("Kai", "One friend at a time. I like that part.", "calm", [], "academy_hall | kai:calm")
L("Seren", "You'll like the next part less. The new main characters. Some of them hate you.", "serious",
  [], "academy_hall | seren:serious closeup")
L("Kai", "They haven't even met me yet!", "panic", ["comedic_sting"], "academy_hall | kai:shock")
L("Seren", "The Saintess of the Church. A rival prince. A swordmaster. A witch who lives in a library.", "serious",
  [], "academy_hall | seren:serious")
L("Seren", "In the original, they arrive one by one, after chapter three hundred. Now they're coming whenever the story wants.", "serious",
  [], "academy_hall | seren:serious closeup")
L("Corvin", "Then they will meet a party, not a butler. That is a very different first impression.", "calm",
  [], "academy_hall | corvin:calm")
L("Aria", "Days one to ten are mine. The labyrinth under the Academy. I'll make him dangerous.", "smirk", [],
  "academy_hall | aria:smirk")
L("Aria", "Or at least less embarrassing.", "dry", [], "academy_hall | aria:smirk closeup")
L("Elsa", "I'm coming to every single lesson.", "dry", [], "academy_hall | elsa:serious")
L("Kai", "Elsa, you don't have to.", "calm", [], "academy_hall | kai:calm")
L("Elsa", "Somebody has to make sure you eat. And sleep. And don't die. Those are separate jobs.", "dry",
  [], "academy_hall | elsa:smirk closeup")
L("Finn", "I'll carry the snacks! Dorian, you'll carry me when I get tired!", "smile", [],
  "academy_hall | finn:smile")
L("Dorian", "Absolutely not. Fine. Once.", "dry", [], "academy_hall | dorian:smirk")
L("Kai_inner", "I looked at all of them. Not long ago, I was a background butler with no name.", "warm",
  [], "kai:closeup")
L("Kai_inner", "Now I had a plan written by a princess, signed by a future emperor, and guarded by a maid.", "warm",
  [], "academy_hall | wide")
L("Kai_inner", "That afternoon, a raven came from the north. A letter from Duke Varn. Four words, as usual.", "smirk",
  ["raven", "paper_rustle"], "draft_page | text:FROM DUKE VARN")
L("Kai_inner", "At nightmare, we come. Mira added a fifth word in the corner. Hi.", "warm", [],
  "draft_page | text:FROM DUKE VARN")
L("Kai_inner", "The villain of chapter three hundred was planning to show up for me in twenty days. I'd take it.", "warm",
  [], "kai:smile closeup")
L("Kai", "Okay. Day one. Level six. Let's go.", "determined", ["magic_flare"], "academy_hall | kai:determined")

# ---------------------------------------------------------------------------
scene("s04b_seren", "The ones we haven't met", "archive", "investigation")
L("Kai_inner", "After the meeting, Seren pulled me into the library. She had a list. Seren always has a list.", "calm",
  ["paper_rustle"], "restricted | seren:serious")
L("Seren", "I wrote down every main character after chapter three hundred. Everything I remember.", "serious",
  [], "restricted | seren:serious closeup")
L("Seren", "One. The Saintess Celia. Heals anyone. The Church owns her, and she knows it.", "serious", [],
  "draft_page | text:1. SAINTESS CELIA")
L("Seren", "Two. Prince Cassius of Veyra. Lucien's rival. Smiles a lot. Means none of it.", "serious", [],
  "draft_page | text:2. PRINCE CASSIUS")
L("Seren", "Three. Hal, the Swordmaster. Aria's old teacher. He left her family one night and never came back.", "serious",
  [], "draft_page | text:3. SWORDMASTER HAL")
L("Seren", "Four. Vesper, the Witch of the Archive. Corvin's old classmate. Nobody knows how old she is.", "serious",
  [], "draft_page | text:4. VESPER")
L("Kai", "And they all hate me?", "nervous", [], "restricted | kai:shock")
L("Seren", "They don't know you. That's worse. In the original, they hated anyone who changed the story.", "serious",
  [], "restricted | seren:serious")
L("Seren", "And you, Kai, are the change.", "serious", [], "restricted | seren:serious closeup")
L("Kai_inner", "Great. I was the plot twist. And plot twists are never popular with the old cast.", "deadpan",
  [], "kai:deadpan closeup")
L("Seren", "But in the original, they also died in chapter four hundred. So they need you. They just don't know it yet.", "warm",
  [], "restricted | seren:smile")
L("Kai", "So my job is to make friends with people who want me gone. On hard mode.", "deadpan", [],
  "restricted | kai:deadpan")
L("Seren", "Your job is the same as always. Talk. Listen. Bring snacks.", "smile", [],
  "restricted | seren:smile closeup")

# ---------------------------------------------------------------------------
scene("s05_hardlife", "Days 1–3: hard mode, everywhere", "garden_day", "light_ostinato")
L("Kai_inner", "Day one. Hard mode didn't stay in the dungeons. It followed us home.", "deadpan",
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
L("Kai_inner", "Day two. I tried to grind alone first. Every reader tries that. Go to the forest, find a slime.", "smirk",
  ["footsteps", "birds"], "forest | slime")
L("Kai_inner", "Same slime as last time. Same blue. Same no regrets. Except now it had a level. Level thirty.", "deadpan",
  ["ui_tick"], "forest | slime | ui:level 30 red")
L("Kai_inner", "It looked at me. I looked at it. I walked back to the Academy very calmly. Then I ran.", "deadpan",
  ["footsteps_run", "comedic_sting"], "forest | kai:shock | speed_lines")
L("System", "Solo grinding is not recommended on hard difficulty.", "cold", ["system_chime"],
  "system_world | ui:quest gold")
L("Kai", "Thank you. Very helpful. Ten minutes ago would have been more helpful.", "deadpan", [],
  "forest | kai:deadpan closeup")
L("Kai_inner", "Day three. My first co-op quest. Not a monster. A kitchen.", "smirk", ["cutlery"],
  "kitchen | finn:smile")
L("System", "Co-op quest. Cook dinner for the Academy on hard difficulty. Party: Kai, Finn, Dorian.", "cold",
  ["system_chime"], "kitchen | ui:quest gold")
L("Dorian", "I'm a noble. I've never cooked. I've barely watched someone cook.", "dry", [],
  "kitchen | dorian:smirk")
L("Kai_inner", "On hard mode, the stew fought back. The onions made everyone cry, including the potatoes.", "deadpan",
  ["fire_crackle", "comedic_sting"], "kitchen | dorian:pain")
L("Kai_inner", "Finn chopped. Dorian stirred like he was dueling the pot. I wrote one margin note.", "smirk",
  ["quill"], "kitchen | finn:determined | dorian:angry")
L("Kai", "Margin note. This stew has been made with love.", "smile", ["quill", "magic_hum"],
  "quill_write | text:This stew was made with love.")
L("Kai_inner", "Small truth. And it was true. Annoyed love. Burnt love. But love.", "warm", [],
  "kitchen | kai:smile")
L("Kai_inner", "Two hundred students ate it. Nobody died. On hard mode, that's a five-star review.", "smirk",
  ["cutlery", "crowd_panic"], "dining_hall | wide")
L("Kai_inner", "Day four, morning. Before the labyrinth, I had a history exam. Hard mode history.", "deadpan",
  ["bell_distant", "clock"], "academy_hall | corvin:calm")
L("Corvin", "Question one. Describe the Battle of Ashford Bridge. Note: on hard difficulty, the battle has changed.", "dry",
  ["paper_rustle"], "academy_hall | corvin:closeup")
L("Kai_inner", "I'd read the Battle of Ashford Bridge four times. In the book. It ended with a bridge and a lot of crying.", "smirk",
  [], "kai:smirk")
L("Kai_inner", "On hard mode, it now ended with two bridges and a dragon. I wrote both endings. Just to be safe.", "deadpan",
  ["quill"], "academy_hall | kai:deadpan")
L("Corvin", "Young man. You described a battle that hasn't happened yet. In detail. Including the dragon's name.", "serious",
  [], "academy_hall | corvin:serious closeup")
L("Kai", "Lucky guess? Luck ninety-nine?", "nervous", [], "academy_hall | kai:shock")
L("Corvin", "Full marks. And detention. For knowing things you shouldn't. Bring snacks.", "smirk", ["comedic_sting"],
  "academy_hall | corvin:smirk")
L("System", "Bond with Corvin deepened. Detention count: four.", "cold", ["system_chime"],
  "academy_hall | ui:quest gold")
L("System", "Co-op quest cleared. Level up.", "cold", ["system_chime", "impact_big"],
  "dining_hall | levelup | ui:level 6 to 7 gold")
L("Dorian", "I stirred that. Remember who stirred that.", "smirk", [], "dining_hall | dorian:smirk closeup")
L("Kai_inner", "After dinner, Finn stayed behind to wash the pots. He looked at his own hands for a long time.", "quiet",
  ["cutlery"], "kitchen | finn:calm")
L("Finn", "Kai. Can I ask the System something? Can I level up too? I want to help.", "quiet", [],
  "kitchen | finn:calm closeup")
L("System", "Finn is not a main character. Experience unavailable.", "cold", ["ui_tick_down"],
  "kitchen | ui:event red")
L("Kai_inner", "Just like that. In the sky. Where everyone could read it.", "angry", [], "kai:closeup")
L("Finn", "...Oh. That's okay. I knew. I'm just the kid who brings snacks.", "sad", [], "kitchen | finn:sad closeup")
L("Kai", "Finn. In the original book, I wasn't a main character either. I was a butler who died in a fire.", "warm",
  [], "kitchen | kai:calm")
L("Kai", "Main characters aren't born. They're the ones who keep showing up. You keep showing up.", "warm", [],
  "kitchen | kai:smile closeup")
L("Kai_inner", "Finn wiped his face with a dish towel. Then he dried a pot so hard it squeaked.", "warm", [],
  "kitchen | finn:smile")
L("Finn", "Then I'll show up so much the sky has to change its mind.", "determined", [], "kitchen | finn:determined closeup")
L("Kai_inner", "That evening, Rook found me in the tavern. He was shuffling cards. He's always shuffling cards.", "calm",
  ["cutlery"], "tavern | rook:smirk")
L("Rook", "Brother. Lesson from a gambler. Want to hear it? It's free. That's suspicious, I know.", "smirk", [],
  "tavern | rook:smirk closeup")
L("Rook", "Hard mode doesn't mean you lose more. It means every small win counts for more.", "serious", [],
  "tavern | rook:serious")
L("Rook", "One stew. One level. That's not slow. That's a winning streak that hasn't gotten loud yet.", "smile",
  [], "tavern | rook:smile")
L("Kai_inner", "Then he showed me a letter. From his sister. Six lines. Mostly about a cat.", "warm",
  ["paper_rustle"], "tavern | rook:smile closeup")
L("Rook", "The doctor says she can walk to the window now. She watches the street. She says hi to you, by the way.", "warm",
  [], "tavern | rook:smile")
L("Kai_inner", "Somebody I'd never met was saying hi to me from a window. So I said hi back. To a letter. Out loud.", "warm",
  [], "kai:smile closeup")
