# part 3 (fight: the Drowned Gate → the Drowned Hall → the surface → the harvest (cliff) → end card)

# ───────────────────────── S11 FIGHT: THE DROWNED GATE ─────────────────────────
scene("s11", "Fight: the Drowned Gate", "cave_water", "battle_final")
B(1.8, "dg_gate", ["underwater", "low_drone"], cam="pull", fx=["bubbles", "caustics"])
L("Narrator", "At the bottom of the stairs there was a gate made of black coral, and a bubble of air the size of a temple, and the sea pressing on it from every side like a hand on a lid.", "quiet",
  v="dg_gate", cam="pull", fx=["caustics"])
B(1.4, "dg_eel_wait", ["water_rise"], cam="push", fx=["drips", "mist"])
L("Eel", "You're early, Keeper. The Patriarch said you'd lie about the hour. He said, don't wait for the hour. Wait at the door.", "whisper",
  v="dg_eel_wait", cam="push")
L("Narrator", "A wet sleeve on a dry evening. A man who walked around the salt. A blue lantern.", "cold", v="cr_blue_lantern",
  fx=["sepia"])
L("Narrator", "I'd lied very precisely to the wrong person.", "cold", v="dg_ren", cam="push")
B(1.4, "dg_drowned", ["water_surge", "crowd_gasp"], cam="pull", fx=["mist", "drips"])
L("System", "Opponent! The Eel. Hearth realm, peak. Meetings: four. Escorts: drowned. Many.", "cheerful", ["ui_tick"], v="dg_eel_wait",
  win={"kind": "boss", "title": "OPPONENT", "rows": ["THE EEL", "Hearth realm · peak", "Meetings: 4", "Escorts: drowned (many)"]})
L("WuShen", "The drowned are mine, Keeper. They were my crew once. I'll ferry them.", "gravel", v="dg_wushen", cam="push")
L("WuShen", "Low Tide.", "gravel", ["water_surge"], v="dg_wushen_sweep", cam="shake", fx=["speed", "drips"])
B(1.2, "dg_wushen_sweep", ["water_splash_big", "impact"], cam="shake", fx=["speed", "debris"])
L("Eel", "Black Undertow!", "shout", ["water_roar"], v="dg_eel_coils", cam="shake", fx=["speed", "drips"])
B(1.0, "fi_coils", ["water_roar", "impact"], cam="shake", fx=["speed"])
L("Ren", "Wick Step.", "quiet", ["whoosh"], v="dg_ren_dodge", cam="panr", fx=["speed", "afterimage"])
L("Narrator", "Three coils. Then five. The Eel had been practicing since the bell. You could tell. He'd stopped talking with his mouth open.", "fast",
  v="dg_ren_dodge")
L("Ren", "Kindle.", "strain", ["fire_whoomp"], v="dg_kindle_fail", cam="push", fx=["steam"])
B(1.0, "dg_kindle_fail", ["snuff", "hiss_salt"], cam="push", fx=["steam", "drips"])
L("Narrator", "Nothing. In the rain, fire needs a roof. At the bottom of the sea, fire needs air, and every breath of it belonged to the Eel.", "cold",
  v="dg_kindle_fail")
B(0.9, "dg_hit", ["impact_big", "water_splash_big"], cam="shake", fx=["flash", "impact"])
L("Eel", "How's the head, Keeper? The bell sends its regards. So does the boy who sat on me for six hours.", "whisper", v="dg_eel_wait", cam="push")
B(1.2, "dg_wushen_grabbed", ["water_surge", "crowd_gasp"], cam="shake", fx=["drips", "mist"])
L("Narrator", "Behind me, the drowned had the Ferryman by the arms. Six of them. Grey faces, open eyes. He wasn't fighting them. He was saying their names.", "quiet",
  v="dg_wushen_grabbed", cam="push")
L("WuShen", "Old Pan. Little Shu. Han, who burned the rice every morning. I'm sorry. I rowed you down here. Go home now.", "heavy",
  v="dg_wushen_names", cam="push", fx=["mist"])
B(1.4, "dg_drowned_fade", ["water_recede", "chime_soft"], cam="push", fx=["mist", "glow"])
L("Narrator", "One by one, they let go of him. The drowned forget their names. That's how the moon keeps them. He'd never let himself forget a single one.", "quiet",
  v="dg_drowned_fade")
L("Eel", "Something in your sleeve is warm, Keeper. Something small. Something that ticks like a heart.", "whisper", v="dg_eel_sleeve",
  cam="push")
B(1.0, "dg_sleeve_grab", ["cloth_drop", "heartbeat"], cam="shake", fx=["glow"])
L("Narrator", "His webbed glove closed on my sleeve. On my lamp. The one thing I'd kept away from every basin and every well for three weeks.", "fast",
  v="dg_sleeve_grab", fx=["slowmo"])
L("Ren", "Not that.", "roar", ["impact"], v="dg_ren_headbutt", cam="shake", fx=["flash", "impact"])
B(0.9, "dg_ren_headbutt", ["crack", "thud"], cam="shake", fx=["debris"])
L("Narrator", "I learned that from Jun. It isn't a technique. It's a forehead.", "dry", v="dg_eel_reel", cam="push")
L("Eel", "Then drown with it. Black Undertow. Drowning Lantern.", "shout", ["water_roar", "low_boom"], v="dg_drowning", cam="shake",
  fx=["speed", "darkcore"])
B(1.4, "dg_bubble_burst", ["water_surge", "glass_fall"], cam="shake", fx=["bubbles", "debris"])
L("Narrator", "He popped the bubble. All of it. A temple's worth of air went up like a sigh, and the whole sea sat down on top of us.", "fast",
  v="dg_bubble_burst", cam="shake")
B(1.6, "e_underwater", ["underwater", "heartbeat"], cam="push", fx=["bubbles", "caustics", "slowmo"])
L("System", "Status! Breath: twelve seconds. Flame: wet. Recommended action: please hold.", "cheerful", ["glitch"], v="e_underwater",
  fx=["glitch"], win={"kind": "status", "title": "STATUS", "rows": ["Breath: 12 s", "Flame: wet", "Recommended: please hold"]})
L("Narrator", "Twelve seconds. In my old life, I'd drowned once. It takes much longer than twelve seconds, and none of it is useful.", "quiet",
  v="dg_ren_sink", cam="push", fx=["bubbles", "caustics"])
L("Narrator", "Lampshade keeps the rain out. A roof is a roof. If it keeps water out, it keeps air in.", "fast", v="dg_ren_sink",
  fx=["bubbles"])
L("Ren", "Form Four. Lampshade.", "strain", ["fire_roar", "bubble"], v="dg_shade", cam="pull", fx=["glow", "embers", "bubbles"])
B(1.8, "dg_shade", ["fire_roar", "water_recede"], cam="pull", fx=["glow", "embers", "bubbles"])
L("Narrator", "An amber shell, the size of one boy, at the bottom of the sea. Inside it, one breath. Then another. Lampshade, holding its breath for me.", "fast",
  v="dg_shade_in", cam="push", fx=["glow"])
L("System", "Status! Breath: restored. Flame: under a roof. Thank you for choosing Lampshade!", "cheerful", ["ui_tick"], v="dg_shade_in",
  win={"kind": "status", "title": "STATUS", "rows": ["Breath: restored", "Flame: under a roof", "Thank you for choosing Lampshade"]})
L("Eel", "A candle in a jar. How long do you think it lasts down here, Keeper?", "whisper", v="dg_eel_water", cam="push", fx=["bubbles"])
L("Narrator", "Long enough to notice something. Underwater, every breath is visible.", "cold", v="dg_eel_bubbles", cam="push",
  fx=["bubbles", "slowmo"])
L("Narrator", "The Eel breathed in bubbles. Every gap between his breaths floated up past my face like a lantern. He'd never fought anyone who could read them.", "fast",
  v="dg_eel_bubbles", fx=["bubbles"])
L("Ren", "Wick Step.", "quiet", ["whoosh"], v="dg_wick_water", cam="panr", fx=["speed", "bubbles", "afterimage"])
B(0.9, "dg_eel_miss", ["water_split"], cam="shake", fx=["bubbles", "speed"])
L("Eel", "Where...", "whisper", v="dg_eel_miss")
L("Eel", "Stand still! Stand still and drown like a decent person!", "shout", ["water_roar"], v="dg_eel_miss", cam="shake", fx=["bubbles", "speed"])
L("Narrator", "The wick of Black Undertow was never in his hands. It was the tattoo on his throat, the eel that drank the water for him.", "fast",
  v="dg_tattoo", cam="push", fx=["glow"])
L("Ren", "Snuff.", "roar", ["snuff", "impact_big"], v="dg_snuff", cam="shake", fx=["flash", "impact", "freeze"])
B(1.4, "dg_collapse", ["water_recede", "crack"], cam="shake", fx=["bubbles", "debris"])
B(1.2, "dg_wushen_last", ["riser"], cam="push", fx=["glow", "mist"])
L("WuShen", "Last Crossing.", "gravel", ["water_split", "impact_big"], v="dg_wushen_last", cam="shake", fx=["flash", "speed"])
B(1.6, "dg_split", ["water_roar", "impact_big"], cam="shake", fx=["flash", "speed", "bubbles"])
L("Narrator", "The Ferryman cut the sea in half. For three breaths there was a road of dry stone between two walls of water. He couldn't see it. I walked him down it by the hand.", "fast",
  v="dg_road", cam="pull", fx=["mist", "drips"])
L("WuShen", "Three breaths, Keeper. I can't see. Tell me where the road goes.", "gravel", v="dg_road")
L("Ren", "Straight ahead, Ferryman. Mind the step.", "strain", v="dg_road", cam="push")
B(1.6, "dg_eel_down", ["drip", "thud"], cam="push", fx=["drips"])
L("Eel", "The kind one's mother is inside, Keeper. Go on. The Patriarch left the door open for you. He always does.", "whisper",
  v="dg_eel_down", cam="push")
L("System", "Opponent defeated! The Eel. Meetings: four. Wins: four. He should really stop coming.", "cheerful", ["chime"],
  v="dg_window", win={"kind": "reward", "title": "OPPONENT DEFEATED", "rows": ["THE EEL", "Meetings: 4 · Wins: 4",
                                                                            "He should really stop coming"]})

# ───────────────────────── S12 THE DROWNED HALL ─────────────────────────
scene("s12", "The Drowned Hall", "temple_water", "mystery")
B(2.2, "dh_hall", ["underwater", "low_drone"], cam="pull", fx=["bubbles", "caustics", "glow"])
L("Narrator", "I'd expected a prison. Chains. Cells. It was a hall of lamps. Like ours. Except every lamp hung over a sleeper in a bubble of air.", "quiet",
  v="dh_hall", cam="pull", fx=["caustics"])
L("Narrator", "Hundreds of them. Fishermen. Farmers. A monk. A girl Ah-Mei's age. All asleep. All smiling a little, like people who'd been told a good secret.", "quiet",
  v="dh_sleepers", cam="push", fx=["bubbles"])
B(1.8, "dh_palm", ["chime_soft", "heartbeat"], cam="push", fx=["glow"])
L("Narrator", "And every one of them had a white crescent in the palm of their hand.", "cold", v="dh_palm", cam="push", fx=["glow"])
L("Ren", "They're not prisoners.", "quiet", v="dh_ren", cam="push")
L("WuShen", "They're hidden. Every soul here was chosen by Heaven. The Patriarch drowned them before their full moon. Heaven can't see under the sea.", "gravel",
  v="dh_wushen", cam="push")
L("WuShen", "He calls it saving them. The temples call it murder. Down here, it's very quiet, and nobody screams.", "heavy",
  v="dh_wushen")
B(1.6, "dh_brother", ["drip"], cam="push", fx=["bubbles"])
L("Narrator", "Row three. A fisherman with old Gao's nose and old Gao's hands. Drowned last spring. Sleeping very peacefully.", "quiet",
  v="dh_brother", cam="push")
L("Narrator", "Gao hadn't sold us for silver. He'd sold us so his brother could keep sleeping. I wasn't sure I'd have done anything different.", "heavy",
  v="dh_brother")
B(1.8, "cl_mother", ["lamp_chime"], cam="push", fx=["bubbles", "glow"], lamp={"who": "TAO MEI-LIN", "oil": "7 DAYS"})
L("Narrator", "And at the end of the last row, an old woman with no mark on her palm at all, holding a lamp with seven days in it.", "quiet",
  v="cl_mother", cam="push")
L("Narrator", "The only one down here who'd never been chosen by anyone. Except her son.", "warm", v="dh_mother_close", cam="push")
B(2.0, "dh_avatar", ["water_rise", "low_boom"], cam="tiltup", fx=["mist", "darkcore"])
L("YanShu", "Welcome to my house, Keeper. Please don't wake the guests.", "velvet", v="dh_avatar", cam="push", fx=["mist"])
L("Ren", "Yan Shu.", "cold", v="dh_ren", cam="push")
L("YanShu", "A reflection of him. I'm a long way above you, drinking tea. Take her. Truly. She was only ever the hook, and you've already swallowed it.", "velvet",
  v="dh_avatar_close", cam="push")
L("YanShu", "I didn't bring you here for the Tao woman. I brought you here to see the others.", "velvet", v="dh_avatar_close")
L("YanShu", "You've called me a monster in two lifetimes, Keeper. I drown them. Yes. Heaven was going to eat them.", "velvet",
  v="dh_avatar", cam="push")
L("Ren", "Eat.", "cold", v="dh_ren")
L("YanShu", "You've seen the lamps go out, Keeper. Four hundred in one night, in your old life. Did you ever wonder where the oil went? Oil is conserved. Your little lamp told you that itself.", "velvet",
  v="dh_avatar_close", cam="push")
L("YanShu", "Ask your little lamp. It's very important to it, your flame. Ask it why.", "velvet", v="v_moon_eye", cam="push")
L("YanShu", "And Third Tide. You brought the Keeper into my house. You're relieved of your oar.", "velvet", v="dh_avatar_close",
  cam="push")
L("WuShen", "Then I'll row with my hands, Patriarch.", "gravel", v="dh_wushen", cam="push")
L("YanShu", "You always did. Go home, both of you. Look up when you reach the surface. Two bays north, a man named Lu Hai is about to be honoured.", "velvet",
  v="dh_avatar", cam="push")
B(1.2, "dh_avatar_fall", ["water_splash_big"], cam="push", fx=["drips", "mist"])

# ───────────────────────── S13 THE SURFACE ─────────────────────────
scene("s13", "The surface", "night_mist", "resolve")
B(1.8, "su_surface", ["water_splash_big", "wind"], cam="tiltup", fx=["mist", "drips"])
L("Narrator", "The ferry came up the staircase at midnight with three passengers and a lamp with seven days in it.", "quiet",
  v="su_surface", cam="pull", fx=["mist"])
B(1.8, "su_mother_wake", ["chime_soft"], cam="push", fx=["mist", "glow"])
L("Mother", "Ming? Is it raining up there?", "weak", v="su_mother_wake", cam="push")
L("Ren", "No, ma'am. It's clear tonight. You can see the moon.", "quiet", v="su_ren_kneel", cam="push")
B(1.8, "su_jetty", ["footsteps", "wind"], cam="pull", fx=["mist"])
L("Narrator", "There was someone running down the jetty. White and teal. No gloves. He'd run from Moonwell since the night before.", "quiet",
  v="su_tao_run", cam="push")
L("Tao", "You told me a tide, Ren. I know your tides. I taught you to read them.", "broken", v="su_tao_run", cam="push")
B(2.4, "su_hug", ["chime_soft", "silence"], cam="push", fx=["mist", "slowmo"])
L("Narrator", "He didn't say anything else. He held her the way you'd hold a lamp in the wind. With both hands. Without gloves.", "warm",
  v="su_hug", cam="push", fx=["mist"])
L("Mother", "Ming. You've stopped humming.", "weak", v="su_mother_wake")
L("Tao", "I'll start again, Mother. Tomorrow. I promise.", "broken", v="su_tao_cry", cam="push")
L("Tao", "Ren. What do I owe you?", "soft", v="su_tao_cry")
L("Ren", "Pour the tea tomorrow. With your right hand.", "quiet", v="su_ren_kneel", cam="push")
L("Narrator", "He'd poured with his left for three years, to keep the brand away from the cups. He laughed. It was the first real sound he'd made in a month.", "warm",
  v="su_tao_laugh", cam="push", fx=["mist"])
B(1.6, "su_gao", ["drip"], cam="push", fx=["mist"])
L("Narrator", "Old Gao was at the end of the jetty with an unlit blue lantern. He'd been waiting to hear that we'd drowned.", "cold",
  v="su_gao", cam="push")
L("Ren", "Your brother is sleeping very peacefully, Gao. He looks like you.", "quiet", v="su_ren_gao")
L("Boatman", "I'm sorry. I'm sorry, Keeper. He was chosen. They were going to take him up.", "broken", v="su_gao", cam="push")
L("Ren", "Next time, ask me first. Then light whatever you want.", "quiet", v="su_ren_gao")
L("Jun", "Morning! Is it morning? I've got a waterproof candle and I'm not afraid to use it.", "fast", v="su_jun", cam="push")
L("System", "Main quest complete! The Ferry Goes Back. Tao Mei-Lin, returned. Reward: Memory Oil, one year. The ferry thanks you for travelling!", "cheerful",
  ["chime"], v="su_window", win={"kind": "reward", "title": "MAIN QUEST COMPLETE",
                                 "rows": ["THE FERRY GOES BACK", "Tao Mei-Lin · returned", "Reward: Memory Oil +1 year"]})

# ───────────────────────── S14 THE HARVEST (CLIFFHANGER) ─────────────────────────
scene("s14", "The harvest", "storm_sea", "cliff")
B(1.6, "hv_north", ["low_drone", "wind"], cam="pull", fx=["mist"])
L("Narrator", "Two bays north, a light came on.", "cold", v="hv_north", cam="push")
B(2.2, "hv_pillar", ["nova", "low_boom"], cam="tiltup", fx=["rays", "glow"])
L("Narrator", "A pillar of white, from the beach to the moon. Thin as a needle from where we stood. On the shore, I could hear a whole village singing.", "quiet",
  v="hv_pillar", cam="tiltup", fx=["glow"])
L("WuShen", "Don't watch it with your eyes, Keeper. Watch it with your lamp.", "gravel", v="hv_wushen", cam="push")
B(1.6, "hv_ren_eyes", ["heartbeat"], cam="push", fx=["glow"])
B(2.0, "hv_lamp_drain", ["lamp_chime", "low_drone"], cam="tiltup", fx=["glow", "slowmo"],
  lamp={"who": "LU HAI", "oil": "43 YEARS"})
L("Narrator", "Lu Hai. Forty-three years of oil. I watched it leave him. Not in a pillar. In a thread, the way a wick drinks.", "cold",
  v="hv_lamp_drain", cam="push", fx=["glow"])
B(1.2, "hv_lamp_drain", ["lamp_chime"], cam="push", fx=["glow"], lamp={"who": "LU HAI", "oil": "12 YEARS"})
B(1.4, "hv_lamp_out", ["snuff", "silence"], cam="push", fx=["smoke"], lamp={"who": "LU HAI", "oil": "0 DAYS"})
B(1.8, "hv_moon", ["low_boom"], cam="push", fx=["glow", "rays"])
L("Narrator", "Up the thread, all the way up. And the moon got a little brighter.", "cold", v="hv_moon", cam="push")
L("System", "Ascension complete! Oil received: forty-three years. Thank you for your contribution to Heaven's Lantern!", "cheerful",
  ["chime"], v="hv_window", win={"kind": "info", "title": "ASCENSION COMPLETE",
                                 "rows": ["LU HAI · 43 YEARS", "Oil received", "Thank you for your contribution!"]})
L("Ren", "Contribution.", "cold", v="hv_ren_close", cam="push")
L("System", "Your flame is very important to us!", "cheerful", v="hv_ren_close")
L("Narrator", "It always had been. I'd just never asked who us was.", "cold", v="hv_ren_close")
B(1.6, "hv_ahmei_sleep", ["chime_soft"], cam="push", fx=["mist", "glow"])
L("Narrator", "On the jetty, Ah-Mei was asleep on Jun's coat with a paper boat in her hand. Her palm was glowing.", "quiet",
  v="hv_ahmei_sleep", cam="push")
L("System", "Reminder! Upcoming Ascension. Ah-Mei. Sixty-one years. Scheduled: seven days. We look forward to serving you!", "cheerful",
  ["bell", "glitch"], v="hv_ahmei_palm", fx=["glow"], win={"kind": "redink", "title": "REMINDER",
                                                          "rows": ["UPCOMING ASCENSION", "AH-MEI · 61 YEARS", "Scheduled: 7 days",
                                                                   "We look forward to serving you!"]})
L("Ren", "You knew. You've always known.", "hard", v="hv_ren_close", cam="push")
L("SystemLan", "Chin up, br...", "glitch_soft", ["glitch"], v="hv_glitch", fx=["glitch"])
L("System", "We regret to inform you that this question is outside our service area. Mind the flame, Keeper.", "cheerful", v="hv_glitch",
  fx=["glitch"])
L("Narrator", "Heaven doesn't take the worthy. It takes the full ones. And in seven days, it was coming for a little girl who folded boats for the dead.", "heavy",
  v="hv_wide", cam="pull", fx=["mist", "glow"])
B(1.0, "black", ["silence"])

# ───────────────────────── S15 END CARD ─────────────────────────
scene("s15", "End card", "none", "endcard")
L("Narrator", "One mother home. One daughter scheduled.", "cold", v="endcard", cam="title")
L("Narrator", "Next time, Nine Peaks: Qualifiers. Subscribe, and mind the flame.", "warm", v="endcard")
B(9.0, "endcard")
