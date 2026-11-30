# UNWRITTEN Ep. 9 — part 2 (days 35–40: the pardon, Elsa's past, the winter siege). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_pardon", "Day 35: two men and an execution", "snow", "investigation")
L("Kai_inner", "Day thirty-five. Lucien and Varn had spent two days avoiding each other in a fortress with one corridor.", "deadpan",
  ["footsteps"], "corridor_night | lucien:serious flags3")
L("Kai_inner", "It was like watching two cats share a windowsill. Very politely. With murder in their eyes.", "smirk",
  [], "corridor_night | varn:calm flags3")
L("Kai_inner", "On the third morning, they finally met on the wall. I was there. I had brought tea, as a shield.", "deadpan",
  ["wind", "cutlery"], "lower_town_snow | kai:deadpan")
L("Varn", "In your book, Prince, you sign my death. Chapter three hundred. They say your hand doesn't even shake.", "cold",
  [], "lower_town_snow | varn:calm closeup flags3")
L("Lucien", "In my book, Duke, I'm also alone at the end. Everyone I trust is dead or gone. Mostly because of people like you.", "cold",
  [], "lower_town_snow | lucien:serious closeup flags3")
L("Varn", "Then why are you here?", "cold", [], "lower_town_snow | varn:angry flags3")
L("Lucien", "Because I've decided to stop reading my book. It's badly written. The prince is an idiot.", "serious",
  [], "lower_town_snow | lucien:serious flags3")
L("Kai_inner", "Then Lucien took a paper out of his coat. Sealed with the royal crown. He'd written it in the carriage. I thought he'd been reading reports.", "awed",
  ["paper_rustle"], "letter | text:By the hand of the crown / Duke Varn of Ashford / is pardoned / for every chapter / not yet written. / — Lucien")
L("Lucien", "A pardon. For everything you haven't done yet. It's a strange document. I had to invent the wording.", "quiet",
  [], "lower_town_snow | lucien:calm closeup flags3")
L("Varn", "...You can't pardon a man for the future.", "quiet", [], "lower_town_snow | varn:shock closeup flags3")
L("Lucien", "I'm the crown prince. I can do strange things with paper. Ask my tutors.", "smirk", [],
  "lower_town_snow | lucien:smirk flags3")
L("Kai_inner", "Varn looked at the paper for a long time. The snow fell on it. He didn't brush it off. He folded it very carefully and put it inside his armour, over his heart.", "warm",
  ["wind"], "lower_town_snow | varn:sad closeup flags3")
L("Kai_inner", "Over Varn's head, the execution flag shivered and burned. And over Lucien's, the flag called alone flickered. Just once. Then it fell too.", "awed",
  ["ui_tick_down", "magic_flare"], "lower_town_snow | lucien:smile flags2 | gold_light")
L("System", "Death flags removed. Duke Varn, three to two. Crown Prince Lucien, three to two.", "cold", ["system_chime"],
  "lower_town_snow | ui:flags 2")
L("System", "Level up. Level twenty-one.", "cold", ["system_chime", "magic_flare"], "lower_town_snow | ui:level 21")
L("Varn", "If anyone asks, Prince, I still hate you.", "cold", [], "lower_town_snow | varn:smirk flags2")
L("Lucien", "Naturally. I'll hate you back. On weekends.", "smirk", [], "lower_town_snow | lucien:smirk closeup flags2")

# ---------------------------------------------------------------------------
scene("s07b_letters", "Day 35: letters from the south", "manor_night", "light_ostinato")
L("Kai_inner", "On day thirty-five, a raven came from the south. Two letters. One in tidy handwriting. One in handwriting that was clearly written while running.", "warm",
  ["raven", "paper_rustle"], "north_camp | raven")
L("Kai_inner", "The first was from Seren. Six pages. Five were footnotes. The important part was at the bottom, underlined three times.", "deadpan",
  ["paper_rustle"], "letter | text:The Hollow in the North / are not monsters. / They are soldiers / from a war chapter / the author deleted. / — Seren")
L("Seren", "They have no faces because nobody ever wrote their faces. They want a battle because a battle is the only scene they were ever given.", "serious",
  [], "library | seren:serious closeup")
L("Kai_inner", "Soldiers from a deleted chapter. Waiting ten years in the snow for someone to finish their story. Somehow that was worse than monsters.", "dread",
  [], "kai:sad closeup")
L("Kai_inner", "The second letter was from Finn.", "smirk", ["paper_rustle"], "north_camp | kai:smile")
L("Finn", "Dear Kai. The kitchen is fine. Nobody died. Dorian wrote a poem about the snow and I had to hear it three times.", "smile",
  [], "kitchen | finn:smile closeup flags0")
L("Finn", "Saintess Celia is praying very loudly. Rook says hello. Also, please tell Miss Elsa I'm counting the knives so she doesn't worry. There are forty-one.", "smile",
  [], "kitchen | finn:smile flags0")
L("Kai_inner", "I read it to Elsa. She said, there are forty, and Finn should check under the third drawer. Then she went outside so nobody would see her face.", "warm",
  [], "north_camp | elsa:smile closeup flags4")

# ---------------------------------------------------------------------------
scene("s07c_names", "Day 36: names on wrists", "snow", "investigation")
L("Kai_inner", "Varn said it on the first night. Every night, one of his men forgets his own name. On day thirty-six, I saw it happen.", "dread",
  ["wind", "sub_drop"], "north_camp | bram:shock flags2")
L("Kai_inner", "A young soldier on watch. Bright eyes. Then, mid-sentence, his face began to smooth out at the edges. Like a drawing someone was rubbing away.", "dread",
  ["glitch", "heartbeat"], "north_camp | guard:calm | red_light")
L("Bram", "Name, soldier! Give me your name!", "shout", [], "north_camp | bram:shout closeup flags2")
L("Kai_inner", "He couldn't. He opened his mouth and nothing came out. The Hollows were not killing the North. They were recruiting it.", "dread",
  [], "north_camp | guard:calm | smoke")
L("Kai_inner", "Then I remembered a boy in a kitchen who knew three hundred and twelve names. And what happened when the story tried to forget his.", "determined",
  [], "kai:determined closeup | rim_light")
L("Kai", "Elsa. Ink. All of it. Every soldier writes his own name on his own wrist. Right now. Next to the seven.", "urgent",
  ["footsteps_run"], "north_camp | kai:urgent speed_lines")
L("Kai_inner", "By midnight, every soldier in Ashford had a name on his wrist. The young one wrote his slowly. Tomas. Then his face came back. Freckles first.", "warm",
  ["quill", "magic_hum"], "north_camp | guard:calm | gold_light")
L("Bram", "A name on the wrist. That's a kitchen trick, Captain.", "dry", [], "north_camp | bram:smirk closeup flags2")
L("Elsa", "Everything good is a kitchen trick, Bram.", "dry", [], "north_camp | elsa:smirk closeup flags4")

# ---------------------------------------------------------------------------
scene("s08_mira", "Day 36: the girl who reads pages", "manor_night", "dark_pad")
L("Kai_inner", "That evening, Mira took me up to her tower. The north tower. The one that, in another chapter, had been empty.", "quiet",
  ["footsteps_slow", "wind"], "north_tower | mira:calm flags9")
L("Kai_inner", "The walls were covered in drawings. Snow. A wall. A girl with silver hair. The same drawing, a hundred times.", "dread",
  ["paper_rustle"], "drawing")
L("Mira", "Every night, I dream the same sentence. And the silver-haired girl closed her eyes in the snow.", "quiet",
  [], "north_tower | mira:sad closeup flags9")
L("Mira", "I never see what happens after. There is no after. The page just ends.", "quiet", [], "north_tower | mira:sad flags9")
L("Kai", "Does your brother know?", "quiet", [], "north_tower | kai:sad closeup")
L("Mira", "No. Brother would burn the whole sky to stop a sentence. And then he'd be a villain again. I don't want him to be a villain again.", "quiet",
  [], "north_tower | mira:sad closeup flags9")
L("Kai_inner", "She was sixteen. She was protecting a man who could level a forest. With silence. That's what love looks like in the North.", "warm",
  [], "north_tower | mira:calm flags9")
L("Mira", "Kai. You can change pages. Can you change mine?", "quiet", [], "north_tower | mira:calm closeup flags9")
L("Kai", "I can write in the margins. But I need to know the exact sentence. And who is in the room when it happens.", "serious",
  [], "north_tower | kai:serious closeup")
L("Mira", "That's the strange part. In my dream, I'm alone. The door is locked. And someone is standing outside it. Waiting.", "dread",
  ["door_creak", "sub_drop"], "north_tower | mira:shock closeup flags9 | red_light")
L("Kai_inner", "Someone standing outside a door. Waiting. I'd heard that sentence before. In a hospital room, from a woman wrapped in two blankets.", "dread",
  ["heartbeat"], "kai:shock closeup")

# ---------------------------------------------------------------------------
scene("s08b_world", "Day 37: the other world", "snow", "resolve")
L("Kai_inner", "The next morning, Mira found me on the wall. She brought two cups of tea and a question she'd clearly been saving.", "calm",
  ["wind", "cutlery"], "lower_town_snow | mira:calm flags9")
L("Mira", "Kai. What's it like? The world where this is a book?", "curious", [], "lower_town_snow | mira:serious closeup flags9")
L("Kai", "Loud. Bright. Everybody's tired. There are machines that tell you how many steps you walked. I used to read your story on the train, at night, after work.", "quiet",
  [], "lower_town_snow | kai:calm closeup")
L("Mira", "Did you like me? In the book?", "quiet", [], "lower_town_snow | mira:sad closeup flags9")
L("Kai", "You were in four chapters. You had eleven lines. I cried at all of them. On the train. A man gave me a tissue.", "warm",
  [], "lower_town_snow | kai:smile closeup")
L("Mira", "Eleven lines. That's not very many.", "sad", [], "lower_town_snow | mira:sad flags9")
L("Kai", "So let's get you more. A whole book of lines. Boring ones. Ones where nothing happens and you complain about the weather.", "warm",
  [], "lower_town_snow | kai:smile")
L("Kai_inner", "Mira thought about that for a long time. Then she complained about the weather. For twenty minutes. It was the best conversation I had in the North.", "warm",
  ["wind"], "lower_town_snow | mira:smile closeup flags9")
L("System", "Bond with Mira deepened. She has more lines than the book gave her.", "cold", ["system_chime"],
  "lower_town_snow | ui:bond small")

# ---------------------------------------------------------------------------
scene("s09_elsa", "Night 37: the captain's story", "fire", "resolve")
L("Kai_inner", "Night thirty-seven. The Seventh Guard sat around a fire in the yard. Elsa sat with them. For the first time, she was not standing.", "warm",
  ["fire_crackle", "wind"], "north_camp | elsa:calm flags4")
L("Kai", "We're here, Elsa. It's cold. You said ask you when we get there.", "quiet", [], "north_camp | kai:serious closeup")
L("Kai_inner", "Bram looked at her. She nodded. And the old soldier told it, because she couldn't.", "quiet",
  ["fire_crackle"], "north_camp | bram:serious closeup flags2")
L("Bram", "Eleven years ago, the old king sent his youngest daughter north. Princess Liora. Twelve years old. Sick. The doctors said the cold air would help.", "quiet",
  [], "flashback_north")
L("Bram", "The Seventh guarded her. The youngest captain in the history of the kingdom. Nineteen years old. Never lost a fight.", "quiet",
  [], "north_camp | bram:calm flags2")
L("Elsa", "Liora liked jam. She hated soup. She called me Captain Grumpy and made the whole guard call me that for a year.", "warm",
  [], "north_camp | elsa:smile closeup flags4")
L("Elsa", "One night she was very tired. She said, Captain, wait outside, I want to sleep without twenty soldiers breathing at me.", "quiet",
  [], "north_camp | elsa:sad closeup flags4")
L("Elsa", "So I waited outside. All night. When I opened the door in the morning, she was asleep. She never woke up.", "quiet",
  ["heartbeat"], "flashback_north")
L("Kai_inner", "And I remembered. Not this world. The real one. The book. Chapter one. The first sentence of the whole story.", "awed",
  ["page_turn"], "kai:shock closeup")
L("Kai_inner", "The princess died before the story began. That was it. One line. So that the king could be sad and the plot could start.", "dread",
  [], "book_page | head:CHAPTER_1 | text:THE PRINCESS DIED BEFORE THE STORY BEGAN")
L("Kai", "Elsa. It wasn't you. It was a sentence. The book needed a sad king, so it wrote a dead princess. Nobody could have stopped it. Nobody even knew it was there.", "serious",
  [], "north_camp | kai:serious closeup")
L("Elsa", "I was in the corridor, Kai. Two steps away. A sentence doesn't care if you're two steps away. I do.", "angry",
  [], "north_camp | elsa:angry closeup flags4")
L("Kai_inner", "Nobody spoke. The fire spoke for us. Then Bram put a hand on her shoulder. Twenty old soldiers did the same, one by one. A chain of hands.", "warm",
  ["fire_crackle"], "north_camp | crowd_silhouettes | gold_light")
L("System", "Bond with Elsa deepened. Hidden backstory: seventy percent revealed.", "cold", ["system_chime"],
  "north_camp | ui:bond elsa")
L("Kai_inner", "And over Elsa's head I could finally read her fourth flag. The one that rose with the raven. It said, she will wait outside a door again.", "dread",
  ["sub_drop"], "north_camp | elsa:sad closeup flags4 | red_light")
L("Kai_inner", "A locked door. A girl inside. Someone waiting outside. The book wasn't writing a new chapter. It was repeating an old one.", "dread",
  [], "kai:determined closeup")

# ---------------------------------------------------------------------------
scene("s09b_eve", "Night 39: the wall", "snow", "dark_pad")
L("Kai_inner", "Night thirty-nine. Nobody slept. Aria sparred with Bram in the yard until both of them were steaming like horses.", "calm",
  ["blade_ring", "blade_swing"], "north_camp | aria:determined flags1")
L("Bram", "You fight like Hal. The old sword master. Same terrible footwork. Same terrible patience.", "smirk",
  [], "north_camp | bram:smirk flags2")
L("Aria", "He was my teacher. He hates everyone.", "smirk", [], "north_camp | aria:smirk closeup flags1")
L("Bram", "He hated me most. I'm proud of it.", "dry", [], "north_camp | bram:calm flags2")
L("Kai_inner", "I wrote the name down. Hal. Somewhere, a page in my head turned. I didn't know why yet.", "thoughtful",
  ["page_turn"], "kai:thoughtful closeup")
L("Kai_inner", "Later, Lucien and I stood on the wall. Below us, hundreds of blank faces looked up. Patient. Polite. Waiting for their scene.", "tense",
  ["wind"], "lower_town_snow | lucien:serious flags2")
L("Lucien", "Kai. If tomorrow goes wrong. Promise you'll tell me the truth about the ending. Mine. Not the North's.", "quiet",
  [], "lower_town_snow | lucien:serious closeup flags2")
L("Kai", "I promise. When we get home. On the roof. With jam.", "quiet", [], "lower_town_snow | kai:sad closeup")
L("Lucien", "Elsa confiscated the jam.", "smirk", [], "lower_town_snow | lucien:smirk flags2")
L("Kai", "Elsa brought the jam. It's in her apron. Next to the knives.", "smirk", [], "lower_town_snow | kai:smirk closeup")
L("Kai_inner", "Lucien laughed. On a wall at the end of the map, in front of an army without faces. It was the bravest thing I saw in the North. Until tomorrow.", "warm",
  [], "lower_town_snow | lucien:smile closeup flags2")

# ---------------------------------------------------------------------------
scene("s10_siege", "Day 40: the winter siege", "snow", "climax")
L("Kai_inner", "Day forty. Morning came and didn't bother to get light. The Hollows took one last step. And stopped at the foot of the wall.", "dread",
  ["wind", "war_horn"], "lower_town_snow | crowd_silhouettes | red_light")
L("Varn", "Mira. The tower. Lock the door. Guards outside. Nobody goes in until it's over.", "command", [],
  "lower_town_snow | varn:angry closeup flags2")
L("Kai_inner", "And there it was. The book had made Varn say it. Lock the door. Guards outside. The same sentence, in a different mouth.", "dread",
  ["sub_drop"], "lower_town_snow | kai:shock closeup")
L("Kai", "Varn, no! Not the door! Elsa!", "shout", ["footsteps_run"], "lower_town_snow | kai:shout speed_lines")
L("Kai_inner", "Then the Hollows moved. All at once. Hundreds of unfinished soldiers, climbing the wall like ink running up a page.", "panic",
  ["crowd_panic", "impact_big"], "lower_town_snow | crowd_silhouettes | red_light | speed_lines")
L("Varn", "Burn.", "cold", ["fire_roar", "whoosh_fire"], "lower_town_snow | varn:angry flags2 | flame_wall")
L("Kai_inner", "Fire ran along the wall from one end to the other. In the book, that fire burned a manor. Here, it was standing between a city and the dark.", "awed",
  ["fire_roar"], "lower_town_snow | flame_burst")
L("Kai_inner", "Aria held the gate with a sword in each hand. Lucien held the stairs. Bram and the Seventh held the yard, back to back, like one old animal.", "determined",
  ["blade_ring", "impact"], "north_camp | aria:shout flags1 | speed_lines")
L("Bram", "Seventh! Wrists! If you forget your name, read it!", "shout", ["blade_ring", "crowd_panic"],
  "north_camp | bram:shout flags2 | speed_lines")
L("Kai_inner", "A Hollow grabbed a soldier and leaned close, like it wanted to whisper. The soldier looked at his wrist. Read his own name out loud. And punched it in the face.", "smirk",
  ["impact"], "north_camp | guard:angry | impact_frame")
L("Aria", "Left side! Thirty more! I've got them!", "shout", ["blade_swing", "impact"], "north_camp | aria:shout closeup flags1")
L("Lucien", "Kai! The tower! Go!", "shout", ["blade_swing"], "lower_town_snow | lucien:shout flags2")
L("Kai_inner", "I ran. Three hundred steps. I counted them. I'm a butler, I count things.", "panic",
  ["footsteps_run", "heartbeat_fast"], "stairs_shadow | kai:panic speed_lines")
L("Kai_inner", "At the top, the door was locked. Two guards outside. And standing between them, with her back to the door, Elsa.", "dread",
  ["door_slam"], "north_tower | elsa:serious closeup flags4 | red_light")
L("Elsa", "Varn's orders. Guards outside. Nobody goes in.", "cold", [], "north_tower | elsa:calm flags4")
L("Kai_inner", "Her hands were shaking. Her knives were shaking. Her voice wasn't. She was doing it again. Because the book was pushing her, the way it pushed everyone.", "dread",
  ["heartbeat"], "north_tower | elsa:sad closeup flags4")
L("Kai", "Elsa. Eleven years ago, a princess asked you to wait outside. You listened. That was the right thing to do. And it was the wrong page.", "serious",
  [], "north_tower | kai:serious closeup")
L("Kai", "Nobody is asking you to listen now. You're a housekeeper. Housekeepers go in every room. Even the boring ones. Especially the boring ones.", "serious",
  [], "north_tower | kai:determined closeup")
L("Kai_inner", "Elsa looked at me. Then at the door. Then she took a step back, raised her boot, and kicked a fortress door off its hinges.", "awed",
  ["impact_big", "crash"], "north_tower | elsa:angry closeup flags4 | impact_frame")
L("Elsa", "Nobody waits outside.", "command", [], "north_tower | elsa:angry flags4 | speed_lines")
L("Kai_inner", "Inside, the window was open. Snow was blowing in. And beside Mira's bed stood a Hollow in a white dress, its smooth face bending over her.", "dread",
  ["wind", "sub_drop"], "north_tower | hollow:calm | red_light")
L("Kai_inner", "Mira was sitting on the bed. Very still. Her eyes were closing. The sentence was happening.", "dread",
  ["heartbeat_fast"], "north_tower | mira:sad closeup flags9 | red_light")
L("Kai_inner", "Elsa's first knife took the Hollow's arm. Her second took the window shutter and slammed it closed. Then she stood over the bed. Inside the room. Where she belonged.", "determined",
  ["blade_swing", "door_slam"], "north_tower | elsa:shout closeup flags4 | speed_lines")
L("Kai_inner", "And I took out my quill. My hand was steady this time. I knew exactly which sentence to fix.", "determined",
  ["quill"], "kai:determined closeup | rim_light")
L("Kai_inner", "And the silver-haired girl closed her eyes in the snow. Then she opened them. Because her brother was making soup, and somebody had to tell him it was good.", "determined",
  ["quill", "magic_flare"], "quill_write | text:Then she opened them, because her brother was making soup.")

# ---------------------------------------------------------------------------
scene("s11_after", "Night 40: please", "snow", "resolve")
L("Kai_inner", "Mira opened her eyes.", "awed", ["magic_hum"], "north_tower | mira:shock closeup flags9 | gold_light")
L("Mira", "...Kai? Why is the door on the floor? Why is Miss Elsa holding me so hard? Is the soup ready?", "confused",
  [], "north_tower | mira:shock flags9")
L("Kai_inner", "Over her head, the flags began to fall. One. Three. Six. Like red leaves after a storm. Until only one was left. A small one. A normal one. The kind everyone has.", "awed",
  ["ui_tick_down", "magic_flare"], "north_tower | mira:smile closeup flags1 | gold_light")
L("Kai_inner", "Outside, the Hollows stopped climbing. Their chapter had failed. They looked up at the tower, all together. And came apart, like ink in snow.", "awed",
  ["wind", "glitch"], "lower_town_snow | crowd_silhouettes | smoke")
L("System", "Chapter two hundred and ninety-seven failed. The winter siege. Casualties: zero.", "cold", ["system_chime"],
  "north_tower | ui:quest gold")
L("System", "Death flags removed. Mira of House Varn, nine to one. Level up. Level twenty-two.", "cold", ["system_chime", "magic_flare"],
  "north_tower | ui:level 22")
L("Kai_inner", "Varn came up the stairs three at a time. Burned coat. Sword still smoking. He saw his sister. He saw the door. He saw Elsa.", "tense",
  ["footsteps_run"], "north_tower | varn:shock closeup flags2")
L("Kai_inner", "And the most dangerous man in the North knelt on the floor of his sister's room. He held both of them. The girl and the housekeeper.", "warm",
  [], "north_tower | varn:sad closeup flags2 | gold_light")
L("Kai_inner", "Over Elsa's head, the flag that said she will wait outside a door again turned to ash. And so did another one. The oldest one. The one from chapter one.", "awed",
  ["ui_tick_down", "magic_flare"], "north_tower | elsa:sad closeup flags2 | gold_light")
L("Kai_inner", "That night, Varn made soup. Alone. On purpose. It was grey again. It was bubbling again. Elsa reached for it like a bomb.", "deadpan",
  ["humming", "cutlery"], "dining_hall | varn:calm flags2")
L("Mira", "Brother. It's good.", "smile", [], "dining_hall | mira:smile closeup flags1")
L("Kai_inner", "It was not good. It was a crime against carrots. But she said it, and he believed her, and that was the whole point of the sentence I wrote.", "warm",
  [], "dining_hall | varn:smile closeup flags2")
L("System", "Death flags removed. Elsa, four to two. Level up. Level twenty-three.", "cold", ["system_chime", "magic_flare"],
  "north_tower | ui:level 23")
L("Elsa", "Captain Grumpy. She'd have laughed at me. Kicking doors at my age.", "quiet", [], "north_tower | elsa:smile closeup flags2")
L("Kai_inner", "Later, in the yard, Varn found me. He stood there for a long time, like a man trying to lift something heavy with his mouth.", "smirk",
  ["wind"], "north_camp | varn:calm flags2")
L("Varn", "Butler. If the North falls again. Come back.", "quiet", [], "north_camp | varn:calm closeup flags2")
L("Varn", "...Please.", "quiet", [], "north_camp | varn:sad closeup flags2")
L("Kai_inner", "Bram dropped his cup. Twenty soldiers turned around. Somewhere, a wolf stopped howling to listen.", "smirk",
  ["comedic_sting", "wolf_howl"], "north_camp | bram:shock flags2")
L("Varn", "Tell no one I said that either.", "threat", [], "north_camp | varn:angry closeup flags2")

# ---------------------------------------------------------------------------
scene("s12_home", "Night 40: the count", "snow", "resolve")
L("Kai_inner", "That night, the Seventh Guard gave Elsa her old captain's badge. She put it in her apron pocket, next to the jam.", "warm",
  ["fire_crackle"], "north_camp | elsa:smile flags2")
L("Bram", "You coming back, Captain?", "quiet", [], "north_camp | bram:calm closeup flags2")
L("Elsa", "I'm a housekeeper, Bram. I'm going home. But if the house is ever on fire, I know where the guard sleeps.", "warm",
  [], "north_camp | elsa:smile closeup flags2")
L("Kai_inner", "Bring Elsa home. I finally understood the quest. Home wasn't the North. Home was a kitchen in the south, with a boy who washes pots and calls her captain by accident.", "warm",
  [], "kai:smile closeup")
L("Kai_inner", "And I counted. Mira, one. Varn, two. Elsa, two. Lucien, two. Aria, one. Bram, two. Still too many. Fewer than the book. Every one of them, fewer than the book.", "warm",
  [], "north_camp | mira:smile flags1")
L("System", "Status update. Level twenty-three. Bond with Varn. Bond with Mira. The North remembers.", "cold", ["system_chime"],
  "north_camp | ui:stats")
L("Kai_inner", "Somewhere far away, on a phone in another world, someone left a comment on chapter two hundred and ninety-seven.", "curious",
  [], "phone_comment | reader | text:WAIT mira LIVES?? and varn said PLEASE?? who is writing this")
L("Kai_inner", "The comment had four hundred likes. Varn would have hated every single one of them.", "smirk", [],
  "north_camp | varn:angry flags2")
L("Kai_inner", "Before we left, Mira pulled my scarf. All eleven feet of it. She looked at me the way she looks at pages.", "quiet",
  ["wind"], "north_camp | mira:serious closeup flags1")
L("Mira", "Kai. You can't see yours, can you? Your own flags.", "quiet", [], "north_camp | mira:serious closeup flags1")
L("Kai", "Like my own back. Or my own spelling mistakes.", "deadpan", [], "north_camp | kai:deadpan closeup")
L("Mira", "I can see them. I tried to count. I got to twenty. Then I stopped. They're still going up.", "dread",
  ["sub_drop", "heartbeat"], "north_camp | mira:shock closeup flags1 | red_light")
L("Kai_inner", "Twenty. Still going up. I smiled at her. My left eye did the thing. She noticed. She didn't say anything. That's the North.", "dread",
  [], "kai:sad closeup | red_light")
L("System", "Day forty-one begins at midnight. Difficulty changes. Nightmare becomes Hell.", "cold", ["system_chime", "glitch"],
  "north_camp | ui:event red")
L("System", "World collapse in sixty days.", "cold", ["system_chime"], "north_camp | ui:collapse 60")
L("Kai_inner", "Sixty days. Level twenty-three. Twenty-seven to go. And for the first time, the person with the most death flags in the story was me.", "determined",
  [], "kai:determined closeup")

# ---------------------------------------------------------------------------
scene("s13_end", "Next time", "manor_night", "resolve")
L("Kai", "Next time. Hell. Broken ribs, a very long night on a roof with Lucien, and a sword master who hates everyone.", "smirk",
  [], "training_yard | kai:smirk closeup")
L("Kai", "Aria's teacher. The man who taught the knight to fight. He's going to teach me. I'm going to cry.", "serious",
  [], "training_yard | kai:serious closeup")
L("Kai", "Sixty days. Twenty-seven levels. At least twenty death flags. Totally normal week.", "deadpan",
  [], "system_world | kai:deadpan closeup")
