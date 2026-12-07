# part 3 — fight 3: jade rain → the hook in the H → morning tea → the basin (cliff) → end card

# ───────────────────────── S11 FIGHT 3 — JADE RAIN ─────────────────────────
scene("s11", "Fight: Jade Rain", "rain_yard", "battle_final")
B(1.4, "jr_yard", ["thunder", "low_drone"], cam="pull", fx=["rain", "glow"])
L("Narrator", "The kitchen courtyard. Rain barrels. Granny Su's radish beds, eaten to the stalks. And in the middle, holding a lamp with my master's name on it, Senior Brother Tao.", "heavy",
  v="jr_yard", cam="pull", fx=["rain"])
L("Tao", "Junior Brother. You're soaked. You'll catch cold.", "soft", v="jr_tao", cam="push", fx=["rain"])
L("Ren", "Put it down, Senior Brother.", "cold", v="jr_ren", cam="push", fx=["rain"])
L("Tao", "I can't. I'm sorry. I really can't.", "broken", v="jr_tao", fx=["rain"])
L("System", "Opponent! Tao Ming. Bonfire realm, early. Realm difference: five. Technique: Jade Rain Palm. Keeper... he's very good.", "quiet",
  ["ui_tick"], v="jr_tao_lamp", win={"kind": "boss", "title": "OPPONENT",
                                    "rows": ["TAO MING", "Bonfire realm · early", "Realm difference: 5"]})
L("Narrator", "Five realms. In my first life, nobody on our mountain knew Tao Ming was Bonfire. He'd hidden it for eight years. Behind tea. Behind bandages.", "cold",
  v="jr_tao_lamp", cam="push")
L("Tao", "Do you know why I never told anyone, Ren? Because then they'd ask why I stayed. A Bonfire cultivator, in a sect of forty, pouring tea.", "soft",
  v="jr_tao", cam="push", fx=["rain"])
L("Ren", "Why did you stay?", "quiet", v="jr_ren")
L("Tao", "Because she pulled me out of a ditch too. Three years before you.", "soft", v="jr_tao")
L("Tao", "She never told you. She never tells anyone. She just keeps pulling people out of ditches and pretending she was passing by.", "soft",
  v="jr_tao_close", cam="push", fx=["rain"])
L("Narrator", "I hadn't known that. Fifteen years, two lives, and I hadn't known that.", "quiet", v="jr_ren", cam="push")
L("Tao", "Jade Rain Palm.", "soft", ["chime_soft", "low_boom"], v="jr_palm", cam="push", fx=["rain", "glow", "slowmo"])
B(1.4, "jr_stop", ["low_boom"], cam="push", fx=["glow", "slowmo"])
L("Narrator", "The rain stopped. Not ended. Stopped. Ten thousand drops, hanging in the air between us. Then they turned to jade.", "heavy",
  v="jr_stop", cam="push", fx=["glow", "slowmo"])
B(0.8, "jr_needles", ["whoosh_heavy", "glass_fall"], cam="shake", fx=["speed", "flash"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="jr_wickstep", cam="panr", fx=["speed", "afterimage", "rain"])
B(0.7, "jr_hit", ["impact_big"], cam="shake", fx=["flash", "speed"])
L("Narrator", "You can step between breaths. You can't step between ten thousand needles. Three of them found my arm. One found my side.", "strained",
  v="jr_hit", cam="shake", fx=["drips"])
L("Ren", "Kindle.", "hard", ["fire_whoomp"], v="jr_kindle_fail", cam="push", fx=["rain", "steam"])
B(1.0, "jr_kindle_fail", ["hiss_salt"], cam="push", fx=["steam", "rain"])
L("Narrator", "Nothing. Kindle borrows flame from lamps. In a storm, at midnight, in a kitchen yard, there wasn't a lamp left lit for a mile.", "strained",
  v="jr_kindle_fail", cam="push", fx=["steam"])
L("Tao", "You can't kindle in the rain, Ren. I taught you that when you were eight. Fire needs a roof.", "soft", v="jr_tao_close",
  cam="push", fx=["rain"])
L("System", "Flame at sixty percent! Rain is putting out your fire, Keeper. That's what rain does! We're so sorry!", "alarmed",
  ["glitch"], v="jr_ren_down", fx=["glitch", "rain"], win={"kind": "status", "title": "STATUS",
                                                          "rows": ["FLAME: 60% ▼", "KINDLE: no source", "RAIN: jade"]})
L("Tao", "Stay down, Ren. Please. I don't want to do the next part.", "broken", v="jr_tao_close", cam="push", fx=["rain"])
L("Ren", "Then don't.", "strained", v="jr_ren_down", cam="push")
L("Tao", "Jade Rain Palm. Second Fall.", "soft", ["whoosh_heavy"], v="jr_palm2", cam="pull", fx=["glow", "rain", "speed"])
B(0.8, "jr_needles", ["glass_fall", "impact_big"], cam="shake", fx=["flash", "speed"])
B(1.0, "jr_ren_down", ["thud"], cam="shake", fx=["rain", "drips"])
L("Narrator", "I was on my back in Granny Su's radish bed with jade in my shoulder. And I counted.", "strained", v="jr_ren_down",
  cam="push", fx=["rain"])
L("Narrator", "Nine needles had hit me. Not one of them was on the left side of my chest. He'd aimed around my heart. Every time.", "quiet",
  v="jr_count", cam="push", fx=["slowmo"])
L("Narrator", "He was the best palm on our mountain, and he couldn't make himself hit the one place that mattered.", "quiet",
  v="jr_tao_close", cam="push", fx=["rain"])
L("System", "Oh! Hidden quest available! The Lampfire Scripture, Form Four. Lampshade. A flame that carries its own roof.", "cheerful",
  ["chime"], v="jr_window", fx=["glow"], win={"kind": "hidden", "title": "HIDDEN QUEST",
                                              "rows": ["FORM FOUR · LAMPSHADE", "A flame that carries its own roof.",
                                                       "Requirement: remember who sheltered you."]})
L("Ren", "Remember who sheltered me.", "strained", v="jr_ren_down")
B(2.4, "jr_flash", ["low_drone", "thunder"], cam="push", fx=["sepia", "rain", "slowmo"])
L("Narrator", "I was six, in a ditch, in the rain. A woman with red hair didn't stop the rain. She couldn't. She just stood over me until it was over.", "heavy",
  v="jr_flash", cam="push", fx=["sepia", "rain"])
L("SystemLan", "Chin up, brat.", "glitch_soft", ["glitch"], v="jr_flash", fx=["glitch", "sepia"])
L("Narrator", "The System had never sounded like that before. I didn't have time to wonder why.", "quiet", v="jr_ren_rise",
  cam="push", fx=["rain"])
L("Ren", "Form Four. Lampshade.", "hard", ["fire_whoomp", "flame_whoof"], v="jr_shade", cam="pull", fx=["glow", "embers", "rain"])
B(1.2, "jr_shade", ["fire_roar"], cam="pull", fx=["glow", "embers", "steam"])
L("Narrator", "I didn't push the rain away. I cupped my own flame like a candle in a doorway. A shell of amber, the shape of two hands. The jade hit it and slid off like water off a roof.", "fierce",
  v="jr_shade", cam="push", fx=["glow", "steam"])
L("System", "Form Four learned! Lampshade! Your flame is very important to us. Please keep it covered!", "cheerful", ["chime"],
  v="jr_shade", win={"kind": "reward", "title": "FORM FOUR LEARNED", "rows": ["LAMPSHADE", "Rain resistance: high"]})
L("Narrator", "Fire needs a roof. She had been my roof for ten years. I'd just never noticed the rain.", "quiet", v="jr_shade",
  cam="push", fx=["glow"])
L("Narrator", "He threw needles. I walked. One step for every breath he took. He was breathing too fast for a Bonfire cultivator. He was crying.", "quiet",
  v="jr_ren_walk", cam="push", fx=["glow", "rain"])
L("Tao", "Stop walking! Ren, stop! I'll hit you for real this time!", "shout", v="jr_tao_close", cam="shake", fx=["rain"])
L("Ren", "No, you won't.", "quiet", v="jr_ren_walk")
L("Tao", "That's her stance. Over the ditch. You're standing like her.", "broken", v="jr_tao_close", cam="push", fx=["rain"])
L("Ren", "She stood like that over both of us, Senior Brother. Don't you remember?", "quiet", v="jr_ren_walk", cam="push",
  fx=["glow", "rain"])
L("Tao", "Jade Rain Palm! Last Fall!", "shout", ["whoosh_heavy", "glass_fall"], v="jr_palm3", cam="shake", fx=["speed", "glow"])
B(0.8, "jr_storm", ["glass_fall", "impact_big"], cam="shake", fx=["flash", "speed"])
L("Narrator", "Every needle he had left. A wall of green. And on the left side, right where my heart was, a gap. The same gap. He'd left it for me.", "fast",
  v="jr_storm", cam="shake", fx=["speed"])
L("Ren", "Wick Step.", "calm", ["whoosh"], v="jr_wickstep2", cam="panl", fx=["speed", "afterimage", "glow"])
L("Ren", "Snuff.", "calm", ["snuff", "impact_big"], v="jr_snuff", cam="shake", fx=["flash", "glow"])
B(1.0, "jr_glove_burn", ["paper_burn", "hiss_salt"], cam="push", fx=["embers", "steam"])
L("Narrator", "I pinched the technique at its wick. It was in his palms. The gloves burned away in my fingers like paper.", "fast",
  v="jr_glove_burn", cam="push", fx=["embers"])
B(1.4, "jr_brand", ["heartbeat"], cam="push", fx=["darkcore", "slowmo"])
L("Narrator", "And there it was. The ring of black water. The Drowned Moon's mark, on the hands that bandaged mine.", "cold",
  v="jr_brand", cam="push", fx=["darkcore"])
L("Narrator", "He didn't fight after that. He knelt in the radish bed, in the rain, and held his black hands out to me, palms up. Like a boy showing his teacher he'd washed them.", "heavy",
  v="jr_tao_kneel", cam="push", fx=["rain", "slowmo"])
B(1.2, "jr_fall", ["thunder", "thud"], cam="pull", fx=["rain"])
L("Narrator", "The jade fell out of the air. It was just rain again. It had always just been rain.", "heavy", v="jr_fall",
  cam="pull", fx=["rain"])

# ───────────────────────── S12 THE HOOK IN THE H ─────────────────────────
scene("s12", "The hook in the H", "rain_yard", "resolve")
L("Tao", "Go on. You've earned it. I'd rather it was you.", "broken", v="af_tao_kneel", cam="push", fx=["rain"])
L("Ren", "You missed.", "quiet", v="af_ren", cam="push")
L("Tao", "I didn't miss, Ren. I've never missed in my life.", "tired", v="af_tao_kneel")
L("Ren", "You knew it was a fake. The lamp.", "quiet", v="af_ren", cam="push", fx=["rain"])
L("Tao", "Her H has a hook at the bottom. Like a fishing line. You forgot the hook.", "tired", v="af_label", cam="push",
  fx=["rain"])
L("Ren", "Then why did you come?", "quiet", v="af_ren")
L("Tao", "Because they're watching me, Junior Brother. I had to be seen trying.", "broken", v="af_tao_kneel")
L("Ren", "Who's they? Who holds your leash?", "hard", v="af_ren", cam="push")
L("Tao", "If I tell you, someone stops breathing. Don't ask me that. Ask me anything else.", "broken", v="af_tao_close",
  cam="push", fx=["rain"])
L("Ren", "The banquet. The cup. That was you.", "cold", v="af_ren")
L("Tao", "Two pinches, they said. I made it bitter. I steeped it too long, so she'd leave half.", "broken", v="af_tao_close")
L("Ren", "She drank it from my hands, Senior Brother. I put it in her tea.", "cold", v="af_ren")
L("Tao", "I know. They told me to give it to you. They said it would hurt you more if it was your hands.", "broken", v="af_tao_close")
L("Narrator", "You let it steep too long again, brat. She'd said that to me, at the inn. With the cup I'd handed her.", "heavy",
  v="af_memory", cam="push", fx=["sepia"])
L("Narrator", "He'd tried to save her. With a teapot. Under someone else's eyes. It was the bravest, stupidest thing I'd ever heard.", "heavy",
  v="af_tao_close", cam="push")
L("Ren", "You aimed around my heart. Nine times.", "quiet", v="af_ren")
L("Tao", "I taught you to sweep. I wasn't going to be the one who put you in the dustpan.", "tired", v="af_tao_smile", cam="push")
B(1.2, "af_lantern", ["footsteps", "drip"], cam="pull", fx=["rain"])
L("Lan", "What in nine hells is going on out here?", "gruff", v="af_lan", cam="push", fx=["rain"])
L("Narrator", "My master. In a sleeping robe, with a lantern and a sword she couldn't lift above her shoulder.", "quiet",
  v="af_lan", cam="push", fx=["rain"])
L("Narrator", "Tao closed his hands. I watched him decide to die.", "cold", v="af_tao_hands", cam="push", fx=["slowmo"])
L("Ren", "Sparring, Master. Senior Brother was teaching me. In the rain. You always said real fights don't wait for good weather.", "calm",
  v="af_ren", cam="push")
L("Lan", "At midnight. In Granny Su's radishes.", "dry", v="af_lan")
L("Ren", "The horse ate the radishes, Master.", "flat", v="af_ren")
L("Lan", "Both of you. Inside. Now. Before you catch your deaths and I have to bury you next to the horse.", "gruff",
  v="af_lan_turn", cam="push")
L("Narrator", "Tao picked his burned gloves out of the mud before she could see his hands. I stood between him and the lantern.", "quiet",
  v="af_tao_hands", cam="push", fx=["rain"])
B(1.4, "af_tao_look", ["drip"], cam="push", fx=["rain", "slowmo"])
L("Tao", "Why?", "broken", v="af_tao_look", cam="push")
L("Ren", "Because in my first life, you lived. And you never smiled again. I'd like to try a different ending.", "quiet",
  v="af_ren_close", cam="push", fx=["rain"])
L("Ren", "Tomorrow you pour Master's tea. Every cup. And I'll be watching your hands.", "cold", v="af_ren_close")
L("Tao", "What will you tell her?", "broken", v="af_tao_look")
L("Ren", "Nothing. Yet.", "cold", v="af_ren_close")
L("Tao", "Yes, Junior Brother.", "broken", v="af_tao_look")
L("Narrator", "I didn't know yet who held his leash. But I knew one thing about leashes. Someone always has to be holding the other end.", "cold",
  v="af_ren_close", cam="push", fx=["rain"])
L("System", "Main quest complete! The Kindest Man. Proof: found. Reward: Form Four. Penalty: you now have a secret you can't tell her.", "quiet",
  ["chime3"], v="af_yard_empty", win={"kind": "reward", "title": "MAIN QUEST COMPLETE",
                                      "rows": ["THE KINDEST MAN", "Proof: found", "Penalty: a secret"]})

# ───────────────────────── S13 MORNING TEA ─────────────────────────
scene("s13", "Morning tea", "interior_dawn", "family")
B(1.6, "mt_table", ["chime_soft", "drip"], cam="push", fx=["rays", "dust"])
L("Narrator", "In the morning, Senior Brother Tao poured my master's tea. With his left hand. In new gloves.", "quiet",
  v="mt_pour", cam="push", fx=["rays"])
B(2.0, "mt_hands", ["drip"], cam="push", fx=["rays", "slowmo"])
L("Narrator", "I watched his hands. He watched mine. Neither of us said anything.", "quiet", v="mt_ren_watch", cam="push")
L("Lan", "You two look like drowned cats. And the Eel is under my bell tower, I'm told, being sat on by Lu Jun.", "dry",
  v="mt_lan", cam="push", fx=["rays"])
L("Jun", "Six hours! I sat on him for six hours! He apologized four times and asked for a pillow!", "proud",
  v="mt_jun", cam="push")
L("Lan", "And the Censorate sent a second letter. The fine's withdrawn. Apparently the Censor's nephew told his uncle he slipped in an inkwell.", "dry",
  v="mt_lan", cam="push")
L("Ren", "That's almost true.", "flat", v="mt_ren_watch")
L("Lan", "Most good lies are, brat.", "dry", v="mt_lan_sip", cam="push")
L("Lan", "Tea's good, Tao. For once it's not bitter.", "warm", v="mt_lan_sip", cam="push", fx=["rays"])
B(1.6, "mt_tao_smile", ["chime_soft"], cam="push", fx=["rays", "slowmo"])
L("Narrator", "He smiled. The real one. I hadn't seen it in two lives.", "warm", v="mt_tao_smile", cam="push")
L("Lan", "Ren. There is still a horse in my kitchen.", "dry", v="mt_lan", cam="push")
L("Ren", "Feng Tai wants her back, Master.", "flat", v="mt_ren_watch")
L("Lan", "Tell the Crane the horse is a guest of Moonwell. He'll understand.", "warm", v="mt_lan_sip", cam="push")

# ───────────────────────── S14 CLIFF — THE BASIN ─────────────────────────
scene("s14", "The basin", "interior_dusk", "cliff")
B(1.6, "cl_basin", ["drip", "low_drone"], cam="push", fx=["ripple", "flicker"])
L("Narrator", "That night, he washed his hands in the basin. Without gloves. Like he did every night.", "quiet", v="cl_basin",
  cam="push", fx=["ripple"])
B(1.6, "cl_black", ["water_rise"], cam="push", fx=["ripple", "darkcore"])
L("YanShu", "You lost, Ming. Good. Now he trusts you. Boys who forgive always do.", "velvet", v="cl_yanshu", cam="push",
  fx=["ripple"])
L("Tao", "Let her go. Please. I did everything you asked.", "broken", v="cl_tao", cam="push")
L("YanShu", "Not everything. Say good night to your mother.", "velvet", v="cl_yanshu")
B(2.0, "cl_mother", ["underwater", "heartbeat"], cam="push", fx=["bubbles", "caustics", "slowmo"])
L("Narrator", "In the black water, an old woman, asleep in a bubble of air at the bottom of the sea. Holding a little clay lamp.", "heavy",
  v="cl_mother", cam="push", fx=["bubbles", "caustics"], lamp={"who": "TAO MEI-LIN", "oil": "9 DAYS"})
L("Narrator", "Tao Mei-Lin. A seamstress from the river villages in the south. The lullaby. It had been her song all along.", "heavy",
  v="cl_mother", cam="push", fx=["bubbles"])
L("Mother", "Ming? Is it raining up there?", "whisper", v="cl_mother_close", cam="push", fx=["bubbles"])
L("Tao", "Only a little, Mother. Go back to sleep.", "broken", v="cl_tao_close", cam="push")
L("YanShu", "Your kindness is the only thing keeping her breathing, Ming. Spend it carefully.", "velvet", v="cl_yanshu_close",
  cam="push")
L("YanShu", "Nine days, Ming. The Nine Peaks qualifiers. Bring me the Keeper's lamp. His own. Not a fake with a missing hook.", "velvet",
  v="cl_yanshu_close", cam="push")
L("Tao", "And if I won't?", "broken", v="cl_tao_close", cam="push")
L("YanShu", "Then she wakes up, Ming. Underwater. Just once.", "velvet", v="cl_yanshu_close")
B(1.2, "cl_tao_close", ["heartbeat"], cam="push", fx=["slowmo"])
L("System", "Mind the flame, Keeper. Some flames are being held underwater.", "quiet", v="cl_flame", cam="push", fx=["glow"])
B(1.0, "black", ["flame_out"], fx=["fadeout"])

# ───────────────────────── S15 END CARD ─────────────────────────
scene("s15", "End card", "none", "endcard")
L("Narrator", "One brother forgiven. One mother underwater. Next time, The Ferry Goes Back.", "warm", v="endcard", cam="endcard")
B(4.5, "endcard", ["bell"], cam="endcard")
