# UNWRITTEN Ep. 16 — part 3 (the other side: the train, the night bus, Hana's mother, the Author's door). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s10_wake", "The other side: last stop", "train", "dark_pad")
L("Kai_inner", "Last stop, said the tired man on the speaker. The train sighed and opened its doors onto a platform that smelled of rain and chips.", "quiet",
  ["ui_tick", "door_slam"], "train_night | kai:shock closeup flags0")
L("Kai_inner", "A hundred and thirteen days. That's how long I'd been gone. I checked my phone. Missed calls: zero. Messages: one. From my landlord.", "deadpan",
  ["ui_tick"], "train_night | kai:deadpan closeup flags0")
L("Kai_inner", "It said, the rent. That was the whole message. He wasn't a man who wasted words. In the book, he'd have been a very powerful wizard.", "smirk",
  ["comedic_sting"], "train_night | kai:smirk closeup flags0")
L("Kai_inner", "Nobody had noticed I was gone. I'd known that. I'd known it on the first day. I woke up as butler number two, and nobody missed butler number one either.", "quiet",
  [], "train_night | kai:sad closeup flags0")
L("Kai_inner", "But it's different when the world tells you out loud. With a phone at one hundred percent, so you can't even blame the battery.", "quiet",
  ["wind"], "city_rain | kai:sad closeup flags0")
L("Kai_inner", "I tried to buy a coffee at the station kiosk. I held out a silver coin. It had a king's face on it. The man behind the counter looked at it for a long time.", "smirk",
  ["chips"], "train_night | kai:nervous closeup flags0")
L("Kai_inner", "Then he said, that's a lovely prop, mate, it's still three pounds. I didn't have three pounds. I had an ace of hearts and a lunch made by a maid.", "deadpan",
  ["comedic_sting"], "train_night | kai:deadpan closeup flags0")
L("Kai_inner", "He gave me the coffee anyway. He said I looked like I'd had a long night. I said, four months. He said, same.", "warm",
  ["cup"], "train_night | kai:smile closeup flags0")
L("Kai_inner", "No System. No flags. No name over anyone's head. Just rain, and a street, and a bus stop with a timetable glowing in the dark.", "quiet",
  ["wind"], "city_rain")
L("Kai_inner", "Line seventeen. Night service. Next bus: two minutes. I had Elsa's lunch, Rook's card, Pip's invoice and a prince's framed index card. I felt ready for anything.", "dry",
  ["footsteps"], "city_rain | kai:smirk closeup flags0")

# ---------------------------------------------------------------------------
scene("s11_bus", "Line seventeen", "train", "investigation")
L("Kai_inner", "The bus pulled up. The doors hissed. And the driver looked up from his little cabin, and smirked.", "tense",
  ["whoosh", "door_slam"], "night_bus | cassius:smirk closeup")
L("Kai_inner", "He was older than Cassius. Greyer. Tireder. His uniform had a coffee stain shaped like a country. But the smirk was exactly the same.", "awed",
  [], "night_bus | cassius:calm closeup")
L("Cassius", "Well. The butler. In the suit and everything. You do know it's a two-pound fare? They don't take silver.", "smirk",
  [], "night_bus | cassius:smirk closeup")
L("Kai", "Night reader seventeen. Line seventeen. You weren't hiding very hard.", "smirk", [], "night_bus | kai:smirk closeup flags0")
L("Cassius", "Nobody looks at the bus driver, Kai. I've been driving this route for seventeen years. You've been on this bus. Twice. You didn't look.", "dry",
  [], "night_bus | cassius:deadpan closeup")
L("Kai_inner", "He was right. I hadn't. I sat on the front seat with the framed card on my knees. The bus pulled out into the rain.", "quiet",
  ["wind"], "night_bus | kai:serious closeup flags0")
L("Kai", "Why, Cassius? You stood on the roof. You looked back at the manor. I saw you. Why do you want him to go alone?", "serious",
  [], "night_bus | kai:serious closeup flags0")
L("Cassius", "Tom. My name's Tom. Cassius was the one in the book. Out here I'm Tom, and Tom drives a bus.", "cold",
  [], "night_bus | cassius:serious closeup")
L("Cassius", "Because it's honest. Out here, Kai, people don't get a co-author bonus. They get a phone call at three in the morning. And then they get quiet.", "cold",
  [], "night_bus | cassius:serious closeup | red_light")
L("Cassius", "My wife read that book with me. Chapters one to two hundred. Then she stopped. Not because she got bored.", "quiet",
  ["heartbeat"], "night_bus | cassius:calm closeup")
L("Kai_inner", "He didn't say anything else about it. He didn't need to. The windscreen wipers said it for him. Back and forth. Back and forth.", "quiet",
  ["wind"], "night_bus | kai:sad closeup flags0")
L("Cassius", "A story where nobody pays is a lie, butler. I'm too old to be lied to by books I love. If somebody has to go, let it be written. Let it count.", "cold",
  [], "night_bus | cassius:serious closeup")
L("Kai", "And if nobody has to go? If that's the true version, and you're the one writing the lie?", "quiet",
  [], "night_bus | kai:calm closeup flags0")
L("Kai_inner", "He didn't answer. He drove. Then, at a stop by the river, under a flickering street light, he opened the doors.", "quiet",
  ["door_slam", "wind"], "night_bus | cassius:calm closeup")
L("Cassius", "Her window's above the soup shop. Third floor. The light that's on. I saw my own bus stop through the tear, Kai. I've driven past her window every night for six years.", "quiet",
  [], "night_bus | cassius:serious closeup")
L("Cassius", "Go on. Somebody has to read the next part from the inside. Don't be a hero. It's a terrible job.", "smirk",
  [], "night_bus | cassius:smirk closeup")
L("Kai", "Thanks, Tom.", "warm", [], "night_bus | kai:warm closeup flags0")
L("Kai_inner", "And he blinked. Just once. The way people do when somebody says their name and they weren't ready for it. I know that blink. I invented that blink.", "warm",
  [], "night_bus | cassius:shock closeup")

L("Kai_inner", "Then he pulled away, into the rain. Bus seventeen. Not in service. The sign changed while I watched. It said, sorry.", "quiet",
  ["whoosh", "wind"], "city_rain | kai:calm closeup flags0")

# ---------------------------------------------------------------------------
scene("s12_soup", "Hana's", "city_rain", "resolve")
L("Kai_inner", "Red door. Steam on the window. A hand-painted sign that just said Hana's. The only thing open after midnight, like she'd said.", "warm",
  ["door_creak", "bell_distant"], "soup_shop")
L("Kai_inner", "Inside, a small woman in an apron was wiping a counter that was already clean. She'd been wiping it for a while. You could tell.", "quiet",
  ["cutlery"], "soup_shop")
L("Mum", "We're about to close, love. There's one bowl left if you want it. It's the end of the pot, so it's the best bit.", "warm",
  [], "soup_shop")
L("Kai_inner", "I sat down. She put a bowl in front of me. And I didn't know how to start. I'd planned a whole speech on the train. I'd slept through it.", "nervous",
  ["cup"], "soup_shop | kai:nervous closeup flags0")
L("Kai", "I know Hana. Your daughter. I've seen her. She's okay. She's more than okay.", "quiet",
  [], "soup_shop | kai:serious closeup flags0")
L("Kai_inner", "She stopped wiping. She didn't turn around. For a moment, the only sound in the shop was the pot.", "quiet",
  ["fire_crackle"], "soup_shop")
L("Mum", "She's been missing for two years. The police said she probably just left. Hana never just left anything. She finished every book she ever started.", "sad",
  [], "soup_shop")
L("Kai", "She's still finishing one. She's reading it from the inside. She says it's the best book in the world. She says she's happy. And she says to tell you...", "warm",
  [], "soup_shop | kai:warm closeup flags0")
L("Kai", "The soup was always too salty.", "smirk", [], "soup_shop | kai:smirk closeup flags0")
L("Kai_inner", "And the small woman in the apron laughed. And then she cried. And then she did both at once, which I've learned is the most honest thing a face can do.", "warm",
  ["humming"], "soup_shop | gold_light")
L("Mum", "It is not too salty. It has never once been too salty. That girl.", "warm", [], "soup_shop | gold_light")
L("Mum", "Tell her she can stay. Wherever she is. If the words matter there, tell her she can stay. Tell her mum said so.", "quiet",
  [], "soup_shop | gold_light")
L("Kai_inner", "Then she filled a flask with the last of the soup. She pushed it across the counter, and refused my money twice. Once in each world.", "warm",
  ["cup"], "soup_shop | kai:warm closeup flags0 | gold_light")
L("Mum", "The girl upstairs never sleeps either. Third floor. Take her a bowl, if you're going up. She types all night. She looks like she's losing a fight.", "quiet",
  [], "soup_shop")

# ---------------------------------------------------------------------------
scene("s13_door", "Third floor", "rain_room", "tension_pulse")
L("Kai_inner", "Three floors. Forty-two steps. I counted. When you've lived in a world where everything has a number, it's hard to stop.", "tense",
  ["footsteps_slow", "heartbeat"], "city_rain | kai:serious closeup flags0")
L("Kai_inner", "A door with a sticky note on it. The note said, do not disturb, writing. Under it, in different ink, someone had added, not really.", "dry",
  ["paper_rustle"], "letter | text:DO NOT DISTURB. WRITING. / (not really.)")
L("Kai_inner", "I knocked. Three times. The way Elsa knocks. Polite, but you know you're going to open the door.", "smirk",
  ["door_creak"], "city_rain | kai:smirk closeup flags0")
L("Kai_inner", "And the door opened, and there she was. Two blankets. Cold tea. Ink on her fingers. The person who wrote my whole world. She was about my age. She looked terrified.", "awed",
  ["sub_drop", "riser_short"], "author_room")
L("Author", "You're... no. No, you're not. You're the butler. The second butler. You were background. I wrote you in one line.", "shock",
  [], "author_room")
L("Kai", "I got promoted. Good evening. I'm sorry about the hour. I've brought soup.", "smirk",
  ["cup"], "author_room | kai:smirk closeup flags0")
L("Author", "I haven't slept. That's it. I haven't slept in three days, and now my characters are bringing me soup.", "panic",
  [], "author_room")
L("Kai", "You haven't slept in two years, I think. You fell asleep once. In the middle of chapter four hundred. I watched you. Through the sky.", "quiet",
  [], "author_room | kai:calm closeup flags0")
L("Kai_inner", "She looked at me for a long time. Then she looked at the framed card in my hands. Then she sat down on the floor, very suddenly, the way people do when their legs vote without them.", "quiet",
  ["impact_soft"], "card | text:THE READER / (send him a friend.)")
L("Author", "That's not my handwriting. Two hands. This one leans right. That's the hand that wrote coffee in my margin.", "awed",
  [], "author_room")
L("Author", "And this one... I know this one. Hana. She commented on every chapter for two years. Then she stopped. I thought I'd bored her.", "quiet",
  [], "author_room")
L("Kai", "You didn't bore her. She moved in.", "warm", [], "author_room | kai:smile closeup flags0")
L("Kai", "It found its way. Things do, in your book. May I come in? I'll make the coffee. I'm told I'm very good at it.", "warm",
  [], "author_room | kai:warm closeup flags0 | gold_light")
