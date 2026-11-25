"""UNWRITTEN — Episode 2: "The Author Wants Me Deleted". Run to regenerate script.json + script.md.

Each line: {id, scene, speaker, text, emotion, sfx[], visual}
speakers: Kai, Kai_inner, Lucien, Varn, Elsa, Editor (Tobias), Mira, System,
          none (silent beat: needs "dur", used for the series logo)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = "UNWRITTEN"
EPISODE = 2
TITLE = "The Author Wants Me Deleted"
SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music, "lines": []})


def L(speaker, text, emotion="neutral", sfx=None, visual="", **kw):
    SCENES[-1]["lines"].append({"speaker": speaker, "text": text, "emotion": emotion,
                                "sfx": sfx or [], "visual": visual, **kw})


# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: being erased", "archive", "tension_pulse")
L("System", "Character deletion in progress. Butler number two.", "glitch",
  ["system_chime", "glitch", "sub_drop"], "archive_red | kai:shock erasing | ui:deleting red")
L("Kai_inner", "Last time, the Author gave me three chapters to live.", "tense",
  ["heartbeat"], "archive_red | kai:shock erasing")
L("Kai_inner", "This time, I'm being erased one letter at a time.", "dread",
  ["silence", "impact"], "kai:closeup erasing | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "Okay. Let me back up. Again.", "dry", ["whoosh", "page_turn"],
  "page_turn | title:TWO DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_deadline", "A countdown nobody else can see", "manor_dawn", "dark_pad")
L("Kai_inner", "Quick recap, in case you're new. I read a web novel called Crown of Ash.", "dry",
  [], "book_cover | title:CROWN OF ASH")
L("Kai_inner", "I left a comment saying I could write it better. Then I woke up inside it.", "dry",
  ["keyboard"], "phone_comment")
L("Kai_inner", "As Butler number two. An extra who was supposed to die in chapter three.", "dry",
  [], "uniform_tag closeup")
L("Kai_inner", "I didn't die. I broke the plot instead. And then, the Author noticed me.", "tense",
  ["glitch"], "servant_room | ui:author noticed red")
L("Kai_inner", "Two days earlier, I was having the best morning of my second life.", "warm",
  ["birds"], "manor_dawn | kai:smirk")
L("Kai_inner", "Nobody died in the fire. My survival chance hit one hundred percent.", "warm",
  [], "manor_dawn | kai:calm | ui:survival 100% gold")
L("Kai_inner", "And my name tag finally said Kai. Not butler number two. Kai.", "warm",
  [], "name_tag | text:KAI")
L("Kai_inner", "Then I blinked, and one letter was gone.", "dread", ["glitch", "sub_drop"],
  "name_tag | text:KA")
L("Kai", "No. No, no. Don't you dare.", "panic", [], "servant_room | kai:shock")
L("System", "Message from the Author.", "cold", ["system_chime"], "servant_room | ui:author message")
L("System", "Unauthorized character detected. Deletion scheduled in seventy-two hours.", "cold",
  ["system_chime", "ui_tick_down"], "servant_room | ui:timer 72 red")
L("Kai", "Seventy-two hours? I just survived three chapters! Can I at least get a weekend?", "angry",
  ["comedic_sting"], "servant_room | kai:angry")
L("System", "Request denied.", "cold", ["system_chime"], "servant_room | ui:denied red")
L("Kai_inner", "Of course it was denied. The System has the customer service of a brick wall.", "deadpan",
  [], "servant_room | kai:deadpan")
L("Kai_inner", "Then smaller things started to go. My cup of tea, mid-sip. Gone.", "dread",
  ["glitch"], "servant_room | cup erasing")
L("Kai_inner", "My blanket turned into a pencil outline. My shoes forgot their color.", "dread",
  ["paper_rustle"], "servant_room | kai:shock erasing")
L("Kai_inner", "I was being deleted the way a writer deletes a paragraph. Slowly, then all at once.", "dread",
  ["sub_drop"], "book_page | crossed")
L("Kai", "Young master, listen. The Author is deleting me. In three days I'll—", "urgent", [],
  "corridor_day | kai:urgent | lucien:calm")
L("System", "Spoiler blocked.", "cold", ["system_chime", "censor_beep"], "ui:spoiler blocked red")
L("Lucien", "You'll what? You sneezed in the middle of the sentence.", "confused", [],
  "corridor_day | lucien:confused")
L("Kai_inner", "The same rule as before. I couldn't tell anyone what I knew. I had to show them.", "thoughtful",
  [], "corridor_day | kai:thoughtful")
L("Kai", "Young master, do you see a blue window? Right here. With a big countdown?", "urgent", [],
  "corridor_day | kai:urgent | ui:timer 70 red")
L("Lucien", "I see a wall. And a butler pointing at a wall.", "deadpan", [],
  "corridor_day | lucien:confused")
L("Kai_inner", "So the countdown was only for me. Like a horror movie, but with worse fonts.", "deadpan",
  ["comedic_sting"], "corridor_day | kai:deadpan")
L("Kai_inner", "Then I looked in the mirror, and my reflection was late.", "dread",
  ["heartbeat"], "mirror | kai:calm")
L("Kai_inner", "Half a second late. Like a video buffering.", "dread", ["glitch"],
  "mirror | kai:shock erasing")
L("Elsa", "Good morning... um.", "confused", ["footsteps"], "corridor_day | elsa:calm")
L("Elsa", "I'm sorry. Who are you again?", "confused", [], "corridor_day | elsa:confused closeup")
L("Kai_inner", "Elsa. The woman who interrogated me for three days. Who fought a fire beside me.", "sad",
  [], "corridor_day | kai:shock")
L("Kai", "It's me. Kai. You told me to start lessons at six. Sharp.", "urgent", [],
  "corridor_day | kai:urgent")
L("Elsa", "Kai. Of course. Kai. I don't know why I forgot.", "shaken", [],
  "corridor_day | elsa:shock")
L("System", "Name spoken by a named character. Deletion delayed: six hours.", "cold",
  ["system_chime", "ui_tick"], "corridor_day | ui:timer 78 cyan")
L("Kai_inner", "Wait. That's a rule. When someone says my name, I get more time.", "thoughtful",
  [], "corridor_day | kai:thoughtful")
L("Kai_inner", "I just had to make the most important people in this book say Kai. A lot.", "smirk",
  [], "corridor_day | kai:smirk")
L("Kai_inner", "How hard could that be?", "smirk", ["comedic_sting"], "corridor_day | kai:smirk")

# ---------------------------------------------------------------------------
scene("s03_names", "Operation: Say My Name", "garden_day", "light_ostinato")
L("Kai_inner", "Very hard. It turns out nobody says names in normal conversation.", "deadpan",
  [], "garden_day | kai:deadpan")
L("Kai", "Young master! Quick question. Who taught you mana control?", "smirk", [],
  "garden_day | kai:smirk | lucien:calm")
L("Lucien", "You did. Why are you smiling like that?", "confused", [],
  "garden_day | lucien:confused")
L("Kai", "And my name is?", "smirk", [], "garden_day | kai:smirk closeup")
L("Lucien", "...Kai? Are you feeling okay?", "confused", [],
  "garden_day | lucien:confused closeup")
L("System", "Name spoken by the main character. Deletion delayed: twelve hours.", "cold",
  ["system_chime", "ui_tick"], "garden_day | ui:timer 90 cyan")
L("Kai_inner", "Twelve hours! The main character's voice was worth double.", "smirk", [],
  "garden_day | kai:smirk")
L("Kai_inner", "So I tested the rule like a scientist. A very desperate scientist.", "smirk", [],
  "garden_day | kai:smirk")
L("Kai", "Excuse me, sir. Could you say Kai? Just once. For science.", "nervous", [],
  "manor_gate_day | kai:nervous | guard:calm")
L("Kai_inner", "The guard said it. Kai. Very politely. And the timer did not move at all.", "deadpan",
  [], "manor_gate_day | guard:calm | ui:timer 90 cyan")
L("System", "Background characters carry no narrative weight.", "cold", ["system_chime"],
  "ui:no weight")
L("Kai_inner", "Rude. Accurate, but rude. I used to be a background character.", "deadpan",
  ["comedic_sting"], "manor_gate_day | kai:deadpan")
L("Kai_inner", "Next I wrote my name on everything. Doors. Plates. The inside of my sleeve.", "smirk",
  ["quill"], "letter | text:KAI")
L("Kai_inner", "Every time, the ink faded in less than a minute. The page didn't want me either.", "sad",
  ["paper_rustle"], "letter | text_fade")
L("Elsa", "Is there a reason the young master keeps shouting your name in the corridors?", "suspicious",
  [], "corridor_day | elsa:suspicious")
L("Kai", "Team building exercise. Very modern.", "nervous", [], "corridor_day | kai:nervous")
L("Elsa", "Mm. Kai, you are the worst liar in this house.", "dry", [],
  "corridor_day | elsa:smirk closeup")
L("System", "Name spoken by a named character. Deletion delayed: six hours.", "cold",
  ["system_chime", "ui_tick"], "corridor_day | ui:timer 96 cyan")
L("Kai_inner", "So I asked him again at lunch. And at dinner. And in the hallway.", "deadpan",
  ["footsteps"], "montage_triptych")
L("Kai_inner", "I even taught him to say it with feeling. Kai! Kai? Kai...", "smirk", ["comedic_sting"],
  "garden_day | lucien:confused")
L("Lucien", "Kai. Kai! Yes, Kai. Is this a test? Why does it feel like a test?", "angry",
  ["comedic_sting"], "corridor_day | lucien:angry")
L("Kai_inner", "By sunset I had ninety-six hours. And a future emperor who thought I was losing my mind.", "warm",
  [], "garden_night | kai:smirk | ui:timer 96 cyan")
L("Kai_inner", "Then the numbers started going down. Fast.", "dread", ["ui_tick_down", "sub_drop"],
  "garden_night | ui:timer 61 red")
L("System", "Editorial correction applied. Name usage revoked.", "glitch",
  ["system_chime", "glitch"], "garden_night | ui:revoked red")
L("Kai", "Revoked? Who revokes a name?", "shock", [], "garden_night | kai:shock")
L("Kai_inner", "Someone who edits. Someone who has done it before.", "dread", ["heartbeat"],
  "garden_night | kai:tense")
L("Kai_inner", "And I knew exactly one person in this book who could open locked doors from the inside.", "dread",
  ["door_creak"], "cellar_door | lock")
L("Kai_inner", "That night, there was something on my pillow. A single mark, in red ink.", "dread",
  ["heartbeat"], "servant_room | red_mark")
L("Kai_inner", "Every writer knows that symbol. A loop with a line through it. It means: delete.", "dread",
  ["sub_drop"], "red_mark closeup")

# ---------------------------------------------------------------------------
scene("s04_editor", "The Editor", "manor_night", "investigation")
L("Kai_inner", "He was waiting for me in the manor library. Of course it was a library.", "tense",
  ["footsteps_slow"], "library | editor:smile")
L("Editor", "Hello, Kai. Or should I say, hello, typo.", "calm", [],
  "library | editor:smile closeup")
L("Kai", "Tobias. You were never a footman, were you?", "serious", [],
  "library | kai:serious")
L("Editor", "Tobias was a draft. I'm the Editor. The Author writes. I fix mistakes.", "calm",
  ["quill"], "library | editor:calm | red_ink")
L("Editor", "And you are the biggest mistake this book has ever had.", "threat", [],
  "library | editor:angry closeup")
L("Kai", "Funny. The readers seemed to like the new version.", "smirk", [],
  "library | kai:smirk")
L("Editor", "Readers don't decide what's canon. We do.", "cold", ["sub_drop"],
  "library | editor:calm")
L("Editor", "This book was abandoned for six years. Chapter after chapter, nobody finished it.", "calm",
  [], "library | editor:calm")
L("Editor", "Messy stories never get finished. I keep it clean. I keep it on track.", "cold",
  [], "library | editor:closeup")
L("Kai", "On track to burn twelve servants alive? That's a strange definition of clean.", "angry",
  [], "library | kai:angry")
L("Editor", "So here is a generous offer. Walk out of the story quietly, and I send you home.", "calm",
  [], "library | editor:smile")
L("Editor", "Your bed. Your phone. Your comment section. As if none of this happened.", "calm",
  ["keyboard"], "phone_comment")
L("Kai_inner", "Home. For one second, I wanted it so badly my chest hurt.", "sad", [],
  "kai:closeup")
L("Kai", "And Lucien? Elsa? The twelve servants from the fire?", "serious", [],
  "library | kai:serious")
L("Editor", "Returned to the original draft. The fire happens. Everyone burns. As written.", "cold",
  ["fire_crackle"], "flash_fire_memory | red_light")
L("Kai", "Then no deal.", "determined", ["impact"], "library | kai:determined | speed_lines")
L("Editor", "You'd trade your whole real life for a book that isn't even finished?", "shaken", [],
  "library | editor:shock")
L("Kai", "Unfinished books are the best kind. You still get to decide the ending.", "smirk", [],
  "library | kai:smirk closeup")
L("Editor", "Then I'll edit you out myself. Sixty hours, Kai. I'll be counting.", "threat",
  ["glitch", "whoosh"], "library | editor:fade in red ink")
L("Kai_inner", "And just like that, he was gone. Not out the door. Just gone, like a deleted sentence.", "dread",
  ["sub_drop"], "library | empty")
L("Kai_inner", "But he made one mistake. Editors always do.", "thoughtful", [],
  "library | kai:thoughtful")
L("Kai_inner", "He couldn't touch me while Lucien was looking. He waited until I was alone.", "thoughtful",
  [], "evidence_board | clue watch")
L("Kai_inner", "Rule two. The Editor can't change a scene that a named character is watching.", "determined",
  ["riser_short"], "evidence_board | clue watched")
L("Kai_inner", "So I needed witnesses. Every minute. For sixty hours.", "smirk", [],
  "corridor_night | kai:smirk")
L("Elsa", "You want me to stare at you. All night.", "deadpan", [],
  "elsa_office | elsa:suspicious")
L("Kai", "Professionally. With great dignity.", "nervous", [], "elsa_office | kai:nervous")
L("Elsa", "I have watched you for three days already. What's one more night?", "dry", [],
  "elsa_office | elsa:smirk")
L("Kai_inner", "Elsa watched from midnight to six. Lucien took the morning, with a very serious face.", "warm",
  ["clock"], "split_panel | kai:calm | elsa:calm")
L("Kai_inner", "Around four in the morning, the future emperor of the realm fell asleep on a chair.", "deadpan",
  ["clock"], "servant_room | lucien:calm sleep")
L("Kai_inner", "And my fingers began to disappear.", "dread", ["glitch", "sub_drop"], "kai_hands | erasing")
L("Elsa", "Young master! Wake up! Look at him!", "urgent", ["impact_soft"],
  "servant_room | elsa:urgent")
L("Lucien", "I'm up! I'm watching! Kai, I'm watching!", "panic", [],
  "servant_room | lucien:shock")
L("Kai_inner", "My fingers came back. A little paler than before.", "quiet", [], "kai_hands")
L("Kai_inner", "It was the strangest, safest night of my life.", "warm", [],
  "servant_room | kai:calm")

# ---------------------------------------------------------------------------
scene("s05_mira", "The lie the Editor wrote", "manor_night", "investigation")
L("Kai_inner", "Then, on the second day, Duke Varn came back.", "dread",
  ["footsteps_slow", "sub_drop"], "manor_gate_night | varn:silhouette")
L("Varn", "Butler. You told me my sister was alive in the north tower.", "threat", [],
  "great_hall | varn:closeup red eyes")
L("Varn", "I tore that tower apart, stone by stone. It is empty. It was always empty.", "threat",
  ["impact"], "flashback_north | snow")
L("Varn", "She was afraid of thunder. Every storm, she hid inside my cloak until it passed.", "quiet",
  ["wind"], "flashback_north | snow | memory")
L("Varn", "Do you know what it is to hope for a week, and find an empty room?", "shaken", [],
  "great_hall | varn:closeup")
L("Kai_inner", "For the first time, the villain didn't look scary. He looked tired.", "quiet", [],
  "great_hall | varn:calm")
L("Kai_inner", "That was impossible. Chapter two hundred ninety-seven. I'd read it ten times.", "panic",
  [], "great_hall | kai:shock")
L("Kai_inner", "Unless someone had changed chapter two hundred ninety-seven.", "dread",
  ["glitch", "heartbeat"], "book_page | red_ink")
L("Varn", "I spared this house because of your words. Lie to me again, and I burn it twice.", "threat",
  ["blade_draw"], "great_hall | varn:angry | blade")
L("Kai_inner", "Behind him, twelve soldiers in black armor. The same ones who should have burned this manor.", "dread",
  ["footsteps_slow"], "great_hall | crowd_silhouettes")
L("Elsa", "Not one step closer, my lord. Not in this house.", "threat", ["blade_draw"],
  "great_hall | elsa:angry")
L("Lucien", "He isn't lying. Kai doesn't lie about things that matter.", "determined",
  [], "great_hall | lucien:determined")
L("System", "Name spoken by the main character. Deletion delayed: twelve hours.", "cold",
  ["system_chime", "ui_tick"], "great_hall | ui:timer 44 cyan")
L("Kai_inner", "Thank you, Lucien. Best timing in history.", "warm", [], "great_hall | kai:smirk")
L("Kai", "Give me one night, Duke. If I can't show you the truth by dawn, you can do whatever you want.", "serious",
  [], "great_hall | kai:serious closeup")
L("Varn", "Until dawn. Then I stop being patient.", "cold", ["footsteps_slow"],
  "great_hall | varn:calm")
L("Lucien", "Kai. If something happens to you tonight... what do I do?", "quiet", [],
  "garden_night | lucien:sad")
L("Kai", "Keep training. Keep the servants close. And never trust a footman who knows too much.", "warm",
  [], "garden_night | kai:calm")
L("Lucien", "That's not funny.", "sad", [], "garden_night | lucien:sad closeup")
L("Kai", "It's a little funny.", "warm", [], "garden_night | kai:smirk")
L("Kai_inner", "He didn't laugh. But he didn't look away from me either. Not once.", "warm",
  [], "garden_night | lucien:calm | kai:calm")
L("Kai_inner", "Where do you look for a page someone erased?", "thoughtful", [],
  "library | kai:thoughtful")
L("Kai_inner", "First, I checked the obvious place. The manor library had a copy of every book in the kingdom.", "tense",
  ["footsteps"], "library | kai:tense")
L("Kai_inner", "Including one with a red leather cover. Crown of Ash. The book I was standing inside.", "awed",
  ["magic_hum"], "book_cover | title:CROWN OF ASH")
L("Elsa", "Why is there a book about this house, in this house?", "confused", [],
  "library | elsa:confused")
L("Kai", "Please don't think about it too hard. I've been trying not to for days.", "deadpan", [],
  "library | kai:deadpan")
L("Kai_inner", "Chapter two hundred ninety-seven. Mira died in the winter siege. The end.", "dread",
  ["paper_rustle"], "book_page | red_ink")
L("Kai_inner", "And when I touched the page, the ink came off on my fingers. Still wet.", "dread",
  ["sub_drop"], "kai_hands | red_ink")
L("Kai_inner", "Every web novel has them. Deleted scenes. Old drafts. Chapters the author regrets.", "thoughtful",
  [], "book_page | crossed")
L("Kai_inner", "And this manor had a library with a door that wasn't on any map in the book.", "tense",
  ["door_creak"], "library | secret_door")
L("Elsa", "That door has been locked for twenty years. Nobody has the key.", "serious",
  [], "library | elsa:serious")
L("Kai", "It isn't locked with a key. It's locked with a sentence.", "smirk", [],
  "library | kai:smirk")
L("Kai_inner", "Written on the door, in faded ink: Only a reader may enter.", "awed",
  ["magic_hum"], "library | door_text")
L("Kai", "Well. Finally a requirement I meet.", "smirk", ["magic_flare", "impact_soft"],
  "library | kai:smirk | light_beam")

# ---------------------------------------------------------------------------
scene("s06_archive", "The Archive of Drafts", "archive", "climax")
L("Kai_inner", "Behind the door was a room that couldn't fit inside the manor.", "awed",
  ["wind", "riser_short"], "archive | wide")
L("Kai_inner", "Shelves taller than towers. And pages falling like snow. Thousands of crossed-out pages.", "awed",
  ["paper_rustle"], "archive | pages")
L("Lucien", "Kai... this page has my name. I die here. And here. And here.", "fear", [],
  "archive | lucien:shock")
L("Kai", "Drafts, young master. Versions the Author threw away.", "calm", [],
  "archive | kai:calm")
L("Lucien", "In this one, I never wake my power. I just... hide. My whole life.", "sad", [],
  "archive | lucien:sad")
L("Kai", "That version is in the trash for a reason. You're not him anymore.", "warm", [],
  "archive | kai:calm")
L("Kai_inner", "Then I found a page with no name at all. Just a title. Butler number two.", "tense",
  ["paper_rustle"], "draft_page | text:BUTLER #2")
L("Kai_inner", "One line of dialogue. Aaagh. Crossed out. And in the margin, in different handwriting:", "awed",
  ["sub_drop"], "draft_page | crossed")
L("Kai_inner", "Kai. Keep?", "awed", ["silence", "magic_hum"], "draft_page | text:KAI - KEEP?")
L("Kai_inner", "The Editor wanted me gone. But the Author... the Author wasn't sure.", "thoughtful",
  [], "archive | kai:thoughtful")
L("Kai_inner", "We searched until our hands were black with ink. Then Elsa found it.", "tense",
  ["paper_rustle"], "archive | elsa:calm")
L("Elsa", "Mira of House Varn. The pages aren't burned. They're erased.", "shock", [],
  "draft_page | text:MIRA")
L("Kai_inner", "Mira was never kidnapped. The Editor had deleted her. One sentence at a time.", "dread",
  ["sub_drop"], "draft_page | erasing")
L("Kai_inner", "Just like he was deleting me.", "dread", ["heartbeat"], "kai:closeup erasing")
L("System", "Warning. Editorial presence detected.", "glitch", ["system_chime", "glitch"],
  "archive_red | ui:editor red")
L("Editor", "You found the trash bin. Clever little typo.", "threat", ["whoosh"],
  "archive_red | editor:smile")
L("Editor", "Let's start with the maid. Elsa was never here.", "cold", ["glitch"],
  "archive_red | editor:calm")
L("Kai_inner", "Elsa flickered. Like a candle in wind. Her outline began to blur.", "panic",
  ["glitch", "heartbeat_fast"], "archive_red | elsa:shock erasing")
L("Kai", "Elsa! Head Maid Elsa of Ashford! Look at me! Elsa!", "shout", ["impact"],
  "archive_red | kai:shout | speed_lines")
L("Kai_inner", "Her edges sharpened again. Names were anchors. And I was out of time to spend them.", "tense",
  [], "archive_red | elsa:shock")
L("Kai_inner", "Red ink began to rain from the shelves. Every drop erased a word.", "panic",
  ["glitch", "fire_crackle"], "archive_red | red_rain")
L("System", "Deletion accelerated. Time remaining: ten minutes.", "glitch",
  ["system_chime", "ui_tick_down", "sub_drop"], "archive_red | ui:timer 0.17 red")
L("Elsa", "Kai, your hands!", "panic", [], "archive_red | elsa:shock")
L("Kai_inner", "I couldn't see my fingers anymore. Just the outline. Like a sketch.", "dread",
  ["glitch"], "kai_hands | erasing")
L("Editor", "Close the book, Kai. It was a nice story. It just wasn't yours.", "calm", [],
  "archive_red | editor:calm closeup")
L("Kai_inner", "But I remembered the most important rule. The one every reader knows.", "determined",
  ["riser_long"], "kai:determined | rim_light cyan")
L("Kai_inner", "A story only exists when someone reads it.", "determined", ["silence"],
  "kai:closeup | rim_light cyan")
L("Kai", "Then let's read.", "shout", ["impact_big"], "archive_red | kai:shout | speed_lines | impact_frame")
L("Kai", "Mira of House Varn. Sixteen years old. Silver hair. Afraid of thunder. Loves her brother.", "determined",
  ["magic_hum"], "draft_page | glow")
L("Kai", "She did not vanish in the winter siege. She waits in the north, and she is real.", "determined",
  ["magic_flare"], "draft_page | glow")
L("Lucien", "She is real!", "shout", ["magic_flare"], "archive_red | lucien:shout | blue_flame")
L("Elsa", "She is real.", "determined", [], "archive_red | elsa:determined")
L("Kai_inner", "Three voices. Three named characters, reading the same page out loud.", "awed",
  ["riser_short"], "archive | light_beam")
L("Editor", "Stop. Stop reading!", "panic", ["glitch", "impact"], "archive_red | editor:shock")
L("System", "Canon conflict. Witness count: three. Edit rejected.", "glitch",
  ["system_chime", "impact_big"], "archive | ui:rejected cyan")
L("Editor", "Then I'll rewrite all three of you!", "shout", ["blade_swing", "glitch"],
  "archive_red | editor:angry | speed_lines")
L("Kai_inner", "He swung his quill like a sword. A line of red ink flew straight at Lucien.", "panic",
  ["whoosh"], "archive_red | red_rain")
L("Lucien", "Not this time!", "shout", ["magic_flare", "impact"],
  "archive_red | lucien:shout | flame_wall")
L("Kai_inner", "Blue fire met red ink. Three days of training, paying for itself again.", "awed",
  ["fire_roar"], "archive | blue_flame flame_wall")
L("Kai_inner", "The red ink froze in the air. Then it fell like ordinary rain. Harmless.", "awed",
  ["glass"], "archive | pages")
L("Editor", "This isn't over, reader. The Author is still watching.", "threat", ["sub_drop"],
  "archive | editor:fade in red ink")

# ---------------------------------------------------------------------------
scene("s07_named", "A name of my own", "manor_dawn", "resolve")
L("Kai_inner", "At dawn, a raven landed in the courtyard. It carried one line, in Duke Varn's handwriting.", "calm",
  ["raven", "birds"], "manor_dawn | raven")
L("Varn", "Found her.", "quiet", [], "flashback_north | snow")
L("Mira", "Brother? You came. You actually came.", "warm", [], "north_tower | mira:smile")
L("Varn", "I'm here, little thunder. I'm sorry it took me so long.", "quiet", [],
  "north_tower | varn:calm")
L("Mira", "It's storming outside. Can I hide in your cloak? Like before?", "warm", ["wind"],
  "north_tower | mira:smile closeup")
L("Kai_inner", "Somewhere in the north, a girl the story forgot was holding her brother's hand.", "warm",
  [], "flashback_north | snow")
L("Kai_inner", "Under the first line, the raven's letter had a second one.", "calm", ["paper_rustle"],
  "letter | varn_seal")
L("Varn", "House Varn owes a debt to the reader. I do not forget debts.", "cold", [],
  "varn_portrait")
L("Kai_inner", "Being owed a favor by the scariest man in the book. I could get used to this.", "smirk",
  [], "manor_dawn | kai:smirk")
L("System", "Deletion cancelled. Character status updated.", "cold", ["system_chime"],
  "manor_dawn | ui:cancelled cyan")
L("System", "Background extra, Butler number two. Is now: Kai. Named character.", "cold",
  ["system_chime", "ui_tick"], "manor_dawn | ui:named gold")
L("Kai_inner", "Named character. I had read thousands of chapters. That was my favorite line.", "warm",
  [], "manor_dawn | kai:calm")
L("Kai_inner", "I kept thinking about the note in the margin. Kai. Keep?", "thoughtful", [],
  "draft_page | text:KAI - KEEP?")
L("Kai_inner", "Somebody out there had read my comment. And somebody had decided to keep me.", "warm",
  [], "manor_dawn | wide sunrise")
L("Lucien", "So. Kai. Can I stop saying your name every five minutes now?", "dry", [],
  "manor_dawn | lucien:smile")
L("Kai", "Absolutely not. I've grown attached to it.", "smirk", ["comedic_sting"],
  "manor_dawn | kai:smirk")
L("Elsa", "Lessons. Six sharp. Both of you.", "dry", [], "manor_dawn | elsa:smirk")
L("Kai_inner", "For a moment, I thought about the deal. My bed. My phone. My old life.", "quiet",
  [], "bedroom | kai:calm")
L("Kai_inner", "Then Lucien threw a training sword at my head, and Elsa yelled at both of us.", "warm",
  ["impact_soft", "comedic_sting"], "garden_day | lucien:smile")
L("Kai_inner", "And I realized I didn't want to go home. Not yet. Not until the story was finished.", "warm",
  [], "garden_day | kai:smirk")
L("Kai_inner", "That night, a new window opened. Not blue. Not red. Gold.", "awed",
  ["magic_hum", "sub_drop"], "servant_room | gold_light")
L("System", "Comment from the Author.", "cold", ["system_chime", "glitch"],
  "servant_room | ui:author gold")
L("System", "You said you could write it better. Prove it.", "cold", ["impact_big"],
  "servant_room | ui:prove gold | impact_frame")
L("Kai_inner", "And on my desk, where there had been nothing, lay a quill. Still wet with ink.", "dread",
  ["heartbeat", "sub_drop"], "quill | glow")
L("System", "Author privileges granted: one percent.", "glitch", ["system_chime", "glitch", "impact_big"],
  "servant_room | ui:privileges gold")
L("Kai", "If you want to see what I write with it... you know what to do.", "smirk", ["whoosh"],
  "kai:smirk breaking fourth wall")


def build():
    lines, n = [], 0
    for sc in SCENES:
        for ln in sc["lines"]:
            n += 1
            lines.append({"id": f"L{n:03d}", "scene": sc["scene"], **ln})
    words = sum(len(re.findall(r"[A-Za-z0-9']+", l["text"])) for l in lines)
    over = [l["id"] for l in lines if len(l["text"].split()) > 20]
    data = {"series": SERIES, "episode": EPISODE, "title": TITLE,
            "full_title": f"{SERIES} · Ep. {EPISODE} — {TITLE}",
            "scenes": [{k: v for k, v in sc.items() if k != "lines"} for sc in SCENES],
            "lines": lines, "word_count": words}
    (HERE / "script.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    md = [f"# {data['full_title']}", "", f"Words: {words} · Lines: {len(lines)}", ""]
    for sc in SCENES:
        md += [f"## {sc['scene']} — {sc['title']}", ""]
        for l in [x for x in lines if x["scene"] == sc["scene"]]:
            if l["speaker"] == "none":
                md.append(f"- _[{l['visual']} — {l.get('dur', 0)} s]_")
                continue
            who = {"Kai_inner": "Kai (thinks)"}.get(l["speaker"], l["speaker"])
            md.append(f"- **{who}** _({l['emotion']})_: {l['text']}")
        md.append("")
    (HERE / "script.md").write_text("\n".join(md))
    print(f"lines={len(lines)} words={words} over20={over}")
    for sc in SCENES:
        w = sum(len(x["text"].split()) for x in sc["lines"])
        print(f"  {sc['scene']:<13} {w:4d} words  ~{w / 150:.1f} min")


if __name__ == "__main__":
    build()
