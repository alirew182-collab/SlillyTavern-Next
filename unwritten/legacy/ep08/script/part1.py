# UNWRITTEN Ep. 8 — part 1 (days 21–25: nightmare rules, the prince of Valdren). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: the tournament", "fire", "tension_pulse")
L("Kai_inner", "Day thirty. The Tournament of Crowns. Two kingdoms in one arena. Ten thousand people holding their breath.", "tense",
  ["crowd_panic", "heartbeat"], "arena | crowd_silhouettes | light_beam")
L("Kai_inner", "Lucien was on one knee. A blade at his throat. A prince from another kingdom smiling down at him.", "dread",
  ["blade_ring", "sub_drop"], "arena | lucien:pain flags5 | cassius:smirk flags0")
L("Cassius", "Kneel properly, Lucien. The whole world is reading.", "cold", ["riser_short"],
  "arena | cassius:smirk closeup flags0 | rim_light")
L("Kai_inner", "Chapter three hundred and fifty-eight. The prince who knelt. I'd read it four times. It always ends the same way.", "quiet",
  [], "draft_page | text:CHAPTER 358")
L("Kai_inner", "But I wasn't looking at Lucien. I was looking at Finn. Two weeks ago, Finn had one death flag.", "dread",
  ["heartbeat_fast"], "arena | finn:determined flags6 | red_light")
L("Kai_inner", "Now he had six. And he was running.", "dread", ["footsteps_run", "impact"],
  "arena | finn:shout closeup flags6 | speed_lines")
L("System", "Difficulty: Nightmare. World collapse in seventy-one days.", "cold", ["system_chime"],
  "arena | ui:collapse 71")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Nine days earlier.", "calm", ["page_turn"], "page_turn | title:NINE DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_truth", "Day 21: the promise", "manor_day", "investigation")
L("Kai_inner", "Day twenty-one. I had promised Lucien the truth tomorrow. It was tomorrow.", "calm",
  ["clock", "footsteps_slow"], "library | kai:serious")
L("Kai_inner", "So at seven in the morning, the whole party sat in the library. Seren with tea. Finn with toast. Elsa with a very sharp knife, for the toast.", "deadpan",
  ["cutlery", "paper_rustle"], "library | elsa:calm")
L("Kai", "Okay. Since midnight, I can see death flags. Over everyone. Little red flags. Like bookmarks.", "serious", [],
  "library | kai:serious closeup")
L("Kai", "Each flag is one way the story plans to kill you. One chapter. One bad night.", "serious", ["sub_drop"],
  "library | ui:flags 9 red")
L("Finn", "...Okay, I'm not eating this toast anymore either. That's two meals this week.", "sad", ["comedic_sting"],
  "library | finn:sad flags1")
L("Lucien", "How many over me?", "serious", [], "library | lucien:serious closeup flags3")
L("Kai", "Three.", "quiet", [], "library | kai:sad")
L("Lucien", "Only three? I'm offended. I'm the main character.", "smirk", [], "library | lucien:smirk flags3")
L("Kai_inner", "He was joking. His hands were shaking under the table. Elsa poured him more tea without looking. That's her way of holding hands.", "warm",
  [], "library | elsa:sad closeup flags4")
L("Celia", "And me? You looked at me last night like I was already in the snow.", "calm", [],
  "library | celia:calm flags7")
L("Kai", "...Seven.", "quiet", ["heartbeat"], "library | kai:sad closeup")
L("Kai_inner", "Nobody said anything. Then Celia put down her cup. And smiled. The calm, terrible smile of a woman who has never been afraid of work.", "warm",
  [], "library | celia:smile closeup flags7")
L("Celia", "Then we have work. Seven is not a sentence. Seven is a list.", "determined", ["magic_hum"],
  "library | celia:determined flags7 | rim_light gold")
L("Aria", "How many do I have?", "serious", [], "library | aria:serious flags2")
L("Kai", "Two.", "calm", [], "library | kai:calm")
L("Aria", "Good. I can fight two of anything.", "smirk", ["blade_draw"], "library | aria:smirk closeup flags2")
L("Finn", "And me? You said one. Is one good? One sounds good. One sounds like a rounding error.", "nervous", [],
  "library | finn:shock flags1")
L("Kai_inner", "One flag. The lowest in the room. Finn was relieved. Everyone was relieved. That was the first mistake of the Nightmare.", "dread",
  ["sub_drop"], "kai:tense closeup")
L("Seren", "And you, Kai? How many over you?", "serious", [], "library | seren:serious closeup")
L("Kai", "I can't see mine. Like your own back. Or your own spelling mistakes.", "deadpan", [],
  "library | kai:deadpan")
L("System", "Nightmare rules. Monsters are stronger. Chapters arrive early.", "cold", ["system_chime", "glitch"],
  "library | ui:event red")
L("System", "Experience is only gained by taking down death flags. Together.", "cold", ["system_chime"],
  "library | ui:quest gold")
L("Kai_inner", "Level fifteen. Thirty-five to go. And the only way up was to save people. Faster than the book could kill them.", "determined",
  [], "kai:determined closeup")
L("Seren", "So. A to-do list of everyone's deaths. With breakfast.", "deadpan", [], "library | seren:deadpan")
L("Kai", "A normal Tuesday.", "deadpan", ["comedic_sting"], "library | kai:smirk closeup")

# ---------------------------------------------------------------------------
scene("s03_dayoff", "Days 21–22: the first flag", "garden_day", "light_ostinato")
L("Kai_inner", "Celia's first flag was easy to read. Chapter three hundred and twelve. She works until her heart stops. Literally.", "calm",
  ["page_turn"], "draft_page | text:CHAPTER 312")
L("Kai_inner", "So the party gave the Saintess a quest. One full day off.", "smirk", [], "garden_day | celia:shock flags7")
L("Celia", "A day off. What do I do with it? Is it a ritual? Do I fast?", "confused", [],
  "garden_day | celia:shock closeup flags7")
L("Elsa", "You lie down on the grass. You close your eyes. You do nothing. I'll show you. I am an expert.", "dry", [],
  "garden_day | elsa:calm flags4")
L("Kai_inner", "Elsa had never taken a day off in her life. She lay down on the grass with the face of a soldier waiting for an ambush.", "deadpan",
  ["birds"], "garden_day | elsa:serious closeup flags4")
L("Kai_inner", "Celia lay down next to her. Stiff as a candle. Lucien brought blankets. Finn brought pillows. Dorian brought a poem, and was asked to take it back.", "smirk",
  ["paper_rustle", "comedic_sting"], "garden_day | dorian:sad")
L("Celia", "Kai. My hands are itching. Somewhere, someone has a cough. I can feel it.", "nervous", [],
  "garden_day | celia:tense closeup flags7")
L("Kai", "Somewhere, someone always has a cough. Today, it isn't your job. Today you're a person.", "warm", [],
  "garden_day | kai:smile")
L("Kai_inner", "Twenty minutes later, the Saintess of the First Page was asleep. Snoring. Very small snores.", "warm",
  ["birds"], "garden_day | celia:sleep closeup flags7")
L("Kai_inner", "Twenty-five minutes later, so was Elsa. With the knife still in her hand. Nobody took it away. Nobody was brave enough.", "deadpan",
  ["comedic_sting"], "garden_day | elsa:sleep flags4")
L("Kai_inner", "And at sunset, I saw it. Over Celia's head, one of the seven flags shivered. Then it fell. Like a leaf.", "awed",
  ["chime", "magic_flare"], "garden_day | celia:sleep flags6 | gold_light")
L("System", "Death flag removed. Saintess Celia. Seven to six.", "cold", ["system_chime"],
  "garden_day | ui:flags 6 gold")
L("System", "Level up.", "cold", ["magic_flare", "riser_short"], "garden_day | ui:level 15 to 16 gold | levelup")
L("Kai_inner", "Level sixteen. For a nap. The most powerful nap in the history of Crown of Ash.", "smirk", [],
  "kai:smirk closeup")
L("Kai_inner", "The next morning, Aria tried to apply the same strategy to her flags. She took a nap in full armor. It didn't count.", "deadpan",
  ["impact_soft", "comedic_sting"], "training_yard | aria:deadpan flags2")
L("Aria", "This system is unfair.", "angry", [], "training_yard | aria:angry closeup flags2")
L("Kai", "Welcome to the club. We have jackets.", "deadpan", [], "training_yard | kai:deadpan")

# ---------------------------------------------------------------------------
scene("s03b_seren", "Night 22: the reader's flags", "manor_night", "dark_pad")
L("Kai_inner", "That night, Seren found me in the library. She sat down across from me and waited. Like a nurse waiting for bad news.", "quiet",
  ["clock", "door_creak"], "library | seren:serious")
L("Seren", "You didn't say how many over me. This morning. You counted everyone except me.", "quiet", [],
  "library | seren:serious closeup")
L("Kai", "Because there aren't any. No flags. Just... a grey question mark. Very faint. Like a pencil mark someone forgot to erase.", "quiet",
  ["glitch"], "library | kai:sad closeup")
L("Seren", "So I'm like you. Not in the book. A footnote with feelings.", "sad", [], "library | seren:sad closeup")
L("Kai", "A footnote with tea. That's the best kind.", "smile", [], "library | kai:smile")
L("Kai_inner", "She laughed. Then she opened her notebook. Pages and pages of chapters, written from memory, in two languages.", "warm",
  ["paper_rustle"], "library | seren:calm")
L("Seren", "Chapter three hundred and fifty. Valdren comes for the Concord. The Tournament of Crowns. A prince called Cassius.", "serious",
  [], "draft_page | text:CHAPTER 350")
L("Seren", "That's still weeks away. We have time. If the Nightmare plays fair.", "calm", [], "library | seren:calm closeup")
L("Kai_inner", "The Nightmare did not play fair. But we didn't know that yet. We had tea. We had a list. We had one more quiet night.", "quiet",
  ["clock", "sub_drop"], "kai:sad closeup")

# ---------------------------------------------------------------------------
scene("s04_arrival", "Day 23: the prince of Valdren", "manor_day", "tension_pulse")
L("Kai_inner", "Day twenty-three. A golden carriage came up the Academy road, with forty riders in crimson.", "tense",
  ["footsteps", "wind"], "academy | crowd_silhouettes")
L("Kai_inner", "The delegation of Valdren. The kingdom next door. Here for the Concord, a peace treaty. And the Tournament of Crowns.", "serious",
  [], "academy | crowd_silhouettes | red_light")
L("Seren", "Oh no. It's chapter three hundred and fifty. It's early. Kai, it's ten chapters early.", "urgent", [],
  "academy | seren:tense closeup")
L("Kai_inner", "Nightmare rule. Chapters arrive early. And this one had a name.", "dread", ["door_creak", "sub_drop"],
  "carriage | red_light")
L("Cassius", "Lucien! You got tall. And sad. You were always sad, but now it's tall.", "smile", ["footsteps_slow"],
  "academy | cassius:smile closeup flags0")
L("Kai_inner", "Prince Cassius of Valdren. Twenty. Handsome in a way that felt rehearsed. He hugged Lucien like an old friend.", "tense",
  [], "academy | cassius:smile flags0 | lucien:shock flags3")
L("Kai_inner", "Lucien hugged him back like a man holding a snake politely.", "deadpan", ["comedic_sting"],
  "academy | lucien:deadpan closeup flags3")
L("Lucien", "Cassius. You're early.", "cold", [], "academy | lucien:serious flags3")
L("Cassius", "I'm always early. You're always surprised. It's our tradition.", "smirk", [],
  "academy | cassius:smirk flags0")
L("Kai_inner", "Then he did something strange. He walked down the line of servants and greeted every single one. By name.", "curious",
  ["footsteps"], "academy | crowd_silhouettes")
L("Cassius", "Elsa. The famous head maid. My guard captain still has nightmares about you. These are for you.", "smile",
  ["paper_rustle"], "academy | cassius:smile flags0 | elsa:shock flags4")
L("Kai_inner", "Roses. Elsa accepted them the way you accept a suspicious package.", "deadpan", [],
  "academy | elsa:serious closeup flags4")
L("Kai_inner", "He knew Celia's name. Aria's. Dorian's. He even knew Rook's sister's name, and nobody knows Rook's sister's name.", "tense",
  [], "academy | rook:serious closeup")
L("Kai_inner", "Then he got to Finn. And he walked past him. Like Finn was furniture.", "quiet", [],
  "academy | finn:sad flags1")
L("Finn", "...It's fine. I'm used to it. I have a very background face.", "sad", [], "academy | finn:sad closeup flags1")
L("Kai_inner", "And I looked up. Over Prince Cassius. Above the most dangerous smile I had ever seen.", "dread",
  ["heartbeat"], "academy | cassius:calm closeup flags0")
L("Kai_inner", "Zero flags. Nothing. Not one.", "dread", ["sub_drop"], "academy | cassius:smirk flags0 | red_light")
L("Kai_inner", "In a novel, there's only one kind of character who can't die. The one the plot still needs.", "dread",
  [], "kai:shock closeup")
L("Kai_inner", "And over Lucien's head, two new flags appeared. Three. Then five.", "dread", ["ui_tick", "heartbeat_fast"],
  "academy | lucien:tense flags5 | red_light")
L("System", "Warning. Lucien, five death flags.", "cold", ["system_chime", "glitch"], "academy | ui:flags 5 red")
L("Cassius", "And you. You must be the butler. The one who isn't in the book.", "smirk", [],
  "academy | cassius:smirk closeup flags0")
L("Kai_inner", "He said it quietly. Just for me. Then he smiled, and walked on, and said hello to a gardener. By name.", "dread",
  ["footsteps_slow", "sub_drop"], "kai:shock closeup")

# ---------------------------------------------------------------------------
scene("s04b_aria", "Night 23: two of anything", "manor_night", "dark_pad")
L("Kai_inner", "That night, I couldn't find Aria. Then I heard it. A sword hitting a post. Over and over. In the dark.", "tense",
  ["blade_swing", "impact_soft", "blade_swing"], "training_yard | aria:angry flags2")
L("Kai_inner", "Aria's second flag. Chapter three hundred and sixty-one. She holds a bridge alone so the others can escape. She holds it very well. For a while.", "quiet",
  [], "draft_page | text:CHAPTER 361")
L("Kai", "You know you can't fight a flag with a sword, right?", "calm", [], "training_yard | kai:calm")
L("Aria", "I can fight anything with a sword. That's the whole point of me. I'm the one who stands at the front so nobody else has to.", "angry",
  [], "training_yard | aria:angry closeup flags2")
L("Kai", "And in the book, that's exactly how you die. Alone at the front. Because you never once asked for help.", "serious",
  ["sub_drop"], "training_yard | kai:serious closeup")
L("Kai_inner", "She stopped. Sweat in her eyes. Red hair stuck to her face. She looked very young for a second. Then very angry.", "quiet",
  [], "training_yard | aria:sad flags2")
L("Aria", "...Fine. Then help me. Hold the other side of the post. If I hit you, it's your fault.", "dry", [],
  "training_yard | aria:smirk closeup flags2")
L("Kai_inner", "So I held the post. Lucien came out with a lantern and held the other side. Then Finn. Then Elsa, in her nightgown, with a frying pan, for reasons.", "warm",
  ["footsteps", "comedic_sting"], "training_yard | elsa:serious flags4")
L("Kai_inner", "Aria hit the post until midnight. Nobody let go. And over her head, quietly, a flag fell.", "awed",
  ["chime", "magic_flare"], "training_yard | aria:smile closeup flags1 | gold_light")
L("System", "Death flag removed. Aria. Two to one.", "cold", ["system_chime"], "training_yard | ui:flags 1 gold")
L("Aria", "Don't tell anyone I asked for help.", "dry", [], "training_yard | aria:deadpan flags1")
L("Kai", "I'll only tell the System. It already knows.", "smirk", [], "training_yard | kai:smirk closeup")

# ---------------------------------------------------------------------------
scene("s05_finn", "Day 24: the background boy", "garden_day", "light_ostinato")
L("Kai_inner", "That night I couldn't sleep. So I read. Chapter three hundred and fifty-eight, from memory, in the dark.", "quiet",
  ["clock", "page_turn"], "servant_room | kai:serious")
L("Kai_inner", "Lucien kneels to Cassius in front of two kingdoms. The Concord is signed on Valdren's terms. And one more sentence. At the very bottom.", "quiet",
  [], "book_page")
L("Kai_inner", "A servant boy died in the crowd. His name was not recorded.", "dread", ["sub_drop", "heartbeat"],
  "book_page | head:CHAPTER_358 | text:NAME NOT RECORDED")
L("Kai_inner", "I'd read it four times. I'd never once wondered who he was.", "sad", [], "kai:sad closeup")
L("Kai_inner", "In the morning, Finn's single flag had a crack in it. Like a page about to turn.", "dread", ["glitch"],
  "kitchen | finn:smile flags2")
L("Kai_inner", "Day twenty-four. I found Finn in the training yard, losing a fight to a straw dummy.", "deadpan",
  ["blade_swing", "impact_soft"], "training_yard | finn:determined flags2")
L("Finn", "I want to be a knight. I've wanted it since I was six. I'm the worst sword student in the Academy. The dummy is winning.", "sad",
  [], "training_yard | finn:sad closeup flags2")
L("Aria", "He's not the worst. He's second worst. Dorian is the worst. Dorian once stabbed a tree and apologized to it.", "dry",
  ["comedic_sting"], "training_yard | aria:smirk flags1")
L("Kai_inner", "So Aria and I trained him. For six hours. He fell down forty times. He got up forty times. That part he was good at.", "warm",
  ["footsteps_run", "impact_soft", "impact_soft"], "training_yard | finn:determined closeup flags2 | speed_lines")
L("Kai_inner", "And somewhere around the thirtieth fall, I noticed something.", "curious", [], "kai:curious closeup")
L("Finn", "Thanks, Martin. Hi, Greta. Oh, Tomas, how's your knee?", "smile", ["footsteps"], "training_yard | finn:smile flags2")
L("Kai_inner", "Every person who walked past the yard, Finn said their name. The stable boy. The laundry women. The night guard with the bad knee.", "awed",
  [], "training_yard | crowd_silhouettes")
L("Kai", "Finn. How many people work at the Academy?", "curious", [], "training_yard | kai:curious")
L("Finn", "Three hundred and twelve. Three hundred and eleven. Old Benno retired on Tuesday. We had cake.", "calm", [],
  "training_yard | finn:calm closeup flags2")
L("Kai", "And you know all of them?", "shock", [], "training_yard | kai:shock")
L("Finn", "Of course. Nobody else remembers the background people. Somebody has to.", "smile", [],
  "training_yard | finn:smile closeup flags2")
L("Kai_inner", "And I understood why the book never recorded his name. The book never looked where Finn looked.", "awed",
  ["chime"], "kai:sad closeup")
L("Kai", "New quest. The Valdren delegation. Forty people. Learn every name by tonight.", "determined", [],
  "training_yard | kai:determined closeup")
L("Finn", "That's not a knight quest. That's a party guest quest.", "confused", [], "training_yard | finn:shock flags2")
L("Kai", "Trust me. In this book, it's the most dangerous quest there is.", "serious", [], "training_yard | kai:serious")
L("Kai_inner", "By dinner, Finn knew forty names. Forty faces. Who snored, who limped, who was homesick for a dog.", "warm",
  ["paper_rustle", "quill"], "kitchen | finn:smile flags2")
L("System", "Co-op quest complete. Bond with Finn, deepened.", "cold", ["system_chime"], "kitchen | ui:quest gold")
L("System", "Level up.", "cold", ["magic_flare"], "kitchen | ui:level 16 to 17 gold | levelup")
L("Kai_inner", "Level seventeen. But Finn's flags didn't fall. They grew. Two. Then three.", "dread", ["ui_tick", "sub_drop"],
  "kitchen | finn:smile closeup flags3 | red_light")
L("Kai_inner", "The closer he got to the story, the more the story wanted him.", "dread", [], "kai:tense closeup")

# ---------------------------------------------------------------------------
scene("s05b_knife", "Day 24, evening: one dishonest trick", "manor_day", "light_ostinato")
L("Kai_inner", "That evening, Elsa found Finn in the kitchen, still in his training clothes. Covered in mud. Smiling.", "warm",
  ["door_creak", "cutlery"], "kitchen | elsa:calm flags4")
L("Elsa", "Every knight should know one dishonest trick. Come here. Hold the knife like a spoon you don't trust.", "dry",
  ["blade_draw"], "kitchen | elsa:serious closeup flags4")
L("Kai_inner", "She put a potato on the shelf across the room. And taught Finn to throw a potato knife.", "smirk", [],
  "kitchen | finn:determined flags3")
L("Kai_inner", "His first throw hit the ceiling. His second hit the soup. His tenth hit Lucien's chair while Lucien was in it.", "deadpan",
  ["blade_swing", "impact_soft", "comedic_sting"], "kitchen | lucien:shock flags5")
L("Lucien", "I am the crown prince!", "shout", [], "kitchen | lucien:shout closeup flags5")
L("Elsa", "Then duck like one, Your Highness.", "dry", [], "kitchen | elsa:smirk closeup flags4")
L("Kai_inner", "On the fiftieth throw, the knife hit the potato. Dead center. Finn screamed so loud the horses answered.", "warm",
  ["impact", "comedic_sting"], "kitchen | finn:smile closeup flags3 | speed_lines")
L("Kai_inner", "And when Elsa reached up to take the knife back, her sleeve slipped. On her wrist, an old tattoo. A number. Seven.", "curious",
  [], "kitchen | elsa:serious flags4")
L("Finn", "Miss Elsa. What's the seven?", "curious", [], "kitchen | finn:calm flags3")
L("Elsa", "An old life, Finn. One where I threw knives for a living. Peel the potatoes.", "quiet", [],
  "kitchen | elsa:sad closeup flags4")
L("Kai_inner", "She pulled the sleeve down. Nobody asked again. But I remembered it. The North remembered it too. We just didn't know yet.", "quiet",
  ["sub_drop"], "kai:serious closeup")

# ---------------------------------------------------------------------------
scene("s06_banquet", "Day 25: the banquet", "manor_night", "investigation")
L("Kai_inner", "Day twenty-five. The state banquet. Two kingdoms at one table. Four hundred candles. Zero trust.", "tense",
  ["cutlery", "glass"], "banquet | crowd_silhouettes")
L("Kai_inner", "I served wine. Elsa served soup. Between the two of us, nobody was poisoned. That was the bar.", "deadpan",
  ["glass"], "banquet | elsa:serious flags4")
L("Cassius", "Do you still write poems, Lucien? You wrote me one when we were nine. It rhymed sword with sword.", "smirk",
  [], "banquet | cassius:smirk flags0")
L("Lucien", "You beat me in every duel from age seven to fifteen. I was writing about the only thing I saw. Your sword.", "dry",
  [], "banquet | lucien:deadpan closeup flags5")
L("Kai_inner", "They had been friends. Real ones. Before their fathers made them rivals. You could see it in how well they knew where to hurt.", "quiet",
  [], "banquet | lucien:sad flags5")
L("Cassius", "Then let's make it nine years. The Tournament final. You and me. In front of everyone.", "smirk", ["riser_short"],
  "banquet | cassius:smirk closeup flags0")
L("Kai_inner", "Lucien's flags flickered. Five. Five. Five. The chapter was locking into place.", "dread", ["heartbeat"],
  "banquet | lucien:tense closeup flags5 | red_light")
L("Lucien", "Accepted.", "cold", ["impact"], "banquet | lucien:determined flags5")
L("Dorian", "I have prepared a poem for this occasion of peace between our kingdoms.", "serious", ["paper_rustle"],
  "banquet | dorian:serious")
L("Kai_inner", "Elsa took the poem out of his hand without breaking eye contact with the Valdren ambassador. It was beautiful. The taking, not the poem.", "smirk",
  ["comedic_sting"], "banquet | elsa:smirk closeup flags4")
L("Kai_inner", "Across the room, Rook was playing cards with Cassius. Rook is the best cheat in the kingdom. He lost six hands in a row.", "tense",
  ["paper_rustle"], "banquet | rook:serious closeup")
L("Rook", "He doesn't cheat better than me. He cheats like he already read the deck.", "serious", [],
  "banquet | rook:serious")
L("Kai_inner", "Like he already read the deck. I put down the wine very carefully.", "dread", ["sub_drop"], "kai:shock closeup")
L("Celia", "He doesn't pray. Before the meal. Everyone from Valdren prayed. He moved his lips, but he was counting.", "serious",
  [], "banquet | celia:serious flags6")
L("Seren", "Kai. In the book, Cassius is perfect. The readers loved him. The author loved him. He never makes a mistake.", "tense",
  [], "banquet | seren:tense closeup")
L("Seren", "But he never says anything about a butler. Because there is no butler.", "dread", [],
  "banquet | seren:serious")
L("Kai_inner", "At midnight, the banquet ended. Cassius stopped at the door. Raised his glass. To me. Only to me.", "dread",
  ["glass", "clock"], "banquet | cassius:smirk closeup flags0 | red_light")
L("Cassius", "To chapter three hundred and fifty-eight. I hope you liked it. I've read it a hundred times.", "cold", ["sub_drop"],
  "banquet | cassius:smirk flags0")
L("Kai_inner", "He walked out. I stood there with a jug of wine. And a very new feeling. The feeling of not being the only reader in the room.", "dread",
  [], "kai:shock closeup")

# ---------------------------------------------------------------------------
scene("s06b_walk", "Night 25: the Saintess's plans", "manor_night", "resolve")
L("Kai_inner", "After the banquet, Celia asked me to walk her back to the chapel. The garden was full of lanterns. And Valdren guards. Mostly guards.", "calm",
  ["footsteps_slow", "wind"], "garden_night | celia:calm flags6")
L("Celia", "Six flags. Kai, I've never thought about what I'd do with a long life. Saintesses don't get long lives. It's in the job description.", "quiet",
  [], "garden_night | celia:sad closeup flags6")
L("Kai", "So think about it now. If you had sixty more years. What would you do?", "warm", [], "garden_night | kai:smile")
L("Kai_inner", "She thought about it for a long time. Very seriously. Like a theological question.", "smirk", [],
  "garden_night | celia:serious flags6")
L("Celia", "...A bakery. A small one. In the lower town. I would make that jam. The sinful one. And I would sell it to the Church at triple price.", "smile",
  [], "garden_night | celia:smile closeup flags6")
L("Kai", "That's the most heretical thing I've ever heard. I love it.", "smile", ["chime"], "garden_night | kai:smile closeup")
L("System", "Bond with Celia: forty-five percent.", "cold", ["system_chime"], "garden_night | ui:quest gold")
L("Celia", "Kai. Be careful of Prince Cassius. When he looked at you tonight, it wasn't hatred.", "serious", [],
  "garden_night | celia:serious closeup flags6")
L("Celia", "It was envy. Like a man in a cage looking at a man with a key.", "quiet", ["sub_drop"],
  "garden_night | celia:sad flags6")
L("Kai_inner", "I didn't have a key. I had a quill and a very bad feeling. But I kept that sentence. I would need it.", "quiet",
  [], "kai:serious closeup")
