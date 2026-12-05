# UNWRITTEN Ep. 15 — part 1 (days 96–98: the tear, the truth, two percent, the other reader, goodbyes). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: the last page", "manor_night", "tension_pulse")
L("Kai_inner", "Day one hundred. Eleven fifty at night. The sky above the manor was open like a torn page.", "quiet",
  ["wind", "paper_rustle"], "sky_tear_night | kai:serious closeup flags1")
L("Kai_inner", "On the other side of it, there was a room. A desk. A laptop. And a cursor, blinking at the end of chapter three hundred and ninety-nine.", "awed",
  ["ui_tick"], "author_room")
L("Cassius", "Last train home, butler. Midnight. Half a sentence, and you're back in your own bed. I'd take it.", "smirk",
  [], "sky_tear_night | cassius:smirk closeup")
L("Kai_inner", "One sentence left in the quill. One death flag over my head. And everyone I love standing on a roof, pretending not to watch me.", "tense",
  ["heartbeat"], "sky_tear_night | lucien:serious closeup")
L("System", "The last level. World collapse at midnight.", "cold", ["system_chime", "glitch"],
  "sky_tear_night | ui:timer 0.17 midnight")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Five days earlier.", "calm", ["page_turn"], "page_turn | title:FIVE DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_tear", "Day 96: the sky", "manor_dawn", "dark_pad")
L("Kai_inner", "Day ninety-six. We'd beaten the Hollow King the day before. I'd slept nine hours. I felt fantastic for almost four minutes.", "dry",
  ["birds"], "sky_tear | kai:smile closeup flags1")
L("Kai_inner", "Then I looked up. The white line across the sky was wider. Like someone had started to tear out the page we were living on.", "dread",
  ["wind", "sub_drop"], "sky_tear | kai:shock closeup flags1 | red_light")
L("Kai_inner", "And things were starting to forget themselves. Elsa's tea lost its colour halfway to the cup.", "dread",
  ["cup"], "kitchen | elsa:shock closeup")
L("Elsa", "That's twice in one week. I'm going to have words with whoever is in charge of the sky.", "angry",
  [], "kitchen | elsa:angry closeup")
L("Kai_inner", "The birds in the garden forgot their song in the middle and just stood there, embarrassed.", "deadpan",
  ["birds", "comedic_sting"], "garden_erase | kai:deadpan closeup flags1")
L("Pip", "Kai. Kai! The goat's gone pencil!", "panic", ["footsteps_run"], "garden_erase | pip:shock closeup")
L("Kai_inner", "She was right. The goat had become a pencil sketch. It didn't seem to mind. It ate a rose. The rose was also a sketch.", "deadpan",
  ["comedic_sting"], "garden_erase | kai:shock closeup flags1")
L("Kai_inner", "Seren ran a finger along the edge of the fountain. It came away white. Not dusty. Blank.", "dread",
  ["paper_rustle"], "garden_erase | seren:serious closeup")
L("Seren", "It's not a monster this time, Kai. It's the end of the book. Chapter three ninety-nine is the last one she ever wrote.", "serious",
  [], "garden_erase | seren:serious closeup")
L("Seren", "We've lived it now. Every page. On day one hundred, we run out of story. And after that, there's nothing. Not even a draft.", "dread",
  ["sub_drop"], "sky_tear | seren:sad closeup | red_light")
L("System", "Chapter three hundred and ninety-nine, final page. World collapse in five days.", "cold",
  ["system_chime", "glitch"], "system_world | ui:collapse 5")
L("Kai_inner", "I'd fought a dragon, a church, a casino and a deleted king. I had no idea how to fight the end of a book.", "quiet",
  [], "sky_tear | kai:serious closeup flags1")

# ---------------------------------------------------------------------------
scene("s03_truth", "Night 96: where I come from", "manor_night", "resolve")
L("Kai_inner", "That night I asked everyone to the great hall. Elsa brought tea. It stayed the colour of tea. She looked very proud of it.", "warm",
  ["door_creak", "cup"], "great_hall | elsa:smirk closeup")
L("Kai_inner", "I'd promised myself I'd tell them. Who. Does. What. I'd been working on the what for a hundred days.", "nervous",
  [], "great_hall | kai:nervous closeup flags1")
L("Kai", "I'm not from here. In the world where I'm from, all of this is a book. You're a book. I read you on the train.", "quiet",
  [], "great_hall | kai:serious closeup flags1")
L("Kai_inner", "Every night, after work. The last train. Fluorescent lights, nobody talking. Chapter after chapter, until my stop.", "quiet",
  ["wind"], "train_night")
L("Kai", "I wasn't a butler. I wasn't anything. I had a flat with one plant in it, and the plant had given up.", "quiet",
  [], "great_hall | kai:sad closeup flags1")
L("Kai_inner", "I waited for somebody to scream. Or faint. Or call the Church. Instead, there was a very long silence.", "tense",
  ["clock"], "great_hall | kai:nervous closeup flags1")
L("Elsa", "I know. You fold napkins like a man who has never been introduced to a napkin.", "dry",
  [], "great_hall | elsa:deadpan closeup")
L("Hal", "Day one, boy. Your left foot. Nobody born in this world stands like that.", "smirk",
  [], "great_hall | hal:smirk closeup")
L("Corvin", "Forty-six years at the Academy. You were the first student who knew the answers before I'd written the questions.", "calm",
  [], "great_hall | corvin:calm closeup")
L("Lucien", "Wait. A book. About me? Am I popular? Be honest. No. Be generous.", "smirk",
  [], "great_hall | lucien:smirk closeup")
L("Kai", "You have a fan club. They call themselves the Ashes. They write very long comments about your hair.", "deadpan",
  [], "great_hall | kai:deadpan closeup flags1")
L("Lucien", "I knew it. I knew it. Elsa, write that down. Somewhere official.", "smile",
  ["comedic_sting"], "great_hall | lucien:smile closeup")
L("Rook", "Did I die? In the book?", "quiet", [], "great_hall | rook:serious closeup")
L("Kai_inner", "Rook doesn't ask questions he doesn't want answered. So I answered.", "quiet", [], "great_hall | kai:sad closeup flags1")
L("Kai", "Chapter three hundred. You opened a door for the Hollows. You didn't come back.", "quiet",
  [], "great_hall | kai:sad closeup flags1")
L("Rook", "Huh. And now I'm here. Drinking Elsa's tea. That's a much better chapter.", "smirk",
  [], "great_hall | rook:smirk closeup")
L("Pip", "And me? Did I die?", "curious", [], "great_hall | pip:shock closeup")
L("Kai", "Pip, you weren't in it. You didn't have a single line.", "warm", [], "great_hall | kai:smile closeup flags1")
L("Pip", "Rude. I'm the best part of this book.", "angry", ["comedic_sting"], "great_hall | pip:angry closeup")
L("Kai_inner", "She was. She is. Nobody wrote her. She just turned up and refused to leave. Like the goat.", "warm",
  [], "great_hall | kai:warm closeup flags1 | gold_light")
L("Seren", "He's telling the truth. I'm from there too. Second-year literature student. Night shifts in a bookshop. Hana.", "quiet",
  [], "great_hall | seren:calm closeup")
L("Elsa", "Well. That explains why you both drink coffee like it's a medical condition.", "dry",
  [], "great_hall | elsa:smirk closeup")
L("Kai_inner", "And that was it. A hundred days of hiding it. They took it better than Elsa takes a late delivery.", "warm",
  [], "great_hall | kai:smile closeup flags1 | gold_light")

# ---------------------------------------------------------------------------
scene("s04_phone", "Day 97: two percent", "manor_day", "investigation")
L("Kai_inner", "Day ninety-seven. I showed them the last thing I'd brought from the other side. My phone. Two percent battery. Since day one.", "calm",
  ["ui_tick"], "study | kai:calm closeup flags1")
L("Kai_inner", "On the screen, Crown of Ash. Chapter three ninety-nine. My comment from months ago, still at the bottom.", "quiet",
  ["ui_tick"], "phone_comment | ch399 | author_reply | text:I'm reading.")
L("Lucien", "My king deserved better. Who wrote that? I like them. Find them. Give them a title.", "smirk",
  [], "study | lucien:smirk closeup")
L("Kai_inner", "And under all of them, a new one. From somebody called night reader seventeen. Posted last night.", "tense",
  ["ui_tick"], "phone_comment | reader | ch:399 | text:the last page is coming. see you on the other side, butler.")
L("Kai", "Butler. Nobody out there knows I'm a butler. Nobody reads the book like that.", "suspicious",
  [], "study | kai:suspicious closeup flags1")
L("Seren", "Somebody does. Somebody who's read it from the inside.", "serious", [], "study | seren:serious closeup")
L("Kai_inner", "There are two readers in this book. Cassius had told me that on day sixty-eight. I'd been trying very hard to forget it ever since.", "dread",
  ["sub_drop"], "study | kai:serious closeup flags1 | red_light")
L("System", "World collapse in four days.", "cold", ["system_chime"], "study | ui:collapse 4")

# ---------------------------------------------------------------------------
scene("s05_cassius", "Night 97: the other reader's offer", "manor_night", "dark_pad")
L("Kai_inner", "So that night I went to the garden wall. He was there. Of course he was there. He was eating one of Elsa's apples.", "tense",
  ["wind"], "garden_night | cassius:smirk closeup")
L("Kai", "Night reader seventeen.", "cold", [], "garden_night | kai:serious closeup flags1")
L("Cassius", "Took you long enough. I read on the night bus. Line seventeen. I'm not very creative with names.", "smirk",
  [], "garden_night | cassius:smirk closeup")
L("Cassius", "I fell in two years before you did. Into a prince nobody remembers. I read the whole thing, Kai. All of it. Twice.", "calm",
  [], "garden_night | cassius:calm closeup")
L("Cassius", "And I know what the tear is. It's not just the end. It's a door. On the last page, at midnight, readers can walk out.", "serious",
  ["magic_hum"], "sky_tear_night | cassius:serious closeup")
L("Cassius", "Your bed. Your train. Your phone at a hundred percent. Doesn't that sound nice?", "smirk",
  [], "garden_night | cassius:smirk closeup")
L("Kai_inner", "It did. I hated how nice it sounded.", "quiet", [], "garden_night | kai:sad closeup flags1")
L("Cassius", "And your card. Send him. Half a sentence. Who sends? You do. Send him where? Isn't it obvious?", "cold",
  [], "card | text:THE READER / (send him.)")
L("Cassius", "Send him home. Write that with your last drop of ink, and your last flag goes away. You live. Out there.", "smirk",
  [], "garden_night | cassius:smirk closeup | red_light")
L("Kai", "And everyone here?", "angry", [], "garden_night | kai:angry closeup flags1")
L("Cassius", "Characters, Kai. They end when the book ends. That's what endings are for.", "cold",
  [], "garden_night | cassius:calm closeup | red_light")
L("Kai_inner", "He walked off whistling. He'd stopped whistling last week. I think he'd decided he'd won.", "dread",
  ["footsteps_slow"], "garden_night | kai:serious closeup flags1 | red_light")
L("System", "Outline card. Status: unfinished. Unfinished things belong to the Unwritten Chapter.", "cold",
  ["system_chime", "glitch"], "system_world | ui:flags 1")

# ---------------------------------------------------------------------------
scene("s06_go", "Day 98: everybody says go", "manor_day", "resolve")
L("Kai_inner", "Day ninety-eight. I told them about the door. I expected a fight. What I got was much worse. Everybody agreed with him.", "quiet",
  [], "kitchen | kai:sad closeup flags1")
L("Hal", "Go home, boy. That's an order. I'd rather miss you than bury you. I've buried enough students.", "serious",
  [], "training_yard | hal:serious closeup")
L("Kai_inner", "Elsa didn't say anything. She just packed me a lunch. For the trip. She was very angry about the sandwiches.", "warm",
  ["cutlery"], "kitchen | elsa:angry closeup")
L("Elsa", "There's cheese. You don't like the cheese. Eat it anyway. I don't know what they feed you over there.", "angry",
  [], "kitchen | elsa:sad closeup")
L("Kai_inner", "Corvin wrote me a reference. Three pages. Excellent butler. Adequate student. Do not let him near a goose.", "smirk",
  ["paper_rustle"], "letter | text:To whom it may concern, / Kai is welcome anywhere. / / Keep him away from geese. / — Headmaster Corvin")
L("Kai_inner", "And Pip found me on the stairs. With a piece of paper. And a face like she'd lost a bet.", "quiet",
  ["footsteps"], "corridor_night | pip:serious closeup")
L("Pip", "Debt forgiven. You don't owe me silver anymore. So you don't have to live long enough to pay. You can go.", "sad",
  [], "corridor_night | pip:sad closeup")
L("Kai_inner", "She'd written it in the same big letters. Every single one of them true. That was the worst part.", "sad",
  [], "letter | text:Kai owes me nothing. / — Pip")
L("Kai", "Pip. That's the nicest thing anyone's ever done to me, and I hate it.", "sad", [], "corridor_night | kai:sad closeup flags1")
L("Pip", "Good. Hate it out there. Where it's safe.", "angry", [], "corridor_night | pip:angry closeup")
L("Kai_inner", "Rook didn't say go. Rook didn't say anything. He just shuffled cards on the kitchen table all evening, and didn't deal a single one.", "quiet",
  ["cards"], "kitchen | rook:sad closeup")
L("System", "World collapse in two days.", "cold", ["system_chime"], "kitchen | ui:collapse 2")
