# UNWRITTEN Ep. 13 — part 2 (days 76–80: the deep Archive, Vesper, the price, the ledger, the hand). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_down", "Day 76: going down", "archive", "dark_pad")
L("Kai_inner", "Day seventy-six. Corvin took us down. Me, Seren, and, because nobody could stop him, Lucien.", "tense",
  ["footsteps_slow"], "archive | corvin:serious")
L("Lucien", "I'm the crown prince. If there's a rude witch at the bottom of a library, I should be the one she's rude to.", "dry",
  [], "archive | lucien:smirk closeup flags0")
L("Kai_inner", "We went down the stairs past the Tower of Drafts. Past the restricted shelves. Past the part of the map that just says no.", "dread",
  ["wind", "paper_rustle"], "restricted | kai:serious flags23")
L("Kai_inner", "The candles down there didn't flicker. They were too scared.", "dread", ["sub_drop"], "restricted | seren:nervous closeup")
L("Seren", "Corvin. In the book, the Archive has nine floors. We've passed nine floors.", "nervous", [], "restricted | seren:nervous closeup")
L("Corvin", "The book has nine floors because the author only knew about nine. The Archive was here first. It doesn't care what she knew.", "serious",
  [], "restricted | corvin:serious closeup")
L("Kai", "Corvin. Who exactly are we visiting?", "nervous", [], "restricted | kai:nervous closeup flags23")
L("Corvin", "Vesper Ashgrave. The Witch of the Archive. Keeper of the Ledger of Pens. We were at the Academy together.", "quiet",
  [], "restricted | corvin:thoughtful closeup")
L("Corvin", "Forty-six years ago. She was top of every class. I was second in every class. I have not forgiven her.", "dry",
  [], "restricted | corvin:deadpan closeup")
L("Lucien", "Headmaster. Were you two, ah. Was there a romance?", "smirk", [], "restricted | lucien:smirk closeup flags0")
L("Corvin", "There was a duel. Over a library book. I'd rather not talk about who won. It was her.", "deadpan",
  ["comedic_sting"], "restricted | corvin:deadpan closeup")
L("Kai_inner", "At the bottom there was a door. No handle. No lock. Just words carved into it, very neatly, by someone who hated visitors.", "tense",
  ["door_creak"], "witch_archive | kai:serious flags23")
L("Kai_inner", "Only the one who owes may enter.", "dread", ["magic_hum"], "letter | text:ONLY THE ONE / WHO OWES / MAY ENTER")
L("Kai_inner", "Corvin pushed it. Nothing. Lucien pushed it. Nothing. Seren pushed it, harder, out of principle. Nothing.", "deadpan",
  ["impact_soft", "impact_soft", "impact_soft"], "witch_archive | lucien:deadpan flags0")
L("Kai_inner", "I touched it with one finger. It opened like it had been waiting a year. Which, it turns out, it had.", "dread",
  ["door_creak", "sub_drop"], "witch_archive | kai:shock closeup flags23 | gold_light")

# ---------------------------------------------------------------------------
scene("s08_vesper", "Day 76: the Witch of the Archive", "archive", "investigation")
L("Kai_inner", "The room was round and had no ceiling. Just shelves, going up into the dark forever, full of pens.", "awed",
  ["magic_hum", "paper_rustle"], "witch_archive | kai:awe closeup flags23")
L("Kai_inner", "Quills. Pencils. Fountain pens. A typewriter. A chalk stick from a children's school. Every one in a little glass box, labelled.", "awed",
  [], "witch_archive | seren:awe closeup")
L("Kai_inner", "And in the middle, at a desk the size of a carriage, a woman with silver hair, writing in a book the size of a door.", "tense",
  ["quill"], "witch_archive | vesper:calm")
L("Vesper", "Corvin. You got old.", "dry", [], "witch_archive | vesper:deadpan closeup")
L("Corvin", "Vesper. You didn't. It's very irritating.", "dry", [], "witch_archive | corvin:deadpan closeup")
L("Vesper", "Archive time. One year down here is a week up there. I'm told it's good for the skin. Who are the children?", "calm",
  [], "witch_archive | vesper:smirk closeup")
L("Lucien", "Lucien Valcrest. Crown prince of the realm. Pleased to—", "calm", [], "witch_archive | lucien:smile closeup flags0")
L("Vesper", "Male lead. Written in eleven days. Revised twice. Shallow in the first draft, much better since. Next.", "deadpan",
  [], "witch_archive | vesper:deadpan closeup")
L("Lucien", "I. Thank you? I think?", "deadpan", ["comedic_sting"], "witch_archive | lucien:shock closeup flags0")
L("Vesper", "Seren Halloway. Except you're not. You're a reader who fell in. Train, chapter three hundred, asleep. Sloppy.", "dry",
  [], "witch_archive | vesper:serious closeup")
L("Seren", "How do you know that?", "shock", [], "witch_archive | seren:shock closeup")
L("Vesper", "Because nobody wrote you in, dear. You fell through the gutter between two pages. The Ledger notices a draught.", "calm",
  [], "witch_archive | vesper:calm closeup")
L("Kai_inner", "Then she looked at me. And put her pen down. And stood up. She was much taller standing up.", "dread",
  ["heartbeat"], "witch_archive | vesper:serious closeup")
L("Vesper", "And you. No name in the Ledger. No chapter. No draft. You don't exist, butler.", "cold",
  ["sub_drop"], "witch_archive_red | vesper:serious closeup | red_light")
L("Vesper", "Then what's that in your pocket?", "cold", [], "witch_archive_red | vesper:angry closeup | red_light")
L("Kai_inner", "My quill. The Margin Writer's quill. It had been in my hand since the class card. I'd never once asked where it came from.", "dread",
  [], "quill_write | text:...")
L("Kai_inner", "Up on the shelves, a glass box in the very centre of the room was empty. The label said one word.", "dread",
  ["glass"], "letter | text:MINE")
L("Vesper", "That's not the Author's quill, boy. The Author borrowed it. Forty years ago. She wrote a whole world with it and gave it back.", "cold",
  [], "witch_archive_red | vesper:serious closeup | red_light")
L("Vesper", "Then, one year ago, it left my desk again. Without asking. And it went straight into your hand.", "angry",
  [], "witch_archive_red | vesper:angry closeup | red_light")
L("Kai", "So. Not a gift, then.", "deadpan", [], "witch_archive | kai:deadpan closeup flags23")
L("Vesper", "Not a gift. A loan. Unpaid. With a year of interest. Do you know what interest looks like in an Archive, butler?", "cold",
  [], "witch_archive_red | vesper:smirk closeup | red_light")
L("Kai", "Paperwork?", "nervous", [], "witch_archive | kai:nervous closeup flags23")
L("Vesper", "Pages. Yours. I take them out of your story and put them in mine.", "cold", ["sub_drop"],
  "witch_archive_red | vesper:serious closeup | red_light")
L("Corvin", "Vesper. Be polite. He's mine. I've been teaching him for six days. Do you know how hard it is to teach a butler to duck?", "serious",
  [], "witch_archive | corvin:serious closeup")
L("Vesper", "Corvin. You were second in every class.", "dry", [], "witch_archive | vesper:smirk closeup")
L("Corvin", "Forty-six years and she still opens with that.", "deadpan", ["comedic_sting"], "witch_archive | corvin:deadpan closeup")

# ---------------------------------------------------------------------------
scene("s09_price", "Days 77–78: the price", "archive", "dark_pad")
L("Kai_inner", "In the end, Seren did the talking. Seren always does the talking. She does it like a lawyer who's read the whole case.", "calm",
  [], "witch_archive | seren:determined closeup")
L("Seren", "Madam Ashgrave. Someone wrote send him on an outline card. Not the Author. Different hand. Same ink as your quill.", "serious",
  [], "witch_archive | seren:serious closeup")
L("Seren", "If the Ledger records every pen, it records who held this one. We want a name. Name your price.", "serious",
  [], "witch_archive | seren:serious closeup")
L("Kai_inner", "Vesper looked at the outline card for a long time. Longer than I liked. Then she looked at me.", "tense",
  ["paper_rustle"], "card | text:THE READER / (send him.)")
L("Vesper", "One sentence. About yourself. In my Ledger. With my pen. And it must be true.", "serious",
  [], "witch_archive | vesper:serious closeup")
L("Vesper", "If it's a lie, the Ledger keeps you. You'll be a label on a shelf, butler. I'll dust you on Sundays.", "cold",
  [], "witch_archive_red | vesper:smirk closeup | red_light")
L("Lucien", "Kai. You don't have to. We'll find another way. We always find another way.", "serious",
  [], "witch_archive | lucien:serious closeup flags0")
L("Kai_inner", "Lucien said we. A month ago he didn't know my name. I decided that was worth a sentence.", "warm",
  [], "witch_archive | lucien:warm closeup flags0 | gold_light")
L("Kai_inner", "I thought about it for a day and a night. Seren said a true sentence is the hardest thing to write. She was right.", "quiet",
  ["clock"], "witch_archive | kai:thoughtful closeup flags23")
L("Kai_inner", "Day seventy-eight. I picked up Vesper's pen. It was heavier in her room. Like it knew it was home.", "tense",
  ["quill"], "witch_archive | kai:serious closeup flags23")
L("Kai_inner", "Who. Does. What. I wrote it slowly. My esses leaning right, like they wanted to run.", "quiet",
  ["quill"], "quill_write | text:I am afraid I was sent here to die.")
L("Kai_inner", "Nobody said anything. Corvin took his hat off. Lucien looked at the floor. Seren held my sleeve and didn't let go.", "sad",
  [], "witch_archive | seren:sad closeup")
L("Vesper", "True. Painfully true. That's the first honest thing anybody's written in here in forty years.", "quiet",
  [], "witch_archive | vesper:sad closeup")
L("Vesper", "Fear's a good start, butler. People who know they might die write carefully. Very well. I'll open the Ledger.", "warm",
  ["magic_flare"], "witch_archive | vesper:warm closeup | gold_light")
L("System", "Truth registered. Bonus experience. Level forty-one.", "cold", ["system_chime"], "witch_archive | ui:level 41")
L("Kai_inner", "I didn't know truth paid experience. If I'd known, I'd have started lying a lot less, a lot earlier.", "deadpan",
  [], "witch_archive | kai:deadpan closeup flags23")

# ---------------------------------------------------------------------------
scene("s09b_old", "Night 78: two old students", "archive", "resolve")
L("Kai_inner", "That night, I couldn't sleep. I went looking for water and found Corvin and Vesper instead. Sitting on the Ledger. Sharing tea.", "quiet",
  ["footsteps_slow"], "witch_archive | corvin:calm")
L("Vesper", "You were always soft on strays, Corvin. The cat. The Saintess. Now a butler who doesn't exist.", "dry",
  [], "witch_archive | vesper:smirk closeup")
L("Corvin", "And you were always hard on everyone, Vesper. Including yourself. You still write every sentence twice, don't you?", "quiet",
  [], "witch_archive | corvin:thoughtful closeup")
L("Vesper", "Once to write it. Once to check it's true. It's a good habit. It's why I'm down here alone.", "sad",
  [], "witch_archive | vesper:sad closeup")
L("Corvin", "You could come up. The Academy needs a librarian who frightens people.", "warm",
  [], "witch_archive | corvin:warm closeup | gold_light")
L("Vesper", "And leave the Ledger to who? You? You can't even spell Ashgrave.", "smirk",
  [], "witch_archive | vesper:smirk closeup")
L("Kai_inner", "Then she laughed. Quietly. Like she'd forgotten how and was checking it still worked. I went back to bed without the water.", "warm",
  [], "witch_archive | vesper:smile closeup | gold_light")

# ---------------------------------------------------------------------------
scene("s10_ledger", "Night 79: the Ledger of Pens", "archive", "tension_pulse")
L("Kai_inner", "Searching the Ledger took a day and a night. Vesper turned the pages with a knife. Each page screamed a little.", "dread",
  ["page_turn", "glitch"], "witch_archive | vesper:serious closeup")
L("Kai_inner", "Every pen that ever touched this world. Every sentence. In order. Ten thousand candles burning down to read it.", "awed",
  ["magic_hum"], "book_page | head:LEDGER_OF_PENS | text:EVERY SENTENCE")
L("Seren", "Look. Chapter one, the Author's hand. Chapter forty, an editor's. Chapter three hundred, a draught. That's me falling in.", "serious",
  [], "witch_archive | seren:serious closeup")
L("Kai_inner", "And then Vesper stopped turning pages. She went very still. She looked at the page. Then at me. Then at the page.", "dread",
  ["heartbeat", "sub_drop"], "witch_archive | vesper:shock closeup")
L("Kai_inner", "And that's when she pulled the quill out of the air, the size of a sword, and put it under my chin.", "dread",
  ["blade_draw", "impact_big"], "witch_archive_red | vesper:angry closeup | red_light | impact_frame")
L("Vesper", "Who are you? Tell me now, or I'll file you.", "shout", [], "witch_archive_red | vesper:shout closeup | red_light")
L("Kai", "Kai. The butler. I swear. I'm nobody. You said it yourself.", "panic", [], "witch_archive_red | kai:panic closeup flags23")
L("Corvin", "Vesper. Put it down. Whatever the Ledger says, the boy wrote a true sentence in your book. That counts for something.", "serious",
  [], "witch_archive | corvin:serious closeup")
L("Vesper", "It counts for everything, Corvin. That's the problem. Look at the handwriting.", "dread",
  [], "witch_archive_red | vesper:serious closeup | red_light")
L("Kai_inner", "She turned the Ledger round. Two lines, side by side. One was my sentence. The other was the outline card. Send him.", "dread",
  ["page_turn"], "letter | text:I am afraid I was / sent here to die. / / (send him.)")
L("Kai_inner", "The esses. Both of them. Leaning hard to the right. Like they were trying to run off the page.", "dread",
  ["sub_drop", "heartbeat"], "witch_archive_red | seren:shock closeup | red_light")
L("Seren", "No. Kai. That's your hand. That's your handwriting. You wrote send him.", "shock",
  ["impact_big"], "witch_archive_red | seren:shock closeup | red_light | impact_frame")
L("Kai", "I've never seen that card before day sixty-nine. I didn't write it. I couldn't have.", "panic",
  [], "witch_archive_red | kai:panic closeup flags23")
L("Vesper", "Not yet, you couldn't. Look at the date, boy.", "cold", [], "witch_archive_red | vesper:serious closeup | red_light")

# ---------------------------------------------------------------------------
scene("s11_hand", "Day 80: the date", "archive", "dark_pad")
L("Kai_inner", "Every line in the Ledger has a date. Every sentence ever written in this world. Except one.", "dread",
  [], "book_page | head:LEDGER_OF_PENS | text:SEND HIM · DATE: —")
L("Vesper", "Blank. The Ledger records what's been written. That line hasn't been written yet. But it's already in the book.", "quiet",
  [], "witch_archive | vesper:serious closeup")
L("Vesper", "Do you understand, butler? You send yourself. Some day you haven't lived yet, you pick up my pen, and you send yourself here.", "dread",
  ["sub_drop"], "witch_archive_red | vesper:serious closeup | red_light")
L("Kai_inner", "To die. I'd just written that I was afraid I was sent here to die. And the person who sent me was me.", "dread",
  ["heartbeat"], "witch_archive | kai:sad closeup flags23")
L("Lucien", "Then it's simple. You don't write it. You just never write it. Problem solved.", "determined",
  [], "witch_archive | lucien:determined closeup flags0")
L("Seren", "It's not simple, Lucien. If he never writes it, he never comes. If he never comes, you drowned. Rook drowned. Everybody burned.", "serious",
  [], "witch_archive | seren:serious closeup")
L("Seren", "That line's a no, Kai. A hole. If you don't write it, the story falls into it. With all of us.", "dread",
  [], "witch_archive_red | seren:sad closeup | red_light")
L("Kai_inner", "Who. Does. What. Me. Sends. Me. The worst sentence in the world. And it was holding everything up.", "quiet",
  [], "letter | text:WHO / DOES / WHAT")
L("Corvin", "Vesper. In forty-six years, have you ever seen a line without a date?", "quiet", [], "witch_archive | corvin:serious closeup")
L("Vesper", "Once. In the Author's first draft. The last line of the last page. It was never written either.", "quiet",
  [], "witch_archive | vesper:sad closeup")
L("Vesper", "Then she stopped writing. And the world started collapsing. Twenty days left, isn't it? I keep a calendar too.", "dread",
  [], "witch_archive_red | vesper:serious closeup | red_light")
L("Kai_inner", "Vesper gave me back the quill. She didn't want to. She held on for a second too long.", "quiet",
  [], "quill_write | text:...")
L("Vesper", "Keep it. It chose you, apparently, which is extremely rude of it. But listen to me, butler.", "serious",
  [], "witch_archive | vesper:serious closeup")
L("Vesper", "When the day comes to write that line, don't write it here. Come down. Write it in my Ledger. With witnesses.", "serious",
  [], "witch_archive | vesper:warm closeup | gold_light")
L("Kai", "Why?", "quiet", [], "witch_archive | kai:serious closeup flags23")
L("Vesper", "Because I'd like to know what you put after it. Nobody ever writes after send him. It isn't a full sentence.", "smirk",
  [], "witch_archive | vesper:smirk closeup")
L("Kai_inner", "Who. Does. What. Send him. Who sends? Does what to him? Where? It was missing half of itself.", "thoughtful",
  [], "card | text:THE READER / (send him.)")
L("Kai_inner", "For the first time in eighty days, I didn't feel like a character. I felt like someone who was halfway through a sentence.", "determined",
  [], "witch_archive | kai:determined closeup flags23 | gold_light")

# ---------------------------------------------------------------------------
scene("s12_count", "Night 80: the count", "manor_night", "resolve")
L("Kai_inner", "We climbed back up at sunset. Up there, a week of Archive had been one afternoon. Rook had taught the goat to sit.", "warm",
  ["birds", "footsteps"], "manor_gate_day | rook:smile flags0 | gold_light")
L("Pip", "He sits for apples. He sits for silver too. He doesn't give it back.", "smirk", ["comedic_sting"], "manor_gate_day | pip:smirk")
L("Kai_inner", "That night I counted. Ten days. Two teachers. A witch. Elsa slept. Hal stopped needing a hero. Rook can swim, badly.", "quiet",
  [], "kitchen | kai:calm closeup flags23")
L("Kai_inner", "And the small sentences kept working while I wasn't looking. Rook's lessons. Pip's silver. Hal's sixty sore guards.", "warm",
  ["quill", "system_chime"], "kitchen | elsa:smile flags1 | gold_light")
L("System", "Small sentences resolved. Death flags removed: four. Total: nineteen.", "cold", ["system_chime"], "kitchen | ui:flags 19")
L("System", "Level forty-two.", "cold", ["system_chime"], "kitchen | ui:level 42")
L("Kai_inner", "Nineteen flags. Twenty-one days. And one sentence I had to write someday, which I hadn't finished, and didn't understand.", "quiet",
  [], "kitchen | kai:thoughtful closeup flags19")
L("Seren", "Kai. Tomorrow's day eighty-one. You know what happens on eighty-one.", "serious", [], "kitchen | seren:serious closeup")
L("Kai", "Difficulty change.", "quiet", [], "kitchen | kai:serious closeup flags19")
L("Seren", "In the book, after eighty-one, the chapters stop waiting. Things that took a month take a day. The Hollow King moves.", "dread",
  [], "kitchen | seren:serious closeup | red_light")
L("Kai_inner", "Corvin was asleep in the armchair by the fire. Vesper's letter was on his chest. He'd been reading it for an hour. Upside down.", "warm",
  [], "kitchen | corvin:sleep | gold_light")
L("Kai_inner", "At midnight, the system did something it had never done. It asked me a question.", "dread",
  ["glitch", "sub_drop"], "system_world | kai:serious closeup flags19")
L("System", "Difficulty: Maximum. Accept?", "cold", ["system_chime", "glitch"], "difficulty | text:MAXIMUM")
L("Kai", "Do I get a choice?", "dry", [], "system_world | kai:deadpan closeup flags19")
L("System", "No. Experience gain at Maximum: zero.", "cold", ["glitch", "impact_big"], "system_world | ui:collapse 20")
L("Kai_inner", "Zero. Seren says that's good news. In the book, the hero stops growing right before he wins. Or right before he dies.", "quiet",
  [], "rooftop_night | kai:serious closeup flags19")
L("Kai_inner", "Lucien came up to the roof at one. He had two cups. One coffee, one tea. He didn't know which I liked. He'd never asked a butler before.", "warm",
  ["footsteps"], "rooftop_night | lucien:smile closeup flags0")
L("Lucien", "Seren told me. About the card. About the date. About you sending yourself.", "quiet",
  [], "rooftop_night | lucien:serious closeup flags0")
L("Lucien", "For what it's worth, whoever you'll be, when you write it. Thank him for me. He's got good taste in princes.", "warm",
  [], "rooftop_night | lucien:warm closeup flags0 | gold_light")
L("Kai", "He's got terrible taste in princes. He picked the one who sleeps with the lamp on.", "smirk",
  [], "rooftop_night | kai:smirk closeup flags19")
L("Lucien", "The lamp is decorative. Shut up. Drink your coffee. Or your tea. I still don't know which.", "dry",
  [], "rooftop_night | lucien:deadpan closeup flags0")
L("Kai_inner", "Before I went to sleep, I wrote one last sentence. Small. True. The smallest one I could think of.", "quiet",
  ["quill"], "quill_write | text:Everyone wakes up tomorrow.")
L("Kai_inner", "Who, everyone. Does, wakes up. What, tomorrow. The story read it, and for once, it didn't argue.", "warm",
  ["magic_hum"], "rooftop_night | kai:warm closeup flags19 | gold_light")
L("Kai_inner", "Either way, I know how to write now. Small. True. Who does what. Let's see what the story does with that.", "determined",
  [], "rooftop_night | kai:determined closeup flags19 | gold_light")

# ---------------------------------------------------------------------------
scene("s13_end", "Next time", "manor_night", "resolve")
L("Kai", "Next time. Maximum. The book stops waiting for me. Fifteen days. One raid. Everyone I love in one room with the Hollow King.", "smirk",
  [], "library | kai:smirk closeup")
L("Kai", "Experience gained: zero. Seren says that's a good sign. Seren also says she's usually right. We'll see.", "deadpan",
  [], "system_world | kai:deadpan closeup")
