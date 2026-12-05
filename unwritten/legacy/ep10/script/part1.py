# UNWRITTEN Ep. 10 — part 1 (days 41–45: Hell begins, broken ribs, the forgotten sword master). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: the roof", "manor_night", "tension_pulse")
L("Kai_inner", "Day forty-nine. Midnight. The roof of the palace. Three broken ribs, and a crown prince sitting next to me with a stolen bottle of wine.", "quiet",
  ["wind"], "tower_night | kai:pain closeup")
L("Lucien", "You're breathing like a broken bellows, Kai.", "dry", [], "tower_night | lucien:smirk closeup flags1")
L("Kai", "That's because I am a broken bellows. With a very good butler's posture.", "deadpan", [], "tower_night | kai:deadpan closeup")
L("Kai_inner", "Below us, in the yard, an old man was waiting with a wooden sword. He'd been waiting since sunset. He would wait until dawn. He had nothing else to do. Literally nothing.", "tense",
  ["footsteps_slow"], "training_yard | hal:calm")
L("Kai_inner", "Over my head, if anyone could see them, there were twenty-three death flags. I could see them now. That was the new rule.", "dread",
  ["sub_drop", "heartbeat"], "tower_night | kai:sad closeup flags23 | red_light")
L("Lucien", "Tell me the truth. Who are you? Not the butler. The other one. The one who looks above people's heads and counts.", "serious",
  [], "tower_night | lucien:serious closeup flags1")
L("Kai_inner", "In the book, the prince never climbs onto roofs. He never steals wine. He never asks that question. The book was very, very far away tonight.", "quiet",
  ["wind"], "tower_night | kai:thoughtful closeup flags23")
L("System", "Difficulty: Hell. World collapse in fifty-one days.", "cold", ["system_chime", "glitch"],
  "tower_night | ui:collapse 51")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Eight days earlier.", "calm", ["page_turn"], "page_turn | title:EIGHT DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_hell", "Day 41: Hell", "manor_night", "dark_pad")
L("Kai_inner", "We came home from the North on the night of day forty. Elsa's captain's badge in her apron pocket. Mira's scarf around my neck. Eleven feet of it.", "warm",
  ["footsteps"], "manor_gate_night | elsa:smile flags2")
L("Kai_inner", "At midnight, the clock in the servants' hall struck twelve. On the thirteenth strike, the world went red.", "dread",
  ["clock", "sub_drop"], "servant_hall_night | kai:shock closeup | red_light")
L("System", "Day forty-one. Difficulty change. Nightmare is over. Welcome to Hell.", "cold", ["system_chime", "glitch"],
  "difficulty | text:HELL")
L("Kai_inner", "In games, Hell mode usually means the monsters hit harder. In this book, it meant the rules got rewritten. And nobody asked me.", "deadpan",
  [], "servant_hall_night | kai:deadpan closeup")
L("System", "Hell rule one. Healing magic no longer works on the Reader.", "cold", ["system_chime"],
  "servant_hall_night | ui:event red")
L("System", "Hell rule two. Chapters now arrive twice as fast.", "cold", ["system_chime"],
  "servant_hall_night | ui:event red")
L("System", "Hell rule three. The Reader can now see his own death flags.", "cold", ["system_chime", "glitch"],
  "servant_hall_night | ui:event red")
L("Kai_inner", "Mira had warned me. Twenty, she said. Still going up. I walked to the mirror in my room. I didn't want to. I did anyway.", "dread",
  ["footsteps_slow"], "mirror | kai:tense closeup")
L("Kai_inner", "Twenty-three. A crown of red, two rows deep, over a butler in a nightshirt. Like a birthday cake for a very bad birthday.", "dread",
  ["heartbeat_fast", "sub_drop"], "mirror | kai:shock closeup flags23 | red_light")
L("Kai_inner", "Every chapter I had broken had pushed back. Every flag I took from someone else had found a new head. Mine.", "quiet",
  [], "mirror | kai:sad closeup flags23")
L("Kai", "Okay. Okay. That's fine. That's a normal number of flags for a man to have.", "nervous", [],
  "mirror | kai:panic closeup flags23")
L("Kai_inner", "There was a knock. Elsa. In a nightgown, with a candle, and a knife, because she is Elsa.", "deadpan",
  ["door_creak"], "servant_room | elsa:serious flags2")
L("Elsa", "The house went cold. Every candle went red for a second. What did you do?", "cold", [],
  "servant_room | elsa:serious closeup flags2")
L("Kai", "Nothing. The world got harder. It's a seasonal thing.", "deadpan", [], "servant_room | kai:deadpan flags23")
L("Kai_inner", "She looked at me for a long time. She couldn't see the flags. But she had spent ten years looking at people who were about to die. She knew the face.", "quiet",
  [], "servant_room | elsa:sad closeup flags2")
L("Elsa", "Go to sleep, Kai. Tomorrow, you will eat breakfast. You will not be heroic before lunch. That's an order from the housekeeper.", "warm",
  [], "servant_room | elsa:calm closeup flags2")
L("Kai_inner", "I did not go to sleep. I counted flags until sunrise. Mine kept bobbing, like they were happy to see me.", "deadpan",
  [], "servant_room | kai:tense closeup flags23")

# ---------------------------------------------------------------------------
scene("s03_ribs", "Day 42: the Saintess's carriage", "garden_day", "investigation")
L("Kai_inner", "Day forty-two. Hell rule two, in action. Seren ran into the kitchen at breakfast with a book under her arm and ink on her nose.", "tense",
  ["footsteps_run", "paper_rustle"], "kitchen | seren:serious")
L("Seren", "Chapter three hundred and two. It moved. It's not in two months anymore. It's today. Noon. The cathedral steps.", "urgent",
  ["page_turn"], "kitchen | seren:serious closeup")
L("Kai_inner", "Chapter three hundred and two. The Saintess's carriage. The horses panic on the cathedral steps. The book gives it one paragraph. Celia gives it a leg.", "dread",
  ["sub_drop"], "book_page | head:CHAPTER_302 | text:THE SAINTESS'S CARRIAGE")
L("Kai", "Elsa. I'm going to be heroic before lunch.", "serious", [], "kitchen | kai:serious closeup flags23")
L("Elsa", "Take bread. Heroes faint without bread.", "dry", [], "kitchen | elsa:calm closeup flags2")
L("Kai_inner", "I ran. Through the lower town, past the bakery, past three men arguing about a chicken. Hell mode did not care about my schedule.", "tense",
  ["footsteps_run", "crowd_panic"], "lower_town | kai:urgent flags23 | speed_lines")
L("Kai_inner", "The cathedral steps. White marble. A white carriage. And Celia, stepping out of it, smiling at a crowd of children, with five flags over her head.", "tense",
  ["crowd_panic"], "cathedral | celia:smile flags5")
L("Kai_inner", "Then a bell rang too loud. The horses screamed. And the carriage came down the steps like a falling house.", "dread",
  ["crash", "impact_big"], "cathedral | crowd_silhouettes | speed_lines | red_light")
L("Kai", "Celia! Move!", "shout", ["footsteps_run"], "cathedral | kai:shout closeup flags23 | speed_lines")
L("Kai_inner", "She didn't move. Saints never move. It's in their description. So I moved for both of us.", "determined",
  ["whoosh", "impact"], "cathedral | kai:determined closeup flags23 | impact_frame")
L("Kai_inner", "I pushed her. She flew. I didn't. The wheel found me instead. There was a sound like someone stepping on a basket of dry sticks. The sticks were me.", "pain",
  ["crash", "impact_big"], "cathedral | kai:pain closeup flags23 | red_light | impact_frame")
L("Kai_inner", "I lay on the marble and looked at the sky. It was a very nice sky. Very blue. Very far away.", "quiet",
  ["heartbeat"], "cathedral | kai:pain closeup flags23")
L("Celia", "Kai! Kai, don't move. I'm here. Light of mercy, hear me.", "panic", ["magic_hum"],
  "cathedral | celia:shock closeup flags5 | gold_light")
L("Kai_inner", "Her hands glowed. Gold. Warm. The same light that had healed half the lower town. It touched my chest. And went out. Like a candle in the rain.", "dread",
  ["magic_flare", "glitch"], "cathedral | celia:shock closeup flags5")
L("Celia", "It's not working. Why isn't it working? It always works!", "panic", [], "cathedral | celia:shock closeup flags5 | red_light")
L("Kai", "Hell rule one. It's not you. It's the difficulty setting.", "pain", [], "cathedral | kai:pain closeup flags23")
L("Kai_inner", "Over her head, a flag twisted. Chapter three hundred and two. It curled up like a burned page, and fell onto the marble next to me.", "awed",
  ["ui_tick_down", "magic_flare"], "cathedral | celia:sad closeup flags4 | gold_light")
L("System", "Death flag removed. Saintess Celia. Five to four.", "cold", ["system_chime"], "cathedral | ui:flags 4")
L("Kai_inner", "And over my head, very politely, a new one appeared.", "dread", ["ui_tick", "sub_drop"],
  "cathedral | kai:pain closeup flags24 | red_light")
L("System", "Death flag added. Reader. Twenty-three to twenty-four. Level up. Level twenty-four.", "cold", ["system_chime", "glitch"],
  "cathedral | ui:level 24")
L("Kai_inner", "The System gave me a level and a flag in the same breath. Like a shop that gives you a free coin and charges you for the bag.", "deadpan",
  [], "cathedral | kai:deadpan closeup flags24")

# ---------------------------------------------------------------------------
scene("s04_infirmary", "Day 42: three ribs", "manor_day", "resolve")
L("Kai_inner", "Three broken ribs. The doctor said it like a weather report. Rest. No running. No laughing. No heroics.", "deadpan",
  ["paper_rustle"], "infirmary | kai:pain flags24")
L("Kai_inner", "I lasted four minutes without laughing. Finn came in wearing a cooking pot as a helmet. He said it was for protection. From what, he couldn't explain.", "smirk",
  ["comedic_sting"], "infirmary | finn:smile flags0")
L("Finn", "I'm guarding you. Elsa said no one gets in without soup. I have the soup. So technically, I'm the only one allowed in.", "smile",
  ["cutlery"], "infirmary | finn:smile closeup flags0")
L("Kai", "Finn. Please. Take off the pot. If I laugh, I die.", "pain", [], "infirmary | kai:pain closeup flags24")
L("Kai_inner", "He didn't take off the pot. I laughed. I almost died. It was worth it.", "warm", [], "infirmary | finn:smile flags0")
L("Kai_inner", "Celia came that evening. She sat by the bed and didn't say anything for a long time. Saints are very good at silence. It's almost a weapon.", "quiet",
  ["door_creak"], "infirmary | celia:sad flags4")
L("Celia", "I've healed a hundred strangers. Fishermen. Thieves. A man who stole the cathedral's candles. I couldn't heal the one person who threw himself under a carriage for me.", "sad",
  [], "infirmary | celia:sad closeup flags4")
L("Kai", "Then don't heal me. Just come back tomorrow. And bring the candle thief. I want to meet him.", "warm", [],
  "infirmary | kai:smile closeup flags24")
L("Celia", "...You're impossible.", "smile", [], "infirmary | celia:smile closeup flags4")
L("Kai_inner", "She came back tomorrow. And the day after. She didn't heal me. She read to me. Badly. Saints are terrible at doing voices.", "warm",
  ["page_turn"], "infirmary | celia:calm flags4")
L("Kai_inner", "Then Aria came. She looked at the bandages the way a blacksmith looks at a cracked sword. Not with pity. With a repair plan.", "serious",
  ["footsteps"], "infirmary | aria:serious flags1")
L("Aria", "You can't fight. Fine. You couldn't fight before either. But now you can't run. In Hell, the one who can't run dies first.", "cold",
  [], "infirmary | aria:serious closeup flags1")
L("Kai", "Thank you, Aria. Very motivating. Have you considered becoming a priest?", "deadpan", [], "infirmary | kai:deadpan flags24")
L("Aria", "I know a man who can teach you to stand. Even with broken ribs. Especially with broken ribs.", "serious",
  [], "infirmary | aria:serious closeup flags1")
L("Kai", "Who?", "curious", [], "infirmary | kai:serious closeup flags24")
L("Aria", "The man who taught me. Hal. The best sword in the kingdom. He lives in a tavern now. He hasn't picked up a sword in twenty years.", "quiet",
  [], "infirmary | aria:sad closeup flags1")
L("Kai_inner", "Hal. I knew that name. I knew it from exactly one page of the book. Chapter twelve. And then, never again.", "thoughtful",
  ["page_turn"], "kai:thoughtful closeup flags24")

# ---------------------------------------------------------------------------
scene("s05_hal", "Day 43: the man the book forgot", "manor_night", "investigation")
L("Kai_inner", "Day forty-three. The Broken Wheel tavern, lower town. Aria carried me there on her back. She said it was faster. She was right. I have never felt less dignified.", "deadpan",
  ["footsteps", "door_creak"], "lower_town_night | aria:smirk flags1")
L("Kai_inner", "In the corner, an old man was playing cards. Alone. White hair. A coat the color of old moss. And over his head, nothing.", "awed",
  ["fire_crackle"], "tavern | hal:calm")
L("Kai_inner", "Not zero. Not one small normal flag. Nothing. Like the space above him had never been written.", "dread",
  ["sub_drop"], "tavern | hal:calm closeup | red_light")
L("System", "Character not found.", "cold", ["system_chime", "glitch"], "tavern | ui:event red")
L("Aria", "Master.", "quiet", [], "tavern | aria:serious closeup flags1")
L("Hal", "Little thief. You got tall. You still hold your elbow too high.", "dry", [], "tavern | hal:smirk closeup")
L("Aria", "I don't.", "angry", [], "tavern | aria:angry closeup flags1")
L("Hal", "You do. You did it when you were eight, when you stole my sword. You did it at ten, when you stole it again. You're doing it now, standing still.", "dry",
  [], "tavern | hal:calm closeup")
L("Kai_inner", "Aria lowered her elbow. Very slightly. I have never seen her obey anyone. Not even Lucien.", "smirk",
  [], "tavern | aria:shock closeup flags1")
L("Aria", "This is Kai. He needs to learn to stand. He has three broken ribs and too many enemies.", "serious", [],
  "tavern | aria:serious flags1")
L("Hal", "I don't teach anymore. I don't do anything anymore. Haven't for twenty years.", "cold", ["paper_rustle"],
  "tavern | hal:calm closeup")
L("Hal", "Nothing happens to me, boy. I don't get sick. I don't get older. I don't even lose at cards. I play alone because the cards stopped caring.", "quiet",
  [], "tavern | hal:sad closeup")
L("Kai_inner", "And then I understood. Chapter twelve. Aria's master leaves the capital. He was never mentioned again. The author forgot him.", "awed",
  ["page_turn"], "book_page | head:CHAPTER_12 | text:NEVER MENTIONED AGAIN")
L("Kai_inner", "He didn't die. He didn't leave. He just stopped being written. And for twenty years, he had been living in the margins.", "quiet",
  [], "tavern | hal:calm closeup | rim_light gold")
L("Kai", "Chapter twelve. You left the capital on the morning after Aria's first tournament. You never came back. Because no one ever wrote you back.", "serious",
  [], "tavern | kai:serious closeup flags24")
L("Kai_inner", "The cards in his hand stopped moving. For the first time in twenty years, something had happened to Hal. Someone had remembered him.", "awed",
  ["sub_drop", "magic_hum"], "tavern | hal:shock closeup | gold_light")
L("Hal", "...How do you know the morning? Nobody knows the morning. I didn't tell anyone.", "shock", [],
  "tavern | hal:shock closeup")
L("Kai", "I read it. I'm a margin writer. I live in the same place you do. Just on the other side of the page.", "quiet",
  [], "tavern | kai:calm closeup flags24")
L("Kai_inner", "Hal put down his cards. He looked at me the way Varn looked at soup. Like something disgusting he might, unfortunately, need.", "smirk",
  [], "tavern | hal:calm closeup")
L("Hal", "Tomorrow. Dawn. Bring your ribs. Bring the little thief. And bring breakfast, because I haven't been hungry in twenty years and I'd like to try.", "dry",
  [], "tavern | hal:smirk closeup")
L("System", "A forgotten character remembered you. Bond with Hal. Level up. Level twenty-five.", "cold", ["system_chime", "magic_flare"],
  "tavern | ui:level 25")

# ---------------------------------------------------------------------------
scene("s06_training", "Days 44–46: how to stand", "garden_day", "light_ostinato")
L("Kai_inner", "Day forty-four. Dawn. The palace yard. Hal ate four eggs, two loaves, and a jar of Elsa's jam. Then he cried a little. He said it was the onions. There were no onions.", "warm",
  ["cutlery"], "training_yard | hal:smile flags0")
L("Kai_inner", "Wait. Zero. Over his head, a small grey zero had appeared. Not a flag. A number. The book had found his page again.", "awed",
  ["ui_tick", "magic_hum"], "training_yard | hal:calm closeup flags0")
L("Hal", "Lesson one. Breathing. You've got three broken ribs. So you breathe like a man with three broken ribs. Small. Low. Here.", "command",
  [], "training_yard | hal:serious flags0")
L("Kai_inner", "He tapped my stomach with the wooden sword. It was like being corrected by a tree.", "deadpan", ["impact_soft"],
  "training_yard | kai:pain closeup flags24")
L("Hal", "Everyone breathes high when they're scared. High breath, high shoulders, high elbow. Then they die. Aria, tell him about your elbow.", "dry",
  [], "training_yard | hal:smirk closeup flags0")
L("Aria", "I will kill you, Master.", "angry", [], "training_yard | aria:angry closeup flags1")
L("Hal", "With that elbow? No.", "dry", ["comedic_sting"], "training_yard | hal:calm closeup flags0")
L("Kai_inner", "Day forty-five. Lesson two. Falling. Hal said every swordsman falls. The good ones fall on purpose.", "calm",
  ["whoosh", "impact_soft"], "training_yard | hal:serious flags0")
L("Hal", "Fall forward, you lose your face. Fall back, you lose your head. Fall sideways, roll, and you get to fall again tomorrow.", "command",
  [], "training_yard | hal:serious closeup flags0")
L("Kai_inner", "I fell sideways forty times. Each time, the ribs said something very rude in a language I didn't know I spoke.", "pain",
  ["impact_soft", "impact_soft"], "training_yard | kai:pain closeup flags24")
L("Kai_inner", "On the forty-first fall, I rolled. Properly. Like a person and not like a sack of laundry. Over my head, one of my flags shivered. Chapter three hundred and nine. He falls from the roof.", "awed",
  ["ui_tick_down", "magic_hum"], "training_yard | kai:shock closeup flags24 | gold_light")
L("Kai_inner", "It didn't fall off. But it bent. Like a flag in the wind. Like a sentence that had started to doubt itself.", "thoughtful",
  [], "training_yard | kai:thoughtful closeup flags24")
L("Kai_inner", "Day forty-six. Lesson three. Standing. Hal said a sword fight is mostly standing in the right place. And a little sword at the end.", "calm",
  [], "training_yard | hal:calm flags0")
L("Hal", "Little thief. Show him.", "command", ["blade_draw"], "training_yard | hal:smirk flags0")
L("Kai_inner", "Aria drew her real sword. Hal kept his wooden one. Aria is the best knight in the kingdom. I have seen her cut an arrow in half. Twice.", "tense",
  ["blade_draw", "heartbeat"], "training_yard | aria:determined closeup flags1 | speed_lines")
L("Kai_inner", "It took three seconds. Hal didn't attack. He just stood somewhere. And then Aria was on the ground, and the wooden sword was resting on her collar.", "awed",
  ["whoosh", "blade_ring", "impact"], "training_yard | hal:calm closeup flags0 | impact_frame")
L("Kai_inner", "And Aria, the iron knight, lay on the ground and laughed like an eight-year-old who had just stolen a sword.", "warm",
  [], "training_yard | aria:smile closeup flags1")
L("Aria", "Twenty years. And you still do the stupid thing with your left foot.", "smile", [], "training_yard | aria:smile flags1")
L("Hal", "The stupid thing with my left foot has never lost.", "smirk", [], "training_yard | hal:smirk closeup flags0")
L("Kai_inner", "Elsa watched from the kitchen window. Finn watched from the roof. Celia watched from the gate, praying for my ribs. The ribs did not seem to be listening.", "smirk",
  [], "training_yard | kai:pain flags24")
