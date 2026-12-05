# UNWRITTEN Ep. 7 — part 2 (days 15–20: the Grey Fever, the trial, nightmare). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_fever", "Day 15: the Grey Fever", "fire", "climax")
L("Kai_inner", "Day fifteen. Dawn. Two hundred people sick in the lower town. By noon, five hundred.", "tense",
  ["crowd_panic", "bell_distant"], "lower_town | crowd_silhouettes | smoke")
L("Kai_inner", "The fever made people grey. Grey skin. Grey lips. And then they stopped talking. Then they stopped moving.", "dread",
  ["heartbeat"], "lower_town | red_light | smoke")
L("Kai_inner", "Celia was already there. Of course she was. Kneeling in the mud, both hands glowing.", "tense",
  ["magic_hum", "magic_hum"], "lower_town | celia:determined | gold_light")
L("Celia", "Next. Bring me the next one. Hurry.", "urgent", [], "lower_town | celia:determined closeup")
L("Kai_inner", "Chapter three hundred and forty. It was happening. Right now. Two years early, on hard mode.", "dread",
  ["sub_drop"], "draft_page | text:CHAPTER 340")
L("Kai_inner", "In the book, she heals two thousand people in one night. And then she sleeps in the snow forever.", "dread",
  [], "kai:tense closeup")
L("Kai_inner", "I couldn't heal anyone. I'm a butler. Strength three. Magic zero.", "tense", [], "lower_town | ui:stats")
L("Kai_inner", "But a butler doesn't do the work alone. A butler runs the house.", "determined", [],
  "kai:determined closeup")
L("Kai", "Everyone! Listen! I need the whole party! Now!", "shout", ["footsteps_run"],
  "lower_town | kai:shout")
L("Kai_inner", "Seren knew the chapter by heart. Every street the fever would reach, in order.", "determined",
  [], "lower_town | seren:serious")
L("Seren", "Mill Street next. Then the bridge. Then the orphanage. In the book, the orphanage is the worst.", "urgent",
  [], "lower_town | seren:serious closeup")
L("Kai", "Aria. Close the bridge. Nobody sick crosses, nobody healthy comes in.", "serious", [],
  "lower_town | kai:serious")
L("Aria", "With one sword?", "serious", ["blade_draw"], "lower_town | aria:serious")
L("Kai", "With one sword and your feet. Swords lie. Feet tell people where to go.", "serious", [],
  "lower_town | kai:serious closeup")
L("Aria", "...Don't quote me to me in a crisis. It's annoying. And it works.", "smirk", ["footsteps_run"],
  "lower_town | aria:smirk")
L("Kai", "Lucien. Boil water. All of it. Every pot in the district.", "serious", [], "lower_town | kai:serious")
L("Lucien", "You want the crown prince of the empire to be a kettle.", "deadpan", [],
  "lower_town | lucien:deadpan closeup")
L("Kai", "The best kettle. A legendary kettle.", "smile", [], "lower_town | kai:smile")
L("Kai_inner", "Blue fire ran down the street. Under every pot at once. Five hundred pots boiling. It was beautiful.", "awed",
  ["whoosh_fire", "fire_crackle"], "lower_town | lucien:determined | blue_flame")
L("Kai", "Finn, Dorian. Carry water. Clean cloths. Bread. Everyone who can walk, gets water.", "serious",
  [], "lower_town | finn:determined")
L("Finn", "Water, bread, cloths. Got it. Is this a co-op quest? Please say yes.", "determined", ["footsteps_run"],
  "lower_town | finn:determined closeup")
L("Dorian", "I'll write a poem about this later. A long one. You'll all have to listen.", "serious", [],
  "lower_town | dorian:serious")
L("Kai_inner", "And Elsa. Elsa took one look at the chaos and became a general.", "awed", [], "lower_town | elsa:serious")
L("Elsa", "You, beds. You, blankets. You, stop crying and carry this. You can cry while carrying.", "shout",
  ["impact_soft"], "lower_town | elsa:shout closeup")
L("Kai_inner", "Then the one I didn't expect. Rook. Running down the hill. With his sister on his back.", "tense",
  ["footsteps_run"], "lower_town | rook:determined")
L("Rook", "She grew up here. Before the doctor. She knows every alley. Let her help.", "urgent", [],
  "lower_town | rook:serious closeup")
L("Kai_inner", "His sister was still pale. Still thin. But she pointed at every door the book never named.", "warm",
  [], "lower_town | crowd_silhouettes")
L("Kai_inner", "Corvin sent a cart from the Academy. Blankets. Medicine. And a note. Detention for anyone who dies.", "smirk",
  ["paper_rustle"], "draft_page | text:DETENTION FOR ANYONE WHO DIES")
L("System", "Raid quest. The Grey Fever. Party size: nine.", "cold", ["system_chime", "magic_flare"],
  "lower_town | ui:quest gold")

# ---------------------------------------------------------------------------
scene("s08_night", "Night 15: the Saintess is allowed to rest", "fire", "climax")
L("Kai_inner", "Midnight. We had saved hundreds of people with water and bread and blankets. Ordinary things.", "tense",
  ["fire_crackle", "wind"], "lower_town_night | smoke")
L("Kai_inner", "But some were too sick for ordinary things. And Celia kept healing them. One. Then one more.", "tense",
  ["magic_hum"], "lower_town_night | celia:weak | gold_light")
L("Kai_inner", "Her burn had spread past her wrist. Up her arm. Her hands were shaking. Her lips were grey.", "dread",
  ["heartbeat"], "lower_town_night | celia:pain closeup")
L("Kai_inner", "It began to snow. Exactly like chapter three hundred and forty.", "dread", ["wind", "sub_drop"],
  "lower_town_snow | celia:sad")
L("Kai", "Celia. Stop. You've done enough.", "urgent", [], "lower_town_snow | kai:urgent closeup")
L("Celia", "There's an orphanage. Twelve children. The book says I heal them last.", "weak", [],
  "lower_town_snow | celia:weak closeup")
L("Kai", "The book says you die after that!", "shout", [], "lower_town_snow | kai:shout")
L("Celia", "Then I die! That's what Saintesses are for! That's all I'm for!", "shout", ["impact"],
  "lower_town_snow | celia:angry closeup")
L("Kai_inner", "Everyone stopped. Even Elsa. Even the snow seemed to stop.", "quiet", [], "lower_town_snow | wide")
L("Kai_inner", "Eleven years of one more miracle. Nobody ever told her she was allowed to be tired.", "quiet",
  [], "kai:closeup")
L("Kai_inner", "A margin note can only write something true. So I thought about it. Really thought. What is true?", "thoughtful",
  [], "kai:closeup")
L("Kai", "Margin note. The Saintess is allowed to rest.", "quiet", ["quill", "magic_hum"],
  "quill_write | text:The Saintess is allowed to rest.")
L("Kai_inner", "The note flickered. It didn't glow. Not yet. It wasn't true yet. Not to her.", "tense",
  ["glitch"], "quill_write | text:The Saintess is allowed to rest.")
L("Kai", "It's true only if you believe it, Celia. I can't write it for you. You have to agree.", "calm",
  [], "lower_town_snow | kai:calm closeup")
L("Celia", "And the children?", "weak", [], "lower_town_snow | celia:sad closeup")
L("Kai", "Look.", "calm", [], "lower_town_snow | kai:calm")
L("Kai_inner", "At the orphanage door stood the baker Pell. The twins with the matches. The old man with the cats.", "warm",
  ["footsteps"], "lower_town_snow | crowd_silhouettes | gold_light")
L("Kai_inner", "Forty-two people she had healed on day twelve. With pots of boiled water. With blankets. With bread.", "warm",
  [], "lower_town_snow | crowd_silhouettes")
L("Kai", "They'll do it the ordinary way. The slow way. You taught them. You don't have to be the only miracle.", "calm",
  [], "lower_town_snow | kai:calm closeup")
L("Kai_inner", "Celia looked at them for a long time. Then she sat down. In the snow. On purpose.", "quiet",
  [], "lower_town_snow | celia:calm")
L("Celia", "...Fine. I'll rest. Five minutes. Don't tell the Church.", "quiet", [], "lower_town_snow | celia:calm closeup")
L("Kai_inner", "The margin note glowed. Gold. The brightest gold I had ever seen.", "awed", ["magic_flare", "chime"],
  "quill_write | text:The Saintess is allowed to rest. | gold_light")
L("Kai_inner", "And chapter three hundred and forty broke. Right down the middle. Like a cracked plate.", "awed",
  ["glass", "impact_big"], "draft_page | text:CHAPTER 340 | cracks")
L("Kai_inner", "Elsa sat beside her. Wrapped her in a blanket. Then another one. She doesn't usually do anything twice.", "warm",
  [], "lower_town_snow | elsa:calm")
L("Elsa", "I stood outside a door once. A princess was behind it. She was too good and too tired, just like you.", "quiet",
  [], "lower_town_snow | elsa:sad closeup")
L("Elsa", "I was told to wait outside. I waited. When I opened the door, she was asleep. She never woke up.", "quiet",
  [], "lower_town_snow | elsa:sad")
L("Elsa", "I'm not waiting outside this time. Not for you. Not for anyone.", "determined", [],
  "lower_town_snow | elsa:determined closeup")
L("System", "Bond with Elsa deepened. Hidden backstory: thirty-five percent revealed.", "cold", ["system_chime"],
  "lower_town_snow | ui:quest gold")
L("Kai_inner", "A princess. Elsa had been a royal guard. In the book, she was just a housekeeper. One paragraph.", "awed",
  [], "kai:shock closeup")
L("Kai_inner", "By dawn, the fever broke. Two thousand people. Nobody died. And the Saintess was asleep.", "warm",
  ["birds", "chime"], "lower_town_snow | celia:sleep | gold_light")
L("Kai_inner", "Asleep. Breathing. Snoring, actually. A small, ugly snore.", "warm", ["comedic_sting"],
  "lower_town_snow | celia:sleep closeup")
L("System", "Raid quest complete. The Grey Fever. Casualties: zero.", "cold", ["system_chime", "magic_flare"],
  "lower_town_snow | ui:quest gold")
L("System", "Level up. Level up.", "cold", ["system_chime", "impact_big"], "lower_town_snow | levelup | ui:level 12 to 14 gold")
L("Kai_inner", "Two levels. In one night. Hard mode pays well, if you survive it.", "smirk", [], "kai:smirk closeup")

# ---------------------------------------------------------------------------
scene("s09_before", "Days 16–19: before the trial", "manor_day", "investigation")
L("Kai_inner", "Celia slept for two days. When she woke up, her burn had stopped growing. It had even shrunk. A little.", "warm",
  [], "infirmary | celia:calm")
L("Celia", "I healed myself. A tiny bit. For the first time in my life. I didn't know I could.", "awed",
  [], "infirmary | celia:shock closeup")
L("Kai", "Maybe you never let yourself be on the list.", "calm", [], "infirmary | kai:calm")
L("Kai_inner", "She looked at me like I'd said something terrible. Then she ate the piece of cake Elsa had left. All of it.", "smirk",
  [], "infirmary | celia:smirk")
L("Kai_inner", "Day sixteen, Finn found me in the kitchen. He was holding a piece of paper. His hands were shaking.", "calm",
  ["footsteps"], "kitchen | finn:shock")
L("Finn", "Kai. Last night, during the fever, the System talked to me. Me. It said a word next to my name.", "nervous",
  [], "kitchen | finn:shock closeup")
L("Kai", "What word?", "curious", [], "kitchen | kai:calm")
L("Finn", "Supporting character. Not extra. Not background. Supporting. I wrote it down so I wouldn't forget.", "awed",
  ["paper_rustle"], "draft_page | text:FINN — SUPPORTING CHARACTER")
L("Kai_inner", "In the original, Finn had no last name and one line. Watch out. Then he died. Chapter two hundred and four.", "quiet",
  [], "kai:closeup")
L("Finn", "Is that good? Is supporting good? It sounds good. It sounds like I'm holding something up.", "smile",
  [], "kitchen | finn:smile closeup")
L("Kai", "It's the best word, Finn. Main characters fall over without it.", "warm", [], "kitchen | kai:smile")
L("Kai_inner", "He cried a little. Then he dropped the paper in the soup. Then he cried about the soup. Finn is very consistent.", "smirk",
  ["comedic_sting"], "kitchen | finn:sad")
L("Kai_inner", "Dorian, meanwhile, finished his poem about the fever. Forty-one verses. He read it to Celia in the infirmary.", "deadpan",
  ["paper_rustle"], "infirmary | dorian:serious")
L("Dorian", "Verse thirty. And the kettle prince did boil, and the butler did command, and the Saintess did, at last, sit down.", "serious",
  [], "infirmary | dorian:serious closeup")
L("Celia", "...That's the worst poem I've ever heard.", "deadpan", [], "infirmary | celia:deadpan")
L("Dorian", "Thank you. My father said the same thing. You're both wrong.", "smirk", [], "infirmary | dorian:smirk")
L("Kai_inner", "Celia made him read it again. All forty-one verses. She laughed at verse twelve. Verse twelve wasn't a joke.", "smirk",
  [], "infirmary | celia:smile")
L("System", "Bond with Dorian deepened. Bond with Celia: twenty-two percent.", "cold", ["system_chime"],
  "infirmary | ui:quest gold")
L("Kai_inner", "Day seventeen. Brother Aldric came to the infirmary. With six knights. And my notebook.", "tense",
  ["footsteps_slow", "door_slam"], "infirmary | crowd_silhouettes | red_light")
L("Kai_inner", "He didn't talk to me. He talked to her. He read her the Church law about heresy. All of it. Twice.", "tense",
  ["paper_rustle"], "infirmary | celia:serious")
L("Kai_inner", "Any judge who protects a heretic shares his fate. Erased together. Same page. Same fire.", "dread",
  ["sub_drop"], "infirmary | red_letters")
L("Kai_inner", "So now, if Celia saved me, she'd burn with me. That was his plan.", "dread", [], "kai:tense closeup")
L("Kai", "Celia. Judge me a heresy. Really. I'll find a way out. You can't burn for me.", "serious",
  [], "infirmary | kai:serious closeup")
L("Celia", "Don't tell a Saintess what to do. I've had eleven years of that. Drink your tea.", "cold",
  [], "infirmary | celia:smirk closeup")
L("Kai_inner", "She sounded exactly like Elsa. That was terrifying.", "deadpan", ["comedic_sting"],
  "kai:deadpan closeup")
L("Kai_inner", "That night, Celia couldn't sleep. Neither could I. We ended up in the chapel. On the floor. Like always.", "calm",
  ["footsteps_slow", "door_creak"], "chapel | celia:calm")
L("Celia", "Tell me about your world. The one before the book. Was it better?", "quiet", [], "chapel | celia:calm closeup")
L("Kai", "It had better jam. Everything else was about the same.", "smile", [], "chapel | kai:smile")
L("Kai", "I worked in an office. Twelve hours a day. Every night my boss asked me to stay late. Every night I said yes.", "quiet",
  [], "chapel | kai:calm")
L("Celia", "Why?", "quiet", [], "chapel | celia:calm closeup")
L("Kai", "Because if I said no, I didn't know who I was. Saying yes was the only thing I was good at.", "quiet",
  [], "chapel | kai:sad closeup")
L("Kai_inner", "She looked at her hand. The burn. Eleven years of yes.", "quiet", [], "chapel | celia:sad")
L("Celia", "And now? What are you good at now?", "quiet", [], "chapel | celia:calm")
L("Kai", "Tea. Margin notes. Falling in sensible places. And saying no, a little. I'm practicing.", "smile",
  [], "chapel | kai:smile closeup")
L("Celia", "What did you want to be? Before the office?", "quiet", [], "chapel | celia:calm closeup")
L("Kai_inner", "Nobody had asked me that in a very long time. Not even me.", "quiet", [], "kai:closeup")
L("Kai", "A writer. I wanted to write books. Like this one. Then I got tired and read them instead.", "quiet",
  [], "chapel | kai:calm")
L("Celia", "Then you're not a heresy. You're just late.", "smile", [], "chapel | celia:smile closeup")
L("Kai_inner", "Margin notes only work on true things. I didn't write that one down. I didn't need to.", "warm",
  [], "kai:calm closeup")
L("System", "Bond with Celia: thirty percent.", "cold", ["system_chime"], "chapel | ui:quest gold")
L("Kai_inner", "Day eighteen. A raven landed on my window. Black. Huge. Rude. It bit me twice before I took the letter.", "deadpan",
  ["raven", "impact_soft"], "servant_room | raven")
L("Kai_inner", "From the North. Duke Varn's handwriting. Short. Sharp. Like the man.", "calm", ["paper_rustle"],
  "draft_page | text:FROM THE NORTH")
L("Kai_inner", "Heard about the trial. If they burn you, I burn the Church. Tell the prince he can't have all the fun.", "smirk",
  [], "draft_page | text:FROM THE NORTH")
L("Kai_inner", "Under it, in round, careful letters. Mira. Hi. Don't die. I made you a scarf. It's for nightmare.", "warm",
  [], "draft_page | text:FROM MIRA")
L("Kai_inner", "Everyone I'd saved wanted to burn something for me. I wasn't sure if that was friendship or a fire hazard.", "deadpan",
  ["comedic_sting"], "kai:deadpan closeup")
L("Kai_inner", "Rook found me that afternoon. He didn't say thank you. Rook never says thank you. He gave me a card.", "calm",
  [], "tavern | rook:calm")
L("Rook", "Ace of hearts. My sister says it's lucky. She says you'll need luck more than levels.", "calm",
  [], "tavern | rook:calm closeup")
L("Kai", "My luck is ninety-nine.", "smirk", [], "tavern | kai:smirk")
L("Rook", "Then it'll be a hundred. Don't argue. I've lost enough people to the book.", "serious", [],
  "tavern | rook:serious closeup")
L("System", "Bond with Rook deepened. Item received: Ace of Hearts.", "cold", ["system_chime"],
  "tavern | ui:quest gold")
L("Kai_inner", "That evening, Corvin called the party into his office. He had a stack of books taller than Finn.", "calm",
  ["door_creak", "paper_rustle"], "elsa_office | corvin:serious")
L("Corvin", "Church law. Three hundred years of trials. I read them all last night. I'm old. I don't sleep.", "dry",
  [], "elsa_office | corvin:serious closeup")
L("Corvin", "Eleven heretics. Eleven erasures. In every single one, nobody from the town stood up.", "serious",
  [], "elsa_office | corvin:serious")
L("Corvin", "Not because they agreed. Because nobody knew the heretics. Nobody remembered their names.", "serious",
  [], "elsa_office | corvin:sad closeup")
L("Kai_inner", "He looked at me over his glasses. He has very long glasses. I mean the look is long. The glasses are normal.", "deadpan",
  [], "elsa_office | corvin:smirk")
L("Corvin", "You fed the lower town. You closed their well. Let's see if they remember your name, butler.", "dry",
  [], "elsa_office | corvin:smirk closeup")
L("Kai", "And if they don't?", "nervous", [], "elsa_office | kai:shock")
L("Corvin", "Then detention. Forever. In the afterlife. I'll find you.", "dry", ["comedic_sting"],
  "elsa_office | corvin:serious")
L("Kai_inner", "Day eighteen, Lucien and I sat on the roof. No jam. He said he was saving it for after the trial.", "calm",
  ["wind"], "tower_top | lucien:serious")
L("Lucien", "If they try to erase you, I'll burn the cathedral. I mean it. I've checked the roof. It's mostly wood.", "serious",
  [], "tower_top | lucien:serious closeup")
L("Kai", "Lucien. You're going to be emperor. You can't burn a cathedral.", "calm", [], "tower_top | kai:calm")
L("Lucien", "Watch me. Emperors burn things all the time. It's in the job description.", "smirk", [],
  "tower_top | lucien:smirk")
L("Kai_inner", "He was joking. Mostly. There was blue fire on his fingertips the whole conversation.", "warm",
  [], "tower_top | lucien:calm | blue_flame")
L("Kai_inner", "Day nineteen. Seren found me in the library at night. Reading nothing. Just holding a book.", "quiet",
  [], "library | seren:calm")
L("Seren", "If you're erased, do you go home? Back to our world? Or do you just stop?", "quiet", [],
  "library | seren:sad closeup")
L("Kai", "I don't know, Hana.", "quiet", [], "library | kai:sad")
L("Kai_inner", "Her real name. From before. She hadn't heard it in a while. Neither had I.", "quiet", [],
  "kai:closeup")
L("Seren", "Then don't get erased. I'm not reading the rest of this story alone.", "determined", [],
  "library | seren:determined closeup")
L("Kai_inner", "And my phone buzzed. Two percent battery. Chapter three hundred ninety-nine. One new reply.", "tense",
  ["ui_tick"], "phone_comment | ch399 | author_reply | text:I'm reading.")
L("Kai_inner", "Two words from the Author. I'm reading. That's all. That was enough to sleep.", "warm", [],
  "kai:calm closeup")

# ---------------------------------------------------------------------------
scene("s10_trial", "Day 20: the Trial of the First Page", "fire", "climax")
L("Kai_inner", "Day twenty. The cathedral of the First Page. Three thousand people. I counted the exits. Out of habit.", "tense",
  ["bell_distant", "crowd_panic"], "cathedral | crowd_silhouettes | light_beam")
L("Kai_inner", "In the middle stood the First Page itself. A giant sheet of parchment. Older than the kingdom.", "awed",
  ["magic_hum"], "book_page | text:THE FIRST PAGE")
L("Kai_inner", "It says one sentence. Fate is written once. Everything after that, the Church argued about for three hundred years.", "deadpan",
  [], "book_page | text:FATE IS WRITTEN ONCE")
L("Kai_inner", "Brother Aldric read my notebook out loud. Every death. Every chapter number. The crowd went silent.", "tense",
  ["paper_rustle", "heartbeat"], "cathedral | crowd_silhouettes | red_light")
L("Kai_inner", "Varn. Chapter three hundred. Executed. Lucien. Chapter three ninety-nine. Alone. Celia. Chapter three forty. The snow.", "dread",
  ["sub_drop"], "draft_page | text:EVIDENCE")
L("Kai_inner", "He finished. He pointed at me. He said what the Church always says.", "tense", [],
  "cathedral | crowd_silhouettes")
L("Kai_inner", "He knew how everyone would die. He changed it. Only a heresy changes what is written.", "dread",
  ["impact"], "cathedral | red_letters")
L("Kai_inner", "Brother Aldric didn't like the crowd. He raised the notebook over his head. And it caught fire. White fire.", "dread",
  ["whoosh_fire", "sub_drop"], "cathedral | red_light | flame_burst")
L("Kai_inner", "The fire of the First Page. It doesn't burn paper. It burns sentences. Mine started to fade. My hands. My name tag.", "dread",
  ["glitch", "heartbeat_fast"], "name_tag | text:KAI | text_shift")
L("Kai_inner", "We had agreed. Nobody from the party would move. Everyone moved.", "tense", ["blade_draw", "blade_draw"],
  "cathedral | crowd_silhouettes | speed_lines")
L("Kai_inner", "Lucien's blue fire. Aria's sword. Rook's knives. Elsa's broom. Finn's... spoon. He'd brought a spoon.", "tense",
  ["whoosh_fire", "blade_ring"], "cathedral | lucien:angry | blue_flame")
L("Celia", "Sit down.", "cold", ["impact_big"], "cathedral | celia:angry closeup | impact_frame")
L("Kai_inner", "Everyone sat down. Lucien. The knights. Three thousand people. Brother Aldric, too. The fire went out.", "awed",
  ["sub_drop"], "cathedral | wide | gold_light")
L("Celia", "This is my court, Brother. Not yours. Nobody burns anything until I say so.", "cold", [],
  "cathedral | celia:serious closeup")
L("Kai_inner", "I looked at my hands. Back to normal. Mostly. One finger was still a little transparent. I decided not to mention it.", "deadpan",
  [], "kai:deadpan closeup")
L("Celia", "Witnesses. Speak, if you have something to say.", "serious", [], "cathedral | celia:serious closeup")
L("Kai_inner", "Nobody from the party moved. We agreed. Not one of them. It had to be fair.", "tense",
  [], "cathedral | kai:tense")
L("Kai_inner", "And then the baker Pell stood up. In the back. With flour still on his arms.", "warm",
  ["footsteps"], "cathedral | crowd_silhouettes | gold_light")
L("Kai_inner", "He said: the butler closed our well. My back stopped hurting. My kids stopped coughing.", "warm",
  [], "cathedral | crowd_silhouettes")
L("Kai_inner", "Then the twins. Then the old man with the cats. Then the whole orphanage. Twelve kids. Standing on benches.", "warm",
  ["footsteps", "footsteps"], "cathedral | crowd_silhouettes | gold_light")
L("Kai_inner", "Two thousand people from the lower town. All of them. Standing up. One by one.", "awed",
  ["riser_long"], "cathedral | wide | light_beam")
L("Kai_inner", "The book never named them. They just named themselves.", "awed", [], "kai:shock closeup")
L("Celia", "The court has heard enough. I will now give the verdict of the First Page.", "serious",
  ["bell_distant"], "cathedral | celia:serious | rim_light gold")
L("Kai_inner", "She raised her right hand. The burned one. The whole cathedral held its breath.", "tense",
  ["heartbeat", "heartbeat"], "cathedral | celia:closeup | rim_light gold")
L("Celia", "The First Page says fate is written once. It does not say by whom.", "calm", ["magic_hum"],
  "book_page | text:FATE IS WRITTEN ONCE")
L("Celia", "I was written to die in the snow. Instead, I slept in it. And I woke up. And I had cake.", "calm",
  [], "cathedral | celia:calm closeup")
L("Celia", "If that is heresy, then I am a heretic. And so are two thousand people in the lower town.", "determined",
  [], "cathedral | celia:determined")
L("Celia", "Verdict. The butler is not a miracle. He is not a heresy.", "serious", [], "cathedral | celia:serious closeup")
L("Celia", "He is a footnote. And footnotes are allowed.", "smile", ["magic_flare", "impact_big"],
  "cathedral | celia:smile | gold_light | impact_frame")
L("Kai_inner", "The crowd went wild. The orphans threw their hats. One hat hit Brother Aldric. I think it was on purpose.", "smirk",
  ["crowd_panic", "comedic_sting"], "cathedral | crowd_silhouettes | gold_light")
L("Kai_inner", "Aldric didn't shout. He just walked out. But at the door, he looked back at Celia. Not angry. Afraid.", "tense",
  ["footsteps_slow", "door_slam"], "cathedral | red_light")
L("Kai_inner", "I would remember that look later. I didn't know yet what he was afraid of.", "dread", ["sub_drop"],
  "kai:tense closeup")
L("System", "Main quest complete. The Trial of the First Page.", "cold", ["system_chime", "magic_flare"],
  "cathedral | ui:quest gold")
L("System", "Saintess Celia has joined your party.", "cold", ["system_chime"], "cathedral | ui:quest gold")
L("System", "Bond with Celia: forty percent. Hostility: none.", "cold", ["ui_tick"], "cathedral | ui:quest gold")
L("System", "Level up.", "cold", ["system_chime", "impact_big"], "cathedral | levelup | ui:level 14 to 15 gold")
L("Celia", "Don't look so happy. I joined to keep an eye on you. Closely. From inside the party.", "smirk",
  [], "cathedral | celia:smirk closeup")
L("Kai", "Of course, Saintess. Tea?", "smile", [], "cathedral | kai:smile")
L("Celia", "...Bring the jam. The sinful one.", "smile", [], "cathedral | celia:smile closeup")
L("Lucien", "See? Tradition.", "smile", [], "cathedral | lucien:smile")

# ---------------------------------------------------------------------------
scene("s11_nightmare", "Midnight, day 21: nightmare", "fire", "tension_pulse")
L("Kai_inner", "That night, the whole party ate the sinful jam on the Academy roof. Nine people. One jar. It wasn't enough.", "warm",
  ["wind", "cutlery"], "tower_night | lucien:smile")
L("Kai_inner", "Finn fell asleep first. Dorian read a poem. Nobody stopped him. That's how happy we were.", "warm",
  [], "tower_night | dorian:smile")
L("Kai_inner", "Then the clock tower struck midnight. Day twenty-one.", "tense", ["clock", "bell_distant"],
  "bell_tower | red_light")
L("System", "Difficulty increased.", "glitch", ["glitch", "sub_drop", "impact_big"],
  "difficulty | text:NIGHTMARE")
L("Kai_inner", "Nightmare. And this time, the System showed me what nightmare means.", "dread", ["riser_short"],
  "kai:shock closeup")
L("Kai_inner", "Above every head on the roof, a small red flag appeared. Floating. Like a bookmark.", "dread",
  ["ui_tick"], "tower_night | celia:calm | red_light")
L("System", "Nightmare rule. Death flags are now visible.", "cold", ["system_chime"],
  "tower_night | ui:flags 9 red")
L("Kai_inner", "Over Finn's head, one flag. Over Aria, two. Over Lucien, three. Over Elsa, four.", "dread",
  ["heartbeat"], "tower_night | elsa:tense")
L("Kai_inner", "And over Celia, who had just been saved, who had just laughed... seven.", "dread",
  ["sub_drop", "heartbeat_fast"], "tower_night | celia:shock | red_light")
L("Celia", "Kai. Why is everyone looking at me like that?", "confused", [], "tower_night | celia:shock closeup")
L("Kai_inner", "The others couldn't see the flags. Only I could. Only the Co-Author.", "dread", [],
  "kai:tense closeup")
L("Lucien", "You're lying. Your left eye does a thing when you lie. Elsa taught me to look for it.", "serious",
  [], "tower_night | lucien:serious closeup")
L("Kai", "Tomorrow, Lucien. I'll tell you tomorrow. Let everyone have tonight.", "quiet", [],
  "tower_night | kai:sad")
L("Kai_inner", "He looked at me for a long time. Then he nodded. And he gave me the last spoon of jam. That's how I knew he was scared.", "quiet",
  [], "tower_night | lucien:sad")
L("System", "World collapse in eighty days.", "cold", ["system_chime"], "tower_night | ui:collapse 80")
L("Kai_inner", "Eighty days. Level fifteen. Thirty-five to go. Nightmare mode. And seven flags over a girl who just learned to rest.", "tense",
  [], "kai:determined closeup")
L("Kai", "Nobody. It's nothing. Have more jam.", "smile", [], "tower_night | kai:smile")
L("Kai_inner", "I lied. For the first time in this world. And no margin note would ever fix that.", "quiet",
  ["sub_drop"], "kai:sad closeup")

# ---------------------------------------------------------------------------
scene("s12_end", "Next time", "manor_night", "resolve")
L("Kai", "Nightmare mode. Death flags over everyone I love. And a prince from the next kingdom who wants Lucien's throne.", "smirk",
  [], "system_world | kai:smirk closeup")
L("Kai", "Eighty days. Thirty-five levels. One Saintess in the party. Totally normal week.", "deadpan",
  [], "system_world | kai:deadpan closeup")
L("Kai", "If you want to see a level-fifteen butler take down death flags... you know what to do.", "smirk", [],
  "system_world | kai:smile")
