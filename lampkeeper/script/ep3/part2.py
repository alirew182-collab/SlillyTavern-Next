# part 2 — the banquet → midpoint (seven hours) → Yan Shu → the toast (catches up with the hook)

# ───────────────────────── S06 FORTY JARS ─────────────────────────
scene("s06", "Forty jars", "interior_dusk", "tension")
B(1.8, "fj_hall", ["crowd", "bell_far"], cam="pull", fx=["flicker", "dust"])
L("Narrator", "The banquet hall of the Iron Crane. Three hundred lanterns. Six Alliance elders. Forty servants in white gloves.", "cold",
  v="fj_hall", cam="pull", fx=["flicker"])
L("Narrator", "And forty jars of Moon-Dew wine, a gift from a merchant on the coast. The best jar stood beside Instructor Hu's seat.", "cold",
  v="fj_jar", cam="push", fx=["flicker"])
L("Narrator", "Tonight, Instructor Hu's seat was mine.", "quiet", v="fj_ren_seat", cam="push", fx=["glow"])
L("Narrator", "When you can see lamps, a banquet looks different. Every guest has a small flame over their head. Every flame has a number.", "quiet",
  v="fj_lamps", cam="push", fx=["glow", "flicker"])
L("Narrator", "Forty years. Twelve years. Six. A wine steward with a limp had three months. I made a note to warn him about the stairs.", "dry",
  v="fj_lamps")
L("Patriarch", "Friends of the Nine Peaks. The Crane drinks to old debts and new alliances.", "proud", ["crowd"],
  v="fj_patriarch", cam="push", fx=["flicker"])
L("Patriarch", "Tonight the Golden Ledger honors us with its friendship. And the Moonwell honors us with... a servant.", "dry",
  ["crowd_gasp"], v="fj_patriarch", cam="push")
L("Narrator", "Patriarch Feng Wuji. Wildfire realm. One of nine people in the world who can feel a sparrow land a mile away.", "cold",
  v="fj_patriarch")
L("Narrator", "In my old life he wept at my master's funeral. I'd always thought it was guilt. I still didn't know.", "heavy",
  v="fj_patriarch")
L("System", "Scanning, Keeper! Forty jars of Moon-Dew. No lethal oil detected. What a lovely, safe, ordinary party!", "cheerful",
  ["ui_tick"], v="fj_jar", cam="push", win={"kind": "info", "title": "SCAN", "rows": ["Moon-Dew wine × 40",
                                                                                   "Lethal oil: NONE", "Vibes: festive"]})
L("Narrator", "Clean. All forty. I checked the cups. I checked the spoons. I checked the honey cakes, twice.", "dry",
  v="fj_ren_seat", cam="push")
L("Narrator", "Wu Shen had told me: watch the hands, not the cups. So I watched hands.", "cold", v="fj_hands", cam="push",
  fx=["slowmo"])
L("Narrator", "White gloves pouring. White gloves carrying. Jin Hao's hands, shaking with rage, still smelling of koi.", "cold",
  v="fj_hands", cam="push")
L("Feng", "You're not eating. You're counting. You do that, don't you? Count things.", "dry", v="fj_feng_seat", cam="push")
L("Ren", "Old habit.", "quiet", v="fj_ren_seat")
L("Feng", "You're sixteen. You don't have old habits.", "dry", v="fj_feng_seat")
L("Ren", "I'm older than I look, Young Master.", "quiet", v="fj_ren_seat")
L("Feng", "Your master is the only person who ever beat my father. Did you know that? Twenty years ago. In this hall.", "quiet",
  v="fj_feng_close", cam="push")
L("Feng", "She could have taken his sword. That's the custom. She handed it back and said, keep it, you'll need it for your son.", "quiet",
  v="fj_feng_close")
L("Feng", "He's never forgiven her. I've never understood why she did it.", "quiet", v="fj_feng_close")
L("Ren", "She does that. Gives things back.", "quiet", v="fj_ren_seat", cam="push")
L("System", "Oh! Reminder, Keeper. A compatible lamp is sitting right next to you. Twenty-three years. Oil transfer available!", "cheerful",
  ["chime"], v="fj_transfer", cam="drift", fx=["glow"],
  win={"kind": "hidden", "title": "OIL TRANSFER", "rows": ["DONOR: FENG TAI · 23 YEARS", "RECIPIENT: HU LAN · 1 DAY",
                                                         "Confirm?   YES / NO"]})
L("Narrator", "Twenty-three years. He'd never miss one. I'd decided that nine days ago, at dawn, with a very clear head.", "heavy",
  v="fj_transfer")
L("Narrator", "Then he'd told me about the sword she gave back.", "quiet", v="fj_feng_close", cam="push")
L("Narrator", "I closed the window. I didn't say no. I just closed it.", "quiet", ["ui_tick"], v="fj_ren_seat", cam="push")
L("Tao", "Junior Brother. Tea. You haven't touched anything all night. Master would scold me.", "soft", v="fj_tao_pour",
  cam="push", fx=["steam"])
L("Narrator", "Senior Brother Tao poured my tea. He didn't drink. He wiped the rim of my cup with his gloved thumb before he set it down.", "quiet",
  v="fj_tao_thumb", cam="push", fx=["slowmo", "steam"])
L("Narrator", "I thought it was manners.", "quiet", v="fj_tao_thumb")
L("Narrator", "His own cup sat untouched beside him the whole evening. When he finally moved it, it left a wet ring on the lacquer. The cup had been dry.", "quiet",
  v="fj_tao_cup", cam="push", fx=["slowmo"])
L("JinHao", "Moonwell. I'll be sending your sect a bill for the silk. And the koi. Two of them have filed complaints.", "offended",
  v="fj_jin_wet", cam="push", fx=["drips"])
L("Ren", "Send it to clause fourteen, Young Master Jin.", "calm", v="fj_ren_seat")
L("Narrator", "Across the hall, a Ledger elder choked on his honey cake. Somebody had finally read clause fourteen.", "dry",
  v="fj_hall", cam="push", fx=["flicker"])
L("System", "Scanning tea! No lethal oil detected. Senior Brother Tao is a wonderful host!", "cheerful", v="fj_tao_pour",
  win={"kind": "info", "title": "SCAN", "rows": ["Tea: clean", "Lethal oil: NONE"]})

# ───────────────────────── S07 MIDPOINT — SEVEN HOURS ─────────────────────────
scene("s07", "Seven hours", "interior_dusk", "tension")
L("Narrator", "I could see every lamp in the hall. But I'd also learned a trick in the last nine days. I could reach for a lamp I knew well, wherever it was.", "quiet",
  v="sh_ren_eyes", cam="push", fx=["glow"])
L("Narrator", "So I reached for hers. Just to see one day of oil. Just to breathe.", "quiet", v="sh_ren_eyes", cam="push")
B(1.2, "sh_lanlamp", ["lamp_chime"], cam="push", fx=["glow"], lamp={"who": "HU LAN", "oil": "7 HOURS"})
L("Narrator", "Seven hours.", "cold", ["heartbeat"], v="sh_lanlamp", cam="push", fx=["glow"],
  lamp={"who": "HU LAN", "oil": "7 HOURS"})
L("Narrator", "This morning she'd had a full day. A day is twenty-four hours. I'd been sitting here for three.", "cold",
  v="sh_ren_face", cam="push")
L("Ren", "Lamp. Why is her oil dropping? She's not here. She hasn't drunk anything.", "urgent", v="sh_ren_face", cam="push")
L("System", "Lamps don't care where you sit, Keeper! A flame burns down where it is.", "cheerful", v="sh_window",
  win={"kind": "warn", "title": "LIFE LAMP", "rows": ["HU LAN · 7 HOURS", "Rate of burn: ACCELERATING",
                                                     "Cause: drowned oil in the flame"]})
L("Ren", "Drowned oil. In her flame. Since when?", "urgent", v="sh_ren_face")
L("System", "Since about noon!", "cheerful", v="sh_window")
B(1.0, "black", ["silence"])
L("Narrator", "Noon. The inn at Crane Ford. Her favorite cup. The chipped one.", "cold", v="sh_tea_flash", cam="push",
  fx=["sepia", "steam"])
L("Narrator", "Two pinches in hot tea.", "cold", v="sh_tea_flash", cam="push", fx=["sepia"])
L("Lan", "Mm. Bitter. You let it steep too long again, brat.", "warm", v="sh_lan_flash", cam="push", fx=["sepia"])
B(1.2, "sh_pouch", ["heartbeat"], cam="push", fx=["slowmo"])
L("Narrator", "Moonflower root is sweet. Every apprentice herbalist knows that. It tastes like honey and dust.", "cold",
  v="sh_pouch", cam="push")
L("Narrator", "Drowned Lily is bitter. It grows only in black water. It doesn't kill you. It just makes your flame forget how to burn.", "cold",
  v="sh_pouch", cam="push")
L("Narrator", "In my first life, my master drank her death at this table. In this one, she drank it from my hands.", "broken",
  v="sh_ren_broken", cam="push", fx=["slowmo"])
L("Narrator", "Watch the hands, not the cups. I'd been watching everyone's hands all night. Except mine.", "broken",
  v="sh_ren_hands", cam="push", fx=["slowmo"])
L("System", "Penalty preview! If Hu Lan's lamp goes out, all remaining Memory Oil will be forfeited. We're so sorry. We're rooting for you!", "cheerful",
  ["glitch"], v="sh_window", fx=["glitch"], win={"kind": "penalty", "title": "PENALTY PREVIEW",
                                                 "rows": ["Hu Lan's lamp: 7 HOURS", "Memory Oil at risk: 14 years",
                                                          "We're rooting for you!"]})

# ───────────────────────── S08 YAN SHU — LET HIM POUR ─────────────────────────
scene("s08", "Let him pour", "temple_water", "villain")
B(1.6, "ys_temple", ["drip", "low_drone"], cam="push", fx=["mist", "ripple"])
L("Eel", "Patriarch. It's done. The Red Kite drank the Lily at noon. From his hand.", "hiss", v="ys_eel", cam="push")
L("YanShu", "Of course she did. He'd guard her cup at the banquet. So we never went near the banquet.", "velvet",
  v="ys_yanshu", cam="push", fx=["mist"])
L("YanShu", "A man who remembers the future is a man who fights the last war. He watches the table where she died. So we let him pour.", "velvet",
  v="ys_yanshu_close", cam="push")
L("Eel", "And if he finds a cure?", "hiss", v="ys_eel")
L("YanShu", "There is only one cure for a flame that forgot how to burn. Oil.", "velvet", v="ys_bowl", cam="push",
  fx=["ripple"])
L("YanShu", "Twenty-three years of it are sitting at his elbow. Tonight he'll take some. And then he'll understand me.", "velvet",
  v="ys_yanshu_close", cam="push")
L("YanShu", "Go to the inn, Eel. Just in case he's more stubborn than I hope. Make sure the lamp is cold when he arrives.", "velvet",
  v="ys_yanshu", cam="push")
L("Eel", "And the boy with the talismans?", "hiss", v="ys_eel")
L("YanShu", "Let him hold his stairs. Boys like that always do.", "velvet", v="ys_moon", cam="push", fx=["mist"])

# ───────────────────────── S09 THE TOAST ─────────────────────────
scene("s09", "The toast", "interior_dusk", "tension")
L("Narrator", "I stood up. Four hours north to the fortress meant two hours back at a gallop. She had seven.", "urgent",
  v="ts_ren_stand", cam="push")
L("Patriarch", "Sit down, Moonwell. The Crane is about to drink.", "cold", ["crowd_gasp"], v="ts_patriarch", cam="push")
L("Narrator", "The last toast of the Iron Crane is drunk in the dark. It's an old custom. Every lantern goes out, so that no one can see who weeps.", "quiet",
  v="ts_dark", cam="push", fx=["flicker"])
B(1.4, "ts_dark", ["flame_out"], cam="push", fx=["fadeout"])
L("Narrator", "In the dark, a hand filled the cup at Instructor Hu's seat.", "whisper", v="ts_hand", cam="push",
  fx=["glow", "slowmo"])
L("System", "Warning! Lethal oil detected in your cup, Keeper. We strongly recommend not drinking it.", "cheerful",
  ["glitch"], v="ts_cup", cam="push", fx=["glitch"], win={"kind": "warn", "title": "WARNING",
                                                        "rows": ["LETHAL OIL DETECTED", "Type: Drowned Lily",
                                                                 "Recommendation: do not drink"]})
L("Narrator", "Drowned Lily. The same thing burning in my master's flame. Poured for her seat, in case my plan failed.", "cold",
  v="ts_cup", cam="push")
L("System", "Oh! Hidden quest available, Keeper. The Lampfire Scripture, Form Three. Wick Trim.", "cheerful", ["chime"],
  v="ts_window", cam="drift", fx=["glow"],
  win={"kind": "hidden", "title": "HIDDEN QUEST", "rows": ["FORM THREE · WICK TRIM", "Cut the drowned part out of a flame.",
                                                         "Requirement: learn it on your own flame first."]})
L("Ren", "On my own flame. You mean I need the poison inside me.", "low", v="ts_ren_cup", cam="push")
L("System", "We couldn't possibly recommend that! But technically... yes.", "cheerful", v="ts_window")
L("Narrator", "To cut a poison out of her flame, I needed to know what it tasted like in mine.", "cold", v="ts_ren_cup",
  cam="push")
L("Feng", "Lamp boy. Your lips are already blue. Put it down.", "sharp", v="ts_feng", cam="push")
L("Narrator", "So I drank it.", "cold", ["glass_fall"], v="hk_drink", cam="shake", fx=["flash", "slowmo"])
B(1.0, "ts_poison", ["heartbeat", "underwater"], cam="shake", fx=["darkcore", "ripple"])
L("System", "Drowned oil detected in your flame! Wick Trim unlocked. Also, you are dying. Please be quick!", "cheerful",
  ["glitch"], v="ts_poison", fx=["glitch"], win={"kind": "status", "title": "STATUS",
                                                 "rows": ["FLAME: 61% ▼", "Poison: Drowned Lily", "WICK TRIM: unlocked",
                                                          "Time to cold flame: ~3 hours"]})
L("Ren", "Thank you for the toast, Patriarch. I have to leave.", "strained", ["crowd_gasp"], v="ts_ren_stand", cam="push")
L("Patriarch", "No guest leaves the Crane's table before the last cup is cold. That is our law.", "cold", v="ts_patriarch",
  cam="push")
L("Feng", "Then he leaves through me, Father. Crane law. A guest who defeats the heir may go wherever he likes.", "hard",
  ["sword_ring", "crowd_gasp"], v="ts_feng_stand", cam="push")
L("Narrator", "He didn't have to say that. Nobody in that hall would have stopped me from dying in my seat.", "quiet",
  v="ts_feng_stand", cam="push")
L("Feng", "Courtyard, lamp boy. And try not to die before I've had my rematch.", "dry", v="ts_feng_stand")
