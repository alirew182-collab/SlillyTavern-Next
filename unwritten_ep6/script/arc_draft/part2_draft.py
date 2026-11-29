# UNWRITTEN Ep. 6 — part 2 (scenes 8–15). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s08_hell", "Day 13: hell", "manor_night", "dark_pad")
L("System", "Difficulty increased to: hell.", "glitch", ["impact_big", "glitch", "sub_drop"], "difficulty | text:HELL")
L("System", "Plot armor disabled. Mercy disabled. Injuries are now permanent until healed.", "cold",
  ["system_chime", "ui_tick_down"], "system_world | ui:event red")
L("Kai_inner", "On the way back, the carriage hit hell-mode ice. That's not a joke. It's a description.", "deadpan",
  ["crash", "impact_big"], "carriage | kai:pain")
L("Kai_inner", "I broke two ribs. In earlier episodes, the story would have healed them by morning. Not anymore.", "pain",
  [], "infirmary | kai:pain")
L("Elsa", "Eight days of rest, the doctor said. You have eighteen days left. Do the math.", "dry",
  [], "infirmary | elsa:serious")
L("Kai_inner", "Visitors came all day. Dorian brought flowers and pretended they were for Elsa.", "smirk", [],
  "infirmary | dorian:smirk")
L("Dorian", "They're not for you. They were on sale. Stop smiling.", "dry", [], "infirmary | dorian:smirk closeup")
L("Kai_inner", "Rook brought cards and lost three games in a row on purpose. Badly. On purpose.", "smirk",
  [], "infirmary | rook:smile")
L("Kai_inner", "Varn sent a letter from the north. One line. Heal colder.", "deadpan", ["paper_rustle"],
  "draft_page | text:HEAL COLDER.")
L("Kai_inner", "I don't know what that means. I think it's a hug.", "smirk", [], "infirmary | kai:smirk")
L("Kai", "I can't rest eight days, Elsa. The world doesn't have eight days to spare.", "pain", [],
  "infirmary | kai:pain closeup")
L("Kai_inner", "That night I climbed to the roof anyway. With two broken ribs. Very slowly. Very stupidly.", "quiet",
  ["wind", "footsteps_slow"], "tower_top | kai:pain")
L("Lucien", "You know there are stairs. And a door. And a bed you're supposed to be in.", "dry",
  [], "tower_top | lucien:smirk")
L("Kai", "What if I don't make it, Lucien? Level twenty-one. Twenty-nine to go. Eighteen days. Broken ribs.", "quiet",
  [], "tower_top | kai:calm closeup")
L("Kai_inner", "I'd never said it out loud. In front of the protagonist, of all people.", "quiet", [], "kai:closeup")
L("Lucien", "On this roof, you told me you'd be at my coronation. Front row.", "warm", [],
  "tower_top | lucien:smile")
L("Lucien", "I'm the protagonist, Kai. Protagonists don't lose their promises. Neither do their best friends.", "warm",
  [], "tower_top | lucien:smile closeup")
L("Kai_inner", "He put a piece of bread in my hand. With jam. Terrible jam. Some things never change.", "warm",
  [], "tower_top | kai:smile")
L("System", "Bond with Lucien deepened. Healing speed increased.", "cold", ["system_chime", "magic_hum"],
  "tower_top | ui:quest gold")
L("Kai_inner", "Friendship as medicine. I'd have laughed, if it didn't hurt so much to laugh.", "smirk", [],
  "tower_top | kai:smirk")

# ---------------------------------------------------------------------------
scene("s09_drafts", "Days 13–20: the Tower of Drafts", "archive", "climax")
L("Kai_inner", "Day fourteen. The Tower of Drafts. Every page the Author ever deleted falls here.", "awed",
  ["paper_rustle", "magic_hum"], "drafts_tower | pages | wide")
L("Kai_inner", "Floors of crossed-out scenes. Unused names. Endings nobody read.", "awed", ["paper_rustle"],
  "drafts_tower | pages | rook:shock")
L("Rook", "This place smells like regret and old ink.", "dry", [], "drafts_tower | rook:smirk")
L("Lucien", "Every floor is a version of the story that didn't happen. Stay close.", "serious", [],
  "drafts_tower | lucien:serious")
L("Kai_inner", "Floor three. A deleted villain. A dragon the Author gave up on halfway. It only had one wing.", "smirk",
  ["fire_roar", "impact"], "drafts_tower | pages | flame_wall")
L("Rook", "Fire bolt! Fire bolt! Why does it have one wing? Fire bolt!", "shout", ["magic_flare", "impact"],
  "drafts_tower | rook:shout | flame_wall")
L("Kai", "Margin note. This dragon was never finished.", "determined", ["quill"],
  "quill_write | text:This dragon was never finished.")
L("Kai_inner", "And it wasn't. Its tail vanished mid-swing. Then its head. It fell apart into sketches.", "awed",
  ["paper_rustle", "glass"], "drafts_tower | pages | red_letters")
L("System", "Co-op quest progress. Level up.", "cold", ["system_chime", "impact_big"],
  "drafts_tower | levelup | ui:level 21 to 25 gold")
L("Kai_inner", "Floor ten. A deleted version of Rook's sister. Healthy. Happy. The Author had written her well, once.", "quiet",
  [], "drafts_tower | rook:sad")
L("Rook", "She looks good. She looks good here.", "quiet", [], "drafts_tower | rook:sad closeup")
L("Kai", "She looks good at home too, Rook. The doctor said so. Last week.", "warm", [],
  "drafts_tower | kai:calm")
L("Rook", "Yeah. Yeah, she does. Let's keep climbing, brother.", "smile", [], "drafts_tower | rook:smile")
L("Kai_inner", "Floor fifteen was quiet. Too quiet. It was the Academy. Our Academy. But something was wrong.", "tense",
  ["wind"], "drafts_tower | pages | wide")
L("Kai_inner", "It was a draft of this world without me. The version where the butler died in the fire.", "dread",
  [], "manor_ext_night | crowd_silhouettes")
L("Kai_inner", "In that draft, Lucien sat alone at breakfast. No jam. Seren never told anyone her name. Rook opened the gate.", "quiet",
  [], "drafts_tower | lucien:sad")
L("Lucien", "I don't like this floor.", "quiet", [], "drafts_tower | lucien:sad closeup")
L("Rook", "Me neither. Let's never come back to this one.", "quiet", [], "drafts_tower | rook:sad")
L("Kai_inner", "For the first time, I understood what Corvin meant. Nobody leaves the Tower of Drafts the same.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "I wasn't a typo in this story anymore. Without me, it was worse. That was strange to learn.", "warm",
  [], "kai:closeup | rim_light cyan")
L("System", "Bond with Rook deepened. Level up.", "cold", ["system_chime", "magic_flare"],
  "drafts_tower | levelup | ui:level 25 to 29 gold")
L("Kai_inner", "Day nineteen. The top floor. Someone was waiting there. Someone with blue fire.", "dread",
  ["footsteps_slow", "sub_drop"], "drafts_tower | pages | lucien:silhouette")
L("Kai_inner", "Lucien. But not our Lucien. The first draft. The one the Author threw away.", "dread",
  [], "drafts_tower | lucien:angry closeup | blue_flame")
L("Kai_inner", "In draft one, the protagonist won the throne by burning everyone who stood near it.", "dread",
  [], "drafts_tower | lucien:angry")
L("Lucien", "Is that... me?", "shock", [], "drafts_tower | lucien:shock")
L("Kai", "It's who you could have been. If nobody had brought you jam.", "serious", [],
  "drafts_tower | kai:serious")
L("Kai_inner", "Draft Lucien attacked. Blue fire, twice as hot. No hesitation. No friends to protect.", "panic",
  ["fire_roar", "impact_big"], "drafts_tower | flame_wall | speed_lines")
L("Kai_inner", "Rook's fire bolts bounced off. My margin notes burned before I finished writing them.", "panic",
  ["magic_flare", "impact"], "drafts_tower | rook:pain")
L("Lucien", "Kai. Use the Bookmark. On me.", "determined", [], "drafts_tower | lucien:determined closeup")
L("Kai_inner", "I'd saved a hundred moments by then. I chose the oldest one. The roof. The first jam.", "awed",
  ["magic_hum"], "tower_top | lucien:smile")
L("Lucien", "I remember who I am. You're just the draft. I'm the version with friends.", "determined",
  ["magic_flare", "impact_big"], "drafts_tower | lucien:shout | blue_flame | impact_frame")
L("Kai_inner", "Two blue fires met. One of them had something to protect. That one won.", "awed",
  ["fire_roar", "impact_big"], "drafts_tower | flame_wall | light_beam")
L("Kai_inner", "Draft Lucien turned to paper. Before he fell apart, he looked at Lucien and nodded. Like he approved.", "quiet",
  ["paper_rustle"], "drafts_tower | pages")
L("System", "Tower of Drafts cleared. Level up. Kai is now level thirty-five.", "cold",
  ["system_chime", "impact_big"], "drafts_tower | levelup | ui:level 29 to 35 gold")

# ---------------------------------------------------------------------------
scene("s10_library", "Days 21–26: learning to write", "archive", "investigation")
L("Kai_inner", "Day twenty-one. The Library of Roles. Seren had turned it into a classroom. With a chalkboard.", "smirk",
  ["paper_rustle"], "restricted | seren:serious")
L("Seren", "Margin Writer has three skills. You've been using them like a kid with a crayon.", "serious",
  [], "restricted | seren:serious closeup")
L("Corvin", "A margin note is one small truth. But a small truth can still hold up a bridge.", "calm",
  [], "restricted | corvin:calm")
L("Kai_inner", "So they trained my sentences. Like Aria trained my feet.", "thoughtful", [], "kai:closeup")
L("Seren", "Again. Shorter. Truer. Don't write the floor is wet. Write the floor remembers rain.", "serious",
  [], "restricted | seren:serious")
L("Kai_inner", "The difference sounded silly. It wasn't. One note lasted a second. The other lasted a whole minute.", "awed",
  ["quill"], "quill_write | text:The floor remembers rain.")
L("System", "Skill upgraded. Margin Note, level two. Truths last longer.", "cold", ["system_chime", "magic_flare"],
  "restricted | ui:skill1 cyan")
L("Kai_inner", "Day twenty-three. Footnote practice. Reading hidden pages without being rude about it.", "smirk",
  [], "restricted | corvin:smirk")
L("Kai", "Footnote. Dorian.", "calm", ["magic_hum"], "draft_page | text:DORIAN HALE")
L("Kai_inner", "Greatest fear: my father being right about me. Secret hobby: writing poems about swords.", "smirk",
  [], "draft_page | text:DORIAN HALE")
L("Dorian", "Close that page right now, or I will end you before the story does.", "angry", ["comedic_sting"],
  "restricted | dorian:angry closeup")
L("Kai", "They're good poems, Dorian.", "smile", [], "restricted | kai:smile")
L("Dorian", "...Which one did you read?", "dry", [], "restricted | dorian:smirk")
L("Kai_inner", "Day twenty-four. Late. Seren and I were the last ones in the library.", "calm", ["clock"],
  "restricted | seren:calm")
L("Seren", "Kai. If we survive this. If the world doesn't end. Do you think we can go home?", "quiet",
  [], "restricted | seren:sad closeup")
L("Kai_inner", "Home. Her real name was Hana. She had a brother named Daichi who still left her ramen on the counter.", "quiet",
  [], "restricted | seren:sad")
L("Kai", "I don't know. But I know Daichi wouldn't want you to give up on a story halfway.", "warm", [],
  "restricted | kai:calm")
L("Seren", "He'd say: finish your ramen, finish your book.", "smile", [], "restricted | seren:smile closeup")
L("Kai", "Then we finish it. Together.", "warm", [], "restricted | kai:smile")
L("System", "Bond with Seren deepened. Level up.", "cold", ["system_chime", "magic_flare"],
  "restricted | levelup | ui:level 35 to 39 gold")
L("System", "Skill upgraded. Footnote, level two. You may now read one line of the future.", "cold",
  ["system_chime", "magic_flare"], "restricted | ui:skill3 cyan")
L("Kai_inner", "Day twenty-five. Bookmark. Finn volunteered to be the test subject. Finn volunteers for everything.", "smirk",
  [], "restricted | finn:smile")
L("Kai_inner", "I sent him back to his favorite moment. He came back crying. Happy crying.", "warm",
  ["magic_hum"], "restricted | finn:smile closeup")
L("Finn", "It was the night you let me sit at the big table. I'd never sat there before.", "smile",
  [], "restricted | finn:smile")
L("Kai_inner", "Finn's favorite moment in his whole life was dinner with us. I stared at the ceiling for a while.", "warm",
  [], "kai:calm closeup")
L("System", "Skill upgraded. Bookmark, level two. Up to three friends at once.", "cold", ["system_chime", "magic_flare"],
  "restricted | ui:skill2 cyan")
L("System", "Level up. Kai is now level forty-four.", "cold", ["system_chime", "impact_big"],
  "restricted | levelup | ui:level 39 to 44 gold")
L("Seren", "Forty-four. Six to go. Four days. We can do this, Kai.", "determined", [],
  "restricted | seren:determined closeup")
L("Kai_inner", "She smiled. And then every book in the Library of Roles fell off its shelf at once.", "dread",
  ["crash", "paper_rustle", "sub_drop"], "restricted | pages | cracks")

# ---------------------------------------------------------------------------
scene("s11_maximum", "Day 27: maximum", "archive", "tension_pulse")
L("System", "Difficulty increased to: maximum.", "glitch", ["impact_big", "glitch", "riser_short"],
  "difficulty | text:MAXIMUM")
L("System", "The story is now trying to end. All remaining chapters will be compressed.", "glitch",
  ["glitch", "sub_drop"], "system_world | ui:collapse 3 | red_letters")
L("Kai_inner", "Outside, the sky had seams. Thin white lines, like a page about to tear.", "dread",
  ["wind", "glitch"], "academy | cracks | wide")
L("Kai_inner", "Whole events from later chapters started happening early. Out of order. All at once.", "dread",
  [], "academy | crowd_silhouettes | cracks")
L("Kai_inner", "A war that should start in chapter three hundred fifty began in the morning. It ended by lunch.", "dread",
  [], "academy | flame_wall | crowd_silhouettes")
L("Kai_inner", "A wedding from chapter three hundred eighty happened in a stranger's kitchen. Nobody knew why.", "deadpan",
  [], "academy | wide")
L("Seren", "The story is skipping to the ending, Kai. It's speed-reading itself.", "panic", [],
  "academy | seren:shock closeup")
L("Kai_inner", "Corvin opened the Academy to everyone in the city. Students carried old people. Old people carried cats.", "tense",
  ["crowd_panic", "footsteps_run"], "academy | crowd_silhouettes")
L("Finn", "This way! Big table! Everyone gets a seat at the big table!", "shout", [], "dining_hall | finn:shout")
L("Kai_inner", "Finn organized four hundred refugees with a spoon and a loud voice. He didn't need a class for that.", "awed",
  [], "dining_hall | finn:determined | crowd_silhouettes")
L("System", "World collapse in three days. Recommended action: final raid.", "cold", ["system_chime"],
  "system_world | ui:collapse 3")
L("Varn", "Then we raid. All of us.", "cold", ["footsteps_slow"], "academy | varn:calm")
L("Kai_inner", "Varn had ridden down from the north overnight. Mira behind him. Twenty soldiers. One very tired horse.", "warm",
  [], "academy | varn:calm | mira:calm")
L("Mira", "The pages say the Hollow King wakes tomorrow. In the original, he wakes in chapter three hundred ninety-eight.", "serious",
  [], "academy | mira:serious closeup")
L("Kai_inner", "The Hollow King. The final boss of Crown of Ash. The one only Lucien could beat. At level ninety.", "dread",
  [], "kai:tense closeup")

# ---------------------------------------------------------------------------
scene("s11b_eve", "The night before the raid", "manor_night", "resolve")
L("Kai_inner", "The night before the raid, nobody could sleep. So nobody tried.", "calm", ["fire_crackle"],
  "garden_night | wide")
L("Kai_inner", "Varn and Lucien sat on the same bench. The villain of chapter three hundred and the hero who kills him.", "tense",
  [], "garden_night | varn:calm | lucien:calm")
L("Varn", "In the book, you kill me, prince.", "cold", [], "garden_night | varn:closeup")
L("Lucien", "In the book, I didn't know you made your sister soup when she had nightmares.", "calm",
  [], "garden_night | lucien:calm closeup")
L("Varn", "Who told you that?", "cold", [], "garden_night | varn:closeup")
L("Mira", "Me. Obviously.", "smile", [], "garden_night | mira:smile")
L("Kai_inner", "Rook and Aria made a bet. Fewest hits on the Hollow King buys ramen for the whole party.", "smirk",
  [], "garden_night | rook:smirk | aria:smirk")
L("Rook", "I'm going to lose on purpose. I'm very rich now. Sister's doctor gave me a discount.", "smirk", [],
  "garden_night | rook:smile")
L("Aria", "You're not losing on purpose. I'll know. I watch feet.", "dry", [], "garden_night | aria:smirk closeup")
L("Kai_inner", "Elsa sharpened her broom. I didn't know you could sharpen a broom. Apparently, on maximum difficulty, you can.", "deadpan",
  ["blade_ring"], "garden_night | elsa:serious")
L("Kai_inner", "And I wrote a margin note for tomorrow. Not a skill. Just for me.", "quiet", ["quill"],
  "quill_write | text:Everyone comes back.")
L("Kai_inner", "It didn't glow. Margin notes only work on scenes, not wishes. I kept it anyway.", "quiet",
  [], "kai:calm closeup")

# ---------------------------------------------------------------------------
scene("s12_raid", "Days 27–29: the final raid", "fire", "climax")
L("Kai_inner", "Day twenty-eight. The Hollow King rose from the old battlefield like a page torn out of the sky.", "dread",
  ["impact_big", "sub_drop", "paper_rustle"], "academy | hollow:closeup | cracks")
L("System", "World boss: The Hollow King. Level: ninety-nine. Difficulty: maximum.", "glitch",
  ["glitch", "impact_big"], "academy | ui:event red")
L("Rook", "Ninety-nine. Great. I always wanted to die to a very round number.", "smirk", [],
  "academy | rook:smirk")
L("Aria", "Nobody dies. Positions. Varn, the left. Elsa, cover Kai. Lucien, with me.", "shout", ["blade_draw"],
  "academy | aria:shout")
L("Lucien", "Kai. In the book, I fight him alone. At level ninety. And I barely win.", "serious", [],
  "academy | lucien:serious closeup")
L("Kai", "Then don't fight him alone. That's the whole plan. That's always been the plan.", "determined",
  [], "academy | kai:determined")
L("Kai_inner", "Aria fought the way she taught me. Watching feet, not swords. The Hollow King had a lot of feet.", "awed",
  ["blade_swing", "impact"], "academy | aria:determined | speed_lines")
L("Kai_inner", "Elsa never left my side. Every claw that came for me met a broom first.", "awed",
  ["whoosh", "impact", "impact"], "academy | elsa:determined | speed_lines")
L("Dorian", "Seventeen! I'm at seventeen! Someone write it down!", "shout", ["blade_swing", "impact"],
  "academy | dorian:shout | speed_lines")
L("Mira", "Kai. Behind you. Now.", "urgent", [], "academy | mira:serious closeup")
L("Kai_inner", "I ducked without looking. A Hollow lance went through the air where my head had been.", "panic",
  ["whoosh", "impact"], "academy | kai:shock | speed_lines")
L("Kai_inner", "Thirty days ago, I would have died right there. Now my feet moved before my brain did. Aria's feet.", "awed",
  [], "academy | kai:determined")
L("Kai_inner", "Varn held a wall of Hollows with twenty soldiers and one sentence. Again. Colder. Again.", "awed",
  ["impact", "impact", "blade_swing"], "academy | varn:angry | speed_lines")
L("Kai", "Margin note. The ground remembers the north.", "determined", ["quill", "magic_flare"],
  "quill_write | text:The ground remembers the north.")
L("Kai_inner", "Frost spread under the Hollows' feet. For a full minute, they slid like armored rats.", "smirk",
  ["glass", "impact", "comedic_sting"], "academy | kai:smirk | speed_lines")
L("System", "Co-op raid progress. Level up.", "cold", ["system_chime", "impact_big"],
  "academy | levelup | ui:level 44 to 46 gold")
L("Kai_inner", "Then the Hollow King opened its mouth. And every death flag in the courtyard turned black.", "panic",
  ["sub_drop", "heartbeat_fast"], "academy | hollow:closeup | red_light")
L("Kai", "Footnote. The Hollow King.", "shout", ["magic_hum"], "draft_page | text:THE HOLLOW KING")
L("Kai_inner", "One line of the future. That's what level two gave me. One line. I read it.", "tense",
  [], "draft_page | text:THE HOLLOW KING")
L("Kai_inner", "Weakness: he was written to be beaten by one hero. He has never been fought by a party.", "awed",
  [], "draft_page | text:THE HOLLOW KING")
L("Kai", "Bookmark! Lucien, Aria, Rook!", "shout", ["magic_flare", "impact_big"],
  "academy | kai:shout | speed_lines")
L("Kai_inner", "Three friends at once. I sent them back to the same moment. Laps at dawn. Rook losing. Everyone laughing.", "awed",
  ["magic_hum"], "training_yard | aria:smile | rook:smile")
L("Kai_inner", "They came back in perfect sync. Blue fire. Red fire. One sword between them.", "awed",
  ["fire_roar", "blade_swing", "impact_big"], "academy | flame_wall | blue_flame | impact_frame")
L("Kai_inner", "The Hollow King cracked. Then broke. Then fell into ten thousand pieces of blank paper.", "awed",
  ["paper_rustle", "glass", "impact_big"], "academy | pages | red_letters")
L("System", "World boss defeated. Raid cleared. Level up.", "cold", ["system_chime", "impact_big"],
  "academy | levelup | ui:level 46 to 49 gold")
L("Kai_inner", "Level forty-nine. One level away. We cheered until our voices broke.", "smile",
  ["crowd_panic"], "academy | wide")
L("Kai_inner", "Day twenty-nine came. I fought every Hollow left in the city. Twelve hours. Every co-op quest the System had.", "tense",
  ["impact", "blade_swing", "impact"], "academy | kai:determined | speed_lines")
L("System", "Experience gained: zero.", "cold", ["ui_tick_down"], "academy | ui:exp zero red")
L("Kai", "Zero? Why zero?", "panic", [], "academy | kai:shock closeup")
L("System", "The final level cannot be earned through battle.", "cold", ["system_chime"],
  "system_world | ui:quest gold")
L("Kai", "Then how? Bonds? I've bonded with everyone! I bonded with a chair!", "panic", ["comedic_sting"],
  "academy | kai:shock")
L("System", "Not every bond is complete.", "cold", ["system_chime"], "system_world | ui:quest gold")
L("Kai_inner", "Not complete. I'd shared meals, fights, jokes, and broken ribs with all of them.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "But there was one thing I'd been carrying alone since the very first day.", "quiet", [],
  "kai:closeup | rim_light cyan")

# ---------------------------------------------------------------------------
scene("s13_last_level", "Night 29: the last level", "manor_night", "resolve")
L("Kai_inner", "That night, the sky's seams glowed. One night left. One level. And no idea how.", "quiet",
  ["wind"], "tower_top | kai:calm | cracks")
L("Kai_inner", "I sat on the roof and read my own status screen. Over and over. Like a test I was failing.", "quiet",
  ["ui_tick"], "tower_top | kai:calm closeup | ui:level 49 cyan")
L("Kai_inner", "Then I heard the stairs. All of them came up. Even Corvin. Even the very tired horse, almost.", "warm",
  ["footsteps", "footsteps"], "tower_top | lucien:smile | seren:smile")
L("Elsa", "You're not in bed. I'm not even surprised anymore.", "dry", [], "tower_top | elsa:smirk")
L("Seren", "Kai. I think I know what the last level is. And I think you know too.", "serious", [],
  "tower_top | seren:serious closeup")
L("Kai_inner", "I did. There was one thing I'd never given them. The truth. All of it.", "quiet", [], "kai:closeup")
L("Kai", "I'm not from this world. I read it. Crown of Ash was a web novel. On my phone.", "quiet",
  [], "tower_top | kai:calm closeup")
L("Kai", "I know how all of you were supposed to end. I've known since the first day.", "quiet", [],
  "tower_top | kai:calm")
L("Kai_inner", "I told them everything. Chapter four hundred. The Footnotes. The death flags I'd hidden.", "quiet",
  [], "tower_top | wide")
L("Kai_inner", "Nobody spoke. I waited for someone to leave.", "tense", ["wind", "heartbeat"],
  "tower_top | kai:tense closeup")
L("Corvin", "Young man. I have been headmaster for forty years. I have always suspected the world was a book.", "calm",
  [], "tower_top | corvin:calm")
L("Corvin", "I am simply relieved it was a good one.", "smile", [], "tower_top | corvin:smirk")
L("Mira", "I saw your page once, Kai. Before. It was blank. I thought it meant you'd die.", "quiet",
  [], "tower_top | mira:calm closeup")
L("Mira", "Now I think it meant nobody had written you yet.", "smile", [], "tower_top | mira:smile")
L("Aria", "So you knew my father would make me marry a stranger. And you helped me anyway.", "quiet",
  [], "tower_top | aria:serious")
L("Rook", "You knew I'd betray everyone. And you made me your brother instead.", "quiet", [],
  "tower_top | rook:serious")
L("Varn", "You knew I was the villain. And you came to dinner.", "cold", [], "tower_top | varn:calm")
L("Elsa", "You knew. And you still let me hit you with a broom.", "smirk", [], "tower_top | elsa:smirk")
L("Finn", "Was I in the book? Was I cool in the book?", "smile", [], "tower_top | finn:smile")
L("Kai", "You weren't in the book, Finn.", "warm", [], "tower_top | kai:smile")
L("Finn", "Then I'm in this one. That's better.", "smile", [], "tower_top | finn:smile closeup")
L("Dorian", "For the record, I'm still angry you read my poems. But I'm not leaving.", "dry", [],
  "tower_top | dorian:smirk")
L("Seren", "None of us are. That's the point, Kai.", "warm", [], "tower_top | seren:smile closeup")
L("Lucien", "Kai. You didn't just read our story. You stayed in it. That's the difference between a reader and a friend.", "warm",
  [], "tower_top | lucien:smile closeup")
L("System", "Full truth shared with all main characters.", "cold", ["system_chime", "riser_long"],
  "tower_top | wide | rim_light gold")
L("System", "Party bond complete. The Unwritten. Final level unlocked.", "cold", ["system_chime", "magic_flare"],
  "system_world | ui:passive gold")
L("System", "Level up. Kai is now level fifty.", "cold", ["impact_big", "magic_flare"],
  "tower_top | levelup | ui:level 49 to 50 gold | impact_frame")
L("Kai_inner", "Level fifty. Not from a monster. Not from a raid. From telling my friends who I really am.", "awed",
  [], "kai:closeup | rim_light gold")
L("Kai_inner", "We sat on that roof until dawn. Nobody said much. Nobody needed to.", "warm", [],
  "tower_top | wide")
L("Kai_inner", "Just before sunrise, my phone buzzed. Two percent. One new notification. Under my comment.", "tense",
  ["ui_tick"], "servant_room | kai:shock")
L("Kai_inner", "The Author had typed something. And then deleted it. Typing. Deleted. Typing.", "tense",
  ["keyboard", "ui_tick_down"], "phone_comment | ch399 | author_reply | text:typing... deleted. typing...")
L("Kai_inner", "Nothing came. But somebody, somewhere, had almost said something. That was more than yesterday.", "quiet",
  [], "kai:calm closeup")

# ---------------------------------------------------------------------------
scene("s14_collapse", "Day 30: the world begins to break", "fire", "climax")
L("System", "Day thirty. Chapter three hundred ninety-nine has ended.", "cold", ["system_chime", "sub_drop"],
  "system_world | ui:collapse 0")
L("Kai_inner", "The sunrise stopped halfway. Like someone had stopped writing the sun.", "dread",
  ["silence", "sub_drop"], "academy | cracks | wide")
L("Kai_inner", "Then the sky tore. Not like glass. Like paper. Slowly. Loudly. From one end of the world to the other.", "dread",
  ["paper_rustle", "impact_big", "glitch"], "academy | cracks | pages | red_letters")
L("Kai_inner", "The far mountains went white. Blank. Erased. The edge of the map was coming closer.", "panic",
  ["wind", "glitch"], "academy | crowd_silhouettes | cracks")
L("Kai_inner", "People in the city started forgetting small things. Street names. Their neighbors' faces. Then bigger things.", "dread",
  ["glitch"], "academy | crowd_silhouettes")
L("Seren", "It's not just erasing places. It's erasing what we remember about them.", "panic", [],
  "academy | seren:shock closeup")
L("Kai_inner", "If the world forgot itself, there'd be nothing left to save. We didn't have days anymore. We had hours.", "dread",
  ["heartbeat_fast"], "kai:tense closeup")
L("System", "World collapse has begun.", "glitch", ["glitch", "impact_big"], "system_world | ui:event red")
L("System", "Main quest updated. Save the world.", "cold", ["system_chime", "riser_short"],
  "system_world | ui:quest gold")
L("Kai_inner", "Thirty days ago, I was level six. I got level two from jam.", "calm", [], "kai:calm closeup")
L("Kai_inner", "Now I stood at the Academy gate with the strongest party this story had ever seen.", "determined",
  ["footsteps_slow"], "academy | lucien:determined | aria:determined")
L("Kai_inner", "A protagonist. A knight. A gambling mage. A villain and his sister. A maid. A princess with a calendar.", "warm",
  [], "academy | rook:smirk | varn:calm")
L("Kai_inner", "And two first-years who refused to stay behind.", "warm", [], "academy | finn:determined | dorian:determined")
L("Kai_inner", "Behind us, four hundred people stood at the Academy windows. Watching. Remembering us, as hard as they could.", "awed",
  ["crowd_panic"], "academy | crowd_silhouettes | rim_light gold")
L("Kai_inner", "In episode three, I learned something. A story its readers love doesn't end easily.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "Somewhere, on a phone at two percent, someone was reading this too. I hoped they loved it a little.", "warm",
  [], "servant_room | kai:calm")
L("Seren", "For the record, my schedule worked. Thirty days. Level fifty. Put that in a margin somewhere.", "smirk",
  [], "academy | seren:smirk closeup")
L("Rook", "Ramen's on me if we survive. Ramen's on Aria if we don't.", "smirk", [], "academy | rook:smirk")
L("Elsa", "Kai. Broom formation one. We've never used it.", "serious", [], "academy | elsa:serious")
L("Kai", "What's formation one?", "curious", [], "academy | kai:calm")
L("Elsa", "Everyone comes back.", "warm", [], "academy | elsa:smirk closeup")
L("Kai_inner", "I didn't need a margin note for that one. For once, the truth was already in the scene.", "warm",
  [], "kai:closeup | rim_light gold")
L("Lucien", "Ready, Margin Writer?", "determined", ["blade_draw"], "academy | lucien:determined closeup | blue_flame")
L("Kai", "Level fifty. Difficulty maximum. One world. No chapter four hundred.", "determined", [],
  "academy | kai:determined closeup")
L("Kai", "Okay. Let's go write one.", "determined", ["impact_big", "magic_flare"],
  "academy | kai:determined | speed_lines | impact_frame")
L("Finn", "Can I say the cool line? Please? I've been practicing all night.", "smile", [], "academy | finn:smile")
L("Kai", "Go ahead, Finn.", "smile", [], "academy | kai:smile")
L("Finn", "Let's go, Unwritten!", "shout", ["impact"], "academy | finn:shout closeup")
L("Kai_inner", "And the ten of us walked toward the edge of the world.", "determined", ["footsteps_slow", "riser_long"],
  "academy | wide | rim_light gold")

# ---------------------------------------------------------------------------
scene("s15_end", "Next time", "manor_night", "resolve")
L("Kai", "The world is breaking. Next episode, we save it. Or we become a very sad footnote.", "smirk",
  [], "system_world | kai:smirk closeup")
L("Kai", "If you want to see a level-fifty butler fight the end of a book... you know what to do.", "smirk", [],
  "system_world | kai:smile")
