# UNWRITTEN Ep. 15 — part 2 (days 98–101: Hana, the prince, the white, the tear, the last sentence, the card, coffee). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s07_hana", "Night 98: two coffees", "manor_night", "resolve")
L("Kai_inner", "Night ninety-eight. The roof. Two coffees. One for drinking, one for putting out fires. The sky above us was very bright for midnight.", "quiet",
  ["wind"], "sky_tear_night | seren:calm closeup")
L("Kai", "You could go too, you know. Your mum's soup. Being invisible. You said you missed it.", "quiet",
  [], "sky_tear_night | kai:calm closeup flags1")
L("Seren", "I do. Every day. But my mum's soup has never once proposed to me. Here, the soup is the only thing that hasn't.", "smirk",
  [], "sky_tear_night | seren:smirk closeup")
L("Seren", "I'm staying, Kai. I made that choice on day one. I just didn't say it out loud, in case the book was listening.", "warm",
  [], "sky_tear_night | seren:warm closeup | gold_light")
L("Kai", "And the two words? On the back of the page. You never showed me.", "quiet", [], "sky_tear_night | kai:calm closeup flags1")
L("Seren", "Not yet. They're true. But I'm still scared of what they'll do to you. When it's time, you'll know.", "quiet",
  [], "sky_tear_night | seren:sad closeup")
L("Kai_inner", "Then she drank both coffees. Including the one for fires. She said she'd deal with the fires herself.", "warm",
  ["cup", "comedic_sting"], "sky_tear_night | seren:smirk closeup")

# ---------------------------------------------------------------------------
scene("s08_lucien", "Day 99: the prince asks a question", "manor_day", "dark_pad")
L("Kai_inner", "Day ninety-nine. Lucien found me in the study, which was strange, because Lucien avoids the study like it owes him money.", "calm",
  ["door_creak"], "study | lucien:serious closeup")
L("Lucien", "What happens to us? After chapter three ninety-nine. In the book. What does she write?", "serious",
  [], "study | lucien:serious closeup")
L("Kai", "Nothing. That's the problem. She stopped. Two years ago. No last chapter. No goodbye. Just a cursor.", "quiet",
  [], "study | kai:sad closeup flags1")
L("Lucien", "Then you write it. You're the one who keeps saying it's who does what. Write us a chapter four hundred.", "determined",
  [], "study | lucien:determined closeup")
L("Kai", "With one sentence? Lucien, the world doesn't fit in one sentence.", "angry", [], "study | kai:angry closeup flags1")
L("Lucien", "Mine did. Lucien goes alone. One sentence, and it nearly killed me. Don't tell me sentences are too small.", "serious",
  [], "study | lucien:serious closeup")
L("Kai_inner", "Then he did the thing he does when he's about to be honest. He looked out of the window, so I couldn't see his face.", "quiet",
  [], "study | lucien:sad closeup")
L("Lucien", "And if you go. I'll write to you every day. I just don't know what address you put on a letter to another world.", "sad",
  [], "study | lucien:sad closeup")
L("Lucien", "Coffee or tea, Kai. You never answered properly. I'd like to know before you go.", "quiet",
  [], "study | lucien:calm closeup")
L("System", "World collapse in one day.", "cold", ["system_chime"], "study | ui:collapse 1")

# ---------------------------------------------------------------------------
scene("s08b_dinner", "Night 99: the last dinner", "manor_night", "light_ostinato")
L("Kai_inner", "Night ninety-nine. Elsa announced a dinner. Not a goodbye dinner. She was very clear about that. Just a dinner, with every candle in the house.", "warm",
  ["cutlery", "fire_crackle"], "great_hall | elsa:serious closeup | gold_light")
L("Elsa", "Nobody says the word last at my table. If you say last, you wash up. I'm looking at you, Your Highness.", "dry",
  [], "great_hall | elsa:deadpan closeup")
L("Lucien", "I wasn't going to say last. I was going to say final. It's a different word. Legally.", "smirk",
  [], "great_hall | lucien:smirk closeup")
L("Elsa", "Wash up.", "cold", ["comedic_sting"], "great_hall | elsa:angry closeup")
L("Kai_inner", "Hal and Rook played cards. Hal lost. On purpose. Rook saw. Neither of them said a thing. That's how you know it's love in this house.", "warm",
  ["cards"], "great_hall | hal:smile closeup")
L("Kai_inner", "Corvin made a toast. It was eleven minutes long. Around minute six, Pip fell asleep in the soup. Nobody woke her.", "smirk",
  ["cup"], "great_hall | corvin:smile closeup")
L("Corvin", "To the boy who read us. And to the girl who stayed. And to whoever is writing this down. Please, write it kindly.", "warm",
  ["cup"], "great_hall | corvin:calm closeup | gold_light")
L("Kai_inner", "Then the door opened, and Vesper walked in. Vesper doesn't come to dinners. Vesper doesn't come upstairs.", "tense",
  ["door_creak"], "great_hall | vesper:serious closeup")
L("Vesper", "Don't look so pleased. I'm here for the bread. And to tell you the quill has one sentence, boy. Not one and a half. Spend it like money.", "dry",
  [], "great_hall | vesper:smirk closeup")
L("Kai_inner", "She took three rolls and sat next to Hal. Hal lost at cards again. On purpose again. Vesper saw. She smiled. I didn't know she could.", "warm",
  ["cards"], "great_hall | vesper:smile closeup | gold_light")
L("Kai_inner", "I looked around the table. Every face. Every candle. I tried to remember all of it. Just in case I didn't get to read it twice.", "quiet",
  ["fire_crackle"], "great_hall | kai:warm closeup flags1 | gold_light")

# ---------------------------------------------------------------------------
scene("s09_erase", "Day 100: the white", "garden_day", "climax")
L("Kai_inner", "Day one hundred. The last page. It started at dawn, at the edge of the garden. A wave of white. Quiet. Like snow that eats things.", "dread",
  ["wind", "sub_drop"], "garden_erase | kai:shock closeup flags1 | red_light")
L("Kai_inner", "The hedge went first. Then the fountain. Then the gardener's shed, with the gardener's very surprised hat still inside.", "panic",
  ["paper_rustle", "crash"], "garden_erase | kai:panic closeup flags1 | speed_lines")
L("Corvin", "Barrier! Everyone behind me! I believe I said this last week. It's still true!", "shout",
  ["magic_flare"], "garden_erase | corvin:determined closeup | gold_light")
L("Kai_inner", "Corvin's barrier held for eleven minutes. Then the white started coming through it. Not breaking it. Just forgetting it was there.", "dread",
  ["glitch"], "garden_erase | corvin:shock closeup | red_light")
L("Kai_inner", "And then Pip did the smartest thing anyone did all day. She took a pencil. A normal pencil. And wrote on the fountain.", "awed",
  ["quill"], "letter | text:This fountain is ours. / — Pip")
L("System", "Sentence verified. True. Object retained.", "cold", ["system_chime", "magic_flare"], "garden_erase | ui:exp")
L("Kai_inner", "The white went round it. It just went round it. Like water round a stone.", "awed",
  ["magic_hum"], "garden_erase | pip:smirk closeup | gold_light")
L("Kai", "Small sentences! True ones! Everybody, write on everything you love!", "shout",
  [], "garden_erase | kai:determined closeup flags1 | speed_lines")
L("Kai_inner", "So the whole house went to war with pencils. Hal wrote on the training yard. This yard has heard every complaint. Keep it.", "determined",
  ["quill", "blade_swing"], "training_yard | hal:determined closeup | speed_lines")
L("Kai_inner", "Elsa wrote on the kitchen door. A kitchen with a lit fire is not finished. And then she lit the fire, just to be sure.", "smirk",
  ["fire_crackle", "quill"], "kitchen | elsa:determined closeup | gold_light")
L("Kai_inner", "Rook wrote on the deck of cards. Pip wrote on the goat. The goat ate the pencil. The sentence held anyway.", "smirk",
  ["cards", "comedic_sting"], "garden_erase | rook:smirk closeup")
L("Kai_inner", "Vesper came up from the Archive with her notebook and wrote one sentence on the manor gate. She wouldn't let me read it.", "quiet",
  ["quill"], "manor_dawn | vesper:serious closeup")
L("Vesper", "The one who keeps the book doesn't get to be in it, boy. But she's allowed to keep the door.", "dry",
  [], "manor_dawn | vesper:smirk closeup")
L("Kai_inner", "By sunset, the world was a white page with a manor in the middle. Every brick in it held together by somebody's handwriting.", "awed",
  ["wind", "riser_short"], "sky_tear | kai:awed closeup flags1 | gold_light")
L("System", "Objects retained: four thousand and six. World collapse: postponed to midnight.", "cold",
  ["system_chime"], "sky_tear | ui:timer 6 midnight")
L("Kai_inner", "We'd saved the house. But you can't write a sentence on tomorrow. Tomorrow isn't an object. Or I thought it wasn't.", "thoughtful",
  [], "sky_tear | kai:serious closeup flags1")

# ---------------------------------------------------------------------------
scene("s10_roof", "Day 100, 23:50: the tear", "manor_night", "tension_pulse")
L("Kai_inner", "Eleven fifty. Everyone on the roof. The tear was wide open now, and on the other side, I could see her room.", "awed",
  ["wind", "magic_hum"], "sky_tear_night | kai:shock closeup flags1")
L("Kai_inner", "A small flat. Rain on the window. A cold cup of tea. And a woman asleep at the desk, wrapped in two blankets.", "quiet",
  ["wind"], "author_room")
L("Seren", "That's her. That's the Author. She fell asleep in the middle of chapter four hundred. She's been asleep for two years.", "awed",
  [], "sky_tear_night | seren:shock closeup")
L("Cassius", "Isn't it sad? All of this, waiting on a tired woman and a laptop. Come on, butler. Door's closing.", "smirk",
  ["footsteps"], "sky_tear_night | cassius:smirk closeup")
L("Kai_inner", "He stepped up to the edge of the tear. Then he stopped and looked back at the manor. Just for a second. I don't think he meant me to see it.", "quiet",
  [], "sky_tear_night | cassius:calm closeup")
L("Cassius", "I'm going home, Kai. Somebody has to read the next part from the outside. Don't be a hero. It's a terrible job.", "cold",
  ["whoosh", "magic_flare"], "sky_tear_night | cassius:serious closeup | gold_light")
L("Kai_inner", "And he was gone. Through the page. Like he'd never been in the book at all.", "quiet",
  ["whoosh", "sub_drop"], "sky_tear_night | kai:shock closeup flags1")
L("System", "Reader: departed. One reader remaining. Last chance to exit.", "cold",
  ["system_chime", "glitch"], "sky_tear_night | ui:timer 0.17 midnight")
