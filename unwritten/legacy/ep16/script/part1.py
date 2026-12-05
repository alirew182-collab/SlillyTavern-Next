# UNWRITTEN Ep. 16 — part 1 (hook; days 102–111: normal difficulty, chapter 401, the second author, Lucien's flags). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: last stop", "manor_night", "tension_pulse")
L("Kai_inner", "The first thing I heard was a voice saying, last stop. Not a System. Not a bell. A tired man on a speaker.", "quiet",
  ["ui_tick"], "train_night")
L("Kai_inner", "Fluorescent lights. Empty seats. Rain on black windows. And me, in a butler's suit, with a framed index card on my knees.", "awed",
  ["wind"], "train_night | kai:shock closeup flags0")
L("Kai_inner", "My phone said one hundred percent. That's how I knew. Nothing in the book was ever fully charged.", "dry",
  ["ui_tick"], "phone_comment | reader | ch:409 | text:lucien goes alone. be brave, author.")
L("Kai_inner", "I'd left a prince, a maid, a witch and a goat on the other side of a page. A whole house of people I love.", "quiet",
  ["heartbeat"], "train_night | kai:serious closeup flags0")
L("Kai_inner", "And I had one night to find a woman I'd never met, and ask her to finish a book.", "determined",
  ["riser_short"], "train_night | kai:determined closeup flags0")
L("Kai", "My name is Kai. I'm a butler. And I've come to deliver a message.", "determined",
  [], "train_night | kai:smirk closeup flags0 | gold_light")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "The final chapter.", "quiet", ["page_turn"], "page_turn | title:THE FINAL CHAPTER")
L("Kai_inner", "Eleven days earlier.", "calm", ["page_turn"], "page_turn | title:ELEVEN DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_normal", "Days 102–108: Difficulty Normal", "manor_dawn", "light_ostinato")
L("Kai_inner", "Day one hundred and two. The world did not end. I want to say that again, because I'd been waiting a hundred days to say it.", "warm",
  ["birds"], "roof_dawn | kai:smile closeup flags0")
L("Kai_inner", "The world did not end. It just kept going. Like a normal world. It was the most boring week of my life, and I loved every second.", "warm",
  ["birds"], "manor_dawn | kai:warm closeup flags0 | gold_light")
L("Kai_inner", "Coffee at seven became a law. Not a rule. A law. Lucien had it written into the house charter, in gold ink, under the bit about fire safety.", "smirk",
  ["cup"], "kitchen | kai:smirk closeup flags0")
L("Elsa", "If the butler is late with the prince's coffee, the butler is fined one silver. Paid to me. That part was my idea.", "dry",
  [], "kitchen | elsa:smirk closeup")
L("Kai", "Elsa, it's six fifty-nine.", "deadpan", ["clock"], "kitchen | kai:deadpan closeup flags0")
L("Elsa", "Then you have one minute to stop talking to me.", "cold", ["comedic_sting"], "kitchen | elsa:deadpan closeup")
L("Kai_inner", "Hal and I trained every morning. Without a death flag over my head, he said, he could finally hit me properly. He did. A lot.", "smirk",
  ["blade_swing", "impact"], "training_yard | hal:smirk closeup")
L("Hal", "Zero flags means zero excuses, boy. Again. Your left foot is still writing poetry.", "smirk",
  ["blade_swing"], "training_yard | hal:determined closeup")
L("Kai_inner", "Pip opened a bank. It had one customer. The goat. The goat had a loan. Nobody knew what for.", "deadpan",
  ["chips"], "garden_day | pip:smirk closeup")
L("Pip", "He's good for it. He's a goat of his word. Also I've got his bell as collateral.", "smirk",
  ["bell_distant"], "garden_day | pip:smile closeup")
L("Kai_inner", "Rook taught the goat to play cards. The goat won twice. Rook says it cheats. Rook says that with enormous respect.", "smirk",
  ["cards", "comedic_sting"], "garden_day | rook:smirk closeup")
L("Kai_inner", "Corvin tried to retire. It lasted an afternoon. He came back to the Academy at dinner because he'd thought of a better lecture.", "warm",
  ["door_creak"], "library | corvin:smile closeup")
L("Kai_inner", "And Lucien framed my card. The real one. The reader, send him a friend. He hung it in the great hall, above the fireplace, where the old king's sword used to be.", "warm",
  ["fire_crackle"], "card | text:THE READER / (send him a friend.)")
L("Lucien", "The sword was ugly anyway. This is the only thing in the house that tells the truth.", "smirk",
  [], "great_hall | lucien:smirk closeup | gold_light")
L("Kai_inner", "Then, on day one hundred and six, a boy with sticky boots ran across the courtyard. He nearly knocked me into the fountain.", "smirk",
  ["footsteps_run"], "garden_day | kai:shock closeup flags0")
L("Finn", "Kai! Kai! When all this is over, let's go fishing!", "smile", [], "garden_day | finn:smile closeup")
L("Kai", "Finn. It is over. The world didn't end. That was the whole point of last week.", "smirk",
  [], "garden_day | kai:smirk closeup flags0")
L("Finn", "Then fishing! Saturday! I'll dig the worms. You bring the sandwiches. Deal?", "smile",
  [], "garden_day | finn:smile closeup")
L("Kai_inner", "Deal, I said. I meant it. Write that down, because I didn't get to go on Saturday. Or the Saturday after that.", "quiet",
  ["wind"], "garden_day | kai:warm closeup flags0")

# ---------------------------------------------------------------------------
scene("s02b_saint", "Day 107: the Saintess and the knight", "manor_day", "light_ostinato")
L("Kai_inner", "Day one hundred and seven. The Church of the First Page sent a carriage. Inside the carriage was Celia. Inside Celia was a very long list of questions.", "smirk",
  ["footsteps"], "manor_gate_day | celia:calm closeup")
L("Celia", "Co-Author. The sky stopped falling. The Church would like to know if you did that on purpose, and whether you intend to do it again.", "serious",
  [], "manor_gate_day | celia:serious closeup")
L("Kai", "On purpose, yes. Again, I really hope not.", "smirk", [], "manor_gate_day | kai:smirk closeup flags0")
L("Celia", "Then the Church has one more question. The same one as before. Are you a miracle, or a heresy?", "calm",
  [], "manor_gate_day | celia:calm closeup")
L("Kai", "I'm a butler, Celia. I made a coffee. That's all. The miracle was the woman who kept typing.", "warm",
  [], "manor_gate_day | kai:warm closeup flags0")
L("Kai_inner", "She wrote that down. All of it. In a little book with a gold edge. I think, somewhere in a cathedral, there's now a holy text that mentions coffee.", "smirk",
  ["quill", "comedic_sting"], "manor_gate_day | celia:smile closeup | gold_light")
L("Kai_inner", "Then she stayed for lunch, because Elsa insists, and watched Finn take his knight's exam in the training yard. Hal was the examiner. That was the problem.", "smirk",
  ["blade_draw"], "training_yard | hal:serious closeup")
L("Hal", "Question one, boy. A dragon attacks the manor. What do you do?", "serious", [], "training_yard | hal:serious closeup")
L("Finn", "I'd talk to it! Dragons are probably lonely. Nobody talks to dragons, they just stab them, which is honestly quite rude!", "smile",
  [], "training_yard | finn:smile closeup")
L("Hal", "Wrong. Question two. The dragon is still attacking.", "deadpan", [], "training_yard | hal:deadpan closeup")
L("Finn", "Then I'd talk faster!", "shout", ["comedic_sting"], "training_yard | finn:shock closeup")
L("Kai_inner", "Hal failed him. Then Hal went behind the stables and laughed for ten minutes. Then he wrote, retake next spring, very good instincts, on the form, and underlined very.", "warm",
  ["paper_rustle"], "training_yard | hal:smile closeup | gold_light")
L("Kai_inner", "It was that kind of week. Small things. Nobody dying. I didn't know a week could be so full of nothing and still feel like a whole chapter.", "warm",
  ["birds"], "garden_day | kai:warm closeup flags0 | gold_light")

# ---------------------------------------------------------------------------
scene("s02c_ending", "Night 109: what happens after the end", "manor_night", "resolve")
L("Kai_inner", "Night one hundred and nine. The roof. Two coffees. Seren had started calling it our office.", "quiet",
  ["wind"], "rooftop_night | seren:calm closeup")
L("Seren", "Can I ask you something weird? What do you think happens to us when she actually finishes? The last chapter. The real one.", "quiet",
  [], "rooftop_night | seren:serious closeup")
L("Kai", "I don't know. I used to think a finished book just stopped. Like a clock. Everybody frozen in the last sentence forever.", "quiet",
  [], "rooftop_night | kai:calm closeup flags0")
L("Seren", "That's what I thought. On the train. I used to read the last page of books really slowly, so the people wouldn't have to stop yet.", "quiet",
  [], "rooftop_night | seren:sad closeup")
L("Kai", "And now?", "quiet", [], "rooftop_night | kai:calm closeup flags0")
L("Seren", "Now I live in a house where Elsa moves cups when nobody's reading. I don't think finished means frozen, Kai. I think it means safe.", "warm",
  [], "rooftop_night | seren:warm closeup")
L("Seren", "Ended is when someone stops. Finished is when someone makes sure everyone gets home first.", "warm",
  [], "rooftop_night | seren:smile closeup | gold_light")
L("Kai_inner", "I wrote that down later. On the inside of my sleeve. The way I used to write my name, back when I was afraid of being forgotten.", "warm",
  ["quill"], "rooftop_night | kai:warm closeup flags0")

# ---------------------------------------------------------------------------
scene("s03_401", "Night 110: chapter four hundred and one", "manor_night", "dark_pad")
L("Kai_inner", "Night one hundred and ten. My phone buzzed. Three percent. A new chapter. Four hundred and one.", "curious",
  ["ui_tick"], "servant_room | kai:shock closeup flags0")
L("Kai_inner", "Seren came down in her dressing gown. She reads faster than me. She reads faster than anyone. She says it's a night-shift skill.", "warm",
  ["footsteps"], "servant_room | seren:calm closeup")
L("Seren", "It's good. It's actually good, Kai. She's writing us properly. Look, there's the coffee. She put the coffee in.", "warm",
  ["paper_rustle"], "servant_room | seren:smile closeup")
L("Kai_inner", "It was good. It was warm and funny and ours. And then we scrolled down to the comments.", "dread",
  ["ui_tick", "sub_drop"], "servant_room | kai:serious closeup flags0")
L("Kai_inner", "Eleven thousand of them. And at the very top, with more likes than all the others put together, night reader seventeen.", "dread",
  [], "phone_comment | reader | ch:401 | text:cute. now be brave. you planned the ending in chapter one. lucien goes alone.")
L("Seren", "He's been doing this every night. Look. Four hundred and one. Four hundred and two. He's not reading. He's directing.", "serious",
  [], "servant_room | seren:serious closeup")
L("Kai_inner", "And underneath, one reply. Small. From the Author. Four words.", "dread",
  ["heartbeat"], "phone_comment | ch399 | author_reply | text:...maybe you're right.")
L("Kai_inner", "Cassius went home through the tear. I thought that meant he was gone. It didn't. It meant he was outside. Where the pen is.", "dread",
  ["glitch"], "sky_tear_night | kai:shock closeup flags0 | red_light")
L("Seren", "He's the one reader she listens to. He's been there since chapter one. He's the only one who never left.", "quiet",
  [], "servant_room | seren:sad closeup")
L("Kai", "So am I. I read every chapter. I just never commented. I thought commenting was for people who thought their opinion mattered.", "quiet",
  [], "servant_room | kai:sad closeup flags0")
L("Seren", "That's what everyone thinks, Kai. That's why the loud ones end up writing the ending.", "dry",
  [], "servant_room | seren:deadpan closeup")

# ---------------------------------------------------------------------------
scene("s04_flags", "Day 111: three red flags", "manor_day", "tension_pulse")
L("Kai_inner", "Day one hundred and eleven. Coffee at seven. I walked into the prince's room with the tray, and I dropped it.", "dread",
  ["glass", "crash"], "corridor_day | kai:shock closeup flags0 | impact_frame")
L("Kai_inner", "Over Lucien's head, for the first time in sixty days, there was a death flag. Then, while I watched, a second one. Then a third.", "dread",
  ["sub_drop", "heartbeat_fast"], "corridor_day | lucien:calm closeup flags3 | red_light")
L("Lucien", "Ah. There they are. I wondered when they'd come back. I almost missed them. Like a rash you get used to.", "smirk",
  [], "corridor_day | lucien:smirk closeup flags3")
L("Kai", "This isn't funny, Lucien.", "angry", [], "corridor_day | kai:angry closeup flags0")
L("Lucien", "It's a little funny. You dropped my coffee, Kai. That's a fine of one silver. Elsa will be thrilled.", "smirk",
  ["comedic_sting"], "corridor_day | lucien:smirk closeup flags3")
L("Kai_inner", "I grabbed a pencil. I wrote on his sleeve, his collar, the back of his hand. Lucien lives. Lucien stays. Lucien is fine. The words just slid off, like rain off a window.", "panic",
  ["quill", "glitch"], "lucien_hands")
L("Lucien", "Kai. Kai. Stop. You're drawing on a prince. Elsa will have us both executed.", "warm",
  [], "corridor_day | lucien:smile closeup flags3")
L("System", "Chapter four hundred and ten outline detected. Title: The Last Chapter.", "cold",
  ["system_chime", "glitch"], "system_world | ui:flags 3")
L("System", "Lucien goes alone into the Unwritten Chapter and closes it from the inside. The book ends.", "cold",
  ["system_chime", "sub_drop"], "book_page | head:CHAPTER_410 | text:Lucien goes alone.")
L("Kai_inner", "The same sentence. The one I'd spent a hundred days running from. It had just been waiting for its chapter.", "dread",
  ["wind"], "corridor_day | kai:serious closeup flags0 | red_light")
L("Kai_inner", "And outside, the sky started to rain. Not water. Ink. Black, slow, heavy ink, falling on the roses like the end of a sentence.", "dread",
  ["wind", "sub_drop"], "ink_storm | red_light")
L("Elsa", "My roses. My washing. Somebody tell the sky I've only just got the tea stains out of the tablecloths.", "angry",
  ["wind"], "ink_storm | elsa:angry closeup")

# ---------------------------------------------------------------------------
scene("s04b_elsa", "Day 111: the head maid's kitchen", "manor_day", "dark_pad")
L("Kai_inner", "After that, I went looking for Elsa. I found her in the kitchen, scrubbing a pot that was already clean. Scrubbing it very hard.", "quiet",
  ["cup"], "kitchen | elsa:angry closeup")
L("Elsa", "Don't. Whatever you're going to say, don't. I've got eleven pots to do, and I'm not doing them while somebody's kind to me.", "cold",
  [], "kitchen | elsa:angry closeup")
L("Kai_inner", "So I picked up a cloth, and I dried. We did six pots in silence. Elsa's silences have chapters.", "quiet",
  ["cutlery"], "kitchen | kai:serious closeup flags0")
L("Elsa", "I was nineteen when they brought him here. Seven years old. A prince with a cold and a wooden sword. He bit the royal physician.", "quiet",
  [], "kitchen | elsa:calm closeup")
L("Elsa", "I taught him to tie his shoes. I taught him which fork. I sat outside his door every night of the fever, and I never once told him.", "quiet",
  [], "kitchen | elsa:sad closeup")
L("Elsa", "He doesn't know. And if that book walks him down those stairs, he'll never know. That's the bit I can't scrub off.", "sad",
  [], "kitchen | elsa:sad closeup")
L("Kai", "Then tell him, Elsa.", "quiet", [], "kitchen | kai:calm closeup flags0")
L("Elsa", "Don't be ridiculous. I'm the head maid. Head maids don't tell. Head maids move cups.", "dry",
  [], "kitchen | elsa:deadpan closeup")
L("Kai_inner", "Then she took the prince's breakfast cup off the tray, and moved it two centimetres to the left. Then another two. Then another. Until it was in her hands.", "warm",
  ["cup"], "kitchen | elsa:calm closeup | gold_light")
L("Kai_inner", "She held it for a long time. Then she put it back, exactly where it had been, and went to find a cleaner pot.", "quiet",
  [], "kitchen | elsa:sad closeup")

# ---------------------------------------------------------------------------
scene("s05_council", "Night 111: why somebody has to go", "manor_night", "investigation")
L("Kai_inner", "That night, everyone in the great hall. Again. We were getting very good at emergency meetings. Elsa had started bringing biscuits.", "dry",
  ["fire_crackle", "cutlery"], "great_hall | elsa:deadpan closeup")
L("Corvin", "The Unwritten Chapter. Where everything she ever left unfinished goes. Deleted heroes. Crossed-out lines. Half sentences.", "serious",
  [], "great_hall | corvin:serious closeup")
L("Corvin", "A book can't end while that room is full. Every unfinished thing in it is a door left open. And a door left open lets the ending leak.", "serious",
  [], "great_hall | corvin:serious closeup")
L("Vesper", "So someone walks in and closes it from the inside. That's the rule. It's always been the rule. I should know. I hold the keys.", "dry",
  ["glass"], "great_hall | vesper:serious closeup")
L("Hal", "And whoever closes it from inside?", "serious", [], "great_hall | hal:serious closeup")
L("Vesper", "Stays inside. With the unfinished things. Forever. It's not a door you come back through, swordsman.", "cold",
  [], "great_hall | vesper:calm closeup")
L("Kai_inner", "Everyone looked at the prince. The prince looked at the biscuits. He took one. He said it was very good.", "quiet",
  ["cutlery"], "great_hall | lucien:calm closeup flags3")
L("Kai", "Then I'll write it out. Pencils. Small true sentences. We saved four thousand things that way.", "determined",
  [], "great_hall | kai:determined closeup flags0")
L("Seren", "Pencils hold objects, Kai. A fountain. A gate. They can't hold a plot. You can't write on a chapter. It isn't a thing. It's her hand.", "serious",
  [], "great_hall | seren:serious closeup")
L("Kai", "And the quill broke. I know. Thank you. I was there.", "angry", [], "great_hall | kai:angry closeup flags0")
L("Kai_inner", "Then I remembered something. Something someone had asked me. At the bottom of the world, on day ninety-five.", "thoughtful",
  ["magic_hum"], "ink_throne | king:calm closeup")
L("HollowKing", "Tell her. If you ever meet her. Tell her I wasn't angry. I was only unfinished.", "quiet",
  ["wind"], "ink_throne | king:calm closeup")
L("Kai_inner", "If you ever meet her. Characters can't argue with the Author. But a reader can. A reader can knock on her door.", "awed",
  ["riser_short"], "great_hall | kai:shock closeup flags0 | gold_light")
L("Kai", "Vesper. Is there a way out of the book? A real one. Not the tear. A way home that doesn't rip anything.", "serious",
  [], "great_hall | kai:serious closeup flags0")
L("Vesper", "There's the way you came in, boy. Every reader comes in the same way. Asleep. On the last train.", "quiet",
  [], "great_hall | vesper:serious closeup")
L("Vesper", "When a book begins its final chapter, the train comes back. Once. For its passengers. It stops at the bottom of my Archive.", "quiet",
  ["bell_distant"], "archive | vesper:calm closeup")
L("Vesper", "One ticket. One way. A reader who leaves can't come back. Unless someone on the outside writes him back in.", "cold",
  [], "archive | vesper:serious closeup")
L("Kai_inner", "Nobody said anything for a long time. The fire said something. It wasn't helpful.", "quiet",
  ["fire_crackle"], "great_hall | kai:serious closeup flags0")
L("Kai", "When does the train come?", "quiet", [], "great_hall | kai:calm closeup flags0")
L("Vesper", "The day after tomorrow. Midnight. It doesn't wait. It's a train.", "dry", ["clock"], "great_hall | vesper:smirk closeup")
