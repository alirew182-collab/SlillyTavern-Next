# UNWRITTEN Ep. 9 — part 1 (days 31–35: the road north, Ashford, the Seventh Guard). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: the winter siege", "snow", "tension_pulse")
L("Kai_inner", "Day forty. The fortress of Ashford. A blizzard so thick you could lean on it.", "tense",
  ["wind", "heartbeat"], "lower_town_snow | kai:tense")
L("Kai_inner", "Beyond the wall, an army was standing in the snow. They didn't breathe. They didn't blink. Their faces were not finished.", "dread",
  ["sub_drop", "wolf_howl"], "lower_town_snow | crowd_silhouettes | red_light")
L("Varn", "Fire on the wall. Nobody steps back. Nobody.", "command", ["war_horn", "fire_roar"],
  "lower_town_snow | varn:angry closeup flags2 | flame_wall")
L("Kai_inner", "Somewhere on the wall, Aria was laughing. Lucien was not laughing. Lucien was standing in front of a duke who wanted him dead, holding a sword, back to back.", "tense",
  ["blade_ring"], "lower_town_snow | lucien:determined flags2 | speed_lines")
L("Kai_inner", "Chapter two hundred and ninety-seven. The winter siege. In the book, the silver-haired girl closes her eyes in the snow.", "quiet",
  ["page_turn"], "book_page | head:CHAPTER_297 | text:THE WINTER SIEGE")
L("Kai_inner", "And up in the tower, behind a locked door, Mira had nine death flags. More than anyone I had ever seen.", "dread",
  ["heartbeat_fast"], "north_tower | mira:sad closeup flags9 | red_light")
L("Kai_inner", "Elsa stood in front of that door. Two knives. Twenty old soldiers behind her. And one rule she had broken once, ten years ago.", "tense",
  ["blade_draw"], "north_tower | elsa:determined closeup flags4 | rim_light")
L("Elsa", "Seventh Guard. Form up. Nobody waits outside.", "command", ["blade_ring", "impact"],
  "north_tower | elsa:angry flags4 | speed_lines")
L("System", "Difficulty: Nightmare. World collapse in sixty-one days.", "cold", ["system_chime"],
  "lower_town_snow | ui:collapse 61")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Nine days earlier.", "calm", ["page_turn"], "page_turn | title:NINE DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_pack", "Day 31: who goes north", "manor_day", "light_ostinato")
L("Kai_inner", "Day thirty-one. The morning after the raven. Elsa packed the way other people go to war. Which, to be fair, she was.", "deadpan",
  ["footsteps", "paper_rustle"], "kitchen | elsa:serious flags4")
L("Kai_inner", "Four knives. Two blankets. One cast-iron pan. And a jar of jam, which she said was for emergencies.", "deadpan",
  ["cutlery"], "kitchen | elsa:calm closeup flags4")
L("Kai", "Elsa. You don't have to go. Varn asked for the Seventh Guard. You're a housekeeper now.", "serious", [],
  "kitchen | kai:serious")
L("Elsa", "Varn doesn't ask. Varn has never asked anyone for anything in his life. If he wrote the word need, people are already dying.", "cold",
  [], "kitchen | elsa:serious closeup flags4")
L("Kai_inner", "Then the arguments started. Who goes. Who stays. The party held a meeting in the library. It lasted four hours and ended in a vote nobody respected.", "deadpan",
  ["clock"], "library | lucien:serious flags3")
L("Lucien", "I'm going. The North belongs to the crown. If the crown doesn't show up, the North stops believing in it.", "serious", [],
  "library | lucien:serious closeup flags3")
L("Kai", "In the book, you sign Varn's execution in chapter three hundred. Are you sure you want to share a tent with him?", "deadpan", [],
  "library | kai:deadpan")
L("Lucien", "I'm sure I don't. That's exactly why I'm going.", "smirk", [], "library | lucien:smirk flags3")
L("Aria", "I'm going. Snow is just slow water. I can fight water.", "determined", ["blade_draw"],
  "library | aria:determined flags1")
L("Finn", "I'm going too! I can carry things. I can count soldiers. I'm very good at counting soldiers now.", "nervous", [],
  "library | finn:shock flags0")
L("Elsa", "Finn. Kitchen. Pots. That's an order from your captain.", "cold", [], "library | elsa:serious flags4")
L("Finn", "...You said captain. You never say captain.", "shock", ["comedic_sting"], "library | finn:shock closeup flags0")
L("Kai_inner", "Elsa realised what she'd said. She turned around very fast and went to sharpen something.", "smirk",
  ["blade_draw"], "library | elsa:shock closeup flags4")
L("Kai_inner", "Celia wanted to come. I said no. I have never said no to a Saintess before. It felt like slapping a cathedral.", "deadpan",
  [], "library | celia:serious flags5")
L("Kai", "One of your flags is chapter three hundred and forty. The snow. You can't go anywhere near the snow. Please.", "serious", [],
  "library | kai:serious closeup")
L("Celia", "Then I'll stay and pray very loudly. And Seren will read every page about the North that this library has.", "calm",
  [], "library | celia:calm flags5")
L("Seren", "Already started. There are six books about the North. Five are about soup.", "deadpan", ["page_turn"],
  "library | seren:calm")
L("System", "Quest received. The North. Survive the winter siege. Bring Elsa home.", "cold", ["system_chime"],
  "library | ui:quest gold")
L("Kai_inner", "Bring Elsa home. Not bring Elsa back. Home. The System had never used that word before.", "quiet",
  [], "kai:thoughtful closeup")

# ---------------------------------------------------------------------------
scene("s03_road", "Days 32–33: the road", "snow", "dark_pad")
L("Kai_inner", "The road north took two days. The first day was rain. The second day was snow. The third day was technically still the second day, but colder.", "deadpan",
  ["wind", "footsteps_slow"], "carriage | kai:deadpan")
L("Kai_inner", "Lucien read reports. Aria slept in her armour, which should be impossible. And Elsa looked out of the window and said nothing for nine hours.", "calm",
  [], "carriage | elsa:sad flags4")
L("Kai", "Elsa. What was the Seventh Guard?", "quiet", [], "carriage | kai:serious closeup")
L("Elsa", "Twenty people who were very good at standing in front of doors. And one captain who wasn't good enough.", "quiet",
  [], "carriage | elsa:sad closeup flags4")
L("Kai", "The princess. The one who fell asleep.", "quiet", [], "carriage | kai:sad")
L("Elsa", "Ask me when we get there, Kai. Some stories only tell themselves in the cold.", "quiet", ["wind"],
  "carriage | elsa:calm closeup flags4")
L("Kai_inner", "She opened the jar of jam. Ate one spoon. Closed it. Emergency over.", "deadpan", ["cutlery"],
  "carriage | elsa:calm flags4")
L("Kai_inner", "On the second night, the carriage stopped. The horses refused to move. In the trees beside the road, something was standing.", "dread",
  ["wolf_howl", "sub_drop"], "north_camp | crowd_silhouettes")
L("Kai_inner", "A man in a soldier's coat. No face. Not a dark face, not a mask. Just a smooth space where the writer had stopped.", "dread",
  ["heartbeat"], "north_camp | hollow:calm | red_light")
L("Aria", "Hollow. Stay in the carriage.", "cold", ["blade_draw"], "north_camp | aria:angry flags1")
L("Kai_inner", "It didn't attack. It just watched us. Then it pointed north. And dissolved into the snow like wet ink.", "dread",
  ["wind", "glitch"], "north_camp | hollow:calm | smoke")
L("Lucien", "Was that a warning? Or an invitation?", "tense", [], "carriage | lucien:serious closeup flags3")
L("Kai", "In this book, those are usually the same thing.", "deadpan", [], "carriage | kai:deadpan closeup")

# ---------------------------------------------------------------------------
scene("s04_ashford", "Day 33: Ashford", "snow", "investigation")
L("Kai_inner", "Ashford. The last fortress before the end of the map. Black stone, white snow, and a wall so tall it had its own weather.", "awed",
  ["wind", "war_horn"], "map_north")
L("Kai_inner", "The gates opened. And a small silver blur hit me in the chest at full speed.", "smirk", ["footsteps_run", "impact_soft"],
  "lower_town_snow | mira:smile closeup flags9")
L("Mira", "Kai! You came! Brother, he came! I told you he would come! Did you get the scarf? Are you wearing it? You're not wearing it!", "smile",
  [], "lower_town_snow | mira:smile flags9")
L("Kai_inner", "I was wearing it. It was eleven feet long and had two sleeves for some reason. I would wear it until I died. Which, apparently, was a real question now.", "warm",
  [], "lower_town_snow | kai:smile closeup")
L("Kai_inner", "Then I saw her flags. Nine. A crown of red over silver hair. Like the book had been underlining her for years.", "dread",
  ["sub_drop", "heartbeat"], "lower_town_snow | mira:smile closeup flags9 | red_light")
L("Mira", "You're counting them. I know that face. I see pages too, Kai. Mine are all the same page.", "quiet", [],
  "lower_town_snow | mira:sad closeup flags9")
L("Kai_inner", "Behind her, Duke Varn walked out of the gate. Taller than I remembered. Colder than I remembered. Four flags.", "tense",
  ["footsteps_slow"], "lower_town_snow | varn:calm flags4")
L("Varn", "Butler.", "cold", [], "lower_town_snow | varn:calm closeup flags4")
L("Kai", "Duke.", "serious", [], "lower_town_snow | kai:serious")
L("Varn", "Prince.", "cold", [], "lower_town_snow | varn:calm flags4")
L("Lucien", "Villain of chapter three hundred.", "smirk", [], "lower_town_snow | lucien:smirk flags3")
L("Kai_inner", "Silence. Long silence. The snow got embarrassed and fell more quietly.", "deadpan", ["wind"],
  "lower_town_snow | varn:calm closeup flags4")
L("Varn", "...Executioner of chapter three hundred. Welcome to Ashford. Don't touch anything.", "cold", [],
  "lower_town_snow | varn:smirk flags4")
L("Kai_inner", "And then Varn looked past all of us. At Elsa. And the most dangerous man in the North bowed his head.", "awed",
  [], "lower_town_snow | elsa:serious closeup flags4")
L("Varn", "Captain.", "quiet", [], "lower_town_snow | varn:calm closeup flags4")
L("Elsa", "Housekeeper.", "cold", [], "lower_town_snow | elsa:calm flags4")
L("Varn", "As you wish. The housekeeper's soldiers are waiting in the yard. They've been waiting ten years.", "quiet",
  [], "lower_town_snow | varn:calm flags4")

# ---------------------------------------------------------------------------
scene("s05_seventh", "Day 33: the Seventh Guard", "snow", "dark_pad")
L("Kai_inner", "In the yard stood twenty soldiers. Grey hair. Grey coats. Old scars. Every one of them had a seven tattooed on the wrist.", "awed",
  ["wind", "footsteps"], "north_camp | crowd_silhouettes")
L("Kai_inner", "When Elsa walked in, twenty right hands hit twenty chests at the same time. It sounded like one heartbeat.", "awed",
  ["impact", "heartbeat"], "north_camp | elsa:shock closeup flags4")
L("Bram", "Seventh Guard, present. Twenty of twenty-one. Captain, you're late.", "serious", [],
  "north_camp | bram:calm flags2")
L("Elsa", "Bram. You got old.", "dry", [], "north_camp | elsa:calm flags4")
L("Bram", "You got an apron.", "dry", [], "north_camp | bram:smirk closeup flags2")
L("Kai_inner", "And then Elsa did something I had never seen her do. She laughed. A short, rusty laugh, like a door that hadn't been opened in a decade.", "warm",
  [], "north_camp | elsa:smile closeup flags4")
L("Bram", "We heard you were cleaning silver for a duke's son. We had a bet. I said you'd come back when the North fell. I won four silver.", "smirk",
  [], "north_camp | bram:smirk flags2")
L("Elsa", "I'm a housekeeper, Bram. I'm not your captain anymore.", "cold", [], "north_camp | elsa:serious closeup flags4")
L("Bram", "Then keep the house, Captain. The North is our house. And something is trying to get in.", "serious",
  ["wolf_howl"], "north_camp | bram:calm closeup flags2")
L("Kai_inner", "That night, Varn showed us the wall. And beyond it, standing in the white, the thing that was trying to get in.", "dread",
  ["wind", "sub_drop"], "lower_town_snow | varn:serious flags4")
L("Kai_inner", "Hollows. Not one. Not ten. Hundreds. Standing in rows like soldiers waiting for their chapter to start.", "dread",
  ["heartbeat_fast"], "lower_town_snow | crowd_silhouettes | red_light")
L("Varn", "They arrived nine days ago. They don't attack. Every night, they come one step closer. Every night, one of my men forgets his own name.", "cold",
  [], "lower_town_snow | varn:serious closeup flags4")
L("Kai_inner", "Varn spread a map over the battlements. Ashford in the middle. A red circle around it. The circle was getting smaller every night.", "tense",
  ["paper_rustle"], "map_north")
L("Varn", "Fire holds them. Fire doesn't kill them. In nine days, I have burned the same Hollow four times. It thanks me every time.", "cold",
  [], "lower_town_snow | varn:angry closeup flags4")
L("Kai", "It thanks you?", "shock", [], "lower_town_snow | kai:shock closeup")
L("Varn", "Politely. That's what I hate most.", "cold", [], "lower_town_snow | varn:calm flags4")
L("Kai_inner", "Nightmare rules. Chapters arrive early. In the book, the winter siege was on day sixty. It was coming on day forty.", "dread",
  ["ui_tick"], "lower_town_snow | ui:event red")
L("System", "Event detected. Chapter two hundred and ninety-seven. Arriving in seven days.", "cold", ["system_chime", "glitch"],
  "lower_town_snow | ui:event red")
L("Kai_inner", "Seven days. Level nineteen. And a little girl in a tower with nine reasons to die.", "determined",
  [], "kai:determined closeup | rim_light")

# ---------------------------------------------------------------------------
scene("s06_soup", "Day 34: the duke's soup", "manor_night", "light_ostinato")
L("Kai_inner", "Day thirty-four. My plan was simple. Take down Varn's flags first. He was the strongest piece on the board. And the easiest to read.", "calm",
  ["paper_rustle"], "north_camp | kai:serious")
L("Kai_inner", "Varn's first flag was chapter three hundred, the execution. His second was the siege. His third was a bad wound in the winter.", "thoughtful",
  [], "north_camp | varn:calm flags4")
L("Kai_inner", "His fourth flag only appeared at dinner. When he served the soup.", "dread", ["sub_drop"],
  "dining_hall | varn:calm flags4 | cup")
L("Kai_inner", "Varn had made the soup himself. Like last time. It was grey. It was bubbling, which it shouldn't have been, because it was off the fire.", "deadpan",
  ["humming"], "dining_hall | kai:shock closeup")
L("Mira", "Brother makes soup when he's worried. He's very worried this week. Please say it's good.", "smile",
  [], "dining_hall | mira:smile flags9")
L("Kai_inner", "And over his head, the fourth flag twitched. Toward the pot. One of the four ways the North's great villain could die was his own cooking.", "deadpan",
  ["comedic_sting"], "dining_hall | varn:calm closeup flags4")
L("Kai", "Duke. Have you ever let someone else make the soup?", "serious", [], "dining_hall | kai:serious closeup")
L("Varn", "No. A duke doesn't ask for help.", "cold", [], "dining_hall | varn:angry flags4")
L("Kai", "That's not in the rules. I checked. I've read your whole book. Twice.", "deadpan", [], "dining_hall | kai:deadpan")
L("Kai_inner", "So the next morning, the most feared man in the North stood in his own kitchen. In an apron. Elsa was teaching him to cut an onion.", "smirk",
  ["cutlery", "blade_swing"], "kitchen | elsa:serious flags4")
L("Elsa", "Not like a sword. Like an onion. It has not insulted your family.", "dry", [], "kitchen | elsa:calm closeup flags4")
L("Varn", "It is making me cry. That is an insult.", "cold", [], "kitchen | varn:angry closeup flags4")
L("Kai_inner", "By noon, there was soup. Real soup. It smelled like carrots and someone trying. Mira ate three bowls and cried a little, and said it was the onions.", "warm",
  ["cutlery"], "dining_hall | mira:smile closeup flags9")
L("Kai_inner", "Over Varn's head, the fourth flag curled up like a burned page. And fell.", "awed", ["ui_tick_down", "magic_hum"],
  "dining_hall | varn:smirk flags3 | gold_light")
L("System", "Death flag removed. Duke Varn. Four to three.", "cold", ["system_chime"], "dining_hall | ui:flags 3")
L("System", "Level up. Level twenty. For soup.", "cold", ["system_chime", "magic_flare"], "dining_hall | ui:level 20")
L("Varn", "...Butler. Tell no one about the apron.", "threat", [], "dining_hall | varn:calm closeup flags3")
L("Kai", "Of course. Your secret's safe with the whole fortress. They were all watching.", "smirk", [],
  "dining_hall | kai:smirk closeup")

# ---------------------------------------------------------------------------
scene("s06b_sword", "Day 34: the teacup grip", "snow", "light_ostinato")
L("Kai_inner", "That afternoon, Varn decided I was a disgrace to the North. He said it to my face. Then he handed me a sword.", "deadpan",
  ["blade_draw"], "north_camp | varn:calm flags3")
L("Varn", "You hold a sword like a teacup, butler.", "cold", [], "north_camp | varn:calm closeup flags3")
L("Kai", "I hold everything like a teacup. It's a professional injury.", "deadpan", [], "north_camp | kai:deadpan closeup")
L("Varn", "In the North, the snow doesn't care about your profession. Feet wider. Shoulders down. Breathe out when you strike, not when you're scared.", "command",
  ["blade_swing"], "north_camp | varn:serious flags3")
L("Kai_inner", "I breathed out when I was scared. Which was all the time. So technically, I was striking all the time. Varn did not accept this logic.", "deadpan",
  ["blade_swing", "impact_soft"], "north_camp | kai:pain")
L("Kai_inner", "Two hours later, I could hold the sword like a slightly heavier teacup. Varn called it progress. Then he called it disgusting. Then he gave me his old gloves.", "warm",
  [], "north_camp | varn:smirk closeup flags3")
L("Varn", "My father gave me those. He also told me I was a disgrace. It's a family tradition. Don't lose them.", "quiet",
  [], "north_camp | varn:calm closeup flags3")
L("System", "Bond with Varn deepened. The villain now trusts you with his gloves.", "cold", ["system_chime"],
  "north_camp | ui:bond varn")
L("Kai_inner", "Mira watched from the wall, eating snow, which she was not supposed to do. She gave me a nine out of ten. Her brother got a four, for being mean.", "smirk",
  [], "lower_town_snow | mira:smile flags9")

# ---------------------------------------------------------------------------
scene("s06c_snow", "Day 34: the war on the wall", "snow", "light_ostinato")
L("Kai_inner", "That evening, Mira declared war. On everyone. With snow.", "smirk", ["whoosh", "impact_soft"],
  "lower_town_snow | mira:smile flags9 | speed_lines")
L("Kai_inner", "Aria treated it like a real siege. She built a wall, assigned ranks, and hit Lucien in the ear from forty feet away.", "smirk",
  ["impact_soft", "comedic_sting"], "lower_town_snow | aria:smirk flags1")
L("Lucien", "I am the crown prince of this kingdom!", "shout", [], "lower_town_snow | lucien:shout closeup flags3")
L("Aria", "And I am the crown prince's sword. Which means I'm allowed to practise on you.", "smirk", ["whoosh"],
  "lower_town_snow | aria:smirk closeup flags1")
L("Kai_inner", "Varn watched from the gate with his arms crossed. He did not join. He did not smile. A snowball hit him in the back of the head. He turned around slowly.", "deadpan",
  ["impact_soft"], "lower_town_snow | varn:calm closeup flags3")
L("Kai_inner", "It was Elsa. Elsa, holding a second snowball. Elsa, who never plays. The whole fortress held its breath.", "tense",
  ["heartbeat"], "lower_town_snow | elsa:smirk closeup flags4")
L("Kai_inner", "Then the Duke of the North picked up a handful of snow, and the war got very, very serious.", "smirk",
  ["whoosh", "impact", "comedic_sting"], "lower_town_snow | varn:smirk flags3 | speed_lines")
L("Kai_inner", "Mira laughed until she fell over. Nine flags over her head, and she laughed like none of them were real. I tried to remember the sound. In case I needed it later.", "warm",
  [], "lower_town_snow | mira:smile closeup flags9")
