"""Source of truth for the script. Run to regenerate script.json + script.md.

Each line: {id, scene, speaker, text, emotion, sfx[], visual}
speakers: Kai (spoken aloud), Kai_inner (inner monologue), Lucien, Varn, Elsa,
          Tobias (footman), System
visual: "background | character:expression | extra"
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music,
                   "lines": []})


def L(speaker, text, emotion="neutral", sfx=None, visual=""):
    SCENES[-1]["lines"].append({"speaker": speaker, "text": text, "emotion": emotion,
                                "sfx": sfx or [], "visual": visual})


# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: the manor burns", "fire", "tension_pulse")
L("System", "Warning. Survival chance: zero point three percent.", "cold",
  ["system_chime", "sub_drop"], "hall_fire | ui:survival 0.3% red")
L("Kai_inner", "In the original story, I die in exactly three chapters.", "tense",
  ["fire_crackle"], "hall_fire | kai:shock")
L("Kai_inner", "This is chapter two.", "dread", ["silence", "impact"],
  "hall_fire | varn:silhouette | impact_frame")
L("Kai_inner", "Okay. Let me back up.", "dry", ["whoosh", "page_turn"],
  "page_turn | title:THREE DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_awake", "Waking up inside the book", "manor_day", "dark_pad")
L("Kai_inner", "Three days earlier, I was a normal nineteen-year-old with one bad habit.", "dry",
  [], "bedroom | kai:calm")
L("Kai_inner", "Reading web novels until four in the morning.", "dry", [],
  "bedroom_phone | kai:smirk")
L("Kai_inner", "The novel was called Crown of Ash. Three hundred chapters. I finished the last one at dawn.", "neutral",
  [], "book_cover | title:CROWN OF ASH")
L("Kai_inner", "The ending was terrible. So I left a comment.", "smirk", [],
  "phone_comment")
L("Kai_inner", "\"Worst ending ever. I could write it better.\"", "smirk", ["keyboard"],
  "phone_comment | text:I could write it better")
L("Kai_inner", "Then I closed my eyes. Just for a second.", "calm", ["whoosh"],
  "fade_black")
L("Kai_inner", "When I opened them, there was a ceiling I did not know.", "confused",
  ["bell_distant"], "servant_room | kai:confused")
L("Kai_inner", "Wooden beams. A candle. And a uniform hanging on the door, with a name tag.", "confused",
  [], "servant_room | uniform:BUTLER #2")
L("Kai_inner", "Butler number two.", "deadpan", ["impact_soft"], "uniform_tag closeup")
L("Kai", "No. No, no, no. Not even a name?", "panic", [], "servant_room | kai:shock")
L("System", "Welcome, reader. You have entered: Crown of Ash.", "cold",
  ["system_chime"], "servant_room | ui:window welcome")
L("System", "Role: Background Extra. Name: none. Survival chance: zero point three percent.", "cold",
  ["system_chime"], "servant_room | ui:status 0.3%")
L("Kai_inner", "Every manhwa reader knows this moment. The blue window. The status screen.", "smirk",
  [], "servant_room | kai:smirk | ui:status")
L("Kai_inner", "Normally you get a cheat skill. Infinite mana. A sword that talks.", "smirk",
  [], "cliche_panel | sword_sparkle")
L("Kai", "So, uh. What's my skill?", "hopeful", [], "servant_room | kai:calm")
L("System", "Skill: Polishing silverware. Level one.", "cold", ["system_chime"],
  "servant_room | ui:skill silverware")
L("Kai", "Fantastic. I'll polish my way out of a fire.", "deadpan", [],
  "servant_room | kai:smirk")
L("Kai_inner", "Rule one of waking up in a novel: don't tell anyone you're from another world.", "smirk",
  [], "cliche_panel | rule_one")
L("Kai_inner", "Rule two: don't fall in love with the villainess. Rule three: never, ever be an extra.", "smirk",
  [], "cliche_panel | rule_three crossed")
L("Kai_inner", "I had already failed rule three.", "deadpan", ["comedic_sting"],
  "servant_room | kai:deadpan")
L("Kai_inner", "And there would be a fire. I knew, because I'd read it.", "tense",
  ["sub_drop"], "flash_fire_memory")
L("Kai_inner", "In chapter three, Duke Varn burns the Ashford manor to the ground.", "tense",
  [], "manor_ext_night | varn:silhouette")
L("Kai_inner", "The villain. Tall, quiet, red eyes. He never shouts. He doesn't need to.", "dread",
  ["heartbeat"], "varn_portrait | varn:calm")
L("Kai_inner", "Every servant in the east wing dies that night. Including butler number two.", "dread",
  [], "east_wing_corridor | candles")
L("Kai_inner", "The book gave him exactly one line before he died.", "deadpan", [],
  "book_page | highlight")
L("Kai_inner", "\"Aaagh.\" That was it. That was my whole character arc.", "deadpan",
  ["comedic_sting"], "book_page | text:Aaagh")
L("Kai_inner", "Then there was Lucien. The real main character.", "neutral", [],
  "garden_day | lucien:calm")
L("Kai_inner", "Right now he's a weak younger son that everyone ignores.", "neutral", [],
  "garden_day | lucien:sad")
L("Kai_inner", "In chapter two hundred, he becomes emperor. If he survives the fire.", "neutral",
  [], "garden_day | lucien:calm | crown_ghost")
L("Kai_inner", "And Head Maid Elsa. Strict bun, sharp eyes. In the book she barely speaks.", "neutral",
  ["footsteps"], "corridor_day | elsa:calm")
L("Elsa", "Butler two. You are late. And you are staring.", "cold", [],
  "corridor_day | elsa:angry")
L("Kai", "Sorry, ma'am. First day. Well. First day of being alive here.", "nervous", [],
  "corridor_day | kai:nervous")
L("Elsa", "Then try not to make it your last.", "cold", [],
  "corridor_day | elsa:calm closeup")
L("Kai_inner", "She had no idea how right she was.", "dry", ["whoosh"],
  "corridor_day | kai:smirk")

# ---------------------------------------------------------------------------
scene("s03_escape", "The plot won't let him go", "manor_day", "dark_pad")
L("Kai_inner", "Plan A was simple. Leave the manor before chapter three.", "determined", [],
  "manor_gate_day | kai:determined")
L("Kai_inner", "No manor, no fire. No fire, no dead butler.", "determined", [],
  "manor_gate_day | kai:smirk")
L("Kai_inner", "I packed one loaf of bread, two candles, and my silverware skill.", "deadpan",
  [], "servant_room | bag")
L("Kai_inner", "At midnight I walked through the front gate.", "tense", ["footsteps"],
  "manor_gate_night | kai:tense")
L("Kai_inner", "And walked straight back into the kitchen.", "confused", ["whoosh", "impact_soft"],
  "kitchen | kai:shock")
L("Kai", "What? I went out the gate. I definitely went out the gate.", "panic", [],
  "kitchen | kai:shock")
L("System", "Deviation denied. Background characters may not leave the stage.", "cold",
  ["system_chime"], "kitchen | ui:deviation denied red")
L("Kai_inner", "So I tried the garden wall.", "determined", ["footsteps"],
  "garden_night | kai:determined")
L("Kai_inner", "Climbed over. Landed in the laundry room.", "deadpan", ["impact_soft"],
  "laundry | kai:shock")
L("Kai_inner", "I tried the stables. The river. A window on the second floor.", "deadpan",
  ["whoosh", "whoosh", "whoosh"], "montage_triptych")
L("Kai_inner", "Every exit led back inside. Like the book was folding itself around me.", "dread",
  ["sub_drop"], "corridor_loop | kai:tense")
L("System", "Deviation denied.", "cold", ["system_chime"], "ui:deviation denied")
L("System", "Deviation denied.", "glitch", ["system_chime", "glitch"], "ui:deviation denied glitch")
L("Kai", "Okay! I get it! You don't have to say it three times!", "angry", [],
  "corridor_night | kai:angry")
L("Kai_inner", "Fine. If I can't run, I'll warn people. Somebody here must listen.", "determined",
  [], "manor_gate_day | guard:calm")
L("Kai", "Sir, listen. In three days, Duke Varn burns this manor. We have to—", "urgent", [],
  "manor_gate_day | kai:urgent | guard:calm")
L("System", "Spoiler blocked.", "cold", ["system_chime", "censor_beep"],
  "ui:spoiler blocked | censor_bar")
L("Kai_inner", "What came out of my mouth was not words. It was a sneeze.", "deadpan",
  ["comedic_sting"], "manor_gate_day | kai:shock")
L("Kai_inner", "The guard said bless you. And went back to sleep standing up.", "deadpan", [],
  "manor_gate_day | guard:sleep")
L("Kai_inner", "So I wrote a resignation letter. Very polite. Very clear.", "smirk", ["quill"],
  "servant_room | letter")
L("Kai_inner", "By morning, the ink had rearranged itself.", "dread", ["paper_rustle"],
  "letter closeup | text_shift")
L("Kai_inner", "\"Butler two is very happy here and will never leave.\"", "deadpan",
  ["comedic_sting"], "letter closeup | text:will never leave")
L("Kai", "That's not creepy at all. Totally normal workplace.", "deadpan", [],
  "servant_room | kai:smirk")
L("Kai_inner", "So, plan B. If I can't leave the story, I'll hide inside it.", "determined", [],
  "east_wing_corridor | kai:determined")
L("Kai_inner", "Extras survive by being invisible. Head down. No lines. No attention.", "calm",
  [], "servant_hall | kai:calm")
L("Kai_inner", "For one whole day, it worked. I polished forks. Nobody noticed me.", "smirk",
  ["cutlery"], "pantry | kai:smirk")
L("Kai_inner", "Then the chandelier fell.", "shock", ["crash", "impact"],
  "dining_hall | chandelier_fall")
L("Kai_inner", "It wasn't supposed to fall until chapter five. And it was falling on Lucien.", "panic",
  ["riser_short"], "dining_hall | lucien:shock")
L("Kai_inner", "I didn't think. My body just moved.", "panic", ["whoosh"],
  "dining_hall | speed_lines")
L("Kai", "Move!", "shout", ["impact", "crash"], "dining_hall | kai:shout | impact_frame")
L("Kai_inner", "Glass everywhere. A broken table. And the future emperor, lying on top of me.", "shock",
  ["glass"], "dining_hall_floor | lucien:shock | kai:pain")
L("Lucien", "You... you saved me. Why would a butler do that?", "surprised", [],
  "dining_hall_floor | lucien:shock closeup")
L("Kai", "Honestly? I'm asking myself the same question.", "deadpan", [],
  "dining_hall_floor | kai:smirk")
L("System", "Plot deviation detected. Survival chance: four percent.", "cold",
  ["system_chime", "ui_tick"], "ui:survival 0.3 to 4%")
L("Kai_inner", "Four percent. It went up.", "surprised", [], "kai:shock | ui:4%")
L("Kai_inner", "The book couldn't stop me from changing things. It just didn't like it.", "thoughtful",
  [], "dining_hall | kai:smirk")
L("Kai_inner", "And somewhere above me, a cold pair of eyes was watching from the stairs.", "dread",
  ["sub_drop"], "stairs_shadow | elsa:suspicious")

# ---------------------------------------------------------------------------
scene("s04_lucien", "Training the future emperor early", "garden_day", "light_ostinato")
L("Kai_inner", "Plan C. If the main character survives the fire, maybe the people around him do too.", "determined",
  [], "garden_day | kai:determined")
L("Kai_inner", "In the book, Lucien wakes his power only after the fire. After everyone is dead.", "neutral",
  [], "book_page | lucien:sad")
L("Kai_inner", "So what if he woke it up three days early?", "smirk", [],
  "garden_day | kai:smirk")
L("Kai", "Young master. Want to learn something nobody here will teach you?", "smirk", [],
  "garden_day | kai:smirk | lucien:calm")
L("Lucien", "Father says I have no talent. My brothers say I have no spine.", "sad", [],
  "garden_day | lucien:sad")
L("Kai", "Your brothers also lose a duel to a chicken in chapter forty. So.", "deadpan",
  ["comedic_sting"], "garden_day | kai:smirk")
L("Lucien", "A... chicken?", "confused", [], "garden_day | lucien:confused")
L("Kai", "Long story. Close your eyes. Breathe. Feel the warmth under your ribs.", "calm", [],
  "garden_day | lucien:calm eyes closed")
L("Kai_inner", "I was quoting chapter ninety-one word for word. The scene where his master teaches him.", "smirk",
  [], "book_page | glow")
L("Kai_inner", "His master who, in the book, doesn't show up for another eight years.", "dry", [],
  "garden_day | kai:smirk")
L("Lucien", "Something's... burning. Inside my hands.", "awed", ["magic_hum"],
  "garden_day | lucien:awe | blue_flame")
L("Kai", "That's not burning. That's your mana. Don't panic.", "calm", [],
  "garden_day | blue_flame")
L("Lucien", "I'm panicking a little!", "panic", ["magic_flare"],
  "garden_day | lucien:shock | flame_burst")
L("System", "Main character awakening accelerated. Survival chance: seventeen percent.", "cold",
  ["system_chime", "ui_tick"], "ui:survival 4 to 17%")
L("Kai_inner", "Seventeen percent. I could live with seventeen.", "smirk", [],
  "garden_day | kai:smirk")
L("Lucien", "Nobody has ever taught me anything before. Why are you helping me?", "quiet", [],
  "garden_day | lucien:calm")
L("Kai", "Because I've read how your story goes. And you deserve a better first chapter.", "warm",
  [], "garden_day | kai:calm")
L("Lucien", "You talk very strangely for a butler.", "smile", [],
  "garden_day | lucien:smile")
L("Kai", "I get that a lot. Mostly from the voice in my head.", "deadpan", [],
  "garden_day | kai:smirk")
L("Elsa", "Interesting lesson, butler two.", "cold", ["footsteps", "impact_soft"],
  "garden_day | elsa:suspicious")
L("Kai_inner", "Behind me. Of course she was behind me.", "nervous", ["heartbeat"],
  "garden_day | kai:nervous")
L("Elsa", "A servant who has never held a sword, teaching mana control from a lost manual.", "cold", [],
  "garden_day | elsa:angry closeup")
L("Elsa", "Tell me who you really work for. Before I tell the Duke.", "threat", [],
  "garden_day | elsa:angry")
L("Kai_inner", "Every answer was a trap. The truth sounded insane. A lie sounded guilty.", "tense",
  ["heartbeat"], "split_panel | kai:nervous | elsa:suspicious")
L("Kai", "I work for the young master. Only him. If I'm lying, you'll know in three days.", "serious",
  [], "garden_day | kai:serious")
L("Elsa", "Three days. That is a strange number to choose.", "cold", [],
  "garden_day | elsa:suspicious closeup")
L("Elsa", "I will be watching you. Every hour of them.", "cold", ["footsteps"],
  "garden_day | elsa:calm leaving")
L("Kai_inner", "Great. Now I had a fire, a villain, and a head maid on my schedule.", "deadpan",
  [], "garden_day | kai:smirk")

# ---------------------------------------------------------------------------
scene("s05_spy", "Who opens the door for the Duke?", "manor_night", "investigation")
L("Kai_inner", "But Elsa's question stuck with me. Who really works for whom?", "thoughtful", [],
  "servant_hall_night | kai:thoughtful")
L("Kai_inner", "Because the book never explained one thing. How did Varn's men get inside?", "thoughtful",
  [], "book_page | question_mark")
L("Kai_inner", "The gates were locked. The guards were awake. Someone opened the east door.", "tense",
  [], "east_door | lock")
L("Kai_inner", "There was a spy in this manor. And I had three clues the author left behind.", "determined",
  ["riser_short"], "evidence_board")
L("Kai_inner", "Clue one. The fire started in the east wing curtains. They were soaked in lamp oil.", "neutral",
  [], "evidence_board | clue curtains")
L("Kai_inner", "Clue two. Varn's letters are sealed with grey ash ink. It stains the fingers for days.", "neutral",
  [], "evidence_board | clue ink")
L("Kai_inner", "Clue three. The spy hums the same song before the attack. A northern lullaby.", "neutral",
  [], "evidence_board | clue music")
L("Kai_inner", "The obvious suspect was standing right in front of me.", "tense", [],
  "corridor_night | elsa:calm")
L("Kai_inner", "Elsa. She checks the doors at night. She hates me. She's always exactly where trouble is.", "tense",
  [], "corridor_night | elsa:suspicious")
L("Kai_inner", "Too obvious. In a good mystery, the first suspect is bait.", "smirk", [],
  "corridor_night | kai:smirk")
L("Tobias", "Long night, Kai? Here. Saved you some bread.", "warm", [],
  "servant_hall_night | tobias:smile")
L("Kai_inner", "Tobias. The friendly footman. The only person here who used my real name.", "warm",
  [], "servant_hall_night | tobias:smile")
L("Kai_inner", "Wait. My real name. How did he know my real name?", "dread", ["sub_drop", "silence"],
  "servant_hall_night | kai:shock closeup")
L("Kai_inner", "Nobody in this book calls me Kai. The uniform says butler two.", "dread", ["heartbeat"],
  "uniform_tag closeup")
L("Kai", "Thanks, Tobias. You're up late too.", "careful", [],
  "servant_hall_night | kai:calm")
L("Tobias", "Lamps don't refill themselves. The east wing drinks oil like wine.", "warm", [],
  "servant_hall_night | tobias:smile | lamp")
L("Kai_inner", "Lamp oil. Clue one.", "tense", ["impact_soft"], "tobias_hands closeup | oil")
L("Kai_inner", "He reached for the bread, and I saw his fingertips. Grey. Like ash.", "dread",
  ["sub_drop"], "tobias_hands closeup | grey_ink")
L("Kai_inner", "Clue two.", "dread", ["impact"], "evidence_board | clue ink glow")
L("Kai_inner", "And as he walked away, he started humming.", "dread", ["humming"],
  "corridor_night | tobias:back")
L("Kai_inner", "A slow, northern lullaby.", "dread", ["humming", "heartbeat"],
  "corridor_night | tobias:silhouette")
L("Kai_inner", "Three for three. The nicest man in the manor would open the door for the Duke.", "dread",
  [], "evidence_board | tobias_card red")
L("Kai_inner", "But a reader's memory isn't proof. So that night, I searched his room.", "tense",
  ["footsteps", "door_creak"], "tobias_room | kai:tense")
L("Kai_inner", "Under the mattress: letters sealed with grey ash wax. Duke Varn's seal.", "tense",
  ["paper_rustle"], "tobias_room | letters grey_seal")
L("Kai_inner", "And one more page. A pencil drawing. Of my face.", "dread", ["sub_drop"],
  "drawing closeup | kai_sketch")
L("Kai_inner", "Under it, one word. Reader.", "dread", ["silence", "heartbeat"],
  "drawing closeup | text:READER")
L("Kai", "Okay. That is definitely not in the book.", "shaken", [],
  "tobias_room | kai:shock")
L("Kai_inner", "I ran to the only person who could stop him. The person who hated me most.", "determined",
  ["footsteps_run"], "corridor_night | kai:determined")
L("Kai", "Elsa. It's Tobias. He's Varn's spy. Check his room. Check his hands.", "urgent", [],
  "elsa_office | kai:urgent | elsa:calm")
L("Elsa", "I know.", "cold", ["silence"], "elsa_office | elsa:calm closeup")
L("Kai", "You... know?", "shock", [], "elsa_office | kai:shock")
L("Elsa", "I have watched Tobias for a month. I watched you because I thought you were his partner.", "serious",
  [], "elsa_office | elsa:serious")
L("Elsa", "Then you saved Lucien. Twice. Spies don't save their targets.", "serious", [],
  "elsa_office | elsa:serious")
L("Kai_inner", "Elsa wasn't the villain's spy. She was the main character's shield.", "awed", [],
  "elsa_office | elsa:calm | rim_light gold")
L("Kai_inner", "The book never told us. She dies in chapter three too, with no lines at all.", "sad",
  [], "book_page | elsa_name crossed")
L("System", "Hidden ally acquired. Survival chance: thirty-one percent.", "cold",
  ["system_chime", "ui_tick"], "ui:survival 17 to 31%")
L("Elsa", "The Duke comes tomorrow night. Whatever you know, butler two, tell me now.", "serious",
  [], "elsa_office | elsa:serious")
L("Kai", "Call me Kai. And get Lucien out of the east wing before midnight.", "determined",
  [], "elsa_office | kai:determined")
L("Elsa", "And Tobias?", "serious", [], "elsa_office | elsa:serious")
L("Kai", "Lock him somewhere quiet. No windows. The book can't use a spy it can't reach.", "determined",
  [], "elsa_office | kai:determined")
L("Elsa", "You talk about this house like it's a book.", "suspicious", [],
  "elsa_office | elsa:suspicious")
L("Kai", "Trust me. You don't want to read the version where we lose.", "serious", [],
  "elsa_office | kai:serious closeup")

# ---------------------------------------------------------------------------
scene("s06_attack", "The night of the fire", "fire", "climax")
L("Kai_inner", "Chapter three. The night I was written to die.", "dread", ["heartbeat", "wind"],
  "manor_ext_night | moon")
L("Kai_inner", "We locked Tobias in the wine cellar. We moved Lucien to the west tower.", "tense",
  ["door_slam"], "west_tower | lucien:tense")
L("Kai_inner", "For one hour, the night was quiet. Too quiet. The book hates quiet.", "tense",
  ["silence"], "corridor_night | kai:tense")
L("Kai_inner", "Then the east wing caught fire anyway.", "shock", ["whoosh_fire", "impact"],
  "east_wing_fire | impact_frame")
L("System", "Plot correction in progress.", "glitch", ["system_chime", "glitch"],
  "ui:plot correction red")
L("Kai", "You've got to be kidding me. We removed the spy!", "angry", ["fire_crackle"],
  "east_wing_fire | kai:angry")
L("Kai_inner", "The story didn't need a spy. It just needed the fire. It would find a way.", "dread",
  [], "hall_fire | kai:tense")
L("Kai_inner", "Smoke. Screaming. Servants running past me in both directions.", "panic",
  ["fire_crackle", "crowd_panic"], "hall_fire | crowd_silhouettes")
L("System", "Survival chance: twelve percent.", "cold", ["system_chime", "ui_tick_down"],
  "ui:survival 31 to 12% red")
L("System", "Survival chance: six percent.", "cold", ["system_chime", "ui_tick_down"],
  "ui:survival 6% red")
L("Kai_inner", "It was going down. Fast.", "panic", ["heartbeat_fast"], "kai:panic | ui:6%")
L("Elsa", "Kai! The west tower stairs are burning! Lucien went back for the servants!", "panic",
  ["fire_crackle"], "hall_fire | elsa:panic")
L("Kai_inner", "Of course he did. That's why he's the main character.", "deadpan", [],
  "hall_fire | kai:smirk")
L("Kai_inner", "The main stairs were gone. Burning beams, no way through.", "panic",
  ["fire_roar"], "hall_fire | burning_stairs")
L("Kai_inner", "Then I saw a silver tray on the wall. My one and only skill.", "determined",
  [], "hall_fire | silver_tray glint")
L("System", "Skill activated: Polishing silverware. Level two.", "cold",
  ["system_chime", "ui_tick"], "ui:skill silverware lvl2")
L("Kai_inner", "Ten seconds of furious polishing. A mirror. I caught the moonlight and threw it into the smoke.", "determined",
  ["cutlery", "magic_flare"], "hall_fire | light_beam")
L("Elsa", "There! Kai's signal! Everyone, through the servants' passage!", "urgent", [],
  "hall_fire | elsa:urgent")
L("Kai_inner", "Twelve servants got out. Never laugh at a silverware skill.", "smirk", [],
  "hall_fire | kai:smirk")
L("Kai_inner", "I ran through the east corridor. And someone was standing in the smoke.", "dread",
  ["footsteps_run", "fire_crackle"], "east_wing_fire | silhouette")
L("Tobias", "Running toward the fire, Kai? That's not in your chapter.", "calm", [],
  "east_wing_fire | tobias:smile")
L("Kai", "You were locked in the cellar. I turned the key myself.", "shock", [],
  "east_wing_fire | kai:shock")
L("Tobias", "Locks are just sentences. Sentences can be rewritten.", "calm", ["glitch"],
  "east_wing_fire | tobias:smile glitch")
L("Tobias", "The story always finds a way. Go on. Let's see what you change.", "calm", ["whoosh"],
  "east_wing_fire | tobias:fade in smoke")
L("Kai_inner", "When the smoke cleared, he was gone. No footprints. Nothing.", "dread", ["sub_drop"],
  "east_wing_fire | empty")
L("Kai_inner", "I found him in the great hall. Surrounded by fire.", "tense", ["fire_roar"],
  "great_hall_fire | lucien:tense")
L("Kai_inner", "And at the door, walking slowly through the flames, was Duke Varn.", "dread",
  ["sub_drop", "footsteps_slow"], "great_hall_fire | varn:calm full")
L("Varn", "So. The forgotten son. Still alive.", "threat", ["fire_crackle"],
  "great_hall_fire | varn:closeup red eyes")
L("Lucien", "Stay back! I'll... I'll fight you!", "fear", ["magic_hum"],
  "great_hall_fire | lucien:shock | blue_flame weak")
L("Varn", "With a candle flame? Your father taught you nothing.", "cold", [],
  "great_hall_fire | varn:smirk")
L("Kai_inner", "In the book, this is where Lucien loses everything.", "dread", [],
  "book_page burning")
L("Kai_inner", "Varn kills everyone in this room. Lucien survives by hiding under the bodies.", "dread",
  ["heartbeat"], "great_hall_fire | varn:silhouette")
L("Kai_inner", "Including the butler. Including me.", "dread", ["heartbeat"],
  "kai:closeup sweat")
L("Varn", "Step aside, servant. You are not in this story.", "cold", ["blade_draw"],
  "great_hall_fire | varn:blade")
L("Kai_inner", "He was right. I wasn't. I was an extra with a silverware skill.", "quiet", [],
  "kai:closeup")
L("Kai_inner", "But I was also the only person in this world who had read the last chapter.", "determined",
  ["riser_long"], "kai:determined | rim_light cyan")
L("Kai", "No. I'm staying.", "determined", ["impact"],
  "great_hall_fire | kai:determined | speed_lines")
L("Varn", "Then you will burn with him.", "threat", ["blade_swing"],
  "great_hall_fire | varn:angry | speed_lines")
L("Lucien", "No!", "shout", ["magic_flare", "impact"],
  "great_hall_fire | lucien:shout | blue_flame")
L("Kai_inner", "The candle flame from the garden. Lucien threw it at the blade.", "awed", ["whoosh"],
  "great_hall_fire | blue_flame wall")
L("Kai_inner", "Three days of training. It bought me exactly two seconds.", "tense", ["heartbeat_fast"],
  "great_hall_fire | varn:shock | flame_wall")
L("Kai_inner", "Two seconds is enough for one sentence. If it's the right one.", "determined",
  ["riser_short"], "kai:determined closeup")
L("Kai", "Mira is alive.", "shout", ["silence", "impact_big"],
  "great_hall_fire | kai:shout | impact_frame")
L("Kai_inner", "The blade stopped an inch from my throat.", "tense", ["blade_ring"],
  "blade_closeup | kai:shock")
L("Varn", "...What did you say?", "shaken", [], "varn:shock closeup")
L("Kai", "Your sister. Mira. You think Lucien's father let her die in the winter siege.", "serious",
  [], "great_hall_fire | kai:serious")
L("Kai", "He didn't. She was taken north. The Emperor hid her to control you.", "serious", [],
  "flashback_north | silhouette girl")
L("Kai", "You burn this house, and you burn the only people who know where she is.", "serious",
  [], "great_hall_fire | kai:serious closeup")
L("Kai_inner", "Chapter two hundred ninety-seven. The secret Varn learns after it's too late.", "quiet",
  [], "book_page | glow")
L("Kai_inner", "After he's already killed everyone who could have helped him.", "quiet", [],
  "book_page burning")
L("Varn", "No servant could know that name.", "shaken", ["fire_crackle"],
  "varn:shock | flames")
L("Kai", "I'm not a servant. I'm a reader.", "determined", ["impact"],
  "great_hall_fire | kai:smirk | rim_light cyan")
L("Kai_inner", "For a long time, the only sound was the fire.", "quiet", ["fire_crackle"],
  "great_hall_fire | wide")
L("Kai_inner", "Then Duke Varn lowered his sword.", "awed", ["blade_lower"],
  "great_hall_fire | varn:calm sword_down")
L("Varn", "If you are lying, butler, I will come back for you myself.", "cold", [],
  "great_hall_fire | varn:closeup")
L("Varn", "Put out the fire. All of it.", "command", ["whoosh"],
  "great_hall_fire | varn:calm turning")
L("Varn", "And you, boy. Grow up quickly. The next time we meet, nobody will save you.", "cold",
  ["footsteps_slow"], "great_hall_fire | varn:closeup | lucien:tense")
L("System", "Major plot deviation. Chapter three rewritten.", "glitch",
  ["system_chime", "glitch", "impact"], "ui:chapter rewritten")

# ---------------------------------------------------------------------------
scene("s07_after", "A morning that wasn't supposed to exist", "manor_dawn", "resolve")
L("Kai_inner", "By sunrise, the east wing was black and wet. But nobody was dead.", "calm",
  ["birds"], "manor_dawn | smoke")
L("Kai_inner", "Not the servants. Not Elsa. Not butler number two.", "warm", [],
  "manor_dawn | elsa:calm | kai:calm")
L("Lucien", "Kai. Why did you really do all this?", "warm", [],
  "manor_dawn | lucien:calm")
L("Kai", "Honestly? I hated how this story ended. Somebody had to fix it.", "warm", [],
  "manor_dawn | kai:smirk")
L("Elsa", "Then fix it properly. You start lessons with the young master tomorrow. Six sharp.", "dry",
  [], "manor_dawn | elsa:smirk")
L("Kai", "Six in the morning? I survived a fire for this?", "deadpan", ["comedic_sting"],
  "manor_dawn | kai:shock")
L("Lucien", "A raven came at dawn. From Duke Varn. One word. North.", "serious", ["raven"],
  "manor_dawn | lucien:serious | letter")
L("Kai_inner", "He was going to find his sister. Two hundred chapters early.", "thoughtful", [],
  "map_north | glow")
L("Elsa", "Is that good or bad?", "dry", [], "manor_dawn | elsa:calm")
L("Kai", "For the book? A disaster. For us? I honestly have no idea anymore.", "smirk", [],
  "manor_dawn | kai:smirk")
L("Kai_inner", "And for the first time since I woke up here, that felt amazing.", "warm", [],
  "manor_dawn | wide sunrise")
L("System", "Chapter three complete. Survival chance: one hundred percent.", "cold",
  ["system_chime", "ui_tick"], "ui:survival 100% gold")
L("Kai_inner", "One hundred percent. I actually did it.", "relieved", [],
  "kai:calm | ui:100%")
L("Kai_inner", "I broke the plot, and the plot didn't break me.", "warm", [],
  "manor_dawn | wide")
L("Elsa", "One more thing. We searched the cellar. Tobias was never there.", "serious", [],
  "manor_dawn | elsa:serious")
L("Elsa", "The door was still locked. From the outside.", "serious", [],
  "cellar_door | lock")
L("Kai_inner", "Something about that bothered me. Something I had ignored.", "thoughtful", [],
  "kai:thoughtful")
L("Kai_inner", "Tobias called me Kai. On the very first night. Nobody in this book knows that name.", "dread",
  ["heartbeat"], "servant_hall_night | tobias:smile memory")
L("Kai_inner", "Nobody except the person who put me here.", "dread", ["sub_drop"],
  "kai:shock closeup")
L("System", "Warning.", "glitch", ["glitch", "silence"], "ui:glitch red")
L("System", "Unauthorized edits detected in Crown of Ash.", "glitch", ["glitch", "sub_drop"],
  "ui:red window glitch")
L("System", "The Author has noticed you.", "glitch", ["glitch", "impact_big"],
  "ui:author noticed red | impact_frame")
L("Kai_inner", "Remember that comment I left? I could write it better?", "dread", [],
  "phone_comment | glitch")
L("Kai_inner", "I think somebody read it.", "dread", ["sub_drop", "heartbeat"],
  "kai:shock closeup | red_light")
L("Kai", "If you want to know what the Author does next... you know what to do.", "smirk",
  ["whoosh"], "kai:smirk breaking fourth wall")


def build():
    lines = []
    n = 0
    for sc in SCENES:
        for ln in sc["lines"]:
            n += 1
            lines.append({"id": f"L{n:03d}", "scene": sc["scene"], **ln})
    words = sum(len(re.findall(r"[A-Za-z0-9']+", l["text"])) for l in lines)
    too_long = [l["id"] for l in lines if len(l["text"].split()) > 20]
    data = {"title": "I Became the Extra Who Dies in Chapter 3 — So I Broke the Plot",
            "scenes": [{k: v for k, v in sc.items() if k != "lines"} for sc in SCENES],
            "lines": lines, "word_count": words}
    (HERE / "script.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    md = [f"# {data['title']}", "", f"Words: {words} · Lines: {len(lines)}", ""]
    for sc in SCENES:
        md += [f"## {sc['scene']} — {sc['title']}", ""]
        for l in [x for x in lines if x["scene"] == sc["scene"]]:
            who = {"Kai_inner": "Kai (thinks)"}.get(l["speaker"], l["speaker"])
            md.append(f"- **{who}** _({l['emotion']})_: {l['text']}")
        md.append("")
    (HERE / "script.md").write_text("\n".join(md))
    print(f"lines={len(lines)} words={words} over20={too_long}")
    for sc in SCENES:
        w = sum(len(x["text"].split()) for x in sc["lines"])
        print(f"  {sc['scene']:<12} {w:4d} words  ~{w / 150:.1f} min")


if __name__ == "__main__":
    build()
