# UNWRITTEN Ep. 12 — part 1 (days 61–67: the key, the Tower, the outline, the sketch, the deleted queen). Executed by build_script.py.

# ---------------------------------------------------------------------------
scene("s01_hook", "Hook: two Luciens", "manor_night", "tension_pulse")
L("Kai_inner", "Night sixty-eight. The top of the Tower of Drafts. Paper falling like snow. And two crown princes.", "quiet",
  ["wind", "paper_rustle"], "tower_night | kai:serious closeup flags24")
L("Kai_inner", "One of them was ours. Tired. Bleeding a little. Wearing Elsa's scarf, badly.", "tense",
  [], "tower_night | lucien:pain closeup flags1")
L("Kai_inner", "The other one was perfect. Grey ink for hair. Red eyes. Not a single wrinkle. Not a single flag.", "dread",
  ["sub_drop"], "tower_night | draft:smirk closeup | red_light")
L("DraftLucien", "Kneel, copy. She wrote me first. She loved me first. You are what she settled for.", "cold",
  [], "tower_night | draft:angry closeup | red_light")
L("Lucien", "Funny. That's exactly what my tutors used to say. You'd have got along.", "dry",
  [], "tower_night | lucien:smirk closeup flags1")
L("Kai_inner", "And on a balcony above us, reading a book with his feet up, the Prince of Valdren. Waiting for the ending.", "dread",
  ["page_turn"], "tower_night | cassius:smirk flags0")
L("Cassius", "Don't mind me, butler. I've read both versions. I'm only here to see which one the story keeps.", "smirk",
  [], "tower_night | cassius:smirk closeup flags0")
L("System", "Difficulty: Hell. World collapse in thirty-two days.", "cold", ["system_chime", "glitch"],
  "tower_night | ui:collapse 32")
L("none", "", "neutral", ["impact_big", "whoosh"], "series_logo", dur=3.2)
L("Kai_inner", "Seven days earlier.", "calm", ["page_turn"], "page_turn | title:SEVEN DAYS EARLIER")

# ---------------------------------------------------------------------------
scene("s02_key", "Day 61: the key", "manor_day", "investigation")
L("Kai_inner", "Day sixty-one. We came home from Lark with a goat, a sworn oath, and a key nobody wanted to touch.", "calm",
  ["footsteps"], "manor_gate_day | kai:calm flags22")
L("Kai_inner", "Elsa wanted to boil it. Seren wanted to frame it. The goat wanted to eat it. The goat lost the vote.", "smirk",
  ["comedic_sting"], "kitchen | elsa:serious flags2")
L("Seren", "Ink-black iron. A tower on the bow. Three teeth. This is chapter three twenty-five, Kai. The Tower of Drafts.", "serious",
  [], "library | seren:serious closeup")
L("Seren", "In the book, it's only one page. The hero opens a door and sees everything the author threw away.", "serious",
  [], "library | seren:serious closeup")
L("Seren", "Then he closes the door, and it's never mentioned again. I always hated that page. It was lazy.", "dry",
  [], "library | seren:smirk closeup")
L("Kai_inner", "The headmaster came down from the Archive that afternoon. Corvin never comes down. He brought his own chair.", "tense",
  ["footsteps_slow"], "library | corvin:serious")
L("Corvin", "A draft is a life that was started and stopped. It doesn't rot. It waits. And it is very, very hungry.", "dread",
  [], "library | corvin:serious closeup")
L("Corvin", "When a draft meets the version that replaced it, it wants its place back. That is the only thing it wants.", "dread",
  ["sub_drop"], "library | corvin:serious closeup | red_light")
L("Kai_inner", "I looked at Lucien. For the first time since day forty-nine, the flag over his head moved.", "dread",
  ["heartbeat"], "library | lucien:serious closeup flags1 | red_light")
L("System", "Lucien. Flag one. Replaced by Draft One.", "cold", ["system_chime", "glitch"], "library | ui:event red")
L("Lucien", "Well. It's nice to finally know what it says. I'd been imagining something with a horse.", "dry",
  [], "library | lucien:smirk closeup flags1")
L("Corvin", "Three teeth. The key opens for three. No more. The Tower is very strict about its guest list.", "serious",
  [], "library | corvin:calm closeup")
L("Rook", "Three. A prince, a thief, and a butler. Sounds like the start of a joke. Let's go be the joke.", "smirk",
  [], "library | rook:smirk closeup flags1")
L("Elsa", "Highness. You will come back with the same number of fingers. Kai, you will count them. Rook, you will count Kai.", "serious",
  [], "kitchen | elsa:serious closeup flags2")
L("Kai_inner", "Celia came by before sunset with a blessing. It bounced off me, as always. Hell rule one. No healing for the Reader.", "deadpan",
  ["magic_hum"], "cathedral | celia:calm flags4")
L("Celia", "It still works on them. A prince and a thief, blessed by the Church. My bishops would faint. I'm going to tell them anyway.", "smirk",
  [], "cathedral | celia:smirk closeup flags4")
L("Celia", "And Kai. Paper burns, but it also remembers. Whatever you see up there, it was loved once. Be kind to it.", "serious",
  [], "cathedral | celia:serious closeup flags4")
L("Kai_inner", "I didn't know yet how much I'd need that sentence. Saints are annoying like that.", "thoughtful",
  [], "cathedral | kai:thoughtful closeup flags22")
L("Kai_inner", "And at dawn, Hal was waiting at the gate again. Twice in one month. People were starting to talk.", "warm",
  ["birds"], "training_yard | hal:calm flags1")
L("Hal", "Margin boy. Never fight anything that can't get tired. You'll lose. Find out what it can't do instead.", "calm",
  [], "training_yard | hal:calm closeup flags1")

# ---------------------------------------------------------------------------
scene("s02b_roof", "Night 61: the roof, again", "manor_night", "resolve")
L("Kai_inner", "That night, the roof. Again. It was becoming a tradition. Elsa had started leaving a blanket up there.", "warm",
  ["wind"], "tower_night | lucien:calm flags1")
L("Kai_inner", "Lucien brought the blue cup. Rook brought a deck of cards. I brought my ribs, which still came everywhere with me.", "smirk",
  [], "tower_night | rook:smirk flags1")
L("Lucien", "Kai. If I meet him. The first me. What if he's better? What if everyone likes him more?", "quiet",
  [], "tower_night | lucien:sad closeup flags1")
L("Rook", "Then we'll take him to Lark and see if he can bluff. If he can't, he's not better. That's science.", "smirk",
  [], "tower_night | rook:smirk closeup flags1")
L("Kai", "Young master. In the book, nobody ever asked you what you wanted. Here, Elsa asks you every morning. About breakfast.", "warm",
  [], "tower_night | kai:smile closeup flags22")
L("Lucien", "That's true. And I always say porridge. And she always makes eggs. It's the best part of my day.", "smile",
  [], "tower_night | lucien:smile closeup flags1")
L("Kai_inner", "Rook dealt three cards face down. Nobody looked. We just sat there. Three idiots on a roof, not playing.", "warm",
  ["cards"], "tower_night | gold_light")
L("Rook", "Brothers' rule. Whoever comes back from the Tower last buys jam for a month. Elsa's prices.", "smirk",
  [], "tower_night | rook:smile closeup flags1")
L("Lucien", "Elsa's jam isn't for sale.", "dry", [], "tower_night | lucien:smirk closeup flags1")
L("Rook", "Exactly. So nobody comes back last. We all come back together. I'm a genius.", "smile",
  [], "tower_night | rook:smile closeup flags1 | gold_light")

# ---------------------------------------------------------------------------
scene("s03_door", "Day 62: the door", "archive", "dark_pad")
L("Kai_inner", "Day sixty-two. North of the capital, in a field where nothing had ever stood, there was a tower.", "awed",
  ["wind"], "drafts_tower | red_light")
L("Kai_inner", "Made of paper. Stacked pages, a thousand floors high, rustling in a wind that wasn't blowing.", "awed",
  ["paper_rustle"], "drafts_tower")
L("Kai_inner", "The key turned by itself. Like it had been waiting for this lock longer than we'd been alive.", "tense",
  ["door_creak", "sub_drop"], "drafts_tower | kai:tense flags22")
L("System", "Entering chapter three hundred and twenty-five. Guests detected: Lucien. Rook. Third guest: character not found.", "cold",
  ["system_chime", "glitch"], "drafts_tower | ui:event red")
L("Kai_inner", "Of course. I'm not in the book. So I'm not in any draft either. The Tower simply couldn't see me.", "thoughtful",
  [], "drafts_tower | kai:thoughtful closeup flags22")
L("Rook", "Brother. You're invisible to paper. Do you understand what a cheater could do with that? Don't answer. I'll dream about it.", "smirk",
  [], "drafts_tower | rook:smirk closeup flags1")

# ---------------------------------------------------------------------------
scene("s03b_unfinished", "Day 62: the unfinished", "archive", "tension_pulse")
L("Kai_inner", "Behind the door was a staircase. And on every step, someone was sitting. Grey. Faceless. Half-drawn.", "dread",
  ["paper_rustle", "sub_drop"], "drafts_tower | hollow:calm | red_light")
L("Corvin", "Characters an author started and abandoned. Don't let them touch you. They'll try to finish themselves with you.", "dread",
  [], "letter | text:Don't let the unfinished / touch you. / They will try to / finish themselves / with you. — C.")
L("Kai_inner", "They turned toward Lucien first. A prince is very finished. Very tempting. Then toward Rook.", "tense",
  ["whoosh"], "drafts_tower | hollow:angry | red_light")
L("Kai_inner", "They didn't turn toward me at all. They looked straight through me. Like I was a stain on the page.", "thoughtful",
  [], "drafts_tower | kai:thoughtful closeup flags22")
L("Kai", "Young master. Rook. Hold my hands. Close your eyes. Walk exactly where I walk.", "calm",
  [], "drafts_tower | kai:serious closeup flags22")
L("Rook", "Brother, if this is a trick to hold my hand, you could have just asked.", "smirk",
  [], "drafts_tower | rook:smirk closeup flags1")
L("Kai_inner", "Three hundred steps. Grey fingers reaching. And every time they reached, they found only me. And I wasn't there.", "tense",
  ["footsteps_slow", "heartbeat"], "drafts_tower | kai:tense closeup flags22 | red_light")
L("Kai_inner", "So their hands slid off. Like rain off a window. The paper couldn't hold onto something it had never written.", "awed",
  ["paper_rustle"], "drafts_tower | hollow:shock")
L("Lucien", "Kai. That was the most terrifying walk of my life. And I've walked into a cathedral with Celia's carriage chasing me.", "dry",
  [], "drafts_tower | lucien:shock closeup flags1")
L("Kai", "You did very well, young master. You only screamed twice.", "deadpan", [], "drafts_tower | kai:deadpan closeup flags22")
L("Lucien", "That was Rook.", "dry", ["comedic_sting"], "drafts_tower | lucien:smirk closeup flags1")
L("Rook", "It was a manly scream. A tactical scream. It confused them.", "smirk", [], "drafts_tower | rook:smirk closeup flags1")

# ---------------------------------------------------------------------------
scene("s04_outline", "Days 62–63: the outline", "archive", "investigation")
L("Kai_inner", "The first floor was the outline. The whole world on index cards. Pinned to a wall. Connected with red string.", "awed",
  ["paper_rustle"], "tower_outline")
L("Kai_inner", "Every card was a person. Every person was three lines long. It's how the author first met all of us.", "quiet",
  [], "tower_outline | gold_light")
L("Kai_inner", "Rook found his card first. He read it. Then he stopped moving. Rook never stops moving.", "sad",
  [], "tower_outline | rook:shock closeup flags1")
L("Rook", "Rook. Funny. Betrays the prince. Drowns. And then in brackets. Make it sad.", "quiet",
  [], "letter | text:ROOK / — funny / — betrays the prince / — drowns / (make it sad)")
L("Rook", "That's it. That's me. Three lines and a note. She didn't even give me a last name.", "sad",
  [], "tower_outline | rook:sad closeup flags1")
L("Kai_inner", "I'd seen that face before. Pip had it, behind the glass in Lark. The face of someone reading their own ending.", "sad",
  [], "tower_outline | kai:sad closeup flags22")
L("Kai_inner", "My class has a long name and one rule. Margin Writer. I can't change the story. But I can write in its margins.", "determined",
  [], "class_card | text:MARGIN WRITER")
L("Kai_inner", "So I took the pencil from my butler's pocket. Every butler has a pencil. It's in the contract. Section four.", "calm",
  [], "tower_outline | kai:determined closeup flags22")
L("Kai", "Two words. In the margin. Next to drowns.", "quiet", ["quill"], "quill_write | text:(he didn't.)")
L("Kai_inner", "The card trembled. The red string went slack. And over Rook's head, the last flag fell like a leaf.", "awed",
  ["magic_flare"], "tower_outline | rook:shock closeup flags0 | gold_light")
L("System", "Margin note accepted. Death flag removed. Rook. Drowns in the river. One to zero.", "cold",
  ["system_chime", "magic_flare"], "tower_outline | ui:flags 0")
L("System", "Hell rule. Every margin has a price. New death flag for the Reader. Twenty-two to twenty-three.", "cold",
  ["system_chime", "glitch"], "tower_outline | kai:pain closeup flags23 | red_light")
L("Rook", "Brother. You just traded a flag for me. Who told you that was a good bet?", "angry",
  [], "tower_outline | rook:angry closeup flags0")
L("Kai", "A gambler I know. He said always bet what you can't lose.", "smirk", [], "tower_outline | kai:smirk closeup flags23")
L("Rook", "That was a joke! Why does nobody understand my jokes are jokes!", "shout", ["comedic_sting"],
  "tower_outline | rook:shock closeup flags0")
L("System", "Bond with Rook deepened. Level up. Level thirty-two.", "cold", ["system_chime"], "tower_outline | ui:level 32")
L("Kai_inner", "Lucien found his card last. It was the biggest card on the wall. Gold ink. Underlined twice.", "tense",
  [], "tower_outline | lucien:serious flags1")
L("Lucien", "Lucien. Perfect. Never tired. Never wants anything. In brackets. Readers will love him.", "quiet",
  [], "letter | text:LUCIEN / — perfect / — never tired / — never wants anything / (readers will love him)")
L("Lucien", "Never wants anything. Kai. I wanted a blue cup. Is that allowed?", "quiet",
  [], "tower_outline | lucien:sad closeup flags1")
L("Kai", "You got a blue cup, young master. It's in your room. Elsa dusts it twice a day.", "warm",
  [], "tower_outline | kai:smile closeup flags23")
L("Lucien", "Then I'm already off the card. Good. I never liked cards. You've all seen me play.", "smirk",
  [], "tower_outline | lucien:smirk closeup flags1")

# ---------------------------------------------------------------------------
scene("s05_sketch", "Days 64–65: draft two", "archive", "light_ostinato")
L("Kai_inner", "The second floor was draft two. A pencil world. Half-drawn houses. And on the right side, nothing. Just the word to do.", "awed",
  ["paper_rustle"], "tower_sketch")
L("Kai_inner", "In draft two, the author had tried writing a comedy. She gave up after nine pages. We found out why very quickly.", "smirk",
  [], "tower_sketch | gold_light")
L("Kai_inner", "Sketch Rook was a pirate captain. On land. With no ship. He was very sad about the ship.", "smirk",
  ["comedic_sting"], "tower_sketch | rook:smirk flags0")
L("Rook", "He's handsome, though. Look at that hat. Brother, can I keep the hat? Can we bribe a drawing?", "smirk",
  [], "tower_sketch | rook:smile closeup flags0")
L("Kai_inner", "Sketch Lucien was a poet. He rhymed sword with sword. Then he rhymed it again. Then he cried about it.", "deadpan",
  [], "tower_sketch | lucien:shock flags1")
L("Lucien", "Cassius told me I wrote him a poem like that when we were nine. I thought he was lying. He wasn't lying.", "dry",
  [], "tower_sketch | lucien:shock closeup flags1")
L("Kai_inner", "And sketch Elsa was a bandit queen. With an eyepatch. And a broom. And forty bandits who were all very clean.", "smirk",
  ["comedic_sting"], "tower_sketch | elsa:smirk flags2")
L("Rook", "Honestly? That's the most realistic one so far.", "deadpan", [], "tower_sketch | rook:deadpan closeup flags0")
L("Kai_inner", "There was no sketch Kai. I looked everywhere. Not in the margins. Not in the to-do list. Not even crossed out.", "quiet",
  [], "tower_sketch | kai:sad closeup flags23")
L("Kai_inner", "It's a strange feeling, walking through every version of a world and not finding yourself in any of them.", "sad",
  [], "tower_sketch | kai:sad closeup flags23")
L("Lucien", "Kai. You're not in the drafts because nobody had to practise you. You just turned up. Finished.", "warm",
  [], "tower_sketch | lucien:smile closeup flags1")
L("Kai", "Young master, I'm the least finished person you know. I have three cracked ribs and twenty-three flags.", "deadpan",
  [], "tower_sketch | kai:deadpan closeup flags23")
L("Lucien", "And yet. Here you are. Unwritten and annoying. My favourite kind of finished.", "smirk",
  [], "tower_sketch | lucien:smirk closeup flags1")
L("Kai_inner", "The stairs to floor three were behind a sketch casino. In draft two, the author really liked casinos.", "deadpan",
  ["chips"], "tower_sketch | kai:deadpan closeup flags23")
L("Kai_inner", "A dealer with no face asked for one hand of cards. Rook sat down before anyone could stop him.", "tense",
  ["cards"], "tower_sketch | rook:serious flags0")
L("Kai_inner", "The dealer's cards were blank. Every single one. The author had never decided what they were.", "thoughtful",
  [], "tower_sketch | rook:smirk closeup flags0")
L("Rook", "Blank cards? Then I declare mine is an ace. Prove it isn't. Go on. I'll wait.", "smirk",
  ["impact"], "tower_sketch | rook:smirk closeup flags0")
L("Kai_inner", "The dealer thought about it for a long time. Then it handed Rook the key and quietly erased itself.", "smirk",
  ["comedic_sting"], "tower_sketch | rook:smile closeup flags0")
L("Rook", "First time I ever won by telling the truth about lying. I feel very strange. Is this growth?", "smirk",
  [], "tower_sketch | rook:smile closeup flags0")
L("System", "Party event complete. Escape draft two. Level up. Level thirty-three.", "cold", ["system_chime"],
  "tower_sketch | ui:level 33")

# ---------------------------------------------------------------------------
scene("s06_cut", "Days 66–67: deleted scenes", "archive", "dark_pad")
L("Kai_inner", "The third floor was deleted scenes. Red lines through everything. Ash in the air. And it was quiet. Too quiet for paper.", "dread",
  ["wind", "sub_drop"], "tower_cut")
L("Kai_inner", "Somebody was sitting by a crossed-out window. A woman with Lucien's hair. And Lucien's eyes. And Lucien's terrible posture when he's sad.", "quiet",
  [], "tower_cut | queen:calm flags0")
L("Lucien", "Mother?", "shock", [], "tower_cut | lucien:shock closeup flags1")
L("Kai_inner", "In the book, the queen dies when Lucien is five. One sentence. Chapter two. Most readers skip it.", "sad",
  ["page_turn"], "book_page | head:CHAPTER_2 | text:THE QUEEN IS DEAD")
L("Queen", "Not mother, darling. A deleted scene of her. In the first draft, I lived. I watched you grow up. I was very annoying about it.", "warm",
  [], "tower_cut | queen:smile closeup")
L("Lucien", "Then why... Why did she cut you?", "sad", [], "tower_cut | lucien:sad closeup flags1")
L("Queen", "Because with me, you were happy. And she needed a hero who was alone. Lonely heroes sell better, I'm told.", "sad",
  [], "tower_cut | queen:calm closeup")
L("Kai_inner", "Lucien sat down on the floor. Like a five-year-old. Like someone had just read him chapter two out loud.", "sad",
  [], "tower_cut | lucien:sad closeup flags1")
L("Queen", "Upstairs is the boy she wanted. Draft one. Perfect. He never cries. He never asks for anything. He frightens me.", "serious",
  [], "tower_cut | queen:serious closeup | red_light")
L("Queen", "You are the boy she got. You cry. You steal wine. You climb onto roofs with butlers. What she got is better.", "warm",
  [], "tower_cut | queen:smile closeup | gold_light")
L("Lucien", "How do you know what I do? You're a deleted scene.", "quiet", [], "tower_cut | lucien:sad closeup flags1")
L("Queen", "Deleted scenes can still hear, darling. We're just not allowed to speak. Until someone visits.", "warm",
  [], "tower_cut | queen:smile closeup")
L("Queen", "Tell me about Elsa. Is she still terrifying? Does she still hide jam in the flour bin?", "smile",
  [], "tower_cut | queen:smile closeup")
L("Lucien", "She has a captain's badge now. From the North. She keeps it in her apron. She thinks nobody knows.", "smile",
  [], "tower_cut | lucien:smile closeup flags1")
L("Queen", "Good. Somebody should have a badge in that house. Your father never gave out a single one. He was very stingy with praise.", "warm",
  [], "tower_cut | queen:smile closeup")
L("Lucien", "He still is. He told me last month that my sword work was adequate. I nearly fainted.", "dry",
  [], "tower_cut | lucien:smirk closeup flags1")
L("Kai_inner", "They talked for an hour. About nothing. Breakfast. Horses. Which tutor had the worst wig. I've never seen him laugh like that.", "warm",
  [], "tower_cut | lucien:smile closeup flags1 | gold_light")
L("Kai_inner", "Rook sat next to me on a crossed-out bench. He didn't say a word. For Rook, that's a speech.", "warm",
  [], "tower_cut | rook:calm flags0")
L("Queen", "When you meet him, don't try to be better than him. You'll lose. Ask him what he wants. He won't know.", "serious",
  [], "tower_cut | queen:serious closeup")
L("Kai_inner", "Never fight anything that can't get tired. Find out what it can't do instead. Hal and a deleted queen. Same lesson.", "thoughtful",
  [], "tower_cut | kai:thoughtful closeup flags23")
L("Kai_inner", "She hugged him. Lucien. Not me. But she looked over his shoulder at me and mouthed two words. Thank you.", "warm",
  [], "tower_cut | queen:smile closeup | gold_light")
L("System", "Bond with Lucien deepened. Hidden memory unlocked. The margins remember. Level up. Level thirty-four.", "cold",
  ["system_chime"], "tower_cut | ui:level 34")

# ---------------------------------------------------------------------------
scene("s07_stairs", "Night 67: the stairs", "archive", "resolve")
L("Kai_inner", "That night we sat on the paper stairs, eating Elsa's emergency jam with our fingers. The Tower creaked around us.", "warm",
  ["paper_rustle"], "drafts_tower | rook:smile flags0")
L("Lucien", "What if he's the real one? He's what she wanted. I'm a correction. I'm the version with mistakes.", "quiet",
  [], "drafts_tower | lucien:sad closeup flags1")
L("Rook", "My mum wanted a girl. She got me. She called me her best mistake every day for twelve years.", "warm",
  [], "drafts_tower | rook:smile closeup flags0")
L("Rook", "Then she got Pip, and said she'd been right to wait. But she kept calling me the best mistake. So.", "smirk",
  [], "drafts_tower | rook:smirk closeup flags0")
L("Kai", "Young master. Nobody climbs onto a roof for a draft. They climb for you. I've checked. Twice. With broken ribs.", "warm",
  [], "drafts_tower | kai:smile closeup flags23")
L("Lucien", "You two are the worst brothers. You never let me be dramatic for more than a minute.", "smirk",
  [], "drafts_tower | lucien:smile closeup flags1")
L("Rook", "That's the job, prince. Fifty seconds of drama, then jam. It's in the oath. Small print.", "smirk",
  [], "drafts_tower | rook:smirk closeup flags0")
L("Kai_inner", "Later, when Lucien was asleep on the stairs, Rook sat next to me. He wasn't shuffling. His hands were still.", "quiet",
  [], "drafts_tower | rook:calm closeup flags0")
L("Rook", "Brother. That flag you took for me. If it comes for you, I'm going to be very angry. Just so you know in advance.", "serious",
  [], "drafts_tower | rook:serious closeup flags0")
L("Kai", "Noted. I'll put it in the margins.", "smirk", [], "drafts_tower | kai:smirk closeup flags23")
L("Rook", "Put it in big letters. Underline it. Draw a goat next to it. The goat makes everything official.", "smile",
  [], "drafts_tower | rook:smile closeup flags0 | gold_light")
