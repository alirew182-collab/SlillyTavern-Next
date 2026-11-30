# UNWRITTEN Ep. 10 — part 2 (days 45–50: the roof, the night of knives, the last lesson). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_roof", "Night 45: the roof", "manor_night", "resolve")
L("Kai_inner", "Night forty-five. You can't sleep with broken ribs. Every position is the wrong one. So I climbed onto the roof. Slowly. Sideways. Like Hal taught me.", "quiet",
  ["wind", "footsteps_slow"], "tower_night | kai:pain flags24")
L("Kai_inner", "Someone was already there. Sitting on the edge, legs over the gutter, eating jam from the jar with a silver spoon. The crown prince.", "smirk",
  [], "tower_night | lucien:calm flags2")
L("Lucien", "Don't tell Elsa. This is her emergency jar.", "dry", [], "tower_night | lucien:smirk closeup flags2")
L("Kai", "Your Highness. What is a crown prince doing on a roof at midnight?", "deadpan", [], "tower_night | kai:deadpan closeup flags24")
L("Lucien", "Being nobody. You can't be a prince on a roof. Nobody bows up here. The pigeons don't care who my father is.", "quiet",
  ["wind"], "tower_night | lucien:calm closeup flags2")
L("Kai_inner", "In the book, Lucien is perfect. Perfect sword. Perfect speech. Perfect hair, even in the rain. The author loved him so much she never let him be tired.", "thoughtful",
  [], "tower_night | lucien:serious flags2")
L("Kai_inner", "He looked tired. He looked like a boy who had been perfect for years and would like to stop for one night.", "quiet",
  [], "tower_night | lucien:sad closeup flags2")
L("Lucien", "Do you know what it's like, Kai? Everyone already knows what I'll say. Before I say it. Like my lines were written a long time ago.", "quiet",
  [], "tower_night | lucien:sad closeup flags2")
L("Kai_inner", "I didn't answer. Because I did know. I had read his lines. All of them. Some of them twice, because they were really good.", "sad",
  [], "tower_night | kai:sad closeup flags24")
L("Kai", "Then say something unwritten. Right now. Something the perfect prince would never say.", "warm", [],
  "tower_night | kai:smile closeup flags24")
L("Lucien", "...I hate the color gold. Everything I own is gold. I'd like one blue thing. A blue cup. That's all.", "quiet",
  [], "tower_night | lucien:smile closeup flags2")
L("Kai_inner", "It was the stupidest, smallest secret in the kingdom. It wasn't in any chapter. Over his head, the flags held very still, like they were listening.", "warm",
  ["magic_hum"], "tower_night | lucien:calm closeup flags2 | gold_light")
L("Lucien", "Your turn. Something unwritten.", "smirk", [], "tower_night | lucien:smirk closeup flags2")
L("Kai", "I've never seen snow before this winter. Where I come from, it's always grey. And it rains on the buses.", "quiet",
  [], "tower_night | kai:calm closeup flags24")
L("Lucien", "What's a bus?", "confused", [], "tower_night | lucien:shock closeup flags2")
L("Kai", "A very large carriage that is always late. You'd hate it. It isn't gold.", "smirk", [], "tower_night | kai:smirk closeup flags24")
L("Kai_inner", "He laughed. Not the prince laugh, the polite one he uses at balls. A real one. It scared a pigeon off the gutter.", "warm",
  ["wind"], "tower_night | lucien:smile closeup flags2")
L("System", "Bond with Lucien deepened. Unwritten words exchanged: two. Level up. Level twenty-six.", "cold", ["system_chime", "magic_flare"],
  "tower_night | ui:level 26")
L("Lucien", "Kai. Your face, when you look above people's heads. You're counting something. You've been doing it since the North.", "serious",
  [], "tower_night | lucien:serious closeup flags2")
L("Kai", "Ask me on day ninety-six.", "quiet", [], "tower_night | kai:sad closeup flags24")
L("Lucien", "Why ninety-six?", "serious", [], "tower_night | lucien:serious flags2")
L("Kai", "Because by then, either I'll tell you everything, or it won't matter.", "quiet", ["wind"],
  "tower_night | kai:calm closeup flags24")
L("Kai_inner", "He didn't push. He handed me the jar. We ate Elsa's emergency jam on the roof until it was gone. In the morning, she knew. She always knows.", "warm",
  [], "tower_night | lucien:smile flags2")

# ---------------------------------------------------------------------------
scene("s08_knives", "Day 47: the night of knives", "manor_day", "investigation")
L("Kai_inner", "Day forty-seven. Seren didn't run into the kitchen this time. She walked in very slowly. That was worse.", "dread",
  ["footsteps_slow"], "library | seren:serious")
L("Seren", "Chapter three hundred and five. The night of knives. It was in the spring. It's tomorrow night. The Founders' Ball.", "dread",
  ["page_turn", "sub_drop"], "library | seren:serious closeup")
L("Kai_inner", "Chapter three hundred and five. Assassins on the palace roof during the ball. In the book, the prince survives. He survives because his knight stands in front of him.", "dread",
  [], "book_page | head:CHAPTER_305 | text:THE NIGHT OF KNIVES")
L("Kai_inner", "Aria's last flag. One small flag. The only one she had left. And it was this one.", "dread",
  ["heartbeat"], "library | aria:serious closeup flags1 | red_light")
L("Aria", "So I stand in front of him. That's my job. The book got that part right.", "cold", [],
  "library | aria:serious closeup flags1")
L("Kai", "The book got the next part right too. That's the problem.", "serious", [], "library | kai:serious closeup flags24")
L("Kai_inner", "We made a plan. Elsa would hold the kitchen stairs with Finn and four very large pans. Celia would stay in the hall, because a Saintess in a ballroom stops people from noticing knives.", "serious",
  ["paper_rustle"], "library | elsa:serious flags2")
L("Kai_inner", "Aria would stand where the book said. And I would stand where the book didn't say anything. Hal's lesson three.", "determined",
  [], "library | kai:determined closeup flags24")
L("Hal", "And me?", "dry", [], "library | hal:calm flags0")
L("Kai", "You're not in this chapter. You're not in any chapter. You don't have to come.", "serious", [], "library | kai:serious closeup flags24")
L("Hal", "Boy. I've had twenty years of not having to. It's very boring.", "dry", [], "library | hal:smirk closeup flags0")

# ---------------------------------------------------------------------------
scene("s08b_prep", "Day 47: preparations", "manor_day", "light_ostinato")
L("Kai_inner", "The rest of day forty-seven was preparations. In Hell, preparations look a lot like panic, but with lists.", "deadpan",
  ["paper_rustle", "clock"], "kitchen | elsa:serious flags2")
L("Kai_inner", "Elsa sharpened every knife in the kitchen. Then she sharpened the spoons. Finn asked why. She said, so they know I'm serious.", "smirk",
  ["blade_draw", "comedic_sting"], "kitchen | elsa:calm closeup flags2")
L("Finn", "Captain. Sorry. Housekeeper. What do I do if a man with a knife comes up the kitchen stairs?", "nervous", [],
  "kitchen | finn:shock flags0")
L("Elsa", "You say good evening. Then you hit him with the big pan. Manners first, Finn. Always manners first.", "dry",
  ["impact_soft"], "kitchen | elsa:smirk closeup flags2")
L("Kai_inner", "Seren read chapter three hundred and five eleven times. She found three mistakes in the author's spelling and one in the assassins' plan.", "smirk",
  ["page_turn"], "library | seren:serious")
L("Seren", "The book says six men. The fourth climbs from the gutter. But there's no ladder on that side. He must already be on the roof. Hiding. Since sunset.", "serious",
  [], "library | seren:serious closeup")
L("Kai", "Seren. You're terrifying. Thank you.", "serious", [], "library | kai:serious closeup flags24")
L("Seren", "I've been reading horror novels since I was nine. Assassins are just villains with a schedule.", "dry", [], "library | seren:calm closeup")
L("Kai_inner", "Celia came in the evening with bandages. Her face said she'd been arguing with heaven all afternoon. She probably had.", "quiet",
  ["door_creak"], "library | celia:serious flags4")
L("Celia", "I can't heal you. Fine. But I can heal everyone around you. So stand near people, Kai. That's an order from the Church.", "serious",
  [], "library | celia:serious closeup flags4")
L("Kai_inner", "Then Lucien walked in. He looked at the plan, at the blue line where I'd drawn myself on the gutter. He said nothing. He just moved his own name. Behind Aria's.", "quiet",
  ["paper_rustle"], "library | lucien:serious closeup flags2")
L("Lucien", "If she's going to stand in front of me, I'll make it easy for her. That's what princes are for. Apparently.", "quiet",
  [], "library | lucien:calm closeup flags2")

# ---------------------------------------------------------------------------
scene("s09_ball", "Night 48: the Founders' Ball", "fire", "climax")
L("Kai_inner", "Night forty-eight. The Founders' Ball. Gold everywhere. Gold walls, gold cups, gold prince. I saw Lucien hold his gold cup and sigh at it.", "smirk",
  ["crowd_panic", "cutlery"], "banquet | lucien:calm flags2")
L("Kai_inner", "I wore my butler's coat. My ribs were taped so tight I could only breathe in small, sensible portions. Hal would have approved.", "deadpan",
  [], "banquet | kai:tense flags24")
L("Kai_inner", "At midnight, the orchestra stopped. The lamps went out, one by one, from the far end of the hall. Like someone was turning pages.", "dread",
  ["sub_drop", "glitch"], "great_hall | crowd_silhouettes | red_light")
L("Kai_inner", "On the roof, I heard the footsteps first. Six of them. Grey masks. Short knives. The kind of men the book describes in one sentence and kills in the next.", "dread",
  ["footsteps", "blade_draw"], "tower_night | crowd_silhouettes | red_light")
L("Aria", "Your Highness. Behind me.", "command", ["blade_draw"], "tower_night | aria:determined closeup flags1 | rim_light")
L("Lucien", "Aria, I can fight!", "shout", [], "tower_night | lucien:shout closeup flags2")
L("Aria", "I know. That's why you're behind me. It's an honour.", "cold", [], "tower_night | aria:angry closeup flags1")
L("Kai_inner", "The first two came at her together. She cut both knives out of the air. The third came from the left. The book said the third came from the left.", "tense",
  ["blade_ring", "blade_swing", "impact"], "tower_night | aria:shout closeup flags1 | speed_lines")
L("Kai_inner", "In the book, the fourth one comes from behind. Over the gutter. Where nobody is looking. That's the knife. That's her last page.", "dread",
  ["heartbeat_fast"], "tower_night | aria:determined closeup flags1 | red_light")
L("Kai_inner", "So I wasn't standing in front of the prince. I was standing at the gutter. Where nobody was looking. Lesson three. Stand in the right place.", "determined",
  ["wind"], "tower_night | kai:determined closeup flags24 | rim_light")
L("Kai_inner", "The fourth man came over the edge. He saw me. A butler. Three broken ribs. Holding a sword like a slightly heavier teacup.", "tense",
  ["whoosh", "blade_draw"], "tower_night | guard:angry | speed_lines")
L("Kai_inner", "I didn't fight him. I couldn't fight him. I did the only thing I'd practised forty-one times. I fell. Sideways. On purpose. And I took his ankle with me.", "determined",
  ["whoosh", "impact_big"], "tower_night | kai:shout closeup flags24 | impact_frame")
L("Kai_inner", "We went over the edge together. He fell down. I rolled. Onto the balcony below. Exactly like the lesson. Exactly not like chapter three hundred and nine.", "awed",
  ["crash", "impact"], "tower_night | kai:pain closeup flags24 | speed_lines")
L("Kai_inner", "Above me, the fight kept going. The fifth and sixth came at once. Aria was holding two knives back with one sword. Her elbow was too high.", "dread",
  ["blade_ring", "heartbeat_fast"], "tower_night | aria:pain closeup flags1 | red_light")
L("Kai_inner", "And then there was another sound. Not a knife. Wood. A wooden sword, hitting a steel one, very hard, from the right place.", "awed",
  ["blade_ring", "impact_big"], "tower_night | hal:angry closeup flags0 | impact_frame")
L("Hal", "Elbow, little thief.", "command", [], "tower_night | hal:serious closeup flags0 | rim_light gold")
L("Kai_inner", "Back to back. The old master and the knight he raised. A wooden sword and a real one. The masks didn't stand a chance. Neither did the chapter.", "awed",
  ["blade_ring", "blade_swing", "impact", "impact"], "tower_night | aria:determined closeup flags1 | speed_lines")
L("Kai_inner", "Over Aria's head, her last flag tore in half. Like paper. Like a page that had been read too many times.", "awed",
  ["ui_tick_down", "magic_flare"], "tower_night | aria:shock closeup flags0 | gold_light")
L("System", "Chapter three hundred and five failed. The night of knives. The knight survives.", "cold", ["system_chime"],
  "tower_night | ui:quest gold")
L("System", "Death flag removed. Knight Aria. One to zero.", "cold", ["system_chime", "magic_flare"], "tower_night | ui:flags 0")
L("Kai_inner", "Zero. The first zero in the whole party. The iron knight, with nothing over her head but snow that wasn't falling.", "warm",
  [], "tower_night | aria:smile closeup flags0 | gold_light")
L("Kai_inner", "But over Hal's head, the grey zero flickered. And turned red. And became a one.", "dread",
  ["ui_tick", "sub_drop"], "tower_night | hal:calm closeup flags1 | red_light")
L("Kai_inner", "He had stepped back into the story. And the story had noticed. A man who could not die for twenty years now had one way to.", "quiet",
  [], "tower_night | hal:calm closeup flags1")

# ---------------------------------------------------------------------------
scene("s10_after", "Day 49: the morning after", "manor_dawn", "resolve")
L("Kai_inner", "Day forty-nine. Morning. I woke up in the infirmary again. The doctor looked at my ribs and said a word they don't print in books.", "deadpan",
  ["door_creak"], "infirmary | kai:pain flags24")
L("Kai_inner", "Everyone was there. Elsa with soup. Finn with the pot on his head. Celia with a book she was going to read badly. Aria, asleep in a chair, still holding her sword.", "warm",
  [], "infirmary | elsa:smile flags2")
L("Elsa", "You fell off a roof. On purpose. Before lunch.", "cold", [], "infirmary | elsa:serious closeup flags2")
L("Kai", "Technically it was after midnight. So it was after dinner.", "deadpan", [], "infirmary | kai:deadpan closeup flags24")
L("Elsa", "...Eat your soup.", "warm", [], "infirmary | elsa:smile closeup flags2")
L("Kai_inner", "Then the System gave me the bill. In Hell, everything has a bill.", "dread", ["system_chime"],
  "infirmary | ui:event red")
L("System", "Death flag added. Reader. The chapter remembers who broke it. Twenty-four to twenty-five.", "cold", ["system_chime", "glitch"],
  "infirmary | kai:pain closeup flags25 | red_light")
L("System", "Death flag removed. Chapter three hundred and nine. He falls from the roof. The Reader fell correctly. Twenty-five to twenty-four.", "cold",
  ["system_chime", "magic_flare"], "infirmary | kai:shock closeup flags24 | gold_light")
L("Kai_inner", "The flag that had been bending since lesson two finally let go. Because I hadn't fallen from the roof. I'd fallen off it. There's a difference. Hal says so.", "warm",
  ["ui_tick_down"], "infirmary | kai:smile closeup flags24")
L("Kai_inner", "Hal was sitting by the window with his new flag. He kept looking up at it, like a man given a very ugly hat he secretly liked.", "smirk",
  [], "infirmary | hal:smile closeup flags1")
L("Hal", "One. I have one. Do you know what that means, boy? Something can happen to me. I could lose at cards tonight.", "smile",
  [], "infirmary | hal:smile closeup flags1")
L("Kai", "You could die, Master Hal.", "serious", [], "infirmary | kai:serious closeup flags24")
L("Hal", "Yes. That's what being alive costs. I'd forgotten the price. It's cheaper than I remembered.", "quiet",
  [], "infirmary | hal:calm closeup flags1")
L("Kai_inner", "He'd stepped into the story to save his student. And somehow, one of my flags had gone with him. The one that said the Reader dies alone.", "awed",
  ["ui_tick_down", "magic_hum"], "infirmary | kai:shock closeup flags23 | gold_light")
L("System", "Death flag removed. The Reader dies alone. Twenty-four to twenty-three.", "cold", ["system_chime", "magic_flare"],
  "infirmary | ui:flags 23")
L("Kai_inner", "Twenty-three. The same number I had on day forty-one. A whole week in Hell, and I was exactly where I started. In Hell, standing still is winning.", "determined",
  [], "infirmary | kai:determined closeup flags23")

# ---------------------------------------------------------------------------
scene("s11_roof2", "Night 49: the truth, later", "manor_night", "resolve")
L("Kai_inner", "Night forty-nine. The roof again. Lucien came up with a stolen bottle of wine and a cup. A blue cup.", "warm",
  ["wind", "footsteps_slow"], "tower_night | lucien:smile flags1")
L("Lucien", "I asked the kitchen for one blue thing. Elsa gave me this. She didn't ask why. She just looked at me like she already knew.", "smile",
  ["cup"], "tower_night | lucien:smile closeup flags1 | cup")
L("Kai_inner", "Over his head, there was only one flag now. The other one fell last night, when he stood behind his knight and let her be a knight.", "warm",
  [], "tower_night | lucien:calm closeup flags1")
L("Lucien", "I stood behind her. My whole life, I've been told to stand in front. Last night, standing behind was harder. And better.", "quiet",
  [], "tower_night | lucien:serious closeup flags1")
L("Lucien", "Tell me the truth. Who are you? Not the butler. The other one. The one who looks above people's heads and counts.", "serious",
  [], "tower_night | lucien:serious closeup flags1")
L("Kai_inner", "And this was the moment from the beginning. The roof. The wine. Twenty-three flags. The question I couldn't answer yet.", "quiet",
  ["heartbeat"], "tower_night | kai:thoughtful closeup flags23")
L("Kai", "Someone who read your story. A long time ago, in a grey place where it rains on the buses. Someone who liked it so much he didn't want it to end like it ends.", "quiet",
  [], "tower_night | kai:sad closeup flags23")
L("Lucien", "How does it end?", "quiet", [], "tower_night | lucien:serious closeup flags1")
L("Kai", "Day ninety-six. I promised.", "quiet", ["wind"], "tower_night | kai:calm closeup flags23")
L("Kai_inner", "He didn't push. He poured wine into the blue cup and handed it to me. Then he drank from the bottle, like a prince who had stopped being perfect for one night.", "warm",
  ["cup"], "tower_night | lucien:smile closeup flags1")
L("Lucien", "Then I'll hold you to day ninety-six. And Kai. Whatever the story is, I'm not reading it alone.", "warm",
  [], "tower_night | lucien:smile closeup flags1 | gold_light")
L("Kai_inner", "Down in the yard, a wooden sword tapped against stone. Twice. Hal. Waiting. He could wait now. Something could happen to him while he waited. He seemed to enjoy it.", "smirk",
  ["impact_soft"], "training_yard | hal:smirk flags1")

# ---------------------------------------------------------------------------
scene("s12_duel", "Day 50: one touch", "garden_day", "climax")
L("Kai_inner", "Day fifty. The last lesson. Hal drew a circle in the sand with his wooden sword.", "tense",
  ["blade_swing"], "training_yard | hal:serious flags1")
L("Hal", "One touch. Anywhere. Before sunset. Then you've graduated from terrible to bad.", "command", [],
  "training_yard | hal:serious closeup flags1")
L("Kai_inner", "I tried for six hours. I swung high. He wasn't there. I swung low. He wasn't there either. I swung in the middle, as a compromise. He was very much not there.", "deadpan",
  ["blade_swing", "whoosh", "impact_soft"], "training_yard | kai:pain closeup flags23 | speed_lines")
L("Kai_inner", "Aria watched with her arms crossed. Lucien watched with the blue cup. Finn sold tickets. Nobody had approved the tickets.", "smirk",
  ["comedic_sting"], "training_yard | aria:smirk flags0")
L("Kai_inner", "By the fifth hour, my ribs had stopped complaining. Not because they felt better. Because they had given up on me as a person.", "pain",
  [], "training_yard | kai:pain closeup flags23")
L("Hal", "You're watching my sword. Everyone watches my sword. My sword is the least interesting thing I own.", "dry",
  [], "training_yard | hal:smirk closeup flags1")
L("Kai_inner", "Then what do I watch? He didn't answer. He just tapped his boot on the sand. Twice. Hal never does anything twice by accident.", "thoughtful",
  ["impact_soft"], "training_yard | hal:calm flags1")
L("Kai_inner", "At sunset, I stopped swinging. I breathed small and low. I stopped watching his sword. I watched his left foot. The stupid thing with his left foot.", "determined",
  ["heartbeat"], "training_yard | kai:determined closeup flags23 | rim_light")
L("Kai_inner", "I didn't go where he was. I went where he was going to be. Like reading the next line before the page turns.", "determined",
  ["whoosh"], "training_yard | kai:determined closeup flags23 | speed_lines")
L("Kai_inner", "Tap. The tip of my sword, on the moss-green coat. Very small. Very low. Very sensible.", "awed",
  ["blade_ring", "impact"], "training_yard | hal:shock closeup flags1 | impact_frame")
L("Hal", "...Huh.", "shock", [], "training_yard | hal:shock closeup flags1")
L("Aria", "He touched you. Master. He touched you. I needed six years to touch you.", "shock", [],
  "training_yard | aria:shock closeup flags0")
L("Hal", "You needed six years because of your elbow.", "dry", [], "training_yard | hal:smirk flags1")
L("System", "Hidden lesson complete. The Reader read the next line. Level up. Level twenty-seven.", "cold", ["system_chime", "magic_flare"],
  "training_yard | ui:level 27")
L("Hal", "Still terrible. Come back tomorrow.", "dry", [], "training_yard | hal:smirk closeup flags1")
L("Kai_inner", "From Hal, that was a medal. Aria told me later. He never said tomorrow to anyone. Except her. When she was eight.", "warm",
  [], "training_yard | aria:smile closeup flags0")

# ---------------------------------------------------------------------------
scene("s13_count", "Night 50: the count", "manor_night", "resolve")
L("Kai_inner", "That night, I counted. Celia, four. Lucien, one. Aria, zero. Elsa, two. Hal, one, and very proud of it. And me. Twenty-three.", "warm",
  [], "kitchen | elsa:smile flags2")
L("System", "Status update. Level twenty-seven. Bond with Hal. Bond with Lucien. The margins remember.", "cold", ["system_chime"],
  "kitchen | ui:stats")
L("Kai_inner", "Somewhere far away, on a phone in another world, someone left a comment on chapter three hundred and five.", "curious",
  [], "phone_comment | reader | ch:305 | text:who is the OLD GUY with the wooden sword??")
L("Kai_inner", "Six hundred likes. Somebody replied, chapter twelve. Somebody else replied, no way. Hal would have liked that. Being argued about. Being remembered.", "warm",
  [], "tavern | hal:smile flags1")
L("Kai_inner", "Late that night, there was a knock at the servants' gate. Not a raven this time. Rook. Teal hair. Gold eyes. A deck of cards in one hand, and no smile. Rook always smiles.", "tense",
  ["door_creak", "wind"], "manor_gate_night | rook:serious flags3")
L("Rook", "Brother. I need a man who can see the future. Pip went to the tables in Lark. She bet her life. And she lost.", "serious",
  [], "manor_gate_night | rook:serious closeup flags3")
L("Kai_inner", "In the book, Rook and Lucien become sworn brothers. Then Rook betrays him. Three flags over his head. And behind him, a city of lights where nobody stops playing.", "dread",
  ["sub_drop"], "lower_town_night | rook:sad closeup flags3 | red_light")
L("System", "Quest received. Brothers. Win the game that cannot be won.", "cold", ["system_chime"],
  "manor_gate_night | ui:quest gold")
L("System", "World collapse in fifty days.", "cold", ["system_chime", "glitch"], "manor_gate_night | ui:collapse 50")
L("Kai_inner", "Fifty days. Level twenty-seven. Twenty-three flags. And three broken ribs, which Hell would not let anyone heal. I picked up my coat anyway.", "determined",
  [], "kai:determined closeup flags23")

# ---------------------------------------------------------------------------
scene("s14_end", "Next time", "manor_night", "resolve")
L("Kai", "Next time. Brothers. A city that never sleeps, a little sister who bet her life, and a thief who calls a prince brother.", "smirk",
  [], "lower_town_night | kai:smirk closeup")
L("Kai", "I've never gambled before. Luck ninety-nine. Plot armour one. What could go wrong?", "deadpan",
  [], "system_world | kai:deadpan closeup")
