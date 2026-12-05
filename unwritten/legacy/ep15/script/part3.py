# UNWRITTEN Ep. 15 — part 3 (midnight: the last sentence, the card, coffee, next season). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s11_choice", "Midnight: the last sentence", "manor_night", "climax")
L("Kai_inner", "I took out the quill. The crack went all the way through now. Vesper was right. One sentence. Maybe less.", "quiet",
  ["quill", "glass"], "sky_tear_night | kai:serious closeup flags1")
L("Kai_inner", "Send him home. Three words. I could go back to the train, the lights, the plant. I'd live. I'd even get my battery back.", "quiet",
  ["heartbeat"], "train_night")
L("Kai_inner", "Or I could try to save the world with one sentence. Which is the kind of thing heroes say right before chapter ninety-five.", "dread",
  [], "sky_tear_night | kai:serious closeup flags1 | red_light")
L("Kai_inner", "I couldn't write the world survives. Too big. Too brave. Not true yet. The book doesn't listen to brave. It listens to true.", "thoughtful",
  [], "sky_tear_night | kai:calm closeup flags1")
L("Kai_inner", "And I couldn't ask her to keep writing. Asking doesn't count. Seren taught me that. Favours don't count.", "thoughtful",
  [], "sky_tear_night | seren:serious closeup")
L("Kai_inner", "Then Lucien, behind me, very quietly, said the stupidest thing anybody has ever said at the end of the world.", "quiet",
  [], "sky_tear_night | lucien:calm closeup")
L("Lucien", "Coffee or tea, Kai.", "quiet", [], "sky_tear_night | lucien:smile closeup | gold_light")
L("Kai_inner", "And I understood. You can't write a sentence on tomorrow. But you can write a sentence that needs one.", "awed",
  ["magic_hum", "riser_long"], "sky_tear_night | kai:shock closeup flags1 | gold_light")
L("Kai_inner", "Something small. Something boring. Something true. Who, Kai. Does, makes. What, coffee.", "determined",
  ["quill"], "sky_tear_night | kai:determined closeup flags1 | gold_light")
L("Kai_inner", "I didn't write it on paper. I reached up and wrote it on the tear. On the last page of the book. In the margin, where readers write.", "determined",
  ["quill", "magic_flare", "impact_big"], "quill_write | text:Tomorrow at seven, Kai makes Lucien coffee.")
L("Kai_inner", "The quill broke in half on the full stop. Both pieces turned to gold dust and blew away, up through the tear.", "awed",
  ["glass", "magic_flare", "wind"], "sky_tear_night | kai:shock closeup flags1 | gold_light | impact_frame")
L("System", "Sentence received. Scheduled: tomorrow, seven a.m. Error. Tomorrow does not exist.", "cold",
  ["system_chime", "glitch", "sub_drop"], "system_world | ui:timer 0.01 midnight")
L("Kai_inner", "For one second, I thought I'd got it wrong. I thought I'd spent the last ink in two worlds on a coffee.", "panic",
  ["heartbeat_fast"], "sky_tear_night | kai:panic closeup flags1 | red_light")
L("Kai_inner", "Then, on the other side of the tear, the woman in two blankets woke up.", "awed",
  ["ui_tick"], "author_room")
L("Kai_inner", "She rubbed her eyes. She looked at her screen. At a sentence she hadn't written, in a hand that leaned right.", "awed",
  ["keyboard"], "phone_comment | ch399 | author_reply | text:...who wrote this?")
L("Kai_inner", "And then, for the first time in two years, she started to type.", "warm",
  ["keyboard", "riser_long"], "phone_comment | ch399 | author_reply | text:Chapter 400. Okay. Let's see what happens at seven.")
L("System", "Chapter four hundred: begun. Tomorrow: exists. World collapse: cancelled.", "cold",
  ["system_chime", "magic_flare", "impact_big"], "sky_tear_night | ui:gold | gold_light")
L("Kai_inner", "The tear stitched itself shut. Not with thread. With words. New ones. Hers. Her esses still leaned left.", "awed",
  ["paper_rustle", "magic_hum"], "sky_tear_night | kai:warm closeup flags1 | gold_light")

# ---------------------------------------------------------------------------
scene("s12_card", "Midnight: two readers, one sentence", "manor_night", "resolve")
L("Kai_inner", "Everyone cheered. Elsa hugged Hal. Hal allowed it. Pip hugged the goat. The goat was no longer a sketch, and was furious about it.", "warm",
  ["crowd_panic", "comedic_sting"], "sky_tear_night | elsa:smile closeup | gold_light")
L("Kai_inner", "And the number over my head didn't move. One. One flag. My card was still half a sentence. And the quill was gone.", "dread",
  ["sub_drop", "heartbeat"], "sky_tear_night | kai:serious closeup flags1 | red_light")
L("System", "Outline card: unfinished. Unfinished things belong to the Unwritten Chapter.", "cold",
  ["system_chime", "glitch"], "card | text:THE READER / (send him.)")
L("Kai_inner", "My hands started to go white at the edges. Quietly. Like a garden.", "dread",
  ["wind"], "sky_tear_night | kai:shock closeup flags1 | red_light")
L("Kai_inner", "And Seren took a folded piece of paper out of her pocket. The page from the roof. Day ninety-one. The two words she'd never shown me.", "quiet",
  ["paper_rustle"], "sky_tear_night | seren:serious closeup")
L("Seren", "I worked out your card weeks ago, Kai. You didn't write send him home. You wrote it on the train, half asleep, after chapter three ninety-nine.", "quiet",
  [], "sky_tear_night | seren:calm closeup")
L("Seren", "Lucien goes alone. And you got angry, and you wrote: no. Send him. You were never talking about you. Him is Lucien.", "warm",
  [], "sky_tear_night | seren:warm closeup")
L("Kai_inner", "I remembered. The last train. The comment. My pen running out. I fell asleep on half a sentence, and I woke up as Butler number two.", "awed",
  ["wind"], "train_night")
L("Seren", "I was scared to show you. If I finished it, it meant you were only sent here for someone else. I didn't know if that would hurt.", "sad",
  [], "sky_tear_night | seren:sad closeup")
L("Kai_inner", "She unfolded the page and held it under my card. Same ink. Two hands. Two readers. One sentence.", "warm",
  ["magic_hum"], "card | text:THE READER / (send him a friend.)")
L("System", "Outline card complete. Co-authors: two readers. Co-author bonus.", "cold",
  ["system_chime", "magic_flare", "riser_short"], "sky_tear_night | ui:level 50 | gold_light | levelup")
L("System", "Level fifty. The last level. Death flags removed: one. Remaining: zero.", "cold",
  ["system_chime", "impact_big"], "sky_tear_night | ui:flags 0 | gold_light")
L("Kai", "It doesn't hurt. Being sent for somebody. It's the best job I've ever had.", "warm",
  [], "sky_tear_night | kai:warm closeup flags0 | gold_light")
L("Lucien", "So. A friend. That's what you are. In writing. I'm having it framed.", "smirk",
  [], "sky_tear_night | lucien:smirk closeup | gold_light")
L("Kai_inner", "Zero flags. For the first time in a hundred days, there was nothing above my head but sky. Normal sky. Boring sky.", "warm",
  ["wind", "birds"], "sky_tear_night | kai:smile closeup flags0 | gold_light")

# ---------------------------------------------------------------------------
scene("s13_morning", "Day 101: seven o'clock", "manor_dawn", "resolve")
L("Kai_inner", "Day one hundred and one. A day that didn't exist yesterday. I got up at six. It was not raining. It was not autumn.", "warm",
  ["birds"], "roof_dawn | kai:smile closeup flags0")
L("Kai_inner", "At seven exactly, I made coffee. I have never been so nervous about a coffee in my life. In either life.", "nervous",
  ["cup", "clock"], "kitchen | kai:nervous closeup flags0")
L("Kai_inner", "Elsa watched me the entire time. She said nothing. She moved one cup two centimetres to the left. That's Elsa for I'm proud of you.", "warm",
  ["cup"], "kitchen | elsa:smirk closeup")
L("Kai_inner", "I took it up to the roof. Lucien was already there, watching the first sunrise of chapter four hundred.", "warm",
  ["footsteps", "birds"], "roof_dawn | lucien:calm closeup")
L("Lucien", "Coffee. Finally. A straight answer. That only took the end of the world.", "smirk",
  ["cup"], "roof_dawn | lucien:smirk closeup")
L("Lucien", "Kai. Thank you. For the coffee.", "warm", [], "roof_dawn | lucien:smile closeup | gold_light")
L("Kai_inner", "He didn't mean the coffee. We both knew. Neither of us was going to say it. That's how princes and butlers work.", "warm",
  [], "roof_dawn | kai:warm closeup flags0 | gold_light")
L("System", "Sentence fulfilled. Experience gained: one.", "cold", ["system_chime", "magic_flare"], "roof_dawn | ui:exp")
L("Kai", "One? I saved the world, and I get one?", "angry", ["comedic_sting"], "roof_dawn | kai:angry closeup flags0")
L("System", "Difficulty: Normal. Experience is working again. Congratulations. You made a coffee.", "cold",
  ["system_chime"], "roof_dawn | ui:level 50")
L("Kai_inner", "The best one I've ever made. Lucien says it was too bitter. He drank all of it.", "warm",
  [], "roof_dawn | lucien:smile closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s14_end", "Next season", "manor_night", "resolve")
L("Kai_inner", "That night, my phone buzzed. Three percent. It had never been three percent.", "curious",
  ["ui_tick"], "servant_room | kai:shock closeup flags0")
L("Kai_inner", "Chapter four hundred was up. Eleven thousand comments. And one at the very top. From night reader seventeen.", "dread",
  ["ui_tick", "sub_drop"], "phone_comment | reader | ch:400 | text:good chapter, butler. i know what happens in 401. do you?")
L("Kai_inner", "Cassius went home. And he took the ending with him. He's reading this right now. And he's writing back.", "dread",
  ["heartbeat"], "servant_room | kai:serious closeup flags0 | red_light")
L("Kai", "End of season two. Level fifty. Zero flags. One coffee. And a reader on the other side who knows the next chapter better than I do.", "smirk",
  [], "library | kai:smirk closeup")
L("Kai", "Next season, the story has two authors. And only one of them wants a happy ending. Who. Does. What. See you in chapter four hundred and one.", "determined",
  [], "system_world | kai:determined closeup")
