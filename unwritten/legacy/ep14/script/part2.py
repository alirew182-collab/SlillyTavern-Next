# UNWRITTEN Ep. 14 — part 2 (days 88–95: the other reader, the witch's rule, Hana's line, the prince's line, the raid). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s09_cassius", "Night 88: what the King is", "manor_night", "dark_pad")
L("Kai_inner", "Night eighty-eight. Prince Cassius was sitting on the garden wall again. I was starting to think he lived there.", "tense",
  ["wind"], "garden_night | cassius:smirk closeup")
L("Cassius", "Forty-six. In seven days. With zero experience. You're cheating, butler. I love it.", "smirk",
  [], "garden_night | cassius:smirk closeup")
L("Kai", "You said you'd read past eighty-one. So tell me. What is he?", "serious", [], "garden_night | kai:serious closeup flags14")
L("Cassius", "The King? Oh, that's the best part. He isn't a monster, Kai. He's a hero.", "cold",
  [], "garden_night | cassius:calm closeup")
L("Cassius", "The Author's first one. Before Lucien. Before anyone. She wrote him for a year. Then she deleted him.", "dread",
  ["sub_drop"], "ink_throne | king:calm closeup | red_light")
L("Cassius", "Every chapter since then was written on his back. He's been lying under this story the whole time. Unfinished.", "dread",
  [], "ink_throne | king:angry closeup | red_light")
L("Kai_inner", "A deleted hero. Of course. That's why the Hollows always wanted a sacrifice. Not because they're cruel. Because sacrifice is how heroes end.", "dread",
  [], "garden_night | kai:shock closeup flags14")
L("Cassius", "I could write you a line, you know. Kai is clever. Kai is handsome. Kai is going to die very bravely.", "smirk",
  [], "garden_night | cassius:smirk closeup")
L("Kai", "No, thanks. It wouldn't be true. Well. Two of those wouldn't be.", "dry", [], "garden_night | kai:smirk closeup flags14")
L("Cassius", "Smart boy. One more thing. Free. He knows your handwriting. Ask him where he's seen it.", "cold",
  [], "garden_night | cassius:serious closeup")
L("Kai_inner", "Then he walked off into the dark. Not whistling this time. I think that scared me more.", "dread",
  ["footsteps_slow"], "garden_night | kai:serious closeup flags14 | red_light")

# ---------------------------------------------------------------------------
scene("s10_corvin", "Days 89–90: the headmaster and the witch", "archive", "investigation")
L("Kai_inner", "Day eighty-nine. Corvin took me down to the Archive to see the door. Vesper was waiting with a lamp and her usual opinion of me.", "calm",
  ["footsteps", "paper_rustle"], "witch_archive | vesper:serious closeup")
L("Vesper", "Forty-six. You're borrowing levels from your friends, butler. Bold. Very bold. I'd like to slap whoever taught you.", "dry",
  [], "witch_archive | vesper:smirk closeup")
L("Corvin", "That was me. Partly. Mostly the girl.", "smirk", [], "witch_archive | corvin:smirk closeup")
L("Kai_inner", "The door was at the bottom of the Ledger room. Not a door, really. A page the size of a house, with no words on it.", "awed",
  ["magic_hum"], "witch_archive_red | kai:shock closeup flags14 | red_light")
L("Vesper", "It reads you. Forty-nine, and it opens. Forty-eight, and you're a very sad bookmark.", "cold",
  [], "witch_archive_red | vesper:serious closeup | red_light")
L("Kai_inner", "On the way back up, Corvin stopped on the stairs. Halfway. He does everything halfway on stairs. He says it's his knees. It's his heart.", "quiet",
  ["footsteps_slow"], "witch_archive | corvin:calm closeup")
L("Corvin", "Forty-six years I've run that Academy, Kai. Every year I write the list of who's welcome. Every year I leave someone off.", "quiet",
  [], "witch_archive | corvin:sad closeup")
L("Corvin", "Usually it's me. Not this year.", "warm", ["quill"], "quill_write | text:Kai is welcome here. Always.")
L("System", "Co-author bonus. Level forty-seven. Death flags removed: three.", "cold",
  ["system_chime", "magic_flare"], "witch_archive | ui:level 47 | gold_light | levelup")
L("Kai_inner", "Vesper watched the whole thing from the top of the stairs. She didn't say anything. She didn't take the pen.", "quiet",
  [], "witch_archive | vesper:calm closeup")
L("Vesper", "Don't look at me like that. I keep the Ledger, boy. The one who keeps the book doesn't get to be in it.", "cold",
  [], "witch_archive | vesper:serious closeup")
L("Vesper", "But I'll be at the door on ninety-five. Somebody has to write down what you idiots do.", "smirk",
  [], "witch_archive | vesper:smirk closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s11_seren", "Days 91–92: Hana's line", "manor_night", "resolve")
L("Kai_inner", "Two levels left. Three days. And two people who hadn't touched the quill. The two I'd have bet my life on.", "tense",
  ["clock"], "study | kai:serious closeup flags11")
L("Kai_inner", "Seren kept teaching. Lucien kept training. Neither of them mentioned it. That's how I knew they were both thinking about it.", "quiet",
  [], "study | seren:serious closeup")
L("Kai_inner", "Night ninety-one. The roof. Two coffees. One for drinking, one for putting out fires. She didn't laugh this time.", "quiet",
  ["wind"], "rooftop_night | seren:sad closeup")
L("Seren", "You want to know why I haven't written anything.", "quiet", [], "rooftop_night | seren:sad closeup")
L("Kai", "I wasn't going to ask. Asking doesn't count.", "quiet", [], "rooftop_night | kai:calm closeup flags11")
L("Seren", "Everything I say here comes true, Kai. That's the whole reason I stayed. Words matter here.", "quiet",
  [], "rooftop_night | seren:sad closeup")
L("Seren", "So I'm scared. Because if I write about you, I'll write the truth. And I don't know what the truth will do to you.", "quiet",
  [], "rooftop_night | seren:sad closeup | red_light")
L("Kai_inner", "She took the quill anyway. She wrote two words. Then she stopped. And she didn't cross them out.", "quiet",
  ["quill"], "rooftop_night | seren:serious closeup")
L("Seren", "Crossed-out lines turn into Hollows. I'm not giving that king another soldier. Especially not this one.", "smirk",
  [], "rooftop_night | seren:smirk closeup")
L("Kai_inner", "She turned the page over, so I'd never see those two words. Then she wrote something else. Something a teacher writes.", "warm",
  ["page_turn", "quill"], "quill_write | text:Kai learned to write.")
L("System", "Co-author bonus. Level forty-eight. Death flags removed: three.", "cold",
  ["system_chime", "magic_flare"], "rooftop_night | ui:level 48 | gold_light | levelup")
L("Seren", "Don't make that face. It's true. Your esses still lean right. But you learned.", "warm",
  [], "rooftop_night | seren:warm closeup | gold_light")
L("Kai_inner", "I never asked her about the other side of that page. I know Hana. If she wanted me to read it, she'd have underlined it.", "warm",
  [], "rooftop_night | kai:warm closeup flags8 | gold_light")

# ---------------------------------------------------------------------------
scene("s12_lucien", "Days 93–94: the prince's line", "manor_night", "dark_pad")
L("Kai_inner", "Forty-eight. One level. Two days. And one prince who left the room every time the quill came out of my pocket.", "tense",
  [], "corridor_night | lucien:serious closeup flags1")
L("Kai_inner", "Night ninety-four, I couldn't find him. Not in his room. Not on the roof. His lamp was off. His lamp is never off.", "panic",
  ["footsteps_run", "heartbeat"], "corridor_night | kai:panic closeup flags8")
L("Kai_inner", "I found him at the Archive stairs. Sword. Travel cloak. No one else. Exactly where the book said he'd be.", "dread",
  ["sub_drop"], "witch_archive | lucien:serious closeup flags1 | red_light")
L("Lucien", "You weren't supposed to wake up. Elsa wrote that you'd sleep. I made her write it twice.", "quiet",
  [], "witch_archive | lucien:sad closeup flags1")
L("Kai", "You were going alone. After all of it. You were going to do the line.", "angry",
  [], "witch_archive | kai:angry closeup flags8")
L("Lucien", "Kai, it's one sentence. Lucien goes alone. If I do it, nobody else has to. You, Seren, Elsa, the goat. Nobody.", "serious",
  [], "witch_archive | lucien:serious closeup flags1")
L("Lucien", "I tried writing something else. Every night. The pen kept stopping. I think it knew I was lying.", "sad",
  [], "witch_archive | lucien:sad closeup flags1")
L("Kai", "Then write the true one. Not the brave one. The true one. Who does what, Lucien. Give it somewhere better to go.", "determined",
  [], "witch_archive | kai:determined closeup flags8 | gold_light")
L("Kai_inner", "He was quiet for a very long time. Long for Lucien. Almost four seconds.", "quiet",
  [], "witch_archive | lucien:calm closeup flags1")
L("Lucien", "Fine. But if this levels you up, I'm never hearing the end of it.", "smirk",
  [], "witch_archive | lucien:smirk closeup flags1")
L("Kai_inner", "He wrote like a prince. Too many loops. And he pressed so hard the nib went through to the next page.", "warm",
  ["quill", "magic_hum"], "quill_write | text:Kai comes with me.")
L("Kai_inner", "Who, Kai. Does, comes. What, with me. It wasn't alone anymore. The story had somewhere better to go.", "warm",
  [], "witch_archive | kai:warm closeup flags8 | gold_light")
L("System", "Co-author bonus. Level forty-nine. Death flags removed: four.", "cold",
  ["system_chime", "magic_flare", "impact_big"], "witch_archive | ui:level 49 | gold_light | levelup")
L("Kai_inner", "And behind us, at the bottom of the stairs, a page the size of a house started to glow.", "awed",
  ["magic_flare", "riser_long"], "witch_archive_red | kai:shock closeup flags4 | red_light")
L("Lucien", "Right. Go and wake everyone up. If we're doing this, we're doing it properly. Elsa will kill us otherwise.", "determined",
  [], "witch_archive | lucien:determined closeup flags1")

# ---------------------------------------------------------------------------
scene("s13_raid", "Day 95: the Unwritten Chapter", "archive", "climax")
L("Kai_inner", "Day ninety-five. We went down at dawn. All of us. Vesper held the lamp and a notebook, and wrote down everything we did wrong.", "determined",
  ["footsteps", "magic_hum"], "witch_archive | vesper:smirk closeup")
L("Kai_inner", "On the other side of the door, there was a bridge. Made of pages. Over a sea of ink. Somebody's whole first novel, falling apart under our feet.", "awed",
  ["wind", "paper_rustle"], "page_bridge | kai:shock closeup flags4")
L("Kai_inner", "Then the Hollows came. Not fifty. Hundreds. Every sentence the Author ever crossed out, all at once.", "panic",
  ["crowd_panic", "sub_drop"], "page_bridge | kai:panic closeup flags4 | red_light | speed_lines")
L("Seren", "Left! No, right! No, I don't, I don't know this part! Nobody's ever read this part!", "panic",
  [], "page_bridge | seren:shock closeup | speed_lines")
L("Kai_inner", "For the first time in two lives, Hana didn't know what came next. She looked terrified. Then she looked delighted.", "awed",
  [], "page_bridge | seren:smirk closeup")
L("Seren", "Okay. Okay! Then we write it! Elsa, left! Hal, middle! Rook, do the thing you're not allowed to do!", "shout",
  [], "page_bridge | seren:determined closeup | speed_lines")
L("Kai_inner", "Elsa went left with a frying pan and the face she uses for staff who are late. Three Hollows simply gave up.", "smirk",
  ["impact", "impact"], "page_bridge | elsa:angry closeup | impact_frame")
L("Kai_inner", "Hal went through the middle like a sentence with no commas. Sixty years of sword, and every single one of them was there.", "awed",
  ["blade_swing", "blade_ring", "impact_big"], "page_bridge | hal:determined closeup | speed_lines")
L("Kai_inner", "Rook did the thing he's not allowed to do. I still don't know what it was. Pip clapped.", "smirk",
  ["whoosh", "crash", "comedic_sting"], "page_bridge | rook:smirk closeup")
L("Corvin", "Barrier up! Everyone behind me! I've been waiting forty-six years to shout that!", "shout",
  ["magic_flare"], "page_bridge | corvin:determined closeup | gold_light")
L("Kai_inner", "And Lucien lit the bridge from one end to the other. Gold fire. Not a single Hollow got past him. Not one got past me either.", "determined",
  ["whoosh_fire", "fire_roar"], "page_bridge | lucien:determined closeup flags1 | gold_light | impact_frame")
L("System", "Enemies defeated: three hundred and eleven. Experience gained: zero.", "cold", ["system_chime"], "page_bridge | ui:exp")
L("Kai", "Yes. Thank you. I know.", "deadpan", ["comedic_sting"], "page_bridge | kai:deadpan closeup flags4")

# ---------------------------------------------------------------------------
scene("s14_king", "Day 95: the Hollow King", "archive", "climax")
L("Kai_inner", "The bridge ended in a throne room. The one from the first page of this story. Well. The first page of this episode.", "dread",
  ["footsteps_slow"], "ink_throne | kai:serious closeup flags4")
L("HollowKing", "The chapter requires a sacrifice. It always has. Ask your prince. He's read his lines.", "threat",
  ["sub_drop"], "ink_throne_red | king:calm closeup | red_light")
L("Kai_inner", "Lucien stepped forward. One step. Exactly like the book said he would. And this time, I stepped with him.", "determined",
  ["footsteps_slow"], "ink_throne_red | lucien:determined closeup flags1 | red_light")
L("Lucien", "Kai comes with me. It's written. Take it up with my handwriting.", "determined",
  [], "ink_throne_red | lucien:smirk closeup flags1 | red_light")
L("HollowKing", "Two? The line says one. The line always says one.", "angry",
  ["glitch"], "ink_throne_red | king:angry closeup | red_light")
L("Kai_inner", "He moved like a deleted paragraph. All at once, and nowhere. Hal caught the first blow. Elsa caught the second. With the pan.", "panic",
  ["blade_ring", "impact_big"], "ink_throne_red | hal:angry closeup | impact_frame | speed_lines")
L("HollowKing", "I was the first, butler. She wrote me for a year. I was going to save the world. Then she crossed me out and wrote him on top.", "angry",
  [], "ink_throne_red | king:angry closeup | red_light")
L("HollowKing", "A hero without an ending is a hole. And a hole is hungry. So I take endings. One prince at a time.", "threat",
  [], "ink_throne_red | king:smirk closeup | red_light")
L("Kai_inner", "A hole. A no. The thing the story pours everything into. Seren had taught me that on day seventy-one, with two coffees and a blackboard.", "thoughtful",
  ["heartbeat"], "ink_throne | kai:serious closeup flags4")
L("Kai_inner", "You don't fight a sentence. You give it somewhere better to go.", "determined",
  [], "ink_throne | kai:determined closeup flags4 | gold_light")
L("Kai_inner", "I didn't write that he loses. I didn't write that he dies. I wrote the thing nobody had ever written for him.", "determined",
  ["quill", "magic_flare"], "quill_write | text:The Hollow King gets an ending.")
L("Kai_inner", "The quill cracked as I wrote it. A long thin line, right down the middle. Like it had been holding its breath for a year.", "dread",
  ["glass", "sub_drop"], "ink_throne | kai:shock closeup flags4 | red_light")
L("HollowKing", "An ending. For me. Nobody has ever.", "quiet", [], "ink_throne | king:calm closeup | gold_light")
L("HollowKing", "How does it end?", "quiet", [], "ink_throne | king:calm closeup | gold_light")
L("Kai", "You choose. That's how the good ones end. Not with a sacrifice. With a choice.", "warm",
  [], "ink_throne | kai:warm closeup flags4 | gold_light")
L("Kai_inner", "He looked at the throne. Then at the paper sky. Then at Lucien. The hero she'd written on top of him.", "quiet",
  [], "ink_throne | king:calm closeup")
L("HollowKing", "Then I end resting. Tell her. If you ever meet her. Tell her I wasn't angry. I was only unfinished.", "quiet",
  ["magic_hum"], "ink_throne | king:calm closeup | gold_light")
L("Kai_inner", "And he turned into paper. Clean paper. Not a single crossed-out word on it. Then every Hollow in the chapter did the same.", "awed",
  ["paper_rustle", "magic_flare", "riser_short"], "ink_throne | lucien:shock closeup flags0 | gold_light")
L("HollowKing", "One more thing, little butler. Your card. Send him. I've seen it, down here, with the other unfinished things.", "quiet",
  [], "ink_throne | king:serious closeup | red_light")
L("HollowKing", "Finish it. Or one day it ends up here. With me.", "threat",
  ["sub_drop"], "ink_throne_red | king:calm closeup | red_light")
L("System", "Hollow King: ended. Not defeated. Experience gained: zero.", "cold",
  ["system_chime", "impact_big"], "ink_throne | ui:exp")
L("System", "Death flags removed: three. Remaining: one.", "cold", ["system_chime"], "ink_throne | ui:flags 1")
L("Kai_inner", "One. I didn't need the system to tell me which one.", "quiet", [], "ink_throne | kai:serious closeup flags1")

# ---------------------------------------------------------------------------
scene("s15_after", "Day 96: one sentence left", "manor_dawn", "resolve")
L("Kai_inner", "We came up at dawn. Everyone. Bruised, burnt, covered in ink, and alive. Vesper's notebook was full.", "warm",
  ["birds", "footsteps"], "manor_dawn | kai:smile closeup flags1 | gold_light")
L("Vesper", "Fourteen mistakes. Nine of them were the prince. I'll be sending a bill.", "dry",
  [], "manor_dawn | vesper:smirk closeup")
L("Kai_inner", "Elsa made tea. It stayed hot. She looked at it like it had finally learned some manners.", "warm",
  ["comedic_sting"], "kitchen | elsa:smile closeup")
L("Kai_inner", "Pip had brought the goat after all. It had been in the raid the whole time. Nobody could explain how. Rook would not meet my eyes.", "smirk",
  [], "kitchen | pip:smirk closeup")
L("Lucien", "Coffee or tea. I've been meaning to ask for fourteen days. Answer before something else tries to kill us.", "smirk",
  [], "manor_dawn | lucien:smirk closeup flags0")
L("Kai", "Both. One for drinking. One for putting out fires.", "smirk", [], "manor_dawn | kai:smirk closeup flags1")
L("Lucien", "That's the most butler answer I've ever heard. I hate it. I'm writing it down.", "dry",
  [], "manor_dawn | lucien:deadpan closeup flags0")
L("Kai_inner", "Vesper took the quill and held it up to the light. The crack went almost all the way through.", "quiet",
  [], "manor_dawn | vesper:serious closeup")
L("Vesper", "One sentence, boy. That's what's left in it. One. Use it on breakfast and I'll come up here personally.", "serious",
  [], "manor_dawn | vesper:serious closeup")
L("Kai_inner", "One sentence. One flag. One card in my handwriting that nobody had finished. It wasn't hard maths.", "quiet",
  [], "manor_dawn | kai:serious closeup flags1")
L("Kai_inner", "Then Seren pointed up. Above the manor, right across the morning sky, there was a thin white line. Like a page that had started to tear.", "dread",
  ["wind", "sub_drop"], "manor_dawn | seren:shock closeup | red_light")
L("System", "Difficulty: Final. The last level. World collapse in five days.", "cold",
  ["system_chime", "glitch", "impact_big"], "system_world | ui:collapse 5")
L("Kai_inner", "Level forty-nine. Experience gained this arc: zero. Every level I have, somebody gave me.", "warm",
  [], "manor_dawn | kai:warm closeup flags1 | gold_light")
L("Kai_inner", "Seren says that's how you know the hero's ready. Not when he's strong. When he's written by everyone.", "determined",
  [], "manor_dawn | kai:determined closeup flags1 | gold_light")

# ---------------------------------------------------------------------------
scene("s16_end", "Next time", "manor_night", "resolve")
L("Kai", "Next time. The Last Level. Five days. One crack in the sky. One sentence left in the quill.", "serious",
  [], "library | kai:serious closeup")
L("Kai", "And I finally tell everyone the truth about where I come from. Who. Does. What. I'm still working on the what.", "smirk",
  [], "system_world | kai:smirk closeup")
