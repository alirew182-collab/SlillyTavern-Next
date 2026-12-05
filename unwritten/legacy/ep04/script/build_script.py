"""UNWRITTEN — Episode 4: "I Refuse to Die Meaningfully". Run to regenerate script.json + script.md.

speakers: Kai, Kai_inner, Lucien, Elsa, Seren, Corvin, Dorian, Finn, Hollow, System, none
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = "UNWRITTEN"
EPISODE = 4
TITLE = "I Refuse to Die Meaningfully"
SCENES = []


def scene(sid, title, ambience, music):
    SCENES.append({"scene": sid, "title": title, "ambience": ambience, "music": music, "lines": []})


def L(speaker, text, emotion="neutral", sfx=None, visual="", **kw):
    SCENES[-1]["lines"].append({"speaker": speaker, "text": text, "emotion": emotion,
                                "sfx": sfx or [], "visual": visual, **kw})


# ---------------------------------------------------------------------------
scene("s01_hook", "Cold open: sunset", "fire", "tension_pulse")
L("System", "Chapter three hundred one. Event: the bell tower falls. Casualties: one.", "glitch",
  ["system_chime", "glitch", "sub_drop"], "bell_tower_sunset | ui:timer 0.02 red")
L("Kai_inner", "The Author finally wrote me into the story. As a corpse.", "tense", ["heartbeat_fast"],
  "bell_tower_sunset | kai:shock")
L("Kai_inner", "A beautiful, meaningful death. And I want none of it.", "determined", ["silence", "impact_big"],
  "bell_tower_sunset | kai:angry closeup | impact_frame")
L("none", "", "neutral", ["impact_big", "riser_short"], "series_logo", dur=4.2)
L("Kai_inner", "Three days. One chapter. Let me show you how I tried to cheat death.", "dry",
  ["whoosh", "page_turn"], "page_turn | title:THREE DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_chapter", "Chapter 301 arrives", "manor_dawn", "dark_pad")
L("Kai_inner", "The morning after the Manuscript, the Academy woke up to snow. Except it wasn't snow.", "awed",
  ["wind", "paper_rustle"], "academy | pages")
L("Kai_inner", "It was paper. Thousands of pages, falling from a clear blue sky.", "awed",
  ["paper_rustle"], "academy | pages wide")
L("Finn", "Kai! It's raining homework! Is this normal? This feels like it shouldn't be normal!", "panic",
  ["comedic_sting"], "academy | finn:shock")
L("Kai_inner", "I caught one page. At the top, in handwriting I'd seen once before. Chapter three hundred one.", "tense",
  ["sub_drop"], "draft_page | text:CHAPTER 301")
L("Kai_inner", "The Author was writing the next chapter. Live. And the pages were falling into the world as they were written.", "awed",
  [], "academy | pages")
L("Kai_inner", "Students were grabbing pages, reading them out loud. Most of them were about Lucien.", "tense",
  ["crowd_panic"], "academy | crowd_silhouettes")
L("Dorian", "Listen to this. The young lord's flame will one day light the whole kingdom. Disgusting. Very flattering.", "dry",
  [], "academy | dorian:smirk")
L("Lucien", "Kai, why is the sky writing nice things about me? Is this your fault again?", "confused", [],
  "academy | lucien:confused")
L("Kai", "For once, no. This one is above my pay grade. Literally above.", "deadpan", [],
  "academy | kai:deadpan")
L("Seren", "Kai. You need to read page nine. Now. Before anyone else does.", "serious", ["footsteps_run"],
  "academy | seren:serious")
L("Kai_inner", "Seren had already read every page. Her face told me how it ended before the paper did.", "dread",
  [], "academy | seren:sad closeup")
L("Kai_inner", "On the third evening, at sunset, the old bell tower collapses.", "dread", ["heartbeat"],
  "draft_page | text:PAGE 9")
L("Kai_inner", "Lucien is standing beneath it. And the butler, Kai, pushes him clear. And is buried under the bell.", "dread",
  ["silence", "sub_drop"], "draft_page | text:PAGE 9 crossed")
L("Kai_inner", "His sacrifice awakens the emperor inside Lucien. The kingdom is saved. Readers weep.", "deadpan",
  [], "draft_page | glow")
L("Kai", "Readers weep. Wonderful. I'd also weep. From under a bell.", "deadpan", ["comedic_sting"],
  "academy | kai:deadpan")
L("Seren", "I've seen this before, in other books. When an author loves a side character, they give him a beautiful death.", "serious",
  [], "academy | seren:serious")
L("Kai", "Then I want the Author to love me a lot less.", "angry", [], "academy | kai:angry")
L("Seren", "Then you need to stop raising death flags.", "serious", [], "academy | seren:serious")
L("Kai_inner", "Death flags. Every reader knows them. The little clichés that mean a character is about to die.", "thoughtful",
  [], "evidence_board | rule flags")
L("Kai_inner", "Never say I'll be right back. Never show a family photo. Never talk about life after the war.", "smirk",
  [], "evidence_board | rule flags")
L("Kai", "Easy. I'll just be the most boring character in this book for three days.", "smirk", [],
  "academy | kai:smirk")
L("Finn", "Kai! After the exams, let's go fishing! Just you and me, when all this is over!", "smile",
  ["footsteps_run"], "academy | finn:smile")
L("System", "Death flag raised. Total death flags: one.", "glitch", ["system_chime", "glitch"],
  "academy | ui:flags 1 red")
L("Kai", "Finn. Buddy. I love you. Please never say when all this is over near me again.", "panic",
  ["comedic_sting"], "academy | kai:shock")
L("System", "Chapter three hundred one is being written. Live chapters cannot be edited.", "cold",
  ["system_chime", "censor_beep"], "academy | ui:locked red")
L("Kai_inner", "I tried the pen anyway. The ink just slid off the page like water off glass.", "tense",
  ["quill", "glitch"], "quill_write | text:Kai does not")
L("System", "Time until sunset of day three: seventy-one hours.", "cold", ["system_chime", "ui_tick_down"],
  "academy | ui:timer 71 red")
L("Kai_inner", "I checked my own status. Above my name, there was a new icon. A tiny red flag.", "dread",
  ["ui_tick"], "academy | ui:flag icon red")
L("System", "Status: marked for a meaningful death. This marker is visible to readers only.", "cold",
  ["system_chime"], "academy | ui:marked red")
L("Kai", "Visible to readers only. So right now, somebody out there knows I'm doomed. Great. Hi.", "deadpan",
  ["comedic_sting"], "kai:closeup")
L("Kai_inner", "Seventy-one hours. A tower. A bell. And a plot that thinks my death is the best thing about me.", "determined",
  [], "academy | kai:determined")
L("Kai_inner", "Fine. I've survived the plot three times. Let's make it four.", "smirk", ["riser_short"],
  "academy | kai:smirk")

# ---------------------------------------------------------------------------
scene("s03_run", "Attempt one: just leave", "garden_day", "light_ostinato")
L("Kai_inner", "Plan A. The simplest plan in the history of survival. Don't be under the tower.", "smirk",
  [], "evidence_board | rule leave")
L("Kai_inner", "If I'm not in the Academy at sunset, the bell can't land on me. Physics. Even books respect physics.", "smirk",
  [], "academy | kai:smirk")
L("Seren", "Books do not respect physics. Chapter twelve has a horse that flies because it's sad.", "dry",
  [], "academy | seren:smirk")
L("Kai", "That horse was emotionally valid and I won't hear otherwise.", "deadpan", ["comedic_sting"],
  "academy | kai:deadpan")
L("Kai_inner", "I packed a bag, borrowed Dorian's horse, and rode out of the Academy gates at noon.", "determined",
  ["footsteps_run", "wind"], "manor_gate_day | kai:determined")
L("Kai_inner", "Three hours of riding. Fields. A river. A village with very suspicious chickens.", "calm",
  ["birds"], "garden_day | wide")
L("Kai_inner", "Then I saw the towers. The Academy towers. In front of me.", "shock", ["sub_drop"],
  "academy | wide")
L("Kai", "No. No, no. I rode the other way. I definitely rode the other way!", "panic", [],
  "academy | kai:shock")
L("System", "Deviation denied. Kai is required in chapter three hundred one.", "cold",
  ["system_chime", "glitch"], "academy | ui:deviation denied red")
L("Kai_inner", "Deviation denied. Same three words from my very first week in this book. I hated them even more now.", "angry",
  [], "academy | kai:angry")
L("Kai_inner", "I tried a boat. The river curved back to the Academy.", "deadpan", ["whoosh"], "montage_triptych")
L("Kai_inner", "I tried a tunnel. It came up in the Academy kitchen.", "deadpan", ["whoosh"], "kitchen | kai:shock")
L("Dorian", "You stole my horse and came back covered in kitchen flour. I'm almost impressed.", "dry",
  [], "academy_hall | dorian:smirk")
L("Kai", "The story won't let me leave. It's like a very clingy ex.", "deadpan", [],
  "academy_hall | kai:deadpan")
L("Dorian", "I don't know what that means. But I respect the sadness in it.", "dry", ["comedic_sting"],
  "academy_hall | dorian:calm")
L("System", "Time until sunset of day three: sixty hours.", "cold", ["system_chime", "ui_tick_down"],
  "academy_hall | ui:timer 60 red")
L("Kai_inner", "Attempt one: failed. But the book had told me something important. It needed me there.", "thoughtful",
  [], "academy_hall | kai:thoughtful")
L("Corvin", "You asked about the old tower, young man. There is a legend. Students tell it to scare first-years.", "calm",
  [], "academy_hall | corvin:calm")
L("Corvin", "The bell only rings once for each person. It rings for the one who was written to fall.", "threat",
  ["bell_distant", "sub_drop"], "academy_hall | corvin:closeup")
L("Kai", "That's a great legend. I hate it. Thank you.", "deadpan", ["comedic_sting"], "academy_hall | kai:deadpan")
L("Kai_inner", "Not Kai the person. Kai the body under the bell.", "dread", [], "kai:closeup")
L("Kai_inner", "So I tried something new. A death only means something if people love you.", "thoughtful", [],
  "academy_hall | kai:thoughtful")
L("Kai_inner", "So for one whole day, I would be unbearable. Rude. Cold. Completely unlovable.", "smirk", [],
  "academy_hall | kai:smirk")
L("Kai", "Finn. Your boots are ugly. Dorian. Your hair looks like a sad carrot.", "angry", [],
  "academy_hall | kai:angry")
L("Finn", "Kai is stressed. Everyone, Kai is stressed! Group hug!", "smile", ["comedic_sting"],
  "academy_hall | finn:smile")
L("Dorian", "He insulted my hair. That means he cares. Butlers only insult people they like.", "dry",
  [], "academy_hall | dorian:calm")
L("System", "Character relationships increased. Death flags: three.", "glitch", ["system_chime", "glitch"],
  "academy_hall | ui:flags 3 red")
L("Kai_inner", "Three. My plan to be unlovable had made me more lovable. This book had no respect for strategy.", "deadpan",
  [], "academy_hall | kai:deadpan")

# ---------------------------------------------------------------------------
scene("s04_tower", "Attempt two: no tower, no bell", "garden_day", "investigation")
L("Kai_inner", "Plan B. If I can't leave the scene, I'll delete the scene. No tower, no bell, no tragic death.", "determined",
  [], "evidence_board | rule tower")
L("Kai_inner", "The old bell tower stood at the Academy's edge. Four hundred years old. Held together by vines and pride.", "calm",
  ["wind"], "bell_tower | wide")
L("Finn", "You want to knock down a tower? I'm in. I've always wanted to knock down a tower.", "smile",
  [], "bell_tower | finn:smile")
L("Dorian", "For the record, I'm only here to watch the butler fail.", "dry", [], "bell_tower | dorian:smirk")
L("Seren", "For the record, Dorian brought three hammers.", "dry", ["comedic_sting"], "bell_tower | seren:smirk")
L("Kai_inner", "We worked all night. Hammers, ropes, and one very confused janitor.", "smirk",
  ["impact_soft", "impact_soft", "crash"], "bell_tower | kai:smirk")
L("Dorian", "Why do you care so much about this tower, butler? Honestly.", "serious", [], "bell_tower | dorian:serious")
L("Kai", "Because I read a story where it falls on someone I care about.", "quiet", [], "bell_tower | kai:calm")
L("Dorian", "Then I'll hit it harder.", "determined", ["impact"], "bell_tower | dorian:determined")
L("Kai_inner", "Dorian of House Hale. Rival. Jerk for two hundred chapters. Swinging a hammer at a tower for me.", "warm",
  [], "bell_tower | dorian:determined")
L("Kai_inner", "By dawn, the top of the tower was rubble. The bell was in the grass, on its side. Harmless.", "relieved",
  ["impact"], "bell_tower | broken")
L("Kai", "No tower. No bell. No meaningful death. Goodnight, everyone.", "smirk", [],
  "bell_tower | kai:smirk")
L("Kai_inner", "I slept for three hours. When I woke up, Finn was shaking my shoulder.", "calm", [],
  "servant_room | finn:shock")
L("Finn", "Kai. You need to see this. The tower. It's... it's back.", "fear", [], "servant_room | finn:shock closeup")
L("Kai_inner", "The tower stood exactly where it always had. Every stone. Every vine. The bell, hanging at the top.", "dread",
  ["sub_drop", "bell_distant"], "bell_tower | wide")
L("Kai_inner", "Taller than yesterday. Like the story had rebuilt it overnight, and made it a little bigger out of spite.", "dread",
  [], "bell_tower | kai:shock")
L("Kai_inner", "Okay. If the butler has to stand under the bell, I'd just stop being the butler.", "thoughtful",
  [], "academy_hall | kai:thoughtful")
L("Kai", "Headmaster, I resign as Lucien's attendant. Effective immediately. Please assign someone stronger.", "nervous",
  ["quill"], "academy_hall | kai:nervous | corvin:calm")
L("System", "Role transfer rejected. Kai is the butler of chapter three hundred one.", "cold",
  ["system_chime", "censor_beep"], "ui:rejected red")
L("Kai_inner", "The resignation letter turned into a blank page in Corvin's hands. Again. This book loves blank pages.", "deadpan",
  ["paper_rustle"], "letter | text_fade")
L("Corvin", "The tower is a protected landmark. And apparently, it has strong feelings about being destroyed.", "dry",
  [], "academy_hall | corvin:calm")
L("Corvin", "Whoever did this has detention. Forever. Starting yesterday.", "dry", ["comedic_sting"],
  "academy_hall | corvin:closeup")
L("Elsa", "So this is where you've been hiding. Breaking architecture.", "dry", ["footsteps"],
  "academy_hall | elsa:smirk")
L("Kai", "Elsa! What are you doing here?", "shock", [], "academy_hall | kai:shock")
L("Elsa", "Lucien sent a letter. It said, Kai is acting strange, please come. Underlined three times.", "serious",
  [], "academy_hall | elsa:serious")
L("Elsa", "Now. Tell me what's going to happen at sunset. And don't you dare say nothing.", "serious",
  [], "academy_hall | elsa:serious closeup")
L("Kai_inner", "I couldn't say it. Spoiler blocked. So I showed her the page instead.", "quiet",
  ["paper_rustle"], "draft_page | text:PAGE 9 crossed")
L("Kai_inner", "Elsa read it twice. Then she folded it into a very small square. And said nothing for a long time.", "quiet",
  [], "academy_hall | elsa:sad")
L("Elsa", "When I was young, I served a lady who died saving her children. Everyone called it beautiful.", "quiet",
  [], "academy_hall | elsa:sad closeup")
L("Elsa", "The children grew up without her. Nobody calls that beautiful.", "quiet", [], "academy_hall | elsa:sad")
L("Kai_inner", "I had never heard Elsa talk about her past. Not in this world. Not in the book.", "quiet",
  [], "kai:closeup")
L("Elsa", "Then we make sure the page is wrong. That's all.", "determined", [], "academy_hall | elsa:determined")
L("System", "Time until sunset of day three: forty-two hours.", "cold", ["system_chime", "ui_tick_down"],
  "academy_hall | ui:timer 42 red")
L("Kai_inner", "That night I climbed the tower alone. I wanted to look my killer in the eye.", "tense",
  ["footsteps_slow", "wind"], "bell_tower | kai:tense")
L("Kai_inner", "Up close, the bell was covered in tiny engraved names. Hundreds of them.", "dread",
  ["bell_distant"], "bell_closeup")
L("Kai_inner", "Every name was crossed out. Every character who had ever been written to fall.", "dread",
  ["heartbeat"], "bell_closeup")
L("Kai_inner", "And at the very bottom, one empty space. As I watched, a scratch appeared in the bronze. The letter K.", "dread",
  ["silence", "sub_drop"], "bell_closeup | letter_k")
L("Kai", "Absolutely not. You don't get to engrave me.", "angry", [], "bell_tower | kai:angry closeup")
L("Kai_inner", "I spent an hour polishing the K off the bell. Level three silverware skill. It came back by morning.", "deadpan",
  ["cutlery", "comedic_sting"], "bell_closeup | letter_k")

# ---------------------------------------------------------------------------
scene("s05_hollow", "Attempt three: make him not need saving", "manor_night", "tension_pulse")
L("Kai_inner", "Plan C. The page says I die saving Lucien. So what if Lucien doesn't need saving?", "thoughtful",
  [], "evidence_board | rule strong")
L("Kai_inner", "If he's strong enough to dodge a falling bell by himself, my heroic death has no job to do.", "smirk",
  [], "garden_day | kai:smirk")
L("Kai", "Young master. Speed training. Starting now. Dodge this.", "smirk", ["whoosh"],
  "garden_day | kai:smirk | lucien:calm")
L("Lucien", "Was that a pillow? Did you just throw a pillow at the future emperor?", "angry", ["impact_soft"],
  "garden_day | lucien:angry")
L("Kai", "A falling bell will not be as polite as a pillow. Again.", "serious", ["whoosh"],
  "garden_day | kai:serious")
L("Kai_inner", "We trained for a whole day. Pillows. Then buckets. Then Dorian, who volunteered with suspicious enthusiasm.", "smirk",
  ["impact_soft", "comedic_sting"], "montage_triptych")
L("Elsa", "Your footwork is sloppy, young master. And Kai, you throw like a decorative vase.", "dry",
  ["footsteps"], "garden_day | elsa:smirk")
L("Kai_inner", "By evening, Elsa was running the training. She was terrifying. Lucien dodged everything.", "warm",
  ["whoosh", "whoosh"], "garden_day | lucien:determined")
L("Lucien", "Kai. Why are you doing this? You've been strange since the paper started falling.", "serious",
  [], "garden_night | lucien:serious")
L("Kai", "I just want you to be able to survive anything. Even if I'm not there.", "quiet", [],
  "garden_night | kai:calm")
L("Lucien", "You'll be there. You're always there. That's the annoying part.", "smile", [],
  "garden_night | lucien:smile")
L("Kai_inner", "I didn't answer. I didn't trust my voice.", "sad", [], "kai:closeup")
L("Kai_inner", "That night, the story answered for me.", "dread", ["sub_drop", "wind"], "garden_night | wide")
L("Kai_inner", "Something walked out of the falling paper. A shape made of crossed-out sentences.", "dread",
  ["glitch", "paper_rustle"], "garden_night | hollow:silhouette")
L("Hollow", "The chapter. Requires. A sacrifice.", "threat", ["glitch", "sub_drop"],
  "garden_night | hollow:closeup")
L("Kai_inner", "It had no face. Just words, scribbled over and over, until they became black.", "dread",
  ["heartbeat"], "garden_night | hollow:closeup")
L("Seren", "That's a Hollow. Every deleted draft leaves one behind. They try to force the story back on track.", "fear",
  [], "garden_night | seren:shock")
L("Hollow", "The emperor must break. The butler must fall.", "threat", ["blade_swing", "impact"],
  "garden_night | hollow:angry | speed_lines")
L("Kai_inner", "It went straight for Lucien. Not to kill him. To hurt him. To make him need saving.", "panic",
  ["impact"], "garden_night | lucien:shock")
L("Kai_inner", "I had no mana. No sword. Just one skill that had saved me once before.", "determined",
  [], "kai:determined")
L("System", "Skill activated: Polishing silverware. Level three.", "cold", ["system_chime", "ui_tick"],
  "garden_night | ui:skill silverware lvl3")
L("Kai_inner", "I grabbed Dorian's sword and polished the blade until it was a mirror. Then I held it up.", "determined",
  ["cutlery", "magic_flare"], "garden_night | silver_tray glint")
L("Kai_inner", "The Hollow saw itself. All those crossed-out words. And it flinched, like it hated what it was.", "awed",
  ["glitch"], "garden_night | hollow:shock")
L("Dorian", "Did you just weaponize polishing?", "shock", [], "garden_night | dorian:shock")
L("Kai", "Every skill is a combat skill if you're desperate enough.", "smirk", [],
  "garden_night | kai:smirk")
L("Lucien", "Get back!", "shout", ["magic_flare", "impact_big"], "garden_night | lucien:shout | flame_wall")
L("Kai_inner", "Lucien's flame lit the whole garden. The Hollow screamed like tearing paper and dissolved.", "awed",
  ["fire_roar", "glass"], "garden_night | blue_flame flame_wall")
L("Kai_inner", "But Lucien's arm was bleeding. And somewhere above us, another page fell from the sky.", "dread",
  ["paper_rustle"], "garden_night | lucien:pain")
L("Lucien", "It's fine. It's just a scratch. Stop looking at me like that.", "pain", [], "garden_night | lucien:pain")
L("Kai_inner", "I wrapped his arm with my own sleeve. My hands were shaking. He noticed.", "quiet", [],
  "kai_hands")
L("Lucien", "Kai. You know how this chapter ends. Don't you?", "serious", [], "garden_night | lucien:serious closeup")
L("Kai", "No. I have no idea. I'm just a butler.", "nervous", [], "garden_night | kai:nervous")
L("Lucien", "You're a terrible liar. You always were.", "sad", ["silence"], "garden_night | lucien:sad")
L("Kai_inner", "I caught it. The ink was still wet.", "dread", [], "draft_page | text:PAGE 9")
L("Kai_inner", "The injured prince cannot run. At sunset, he is trapped. Only the butler can reach him.", "dread",
  ["silence", "sub_drop"], "draft_page | text:PAGE 9 crossed")
L("Kai_inner", "Every time I made Lucien stronger, the story made the danger bigger. It wasn't trying to kill me.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "It was trying to make my death necessary.", "dread", ["heartbeat"], "kai:closeup")
L("System", "Time until sunset of day three: twenty hours.", "cold", ["system_chime", "ui_tick_down"],
  "garden_night | ui:timer 20 red")

# ---------------------------------------------------------------------------
scene("s06_author", "Attempt four: talk to the Author", "manor_night", "investigation")
L("Kai_inner", "Plan D. The craziest one. Ask the person writing my death to please not.", "deadpan",
  [], "servant_room | kai:deadpan")
L("Kai_inner", "My phone still worked. One bar of signal, from a world that wasn't this one.", "tense",
  ["keyboard"], "phone_comment | author_msg")
L("Kai_inner", "I replied to ashfan ninety-nine. Under the chapter where I'd started all this.", "tense",
  ["keyboard"], "phone_comment | typing")
L("Kai_inner", "Please don't kill me. I know it's a good scene. I'd still rather live.", "quiet", ["keyboard"],
  "phone_comment | text:Please don't kill me.")
L("Kai_inner", "Ten minutes. Nothing. Then the phone buzzed.", "tense", ["silence", "heartbeat"],
  "servant_room | kai:tense")
L("Kai_inner", "Every great story needs a death that means something. Readers cry. Readers remember. Readers stay.", "dread",
  ["sub_drop"], "phone_comment | author_reply")
L("Kai_inner", "Then a second message. Longer. Like someone typing at three in the morning.", "quiet",
  ["keyboard"], "phone_comment | author_reply")
L("Kai_inner", "I stopped writing this book six years ago. My best friend loved it. Then she was gone.", "sad",
  [], "phone_comment | author_reply")
L("Kai_inner", "I thought if I wrote a beautiful death, it would mean hers meant something too.", "sad",
  ["silence"], "phone_comment | author_reply")
L("Kai_inner", "The Author wasn't a god, or a villain. Just a person who had been sad for a very long time.", "quiet",
  [], "kai:closeup")
L("Kai", "Readers stay for people who live, too. That's why they kept commenting about the butler.", "angry",
  ["keyboard"], "servant_room | kai:angry")
L("Kai_inner", "I sent it. And then something happened that I didn't expect.", "awed", ["keyboard"],
  "phone_comment | flood")
L("Kai_inner", "Other readers started replying. One. Then ten. Then hundreds.", "awed", ["keyboard", "magic_hum"],
  "phone_comment | flood")
L("Kai_inner", "Let Kai live. Don't you dare kill the butler. I will riot. Hashtag justice for butler number two.", "smirk",
  ["comedic_sting"], "phone_comment | flood")
L("Seren", "You started a fan campaign. From inside the book. That's illegal in at least four genres.", "dry",
  [], "servant_room | seren:smirk")
L("Seren", "Listen to this one. If the butler dies, I'm dropping this novel and moving to a cabin in the woods.", "smirk",
  [], "phone_comment | flood")
L("Seren", "And this one. Butler number two has done more for this plot than the plot.", "smile", [],
  "phone_comment | flood")
L("Dorian", "Are there any comments about me? Dorian? Tall, handsome, misunderstood?", "smirk", [],
  "servant_room | dorian:smirk")
L("Seren", "One. It says, Dorian's hair looks like a sad carrot.", "dry", ["comedic_sting"],
  "servant_room | seren:smirk")
L("Dorian", "That was Kai! Kai said that! Kai is the reader!", "angry", [], "servant_room | dorian:angry")
L("Kai_inner", "Then one last reply. From the Author.", "tense", ["silence"], "phone_comment | author_reply")
L("Kai_inner", "Okay. Convince me. Show me a better chapter by sunset. If it's better, I'll keep it.", "awed",
  ["impact_big", "magic_hum"], "phone_comment | author_reply | impact_frame")
L("Kai_inner", "A better chapter. Not a chapter where I survive. A chapter that's better.", "thoughtful",
  [], "kai:closeup")
L("Kai_inner", "Every writer knows the difference. Survival is cheap. A good scene is earned.", "thoughtful",
  [], "kai:thoughtful | rim_light gold")
L("Elsa", "So what is a better chapter, Kai?", "serious", [], "servant_room | elsa:serious")
L("Kai", "I don't know yet. But I know who's in it. All of us.", "determined", [],
  "servant_room | kai:determined")
L("Kai_inner", "Before midnight, I wrote one more message. Not to the Author. To my mom.", "quiet",
  ["keyboard"], "memory_photo | glow")
L("Kai_inner", "I'm okay. I made friends. I'm trying very hard not to die. I miss your terrible coffee.", "sad",
  [], "memory_photo | glow")
L("Kai_inner", "No signal. The message never sent. I knew it wouldn't. I wrote it anyway.", "sad",
  [], "phone_comment")
L("Kai_inner", "We spent the last night planning. Seren with her calendar. Elsa with her lists. Dorian complaining.", "warm",
  ["clock"], "calendar")
L("Kai_inner", "Finn fell asleep on a map. Lucien didn't sleep at all.", "warm", [], "servant_room | lucien:calm")
L("Lucien", "Kai. Whatever happens at sunset. I'm not letting you play the hero alone.", "serious", [],
  "servant_room | lucien:serious closeup")
L("Kai", "I'm not playing the hero. I'm the butler. Butlers make sure everyone gets home.", "warm", [],
  "servant_room | kai:calm")
L("Kai_inner", "After midnight, I found Seren on the roof, watching the pages fall in the moonlight.", "quiet",
  ["wind"], "garden_night | seren:calm")
L("Seren", "In my world, I was a nurse. Night shifts. I read web novels on my breaks to stay awake.", "quiet",
  [], "garden_night | seren:calm closeup")
L("Seren", "I always skipped the death scenes. I'd seen enough of the real ones.", "sad", [],
  "garden_night | seren:sad")
L("Kai", "Then tomorrow, let's write a chapter you won't want to skip.", "warm", [], "garden_night | kai:calm")
L("System", "Time until sunset of day three: two hours.", "cold", ["system_chime", "ui_tick_down"],
  "servant_room | ui:timer 2 red")

# ---------------------------------------------------------------------------
scene("s07_sunset", "Sunset", "fire", "climax")
L("Kai_inner", "Sunset. Day three. The sky was the color of an open wound.", "dread", ["wind", "bell_distant"],
  "bell_tower_sunset | wide")
L("Kai_inner", "And of course, despite everything, we were all standing at the bell tower. The story always gets its way.", "tense",
  [], "bell_tower_sunset | kai:tense")
L("Kai_inner", "Hollows poured out of the falling pages. Dozens of them. Crossed-out faces. Crossed-out futures.", "panic",
  ["glitch", "paper_rustle"], "bell_tower_sunset | crowd_silhouettes")
L("Dorian", "Finn, behind me! Seren, left side!", "shout", ["blade_draw", "impact"],
  "bell_tower_sunset | dorian:determined")
L("Seren", "I've got the left! Elsa, the stairs!", "shout", ["magic_flare"], "bell_tower_sunset | seren:shout")
L("Elsa", "Nobody touches my students!", "shout", ["impact", "blade_swing"], "bell_tower_sunset | elsa:angry")
L("Finn", "Mom said I talk too much to be a knight. Watch me!", "shout", ["impact", "blade_swing"],
  "bell_tower_sunset | finn:determined | speed_lines")
L("Kai_inner", "Finn. The boy who should have died in chapter forty-one. Swinging a training sword at a living nightmare.", "awed",
  [], "bell_tower_sunset | finn:determined")
L("Seren", "Next wave from the east! I read this part! Twice!", "shout", ["magic_flare"],
  "bell_tower_sunset | seren:determined")
L("Kai_inner", "Everyone fought. Exactly like the plan. And still, the story found its scene.", "dread",
  ["heartbeat_fast"], "bell_tower_sunset | kai:tense")
L("Hollow", "A story without a sacrifice is unfinished. Unfinished stories die. We are only helping.", "threat",
  ["glitch", "sub_drop"], "bell_tower_sunset | hollow:closeup")
L("Kai", "Then this story is going to be very unfinished, and very alive.", "angry", [],
  "bell_tower_sunset | kai:angry")
L("Kai_inner", "A Hollow hit Lucien's injured arm. He went down. Right beneath the tower.", "panic",
  ["impact"], "bell_tower_sunset | lucien:pain")
L("System", "Chapter three hundred one. Final scene. Sixty seconds.", "glitch",
  ["system_chime", "glitch", "riser_long"], "bell_tower_sunset | ui:timer 0.017 red")
L("Kai_inner", "Above us, the old bell groaned. The beams cracked. The tower began to lean.", "panic",
  ["crash", "sub_drop"], "bell_tower_sunset | cracks")
L("Kai_inner", "And my body moved, just like page nine said it would. Toward Lucien.", "panic", ["footsteps_run"],
  "bell_tower_sunset | kai:determined | speed_lines")
L("Kai_inner", "I pushed him clear. I was standing exactly where the book wanted me.", "dread", ["impact"],
  "bell_tower_sunset | kai:shock")
L("Kai_inner", "The bell was falling. I had the pen in my hand. Five percent. Maybe twenty words.", "tense",
  ["silence"], "quill | glow")
L("Kai_inner", "I couldn't write: Kai survives. Authors can't edit themselves. I'd learned that the hard way.", "tense",
  [], "kai:closeup")
L("Kai_inner", "Three death flags. A beloved character. A tragic sunset. Everything the Author wanted.", "tense",
  [], "bell_tower_sunset | ui:flags 3 red")
L("Kai_inner", "And then I remembered what Elsa said. Nobody calls that beautiful.", "quiet", ["silence"],
  "kai:closeup")
L("Kai_inner", "But I could write about someone else. Someone who had been watching me save him for months.", "determined",
  ["riser_short"], "kai:determined | rim_light cyan")
L("Kai", "And this time, the prince saved the butler.", "shout", ["impact_big"],
  "quill_write | text:And this time, the prince saved the butler. | impact_frame")
L("Lucien", "Kai!", "shout", ["magic_flare", "impact_big"], "bell_tower_sunset | lucien:shout | flame_wall")
L("Kai_inner", "Blue fire. Everywhere. Lucien's flame caught the bell in the air. Two tons of bronze, frozen in light.", "awed",
  ["fire_roar", "magic_hum"], "bell_tower_sunset | blue_flame flame_wall")
L("Kai_inner", "And then he pulled me out of the rubble with his good arm, shouting my name like a curse.", "awed",
  ["crash"], "bell_tower_sunset | lucien:angry")
L("Lucien", "You idiot! You absolute idiot butler! You were going to let it fall on you!", "angry", [],
  "bell_tower_sunset | lucien:angry closeup")
L("Lucien", "You don't get to be a beautiful page in somebody's book. You're my friend. That's your whole job.", "sad",
  [], "bell_tower_sunset | lucien:sad closeup")
L("Kai", "In my defense, it was a really well-written scene.", "smirk", ["comedic_sting"],
  "bell_tower_sunset | kai:smirk")
L("Kai_inner", "The bell rang once in the air, held by the flame. Then it dissolved into a thousand burning pages.", "awed",
  ["bell_distant", "paper_rustle"], "bell_tower_sunset | pages")
L("Kai_inner", "The Hollows froze. Then they fell apart, like drafts no one needed anymore.", "awed",
  ["glass"], "bell_tower_sunset | red_letters")
L("System", "Chapter three hundred one complete. Casualties: zero.", "cold", ["system_chime", "impact"],
  "bell_tower_sunset | ui:survival 100% gold")
L("Kai_inner", "Zero. I read that line five times. Then I sat down in the rubble and laughed until it hurt.", "relieved",
  [], "bell_tower_sunset | kai:smirk")

# ---------------------------------------------------------------------------
scene("s08_system", "The real System", "manor_dawn", "resolve")
L("Kai_inner", "That night, my phone buzzed one last time.", "calm", ["keyboard"], "phone_comment | author_reply")
L("Kai_inner", "Okay. That was better. The prince saves the butler. I didn't see it coming. Neither will they.", "warm",
  [], "phone_comment | author_reply")
L("Kai_inner", "You live, Kai. But a living character needs a story. So here's yours.", "awed",
  ["magic_hum", "sub_drop"], "phone_comment | author_reply")
L("Kai_inner", "And then the world went blue.", "awed", ["system_chime", "impact_big"], "system_world | glow")
L("System", "Congratulations. Death flag removed. You survived your story.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:named gold")
L("System", "Role updated. Background extra, to: Co-Author.", "cold", ["system_chime", "impact"],
  "system_world | ui:role gold")
L("System", "System fully unlocked. Status, skills, inventory, and quest log now available.", "cold",
  ["system_chime", "ui_tick"], "system_world | ui:status cyan")
L("Kai_inner", "A real System. Not a countdown. Not a warning. A full status screen, like every manhwa protagonist gets.", "awed",
  [], "kai:closeup | rim_light cyan")
L("Kai", "Finally. Only took four near-death experiences and a bell.", "smirk", ["comedic_sting"],
  "kai:smirk")
L("Kai_inner", "I opened my status. Strength: three. Magic: zero. Luck: ninety-nine. Plot armor: one.", "deadpan",
  ["ui_tick"], "system_world | ui:stats cyan")
L("Kai", "Plot armor one. Out of what? Does it go up? Please tell me it goes up.", "panic", ["comedic_sting"],
  "kai:shock")
L("Kai_inner", "Skills: Polishing silverware, level three. Reader's insight. Co-author's pen, five percent.", "smirk",
  ["ui_tick"], "system_world | ui:skills cyan")
L("Kai_inner", "Inventory: one quill. One phone, two percent battery. One extremely tired butler.", "deadpan",
  ["ui_tick"], "system_world | ui:inventory cyan")
L("System", "Death flags removed. Remaining death flags: zero.", "cold", ["system_chime", "ui_tick"],
  "system_world | ui:flags 0 gold")
L("Seren", "Wait. You have a real System now? I've been here two years and I got a calendar and anxiety.", "angry",
  [], "garden_day | seren:angry")
L("Kai", "Maybe you just need to almost die more.", "smirk", [], "garden_day | kai:smirk")
L("Seren", "Absolutely not. Hana is retired from almost dying.", "dry", ["comedic_sting"], "garden_day | seren:smirk")
L("Kai", "Zero. Finn, we can go fishing. Any time. Say whatever you want.", "warm", [],
  "garden_day | kai:smirk | finn:smile")
L("Finn", "When all this is over, let's go fishing!", "smile", [], "garden_day | finn:smile")
L("Kai", "Beautiful. No notes.", "smirk", ["comedic_sting"], "garden_day | kai:smirk")
L("Elsa", "Whatever that blue window is telling you, Kai, it will have to wait until after lessons.", "dry",
  [], "garden_day | elsa:smirk")
L("Kai_inner", "Even the System couldn't beat Elsa's schedule.", "warm", [], "garden_day | wide")
L("Kai_inner", "The next morning, the old bell tower was still standing. Without a bell. Just a quiet stone tower in the sun.", "warm",
  ["birds"], "bell_tower | broken")
L("Kai_inner", "Someone had carved a new name into the doorway. Not crossed out. Kai. In Lucien's terrible handwriting.", "warm",
  [], "bell_tower | lucien:smile")
L("System", "New main quest.", "cold", ["system_chime", "riser_short"], "system_world | ui:quest gold")
L("System", "The Unfinished Ending. This world will collapse if its story is never finished.", "cold",
  ["system_chime", "sub_drop"], "system_world | ui:quest red")
L("System", "Objective: help the protagonist, Lucien, save the world. Time limit: unknown.", "cold",
  ["system_chime", "impact_big"], "system_world | ui:quest gold | impact_frame")
L("Kai_inner", "Help the protagonist save the world. Me. The butler. Butler number two.", "awed", [],
  "kai:closeup")
L("Lucien", "Kai? You're staring at nothing again. Is it the blue window?", "smile", [],
  "garden_day | lucien:smile")
L("Kai", "Young master. How do you feel about saving the world?", "smirk", [], "garden_day | kai:smirk")
L("Lucien", "Do I get to throw pillows at you?", "smirk", [], "garden_day | lucien:smirk")
L("Kai", "Deal.", "smirk", ["comedic_sting"], "garden_day | kai:smirk closeup")
L("Kai", "Season two starts now. If you want to save the world with us... you know what to do.", "smirk",
  ["whoosh"], "kai:smirk breaking fourth wall")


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
