# UNWRITTEN Ep. 5 — part 2 (scenes 7–11). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_rook", "Rook, the gambling mage", "manor_night", "light_ostinato")
L("Kai_inner", "The second one was harder to find. Because he didn't want to be found.", "tense",
  [], "tavern | wide")
L("Kai_inner", "Rook. No last name. A mercenary mage who sneaks into the Academy library at night to read for free.", "neutral",
  [], "tavern | rook:smirk")
L("Kai_inner", "In the original, he becomes Lucien's sworn brother. And dies betraying him in chapter three hundred.", "dread",
  ["sub_drop"], "draft_page | text:ROOK")
L("Kai_inner", "Readers never forgave him. I never understood why he did it.", "thoughtful", [],
  "kai:closeup")
L("Kai_inner", "I found him in a tavern behind the Academy, cheating at cards. Very badly.", "smirk",
  ["crowd_panic"], "tavern | rook:smirk")
L("Rook", "Hey! A butler! Want to play? Rules are simple. I win, you pay.", "smile", [],
  "tavern | rook:smile")
L("Kai", "You have three aces up your left sleeve.", "deadpan", [], "tavern | kai:deadpan")
L("Rook", "Four, actually. You missed one. But I respect the observation skills.", "smirk",
  ["comedic_sting"], "tavern | rook:smirk closeup")
L("Kai_inner", "He made me play anyway. I used my passive skill, Reader's Insight. I could see which cards he was hiding.", "smirk",
  [], "tavern | kai:smirk")
L("Kai_inner", "I won six games in a row. Rook stared at me like I'd committed a crime against gambling.", "smirk",
  ["comedic_sting"], "tavern | rook:shock")
L("Rook", "Are you a cheater? Are you a better cheater than me? Teach me. Immediately.", "shock", [],
  "tavern | rook:shock closeup")
L("Kai_inner", "Rook was loud, funny, and impossible to dislike. Which made it worse. I knew how his story ended.", "sad",
  [], "tavern | rook:smile")
L("Kai", "Why do you steal books from the Academy? You could just enroll.", "serious", [],
  "tavern | kai:serious")
L("Rook", "Enroll? With what money? Mercenaries get paid in bruises and soup.", "dry", [],
  "tavern | rook:calm")
L("Rook", "My little sister is sick. Every coin goes to her doctor. Books are the only thing I can steal guilt-free.", "sad",
  [], "tavern | rook:sad closeup")
L("Kai_inner", "A sick sister. That was never in the book. Or maybe it was, in a chapter that got deleted.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "And suddenly I understood his betrayal in chapter three hundred. Somebody had paid for that doctor.", "dread",
  ["heartbeat"], "draft_page | text:ROOK crossed")
L("Kai", "Rook. What if the Academy paid for your sister's doctor? And you studied here, for real?", "serious",
  [], "tavern | kai:serious")
L("Rook", "Then I'd say you're a very strange butler. And I'd ask what the catch is.", "suspicious",
  [], "tavern | rook:smirk")
L("Kai", "The catch is you have to be friends with a prince who throws pillows. And with me.", "smirk", [],
  "tavern | kai:smirk")
L("Rook", "That's the worst catch I've ever heard. I'm in.", "smile", ["comedic_sting"], "tavern | rook:smile")
L("Kai_inner", "The next morning, Lucien wrote to the Academy treasury himself. Rook's sister got her doctor by noon.", "warm",
  ["paper_rustle"], "letter | text:PAID IN FULL")
L("Kai_inner", "Rook took me to see her. A room above a bakery. A girl with his grin and twice his manners.", "warm",
  [], "tavern | wide")
L("Rook", "This is Kai. He's a butler who wins at cards. Don't trust him.", "smile", [], "tavern | rook:smile")
L("Kai_inner", "She asked if I was a knight. I said no. She asked if I was a wizard. I said no.", "warm",
  [], "tavern | kai:calm")
L("Kai_inner", "She asked what I was, then. And I realized I didn't know. Yet.", "thoughtful", [], "kai:closeup")
L("System", "New bond formed: Rook. Main character. Fate deviation detected: betrayal probability reduced.", "cold",
  ["system_chime", "magic_flare"], "tavern | ui:bond rook gold | levelup")
L("System", "Level up. Kai is now level five. Class selection unlocked.", "cold",
  ["system_chime", "impact_big", "riser_short"], "system_world | levelup | ui:level 5 gold | impact_frame")
L("Kai_inner", "Level five. Class selection. But before I could open it, a raven landed on my windowsill.", "tense",
  ["raven"], "servant_room | raven")
L("Kai_inner", "A letter from the north. Two lines. One in elegant handwriting. One in terrifying handwriting.", "tense",
  ["paper_rustle"], "letter | varn_seal")
L("Kai_inner", "Please come for dinner! Love, Mira. And underneath: Attendance is not optional. Varn.", "deadpan",
  ["comedic_sting"], "letter | varn_seal")

# ---------------------------------------------------------------------------
scene("s07b_brothers", "Sworn brothers", "garden_night", "resolve")
L("Kai_inner", "Before the north, I had one more introduction to make. The one I was most afraid of.", "tense",
  [], "garden_night | kai:tense")
L("Kai_inner", "In the original, Lucien and Rook become sworn brothers. Then Rook betrays him. It's the saddest arc in the book.", "sad",
  [], "draft_page | text:ROOK crossed")
L("Kai_inner", "Part of me wanted to keep them apart. Safer. Cleaner. Like the Editor would have done.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "But I was a Co-Author now, not an Editor. I don't delete people to keep the story safe.", "determined",
  [], "kai:determined")
L("Kai", "Young master. Rook. Rook, young master. Please don't set anything on fire.", "nervous", [],
  "garden_night | lucien:calm | rook:smile")
L("Rook", "Prince! I've heard you throw pillows. I've also heard you lose to butlers at cards.", "smirk", [],
  "garden_night | rook:smirk")
L("Lucien", "Lies. Slander. I lose to butlers at horse riding.", "smirk", [], "garden_night | lucien:smirk")
L("Kai_inner", "Within ten minutes they were plotting to fill Corvin's office with frogs.", "deadpan", ["comedic_sting"],
  "split_panel | lucien:smirk | rook:smirk")
L("Kai_inner", "Within an hour, they'd sworn a brotherhood oath over a campfire. Two hundred chapters early.", "warm",
  ["fire_crackle"], "garden_night | wide")
L("Rook", "Butler, you're the witness. If I ever betray this idiot, you have permission to haunt me.", "smile",
  [], "garden_night | rook:smile closeup")
L("Kai", "I'll hold you to that. I'm very good at haunting. I've almost been a ghost four times.", "smirk",
  [], "garden_night | kai:smirk")

# ---------------------------------------------------------------------------
scene("s08_varn", "Dinner with the villain", "manor_night", "dark_pad")
L("Kai_inner", "So I spent my level five on the most dangerous quest in the book. Dinner at House Varn.", "tense",
  ["wind", "footsteps_slow"], "manor_ext_night | wide")
L("Mira", "Kai! You came! Brother, he came! I told you he would come!", "smile", ["footsteps_run"],
  "great_hall | mira:smile")
L("Varn", "Sit.", "cold", ["silence"], "great_hall | varn:closeup")
L("Kai_inner", "I sat. Faster than I've ever sat in my life.", "deadpan", ["comedic_sting"], "great_hall | kai:nervous")
L("Kai_inner", "The table was forty feet long. Varn at one end. Me at the other. Mira beside me, swinging her feet.", "deadpan",
  [], "great_hall | wide")
L("Mira", "Brother made the soup himself. He's very bad at it. Please say it's good.", "smile", [],
  "great_hall | mira:smile closeup")
L("Kai_inner", "The soup tasted like a tragic backstory. I said it was wonderful.", "deadpan",
  ["cutlery"], "great_hall | kai:smirk")
L("Mira", "Kai, tell me a story! Brother only tells stories about battles. They all end with fire.", "smile",
  [], "great_hall | mira:smile")
L("Kai", "Okay. Once upon a time, there was a butler who was supposed to die in chapter three.", "warm",
  [], "great_hall | kai:calm")
L("Mira", "Did he die?", "worried", [], "great_hall | mira:smile closeup")
L("Kai", "He did not. He was very annoying about it. He made everyone his friend, so the story couldn't kill him.", "smirk",
  [], "great_hall | kai:smirk")
L("Mira", "That's the best story I've ever heard. Brother, did you hear? He made everyone his friend!", "smile",
  [], "great_hall | mira:smile")
L("Varn", "I heard.", "cold", [], "great_hall | varn:closeup")
L("Varn", "Reader. You know how my story ends. In the original.", "cold", [], "great_hall | varn:calm")
L("Kai_inner", "I did. Varn dies in chapter two hundred and fifty, alone, in a burning castle. Full of regret.", "quiet",
  [], "great_hall_fire | varn:silhouette")
L("Kai", "I know how it ended. It doesn't end that way anymore.", "serious", [], "great_hall | kai:serious")
L("Varn", "How do you know?", "shaken", [], "great_hall | varn:closeup")
L("Kai", "Because in the original, nobody ever came to dinner.", "quiet", ["silence"], "great_hall | kai:calm closeup")
L("Kai_inner", "For a long moment, the scariest man in the kingdom said nothing. Then he pushed a second bowl toward me.", "warm",
  ["cutlery"], "great_hall | varn:calm")
L("Varn", "Have more soup.", "cold", [], "great_hall | varn:closeup")
L("Mira", "That means he likes you! That's the nicest thing he's ever said!", "smile", ["comedic_sting"],
  "great_hall | mira:smile")
L("System", "New bond formed: Duke Varn. Bond formed: Mira. Experience gained.", "cold",
  ["system_chime", "magic_flare"], "great_hall | ui:bond varn gold | levelup")
L("Kai_inner", "After dinner, Mira walked me to the gate. There was a storm coming. She didn't seem scared.", "warm",
  ["wind"], "manor_ext_night | mira:smile")
L("Mira", "I'm not afraid of thunder anymore. Brother says it's just the sky reading out loud.", "smile",
  [], "manor_ext_night | mira:smile closeup")
L("Kai_inner", "The sky reading out loud. I liked that. I liked it a lot.", "warm", [], "manor_ext_night | wide")
L("Varn", "Reader. One more thing.", "cold", ["footsteps_slow"], "manor_ext_night | varn:calm")
L("Varn", "If anything in your story threatens my sister, you write to me. Not a raven. Me. I will come.", "serious",
  [], "manor_ext_night | varn:closeup")
L("Kai_inner", "The villain of chapter three had just offered to be my backup. I didn't know whether to cry or run.", "deadpan",
  ["comedic_sting"], "manor_ext_night | kai:shock")
L("Kai_inner", "Then he handed me a practice sword. Apparently, a guest of House Varn could not leave without one lesson.", "deadpan",
  ["blade_draw"], "manor_ext_night | varn:calm")
L("Varn", "Your stance is terrible. Your grip is worse. Your courage is acceptable.", "cold", ["whoosh"],
  "manor_ext_night | varn:closeup")
L("Kai_inner", "Acceptable. From Duke Varn. I decided that was the highest compliment I'd ever received.", "smirk",
  [], "manor_ext_night | kai:smirk")
L("Kai_inner", "The storm broke as I left. Thunder rolled over the castle. In the window, Mira waved, laughing at the sky.", "warm",
  ["wind", "impact_soft"], "manor_ext_night | mira:smile")

# ---------------------------------------------------------------------------
scene("s08b_corvin", "The Library of Roles", "manor_day", "investigation")
L("Kai_inner", "Back at the Academy, Headmaster Corvin called me into his office. He'd heard about my level.", "tense",
  ["door_creak"], "academy_hall | corvin:calm")
L("Corvin", "Young man. Do you know where classes come from?", "calm", [], "academy_hall | corvin:closeup")
L("Corvin", "Every role in this world was written once, in the Library of Roles. Knights, mages, healers.", "calm",
  [], "restricted | wide")
L("Corvin", "Most people choose from the first hundred pages. The rest are legends. Jokes. Accidents of the pen.", "calm",
  [], "restricted | corvin:calm")
L("Corvin", "And some roles are hidden. Written in the margins. Nobody has chosen a hidden class in three hundred years.", "serious",
  [], "academy_hall | corvin:closeup")
L("Kai", "Why not?", "curious", [], "academy_hall | kai:calm")
L("Corvin", "Because hidden classes don't choose the strong. They choose the connected.", "serious", ["magic_hum"],
  "academy_hall | corvin:calm")
L("Kai_inner", "The connected. I thought of a slime, a jam sandwich, a terrible bowl of ramen, and a broom.", "thoughtful",
  [], "kai:closeup")
L("Corvin", "Also, you are now officially enrolled as a student. Your detention continues, of course.", "dry",
  ["comedic_sting"], "academy_hall | corvin:smirk")

# ---------------------------------------------------------------------------
scene("s09_classes", "Infinity", "archive", "climax")
L("Kai_inner", "That night, back at the Academy, I opened the class menu. Everyone insisted on watching.", "tense",
  ["system_chime"], "servant_room | crowd_silhouettes")
L("Kai_inner", "Lucien. Seren. Elsa. Aria. Rook. Dorian, there for the snacks. Finn, who brought them.", "warm",
  [], "split_panel | lucien:smile | seren:smirk")
L("System", "Select one class. Selection is permanent. Available classes: infinite.", "cold",
  ["system_chime", "riser_short"], "class_select | scroll")
L("Kai_inner", "The list started normally. Swordsman. Mage. Archer. Healer. Knight.", "calm", ["ui_tick"],
  "class_select | scroll")
L("Kai_inner", "Then it got weirder. Dragon Knight. Sword Saint. Shadow Monarch. Professional Napper.", "smirk",
  ["ui_tick"], "class_select | scroll fast")
L("Finn", "Professional Napper! Take that one! You'd be so good at it!", "smile", [], "servant_room | finn:smile")
L("Kai_inner", "Then: Sentient Spoon. Necromancer, vegan. Bard of Bad Puns. Tax Wizard. Haunted Teapot.", "deadpan",
  ["ui_tick", "comedic_sting"], "class_select | scroll fast")
L("System", "Trial mode available. Each class may be tested for ten seconds.", "cold", ["system_chime"],
  "class_select | ui:trial cyan")
L("Kai", "Ten seconds? Okay. Dragon Knight. Let's go big.", "smirk", ["magic_flare", "impact"],
  "class_select | trial")
L("Kai_inner", "Wings burst out of my back. Huge, red, glorious. I flapped them once. I hit the ceiling.", "deadpan",
  ["whoosh", "impact", "comedic_sting"], "servant_room | kai:pain")
L("Kai_inner", "Ten seconds later, the wings vanished. I did not. I fell on Dorian.", "deadpan", ["impact_soft"],
  "servant_room | dorian:angry")
L("Dorian", "Why is it always me?", "angry", [], "servant_room | dorian:angry closeup")
L("Kai", "Professional Napper. Just to see.", "smirk", ["magic_hum"], "class_select | trial")
L("Kai_inner", "I fell asleep standing up. Elsa had to catch me. I'm told I snored like a dying trumpet.", "deadpan",
  ["comedic_sting"], "servant_room | elsa:smirk")
L("Kai", "Bard of Bad Puns. For science.", "smirk", ["magic_hum"], "class_select | trial")
L("Kai", "Why did the slime break up with the broom? It felt swept away.", "smirk", ["comedic_sting"],
  "servant_room | kai:smirk")
L("Aria", "End the trial. End it now. Please.", "angry", [], "servant_room | aria:angry")
L("Kai", "I can't! Seven more seconds! Lucien, you're looking crowned today!", "panic", ["comedic_sting"],
  "servant_room | kai:shock")
L("Kai_inner", "Those were the longest seven seconds of my second life. Rook laughed so hard he fell off a chair.", "deadpan",
  ["impact_soft"], "servant_room | rook:smile")
L("Rook", "Tax Wizard. Imagine the power. Imagine the fear in people's eyes.", "smirk", [],
  "servant_room | rook:smirk")
L("Aria", "Take Sword Saint. Then I'd have someone decent to spar with.", "smirk", [],
  "servant_room | aria:smirk")
L("Elsa", "Healer. Somebody in this group has to be responsible.", "dry", [], "servant_room | elsa:smirk")
L("Seren", "In the original book, the best class for a support character is Strategist. Trust me.", "serious",
  [], "servant_room | seren:serious")
L("Lucien", "Kai. Take whatever makes you happy. You've spent enough time surviving.", "warm",
  [], "servant_room | lucien:smile closeup")
L("Kai_inner", "I scrolled for an hour. Ten thousand classes. A hundred thousand. They never ended.", "tense",
  ["ui_tick", "ui_tick"], "class_select | scroll fast")
L("Kai_inner", "And none of them felt right. They were all classes for heroes. I wasn't a hero.", "quiet",
  [], "kai:closeup")
L("Kai_inner", "I was a reader who got lucky. Who survived by talking. By listening. By making friends.", "quiet",
  [], "kai:closeup | rim_light cyan")
L("Kai_inner", "What if I chose wrong? One choice, forever. A Dragon Knight who can't fight. A Healer who faints at blood.", "tense",
  [], "kai:closeup")
L("Lucien", "Kai. Remember what you told me on the roof? About the new version of my story?", "warm",
  [], "servant_room | lucien:smile")
L("Lucien", "You don't have to pick the strongest class. Pick the one that's you.", "warm", [],
  "servant_room | lucien:smile closeup")
L("Kai_inner", "The future emperor, giving me advice. The bond window flickered. Quietly. Like it was taking notes.", "warm",
  ["ui_tick"], "servant_room | kai:calm")
L("System", "Bond count threshold reached. Hidden class revealed.", "cold",
  ["system_chime", "impact_big", "magic_hum"], "class_select | hidden glow | impact_frame")
L("Kai_inner", "The list stopped scrolling. One card glowed gold. A class that wasn't there before.", "awed",
  ["magic_hum"], "class_card | text:MARGIN WRITER")
L("Kai_inner", "Margin Writer. A Co-Author who cannot change the story. But can write in the margins.", "awed",
  [], "class_card | text:MARGIN WRITER")
L("Kai_inner", "Requirement: five bonds with main characters. Description: the notes readers leave are part of the book too.", "awed",
  [], "class_card | text:MARGIN WRITER")
L("Seren", "Kai. That's... the margin note. Kai, keep? That was a margin note.", "shock", [],
  "servant_room | seren:shock")
L("Kai_inner", "She was right. The Author had saved me with a note in the margin. Now I could write them too.", "awed",
  [], "draft_page | text:KAI - KEEP?")
L("Kai", "I choose Margin Writer.", "determined", ["impact_big", "magic_flare"],
  "class_card | text:MARGIN WRITER | impact_frame")
L("System", "Class selected: Margin Writer. Skills unlocked.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:class gold | levelup")
L("System", "Skill one. Margin Note. Add one small truth to a scene.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:skill1 cyan")
L("System", "Skill two. Bookmark. Remember a moment perfectly, and return a friend to it.", "cold",
  ["system_chime", "ui_tick"], "system_world | ui:skill2 cyan")
L("System", "Skill three. Footnote. Read a character's hidden page.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:skill3 cyan")
L("System", "Passive. Shared Plot Armor. Your bonds protect each other.", "cold",
  ["system_chime", "magic_hum"], "system_world | ui:passive gold")
L("Rook", "Shared plot armor. That's the most butler power I've ever heard.", "smirk", [],
  "servant_room | rook:smirk")
L("Aria", "It's not a sword. But I'll allow it.", "smirk", [], "servant_room | aria:smirk")
L("Kai_inner", "Everyone was cheering. Finn was throwing snacks. Even Elsa was almost smiling.", "warm",
  ["crowd_panic", "comedic_sting"], "servant_room | wide")
L("Kai_inner", "And then every window in the Academy shook.", "dread", ["impact_big", "sub_drop"],
  "academy | cracks")

# ---------------------------------------------------------------------------
scene("s10_battle", "The first party battle", "fire", "climax")
L("Kai_inner", "Hollows. Not one. Not a dozen. Fifty of them, climbing over the Academy walls.", "panic",
  ["glitch", "paper_rustle"], "academy | crowd_silhouettes")
L("System", "Emergency event. The story is testing your new class.", "glitch", ["system_chime", "glitch"],
  "academy | ui:event red")
L("Kai_inner", "In the original, this attack never happened. The story was nervous. It was checking what I could do.", "tense",
  [], "academy | kai:tense")
L("Aria", "Positions! Rook, left wall! Dorian, gate! Finn, stay behind me and swing at anything with no face!", "shout",
  ["blade_draw"], "academy | aria:shout")
L("Kai_inner", "Aria took command like she'd been born for it. Because, in the book, she had.", "awed", [],
  "academy | aria:determined")
L("Rook", "Fire bolts, fire bolts, fire bolts! Somebody count them for me, I lose track!", "shout",
  ["magic_flare", "impact"], "academy | rook:shout | flame_wall")
L("Kai_inner", "A Hollow whispered something to Rook. I saw his face change. I knew that face. Chapter three hundred.", "dread",
  ["glitch"], "academy | rook:shock")
L("Kai_inner", "Gold for your sister, it said. Just open the gate. Just like the book.", "dread", ["sub_drop"],
  "academy | hollow:closeup")
L("Rook", "My sister has a doctor now. Paid for by friends. Get lost.", "angry", ["magic_flare", "impact_big"],
  "academy | rook:angry | speed_lines")
L("Kai_inner", "And just like that, the betrayal of chapter three hundred quietly stopped existing.", "awed", [],
  "academy | rook:determined")
L("Kai_inner", "A Hollow broke through and went straight for Finn. He froze.", "panic", ["impact"],
  "academy | finn:shock")
L("Kai_inner", "My first margin note. One small truth. I wrote it in the air with the quill.", "determined",
  ["quill"], "quill_write | text:Finn remembers his footwork.")
L("Kai_inner", "Margin notes don't change the plot. They just remind the story of something true. And Finn had practiced.", "awed",
  [], "kai:closeup")
L("Kai_inner", "And Finn moved exactly like Elsa had taught him. Feet apart. Elbow up. The Hollow missed.", "awed",
  ["whoosh", "impact"], "academy | finn:determined | speed_lines")
L("Elsa", "Good! Again!", "shout", ["impact", "blade_swing"], "academy | elsa:angry")
L("Elsa", "Kai! Broom formation three!", "shout", ["whoosh"], "academy | elsa:shout")
L("Kai_inner", "We'd only practiced it once. Elsa swept low. I swept high. Two Hollows fell over like confused furniture.", "smirk",
  ["impact", "impact", "comedic_sting"], "academy | elsa:determined | speed_lines")
L("Seren", "Three more from the library side! They're aiming for the gate! Aria, they always aim for the gate!", "shout",
  [], "academy | seren:shout")
L("Aria", "Then the gate is where I'll be!", "shout", ["blade_swing", "impact"], "academy | aria:shout | speed_lines")
L("Kai_inner", "A Hollow's claw caught Lucien's side. He fell. And for one terrible second, I saw the bell tower again.", "panic",
  ["impact", "heartbeat_fast"], "academy | lucien:pain")
L("Kai", "Bookmark!", "shout", ["magic_flare", "impact_big"], "academy | kai:shout | speed_lines")
L("Kai_inner", "I'd saved a moment that morning. Lucien on the roof, eating bread, laughing at jam.", "awed",
  ["magic_hum"], "tower_top | lucien:smile")
L("Kai_inner", "I sent him back to it. Just for a heartbeat. Just long enough to remember why he was fighting.", "awed",
  [], "tower_top | lucien:smile closeup")
L("Lucien", "Kai. I remember. Front row at the coronation.", "determined", ["magic_flare"],
  "academy | lucien:determined | blue_flame")
L("Kai_inner", "Blue fire rolled across the courtyard. Then Rook's red. Then Aria's sword, cutting through both.", "awed",
  ["fire_roar", "magic_flare", "blade_swing"], "academy | flame_wall speed_lines")
L("System", "Passive activated. Shared Plot Armor. Party damage reduced.", "cold",
  ["system_chime", "magic_hum"], "academy | ui:passive gold")
L("Kai_inner", "Every friend I'd made glowed faintly gold. Like a sentence underlined. Like something the story wanted to keep.", "awed",
  [], "academy | wide | rim_light gold")
L("Kai_inner", "The last Hollow fell apart into a pile of crossed-out paper. The courtyard went quiet.", "calm",
  ["paper_rustle", "glass"], "academy | red_letters")
L("Dorian", "For the record, I took out nine. Nine. Someone write that down.", "smirk", [],
  "academy | dorian:smirk")
L("Kai", "I'll put it in a margin note.", "smirk", ["comedic_sting"], "academy | kai:smirk")
L("System", "Event cleared. Party formed. Party name required.", "cold", ["system_chime", "ui_tick"],
  "academy | ui:party gold")
L("Finn", "Team Butler!", "smile", [], "academy | finn:smile")
L("Aria", "Absolutely not.", "dry", [], "academy | aria:smirk")
L("Rook", "The Unwritten. Because none of us were supposed to be here.", "smile", [],
  "academy | rook:smile closeup")
L("Kai_inner", "Nobody argued. Not even Aria.", "warm", [], "academy | wide")
L("System", "Party name registered: The Unwritten. Level up. Kai is now level six.", "cold",
  ["system_chime", "impact_big"], "academy | levelup | ui:level 6 gold")
L("Kai_inner", "Hoofbeats at the gate. Twenty black-armored soldiers. And a very tall man with red eyes.", "tense",
  ["footsteps_slow"], "manor_gate_night | varn:silhouette")
L("Varn", "Mira said the sky was reading out loud tonight. I came to check.", "cold", [], "academy | varn:calm")
L("Kai", "You're late. We already won.", "smirk", [], "academy | kai:smirk")
L("Varn", "Good. Then I'm early for the next one.", "cold", [], "academy | varn:closeup")

# ---------------------------------------------------------------------------
scene("s10b_infirmary", "The infirmary", "manor_night", "resolve")
L("Kai_inner", "Afterwards, the Academy infirmary was full. Scratches, bruises, one sprained ego. Dorian's.", "warm",
  [], "infirmary | wide")
L("Elsa", "You stood in the middle of a Hollow attack with a broom and a feather pen. Explain yourself.", "angry",
  [], "infirmary | elsa:angry")
L("Kai", "The broom was your idea.", "nervous", [], "infirmary | kai:nervous")
L("Elsa", "...It was. Well done.", "dry", [], "infirmary | elsa:smirk closeup")
L("Aria", "Butler. When that Hollow went for Lucien, I froze. Just for a second. I've never frozen before.", "quiet",
  [], "infirmary | aria:sad")
L("Kai", "You froze because you have something to lose now. That's not weakness. That's a party.", "warm",
  [], "infirmary | kai:calm")
L("Aria", "That's the most annoying wise thing anyone's ever said to me.", "smirk", [], "infirmary | aria:smirk")
L("Finn", "Kai! Did you see? Feet apart, elbow up! I'm practically a knight!", "smile", [],
  "infirmary | finn:smile")
L("Kai", "You were incredible. Elsa is going to make you do it a thousand more times.", "smirk", [],
  "infirmary | kai:smirk")
L("Dorian", "Look. My father wrote again. Do not embarrass House Hale. Unless it is for a friend.", "smile",
  ["paper_rustle"], "infirmary | dorian:smile")
L("Dorian", "Eleven words this year. That's a family record.", "smile", ["comedic_sting"], "infirmary | dorian:smile closeup")
L("Rook", "Brother! You took a claw for the party! Very heroic. Very stupid. I'm proud.", "smile", [],
  "infirmary | rook:smile")
L("Lucien", "You threw fire bolts at a wall for five minutes. The wall is fine. The Hollows are fine.", "smirk",
  [], "infirmary | lucien:smirk")
L("Rook", "The wall had it coming.", "smirk", ["comedic_sting"], "infirmary | rook:smirk closeup")
L("Seren", "Kai. Look at them. In the original, none of these people were ever in the same room.", "warm",
  [], "infirmary | seren:smile")
L("Kai", "Then this is already the better version.", "warm", [], "infirmary | kai:calm closeup")

# ---------------------------------------------------------------------------
scene("s11_footnote", "Footnote", "manor_night", "dark_pad")
L("Kai_inner", "Later, when everyone was asleep, I sat on the roof with my new skills. Just testing.", "calm",
  ["wind"], "tower_top | kai:calm")
L("Seren", "Can't sleep either?", "quiet", ["footsteps"], "tower_top | seren:calm")
L("Seren", "Kai. There's something I never told you about the original book. Something that scares me.", "serious",
  [], "tower_top | seren:serious")
L("Seren", "Crown of Ash was never finished. The last chapter online is three hundred ninety-nine.", "serious",
  [], "tower_top | seren:serious closeup")
L("Seren", "There is no chapter four hundred. Not in any version. The story just... stops.", "fear", ["sub_drop"],
  "tower_top | seren:shock")
L("Kai_inner", "The Unfinished Ending. I'd thought it was a metaphor. Seren was telling me it was a cliff.", "dread",
  ["heartbeat"], "kai:closeup")
L("Kai_inner", "Footnote. Read a character's hidden page. I tried it on the one person I thought I knew best.", "calm",
  [], "tower_top | lucien:calm sleep")
L("Kai", "Footnote. Lucien.", "quiet", ["magic_hum", "paper_rustle"], "draft_page | text:LUCIEN | glow")
L("Kai_inner", "A small page unfolded in the air. Lucien's hidden page. Things even the original book never said.", "awed",
  [], "draft_page | text:LUCIEN | glow")
L("Kai_inner", "Favorite food: bad jam. Greatest fear: being alone at the coronation. Best friend: Kai.", "warm",
  [], "draft_page | text:LUCIEN")
L("Kai_inner", "I smiled at that last one. Then I read the bottom line.", "calm", ["silence"], "kai:closeup")
L("Kai_inner", "Fate. Dies in chapter four hundred. Cause of death: the Unfinished Ending.", "dread",
  ["sub_drop", "impact_big"], "draft_page | text:LUCIEN crossed | impact_frame")
L("Kai_inner", "Not the Author's choice. Not a meaningful death. Just a story that stops. And takes him with it.", "dread",
  ["heartbeat"], "kai:closeup")
L("Kai_inner", "My hands were shaking. I read the others. I had to know.", "tense", ["paper_rustle"],
  "draft_page | glow")
L("Kai_inner", "Aria. Fate: chapter four hundred. Rook. Fate: chapter four hundred. Elsa. Varn. Mira. Finn.", "dread",
  ["sub_drop"], "draft_page | text:400 crossed")
L("Kai_inner", "Every single one. The same line. Chapter four hundred. Because chapter four hundred doesn't exist.", "dread",
  ["heartbeat_fast"], "draft_page | text:400 crossed")
L("Kai_inner", "Only one page was different. Mine. Under fate, it just said: to be written.", "awed",
  ["magic_hum", "silence"], "draft_page | text:KAI | glow")
L("Seren", "Then we find the Author. And we make sure chapter four hundred gets written.", "determined",
  [], "tower_top | seren:determined")
L("Kai", "A web novel nobody finished in six years. Easy. Totally normal season goal.", "deadpan", [],
  "tower_top | kai:deadpan")
L("Seren", "You're the one who keeps saying unfinished books are the best kind.", "smirk", [],
  "tower_top | seren:smirk")
L("Kai", "I did say that. I regret saying that. I stand by saying that.", "deadpan", ["comedic_sting"],
  "tower_top | kai:deadpan")
L("Seren", "Then we write it together. You in the margins. Me with the calendar. Everyone else with swords.", "warm",
  [], "tower_top | seren:smile closeup")
L("Kai_inner", "Below us, the Academy slept. Seven friends. One party. And one chapter that didn't exist yet.", "warm",
  ["wind"], "academy | wide")
L("System", "Main quest updated. Save the protagonist before chapter four hundred.", "cold",
  ["system_chime", "riser_short"], "system_world | ui:quest red")
L("Kai_inner", "I looked at Lucien, asleep on the roof, a jam stain on his sleeve. Front row, I'd promised.", "determined",
  [], "tower_top | lucien:calm sleep")
L("Kai", "Chapter four hundred. Okay. You're not invited.", "determined", [], "tower_top | kai:determined closeup")
L("Kai", "If you want to see how a butler beats an ending... you know what to do.", "smirk", ["whoosh"],
  "kai:smirk breaking fourth wall")
