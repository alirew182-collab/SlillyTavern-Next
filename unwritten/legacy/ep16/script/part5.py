# UNWRITTEN Ep. 16 — part 5 (dawn: the Author writes the last chapter; the Unwritten Chapter empties; Kai's own ending; the plant). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s17_write", "Five a.m.: how to end a book", "rain_room", "climax")
L("Kai_inner", "She read Tom's comment three times. Then she read it out loud, once, in a very small voice. Then she wiped her face on one of the blankets.", "quiet",
  ["ui_tick"], "author_room")
L("Author", "He's never been wrong before. Not once in four hundred chapters. That was the whole reason I listened to him.", "quiet",
  [], "author_room")
L("Kai", "He's not wrong now. He's just finished. He finally got to the end of something.", "warm",
  [], "author_room | kai:warm closeup flags0")
L("Author", "One hour, the outline says. One hour, and he's at the bottom of the stairs. I can't write it out. It's load-bearing. If I pull Lucien out, the whole chapter collapses.", "panic",
  ["clock"], "author_room | red_light")
L("Kai", "Then don't pull him out. Why does somebody have to close the door from the inside?", "serious",
  [], "author_room | kai:serious closeup flags0")
L("Author", "Because the room is full. Everything I never finished. A book can't end with that many open doors in it.", "serious",
  [], "author_room")
L("Kai_inner", "And there it was. Small. Boring. True. Like coffee at seven.", "awed",
  ["magic_hum", "riser_long"], "author_room | kai:shock closeup flags0 | gold_light")
L("Kai", "Then empty it. Don't close the room. Finish everything in it. One sentence each. An empty room doesn't need a door.", "determined",
  [], "author_room | kai:determined closeup flags0 | gold_light")
L("Author", "There are hundreds of them in there. Thousands. Every half-chapter since I was fifteen.", "shock", [], "author_room")
L("Kai", "Then we'd better make more coffee.", "smirk", ["cup"], "author_room | kai:smirk closeup flags0")
L("Kai_inner", "So we did. She typed. I made coffee. Five of them. She drank all five. I think, in a hundred days, she's the only person who's ever out-drunk Seren.", "warm",
  ["keyboard", "cup"], "author_room | gold_light")
L("Kai_inner", "And she started at the bottom of the Archive. With the oldest thing down there. With a boy she wrote under the covers with a torch.", "quiet",
  ["keyboard"], "quill_write | text:Aren, the first hero, put down his sword at last, and he was not angry.")
L("Kai_inner", "Seren told me what that looked like from inside. The bench on the platform. The stationmaster's cap. The tall dark king made of torn paper.", "awed",
  ["magic_flare", "wind"], "ink_throne | king:shock closeup | gold_light")
L("HollowKing", "Oh. Oh, she's... she's writing me. She remembered my name.", "awed", [], "ink_throne | king:calm closeup | gold_light")
L("Kai_inner", "The crown of torn paper turned into an ordinary hat. The black cloak turned into a coat. And the hole in the middle of him, the hungry one, closed. Like a page being turned the right way.", "awed",
  ["magic_hum", "page_turn"], "archive_blank | gold_light")
L("HollowKing", "Tell her thank you. And tell her... I think I'd like to go fishing. I never got to. She always had me fighting.", "warm",
  [], "archive_blank | king:smirk closeup | gold_light")
L("Kai_inner", "Then the next one. A knight with no name, from a draft when she was seventeen. She gave him a name and a farm.", "warm",
  ["keyboard"], "archive_blank | gold_light")
L("Kai_inner", "A girl who was supposed to be the villain in chapter ninety, and wasn't. She gave her a bakery and a very good rival.", "warm",
  ["keyboard"], "archive_blank | gold_light")
L("Kai_inner", "A whole city she'd deleted because the map didn't fit. She gave it back its river.", "awed",
  ["keyboard", "wind"], "archive_blank | gold_light")
L("Author", "Odile. The House of Lark. I always meant to give her a holiday. She's never once had a day off in four hundred chapters.", "warm",
  ["keyboard"], "casino | gold_light")
L("Kai_inner", "So Madame Odile closed the House of Lark for a week. The first time in a hundred years. She went to the seaside, and lost at cards to a fisherman. She said it was marvellous.", "smirk",
  ["cards", "comedic_sting"], "lark_bridge | gold_light")
L("Author", "Dorian. The rival. I left him in chapter two hundred, sulking at a window. That's no way to leave anyone.", "quiet",
  ["keyboard"], "author_room")
L("Kai_inner", "Dorian stopped sulking, walked down to the lower town, and opened a fencing school. For people who'd always come second. It was very popular.", "warm",
  [], "lower_town | gold_light")
L("Author", "And the Saintess. And the maid in the north. And the boy with the sticky boots. Oh, the boy with the sticky boots. He keeps asking to go fishing.", "warm",
  ["keyboard"], "author_room | gold_light")
L("Kai", "He does. Every single chapter. Write him a Saturday.", "smile", [], "author_room | kai:smile closeup flags0 | gold_light")
L("Author", "I'll write him all the Saturdays.", "warm", ["keyboard"], "author_room | gold_light")
L("Kai_inner", "One sentence each. True ones. Small ones. Hundreds of them. Every unfinished thing at the bottom of the book got up off the platform, and went home.", "awed",
  ["magic_flare", "riser_long"], "archive_blank | gold_light | speed_lines")
L("System", "Unwritten Chapter: emptying. Unfinished objects: four hundred. Two hundred. Forty. Four.", "cold",
  ["system_chime", "ui_tick_down"], "archive_blank | ui:exp")
L("Kai_inner", "And inside, at the bottom of the stairs, eleven people holding a prince felt the floor go warm.", "warm",
  ["magic_hum"], "archive | seren:shock closeup | gold_light")
L("Lucien", "Seren. The door. It's... it's empty. There's nothing to close.", "shock", [], "archive | lucien:shock closeup flags3 | gold_light")
L("Seren", "Then don't close it. Leave it open. Let the light in. That's what you do with an empty room.", "warm",
  [], "archive | seren:warm closeup | gold_light")
L("System", "Outline overwritten by Author. Chapter four hundred and ten, revised.", "cold",
  ["system_chime", "magic_flare", "impact_big"], "archive | lucien:shock closeup flags3 | gold_light | impact_frame")
L("System", "Death flags removed: three. Remaining: zero. The Unwritten Chapter is empty.", "cold",
  ["system_chime", "impact_big"], "archive | lucien:smile closeup flags0 | gold_light | levelup")
L("Kai_inner", "Elsa's laundry pen sentence, the one on his sleeve, the one the book had refused, lit up gold. Seren said Elsa pretended not to be smug about it. She failed.", "smirk",
  ["magic_hum", "comedic_sting"], "book_page | head:CHAPTER_410 | text:Lucien does not go alone. | glow")
L("Vesper", "Three hundred years. Three hundred years I kept that door. And she emptied it in an hour with a butler making coffee.", "dry",
  [], "archive | vesper:deadpan closeup | gold_light")
L("Vesper", "I'd like to go upstairs now, please. Permanently. I hear there are windows.", "warm",
  [], "archive | vesper:smile closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s18_last_thing", "The last unfinished thing", "rain_room", "dark_pad")
L("Kai_inner", "The System counted down to zero. Almost. The number in the corner of the screen stopped at one.", "dread",
  ["ui_tick", "sub_drop"], "system_world | ui:collapse 1")
L("System", "Unfinished objects remaining: one. A reader who left the book.", "cold", ["system_chime"], "system_world | ui:exp")
L("Kai_inner", "Oh. Of course. It was me. I was the last unfinished thing. Half in the book and half out. A man with a framed card and nowhere to sit.", "quiet",
  ["heartbeat"], "author_room | kai:sad closeup flags0")
L("Author", "I can write you back in. One sentence. I know exactly which one. But you should know what it means.", "serious",
  [], "author_room")
L("Author", "You'd be a character. For good. You'd grow old when I write you old. You'd never see this world again. Your flat. Your train. Your phone at a hundred percent.", "serious",
  [], "author_room")
L("Author", "Or I write, the reader went home, and he was fine. And you stay here. And you're fine. And I close the book, and it's a good ending, and nobody pays.", "quiet",
  [], "author_room")
L("Kai_inner", "It was a good offer. Honestly. A safe one. The kind of ending you put a ribbon on.", "quiet",
  [], "city_rain | kai:serious closeup flags0")
L("Kai", "Can I have an hour? I need to go home first. There's something I left there.", "quiet", [], "author_room | kai:calm closeup flags0")

L("Kai_inner", "I walked down the forty-two steps. Past the soup shop, closed now, with its chairs on the tables. Along the river. The sky was going grey at the edges. Not ink grey. Morning grey.", "quiet",
  ["footsteps_slow", "wind"], "city_rain | kai:serious closeup flags0")
L("Kai_inner", "Nobody looked at me. A man in a butler's suit, at five in the morning, holding a framed index card. Nobody looked. That's the thing about this world. You can be anything. Nobody checks.", "quiet",
  [], "city_rain | kai:calm closeup flags0")

# ---------------------------------------------------------------------------
scene("s19_plant", "Dawn: the plant", "manor_dawn", "resolve")
L("Kai_inner", "My flat was exactly as I'd left it. One room. One bed. One pile of books. And on the windowsill, one plant, which had given up.", "quiet",
  ["door_creak", "footsteps_slow"], "kai_flat")
L("Kai_inner", "A hundred and thirteen days without water. Brown leaves. Grey soil. It looked like a death flag that had learned to sit in a pot.", "dry",
  [], "kai_flat | kai:deadpan closeup flags0")
L("Kai_inner", "I'd lived here for three years. I tried to think of one thing that had happened in this room. One sentence. And I couldn't think of a single one.", "quiet",
  [], "kai_flat | kai:sad closeup flags0")
L("Kai_inner", "Not because my life was bad. It wasn't. It was just quiet. Tom was right about that. Alone isn't brave. It's just quiet.", "quiet",
  ["wind"], "kai_flat | kai:serious closeup flags0")
L("Kai_inner", "I watered the plant anyway. Out of habit. Butlers water things. And I sat there and watched the soil drink, for a long time.", "quiet",
  ["cup"], "kai_flat | kai:calm closeup flags0")
L("Kai_inner", "And at the very bottom of the stem, under all the brown, there was one green leaf. Tiny. Stubborn. Like a very stubborn plant.", "awed",
  ["magic_hum"], "kai_flat | kai:shock closeup flags0 | gold_light")
L("Kai_inner", "It hadn't given up. It was just waiting for somebody to come back.", "warm",
  [], "kai_flat | kai:warm closeup flags0 | gold_light")
L("Kai_inner", "I wrote a note for the landlord. Three lines. Here's the rent. Here's the key. Thank you for the flat, it was very quiet. Then I signed it. Kai. In a hand that leaned right.", "warm",
  ["quill"], "letter | text:Rent enclosed. Key on the table. / Thank you. It was very quiet. — Kai")
L("Kai_inner", "I sat there until the sun came up. Then I took the pot, the card and Elsa's scarf. And I walked back across town. I didn't take the bus. I wanted to remember the way.", "warm",
  ["footsteps", "birds"], "city_rain | kai:warm closeup flags0 | gold_light")

# ---------------------------------------------------------------------------
scene("s19b_tom", "Seven a.m.: Seventeen knocks", "city_rain", "resolve")
L("Kai_inner", "Outside her building, there was a bus. A whole bus. Line seventeen. Parked on the pavement, which I'm fairly sure is illegal in both worlds.", "smirk",
  ["birds"], "city_rain | kai:smirk closeup flags0")
L("Kai_inner", "And outside the sticky-note door stood a bus driver called Tom. Three coffees from the soup shop, in a cardboard tray.", "warm",
  ["footsteps_slow"], "author_dawn | cassius:calm closeup")
L("Cassius", "Morning, butler. Hana's mum gave me these. She said the girl upstairs drinks five a night. I should stop being a coward and bring her a sixth.", "dry",
  ["cup"], "author_dawn | cassius:deadpan closeup")
L("Kai_inner", "The Author opened the door. The most famous commenter in the world, and the woman he'd commented at for six years. Over a cardboard tray.", "awed",
  ["door_creak"], "author_dawn")
L("Author", "You're Seventeen.", "shock", [], "author_dawn")
L("Cassius", "Tom. I was wrong. I came to say it out loud. Comments don't count. Seren taught him that, and he taught me.", "quiet",
  [], "author_dawn | cassius:serious closeup")
L("Author", "You weren't wrong about everything. You were right that it had to cost something.", "quiet", [], "author_dawn")
L("Cassius", "It did cost something. It cost you a night's sleep and a butler five coffees. That's the right price for a happy ending. I just didn't know it was for sale.", "warm",
  [], "author_dawn | cassius:smile closeup | gold_light")
L("Kai_inner", "And then nobody knew what to say. So we drank the coffee. Three people in a doorway at seven in the morning. No System at all. The nicest silence I've ever heard.", "warm",
  ["cup", "birds"], "author_dawn | gold_light")

# ---------------------------------------------------------------------------
scene("s20_choice", "Seven a.m.: the choice", "manor_dawn", "resolve")
L("Kai_inner", "When I got back, the sun was coming through her window. The rain had stopped. The tea was still cold. Some things are canon.", "warm",
  ["birds"], "author_dawn")
L("Kai", "This is for you. Water it on Tuesdays. It's very stubborn. You'll get on.", "warm",
  [], "author_dawn | kai:smile closeup flags0")
L("Author", "You're going back.", "quiet", [], "author_dawn")
L("Kai", "I'm going back.", "warm", [], "author_dawn | kai:warm closeup flags0 | gold_light")
L("Kai", "Not because this world is bad. It's not. It's got soup, and buses, and Tom, and you. But I spent three years in that room, and nothing happened.", "quiet",
  [], "author_dawn | kai:calm closeup flags0")
L("Kai", "And I spent a hundred days in your book, and people said my name. Every day. Out loud. Even when they were angry. Especially when they were angry.", "warm",
  [], "author_dawn | kai:warm closeup flags0 | gold_light")
L("Kai", "And somebody in there is waiting for coffee. I promised. It's in the house charter. In gold ink. Under fire safety.", "smirk",
  [], "author_dawn | kai:smirk closeup flags0")
L("Author", "What do I write? What's the sentence? You're the one who's good at them.", "quiet", [], "author_dawn")
L("Kai", "You know it. You already wrote it once. In chapter four hundred. Just take out the word tomorrow.", "warm",
  [], "author_dawn | kai:warm closeup flags0")
L("Author", "Will I ever see you again?", "quiet", [], "author_dawn")
L("Kai", "Every time somebody opens the book. Chapter three. I'm the butler in the corridor. Look for me. I'll be the one walking round the chandelier.", "warm",
  [], "author_dawn | kai:smile closeup flags0")
L("Kai_inner", "She looked at me for a long time. Then she laughed, the way Hana's mother laughed. And she typed it. Slowly. One word at a time. The way Corvin taught us.", "warm",
  ["keyboard", "riser_long"], "author_dawn | gold_light")
L("Kai_inner", "At seven, Kai makes Lucien coffee.", "warm", ["quill", "magic_flare"], "quill_write | text:At seven, Kai makes Lucien coffee.")
L("Author", "There's no date on it. No tomorrow. It just keeps being true. Every day. Forever. Is that... is that alright?", "quiet",
  [], "author_dawn")
L("Kai", "That's the best job I've ever had.", "warm", [], "author_dawn | kai:smile closeup flags0 | gold_light")
L("Kai_inner", "And then, because she's an Author, and she'd waited two years to do it, she added one more line. Just for me.", "warm",
  ["keyboard"], "author_dawn | gold_light")
L("Author", "And in his hands, he carried a flask of soup, which was not too salty.", "smirk",
  ["magic_hum"], "quill_write | text:And in his hands, a flask of soup. (Not too salty.)")
L("Kai_inner", "The room went bright. Brighter than morning. I heard a train. I heard a bell. I heard, very far away, somebody saying my name.", "awed",
  ["bell_distant", "whoosh", "riser_long"], "author_dawn | kai:shock closeup flags0 | gold_light")
L("Author", "Kai. Thank you. For the coffee.", "warm", [], "author_dawn | gold_light")
L("Kai_inner", "She didn't mean the coffee. We both knew. Neither of us said it. That's how butlers and authors work, it turns out.", "warm",
  ["magic_flare", "whoosh"], "fade_black")
