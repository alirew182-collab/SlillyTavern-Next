# part 2 — the kindest man (midpoint) → the bell → fight 2 at the tower → the courier on the roof

# ───────────────────────── S07 THE KINDEST MAN (MIDPOINT) ─────────────────────────
scene("s07", "The kindest man", "interior_dusk", "villain")
B(1.6, "th_room", ["drip", "low_drone"], cam="push", fx=["rain", "flicker"])
L("Narrator", "I didn't see the next part. I learned it later. I'm telling you now, because you deserve to know before I did.", "heavy",
  v="th_room", cam="push", fx=["flicker"])
B(1.8, "th_gloves", ["cloth_drop"], cam="push", fx=["flicker", "slowmo"])
B(1.6, "th_brand", ["hiss_salt", "heartbeat"], cam="push", fx=["darkcore", "drips"])
L("Narrator", "Under the gloves, his palms were black. Not burned. Branded. A ring of black water, sunk into the skin, that never dried.", "cold",
  v="th_brand", cam="push", fx=["drips"])
B(1.4, "th_bowl", ["drip", "chime_soft"], cam="push", fx=["ripple"])
L("YanShu", "Ming. You're late. Tell me what the boy said.", "velvet", v="th_yanshu", cam="push", fx=["ripple"])
L("Tao", "The kitchen cellar. Dry side. And the talisman boy says the bell tower.", "soft", v="th_tao", cam="push")
L("YanShu", "Two doors. Of course. He's counting which one we knock on. Whichever we choose, he'll know who opened it.", "velvet",
  v="th_yanshu_close", cam="push")
L("Tao", "Then I don't go anywhere.", "soft", v="th_tao")
L("YanShu", "You were always my best student, Ming. You understand people. That's why you make such good tea.", "velvet",
  v="th_yanshu", cam="push")
L("YanShu", "Then he knows anyway. The brother who says nothing is the brother who was told.", "velvet", v="th_yanshu_close")
L("YanShu", "No. We knock on both. The Eel takes the tower, where his loyal friend is already waiting with paper ducks. You take the cellar.", "velvet",
  v="th_yanshu", cam="push")
L("YanShu", "He'll have to choose which brother to save. Boys like him always choose the friend. And while he's choosing, it rains.", "velvet",
  v="th_moon", cam="push", fx=["ripple"])
L("Tao", "And if he chooses me?", "soft", v="th_tao_close", cam="push")
L("YanShu", "Then lose to him, Ming. Lose well. And remember who is breathing because you came home.", "velvet", v="th_yanshu_close",
  cam="push")
L("Tao", "He'll kill me.", "soft", v="th_tao_close")
L("YanShu", "No. He'll forgive you. He's a keeper. Keepers can't bear to put out a light. That is their whole weakness. It is why the moon is still burning.", "velvet",
  v="th_moon", cam="push", fx=["ripple"])
B(1.6, "th_tao_close", ["heartbeat"], cam="push", fx=["slowmo", "flicker"])
L("Tao", "Yes, Patriarch.", "broken", v="th_tao_close")
B(1.4, "th_gloves_on", ["cloth_drop"], cam="push", fx=["flicker"])
L("Narrator", "He put the gloves back on. He checked the medicine on the stove. He covered my blanket on his way past my door. Then he went out into the rain.", "heavy",
  v="th_corridor", cam="pull", fx=["rain"])

# ───────────────────────── S08 THE BELL ─────────────────────────
scene("s08", "Two doors", "rain_yard", "tension")
L("Narrator", "I was on the roof of the Lamp Hall. From there I could see both doors. The cellar hatch. The old bell tower.", "quiet",
  v="rn_ren_roof", cam="pull", fx=["rain"])
L("Narrator", "Rain on the Hall roof sounds like four hundred and eleven small drums. I'd listened to it for fifteen years. I knew every leak by name.", "quiet",
  v="rn_ren_roof", cam="push", fx=["rain"])
L("Narrator", "The plan was simple. Watch the cellar. When he came out holding the lamp, I'd have my proof. One door. One knock. Clean.", "cold",
  v="rn_ren_roof")
L("System", "Midnight! Rain: light. Visitors: none yet. Keeper morale: we can't measure it, but we're sure it's fine!", "cheerful",
  v="rn_ren_roof", win={"kind": "status", "title": "STATUS", "rows": ["TIME: midnight", "RAIN: light", "VISITORS: 0"]})
B(1.2, "rn_tower", ["drip"], cam="push", fx=["rain"])
L("Narrator", "There was a light in the bell tower.", "cold", v="rn_tower", cam="push", fx=["rain"])
L("Narrator", "Jun. Guarding a lamp that wasn't there. Because I'd told him a secret, and he'd decided, all by himself, to keep it safe.", "heavy",
  v="rn_jun_tower", cam="push", fx=["rain"])
L("Jun", "Nobody's getting Master's lamp. Not on my watch. I am the wall. I am the bell. I am... cold. Very cold.", "whisper",
  v="rn_jun_tower", fx=["rain"])
B(1.0, "rn_water", ["water_surge"], cam="shake", fx=["rain", "drips"])
L("Narrator", "Black water came up the tower stairs. Silver foam. The smell of a river that had never seen the sun.", "fast",
  v="rn_water", cam="push", fx=["rain", "drips"])
B(0.8, "rn_cellar", ["door_slide"], cam="push", fx=["rain"])
L("Narrator", "At the same moment, the cellar hatch opened.", "cold", v="rn_cellar", cam="push", fx=["rain"])
L("System", "Both doors are being knocked on, Keeper! We did mention there's only one of you.", "alarmed", ["glitch"],
  v="rn_ren_close", fx=["glitch", "rain"], win={"kind": "warn", "title": "WARNING",
                                               "rows": ["DOOR 1: bell tower · LU JUN", "DOOR 2: cellar · ???",
                                                        "KEEPER: 1"]})
L("Narrator", "I'd built a trap with two doors. Someone else had built a choice.", "cold", v="rn_ren_close", cam="push",
  fx=["rain", "slowmo"])
L("Narrator", "If I went to the tower, the cellar would stay closed and I'd never have proof. If I went to the cellar, Jun would be alone with the Eel on a staircase two feet wide.", "fast",
  v="rn_ren_close", cam="push", fx=["rain"])
L("Narrator", "In my first life, Lu Jun died holding a staircase alone. I wasn't going to let him start practicing.", "fierce",
  v="rn_ren_jump", cam="pull", fx=["rain", "speed"])

# ───────────────────────── S09 FIGHT 2 — THE BELL TOWER ─────────────────────────
scene("s09", "Fight: the bell tower", "flood_night", "battle")
B(0.8, "bt_stairs", ["water_roar", "impact"], cam="shake", fx=["rain", "speed"])
L("Jun", "Nine Heavens Thunder Talisman! Wait. It's wet. Why is it wet? Ducks are supposed to like water!", "panic",
  v="bt_jun", cam="shake", fx=["rain", "drips"])
L("Eel", "Little paper boy. Where's the lamp?", "hiss", v="bt_eel", cam="push", fx=["rain", "drips"])
L("Jun", "What lamp? There's no lamp. I'm just a guy. In a tower. At midnight. Guarding nothing very hard.", "panic",
  v="bt_jun")
L("Eel", "Black Undertow.", "hiss", ["water_roar"], v="bt_undertow", cam="shake", fx=["speed", "drips"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="bt_wickstep", cam="panl", fx=["speed", "afterimage", "rain"])
B(0.8, "bt_grab", ["impact"], cam="shake", fx=["speed", "drips"])
L("Narrator", "I took Jun by the collar and threw him up the ladder. Best friends do that.", "dry", v="bt_grab", cam="push")
L("Jun", "Ren! You came! Also, ow!", "delighted", v="bt_jun_up", cam="push")
L("System", "Opponent! The Eel. Hearth realm, peak. Third meeting! Loyalty points are not available for villains, sorry!", "cheerful",
  ["ui_tick"], v="bt_eel", win={"kind": "boss", "title": "OPPONENT",
                                "rows": ["THE EEL", "Hearth realm · peak", "Meetings: 3"]})
L("Eel", "You came to the wrong door, little keeper. The lamp's not here. And neither is your kind brother.", "hiss",
  v="bt_eel", cam="push")
L("Ren", "I know.", "cold", v="bt_ren", cam="push", fx=["rain"])
L("Eel", "Black Undertow! Third Current!", "hiss", ["water_roar"], v="bt_coils", cam="shake", fx=["speed", "drips"])
B(0.8, "bt_coils", ["water_surge", "impact_big"], cam="shake", fx=["speed", "drips", "flash"])
L("Narrator", "Three ropes of black water, braided into one. It came up the tower like a fist.", "fast", v="bt_coils",
  cam="shake")
L("Ren", "Jun! How many talismans have you got?", "shout", v="bt_ren", cam="push")
L("Jun", "Dry ones? Two! Wet ones? About forty!", "panic", v="bt_jun_up")
L("Ren", "Throw the wet ones! All of them!", "shout", v="bt_ren")
B(0.8, "bt_ink", ["paper", "splash"], cam="shake", fx=["speed", "drips"])
L("Narrator", "Forty soggy ducks. The ink ran out of them into the flood, and for three breaths the black water went grey. The Eel was fighting blind, inside his own technique.", "fast",
  v="bt_ink", cam="push", fx=["drips"])
L("Eel", "Paper! Everywhere! Why is it always paper with you people?", "furious", v="bt_eel", cam="shake", fx=["drips"])
L("Narrator", "I went up the outside of the tower, in the rain, and came down on the far side of the bell.", "fast",
  v="bt_climb", cam="pull", fx=["rain", "speed"])
L("Narrator", "Kindle needs a flame to borrow. There were no lamps in a bell tower. There was only the bell.", "fast",
  v="bt_bell", cam="push", fx=["rain"])
L("Ren", "Jun! The bell! Hit the bell!", "shout", v="bt_ren", cam="push")
L("Jun", "With what?", "panic", v="bt_jun_up")
L("Ren", "Anything!", "shout", v="bt_ren")
B(0.8, "bt_jun_head", ["bell", "impact_big"], cam="shake", fx=["flash", "speed"])
L("Narrator", "He used his head. To be fair, I said anything.", "dry", v="bt_jun_head", cam="push")
L("Narrator", "A bronze bell doesn't burn. But it sings. And water, it turns out, hates being sung at.", "fast",
  v="bt_ring", cam="shake", fx=["speed", "drips"])
L("Ren", "Snuff.", "calm", ["snuff", "bell"], v="bt_snuff", cam="shake", fx=["flash", "glow"])
B(1.0, "bt_burst", ["water_split", "bell"], cam="shake", fx=["flash", "drips", "speed"])
L("Narrator", "I pinched the note at its loudest, right where the bell met the water. The braid came apart into three frightened rivers.", "fast",
  v="bt_burst", cam="push", fx=["drips"])
L("Eel", "Again? Every time! Every single time!", "furious", v="bt_eel", cam="shake", fx=["drips"])
L("Ren", "Jun. The rope.", "calm", v="bt_ren")
B(1.0, "bt_drop", ["crash", "bell"], cam="shake", fx=["flash", "debris"])
L("Narrator", "Jun cut the bell rope. Four hundred pounds of bronze came down over the Eel like a teacup over a spider.", "dry",
  v="bt_drop", cam="push", fx=["debris"])
B(1.2, "bt_bell_down", ["bell_far"], cam="push", fx=["drips"])
L("Eel", "You came to the wrong door. The kind one is in the kitchen. He's always in the kitchen.", "hiss", v="bt_bell_down",
  cam="push", fx=["drips"])
L("Jun", "Did that bell just say the kind one? Who's the kind one? Is it me?", "nervous", v="bt_jun_up", cam="push")
L("Ren", "Stay on the bell, Jun. Sit on it. Don't let it up.", "hard", v="bt_ren", cam="push")
L("Jun", "Sitting on a villain. I can do that. I'm basically a paperweight.", "proud", v="bt_jun_sit", cam="push")
L("System", "Opponent contained! In a bell! We'd like to note this has never happened before.", "cheerful", ["chime"],
  v="bt_jun_sit", win={"kind": "reward", "title": "OPPONENT CONTAINED", "rows": ["THE EEL", "Location: under a bell"]})
L("Narrator", "Three meetings with the Eel. Three times he'd run. This time he was staying for breakfast.", "dry", v="bt_bell_down",
  cam="push")

# ───────────────────────── S10 THE COURIER ON THE ROOF ─────────────────────────
scene("s10", "Two doors, again", "night_roof", "mystery")
B(1.2, "yr_roof", ["drip", "chime_soft"], cam="push", fx=["rain", "violet"])
L("YinYu", "Two doors, Keeper. You picked the one with your friend behind it.", "quiet", v="yr_yinyu", cam="push", fx=["rain"])
L("Ren", "Yin Yu.", "cold", v="yr_ren", cam="push", fx=["rain"])
L("YinYu", "Last time, you picked the other one.", "quiet", v="yr_yinyu_close", cam="push")
L("Ren", "Last time?", "cold", v="yr_ren")
L("YinYu", "You always ask that. You never like the answer.", "quiet", v="yr_yinyu_close")
L("Ren", "The letter. Don't give it back. It was my handwriting. Who wrote it?", "hard", v="yr_ren", cam="push")
L("YinYu", "I only carry letters, Keeper. I don't write them. Mostly.", "quiet", v="yr_yinyu", cam="push")
L("YinYu", "Run, Keeper. The rain is turning.", "quiet", v="yr_yinyu_close", fx=["violet"])
B(1.4, "yr_green", ["low_boom"], cam="pull", fx=["rain", "glow"])
L("Narrator", "When I looked back, she was gone. And the rain over the kitchen had started to fall green.", "heavy",
  v="yr_green", cam="pull", fx=["rain"])
