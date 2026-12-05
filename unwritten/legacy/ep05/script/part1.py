# UNWRITTEN Ep. 5 — part 1 (scenes 1–6). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: infinite classes", "archive", "tension_pulse")
L("System", "Class selection unlocked. Available classes: infinite.", "cold",
  ["system_chime", "impact_big"], "class_select | scroll")
L("Kai_inner", "Every manhwa hero gets to choose a class. Swordsman. Mage. Something with a cool cape.", "smirk",
  [], "class_select | scroll")
L("Kai_inner", "I got a list that never ends. And I only get one choice. Forever.", "tense",
  ["heartbeat"], "class_select | scroll fast")
L("Kai", "Okay. Nobody panic. Especially not me.", "panic", ["silence", "impact"],
  "system_world | kai:shock closeup | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "To understand how I got here, you need to know one thing about my new System.", "dry",
  ["whoosh", "page_turn"], "page_turn | title:SEASON 2")

# ---------------------------------------------------------------------------
scene("s02_level1", "Level one", "garden_day", "light_ostinato")
L("Kai_inner", "Three days after the bell tower, I woke up with a status screen. Level one.", "calm",
  ["birds", "ui_tick"], "servant_room | kai:calm | ui:stats cyan")
L("Kai_inner", "Level one. After four episodes of near death. That felt personal.", "deadpan",
  [], "servant_room | kai:deadpan")
L("System", "Main quest: The Unfinished Ending. Step one: reach level five to unlock class selection.", "cold",
  ["system_chime"], "servant_room | ui:quest gold")
L("Kai_inner", "Every reader knows how leveling works. You hit monsters. Monsters give experience.", "smirk",
  [], "servant_room | kai:smirk")
L("Kai_inner", "So I went into the woods behind the Academy and found the weakest monster in the book. A blue slime.", "smirk",
  ["footsteps", "birds"], "forest | slime")
L("Kai_inner", "It took me forty minutes and one broom. I won. Barely. The slime had no regrets.", "deadpan",
  ["impact_soft", "comedic_sting"], "forest | kai:pain")
L("System", "Slime defeated. Experience gained: zero.", "cold", ["system_chime", "censor_beep"],
  "forest | ui:exp zero red")
L("Kai", "Zero? I fought that slime with my whole heart!", "angry", [], "forest | kai:angry")
L("System", "Co-Authors do not gain experience from combat.", "cold", ["system_chime"],
  "forest | ui:rule cyan")
L("Kai", "Then how am I supposed to level up? Writing essays?", "deadpan", [], "forest | kai:deadpan")
L("System", "Co-Authors gain experience through bonds with main characters.", "cold",
  ["system_chime", "magic_hum"], "forest | ui:bond gold")
L("Kai_inner", "Bonds. Not battles. Relationships. The System wanted me to make friends.", "awed",
  [], "kai:closeup")
L("Kai_inner", "I'm a guy who read web novels until four in the morning. Friendship is not my main stat.", "deadpan",
  ["comedic_sting"], "kai:deadpan")
L("Seren", "That actually makes sense. A story isn't saved by swords. It's saved by the people in it.", "serious",
  ["footsteps"], "forest | seren:serious")
L("Kai", "Did you just say something wise while I'm covered in slime?", "deadpan", [],
  "forest | kai:deadpan")
L("Seren", "Hana says wise things in all conditions.", "smirk", ["comedic_sting"], "forest | seren:smirk")
L("Kai_inner", "So that was the new quest. Not kill. Not conquer. Talk. Listen. Become someone they trust.", "determined",
  [], "academy | wide")
L("Kai_inner", "The scariest boss in the game. Actual human connection.", "smirk", ["riser_short"],
  "academy | kai:smirk")
L("Kai_inner", "I tried the obvious targets first. Finn found me before breakfast, holding a wooden sword.", "smirk",
  ["footsteps_run"], "academy | finn:smile")
L("Finn", "Kai! You saved me twice now. Will you teach me to be a knight? Please? I'll polish your boots!", "smile",
  [], "academy | finn:smile closeup")
L("Kai", "Finn, I fight slimes with brooms. And I lose.", "deadpan", [], "academy | kai:deadpan")
L("Finn", "That just means you're humble! Knights are humble!", "smile", ["comedic_sting"], "academy | finn:smile")
L("System", "Bond formed: Finn. Side character. Experience gained: small.", "cold", ["system_chime", "ui_tick"],
  "academy | ui:bond small cyan")
L("Kai_inner", "Small. Finn would be devastated to hear that. I decided he would never hear that.", "warm",
  [], "academy | finn:smile")
L("Kai_inner", "Dorian was harder. I found him alone behind the stables, rereading a letter.", "quiet",
  [], "garden_day | dorian:sad")
L("Dorian", "My father writes once a year. This year it says: Do not embarrass House Hale. That's it. Seven words.", "sad",
  [], "garden_day | dorian:sad closeup")
L("Kai", "Mine used to write birthday cards with the wrong date. Every year. Same wrong date.", "warm",
  [], "garden_day | kai:calm")
L("Dorian", "That's terrible. That's somehow worse.", "smirk", [], "garden_day | dorian:smirk")
L("Kai", "It is. You're welcome.", "smirk", ["comedic_sting"], "garden_day | kai:smirk")
L("System", "Bond formed: Dorian. Side character. Experience gained: small.", "cold", ["system_chime", "ui_tick"],
  "garden_day | ui:bond small cyan")
L("Kai_inner", "Side characters gave small experience. Main characters gave real levels. The System was a snob.", "deadpan",
  [], "kai:deadpan")

# ---------------------------------------------------------------------------
scene("s03_lucien", "Breakfast with the future emperor", "manor_day", "resolve")
L("Kai_inner", "I started with the easiest one. The protagonist. My first friend in this book.", "warm",
  [], "academy_hall | lucien:calm")
L("Kai", "Young master. Breakfast? Just us. No training. No pillows.", "warm", [],
  "academy_hall | kai:calm")
L("Lucien", "No pillows? This is suspicious. Did the blue window tell you to be nice to me?", "smirk",
  [], "academy_hall | lucien:smirk")
L("Kai", "The blue window told me to be nice to everyone. You're just first.", "smirk", [],
  "academy_hall | kai:smirk")
L("Kai_inner", "We sat on the Academy roof with stolen bread and the worst jam in the kingdom.", "warm",
  ["wind", "birds"], "tower_top | lucien:smile")
L("Lucien", "Can I ask you something? You read my story. All of it. What kind of emperor am I?", "quiet",
  [], "tower_top | lucien:serious")
L("Kai_inner", "Every reader dreams of being asked that. I had no idea how to answer it.", "quiet",
  [], "kai:closeup")
L("Kai", "A lonely one. You were brilliant and fair. And you didn't have a single friend at the coronation.", "quiet",
  [], "tower_top | kai:calm")
L("Lucien", "That sounds like a sad book.", "sad", [], "tower_top | lucien:sad")
L("Lucien", "Was I happy? Ever? In the book?", "quiet", [], "tower_top | lucien:sad closeup")
L("Kai", "Once. Chapter one hundred twelve. You found a stray dog and named it Butler.", "warm", [],
  "tower_top | kai:calm")
L("Lucien", "I named a dog Butler? Before I met you?", "shock", [], "tower_top | lucien:shock")
L("Kai", "Foreshadowing is a powerful thing, young master.", "smirk", ["comedic_sting"], "tower_top | kai:smirk")
L("Kai", "It was. That's why I'm trying to write a better one.", "warm", [], "tower_top | kai:calm closeup")
L("Lucien", "Then I want one thing in the new version. Promise me you'll be at the coronation.", "serious",
  [], "tower_top | lucien:serious closeup")
L("Kai", "Front row. I'll even polish your crown.", "smirk", [], "tower_top | kai:smirk")
L("Lucien", "You'll polish everything. You can't help it.", "smile", ["comedic_sting"],
  "tower_top | lucien:smile")
L("System", "Bond with Lucien deepened. Bond level two. Experience gained.", "cold",
  ["system_chime", "ui_tick", "magic_flare"], "tower_top | ui:bond lucien gold | levelup")
L("System", "Level up. Kai is now level two.", "cold", ["system_chime", "impact_big"],
  "tower_top | levelup | ui:level 2 gold")
L("Kai", "Level two! From jam! I leveled up from jam!", "smirk", ["comedic_sting"], "tower_top | kai:smirk closeup")
L("Kai_inner", "It wasn't the jam. I knew that. It was the promise.", "warm", [], "tower_top | wide")
L("Kai_inner", "But I wasn't going to say that out loud. I had a reputation as a sarcastic butler to maintain.", "smirk",
  [], "kai:smirk")
L("Kai_inner", "That afternoon, Lucien insisted on teaching me something in return. Horse riding.", "deadpan",
  [], "garden_day | lucien:smile")
L("Lucien", "You rode Dorian's horse three days ago. You can't be that bad.", "smile", [], "garden_day | lucien:smile")
L("Kai", "The horse did all the work. I mostly screamed.", "deadpan", [], "garden_day | kai:deadpan")
L("Kai_inner", "The horse remembered me. The horse did not forgive me. I spent the afternoon in a hay pile.", "deadpan",
  ["impact_soft", "comedic_sting"], "garden_day | kai:pain")
L("Lucien", "Kai! Are you alive?", "panic", [], "garden_day | lucien:shock")
L("Kai", "Death flag avoided. Barely.", "deadpan", [], "garden_day | kai:deadpan")

# ---------------------------------------------------------------------------
scene("s04_seren", "Ramen at midnight", "manor_night", "resolve")
L("Kai_inner", "Next was Seren. Hana. The only other person in this world who'd seen a smartphone.", "warm",
  [], "kitchen | seren:calm")
L("Seren", "You know what I miss most from home? Not my phone. Not the internet. Instant ramen.", "sad",
  [], "kitchen | seren:sad")
L("Kai", "Then let's make some. How hard can it be?", "determined", [], "kitchen | kai:determined")
L("Kai_inner", "Very hard. This kingdom has no instant noodles. It has flour, eggs, and a cook named Martha.", "deadpan",
  ["cutlery"], "kitchen | kai:deadpan")
L("Kai_inner", "Martha, who still remembered her bread recipe. Thanks to me. She owed me one.", "smirk",
  [], "kitchen | wide")
L("Kai_inner", "Two hours later, we had something that looked like ramen if you squinted very hard.", "deadpan",
  ["fire_crackle"], "kitchen | seren:smirk")
L("Seren", "Oh no. It's terrible. It's so terrible.", "smile", [], "kitchen | seren:smile closeup")
L("Kai_inner", "She ate the whole bowl anyway. And then she started crying. Very quietly.", "sad",
  [], "kitchen | seren:sad")
L("Seren", "My little brother used to make me ramen after night shifts. He always burned the eggs. Like you.", "sad",
  [], "kitchen | seren:sad closeup")
L("Kai", "Do you think he's okay? Back home?", "quiet", [], "kitchen | kai:calm")
L("Seren", "I hope he thinks I'm on a long trip. I hope he still burns the eggs.", "quiet", [],
  "kitchen | seren:calm")
L("Kai", "What was his name?", "quiet", [], "kitchen | kai:calm")
L("Seren", "Daichi. He was nine. He wanted to be a chef. He was a terrible chef.", "smile", [],
  "kitchen | seren:smile")
L("Kai", "Then here's to Daichi. Worst chef in two worlds.", "warm", ["cutlery"], "kitchen | kai:smirk")
L("Seren", "To Daichi.", "warm", [], "kitchen | seren:smile closeup")
L("Kai_inner", "I didn't say anything clever. For once, I just sat with her until the candle burned down.", "warm",
  ["fire_crackle"], "kitchen | wide")
L("System", "Bond with Seren deepened. Bond level three.", "cold", ["system_chime", "ui_tick", "magic_flare"],
  "kitchen | ui:bond seren gold | levelup")
L("System", "Level up. Kai is now level three.", "cold", ["system_chime", "impact_big"],
  "kitchen | levelup | ui:level 3 gold")
L("Seren", "Did you just level up from my emotional breakdown?", "angry", [], "kitchen | seren:angry")
L("Kai", "I would like to state that I did not plan this.", "nervous", ["comedic_sting"],
  "kitchen | kai:nervous")
L("Seren", "Next time, bring better eggs.", "smirk", [], "kitchen | seren:smirk")

# ---------------------------------------------------------------------------
scene("s05_elsa", "The broom master", "garden_day", "light_ostinato")
L("Kai_inner", "Elsa found me before I found her. She always did.", "dry", ["footsteps"],
  "garden_day | elsa:calm")
L("Elsa", "I hear you fought a slime with a broom. And nearly lost.", "dry", [], "garden_day | elsa:smirk")
L("Kai", "The slime had home advantage.", "deadpan", [], "garden_day | kai:deadpan")
L("Elsa", "Then you'll learn to fight with a broom properly. Every maid in Ashford can.", "serious",
  ["whoosh"], "garden_day | elsa:serious")
L("Kai_inner", "For three hours, the strictest woman in the kingdom hit me with a broom. Professionally.", "deadpan",
  ["impact_soft", "impact_soft", "impact_soft"], "montage_triptych")
L("Elsa", "Elbow up. Feet apart. Stop apologizing to the broom.", "dry", ["whoosh"],
  "garden_day | elsa:angry")
L("Kai", "It looked hurt!", "panic", ["comedic_sting"], "garden_day | kai:shock")
L("Kai_inner", "When the sun went down, we sat on the garden steps. Both of us covered in dust.", "warm",
  ["birds"], "garden_day | wide")
L("Kai", "Elsa. Why did you become a maid? You could have been a knight. A general. Anything.", "quiet",
  [], "garden_day | kai:calm")
L("Elsa", "I was a knight. Once. Before Ashford.", "quiet", ["silence"], "garden_day | elsa:sad closeup")
L("Kai_inner", "That was not in the book. Not one word of it.", "awed", [], "kai:closeup")
L("Elsa", "I failed to protect someone. After that, I wanted a smaller job. Protecting one house. One family.", "quiet",
  [], "garden_day | elsa:sad")
L("Elsa", "And then a ridiculous butler started saving everyone, and the job got very large again.", "dry",
  [], "garden_day | elsa:smirk")
L("Kai", "Sorry about that.", "warm", [], "garden_day | kai:smirk")
L("Elsa", "Don't be. I'd forgotten how it felt to be proud of someone.", "warm", [], "garden_day | elsa:calm closeup")
L("Kai", "Elsa. Who was it? The one you couldn't protect?", "quiet", [], "garden_day | kai:calm")
L("Elsa", "A boy who wanted to be a writer. He used to read me his stories at night. Very bad stories.", "quiet",
  [], "garden_day | elsa:sad")
L("Elsa", "He would have liked you, I think. You both talk too much.", "dry", [], "garden_day | elsa:smirk")
L("System", "Bond with Elsa deepened. Hidden backstory unlocked.", "cold", ["system_chime", "magic_flare"],
  "garden_day | ui:bond elsa gold | levelup")
L("System", "Level up. Kai is now level four.", "cold", ["system_chime", "impact_big"],
  "garden_day | levelup | ui:level 4 gold")
L("Kai_inner", "Level four. One more. But the System had a warning for me that night.", "tense",
  ["sub_drop"], "servant_room | kai:tense")
L("System", "Notice. Bonds with existing friends are capped. Level five requires new main characters.", "cold",
  ["system_chime"], "servant_room | ui:notice red")
L("Kai_inner", "New main characters. The book had two I'd been avoiding. Because in the original, they hated me.", "dread",
  [], "servant_room | kai:tense")

# ---------------------------------------------------------------------------
scene("s06_aria", "Aria Valenhart", "garden_day", "investigation")
L("Kai_inner", "Aria Valenhart. Second heroine of Crown of Ash. Daughter of the knight commander.", "tense",
  [], "training_yard | aria:calm")
L("Kai_inner", "Best swordswoman in the Academy. Hates nobles. Hates servants of nobles even more.", "tense",
  [], "training_yard | aria:angry")
L("Kai_inner", "In the book, she becomes Lucien's greatest general. And she never smiles until chapter two hundred.", "neutral",
  [], "training_yard | aria:calm closeup")
L("Kai", "Lady Aria. Good morning. I'm Kai, the young master's butler.", "nervous", [],
  "training_yard | kai:nervous")
L("Aria", "I know who you are. The butler who exploded the crystal. Lucky trick.", "cold", [],
  "training_yard | aria:smirk")
L("Aria", "Let me guess. Your lord wants to recruit me. Tell him I don't fight for crowns.", "cold",
  [], "training_yard | aria:angry")
L("Kai", "Actually, I'm here for me. I'd like to learn the sword. From the best.", "serious", [],
  "training_yard | kai:serious")
L("Aria", "Fine. One spar. If you land a single hit, I'll talk to you. If not, never come back.", "cold",
  ["blade_draw"], "training_yard | aria:angry")
L("Kai_inner", "I had zero sword skill. But I had three hours of broom training. And I had read her fight scenes.", "smirk",
  [], "kai:smirk")
L("Kai_inner", "She always opens with a feint to the left. Always. Chapter sixty, ninety-two, and one hundred and four.", "smirk",
  [], "evidence_board | rule aria")
L("Kai_inner", "She feinted left. I stepped right. And tripped over my own feet. Face first into the dirt.", "deadpan",
  ["whoosh", "impact_soft", "comedic_sting"], "training_yard | kai:pain")
L("Kai_inner", "But my broom, flying out of my hand, hit her very gently on the shoulder.", "deadpan",
  ["impact_soft"], "training_yard | aria:shock")
L("Aria", "...Did you just hit me by falling over?", "shock", [], "training_yard | aria:shock closeup")
L("Kai", "Technically, a hit is a hit.", "smirk", [], "training_yard | kai:smirk")
L("Aria", "That is the stupidest technique I have ever seen.", "angry", [], "training_yard | aria:angry")
L("Kai_inner", "And then she laughed. Chapter two hundred came very early that day.", "warm",
  [], "training_yard | aria:smile")
L("Aria", "Fine. Butler. You can talk to me. Don't make me regret it.", "smirk", [],
  "training_yard | aria:smirk")
L("Kai_inner", "We talked until dinner. About her father, who wants her to marry a lord she's never met.", "calm",
  [], "training_yard | aria:sad")
L("Aria", "Everyone thinks a sword makes you free. It doesn't. It just makes you useful.", "sad",
  [], "training_yard | aria:sad closeup")
L("Kai", "Then let's find you a story where you're not just useful. Where you choose.", "warm", [],
  "training_yard | kai:calm")
L("Aria", "Butler. Same time tomorrow. I'm teaching you to stop falling over. It's embarrassing for both of us.", "dry",
  [], "training_yard | aria:smirk")
L("Kai_inner", "So every evening after that, Aria taught me footwork. I still fell over. Just in better directions.", "deadpan",
  ["whoosh", "impact_soft", "comedic_sting"], "training_yard | kai:pain")
L("Aria", "You know why I keep training you? You're the first person who asked what I wanted.", "quiet",
  [], "training_yard | aria:calm closeup")
L("System", "New bond formed: Aria Valenhart. Main character.", "cold", ["system_chime", "magic_flare"],
  "training_yard | ui:bond aria gold | levelup")

# ---------------------------------------------------------------------------
scene("s06b_festival", "The Academy festival", "garden_night", "light_ostinato")
L("Kai_inner", "That weekend was the Academy's Founders Festival. Lanterns. Music. Food stalls everywhere.", "warm",
  ["crowd_panic", "birds"], "festival | wide")
L("Kai_inner", "In the original book, this is where Lucien meets Aria properly. And it goes terribly.", "smirk",
  [], "festival | lucien:calm")
L("Kai_inner", "He insults her sword. She throws a drink at him. Readers called it the worst first meeting in history.", "smirk",
  [], "festival | aria:angry")
L("Kai_inner", "I'm a reader. I had opinions. I had ships. I had a plan.", "smirk", ["riser_short"], "kai:smirk")
L("Seren", "Kai. Are you trying to set up Lucien and Aria?", "suspicious", [], "festival | seren:suspicious")
L("Kai", "Absolutely not. I'm just strategically placing them near the same lantern.", "nervous", [],
  "festival | kai:nervous")
L("System", "Warning. Co-Authors may not edit romance.", "cold", ["system_chime", "censor_beep"],
  "festival | ui:rejected red")
L("Kai", "Since when is that a rule?", "angry", [], "festival | kai:angry")
L("System", "Since always. Readers riot.", "cold", ["system_chime"], "festival | ui:rejected red")
L("Seren", "The System is right. Let them be people, not a pairing.", "dry", ["comedic_sting"],
  "festival | seren:smirk")
L("Kai_inner", "So I didn't push. I just introduced them. Like a normal person.", "calm", [],
  "festival | lucien:calm | aria:calm")
L("Lucien", "Lady Aria. Kai says you're the best swordswoman in the Academy.", "warm", [],
  "festival | lucien:smile")
L("Aria", "Kai says a lot of things. Usually while falling over.", "dry", [], "festival | aria:smirk")
L("Lucien", "That's fair. He fell off my horse yesterday.", "smile", [], "festival | lucien:smile")
L("Kai_inner", "And they laughed. Together. At me. No drinks were thrown.", "warm", ["comedic_sting"],
  "split_panel | lucien:smile | aria:smile")
L("Kai_inner", "Not a love story. Not yet. Maybe never. Just two people who'd been lonely, not being lonely for an evening.", "warm",
  [], "festival | wide")
L("Kai_inner", "Seren won me a stuffed slime at the ring toss. She said it looked like my last opponent.", "smirk",
  ["comedic_sting"], "festival | seren:smile")
L("Seren", "Now you can finally win a fight.", "smirk", [], "festival | seren:smirk closeup")

# ---------------------------------------------------------------------------
scene("s06c_father", "The knight commander", "garden_day", "tension_pulse")
L("Kai_inner", "Two days after the festival, a carriage with a silver lion crest rolled through the Academy gate.", "tense",
  ["footsteps_slow"], "academy | wide")
L("Kai_inner", "Knight Commander Valenhart. Aria's father. The man who'd already promised her to a lord she'd never met.", "tense",
  [], "academy | wide")
L("Aria", "He's here to take me home. The wedding is next month.", "sad", [], "training_yard | aria:sad")
L("Kai_inner", "In the book, she goes. She marries. She becomes a brilliant, miserable general. Readers called it tragic.", "sad",
  [], "draft_page | text:ARIA")
L("Kai_inner", "I was done letting things be tragic just because they were in the book.", "determined", [],
  "kai:determined")
L("Kai_inner", "But I couldn't fight a knight commander. I couldn't write romance. So I did what readers do. I paid attention.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "Reader's Insight showed me one small thing. A faded ribbon tied around the commander's sword hilt. Blue and silver.", "awed",
  ["magic_hum"], "blade_closeup")
L("Kai_inner", "Chapter eighty-eight. A side story nobody read. The commander once loved a swordswoman who refused to marry a lord.", "awed",
  [], "book_page | glow")
L("Kai", "Commander. That ribbon on your sword. Did she win?", "serious", [], "training_yard | kai:serious")
L("Kai_inner", "The knight commander of the kingdom looked at me like I'd read his diary. Which, technically, I had.", "deadpan",
  ["silence"], "training_yard | kai:nervous")
L("Kai_inner", "He didn't answer me. He turned to Aria. And for the first time, he asked her a question.", "quiet",
  [], "training_yard | aria:shock")
L("Kai_inner", "What do you want? Just that. Four words she'd waited her whole life to hear.", "warm", [],
  "training_yard | aria:sad closeup")
L("Aria", "I want to stay. I want to fight for something I choose.", "determined", [],
  "training_yard | aria:determined")
L("Kai_inner", "He left the Academy that evening. Alone. The wedding was cancelled by morning.", "warm",
  ["footsteps_slow"], "academy | wide")
L("Aria", "Butler. How did you know about the ribbon?", "suspicious", [], "training_yard | aria:suspicious")
L("Kai", "I read a lot.", "smirk", [], "training_yard | kai:smirk")
L("Aria", "...Thank you. Don't tell anyone I said that.", "quiet", [], "training_yard | aria:smile closeup")
L("System", "Bond with Aria deepened. Fate deviation detected: tragic marriage avoided.", "cold",
  ["system_chime", "magic_flare"], "training_yard | ui:bond aria gold | levelup")
