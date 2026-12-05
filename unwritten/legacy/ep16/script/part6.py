# UNWRITTEN Ep. 16 — part 6 (seven o'clock; the System says goodbye; the epilogue; the last page). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s21_seven", "Day 115: six fifty-nine", "manor_dawn", "resolve")
L("Kai_inner", "I woke up in the servants' wing. Narrow bed. Cold floor. A name tag on the chair that said Kai. A clock that said six fifty-eight.", "warm",
  ["clock", "birds"], "servant_room | kai:shock closeup flags0")
L("Kai_inner", "And I ran. Down the corridor. Past the laundry. Past Elsa, who said, don't run, without even turning round. Into the kitchen.", "smirk",
  ["footsteps_run"], "corridor_day | kai:panic closeup flags0 | speed_lines")
L("Kai_inner", "Everyone was there. All of them. Ink on their sleeves. Tired. Alive. Elsa had made breakfast for fourteen, because she'd decided to be optimistic.", "warm",
  ["cutlery"], "kitchen | elsa:smile closeup | gold_light")
L("Hal", "Left foot, boy?", "smirk", [], "kitchen | hal:smirk closeup")
L("Kai", "Left foot, sir.", "smirk", [], "kitchen | kai:smirk closeup flags0")
L("Pip", "Did you give her the invoice? Did she pay? Kai. Did she pay?", "nervous", [], "kitchen | pip:shock closeup")
L("Kai", "She said she'd write the goat a happy ending instead. The goat's a millionaire now. Check the epilogue.", "smirk",
  [], "kitchen | kai:smirk closeup flags0")
L("Pip", "That's... acceptable. That's actually very acceptable.", "smirk", ["comedic_sting"], "kitchen | pip:smile closeup")
L("Rook", "Told you. Terrible odds. Never lose on terrible odds.", "smirk", ["cards"], "kitchen | rook:smirk closeup")
L("Vesper", "Three elbows, boy?", "dry", [], "kitchen | vesper:smirk closeup")
L("Kai", "Two. I counted.", "smirk", [], "kitchen | kai:smile closeup flags0")
L("Corvin", "Welcome back, Kai. Did you speak slowly? Did you say true things? Did she offer you tea?", "warm",
  [], "kitchen | corvin:smile closeup")
L("Kai", "I made the coffee, sir. But yes. All three.", "warm", [], "kitchen | kai:warm closeup flags0")
L("Finn", "Kai! You're back! Is it Saturday? It feels like a Saturday. Everything feels like a Saturday now!", "smile",
  ["footsteps_run"], "kitchen | finn:smile closeup")
L("Celia", "The Church would like it recorded that the Co-Author returned on the third day. We're going to make a very big deal of that.", "smile",
  [], "kitchen | celia:smile closeup")
L("Kai", "It was one night, Celia.", "deadpan", [], "kitchen | kai:deadpan closeup flags0")
L("Celia", "Not in the Church's version.", "smirk", ["comedic_sting"], "kitchen | celia:smirk closeup")
L("Kai_inner", "I made the coffee. My hands were shaking so badly I spilled half of it. Elsa moved a cup two centimetres to the left. Then another one. Then all of them.", "warm",
  ["cup"], "kitchen | elsa:smirk closeup")
L("Kai_inner", "I carried it up to the roof. He was already there. Of course he was. Princes always arrive first when it matters.", "warm",
  ["footsteps", "birds"], "roof_dawn | lucien:calm closeup flags0")
L("Lucien", "You're late.", "smirk", [], "roof_dawn | lucien:smirk closeup flags0")
L("Kai", "It's six fifty-nine.", "smirk", [], "roof_dawn | kai:smirk closeup flags0")
L("Lucien", "Exactly. Usually you're early. I was worried.", "warm", [], "roof_dawn | lucien:smile closeup flags0 | gold_light")
L("Kai_inner", "He took the cup. He drank it. He said it was too bitter. He finished it. And then, for the first time since I've known him, he didn't look out of the window.", "warm",
  ["cup"], "roof_dawn | lucien:warm closeup flags0 | gold_light")
L("Lucien", "Welcome home, Kai.", "warm", [], "roof_dawn | lucien:smile closeup flags0 | gold_light")
L("Kai_inner", "Then Seren came up the stairs. And I held out the flask. And she knew. Before she even opened it, she knew.", "warm",
  ["footsteps"], "roof_dawn | seren:shock closeup")
L("Kai", "She says it's not too salty. She says it has never once been too salty. And she says you can stay. Wherever the words matter. Mum said so.", "warm",
  [], "roof_dawn | kai:warm closeup flags0 | gold_light")
L("Kai_inner", "Seren drank the whole flask on the roof, crying into it. She says that made it saltier. She says that proves her point.", "warm",
  ["cup"], "roof_dawn | seren:warm closeup | gold_light")
L("Seren", "I told you. Kai comes back. The book learned the words.", "smirk", [], "roof_dawn | seren:smile closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s22_system", "The System says goodbye", "manor_dawn", "resolve")
L("Kai_inner", "And at seven fifteen, a blue window opened in the air in front of me. The way it had a thousand times. I flinched out of habit.", "curious",
  ["system_chime"], "roof_dawn | kai:shock closeup flags0")
L("System", "Book status: complete. Death flags in the world: zero. Difficulty: none.", "cold",
  ["system_chime"], "roof_dawn | ui:flags 0")
L("System", "The System is no longer required. A finished story does not need anyone to keep score.", "cold",
  ["system_chime"], "system_world | ui:exp")
L("Kai", "You're leaving?", "shock", [], "roof_dawn | kai:shock closeup flags0")
L("System", "Affirmative. Final report follows. Days survived: one hundred and fifteen. Deaths avoided: all of them. Coffees made: one hundred and twelve.", "cold",
  ["ui_tick", "ui_tick", "ui_tick"], "system_world | ui:level 50")
L("System", "Experience gained in total: one. It was, statistically, a very good one.", "cold",
  ["system_chime"], "system_world | ui:exp")
L("System", "Personal note. Not required by protocol. It has been an honour to annoy you, Kai.", "warm",
  ["system_chime", "magic_hum"], "system_world | gold_light")
L("Kai", "You too. Really. Thank you. For every countdown. I hated all of them.", "warm",
  [], "roof_dawn | kai:smile closeup flags0 | gold_light")
L("System", "Noted. Logging off. Difficulty: life. Good luck. You will not need it.", "warm",
  ["system_chime", "whoosh"], "roof_dawn | gold_light")
L("Kai_inner", "And the blue window folded itself up like a letter, and flew away over the roofs. Nothing ever told me how many days I had left again.", "warm",
  ["whoosh", "birds"], "roof_dawn | kai:warm closeup flags0 | gold_light")

# ---------------------------------------------------------------------------
scene("s23_epilogue", "Epilogue: the rest of the book", "manor_dawn", "light_ostinato")
L("Kai_inner", "That's the end of the story, really. But books have epilogues. And she wrote us a good one. So here it is. Fast. Out of order. With my hands.", "warm",
  ["page_turn"], "page_turn | title:EPILOGUE")
L("Kai_inner", "Three years later, Lucien was crowned in the great cathedral. In a coat Elsa had been sewing in secret since day sixty.", "warm",
  ["bell_distant", "crowd_panic"], "coronation | lucien:smile closeup | gold_light")
L("Kai_inner", "His first law as king was coffee at seven. For everyone. Nationwide. The farmers complained. Then they tried it.", "smirk",
  ["comedic_sting"], "coronation | lucien:smirk closeup | gold_light")
L("Lucien", "And my second law. Nobody in this kingdom goes anywhere alone. Not to war. Not to the doctor. Not down any stairs. Ever.", "determined",
  [], "coronation | lucien:determined closeup | gold_light")
L("Kai_inner", "After the ceremony, he found me in the kitchen. Still in the crown. He took it off and put it on the table next to the coffee pot, like a hat.", "warm",
  ["cup"], "kitchen | lucien:smile closeup | gold_light")
L("Lucien", "It's heavy, Kai. Nobody tells you. It's made of the same gold as that charter. Coffee at seven, and a kingdom. Same ink.", "warm",
  [], "kitchen | lucien:warm closeup | gold_light")
L("Kai", "You'll be good at it. You've got a terrible butler to keep you humble.", "smirk", [], "kitchen | kai:smirk closeup")
L("Kai_inner", "I stayed a butler. Head butler, eventually. With a name tag. It said Kai. Nobody ever called me butler number two again. Elsa made sure of it. She had a list.", "warm",
  [], "name_tag | text:KAI")
L("Kai_inner", "Oh. And on the morning of the coronation, Elsa finally told him. The fever. The door. Seven years old. She told him in one sentence, very fast, while fixing his collar, and then left the room.", "warm",
  [], "coronation | elsa:calm closeup | gold_light")
L("Kai_inner", "Lucien stood very still. Then he went and found her. He moved her teacup two centimetres to the left. She cried for the whole ceremony. She says it was the incense.", "warm",
  ["cup"], "coronation | lucien:warm closeup | gold_light")
L("Kai_inner", "Elsa ran the palace for thirty more years. She never once said she was proud of anybody. The palace has the tidiest cups in the history of the world.", "smirk",
  ["cup"], "great_hall | elsa:smirk closeup | gold_light")
L("Elsa", "Kai. The new king's coffee. Seven o'clock. You're the head butler now, which means if you're late, the fine is two silver.", "dry",
  [], "great_hall | elsa:deadpan closeup")
L("Kai", "Elsa, it's six fifty-nine.", "smirk", [], "great_hall | kai:smirk closeup")
L("Elsa", "Then why are you still talking to me?", "warm", ["comedic_sting"], "great_hall | elsa:smile closeup | gold_light")
L("Kai_inner", "Hal finally retired. Then un-retired. Then retired again. He spends his mornings teaching knights to stop writing poetry with their left foot.", "smirk",
  ["blade_swing"], "training_yard | hal:smile closeup")
L("Kai_inner", "His best student talks too much. He's the best knight in the kingdom. His name is Finn. His mum came to the ceremony and cried the whole way through.", "warm",
  ["blade_ring"], "training_yard | finn:smile closeup | gold_light")
L("Kai_inner", "Pip's bank is the biggest in the country. The goat is still its first customer. The loan has never been repaid. Pip says it's a matter of principle now.", "smirk",
  ["chips"], "manor_spring | pip:smirk closeup")
L("Kai_inner", "Rook opened a card school for orphans. He loses every game to the children. On purpose. They know. They let him think they don't.", "warm",
  ["cards"], "manor_spring | rook:smile closeup")
L("Kai_inner", "Corvin and Vesper run the Academy together. They argue every single day. The students run a betting pool on who wins. Rook runs the betting pool.", "smirk",
  [], "library | corvin:smirk closeup")
L("Vesper", "We moved the Archive upstairs, boy. It has windows. I complain about the light every morning. It's the best part of my day.", "dry",
  [], "library | vesper:smile closeup | gold_light")
L("Kai_inner", "Celia's church changed its one prayer. It used to be, may the Author be merciful. Now it's four words long. Thank you for reading.", "warm",
  ["bell_distant"], "cathedral | celia:smile closeup | gold_light")
L("Kai_inner", "And Seren. Hana. She teaches literature at the Academy. Her students say she's terrifying and fair. She writes books now. Her own ones.", "warm",
  [], "manor_spring | seren:smile closeup | gold_light")
L("Kai_inner", "In her books, when people say a sentence, things happen. Every single time. She says that's not fantasy. She says that's just good writing.", "warm",
  [], "manor_spring | seren:warm closeup | gold_light")
L("Kai_inner", "Oh, and on a Saturday in the first summer, Finn finally dug the worms. I finally brought the sandwiches. We went fishing.", "warm",
  ["birds"], "lake | finn:smile closeup | gold_light")
L("Finn", "Kai! It's over! It's actually over! I told you we'd go fishing when it was over!", "smile",
  [], "lake | finn:smile closeup | gold_light")
L("Kai_inner", "A tall man in an ordinary hat was already sitting at the end of the pier. He was very bad at fishing. He said it was the happiest he'd ever been.", "warm",
  ["birds"], "lake | king:smirk closeup | gold_light")
L("HollowKing", "I've caught nothing for three hours, little butler. It's wonderful. Nobody needs me to win.", "warm",
  [], "lake | king:smirk closeup | gold_light")

L("Kai_inner", "One evening, years in, Seren and I sat on the roof with two coffees. I finally asked what she'd written on the back of the page. The two words.", "quiet",
  ["wind"], "rooftop_night | kai:calm closeup")
L("Seren", "You know what they were. A friend. Send him a friend. I'd worked it out on day ninety-one.", "smirk",
  [], "rooftop_night | seren:smirk closeup")
L("Kai", "And you sat on them for nine days. Because you were scared it would mean I was only sent for somebody else.", "quiet",
  [], "rooftop_night | kai:calm closeup")
L("Seren", "I was wrong about that. Nobody's only sent for somebody else. Being someone's friend isn't a job you do instead of being you. It's how you find out who you are.", "warm",
  [], "rooftop_night | seren:warm closeup | gold_light")
L("Kai_inner", "Then she drank both coffees. Including the one for fires. Some things never change. Thank goodness.", "warm",
  ["cup", "comedic_sting"], "rooftop_night | seren:smile closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s24_outside", "Epilogue: the other side", "city_rain", "resolve")
L("Kai_inner", "On the other side of the page, in a world with buses and soup, a book came out.", "warm",
  ["page_turn"], "bookshop")
L("Kai_inner", "Crown of Ash. Complete. Four hundred and twelve chapters. Seven hundred pages. It's in the window of a small bookshop by the river. Next to a red door.", "warm",
  ["bell_distant"], "manuscript")
L("Kai_inner", "On the first page, there's a dedication. It's three lines long. Hana's mother has it framed above the soup pots.", "warm",
  [], "letter | text:For the two readers who stayed. / And for Seventeen, who came back.")
L("Kai_inner", "Tom drives the night bus. Line seventeen. He keeps the book on the dashboard. He reads it on his breaks. From the beginning again. Slowly, this time.", "warm",
  ["wind"], "night_bus | cassius:smile closeup | gold_light")
L("Kai_inner", "Sometimes a passenger falls asleep on the front seat with a book in their lap. He doesn't wake them at the last stop. He lets them finish the chapter.", "warm",
  [], "night_bus | cassius:calm closeup | gold_light")
L("Kai_inner", "The Author sleeps now. Eight hours. Most nights. There's a plant on her desk. It's enormous. It's taken over a whole shelf. She waters it on Tuesdays.", "warm",
  ["birds"], "author_dawn | gold_light")
L("Kai_inner", "Sometimes readers write to her. Long messages. About the prince who didn't go alone. About the butler. About the goat, mostly. The goat is very popular.", "smirk",
  ["ui_tick", "comedic_sting"], "author_dawn | gold_light")
L("Kai_inner", "She answers all of them. Every single one. Slowly. In a hand that leans left. She says that's the least an Author can do. She says readers are the other half of the sentence.", "warm",
  ["keyboard"], "author_dawn | gold_light")
L("Kai_inner", "She's writing something new. A different book. Different people. She doesn't write about us anymore.", "quiet",
  ["keyboard"], "author_dawn")
L("Kai_inner", "She doesn't need to. We're finished. And I've learned that's the nicest thing you can say about a story. Not that it ended. That it was finished.", "warm",
  [], "author_dawn | gold_light")

# ---------------------------------------------------------------------------
scene("s25_end", "The last page", "manor_dawn", "resolve")
L("Kai_inner", "Years later. A roof. Sunset. Two old men with two cups. One for drinking. One for putting out fires. We've never needed the second one. We bring it anyway.", "warm",
  ["wind", "birds"], "roof_dawn | lucien:smile closeup | gold_light")
L("Lucien", "Coffee or tea, Kai?", "warm", [], "roof_dawn | lucien:smile closeup | gold_light")
L("Kai", "Coffee, Lucien. It was always coffee.", "warm", [], "roof_dawn | kai:smile closeup | gold_light")
L("Kai_inner", "My name is Kai. I was butler number two in a book I read on the last train. I was supposed to die in chapter three.", "warm",
  [], "roof_dawn | kai:warm closeup | gold_light")
L("Kai_inner", "I didn't. I made coffee instead. Every morning. At seven. For a prince who was supposed to go alone, and never did.", "warm",
  [], "roof_dawn | lucien:warm closeup | gold_light")
L("Kai_inner", "This is the last page. There's nothing written after it. I checked. Nothing unfinished. Nothing waiting. Nothing left unwritten.", "warm",
  ["page_turn"], "manuscript")
L("Kai_inner", "Thank you for reading.", "warm", ["magic_hum"], "roof_dawn | kai:smile closeup | gold_light")
L("none", "", "neutral", ["page_turn", "magic_flare"], "page_turn | title:THE END", dur=4.5)
