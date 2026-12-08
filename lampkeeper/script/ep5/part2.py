# part 2 (fight: stand on my boat → the moon mark (midpoint) → the tide hour → the crossing)

# ───────────────────────── S07 FIGHT: STAND ON MY BOAT ─────────────────────────
scene("s07", "Fight: stand on my boat", "storm_sea", "battle")
B(1.4, "sb_incense", ["chime_soft", "wind"], cam="push", fx=["smoke", "mist"])
L("Narrator", "One stick of incense. About two hundred breaths. On a boat the length of a coffin, against the Third Tide of the Drowned Moon.", "cold",
  v="sb_boat_wide", cam="pull", fx=["mist"])
L("System", "Opponent! Wu Shen, the Ferryman. Third Tide Lord, Bonfire realm. Previous meetings: one. Previous result: you were carried out.", "cheerful",
  ["ui_tick"], v="sb_wushen", win={"kind": "boss", "title": "OPPONENT",
                                   "rows": ["WU SHEN · THE FERRYMAN", "Third Tide · Bonfire realm", "Meetings: 1",
                                            "Result: you were carried out"]})
L("Ren", "I wasn't carried. I was helped.", "flat", v="sb_ren", cam="push")
L("WuShen", "Low Tide.", "gravel", ["water_surge"], v="sb_lowtide", cam="shake", fx=["mist", "speed"])
B(1.0, "sb_tilt", ["water_splash_big", "crack"], cam="shake", fx=["drips"])
L("Narrator", "He didn't swing at me. He swung at the sea. The boat stood up on its end like a door.", "fast", v="sb_tilt", cam="shake")
L("Ren", "Wick Step.", "quiet", ["whoosh"], v="sb_wick", cam="panr", fx=["speed", "afterimage"])
L("Narrator", "Wick Step needs an enemy's breath to hide in. Wu Shen breathed like a tide. Long and slow, and every gap was a mile wide and an hour away.", "fast",
  v="sb_wick")
B(1.0, "sb_oar_sweep", ["whoosh_heavy"], cam="shake", fx=["speed"])
B(0.8, "sb_ren_hang", ["splash"], cam="shake", fx=["drips"])
L("WuShen", "Your feet are wet, Keeper. That's half off.", "gravel", v="sb_wushen_close", cam="push")
L("Ren", "Half on.", "strain", v="sb_ren_hang")
L("System", "Status! Balance: questionable. Incense: one third. Dignity: in the water!", "cheerful", ["ui_tick"], v="sb_ren_hang",
  win={"kind": "status", "title": "STATUS", "rows": ["Balance: questionable", "Incense: 1/3", "Dignity: in the water"]})
L("WuShen", "Low Tide. Second wave.", "gravel", ["water_surge"], v="sb_lowtide", cam="shake", fx=["mist", "speed"])
B(1.0, "sb_wave", ["water_roar", "impact"], cam="shake", fx=["drips", "speed"])
L("Narrator", "Snuff needs a wick. Every technique has one, the point the whole thing hangs from. Low Tide's was the blade of the oar. I couldn't get near it.", "fast",
  v="sb_oar_close")
L("Narrator", "But the oar wasn't the technique. The boat was.", "cold", v="sb_ren_eyes", cam="push")
L("Ren", "Snuff.", "roar", ["snuff", "impact_big"], v="sb_snuff_boat", cam="shake", fx=["flash", "impact", "freeze"])
B(1.2, "sb_flat", ["water_recede", "thud"], cam="push", fx=["mist", "drips"])
L("Narrator", "I pinched the keel. The sea let go of it. For one breath, the most dangerous boat in the world was just a boat.", "fast",
  v="sb_flat")
L("WuShen", "Hm. Good. Now. Last Crossing. Quarter strength.", "gravel", ["riser"], v="sb_lastcross", cam="push", fx=["glow", "mist"])
L("Narrator", "Quarter strength. In my old life, a quarter of Last Crossing cut a war junk in half.", "cold", v="sb_lastcross")
L("Narrator", "Last Crossing leaves him blind for three breaths. I knew that. He knew I knew. So he wasn't swinging at me. He was asking me something.", "cold",
  v="sb_lastcross")
B(1.0, "sb_lastcross_wave", ["water_split", "impact_big"], cam="shake", fx=["flash", "speed"])
L("Ren", "One.", "strain", v="sb_ren_run", cam="push", fx=["speed"])
L("Ren", "Two.", "strain", v="sb_ren_run", fx=["speed", "afterimage"])
L("Narrator", "I could have hit him. Three breaths, blind, open throat. My hand knew the way. It had done it before, in another life.", "cold",
  v="sb_blind", cam="push")
B(1.6, "sb_touch", ["chime_soft", "silence"], cam="push", fx=["slowmo", "mist"])
L("Narrator", "I put two fingers on his oar instead. Gently. Like knocking on a door.", "quiet", v="sb_touch", cam="push")
L("Ren", "Three. I'm still on your boat, Ferryman.", "quiet", v="sb_touch")
B(1.6, "sb_incense_out", ["flame_out"], cam="push", fx=["smoke"])
L("WuShen", "So you are. And you knocked.", "gravel", v="sb_wushen_smile", cam="push")
L("WuShen", "The last man who stood on this boat for a whole stick of incense was me. I was nineteen. I'd just buried a wife who didn't die.", "heavy",
  v="sb_wushen_smile")
L("System", "Side quest complete! Stand On It. Reward: passage. One crossing, one return. Fare: unknown!", "cheerful", ["chime"],
  v="sb_window", win={"kind": "reward", "title": "SIDE QUEST COMPLETE",
                      "rows": ["STAND ON IT", "Reward: passage", "One crossing · one return", "Fare: unknown"]})

# ───────────────────────── S08 THE MOON MARK (MIDPOINT) ─────────────────────────
scene("s08", "The moon mark", "night_mist", "mystery")
B(1.6, "mk_jetty", ["drip", "wind"], cam="pull", fx=["mist", "fireflies"])
L("Narrator", "We sat on the jetty and waited for the tide. Jun taught Ah-Mei to draw ducks. She taught him to fold them into boats. They both thought they were winning.", "warm",
  v="mk_jun_ahmei", cam="push", fx=["fireflies"])
L("Jun", "See, the duck is the talisman. The boat is the delivery system.", "proud", v="mk_jun_ahmei")
L("AhMei", "Papa says ducks are for the living. Boats are for the dead.", "tiny", v="mk_ahmei_fold", cam="push")
L("Jun", "Then this is a duck in a boat. It's for everyone.", "delighted", v="mk_jun_ahmei")
L("WuShen", "Watch her palm, Keeper. When the moon comes out of the clouds.", "gravel", v="mk_wushen", cam="push")
B(1.8, "mk_moon", ["low_drone"], cam="tiltup", fx=["rays", "mist"])
B(2.0, "mk_palm", ["chime_soft", "heartbeat"], cam="push", fx=["glow", "slowmo"])
L("Narrator", "A crescent of white light opened in the middle of her hand. Like an eye.", "cold", v="mk_palm", cam="push", fx=["glow"])
L("WuShen", "A moon mark. Heaven chooses one in ten thousand. The temples call it the highest honour under the sky.", "gravel",
  v="mk_wushen")
L("WuShen", "At the full moon, the chosen go up. A pillar of light. The whole village kneels. Lit by Heaven.", "gravel", v="mk_wushen",
  cam="push")
L("Ren", "Ascension.", "quiet", v="mk_ren", cam="push")
L("WuShen", "Her mother had the same mark. Twenty years ago, on this jetty, I held her hand until the light pulled it out of mine.", "heavy",
  v="mk_flash_wife", cam="push", fx=["sepia", "rays"])
L("WuShen", "The village sang. The priests wept for joy. And I watched her face all the way up.", "heavy", v="mk_flash_pillar",
  cam="tiltup", fx=["sepia", "glow"])
L("WuShen", "She was screaming, Keeper.", "broken", v="mk_flash_scream", cam="push", fx=["sepia", "slowmo"])
B(1.8, "mk_wushen_close", ["silence"], cam="push", fx=["mist"])
L("WuShen", "Nobody else heard it. Only me. And one man who came to me a month later, with black water in his hands, and said: I heard it too. I'll tell you why she screamed.", "heavy",
  v="mk_wushen_close")
L("Ren", "Yan Shu.", "cold", v="mk_ren")
L("WuShen", "The full moon is in seven days. The same night your friend's mother wakes up under the sea.", "gravel", v="mk_wushen",
  cam="push")
L("Narrator", "Seven days. The qualifiers. Tao's mother. Ah-Mei. Everything I cared about had decided to happen on the same night. That's never a coincidence. That's a schedule.", "cold",
  v="mk_ren_think", cam="push")
B(1.6, "mk_wushen_lamp", ["lamp_chime"], cam="push", fx=["glow"], lamp={"who": "WU SHEN", "oil": "7 DAYS"})
L("Narrator", "His lamp said seven days too. I didn't ask what he planned to do on the full moon if I failed. He'd walked into the sea once already, in another life.", "heavy",
  v="mk_wushen_lamp")
L("WuShen", "Here's my fare, Keeper. I'll row you to the Drowned Hall, and I'll bring you back. And on the full moon, you'll do what you did in the rain, for the man in the black gloves.", "gravel",
  v="mk_wushen", cam="push")
L("Ren", "Lampshade.", "quiet", v="mk_ren")
L("WuShen", "You hid a flame from a storm. Hide hers from the sky.", "gravel", v="mk_wushen_close", cam="push")
L("Ren", "And if Heaven looks harder?", "quiet", v="mk_ren")
L("WuShen", "Then you'll be the second man who heard something scream.", "heavy", v="mk_wushen_close")
L("System", "Hidden quest unlocked! Hide a flame from Heaven. Reward: classified. Penalty: also classified. We're as surprised as you are!", "cheerful",
  ["glitch"], v="mk_window", fx=["glitch"], win={"kind": "hidden", "title": "HIDDEN QUEST",
                                                "rows": ["HIDE A FLAME FROM HEAVEN", "Ah-Mei · full moon · 7 days",
                                                         "Reward: classified", "Penalty: classified"]})
L("Narrator", "The System has never been surprised by anything. I filed that away too.", "cold", v="mk_ren_think")

# ───────────────────────── S09 THE TIDE HOUR ─────────────────────────
scene("s09", "The tide hour", "temple_water", "villain")
B(1.6, "v_temple", ["low_drone", "drip"], cam="pull", fx=["mist"])
L("Tao", "Patriarch. He goes to Willow Ferry the day after tomorrow, on the dawn tide. He told me himself.", "soft", v="th_tao", cam="push",
  fx=["flicker"])
L("YanShu", "I know he did, Ming. He told you so that you could tell me. It's a kindness. He's very kind. It's his worst habit.", "velvet",
  v="v_yanshu", cam="push")
L("Tao", "Then you know he lied.", "soft", v="th_tao")
L("YanShu", "About the hour. The Keeper lies about the hour, never about the place. People who love the truth lie very precisely.", "velvet",
  v="v_yanshu")
L("YanShu", "It doesn't matter. Hours are for men who wait on docks. I'll wait at the door.", "velvet", v="v_moon_eye", cam="push")
L("YanShu", "Besides. Willow Ferry has many boats. And every man with a drowned brother is a man I can talk to.", "velvet",
  v="ty_bucket", cam="push", fx=["ripple"])
B(1.6, "ty_boatman", ["water_rise", "heartbeat"], cam="push", fx=["darkcore", "ripple"])
L("Boatman", "Tonight, Patriarch. The evening tide. The Ferryman's boat. I'll light the blue lantern. And my brother?", "pleading",
  v="ty_boatman", cam="push")
L("YanShu", "Is sleeping very peacefully. Light the lantern, Gao.", "velvet", v="ty_boatman")
L("Tao", "Patriarch. My mother.", "soft", v="th_tao", cam="push")
L("YanShu", "Is the bait, Ming. You don't hurt bait. You keep it very fresh.", "velvet", v="v_yanshu")
L("YanShu", "Let the Keeper come. Let him see the Hall. I don't need to beat him, Ming. I only need him to look up.", "velvet",
  v="v_moon_eye", cam="push")
B(1.4, "ty_tao_gloves", ["drip", "heartbeat"], cam="push", fx=["drips"])
L("Narrator", "When the bowl went still, Tao pulled his gloves back on. Wet. Then he did something the Patriarch didn't see. He started running.", "cold",
  v="ty_tao_gloves", cam="push")

# ───────────────────────── S10 THE CROSSING ─────────────────────────
scene("s10", "The crossing", "storm_sea", "tension")
B(1.6, "cr_depart", ["splash", "bell_far"], cam="pull", fx=["mist"])
L("Narrator", "We left on the evening tide. Jun stayed on the jetty with Ah-Mei and forty paper ducks. He said he was guarding her. She said she was guarding him.", "warm",
  v="cr_jun_ahmei", cam="push", fx=["mist"])
L("Jun", "If you're not back by morning, I'm coming down there with a waterproof candle!", "shout", v="cr_jun_ahmei")
B(1.4, "cr_salt", ["hiss_salt"], cam="push", fx=["dust"])
L("Narrator", "I poured a line of salt along the jetty before we left. Old fisherman's habit. The drowned can't cross salt.", "quiet",
  v="cr_salt")
B(1.6, "cr_boatman_walk", ["footsteps"], cam="push", fx=["mist"])
L("Narrator", "Old Gao from the harbor came down to wish us luck. He walked the long way around the salt. His sleeves were wet on a dry evening. I thought he was being polite.", "quiet",
  v="cr_boatman_walk")
B(1.4, "cr_blue_lantern", ["fire_whoomp"], cam="push", fx=["glow", "mist"])
L("Narrator", "Behind us, on the dark harbor, somebody lit a lantern. It was blue.", "cold", v="cr_blue_lantern", cam="push")
B(1.6, "cr_sea_night", ["wind", "splash"], cam="pull", fx=["mist", "rain"])
L("WuShen", "Third buoy. From here, the water learns your name. Don't tell it anything else.", "gravel", v="h5_wushen", cam="push",
  fx=["rain", "mist"])
B(1.6, "cr_yinyu_buoy", ["bell_far", "wind"], cam="push", fx=["mist", "violet"])
L("YinYu", "Evening, Ferryman. Evening, Keeper. Lovely night to go somewhere you can't come back from.", "soft", v="cr_yinyu_buoy",
  cam="push", fx=["mist", "violet"])
L("Ren", "Do you have a letter for me?", "cold", v="h5_ren")
L("YinYu", "Not tonight. Tonight I'm only watching. The ferry always goes back. That's the trouble with ferries. They remember the way.", "soft",
  v="y_yinyu_close", cam="push", fx=["violet", "mist"])
L("Narrator", "When I looked again, the buoy was empty. And the lamp in my sleeve had gone cold.", "cold", v="cr_sleeve", cam="push")
B(1.8, "cr_descend", ["underwater", "low_boom"], cam="push", fx=["bubbles", "caustics"])
L("Narrator", "Then the Ferryman leaned on his oar, the sea opened like a trapdoor, and the boat went down a staircase made of water.", "fast",
  v="cr_descend", cam="push", fx=["bubbles", "caustics"])
