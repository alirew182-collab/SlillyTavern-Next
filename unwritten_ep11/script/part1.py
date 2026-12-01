# UNWRITTEN Ep. 11 — part 1 (days 51–57: the road to Lark, the House, the card under the door). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: the Last Hand", "casino", "tension_pulse")
L("Kai_inner", "Night fifty-nine. The House of Lark. A green table, a gold chandelier, and three hundred people holding their breath.", "quiet",
  ["chips"], "casino | kai:serious closeup flags23")
L("Odile", "One hand, butler. Your life against hers. Highest card wins. The House has never lost.", "cold",
  ["cards"], "casino | odile:smirk closeup flags0")
L("Kai_inner", "Madame Odile. Owner of the House. Above her head, nothing. No flags at all. Not because the story loved her.", "tense",
  [], "casino | odile:calm flags0")
L("Kai_inner", "Because in this book, the House always wins. The author wrote it that way. Once. And never checked again.", "dread",
  ["sub_drop"], "casino | odile:smirk closeup flags0 | red_light")
L("Rook", "Brother. Don't. Please. I'll find another way. I always find another way.", "urgent",
  [], "casino | rook:sad closeup flags2")
L("Kai", "You found one already, Rook. You found me. Sit down. You're making the dealer nervous.", "calm",
  [], "casino | kai:smirk closeup flags23")
L("System", "Luck: ninety-nine. Status: not applicable. This game was written.", "cold", ["system_chime", "glitch"],
  "casino | ui:event red")
L("Kai_inner", "I had level thirty. Twenty-three death flags. Three cracked ribs. And one card in my pocket that wasn't supposed to exist.", "determined",
  ["heartbeat"], "card | text:FACE DOWN")
L("Kai", "Deal, Madame.", "calm", ["cards"], "casino | kai:determined closeup flags23")
L("System", "Difficulty: Hell. World collapse in forty-one days.", "cold", ["system_chime", "glitch"],
  "casino | ui:collapse 41")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Eight days earlier.", "calm", ["page_turn"], "page_turn | title:EIGHT DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_road", "Day 51: the road to Lark", "manor_dawn", "light_ostinato")
L("Kai_inner", "Day fifty-one. Dawn. We left before the manor woke up. Or we tried to.", "calm",
  ["footsteps"], "manor_gate_day | kai:calm flags23")
L("Kai_inner", "Lucien was already sitting in the carriage. In a travelling coat. With a packed lunch. And a face that said, try it.", "deadpan",
  [], "carriage | lucien:smirk flags1")
L("Kai", "Young master. Lark is a gambling city. You are a crown prince. Those are two words that should never meet.", "serious",
  [], "manor_gate_day | kai:serious closeup flags23")
L("Lucien", "Rook calls me brother when he loses at cards. He loses at cards every night. I've counted. I'm his brother.", "dry",
  [], "carriage | lucien:serious closeup flags1")
L("Lucien", "If my brother's sister is in trouble, then my sister is in trouble. That's how brothers work. I read about it.", "smirk",
  [], "carriage | lucien:smirk closeup flags1")
L("Kai_inner", "Elsa was in the carriage too. Obviously. With a basket, a cane for my ribs, and four jars of emergency jam.", "warm",
  ["page_turn"], "carriage | elsa:calm flags2")
L("Elsa", "Hell does not heal you, Kai. So you will sit, you will lean on this cane, and you will not be brave.", "serious",
  [], "carriage | elsa:serious closeup flags2")
L("Kai", "Yes, Miss Elsa. Absolutely no bravery. Only sitting.", "deadpan", [], "carriage | kai:deadpan closeup flags23")
L("Kai_inner", "By the gate, an old man stood with a wooden sword. Hal had come to see us off. Hal never sees anyone off.", "warm",
  ["wind"], "training_yard | hal:calm flags1")
L("Hal", "One lesson for the road, margin boy. In a crooked city, everything moves. Watch what doesn't.", "calm",
  [], "training_yard | hal:calm closeup flags1")
L("Kai", "What if nothing stands still?", "thoughtful", [], "training_yard | kai:thoughtful closeup flags23")
L("Hal", "Then you're not looking hard enough. Go. Bring the little gambler home.", "smirk",
  [], "training_yard | hal:smirk closeup flags1")
L("Kai_inner", "And in the back of the carriage, Rook. Shuffling cards. He hadn't stopped shuffling since midnight.", "sad",
  ["cards"], "carriage | rook:sad flags3")
L("Kai_inner", "Three flags over his head. I read them the way you read a gravestone. Slowly. And hoping you got the name wrong.", "dread",
  ["sub_drop"], "carriage | rook:sad closeup flags3 | red_light")
L("System", "Rook. Flag one. Loses his sister in Lark.", "cold", ["system_chime"], "carriage | ui:event red")
L("System", "Flag two. Betrays the prince.", "cold", ["system_chime"], "carriage | ui:event red")
L("System", "Flag three. Drowns in the river under the House.", "cold", ["system_chime", "glitch"], "carriage | ui:event red")
L("Kai_inner", "Chapter three hundred and twenty. The Last Hand. I had read it on a bus, in the rain, and cried a little. Quietly.", "sad",
  ["page_turn"], "book_page | head:CHAPTER_320 | text:THE LAST HAND")
L("Kai_inner", "In the book, Rook sells Lucien to the House. To buy his sister back. And then he walks into the river.", "dread",
  [], "carriage | rook:sad closeup flags3")

# ---------------------------------------------------------------------------
scene("s02b_story", "Day 51: three thousand gold", "manor_day", "investigation")
L("Kai", "Rook. Tell us everything. From the beginning. Slowly. My ribs can't take surprises.", "serious",
  [], "carriage | kai:serious closeup flags23")
L("Rook", "When Pip was sick, the doctor cost more than mercenary soup. So I borrowed. From the House of Lark.", "sad",
  [], "carriage | rook:sad closeup flags3")
L("Rook", "Three thousand gold. I paid what I could. I never told her. Big brothers don't tell. That's the rule.", "sad",
  [], "carriage | rook:sad closeup flags3")
L("Rook", "Then the Academy paid for the doctor. Pip got better. She started walking. Then she started reading my letters.", "quiet",
  [], "carriage | rook:calm closeup flags3")
L("Rook", "Including the ones from the House. A man in a purple coat told her the rest. Very politely.", "angry",
  [], "carriage | rook:angry closeup flags3")
L("Kai_inner", "Purple coat. Polite. Knew things he shouldn't. I'd met only one man in this world like that. And he wasn't in the carriage.", "dread",
  ["sub_drop"], "banquet | cassius:smirk flags0 | red_light")
L("Rook", "She went to Lark to win it back. She's very good at cards. I taught her. She sat at the Last Table.", "sad",
  ["cards"], "carriage | rook:sad closeup flags3")
L("Rook", "At the Last Table you bet your life. If you lose, you belong to the House. On day sixty, forever.", "dread",
  [], "carriage | rook:sad closeup flags3 | red_light")
L("Elsa", "Forever is a long time to deal cards.", "quiet", [], "carriage | elsa:serious closeup flags2")
L("Rook", "In Lark, forever means you never leave the building. Never see a street again. Never see me again.", "quiet",
  [], "carriage | rook:sad closeup flags3")
L("Lucien", "Then we have nine days. That's plenty. I once learned an entire opera in nine days. Against my will.", "determined",
  [], "carriage | lucien:serious closeup flags1")
L("System", "Hell rule two reminder. Chapters arrive twice as fast. Plan accordingly.", "cold", ["system_chime", "glitch"],
  "carriage | ui:event red")
L("Kai_inner", "Nine days. Maybe four and a half. In Hell, a calendar is more of a suggestion.", "deadpan",
  [], "carriage | kai:deadpan closeup flags23")

# ---------------------------------------------------------------------------
scene("s03_lark", "Night 52: the city that never sleeps", "lark", "light_ostinato")
L("Kai_inner", "We reached Lark at night. In Lark, it's always night. They took down the sun a hundred years ago. It was bad for business.", "awed",
  ["bell_win"], "lark | kai:awe flags23")
L("Kai_inner", "Every street was a table. Every table had a bell. Every time someone won, a bell rang. The bells never stopped.", "awed",
  ["bell_win", "dice"], "lark | gold_light")
L("Kai_inner", "A baker was betting bread. Children were betting marbles. A dog was betting... I don't know. The dog seemed confident.", "smirk",
  ["dice"], "lark | rook:smirk flags3")
L("Rook", "Rule of Lark. Never play on the first night. The city is testing you. Smile. Keep your hands in your pockets.", "serious",
  [], "lark | rook:serious closeup flags3")
L("Kai_inner", "Lucien had already sat down at a table. Across from a girl of about seven. With a very serious face.", "deadpan",
  ["chips"], "lark | lucien:smile flags1")
L("Kai_inner", "Ten minutes later, the crown prince of the kingdom had lost his gloves, his hat, and a gold button. To a child.", "smirk",
  ["comedic_sting"], "lark | lucien:shock closeup flags1")
L("Lucien", "She cheats. I'm almost sure she cheats. I just can't prove it, and she has very sad eyes.", "dry",
  [], "lark | lucien:serious closeup flags1")
L("Rook", "She doesn't cheat, prince. You do this thing with your eyebrows when you have a good card. Everybody saw it.", "smirk",
  [], "lark | rook:smirk closeup flags3")
L("Kai_inner", "So I sat down to win back his gloves. Luck ninety-nine. Just once. Just to be polite.", "smirk",
  ["dice"], "lark | kai:smirk closeup flags23")
L("Kai_inner", "Twelve minutes later I had won the gloves, the hat, the button, a goat, and the deed to a well.", "deadpan",
  ["bell_win", "bell_win"], "lark | kai:deadpan closeup flags23 | gold_light")
L("Elsa", "We are not taking the goat.", "serious", [], "lark | elsa:serious closeup flags2")
L("Kai", "Of course not, Miss Elsa.", "deadpan", [], "lark | kai:deadpan closeup flags23")
L("Kai_inner", "We took the goat. Lucien named it Sir Button. It ate a contract on the way to the inn.", "smirk",
  ["comedic_sting"], "tavern | lucien:smile flags1")
L("Rook", "First night in Lark and nobody bet their life. That's a family record. Thank you, everyone.", "smile",
  [], "tavern | rook:smile closeup flags3")
L("System", "Party event complete. Survive Lark's first night. Experience gained. Level up. Level twenty-eight.", "cold",
  ["system_chime"], "tavern | ui:level 28")

# ---------------------------------------------------------------------------
scene("s04_house", "Day 53: the House of Lark", "casino", "investigation")
L("Kai_inner", "Day fifty-three. The House of Lark. Seven floors. Every floor a casino. The top floor, the Last Table.", "tense",
  ["footsteps_slow", "chips"], "casino | kai:tense flags23")
L("Kai_inner", "And behind the glass of the dealers' gallery, in a red uniform, with her brother's grin, was Pip.", "sad",
  [], "casino | pip:smile flags1")
L("Pip", "Rook! You came! You look terrible. Did you sleep? You didn't sleep. I can see it on your hair.", "smile",
  [], "casino | pip:smile closeup flags1")
L("Rook", "You bet your life, Pip. Your life. At a card table. Who taught you that?", "angry",
  [], "casino | rook:angry closeup flags3")
L("Pip", "You did. You said, always bet what you can't lose. That's how you play seriously.", "smirk",
  [], "casino | pip:smirk closeup flags1")
L("Rook", "That was a joke! I was being a cool older brother! Nobody listens to the cool older brother!", "shout",
  ["comedic_sting"], "casino | rook:shock closeup flags3")
L("Kai_inner", "One flag over Pip. Thin. Red. Steady. Like a candle that has decided to stay lit forever.", "sad",
  [], "casino | pip:calm closeup flags1 | red_light")
L("System", "Pip. Flag one. Never leaves Lark.", "cold", ["system_chime"], "casino | ui:event red")
L("Pip", "Hi, Kai. You used to win at cards against my brother. Do you still do that? He hates it. I love it.", "smile",
  [], "casino | pip:smile closeup flags1")
L("Kai", "Every Tuesday. He pays me in apologies.", "smirk", [], "casino | kai:smirk closeup flags23")
L("System", "Bond with Pip deepened. The margins remember.", "cold", ["system_chime"], "casino | ui:event")
L("Kai_inner", "Then the music stopped. Three hundred people stopped breathing. And Madame Odile came down the stairs.", "dread",
  ["footsteps_slow", "sub_drop"], "casino | odile:calm flags0")
L("Odile", "The brother. The prince. The maid who frightens guard captains. And the butler who isn't in the book.", "smirk",
  [], "casino | odile:smirk closeup flags0")
L("Kai_inner", "She knew my title. Nobody in Lark should know my title. Somebody had sent a letter ahead of us.", "tense",
  [], "casino | kai:tense closeup flags23")
L("Odile", "A prince from Valdren paid for your table, butler. A whole year in advance. He said you'd come.", "cold",
  ["chips"], "casino | odile:calm closeup flags0")
L("Odile", "He also said you'd lose. He seemed very sure. He said he'd read it a hundred times.", "smirk",
  [], "casino | odile:smirk closeup flags0 | red_light")
L("Kai_inner", "Cassius. Of course. He couldn't come to Lark himself. So he sent the city a review of me in advance.", "dread",
  ["sub_drop"], "casino | kai:angry closeup flags23")
L("Lucien", "What does the girl's freedom cost, Madame? Name it. I'm very rich, and in a very bad mood.", "cold",
  [], "casino | lucien:angry closeup flags1")
L("Odile", "Gold doesn't buy lives in my House, Highness. A life buys a life. Or a crown does.", "cold",
  [], "casino | odile:calm closeup flags0")
L("Odile", "So. One of you sits at the Last Table on day sixty. Or somebody brings me a prince. I'm not fussy which.", "smirk",
  [], "casino | odile:smirk closeup flags0")
L("Lucien", "How much is a crown prince these days? Out of curiosity.", "dry", [], "casino | lucien:serious closeup flags1")
L("Odile", "Exactly one little sister, Highness. Goodnight. The House will be expecting you.", "cold",
  ["bell_win"], "casino | odile:smirk closeup flags0")

# ---------------------------------------------------------------------------
scene("s05_card", "Night 54: the card under the door", "manor_night", "dark_pad")
L("Kai_inner", "Night fifty-four. I couldn't sleep. In Hell, ribs don't heal, and inns in Lark don't have quiet hours.", "tired",
  ["bell_win"], "tavern | kai:weak flags23")
L("Kai_inner", "At two in the morning, somebody slid a card under Rook's door. I know, because I was watching his door.", "tense",
  ["paper_rustle"], "corridor_night | rook:serious flags3")
L("Kai_inner", "It's chapter three hundred and sixteen. The Offer. In the book, the House offers him a trade. In the book, he takes it.", "dread",
  ["page_turn"], "book_page | head:CHAPTER_316 | text:THE OFFER")
L("System", "Rook. Flag two. Betrays the prince. Status: active.", "cold", ["system_chime", "glitch"],
  "corridor_night | rook:sad closeup flags3 | ui:event red")
L("Kai_inner", "Ten minutes later, there was a knock on my door. Rook. With the card. And no deck of cards. Rook always has a deck.", "tense",
  ["door_creak"], "servant_room | rook:serious closeup flags3")
L("Rook", "Bring the prince to the vault on day sixty, and your sister walks free. That's what it says. In very nice handwriting.", "quiet",
  [], "letter | text:Bring the prince / to the vault / on day sixty. / Your sister walks free. / — The House")
L("Rook", "Brother. You have a book in your head. I know you do. You look at people like they're pages.", "serious",
  [], "servant_room | rook:serious closeup flags3")
L("Rook", "So tell me. In your book. Do I take this?", "quiet", [], "servant_room | rook:sad closeup flags3")
L("Kai_inner", "I had promised myself never to tell anyone their ending. Endings are heavy. You can't hand them to a friend.", "sad",
  [], "servant_room | kai:sad closeup flags23")
L("Kai_inner", "But Rook was looking at me like a man at the edge of a river. And I'm a very bad liar.", "sad",
  [], "servant_room | rook:sad closeup flags3")
L("Kai", "Yes. In the book, you take it.", "quiet", ["sub_drop"], "servant_room | kai:sad closeup flags23")
L("Kai_inner", "He was quiet for a long time. Longer than the bells. Longer than the city.", "quiet",
  ["bell_distant"], "servant_room | rook:sad closeup flags3")
L("Rook", "And today?", "quiet", [], "servant_room | rook:serious closeup flags3")
L("Kai", "Today isn't written yet.", "calm", [], "servant_room | kai:calm closeup flags23")
L("Kai_inner", "Rook tore the card in half. Then in quarters. Then he ate one quarter. I don't know why. He said it was symbolic.", "smirk",
  ["paper_rustle", "comedic_sting"], "servant_room | rook:smirk closeup flags3")
L("Rook", "I've lost enough people to the book. I'm not giving it the prince too. He still owes me forty silver.", "smirk",
  [], "servant_room | rook:smile closeup flags3")
L("Kai_inner", "The flag over his head shook. It didn't fall. But it leaned. Like a tree after a very long storm.", "awed",
  ["magic_hum"], "servant_room | rook:calm closeup flags3 | gold_light")
L("System", "Fate deviation. Chapter three hundred and sixteen refused. Bond with Rook deepened. Level up. Level twenty-nine.", "cold",
  ["system_chime"], "servant_room | ui:level 29")

# ---------------------------------------------------------------------------
scene("s06_study", "Days 55–57: the game that cannot be won", "casino", "light_ostinato")
L("Kai_inner", "Days fifty-five to fifty-seven. We studied the House the way Seren studies a chapter. Badly at first. Then obsessively.", "calm",
  ["chips"], "casino | kai:thoughtful flags23")
L("Kai_inner", "First discovery. My luck didn't work inside the House. Not even a little. The dice simply ignored me.", "deadpan",
  ["dice"], "casino | kai:deadpan closeup flags23")
L("System", "Luck: ninety-nine. Inside the House of Lark: not applicable. The House always wins.", "cold", ["system_chime", "glitch"],
  "casino | ui:event red")
L("Kai_inner", "Second discovery. Madame Odile never looks at the deck. Never. Not once in three days.", "tense",
  ["cards"], "casino | odile:calm closeup flags0")
L("Kai_inner", "Hal's lesson. In a crooked city, everything moves. Watch what doesn't. Her eyes didn't. Not toward the cards.", "thoughtful",
  [], "casino | kai:thoughtful closeup flags23")
L("Kai_inner", "She didn't need to look. She already knew. Just like Cassius at the banquet. She doesn't cheat. She reads.", "dread",
  ["sub_drop"], "casino | odile:smirk closeup flags0 | red_light")
L("Kai_inner", "Then a raven arrived. From the capital. From Seren, who had refused to come because, quote, Lark is unhygienic.", "smirk",
  ["raven", "paper_rustle"], "tavern | kai:smirk flags23")
L("Seren", "Chapter three twenty. The Last Hand. Every hand at the Last Table ends with one card. The Crown of Ash.", "serious",
  [], "letter | text:Every Last Hand / ends with the / Crown of Ash. / It beats every card / in the deck. — S.")
L("Seren", "It is the only card the author ever described. Every other card in that chapter is just, quote, a card.", "serious",
  [], "library | seren:serious closeup")
L("Kai_inner", "The House's deck was written. Fifty-two cards, but the author only wrote one. The one that always wins.", "dread",
  [], "card | text:CROWN OF ASH")
L("Kai_inner", "A game that cannot be won. The quest wasn't a joke. The System doesn't make jokes. Mostly.", "dread",
  [], "casino | kai:serious closeup flags23")
L("Kai_inner", "Meanwhile, Elsa had decided to learn cards. To assist. She shuffled the way she throws knives.", "smirk",
  ["cards", "impact_soft"], "tavern | elsa:serious flags2")
L("Kai_inner", "A card went into the wall. A second one went into the ceiling. A third went into the goat's hat.", "deadpan",
  ["impact_soft", "comedic_sting"], "tavern | elsa:smirk closeup flags2")
L("Elsa", "The cards are too light. I want heavier cards.", "serious", [], "tavern | elsa:serious closeup flags2")
L("Kai_inner", "And Rook taught Lucien to bluff. Which was like teaching a lighthouse to be subtle.", "smirk",
  [], "tavern | rook:smirk flags3")
L("Rook", "Prince. Again. You have a terrible card. Look at me like you have a great card.", "smirk",
  [], "tavern | rook:smirk closeup flags3")
L("Lucien", "I am looking at you like I have a great card.", "serious", [], "tavern | lucien:serious closeup flags1")
L("Rook", "You're looking at me like a puppy who saw a sausage. Your eyebrows are doing a parade.", "smirk",
  ["comedic_sting"], "tavern | rook:smile closeup flags3")
L("Lucien", "I was never allowed to lie. Twelve tutors, a mirror, and a rule. A prince's face is a promise.", "quiet",
  [], "tavern | lucien:sad closeup flags1")
L("Rook", "Then don't lie. Just don't tell everything. That's what brothers are for. Keeping half the secret each.", "warm",
  [], "tavern | rook:smile closeup flags3")
L("Kai_inner", "I watched them, the prince and the thief, arguing over a deck of cards at three in the morning.", "warm",
  ["cards"], "tavern | lucien:smile flags1")
L("Kai_inner", "In the book, they become brothers in chapter three hundred and eighteen. Here, it was happening early. And by accident.", "warm",
  [], "tavern | rook:smile flags3 | gold_light")

# ---------------------------------------------------------------------------
scene("s06b_pip", "Night 56: the dealers' gallery", "casino", "dark_pad")
L("Kai_inner", "Night fifty-six. Rook distracted the guards by losing very loudly. I slipped up to the dealers' gallery.", "tense",
  ["chips", "footsteps"], "casino | rook:smirk flags3")
L("Pip", "Kai! You can't be here. Players aren't allowed upstairs. Sit down. Quickly. Pretend you're a lamp.", "nervous",
  [], "casino | pip:shock closeup flags1")
L("Kai", "Pip. Are they treating you well?", "quiet", [], "casino | kai:serious closeup flags23")
L("Pip", "Three meals. A bed. A uniform with real buttons. It's nicer than the room above the bakery. That's the scary part.", "quiet",
  [], "casino | pip:sad closeup flags1")
L("Pip", "Nobody here is cruel. They just never leave. The oldest dealer has been here sixty years. She still says, next week.", "sad",
  [], "casino | pip:sad closeup flags1")
L("Kai", "Pip. Madame Odile. Does she ever look at the cards?", "serious", [], "casino | kai:serious closeup flags23")
L("Pip", "Never. Not once. The dealers have a joke. She doesn't look at the deck because the deck looks at her.", "tense",
  [], "casino | pip:serious closeup flags1")
L("Pip", "And Kai. She was a player once. A hundred years ago. She sat at the Last Table and lost. She was the first.", "quiet",
  [], "casino | odile:sad flags0")
L("Kai_inner", "The House always wins. And the first person the House ever won was the woman who runs it.", "dread",
  ["sub_drop"], "casino | odile:calm closeup flags0 | red_light")
L("Kai_inner", "She had no flags because she had no ending. Nobody can die in a sentence that never ends.", "dread",
  [], "casino | odile:calm closeup flags0")
L("Pip", "Kai. Tell my brother something for me. Tell him it wasn't his fault. He'll argue. Tell him twice.", "sad",
  [], "casino | pip:sad closeup flags1")
L("Kai", "I'll tell him three times. He's very stubborn. It runs in the family, apparently.", "warm",
  [], "casino | kai:smile closeup flags23")
L("Pip", "It does. That's why I'm not scared. He'll come. He always comes. He's just usually late, and holding a goat.", "smile",
  [], "casino | pip:smile closeup flags1")
L("Kai", "How did you know about the goat?", "shock", [], "casino | kai:shock closeup flags23")
L("Pip", "Everyone in Lark knows about the goat. The goat has fans.", "smirk", ["comedic_sting"], "casino | pip:smirk closeup flags1")
