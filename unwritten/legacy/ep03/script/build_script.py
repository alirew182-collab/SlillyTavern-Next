"""UNWRITTEN — Episode 3: "One Percent Author". Run to regenerate script.json + script.md.

speakers: Kai, Kai_inner, Lucien, Elsa, Seren, Corvin, Dorian, Editor, System, none (silent beat)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = "UNWRITTEN"
EPISODE = 3
TITLE = "One Percent Author"
SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music, "lines": []})


def L(speaker, text, emotion="neutral", sfx=None, visual="", **kw):
    SCENES[-1]["lines"].append({"speaker": speaker, "text": text, "emotion": emotion,
                                "sfx": sfx or [], "visual": visual, **kw})


# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: the book is cracking", "archive", "tension_pulse")
L("System", "Warning. Plot integrity: twelve percent.", "glitch", ["system_chime", "glitch", "sub_drop"],
  "archive_gold | kai:shock | ui:integrity 12% red | cracks")
L("Kai_inner", "I had one percent of the Author's power. I used it to fix one small thing.", "tense",
  ["heartbeat"], "archive_gold | kai:shock | cracks")
L("Kai_inner", "And now the whole book is falling apart.", "dread", ["silence", "impact_big"],
  "kai:closeup | cracks | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "Let me back up. One week. One pen. Zero instructions.", "dry", ["whoosh", "page_turn"],
  "page_turn | title:ONE WEEK EARLIER")

# ---------------------------------------------------------------------------
scene("s02_pen", "The pen that writes reality", "manor_night", "dark_pad")
L("Kai_inner", "The morning after the archive, the quill was still on my desk. Still wet. Still warm.", "tense",
  ["heartbeat"], "quill | glow")
L("System", "Author privileges: one percent. Remaining ink: one hundred words.", "cold",
  ["system_chime"], "servant_room | ui:ink 100 gold")
L("Kai_inner", "One hundred words. A web novel chapter is three thousand. I had a tweet's worth of godhood.", "deadpan",
  [], "servant_room | kai:deadpan")
L("Kai_inner", "Every reader dreams of this. Fixing the plot holes. Saving the side characters. Deleting the love triangle.", "smirk",
  [], "servant_room | kai:smirk")
L("Kai_inner", "So I started small. Outside, it had been raining for three days.", "calm",
  ["wind"], "window_rain")
L("Kai", "Okay. Here goes nothing.", "nervous", ["quill"], "servant_room | kai:nervous")
L("Kai_inner", "I wrote four words on a blank page. It stopped raining.", "awed", ["quill"],
  "quill_write | text:It stopped raining.")
L("Kai_inner", "And outside my window, every single raindrop froze in the air. Then vanished.", "awed",
  ["magic_hum", "glass"], "window_clear")
L("System", "Edit accepted. Ink remaining: ninety-six words.", "cold", ["system_chime", "ui_tick_down"],
  "servant_room | ui:ink 96 gold")
L("Kai", "I just changed the weather. With a pen. I'm basically a weather god now.", "smirk",
  ["comedic_sting"], "servant_room | kai:smirk closeup")
L("Kai_inner", "Naturally, my next idea was the most reasonable one. Fix myself.", "smirk", [],
  "servant_room | kai:smirk")
L("Kai_inner", "I wrote: Kai has incredible mana, perfect hair, and abs.", "smirk", ["quill"],
  "quill_write | text:Kai has incredible mana.")
L("System", "Edit rejected. Authors may not edit themselves.", "cold", ["system_chime", "censor_beep"],
  "servant_room | ui:rejected red")
L("Kai", "Not even the abs?", "deadpan", ["comedic_sting"], "servant_room | kai:deadpan")
L("System", "Especially not the abs.", "cold", ["system_chime"], "servant_room | ui:rejected red")
L("Kai_inner", "For one perfect hour, I was the happiest extra in literary history.", "warm",
  [], "manor_dawn | kai:smirk")
L("Kai_inner", "Then the cook ran out of the kitchen, crying.", "shock", ["footsteps_run"],
  "kitchen | kai:shock")
L("Elsa", "She forgot her mother's bread recipe. Thirty years she's baked it. This morning, it was just gone.", "serious",
  [], "kitchen | elsa:serious")
L("Kai_inner", "Gone. The way four words can be gone.", "dread", ["sub_drop"], "kai:closeup")
L("Kai_inner", "I flipped to the back of the page. In red ink, someone had written a receipt.", "dread",
  ["paper_rustle"], "draft_page | text:RECEIPT")
L("Kai_inner", "Four words written. Four words erased. Taken from: Martha, the cook.", "dread",
  ["heartbeat"], "draft_page | text:RECEIPT crossed")
L("Kai_inner", "Every word I write has to be paid for. With a word somebody else loses.", "dread",
  ["silence", "impact"], "evidence_board | clue cost")
L("Kai", "That is the worst terms and conditions I have ever read.", "angry", [],
  "servant_room | kai:angry")
L("Kai_inner", "I wrote one more sentence that night. The bread recipe came back.", "quiet",
  ["quill"], "quill_write | text:Martha remembered.")
L("Kai_inner", "And somewhere in the manor, a stable boy forgot how to whistle.", "sad", [],
  "garden_night | kai:sad")
L("Kai_inner", "Rule one of the pen. There are no free edits. Only trades.", "determined", [],
  "evidence_board | clue cost")
L("Kai_inner", "I put the quill in a drawer. I promised myself I wouldn't use it again.", "quiet",
  [], "servant_room | kai:calm")
L("Kai_inner", "A raven arrived the same week. A letter from the north, in very careful handwriting.", "warm",
  ["raven"], "letter | varn_seal")
L("Kai_inner", "Thank you for my brother. He smiles now. It's terrifying. Love, Mira.", "warm",
  ["paper_rustle"], "letter | varn_seal")
L("Elsa", "A letter from House Varn. For a butler. I am not even going to ask.", "dry", [],
  "corridor_day | elsa:smirk")
L("Elsa", "But Kai. Whatever that pen is, I've seen your face when you look at it. Be careful.", "serious",
  [], "corridor_day | elsa:serious closeup")
L("Kai_inner", "That promise lasted three days.", "deadpan", ["comedic_sting"], "servant_room | kai:deadpan")

# ---------------------------------------------------------------------------
scene("s03_academy", "The Royal Academy arc", "garden_day", "light_ostinato")
L("Kai_inner", "In the original book, chapter four is where everything changes. The Academy arc.", "neutral",
  [], "book_page | glow")
L("Kai_inner", "Lucien leaves the manor for the Royal Academy. He meets his rival. He meets the heroine.", "neutral",
  [], "academy | wide")
L("Kai_inner", "And the butler stays home. Forever. Off-screen.", "deadpan", [],
  "manor_gate_day | kai:deadpan")
L("Lucien", "You're not coming? Who's going to tell me when I'm being stupid?", "sad", [],
  "manor_gate_day | lucien:sad")
L("Kai", "You'll find someone. Probably a rival with a tragic backstory.", "smirk", [],
  "manor_gate_day | kai:smirk")
L("Kai_inner", "He left at dawn. I lasted until lunch.", "deadpan", [], "manor_gate_day | empty")
L("Kai_inner", "Then I opened the drawer.", "tense", ["door_creak", "heartbeat"], "quill | glow")
L("Kai_inner", "Six words. The butler went with the young master.", "determined", ["quill"],
  "quill_write | text:The butler went with him.")
L("System", "Edit accepted. Ink remaining: eighty-seven words.", "cold", ["system_chime", "ui_tick_down"],
  "ui:ink 87 gold")
L("Kai_inner", "And I never found out who paid for those six words. I didn't want to know.", "quiet",
  [], "kai:closeup")
L("Lucien", "Kai? How are you on this carriage? You waved goodbye this morning!", "shock", [],
  "carriage | lucien:shock")
L("Kai", "I took a shortcut. Through the plot.", "smirk", [], "carriage | kai:smirk")
L("Lucien", "I'm not even going to pretend I understood that. I'm just glad you're here.", "smile",
  [], "carriage | lucien:smile")
L("Kai_inner", "The carriage ride took six hours. He talked for five of them. It was the best trip of my life.", "warm",
  ["wind"], "carriage | wide")
L("Kai_inner", "The Royal Academy looked exactly like the illustrations. Towers, banners, and very expensive fog.", "awed",
  ["birds", "wind"], "academy | banners")
L("Corvin", "Welcome, students. Some of you will become legends. Most of you will become footnotes.", "cold",
  [], "academy_hall | corvin:calm")
L("Kai_inner", "Headmaster Corvin. In the book, he gets three lines and a nice beard. I didn't trust either.", "dry",
  [], "academy_hall | corvin:smirk")
L("Corvin", "Remember the oldest law of this kingdom. Everything that happens has already been written.", "cold",
  [], "academy_hall | corvin:closeup")
L("Corvin", "By the Hand That Writes. Do not try to change your chapter. The Hand does not forgive typos.", "threat",
  ["sub_drop"], "academy_hall | corvin:calm")
L("Kai_inner", "Typos. There it was again. That word.", "dread", ["heartbeat"], "kai:closeup")
L("Corvin", "Your first history lesson. Three hundred years ago, a single typo appeared in the royal chronicle.", "cold",
  [], "academy_hall | corvin:calm")
L("Corvin", "One wrong letter. Peace became pierce. And by the next morning, the kingdom was at war.", "cold",
  ["sub_drop"], "academy_hall | corvin:closeup")
L("Dorian", "That's a children's story, Headmaster.", "smirk", [], "academy_hall | dorian:smirk")
L("Corvin", "So is every true story, Mister Hale. Until it happens to you.", "threat", [],
  "academy_hall | corvin:closeup")
L("Kai_inner", "The whole class laughed. I didn't. I had a pen in my sleeve that could do exactly that.", "dread",
  ["heartbeat"], "academy_hall | kai:tense")
L("Corvin", "Servants wait outside. Unless, of course, you can pass the entrance trial.", "cold", [],
  "academy_hall | corvin:closeup")
L("Kai_inner", "The entrance trial. A crystal that glows when you touch it. If you have mana.", "tense",
  [], "academy_hall | crystal")
L("Kai_inner", "I had exactly zero mana. And eighty-seven words.", "deadpan", [],
  "academy_hall | kai:nervous")
L("Dorian", "Look, a butler wants to play wizard. Go on. Touch it. We could use a laugh.", "smirk",
  [], "academy_hall | dorian:smirk")
L("Kai_inner", "Dorian of House Hale. Lucien's rival. In the book, he's a jerk for two hundred chapters.", "dry",
  [], "academy_hall | dorian:smirk")
L("Kai_inner", "I wrote under my sleeve. Three words. The crystal glows.", "determined", ["quill"],
  "quill_write | text:The crystal glows.")
L("Kai_inner", "The crystal did not glow.", "deadpan", ["silence"], "academy_hall | crystal")
L("Kai_inner", "It exploded.", "shock", ["impact_big", "glass"], "academy_hall | crystal explode | impact_frame")
L("Corvin", "Interesting. Very interesting.", "cold", [], "academy_hall | corvin:closeup")
L("Dorian", "That's... that's not possible. Butlers don't have mana!", "shock", [],
  "academy_hall | dorian:shock")
L("Kai", "Modern butlers do. Very competitive industry.", "smirk", ["comedic_sting"],
  "academy_hall | kai:smirk")
L("Kai_inner", "Everyone was laughing. Lucien was grinning so hard it looked painful.", "warm",
  [], "academy_hall | lucien:smile")
L("Corvin", "The butler is admitted. As an attendant-student. Uniform, dormitory, and detention, probably.", "dry",
  [], "academy_hall | corvin:calm")
L("Kai_inner", "Attendant-student. Not a background extra. Not off-screen. An actual seat in the Academy arc.", "warm",
  [], "academy_hall | kai:smirk")
L("Kai_inner", "And then, for no reason, I tried to remember my mother's face.", "quiet",
  [], "kai:closeup")
L("Kai_inner", "I could remember her voice. Her terrible jokes. The smell of her coffee.", "sad",
  [], "memory_photo")
L("Kai_inner", "But her face... was just a blank space. Like a page somebody erased.", "dread",
  ["sub_drop", "heartbeat"], "memory_photo | erasing")
L("Kai_inner", "Three words. The crystal glows. The price was paid by me.", "dread",
  ["silence"], "kai:closeup erasing")

# ---------------------------------------------------------------------------
scene("s04_seren", "The other reader", "garden_day", "investigation")
L("Kai_inner", "That night I couldn't sleep. So I walked the Academy gardens. And I wasn't alone.", "quiet",
  ["footsteps", "wind"], "garden_night | kai:calm")
L("Seren", "You're not supposed to be here. The butler stays home in chapter four.", "cold",
  [], "garden_night | seren:calm")
L("Kai_inner", "Princess Seren. The heroine of Crown of Ash. Smart, cold, and always three steps ahead.", "tense",
  [], "garden_night | seren:smirk")
L("Kai_inner", "And she had just said the words chapter four.", "dread", ["silence", "sub_drop"],
  "garden_night | kai:shock closeup")
L("Kai", "You read it. You've read Crown of Ash.", "shock", [], "garden_night | kai:shock")
L("Seren", "Twice. Then I died on a bus. Then I woke up here, two years ago, as her.", "serious",
  [], "garden_night | seren:serious")
L("Kai_inner", "Another reader. Another transmigrator. And she had been here two years longer than me.", "awed",
  [], "split_panel | kai:shock | seren:calm")
L("Kai", "Wait. Twice? You read the whole thing twice? Including that ending?", "shock", [],
  "garden_night | kai:shock")
L("Seren", "The ending was beautiful. Lucien gives up the crown. It's tragic. It's perfect.", "serious",
  [], "garden_night | seren:serious")
L("Kai", "It was the worst ending in web novel history! I literally left a comment about it!", "angry",
  ["comedic_sting"], "garden_night | kai:angry")
L("Seren", "Oh. You're that comment. Worst ending ever, I could write it better. Everyone hated that comment.", "dry",
  [], "garden_night | seren:smirk")
L("Kai", "I stand by it.", "deadpan", [], "garden_night | kai:deadpan")
L("Seren", "Prove you're a reader. What's the name of Lucien's horse in chapter eighty?", "serious", [],
  "garden_night | seren:serious")
L("Kai", "Trick question. He doesn't have a horse. He has a very angry goat named Duke.", "smirk", [],
  "garden_night | kai:smirk")
L("Seren", "...Okay. You're a reader.", "dry", ["comedic_sting"], "garden_night | seren:smirk")
L("Seren", "You want to know how I survived two years? I follow the script. Every line. Every scene.", "serious",
  [], "garden_night | seren:serious closeup")
L("Seren", "I know where the assassins wait. I know which tea is poisoned. Because I never change anything.", "cold",
  [], "garden_night | seren:calm")
L("Seren", "And then you came along and burned the script.", "angry", ["impact"],
  "garden_night | seren:angry")
L("Kai", "I saved twelve people from a fire. Sorry it ruined your spoilers.", "angry", [],
  "garden_night | kai:angry")
L("Seren", "You don't get it. My whole survival is knowing what happens next. Thanks to you, I don't anymore.", "angry",
  [], "garden_night | seren:angry closeup")
L("Kai_inner", "For the first time, I saw it from the other side. My changes weren't just saving people.", "thoughtful",
  [], "garden_night | kai:thoughtful")
L("Kai_inner", "They were taking away the only map she had.", "sad", [], "garden_night | seren:sad")
L("Kai", "What's your real name? Not the princess. You.", "quiet", [], "garden_night | kai:calm")
L("Seren", "Nobody has asked me that in two years.", "quiet", [], "garden_night | seren:sad closeup")
L("Seren", "Hana. My name was Hana.", "quiet", ["silence"], "garden_night | seren:calm")
L("Kai_inner", "Hana. I didn't know it yet, but that name would matter more than any spell in this book.", "quiet",
  [], "garden_night | kai:thoughtful")
L("Seren", "One more thing. The Editor came to me last month. He offered me a deal.", "serious",
  [], "garden_night | seren:serious")
L("Kai", "Let me guess. Go home, if you help him delete me.", "serious", [], "garden_night | kai:serious")
L("Seren", "I didn't say yes.", "quiet", [], "garden_night | seren:calm closeup")
L("Kai_inner", "She also didn't say no.", "dread", ["heartbeat"], "garden_night | kai:tense")
L("Kai_inner", "The next morning, Seren and I made a strange alliance. Not friends. Readers.", "calm",
  ["birds"], "academy | wide")
L("Kai_inner", "She showed me her notebook. Two years of the plot, written from memory. Every date. Every death.", "tense",
  ["paper_rustle"], "calendar")
L("Seren", "Red marks are deaths. Blue marks are things I can't change. Gold marks are where I almost died.", "serious",
  [], "calendar")
L("Kai", "There are a lot of gold marks.", "shock", [], "academy_hall | kai:shock")
L("Seren", "The heroine has a very stressful life.", "dry", ["comedic_sting"], "academy_hall | seren:smirk")
L("Seren", "Rule of the Academy arc. In chapter forty-one, there's a duel. A student falls from the tower.", "serious",
  [], "academy_hall | seren:serious")
L("Seren", "His name is Finn. He's fifteen. He dies. It's what makes Lucien take the war seriously.", "serious",
  [], "academy_hall | seren:closeup")
L("Kai", "Then we stop it.", "determined", [], "academy_hall | kai:determined")
L("Seren", "If Finn lives, Lucien never becomes the emperor this kingdom needs. Thousands die later. I've done the math.", "cold",
  [], "academy_hall | seren:angry")
L("Kai_inner", "And that was the worst part. She wasn't evil. She was a reader who'd done the math.", "quiet",
  [], "kai:closeup")

# ---------------------------------------------------------------------------
scene("s05_price", "Chapter forty-one", "manor_day", "tension_pulse")
L("Kai_inner", "I met Finn the next day. He was trying to polish his boots with a sock.", "warm",
  [], "academy_hall | finn:calm")
L("Finn", "Excuse me! You're the butler who exploded the crystal. Can you teach me to shine boots like a noble?", "smile",
  [], "academy_hall | finn:smile")
L("Kai", "Polishing. My one true skill. Sit down, kid.", "smirk", ["cutlery"], "academy_hall | kai:smirk")
L("Kai_inner", "He was fifteen. He laughed at all my jokes, even the bad ones. Especially the bad ones.", "warm",
  [], "academy_hall | finn:smile")
L("Finn", "When I graduate, I'm going to be a knight. My mom says I talk too much to be a knight.", "smile",
  [], "academy_hall | finn:smile closeup")
L("Kai_inner", "And I knew he had nine days left. Because I had read his last line.", "sad", ["silence"],
  "kai:closeup")
L("Kai_inner", "Chapter forty-one arrived on a Tuesday. Windy. Just like the book described.", "tense",
  ["wind", "heartbeat"], "academy | tower")
L("Kai_inner", "The duel was on the tower roof. Lucien against Dorian. And Finn was the second.", "tense",
  [], "tower_top | lucien:determined | dorian:angry")
L("Dorian", "Ready to lose, little lord?", "smirk", ["blade_draw"], "tower_top | dorian:smirk")
L("Lucien", "I've been training with someone very annoying. I'm ready for anything.", "smirk",
  [], "tower_top | lucien:smirk")
L("Kai_inner", "I knew the exact moment. Dorian's fire spell misses. The railing breaks. Finn falls.", "dread",
  ["riser_short"], "tower_top | railing")
L("Kai_inner", "Seren was standing behind me. She whispered just one word.", "tense",
  [], "tower_top | seren:serious")
L("Seren", "Don't.", "quiet", ["silence"], "tower_top | seren:closeup")
L("Kai_inner", "The spell missed. The railing cracked. Finn's foot slipped over the edge.", "panic",
  ["magic_flare", "crash"], "tower_top | railing break | speed_lines")
L("Kai", "Hold on!", "shout", ["impact"], "tower_top | kai:shout | speed_lines")
L("Kai_inner", "I didn't think about the math. I wrote. Five words. Finn caught the broken railing.", "panic",
  ["quill"], "quill_write | text:Finn caught the railing.")
L("Kai_inner", "And he did. He hung there, crying, alive, until Lucien pulled him up.", "relieved",
  [], "tower_top | lucien:shock")
L("System", "Edit accepted. Plot deviation: severe. Ink remaining: seventy-nine words.", "glitch",
  ["system_chime", "glitch"], "tower_top | ui:ink 79 red")
L("Kai_inner", "Five words. And this time, I watched who paid.", "dread", ["sub_drop"],
  "kai:closeup")
L("Lucien", "Kai... something's wrong. I can't feel it. The warmth. It's gone.", "fear",
  ["magic_hum"], "tower_top | lucien:shock")
L("Kai_inner", "He held out his hands. Nothing. Not even a spark.", "dread", ["silence"],
  "lucien_hands")
L("Kai_inner", "Five words. Taken from: Lucien. His flame.", "dread", ["heartbeat"],
  "draft_page | text:RECEIPT crossed")
L("Lucien", "You did this. Didn't you? I saw your sleeve. The pen.", "angry", [],
  "tower_top | lucien:angry closeup")
L("Kai", "I saved Finn. I didn't know it would take your power, I swear.", "urgent", [],
  "tower_top | kai:urgent")
L("Lucien", "How many times? How many times have you written my life without asking me?", "angry",
  [], "tower_top | lucien:angry")
L("Kai_inner", "I didn't have an answer. Because the honest answer was: since the day we met.", "sad",
  [], "kai:closeup")
L("Lucien", "Stay away from me, Kai. Just... stay away.", "sad", ["footsteps"],
  "tower_top | lucien:sad leaving")
L("Kai_inner", "He left. And for the first time since I woke up in this book, nobody was watching me.", "quiet",
  [], "tower_top | empty")
L("Finn", "He'll come back. Thank you for... you know. For not letting go of me.", "quiet", [],
  "tower_top | finn:sad")
L("Kai_inner", "Finn was alive. Lucien was powerless. And I couldn't decide if I'd won or lost.", "sad",
  [], "tower_top | kai:sad")
L("Seren", "I told you. Every change has a price. You just never had to pay the big ones.", "quiet",
  [], "tower_top | seren:sad")
L("Kai_inner", "That night, the cracks appeared. Thin black lines, across the sky.", "dread",
  ["glitch", "sub_drop"], "academy | cracks")
L("System", "Plot integrity: forty percent. Story collapse imminent.", "glitch", ["system_chime", "glitch"],
  "academy | ui:integrity 40% red | cracks")
L("Kai_inner", "The book was breaking. Because I kept forcing it into shapes it wasn't written for.", "dread",
  [], "academy | cracks")
L("Kai_inner", "I stood outside Lucien's door for an hour. I didn't knock. He didn't open it.", "sad",
  ["clock"], "corridor_night | kai:sad")
L("Kai_inner", "I could have written: Lucien forgave me. Four words. I had seventy-nine left.", "quiet",
  [], "quill | glow")
L("Kai_inner", "I put the pen away. Some things you don't get to write. You have to earn them.", "quiet",
  [], "corridor_night | kai:calm")

# ---------------------------------------------------------------------------
scene("s06_heist", "The Restricted Section", "archive", "investigation")
L("Seren", "There's one way to fix it. The Manuscript.", "serious", [], "garden_night | seren:serious")
L("Seren", "The Academy keeps the original draft of this world. In the Restricted Section, under the library.", "serious",
  [], "restricted | wide")
L("Seren", "Anything written in the Manuscript is permanent. And it costs nothing. No receipts.", "serious",
  [], "manuscript | glow")
L("Kai", "Then I can give Lucien his flame back. For free.", "determined", [],
  "garden_night | kai:determined")
L("Seren", "Or you could write yourself home. One sentence. You'd wake up in your bed.", "quiet",
  [], "garden_night | seren:closeup")
L("Kai_inner", "Home. My bed. My phone. My mom's face, if I was lucky.", "sad", [], "bedroom | kai:calm")
L("Kai_inner", "Two choices. One sentence. And Headmaster Corvin guarded the door himself.", "tense",
  ["heartbeat"], "restricted | corvin:silhouette")
L("Kai_inner", "So we did what every Academy arc needs. A heist.", "smirk", ["riser_short"],
  "restricted | kai:smirk")
L("Seren", "Plan. I distract Corvin with a scripted scene. Chapter fifty. The princess faints in the corridor.", "dry",
  [], "academy_hall | seren:smirk")
L("Kai", "You're going to fake a faint?", "smirk", [], "academy_hall | kai:smirk")
L("Seren", "I've fainted in this corridor nine times. I'm very good at it.", "dry", ["comedic_sting"],
  "academy_hall | seren:smirk closeup")
L("Dorian", "Going somewhere, butler?", "smirk", ["footsteps"], "academy_hall | dorian:smirk")
L("Kai_inner", "Dorian. The rival. Standing in the corridor like he'd been waiting all night.", "tense",
  [], "academy_hall | dorian:calm")
L("Dorian", "I saw what you did on the tower. Finn's alive because of you. I don't know what you are.", "serious",
  [], "academy_hall | dorian:serious")
L("Dorian", "But whatever you're about to do, I want to watch. Somebody should.", "serious", [],
  "academy_hall | dorian:closeup")
L("Kai_inner", "Somebody should watch. He had no idea how important that sentence was.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "At midnight, the princess fainted beautifully. Corvin ran. And I went down the stairs.", "tense",
  ["footsteps", "impact_soft"], "restricted | kai:tense")
L("Kai_inner", "The Restricted Section was colder than the archive. Every book was chained shut.", "tense",
  ["door_creak", "wind"], "restricted | chains")
L("Kai_inner", "The inner door had no lock. Just words carved into the stone. Speak true, or stay outside.", "tense",
  [], "restricted | door_text")
L("Kai", "I'm a butler. A very normal butler.", "nervous", [], "restricted | kai:nervous")
L("Kai_inner", "Every chain in the room rattled at once. Like the whole library was laughing at me.", "deadpan",
  ["glitch", "comedic_sting"], "restricted | chains")
L("Kai", "Fine. I'm a reader who fell into a book, and I'm scared I'll lose everyone in it.", "quiet",
  [], "restricted | kai:calm closeup")
L("Kai_inner", "Silence. Then the door swung open. Apparently honesty was the password.", "awed",
  ["door_creak", "magic_hum"], "restricted | light_beam")
L("Kai_inner", "And in the middle, on a stone table, a book made of light. The Manuscript.", "awed",
  ["magic_hum"], "manuscript | glow")
L("Kai_inner", "I opened it. And on the very first page, I found a list of every character in this world.", "awed",
  ["paper_rustle"], "manuscript | list")
L("Kai_inner", "Above the list, a title. Crown of Ash. And the Author's name, smudged, like someone wiped it with a thumb.", "awed",
  [], "manuscript | glow")
L("Kai_inner", "Lucien. Elsa. Varn. Mira. Seren. Corvin.", "awed", [], "manuscript | list")
L("Kai_inner", "And at the very bottom, in fresh red ink: Kai. Status: to be deleted.", "dread",
  ["sub_drop", "silence"], "manuscript | red_line")
L("Corvin", "I wondered which page you'd read first.", "threat", ["footsteps_slow"],
  "restricted | corvin:smirk")
L("Kai_inner", "Corvin stood in the doorway. But the voice wasn't his. It was colder. Older. Familiar.", "dread",
  ["heartbeat"], "restricted | corvin:closeup red eyes")
L("Editor", "Hello again, typo.", "threat", ["glitch", "sub_drop"], "restricted | corvin:closeup editor_eyes")
L("Kai", "You're wearing the Headmaster like a coat.", "angry", [], "restricted | kai:angry")
L("Editor", "Characters are just costumes, Kai. I've worn a footman. A headmaster. Even a princess, once.", "calm",
  [], "restricted | corvin:smirk editor_eyes")
L("Kai_inner", "Even a princess. My blood went cold.", "dread", ["silence"], "kai:closeup")
L("Seren", "I'm sorry, Kai.", "quiet", ["footsteps"], "restricted | seren:sad")
L("Kai_inner", "Seren walked in behind him. Not fainting. Not distracting anyone.", "dread",
  [], "restricted | seren:calm")
L("Seren", "He promised I'd go home. Two years, Kai. I just want to go home.", "sad", [],
  "restricted | seren:sad closeup")
L("Kai_inner", "The heist was never a heist. It was a trap. And I'd walked in with a pen and a smile.", "dread",
  ["sub_drop"], "restricted | kai:shock")

# ---------------------------------------------------------------------------
scene("s07_manuscript", "One sentence", "archive", "climax")
L("Editor", "Give me the quill, and I'll make it painless. A clean deletion. No pain. No memory.", "calm",
  [], "restricted | corvin:closeup editor_eyes")
L("Kai_inner", "Red ink rose from the floor like smoke. The chains on the books began to rattle.", "panic",
  ["glitch", "fire_crackle"], "restricted_red | red_rain")
L("System", "Plot integrity: twelve percent.", "glitch", ["system_chime", "glitch", "impact"],
  "restricted_red | ui:integrity 12% red | cracks")
L("Kai_inner", "And there it was. The moment from my cold open. The book falling apart around me.", "tense",
  [], "restricted_red | cracks")
L("Kai_inner", "I had one sentence in the Manuscript. Home, or Lucien's flame.", "tense", ["heartbeat_fast"],
  "manuscript | glow")
L("Kai_inner", "Home meant my mom. Her terrible coffee. A face I could finally see again.", "sad", [],
  "memory_photo")
L("Kai_inner", "Lucien meant a boy who learned to light a candle because I believed he could.", "sad", [],
  "garden_day | lucien:smile")
L("Editor", "Choose, typo. Every second you wait, the book loses another page.", "threat", ["glitch"],
  "restricted_red | corvin:closeup editor_eyes")
L("Kai_inner", "And then I realized something. The Editor wanted me to choose. Because either way, I'd be gone.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "If I went home, Kai disappears. If I fixed Lucien, the Editor deletes me with the receipt.", "thoughtful",
  [], "evidence_board | clue choice")
L("Kai_inner", "Every reader knows the rule for traps like this. If both doors are bad, write a third door.", "determined",
  ["riser_long"], "kai:determined | rim_light cyan")
L("Lucien", "Kai!", "shout", ["impact", "footsteps_run"], "restricted_red | lucien:shout")
L("Kai_inner", "Lucien. He'd followed me. Of course he had.", "awed", [], "restricted_red | lucien:determined")
L("Lucien", "I'm still angry at you. But nobody deletes my butler except me.", "determined",
  [], "restricted_red | lucien:angry closeup")
L("System", "Name spoken by the main character.", "cold", ["system_chime", "ui_tick"],
  "restricted_red | ui:anchor cyan")
L("Editor", "Touching. Irrelevant.", "cold", ["blade_swing", "glitch"], "restricted_red | corvin:angry editor_eyes")
L("Kai_inner", "A wave of red ink hit Lucien. Without his flame, he had nothing to block it.", "panic",
  ["whoosh", "impact"], "restricted_red | red_rain")
L("Seren", "No!", "shout", ["magic_flare", "impact_big"], "restricted_red | seren:shout | flame_wall")
L("Kai_inner", "Seren stepped in front of him. A shield of white light. The princess's power from chapter one hundred.", "awed",
  ["magic_hum"], "restricted_red | seren:determined | light_beam")
L("Seren", "I'm done following the script. Write it, Kai. Whatever it is. Write it now!", "shout",
  [], "restricted_red | seren:shout closeup")
L("Editor", "Traitor. The princess was always my favorite costume. Let's take her back.", "cold",
  ["glitch"], "restricted_red | corvin:angry editor_eyes")
L("Kai_inner", "Seren's outline flickered. The princess's crown blurred. Her face began to fade.", "panic",
  ["glitch", "heartbeat_fast"], "restricted_red | seren:shock erasing")
L("Kai", "Hana! Your name is Hana! Not Seren, not the princess. Hana!", "shout", ["impact"],
  "restricted_red | kai:shout | speed_lines")
L("Kai_inner", "Her edges snapped back. The Editor could delete a costume. He couldn't delete a reader.", "awed",
  [], "restricted_red | seren:determined")
L("Dorian", "Whatever this is, we're watching! All of us!", "shout", ["footsteps_run"],
  "restricted_red | dorian:determined")
L("Kai_inner", "Dorian. And behind him, Finn. And behind Finn, half the first-year class, in pajamas.", "awed",
  ["crowd_panic"], "restricted_red | crowd_silhouettes")
L("System", "Witness count: forty-three. Editorial power unstable.", "glitch", ["system_chime", "ui_tick"],
  "restricted_red | ui:witness cyan")
L("Kai_inner", "I put the quill to the Manuscript. And I didn't write home. I didn't write Lucien's flame.", "determined",
  ["quill", "silence"], "manuscript | glow")
L("Kai_inner", "I wrote one sentence.", "determined", ["riser_short"], "manuscript | glow")
L("Kai", "The Editor has no power over a story its readers love.", "shout", ["impact_big", "magic_flare"],
  "quill_write | text:The Editor has no power over a story its readers love. | impact_frame")
L("Kai_inner", "The Manuscript blazed gold. And I heard something I didn't expect. Voices.", "awed",
  ["magic_hum"], "archive_gold | light_beam")
L("Kai_inner", "Thousands of them. Every reader who ever read Crown of Ash. Every comment. Every theory.", "awed",
  ["crowd_panic"], "archive_gold | pages")
L("Kai_inner", "Lucien deserved better. Elsa is the best character. Please let the butler live. I want a sequel.", "awed",
  ["magic_hum"], "archive_gold | pages")
L("Kai_inner", "Comments. Real comments, from real people. Every one of them, a word of power.", "awed",
  [], "archive_gold | light_beam")
L("Editor", "No. No! Readers don't decide canon!", "panic", ["glitch", "impact"],
  "archive_gold | corvin:shock editor_eyes")
L("Editor", "I kept this story clean for six years! Without me, it's chaos! Nobody finishes chaos!", "shout",
  ["glitch"], "archive_gold | corvin:angry editor_eyes")
L("Kai", "Then let the readers finish it. That's the whole point of a story.", "determined", [],
  "archive_gold | kai:determined closeup")
L("Kai", "They do now.", "smirk", ["impact_big"], "archive_gold | kai:smirk | speed_lines")
L("Kai_inner", "The red ink tore out of Corvin like a shadow ripped from a wall. Then it shattered into letters.", "awed",
  ["glass", "sub_drop"], "archive_gold | red_letters")
L("Kai_inner", "Thousands of tiny red letters, falling. Harmless. Just ink.", "calm", ["paper_rustle"],
  "archive_gold | red_letters")
L("Corvin", "Where... where am I? Why is my beard wet?", "confused", ["comedic_sting"],
  "archive_gold | corvin:shock")
L("System", "Editorial authority revoked. Plot integrity restored: one hundred percent.", "cold",
  ["system_chime", "ui_tick"], "archive_gold | ui:integrity 100% gold")

# ---------------------------------------------------------------------------
scene("s08_after", "The Author's message", "manor_dawn", "resolve")
L("Kai_inner", "The cracks in the sky closed by morning. Like nothing had ever happened.", "calm",
  ["birds"], "academy | wide")
L("Lucien", "My flame came back. Bigger than before. The Manuscript paid me back with interest.", "smile",
  ["magic_flare"], "garden_day | lucien:smile | blue_flame")
L("Lucien", "I'm still angry, by the way.", "dry", [], "garden_day | lucien:smirk")
L("Kai", "I know. You can be angry and stand next to me. That's what friends do.", "warm", [],
  "garden_day | kai:calm")
L("Lucien", "From now on, you ask before you write my life. Deal?", "serious", [], "garden_day | lucien:serious")
L("Kai", "Deal. Kai's honor.", "smirk", [], "garden_day | kai:smirk")
L("Finn", "Kai! I polished my boots myself! Look! Okay, they're a little sticky.", "smile", [],
  "garden_day | finn:smile")
L("Dorian", "Don't get used to me being nice, butler. Tomorrow I'm a jerk again.", "dry", [],
  "garden_day | dorian:smirk")
L("Kai", "Wouldn't have it any other way. Rivals need consistency.", "smirk", [],
  "garden_day | kai:smirk")
L("Corvin", "I owe you an apology, young man. And a new beard comb. Mine is full of ink.", "dry",
  ["comedic_sting"], "academy_hall | corvin:calm")
L("Seren", "I gave up my way home, you know. For a butler with bad hair.", "dry", [],
  "garden_day | seren:smirk")
L("Kai", "And I'll find you another one. A better one. That's a reader's promise.", "warm", [],
  "garden_day | kai:calm")
L("Seren", "Do you miss it? Home?", "quiet", [], "garden_day | seren:calm")
L("Kai", "Every day. But I think home is wherever people say your name.", "warm", [],
  "garden_day | kai:calm closeup")
L("Seren", "That's the cheesiest thing anyone has said in this entire book. Hana approves.", "smile",
  ["comedic_sting"], "garden_day | seren:smile")
L("Kai_inner", "Seren didn't follow the script anymore. For the first time in two years, she didn't know what came next.", "warm",
  [], "garden_day | seren:smile")
L("Kai_inner", "She said it was terrifying. She was smiling when she said it.", "warm", [], "garden_day | wide")
L("Elsa", "I leave you alone for one week, and the sky cracks. Of course it was you.", "dry", ["footsteps"],
  "academy | elsa:smirk")
L("Kai", "Elsa! You came all the way to the Academy?", "smile", [], "academy | kai:smirk")
L("Elsa", "Someone has to make sure you start lessons at six. Sharp. Even here.", "dry", [],
  "academy | elsa:smirk closeup")
L("Kai_inner", "That night, I tried to remember my mother's face again. And this time, it was there.", "warm",
  [], "memory_photo | glow")
L("Kai_inner", "The Manuscript had given back every word the pen had taken. Every single one.", "warm",
  [], "manuscript | glow")
L("System", "Author privileges increased. Five percent.", "cold", ["system_chime", "ui_tick"],
  "servant_room | ui:privileges gold")
L("Kai_inner", "Then something buzzed in my pocket. Something that shouldn't exist in this world.", "dread",
  ["sub_drop", "heartbeat"], "servant_room | kai:shock")
L("Kai_inner", "My phone. My real phone. From my real life. One new notification.", "dread",
  ["keyboard"], "phone_comment | author_msg")
L("Kai_inner", "A reply to my comment. The one that started all of this.", "dread", [],
  "phone_comment | author_msg")
L("Kai_inner", "From a user called ashfan ninety-nine. The very first commenter on chapter three hundred.", "dread",
  ["silence"], "phone_comment | author_msg")
L("Kai_inner", "It said: You're doing great, Kai. Chapter three hundred and one is coming. I wrote you in.", "awed",
  ["impact_big", "glitch"], "phone_comment | author_msg | impact_frame")
L("Kai_inner", "The Author wasn't a god. The Author was a reader. Just like me.", "awed",
  ["magic_hum"], "kai:closeup | rim_light gold")
L("Kai", "If you want to meet the Author with me... you know what to do.", "smirk", ["whoosh"],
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
        print(f"  {sc['scene']:<15} {w:4d} words  ~{w / 150:.1f} min")


if __name__ == "__main__":
    build()
