# UNWRITTEN Ep. 11 — part 2 (days 57–60: the oath, Hell's shortcut, the Last Hand, the bill). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_oath", "Night 57: the bridge", "lark", "resolve")
L("Kai_inner", "Night fifty-seven. The bridge over the river under the House. Rook's third flag was about this river. He brought us here anyway.", "quiet",
  ["wind", "bell_distant"], "lark_bridge | rook:calm flags3")
L("Rook", "In Lark, when two people want to be brothers, they come to this bridge and swap something they can't replace.", "calm",
  [], "lark_bridge | rook:calm closeup flags3")
L("Rook", "In your book, brother. Who swaps on this bridge?", "quiet", [], "lark_bridge | rook:serious closeup flags3")
L("Kai", "You and Lucien. Chapter three hundred and eighteen. Two of you. And then, two chapters later, one.", "sad",
  [], "lark_bridge | kai:sad closeup flags23")
L("Lucien", "Then we'll be three. A book can break two people. Three is harder. Three is a table. Tables are very stable.", "determined",
  [], "lark_bridge | lucien:serious closeup flags1")
L("Kai", "Young master, I'm a butler. Butlers don't swear oaths on bridges. It's in the contract.", "nervous",
  [], "lark_bridge | kai:nervous closeup flags23")
L("Lucien", "Elsa. Does the butler contract forbid oaths on bridges?", "dry", [], "lark_bridge | lucien:smirk closeup flags1")
L("Elsa", "I wrote the butler contract. Section nine allows bridges. Section ten allows crying afterwards.", "serious",
  [], "lark_bridge | elsa:smirk closeup flags2")
L("Kai_inner", "So we swapped. Rook gave his lucky card, the jack of spades with a bite mark. From the goat.", "warm",
  ["paper_rustle"], "lark_bridge | rook:smile closeup flags3")
L("Kai_inner", "Lucien gave a gold button. The last one he had. He said he hated gold anyway. He held it for a long time first.", "warm",
  [], "lark_bridge | lucien:sad closeup flags1")
L("Kai_inner", "And I gave a white butler's glove. Left hand. Butlers have spares. But that glove had been to the North and back.", "warm",
  [], "lark_bridge | kai:calm closeup flags23")
L("Rook", "Not by blood. Not by name. By choice. That's the oath. It's very short. Gamblers don't like long promises.", "warm",
  [], "lark_bridge | rook:calm closeup flags3 | gold_light")
L("Lucien", "By choice.", "quiet", [], "lark_bridge | lucien:calm closeup flags1 | gold_light")
L("Kai", "By choice.", "quiet", [], "lark_bridge | kai:calm closeup flags23 | gold_light")
L("Kai_inner", "Over Rook's head, the leaning flag finally fell. It didn't burn. It floated down into the river. Very politely.", "awed",
  ["magic_flare"], "lark_bridge | rook:smile closeup flags2 | gold_light")
L("System", "Death flag removed. Rook. Betrays the prince. Three to two.", "cold", ["system_chime", "magic_flare"],
  "lark_bridge | ui:flags 2")
L("System", "New bond formed. Brothers. Rook, Lucien, Kai. Level up. Level thirty.", "cold", ["system_chime"],
  "lark_bridge | ui:level 30")
L("Lucien", "I've never had a brother. I had a mirror and twelve tutors. Now I have two. One of them is a butler.", "warm",
  [], "lark_bridge | lucien:smile closeup flags1")
L("Rook", "And one of them is a thief. You're moving down in the world, prince. Welcome.", "smile",
  [], "lark_bridge | rook:smile closeup flags2")
L("Elsa", "I'm crying because of the wind.", "dry", ["wind"], "lark_bridge | elsa:calm closeup flags2")

# ---------------------------------------------------------------------------
scene("s08_hell", "Day 58: Hell takes a shortcut", "lark", "climax")
L("Kai_inner", "Day fifty-eight. Midday. Which in Lark looks exactly like midnight, but with more breakfast.", "calm",
  ["bell_win"], "lark | kai:calm flags23")
L("Kai_inner", "And then the bells stopped. All of them. At once. In a city that never stops, that's the loudest sound there is.", "dread",
  ["sub_drop"], "lark | kai:shock closeup flags23 | red_light")
L("System", "Hell rule two. Chapter three hundred and twenty moved. The Last Hand begins tomorrow night.", "cold",
  ["system_chime", "glitch"], "lark | ui:event red")
L("Kai", "Of course it did. Hell has never once let me finish a plan.", "deadpan", [], "lark | kai:deadpan closeup flags23")
L("Kai_inner", "And because Rook had torn the card, the story tried a different road. If the thief won't sell the prince, take the prince.", "dread",
  ["footsteps_run"], "lark | red_light")
L("Kai_inner", "Eight men in House red. In an alley that was too narrow for a fight and too wide for an escape.", "tense",
  ["blade_draw"], "lark | guard:angry | red_light")
L("Elsa", "Highness, behind me. Rook, left wall. Kai, sit down somewhere and be a cane.", "command",
  ["blade_draw"], "lark | elsa:angry closeup flags2")
L("Kai_inner", "Elsa had two kitchen knives and a goat. Lucien had blue fire. Rook had knives in places I don't want to describe.", "tense",
  ["magic_flare", "impact"], "lark | lucien:angry flags1")
L("Kai_inner", "And I had three cracked ribs and one lesson from an old man. Don't fight. Stand. And fall sideways, if you must.", "determined",
  ["blade_swing"], "lark | kai:determined closeup flags23")
L("Kai_inner", "A guard grabbed Lucien's coat. I stood exactly where the book didn't need me. And I fell sideways. Into him.", "tense",
  ["impact_big", "crash"], "lark | kai:pain closeup flags23")
L("Kai_inner", "We went into a fruit stall. Him, me, and two hundred oranges. My ribs said several words I won't repeat.", "deadpan",
  ["crash", "comedic_sting"], "lark | kai:pain closeup flags23")
L("Rook", "Brother! You fell on him! That's not a technique! That's an accident with confidence!", "shout",
  ["impact"], "lark | rook:shock closeup flags2")
L("Kai", "Hal calls it standing. It's very advanced standing.", "pain", [], "lark | kai:pain closeup flags23")
L("Kai_inner", "Elsa finished the rest in nine seconds. The goat finished one more. The goat was not invited, but it contributed.", "smirk",
  ["impact", "comedic_sting"], "lark | elsa:smirk closeup flags2")
L("Kai_inner", "Then I looked up. Over my own head. And counted. Twenty-four.", "dread",
  ["sub_drop", "heartbeat"], "lark | kai:shock closeup flags24 | red_light")
L("System", "New death flag. Kai. Bets his life in Lark. Twenty-three to twenty-four.", "cold", ["system_chime", "glitch"],
  "lark | ui:flags 24")
L("Kai_inner", "The book had noticed. If the thief wouldn't betray anyone, and the prince wouldn't be stolen, then someone had to sit at that table.", "dread",
  [], "lark | kai:serious closeup flags24")
L("Kai_inner", "And the book already knew who. It had always known. The one who wasn't supposed to be here.", "dread",
  [], "lark | kai:sad closeup flags24 | red_light")

# ---------------------------------------------------------------------------
scene("s08b_plan", "Day 58: the plan", "manor_night", "investigation")
L("Kai_inner", "That evening, at the inn, I put the plan on the table. It was very small. It fit on one card.", "calm",
  ["paper_rustle"], "tavern | kai:calm closeup flags24")
L("Kai_inner", "The ace of hearts. Pip's lucky card. Rook gave it to me in the spring. Pip said I'd need luck more than levels.", "warm",
  [], "card | text:ACE OF HEARTS")
L("Kai", "Seren says the author described one card in chapter three twenty. The Crown of Ash. Every other card is just a card.", "serious",
  [], "tavern | kai:serious closeup flags24")
L("Kai", "So Madame Odile knows the deck. Every card in it. Because every card in it is written. But this one isn't.", "serious",
  [], "tavern | kai:determined closeup flags24")
L("Rook", "This card has never been in her deck. It's never been in any chapter. It's been in Pip's sock drawer.", "thoughtful",
  [], "tavern | rook:serious closeup flags2")
L("Lucien", "Kai. That's cheating. Bringing your own card to the table is the oldest cheat there is.", "serious",
  [], "tavern | lucien:serious closeup flags1")
L("Kai", "Is it? Seren copied the House rules for me. Rule four. The player may play any card in his hand.", "smirk",
  [], "letter | text:RULE FOUR. / The player may play / any card / in his hand.")
L("Kai", "It never says from whose deck. The author never needed it to. Nobody had ever brought a card from outside the book.", "smirk",
  [], "tavern | kai:smirk closeup flags24")
L("Elsa", "And the Crown of Ash beats every card in the deck. What does it do against a card that isn't in the deck?", "thoughtful",
  [], "tavern | elsa:thoughtful closeup flags2")
L("Kai", "Nothing, I hope. There's no sentence for it. That's the whole plan. A hand the book can't finish.", "quiet",
  [], "tavern | kai:calm closeup flags24")
L("Rook", "One problem, brother. They search the player at the door. Pockets, sleeves, boots. You'll walk in with no cards at all.", "serious",
  [], "tavern | rook:serious closeup flags2")
L("Kai", "I know. That's why I'm not bringing it in. You are. You're the best cheat in the kingdom.", "smirk",
  [], "tavern | kai:smirk closeup flags24")
L("Rook", "I'm the second best. Cassius cheats like he read the deck. But fine. I'm the best honest cheat.", "smirk",
  [], "tavern | rook:smirk closeup flags2")

# ---------------------------------------------------------------------------
scene("s09_lasthand", "Night 59: the Last Hand", "casino", "climax")
L("Kai_inner", "Night fifty-nine. The top floor of the House. Three hundred people. One green table. And one little sister behind the glass.", "tense",
  ["chips", "footsteps_slow"], "casino | pip:serious flags1")
L("Kai_inner", "They searched me at the door. Pockets, sleeves, boots, and, for some reason, my hair. I walked in with nothing.", "calm",
  [], "casino | guard:serious")
L("Rook", "Good luck, brother.", "calm", [], "casino | rook:calm closeup flags2")
L("Kai_inner", "He shook my hand. Two seconds. A perfectly normal handshake. Afterwards my hand was one card heavier.", "smirk",
  ["paper_rustle"], "casino | rook:smirk closeup flags2")
L("Kai_inner", "And this was the moment from the beginning. The table. The chandelier. A woman who reads. A butler who doesn't.", "quiet",
  [], "casino | odile:calm closeup flags0")
L("Odile", "One hand, butler. Your life against hers. Highest card wins. The House has never lost.", "cold",
  ["cards"], "casino | odile:smirk closeup flags0")
L("Kai", "Deal, Madame.", "calm", ["cards"], "casino | kai:determined closeup flags24")
L("Kai_inner", "She dealt without looking. One card to me. One to herself. She didn't need to look. She had read this page a hundred times.", "tense",
  ["cards"], "casino | odile:smirk closeup flags0")
L("Odile", "The House plays the Crown of Ash.", "cold", ["impact_big"], "card | text:CROWN OF ASH")
L("Kai_inner", "Three hundred people breathed out. That was the end of the chapter. That was always the end of the chapter.", "dread",
  ["sub_drop"], "casino | red_light")
L("Kai_inner", "I didn't turn over the card she gave me. I left it on the table. Face down. I never even looked at it.", "calm",
  [], "card | text:FACE DOWN")
L("Kai", "Rule four, Madame. The player may play any card in his hand. I play this one.", "calm",
  ["impact"], "card | text:TWO CARDS")
L("Kai_inner", "The ace of hearts. A little bent. A little stained. Smelling faintly of Pip's sock drawer.", "warm",
  [], "casino | pip:shock closeup flags1")
L("Odile", "That card is not from my deck.", "cold", [], "casino | odile:shock closeup flags0")
L("Kai", "Your rules don't say it has to be. Read them, Madame. Out loud. Please. Everyone's listening.", "calm",
  [], "casino | kai:calm closeup flags24")
L("Kai_inner", "And for the first time in a hundred years, Madame Odile looked down at the table.", "tense",
  ["heartbeat"], "casino | odile:shock closeup flags0 | red_light")
L("Odile", "Rule four. The player may play any card in his hand.", "quiet", [], "casino | odile:calm closeup flags0")
L("Odile", "The Crown of Ash beats every card in the deck.", "quiet", [], "casino | odile:shock closeup flags0")
L("Kai", "Every card in the deck. Mine isn't in the deck. So it doesn't beat mine. And mine doesn't beat it.", "calm",
  [], "casino | kai:calm closeup flags24")
L("Kai_inner", "A tie. In chapter three hundred and twenty, the Last Hand has never ended in a tie. The page has no sentence for it.", "awed",
  ["glitch", "sub_drop"], "book_page | head:CHAPTER_320 | text:ERROR")
L("Kai_inner", "The chandelier flickered. The bells all over the city rang at once. And the House didn't know what to do.", "awed",
  ["bell_win", "glitch"], "casino | gold_light")
L("Odile", "...A tie returns both stakes. That's rule nine. Nobody has ever needed rule nine.", "quiet",
  [], "casino | odile:calm closeup flags1")
L("Kai_inner", "Both stakes. My life, back to me. And the House's stake. Pip's life. Back to Pip.", "awed",
  [], "casino | pip:shock closeup flags1 | gold_light")
L("Kai_inner", "And over Madame Odile's head, for the very first time, a small red flag appeared. The House had stopped always winning.", "awed",
  ["magic_hum"], "casino | odile:shock closeup flags1")
L("System", "Death flag removed. Pip. Never leaves Lark. One to zero.", "cold", ["system_chime", "magic_flare"],
  "casino | ui:flags 0")
L("System", "Quest complete. Brothers. Win the game that cannot be won. Result: not won. Not lost. Unwritten.", "cold",
  ["system_chime"], "casino | ui:quest gold")
L("System", "Hidden lesson complete. You don't have to win a game. You only have to make it impossible to finish. Level thirty-one.", "cold",
  ["system_chime"], "casino | ui:level 31")
L("Rook", "Brother. You didn't win.", "shock", [], "casino | rook:shock closeup flags2")
L("Kai", "No. I'm terrible at cards inside this building. You saw.", "deadpan", [], "casino | kai:deadpan closeup flags24")
L("Rook", "You didn't win and you didn't lose. That's the most annoying thing anyone has ever done in this House. I love you.", "smile",
  [], "casino | rook:smile closeup flags2")

# ---------------------------------------------------------------------------
scene("s10_pip", "Day 60: the bill", "manor_dawn", "resolve")
L("Kai_inner", "Day sixty. And in Lark, for the first time in a hundred years, somebody opened the shutters. Just one window. Pip's.", "warm",
  ["birds"], "lark | gold_light")
L("Pip", "Rook! You owed the House three thousand gold, and you didn't tell me!", "angry", [], "lark | pip:angry closeup flags0")
L("Rook", "You bet your life at a card table! Your life, Pip! You don't even bet your dessert!", "shout",
  [], "lark | rook:angry closeup flags2")
L("Pip", "I bet my dessert once. I lost. That's why I never bet it again. I bet my life instead. It's very logical.", "smirk",
  ["comedic_sting"], "lark | pip:smirk closeup flags0")
L("Kai_inner", "They shouted at each other for six minutes. Then they hugged for ten. Elsa timed it. Elsa times everything.", "warm",
  [], "lark | rook:smile flags2")
L("Pip", "Kai. You used my ace.", "calm", [], "lark | pip:calm closeup flags0")
L("Kai", "I did. It was very lucky. I'm sorry about the bend.", "warm", [], "lark | kai:smile closeup flags24")
L("Pip", "Keep it. It was never mine. It just lived in my sock drawer, waiting for the right person.", "smile",
  [], "lark | pip:smile closeup flags0")
L("System", "Item returned. Ace of Hearts. Description updated. Not written. Not in any deck. Yours.", "cold",
  ["system_chime"], "card | text:ACE OF HEARTS")
L("Kai_inner", "There was still the debt. Three thousand gold. A tie returns the stakes. It doesn't erase loans. Madame Odile was very clear.", "deadpan",
  [], "casino | odile:calm flags1")
L("Kai_inner", "So Lucien paid. With gold. Gold cufflinks. Gold buckles. The gold hilt of his ceremonial sword. And his gold watch.", "warm",
  ["chips", "chips"], "casino | lucien:calm flags1 | gold_light")
L("Lucien", "I told you. I hate gold. Everything I own is gold. This is the happiest I've been in a jeweller's sense.", "dry",
  [], "casino | lucien:smirk closeup flags1")
L("Odile", "Highness. That watch is worth four thousand alone.", "cold", [], "casino | odile:calm closeup flags1")
L("Lucien", "Then keep the change and buy a window for every floor of this building. People should see the street.", "cold",
  [], "casino | lucien:serious closeup flags1")
L("Kai_inner", "Rook's last flag fell that morning. Quietly. Over the river. He didn't even notice. He was busy buying Pip a pastry.", "warm",
  ["magic_flare"], "lark_bridge | rook:smile closeup flags1 | gold_light")
L("System", "Death flag removed. Rook. Loses his sister in Lark. Two to one.", "cold", ["system_chime"], "lark_bridge | ui:flags 1")
L("Kai_inner", "One left. The river. But a man with a sister who opens windows doesn't go near rivers. I'd make sure of it.", "warm",
  [], "lark_bridge | rook:calm flags1")
L("Kai_inner", "Before we left, Madame Odile stopped me. She held out a letter. Purple wax. A seal I'd seen at a banquet.", "tense",
  ["paper_rustle"], "casino | odile:calm closeup flags1")
L("Odile", "From your prince of Valdren. He said, give it to the butler if he wins. You didn't win. But I don't think he wrote a sentence for a tie either.", "smirk",
  [], "casino | odile:smirk closeup flags1")
L("Cassius", "Well played, butler. Chapter three hundred and twenty was always my least favourite. See you at the Tower.", "smirk",
  [], "letter | text:Well played, butler. / Chapter 320 was always / my least favourite. / See you at the Tower. / — C.")
L("Kai_inner", "Inside the envelope there was a key. Old. Heavy. Ink-black. With a tower stamped on the bow.", "dread",
  ["sub_drop"], "casino | kai:shock closeup flags24 | red_light")

# ---------------------------------------------------------------------------
scene("s11_count", "Night 60: the count", "manor_night", "resolve")
L("Kai_inner", "On the road home, I counted. Pip, zero. Rook, one. Lucien, one. Elsa, two. Madame Odile, one, and very offended about it.", "warm",
  ["footsteps"], "carriage | elsa:smile flags2")
L("Kai_inner", "And me. Twenty-four. Then the flag that said I bet my life in Lark faded. I had bet it. I'd just got it back.", "calm",
  ["magic_hum"], "carriage | kai:calm closeup flags23")
L("System", "Death flag removed. Kai. Bets his life in Lark. Twenty-four to twenty-three.", "cold", ["system_chime"], "carriage | ui:flags 23")
L("Kai_inner", "Then one more. Very quietly. A flag I'd had since the first day of Hell. Dies with no family.", "awed",
  ["magic_flare"], "carriage | kai:shock closeup flags22 | gold_light")
L("System", "Death flag removed. Kai. Dies with no family. Twenty-three to twenty-two. Reason: brothers.", "cold",
  ["system_chime", "magic_flare"], "carriage | ui:flags 22")
L("Kai_inner", "Across from me, Lucien was asleep on Rook's shoulder. Rook was asleep on the goat. The goat was eating my contract.", "warm",
  ["comedic_sting"], "carriage | rook:calm flags1")
L("System", "Status update. Level thirty-one. Bond with Pip. Bond: Brothers. The margins remember.", "cold", ["system_chime"],
  "carriage | ui:stats")
L("Kai_inner", "Somewhere far away, on a phone in another world, someone left a comment on chapter three hundred and twenty.", "curious",
  [], "phone_comment | reader | ch:320 | text:WAIT the butler TIED the house?? is that even allowed")
L("Kai_inner", "Nine hundred likes. Someone replied, check rule four. Someone else replied, the author never wrote rule nine on purpose. Seren would love that thread.", "smirk",
  [], "library | seren:smile closeup")
L("Kai_inner", "And the key in my pocket was getting heavier with every mile. As if it knew where it was going before I did.", "dread",
  ["sub_drop"], "carriage | kai:serious closeup flags22")
L("Lucien", "Kai. That key. It has a tower on it. In your book. Is there a tower?", "quiet",
  [], "carriage | lucien:serious closeup flags1")
L("Kai", "Chapter three hundred and twenty-five. The Tower of Drafts. Where the author kept everything she wrote and threw away.", "dread",
  [], "drafts_tower | red_light")
L("Kai", "Including the first version of you, young master. The one she wrote before she wrote you.", "quiet",
  ["sub_drop"], "carriage | kai:sad closeup flags22 | red_light")
L("System", "World collapse in forty days.", "cold", ["system_chime", "glitch"], "carriage | ui:collapse 40")
L("Kai_inner", "Forty days. Level thirty-one. Twenty-two flags. Two brothers. One goat. I decided not to tell Elsa about the goat's new contract.", "smirk",
  [], "kai:smirk closeup flags22")

# ---------------------------------------------------------------------------
scene("s12_end", "Next time", "manor_night", "resolve")
L("Kai", "Next time. The Tower of Drafts. Lucien meets the Lucien the author wrote first. He's perfect. He's horrible. He wants his life back.", "serious",
  [], "drafts_tower | kai:serious closeup")
L("Kai", "And somewhere at the top, a prince from Valdren is waiting with a book he's read a hundred times. I'll bring the goat.", "smirk",
  [], "system_world | kai:smirk closeup")
