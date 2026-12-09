#!/usr/bin/env python3
"""Episode 8 — "The Drowned Moon" — the director script.

    python3 tools/ep8.py && python3 tools/make_audio.py tools/cues/ep8.json

Story spine (every fight moves the plot):
  hook      the North Stairs: Jun's fated night (two years away) is rescheduled to THREE nights from now
  fight 1   cultists rise out of the rain on the stairs (skirmish) — "the stairs are booked"
  fight 2   Gu Sheng of the Enforcement Hall seals Moonwell; Ren takes his seal with a broom (skirmish, humiliation)
  fight 3   a thief at Lan's sword rack, Azure Tide footwork (skirmish, traitor clue)
  fight 4   Wu Shen the Ferryman comes up out of the well for Ah-Mei (medium, respected enemy)
  midpoint  the Lampfire Scripture was never hidden in the well. It was the stopper. Ren opened the door two years early.
  twist     the "little fish" is not Tao (wet gloves: he measures the well) — it is Qiao Bai, still full of black water
  fight 5   the third night: the Drowned Moon rises through the well; Qiao with Lan's sword; Jun on the stairs (finale)
  cliff     Jun's lamp goes out — and relights, in Lan's handwriting. Hu Lan: OIL 3 DAYS. "Chin up, br—"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep8")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "GuSheng": "gu", "WuShen": "wushen"})
QI.update({"gu": "#c89cff", "wushen": "#cfe0ff", "gao": "#5fd6e8", "thief": "#3fb8a8"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = {"kind": "moonwell", "view": "hall", "tod": "night"}
STAIRS = lambda tod, **kw: {"kind": "moonwell", "view": "stairs", "tod": tod, **kw}  # noqa: E731


def episode():
    # ═══ COLD OPEN — the north stairs, rain ═══
    sc = Talk("hook_open", STAIRS("night", rain=True), {"jun": C(700, pose="sit"), "ren": C(1180, weapon="broom", face=-1)},
              music=("tension", 0.42), amb="night_rain", lead=1.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "In my first life, Lu Jun died on the north stairs of Moonwell. Two years from tonight. I had started sweeping them early.", shot="wide")
    sc.L("Jun", "warm", "You sweep these every night now. They're stairs, Ren. They're not that dirty.", shot="mcu")
    sc.L("Ren", "quiet", "They will be.", shot="cu")
    sc.lamp("jun", "LU JUN", "OIL: 728 DAYS", d=4.0)
    sc.beat(1.6, "mcu", who="jun")
    sc.sfx("drip", 0.8)
    sc.L("Narrator", "cold", "Then the rain started running uphill.", shot="insert:wet_prints")
    sc.act("ren", "turn", face=-1)
    sc.sfx("bubble", 0.7)
    sc.L("Cultist", "whisper", "The stairs are booked, Keeper.", shot="wide")
    sc.L("Ren", "cold", "Jun. Ducks.", shot="cu")
    sc.L("Jun", "fast", "Always.", shot="mcu")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): two cultists out of the rain ──
    fx = Fight("hook_fight", STAIRS("night", rain=True),
               {"jun": C(520, weapon="none"), "cultist2": C(820, look="cultist", face=-1), "ren": C(1120, weapon="broom"), "cultist": C(1480, look="cultist", face=-1)},
               music=("fight", 0.6), amb="night_rain", lead=0.3)
    fx.guard(0.5)
    fx.attack("cultist", "ren", "palm", "dodge", d=0.42, push=110)
    fx.trade("ren", "cultist", n=6, d=0.27)
    fx.attack("cultist2", "jun", "swing", "dodge", d=0.4, push=120, close=False)
    fx.say("Jun", "panic", "Why do they always come up the stairs? There's a perfectly good gate!", hold=False)
    fx.phase("ren", "cultist", 8, seed=801, aerial=False)
    fx.attack("jun", "cultist2", "palm", "block", d=0.4)
    fx.phase("cultist2", "jun", 5, seed=802, waves=False, aerial=False)
    fx.wave("cultist", "ren", "dodge", charge=0.45, travel=0.35, kind="whipwave")
    fx.say("Narrator", "cold", "They didn't fight to win. They fought like men taking measurements.", hold=False)
    fx.phase("ren", "cultist", 9, seed=803, waves=False)
    fx.say("Jun", "fast", "Ren! Mine's doing the thing where he goes all liquid!", hold=False)
    fx.phase("cultist2", "jun", 4, seed=804, waves=False, aerial=False)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["cultist2"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.sfx("thunder", 0.8, at=t + 1.15)
    fx.fx("blast", t + 1.1, fx.pos["cultist2"], c="#fff27a", p=1.6)
    fx.mv("cultist2", "fall", 1.0, at=t + 1.1, x1=fx.pos["cultist2"] - 240)
    fx.cur = t + 1.8
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=90, power=2.0, name="Broom Form: Sweeping")
    fx.guard(0.8)
    fx.end(0.1)

    sc = Talk("hook_after", STAIRS("night", rain=True), {"jun": C(640), "ren": C(960, weapon="broom"), "cultist": C(1320, look="cultist", face=-1, pose="kneel")},
              music=("mystery", 0.45), amb="night_rain", lead=0.6, narr=("wide", "ren"))
    sc.L("Cultist", "whisper", "Three nights, little brother. Count the steps while you can.", shot="mcu", to="jun")
    sc.act("cultist", "dissolve")
    sc.sfx("bubble", 0.8)
    sc.sfx("water_whip", 0.4)
    sc.beat(1.2, "wide")
    sc.sys("SCHEDULE UPDATE", ["LU JUN · the North Stairs", "730 days  →  3 NIGHTS", "Thank you for your patience!"], d=5.4, glitch=True)
    sc.L("System", "cheerful", "Schedule update! Lu Jun, the north stairs. Moved up from seven hundred and thirty days, to three nights!", shot="wide")
    sc.lamp("jun", "LU JUN", "OIL: 3 DAYS", d=5.0, red=True)
    sc.beat(1.6, "mcu", who="jun")
    sc.L("Jun", "quiet", "Three days? But I was rich on Tuesday!", shot="mcu")
    sc.L("Narrator", "heavy", "Debts are never destroyed. Only transferred. Heaven's Pardon had struck Moonwell's debts. Someone had picked them up, and moved them closer.", shot="ren")
    sc.lamp("ren", "BAI REN", "ASCENSION: 38 DAYS", d=4.0, red=True)
    sc.beat(1.4, "cu", who="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 8 · The Drowned Moon"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ DAWN — Moonwell, the quest ═══
    sc = Talk("quests", YARD("dawn"), {"ren": C(700, weapon="broom")}, music=("system", 0.42), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "Moonwell. Forty disciples, one well, one Hall of Lamps, and a debt to every bank on the mountain. Home.", shot="wide")
    sc.sys("MAIN QUEST", ["Keep LU JUN alive", "for three nights.", "Reward: a fourth night!"], d=5.0)
    sc.L("System", "cheerful", "Main quest! Keep Lu Jun alive for three nights. Reward: a fourth night!", shot="mcu")
    sc.sys("HIDDEN QUEST", ["Where is the water", "coming from?", "Hint: down."], d=4.6, glitch=True)
    sc.L("System", "cheerful", "Hidden quest! Where is the water coming from? Hint: down!", shot="wide")
    sc.L("Ren", "cold", "That's not a hint. That's how water works.", shot="cu")
    sc.L("System", "cheerful", "Your flame is very important to us!", shot="wide")
    sc.L("Narrator", "cold", "Thirty-eight days on my own lamp. Three nights on Jun's. I had stopped counting in years a long time ago.", shot="ren")
    sc.end(0.4)

    # ═══ The Hall of Lamps — counting ═══
    cast = {"ren": C(760, weapon="broom"), "lan": C(1160, face=-1)}
    sc = Talk("hall", HALL, cast, music=("family", 0.4), amb="interior_dawn", lead=2.0, narr=("wide", "ren"))
    sc.L("Lan", "firm", "You've counted them three times, brat. There are still forty. Forty-one, with the ugly new one.", shot="mcu")
    sc.L("Ren", "quiet", "Forty-one.", shot="cu")
    sc.L("Lan", "warm", "And mine's the red one, and it's fine, and you can stop staring at it like it owes you money.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "Every lamp in the hall burned down a little each night. That's what lamps do. I'd watched them for fifteen years.", shot="wide")
    sc.L("Ren", "cold", "Master. The guest lamp. Qiao Bai's.", shot="cu")
    sc.L("Lan", "firm", "The Azure Tide threw him out for the pill scandal, so I took him in. We take in strays. You were one.", shot="mcu")
    sc.lamp("lan", "QIAO BAI (guest)", "OIL: 41 YEARS", d=4.4)
    sc.L("Narrator", "cold", "Forty-one years. The same number as the night of the finals. Lamps go down by one day, every day. His hadn't moved.", shot="ren")
    sc.L("Ren", "quiet", "The Lamp rounds, probably.", shot="cu")
    sc.L("System", "cheerful", "We never round, Keeper!", shot="wide")
    sc.end(0.4)

    # ═══ The Alliance arrives — Gu Sheng ═══
    cast = {"lan": C(560), "ren": C(800, weapon="broom"), "jun": C(380, s=0.9), "gu": C(1320, look="gu", weapon="sword", face=-1), "guard": C(1620, look="guard", face=-1)}
    sc = Talk("alliance", YARD("morning"), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.4, narr=("wide", "ren"))
    sc.sfx("gong", 0.5, at=sc.t0 + 0.2)
    sc.L("GuSheng", "smug", "Gu Sheng, Enforcement Hall of the Righteous Alliance. Which one of you is the sect leader? I'm hoping it's not the one holding the mop.", shot="mcu")
    sc.L("Lan", "cold", "Hu Lan. Instructor. Our sect leader is ninety and asleep. Say what you came to say, little inspector.", shot="mcu")
    sc.act("gu", "read")
    sc.L("GuSheng", "smug", "Elder Gao Wen of the Alliance is missing, presumed murdered, by your champion, in front of nine thousand witnesses.", shot="mcu", react=True)
    sc.L("Ren", "cold", "He turned into water and left.", shot="cu")
    sc.L("GuSheng", "smug", "Nine thousand witnesses saw a servant attack an Elder with a broom. Nobody saw an Elder turn into anything.", shot="mcu")
    sc.L("GuSheng", "smug", "Heaven's Pardon is suspended pending review. Moonwell's debts are restored. And the Hall of Lamps is sealed as evidence.", shot="cu", react=True)
    sc.act("guard", "stamp")
    sc.sfx("thud", 0.8)
    sc.L("Narrator", "cold", "A sect that can't enter its own Hall of Lamps can't see who is dying. In my first life, that is exactly how the cult got in.", shot="insert:alliance_seal")
    sc.L("Lan", "firm", "Over my body.", shot="cu")
    sc.L("GuSheng", "smug", "That can be arranged. Retired duelists are cheap. Even cheaper than mops.", shot="mcu")
    sc.L("Ren", "cold", "Inspector. A duel. If I win, the seal comes off. If you win, you take the broom as evidence too.", shot="two", to="gu")
    sc.L("GuSheng", "smug", "Against a servant? With a stick? I'll do it one-handed.", shot="mcu")
    sc.L("Jun", "fast", "Oh, he's going to do it one-handed. Somebody get the bucket.", shot="mcu")
    sc.end(0.3)

    # ── FIGHT 2 (skirmish): Ren vs Gu Sheng ──
    fx = Fight("fight_gu", YARD("morning"), {"ren": C(700, weapon="broom", face=1), "gu": C(1260, look="gu", weapon="sword", face=-1)},
               music=("journey", 0.58), amb="mountain_wind", lead=0.3)
    fx.say("GuSheng", "smug", "Enforcement Sword. First Seal.", hold=True)
    fx.attack("gu", "ren", "thrust", "dodge", d=0.4, push=150, name="Enforcement Sword: First Seal")
    fx.attack("gu", "ren", "swing", "dodge", d=0.36, push=120)
    fx.attack("gu", "ren", "swing2", "parry", d=0.36)
    fx.phase("gu", "ren", 8, seed=811, waves=False)
    fx.say("Narrator", "cold", "He was good. Alliance-good. Trained by men who had never once been hungry.", hold=False)
    fx.phase("ren", "gu", 9, seed=812, waves=False)
    fx.say("GuSheng", "smug", "Is that all a champion has? Sweeping?", hold=True)
    fx.say("Ren", "cold", "You'd be surprised what ends up on the floor.", hold=True)
    fx.phase("gu", "ren", 6, seed=814, waves=False)
    fx.say("GuSheng", "furious", "Stand still and be arrested!", hold=False)
    fx.wave("gu", "ren", "dodge", name="Second Seal", charge=0.45, travel=0.35, power=1.6, color=QI["gu"])
    fx.flurry("ren", "gu", n=4, res=("hit", "block", "hit", "hit"), d=0.24, kinds=("sweep", "swing", "swing2"))
    fx.attack("ren", "gu", "sweep", "fall", d=0.5, push=70, power=1.6, name="Broom Form: Dustpan")
    fx.guard(0.4)
    fx.say("Jun", "shout", "That was one hand! He used one hand! Fair's fair!", hold=False)
    fx.rise("gu", d=0.7)
    fx.phase("gu", "ren", 6, seed=813, waves=False)
    fx.attack("ren", "gu", "thrust", "heavy", d=0.4, push=160, power=1.8)
    fx.mv("gu", "slide", 1.0, x1=fx.pos["gu"] + 420)
    fx.fx("splash", fx.cur + 0.8, fx.pos["gu"], y=-60, c="#9ab0e8")
    fx.sfx("splash", 0.9, at=fx.cur + 0.8)
    fx.cur += 1.2
    fx.sfx("crowd_laugh", 0.5)
    fx.cur = fx.say("Jun", "fast", "Straight into the duck pond! Mop him! Mop him!", hold=False) + 0.3
    fx.guard(0.6)
    fx.end(0.2)

    cast = {"gu": C(1300, look="gu", pose="kneel", face=-1), "ren": C(860, weapon="broom"), "suqing": C(2400, face=-1, weapon="sword")}
    sc = Talk("gu_after", YARD("morning"), cast, music=("mystery", 0.42), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.L("GuSheng", "furious", "You've assaulted the Alliance twice in four days, servant! That seal was signed by the Patriarch of the Iron Crane himself!", shot="mcu")
    sc.L("Ren", "cold", "Feng Wuji.", shot="cu")
    sc.L("GuSheng", "furious", "In three nights he comes with a hundred swords to take the Hall by force. Enjoy your bucket.", shot="mcu", react=True)
    sc.act("gu", "walk", x=2400)
    sc.act("suqing", "walk", x=1320)
    sc.sfx("footsteps", 0.5)
    sc.L("SuQing", "cold", "Three nights. Everyone on this mountain has the same calendar this week, Keeper.", shot="mcu")
    sc.act("suqing", "ledger")
    sc.sfx("bead_click", 0.6)
    sc.L("SuQing", "cold", "I audited your Pardon. Your friend's two years weren't stolen. They were pledged. As collateral. To the sea.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Pledged by whom?", shot="cu")
    sc.L("SuQing", "quiet", "The entry is written in Moonwell's own hand, with Moonwell's own seal. Someone inside your walls owes the sea, Keeper. And they've been paying in your friend.", shot="cu", react=True)
    sc.end(0.4)

    # ═══ Jun on the stairs ═══
    cast = {"jun": C(760, pose="sit"), "ren": C(1100, pose="sit", face=-1)}
    sc = Talk("jun_stairs", STAIRS("dusk"), cast, music=("family", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("Jun", "warm", "So. Last time. How did I die?", shot="mcu")
    sc.L("Ren", "quiet", "Jun.", shot="cu")
    sc.L("Jun", "firm", "You keep looking at these stairs like they killed someone. I'd like to know if it was me.", shot="mcu", react=True)
    sc.beat(1.4, "cu", who="ren")
    sc.L("Ren", "quiet", "You held them alone. All night. Everyone else was inside. In the morning, they found forty-one talismans on the steps. All ducks.", shot="cu", react=True)
    sc.L("Jun", "quiet", "And did anyone remember my name?", shot="mcu")
    sc.L("Ren", "quiet", "No.", shot="cu")
    sc.act("jun", "laugh")
    sc.L("Jun", "warm", "Then this time, make sure they do. Loudly. With the ducks.", shot="mcu")
    sc.L("Ren", "hard", "This time you stay in the Hall. Three nights. You don't go near these stairs.", shot="cu")
    sc.L("Jun", "warm", "Fine. Three nights inside. I'll draw talismans. I'll draw a very big door.", shot="two")
    sc.end(0.4)

    # ═══ WORDLESS — the living who died: Jun on the stairs ═══
    sc = Talk("wordless", STAIRS("dusk"), {"jun": C(860, pose="sit"), "ren": C(1500, face=-1)}, music=("lament", 0.55), amb="mountain_wind", lead=0.0)
    sc.beat(4.0, "wide")
    sc.act("jun", "boat")
    sc.beat(3.4, "mcu", who="jun")
    sc.beat(3.2, "insert", what="paper_boat")
    sc.beat(3.4, "cu", who="ren")
    sc.beat(3.6, "insert", what="north_stairs")
    sc.sfx("snuff", 0.45, at=sc.cur - 1.0)
    sc.beat(3.0, "cu", who="ren")
    sc.act("ren", "walk", x=1080)
    sc.beat(3.0, "two", who="ren", other="jun")
    sc.act("ren", "sit")
    sc.act("ren", "give_bun")
    sc.beat(3.2, "two", who="jun", other="ren")
    sc.act("jun", "laugh")
    sc.beat(3.0, "mcu", who="jun")
    sc.beat(3.6, "wide")
    sc.end(0.5)

    # ═══ The first night — the Hall, and a very big door ═══
    cast = {"jun": C(700, pose="sit"), "lan": C(1020, pose="sit", face=-1), "ren": C(1500, weapon="broom", face=-1)}
    sc = Talk("night_one", HALL, cast, music=("family", 0.38), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "The first night, Jun kept his promise. He sat in the Hall of Lamps and drew talismans until his fingers were black.", shot="wide")
    sc.act("jun", "read")
    sc.L("Jun", "proud", "Behold. A door. The biggest door I have ever drawn. Nothing gets through this door.", shot="mcu")
    sc.L("Lan", "warm", "That's a duck with a roof on it.", shot="mcu")
    sc.L("Jun", "firm", "It's a door that is also a duck. Doors can be ducks. That's the whole point of ducks.", shot="mcu", react=True)
    sc.L("Lan", "warm", "Fine. Hang it somewhere useful.", shot="two")
    sc.L("Narrator", "cold", "He hung it on the top step of the north stairs. I let him. I thought it was the most harmless thing anyone would do all week.", shot="ren")
    sc.sys("TALISMAN", ["NINE HEAVENS DOOR (duck)", "Grade: none.", "Effect: …loading?"], d=4.4, glitch=True)
    sc.L("System", "cheerful", "Talisman detected! Grade, none. Effect, loading?", shot="wide")
    sc.L("Ren", "quiet", "Loading?", shot="cu")
    sc.L("System", "cheerful", "We're as surprised as you are!", shot="wide")
    sc.end(0.4)

    # ═══ Midnight at the well — Tao ═══
    cast = {"tao": C(1240, face=-1, pose="kneel"), "ren": C(640, weapon="broom")}
    sc = Talk("tao_well", YARD("night", well=0.3), cast, music=("tension", 0.44), amb="night_calm", lead=1.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Moonwell's own hand. Moonwell's own seal. There was one person in this sect who had sold us to the sea before.", shot="wide")
    sc.sfx("drip", 0.7)
    sc.beat(1.2, "mcu", who="tao")
    sc.L("Narrator", "cold", "His gloves were wet.", shot="insert:gao_sleeve")
    sc.act("ren", "walk", x=980)
    sc.L("Ren", "cold", "Again, Tao?", shot="cu")
    sc.act("tao", "turn")
    sc.L("Tao", "soft", "Ren. You walk like your master when you're angry. Heel first.", shot="mcu")
    sc.L("Ren", "hard", "Someone in Moonwell pledged Jun's life to the sea. In our hand, with our seal. You were the last one who knew how.", shot="cu", react=True)
    sc.L("Tao", "soft", "I know. I'd suspect me too.", shot="mcu")
    sc.act("tao", "palm")
    sc.L("Tao", "soft", "Look at the rope. One knot for every night since the Drowning Night.", shot="insert:well_rope")
    sc.L("Tao", "quiet", "The well is rising, Ren. One finger a night. Thirty nights. I measured it every night, because the last time I kept a secret near this well, I opened the Hall to the cult.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Why didn't you tell anyone?", shot="cu")
    sc.L("Tao", "soft", "Who believes the traitor, when he says the water is coming?", shot="cu")
    sc.sfx("bubble", 0.9)
    sc.sfx("water_rise", 0.7)
    sc.beat(1.2, "wide")
    sc.L("Tao", "cold", "Ren. Step back from the well.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 3 (medium): Wu Shen the Ferryman rises from the well ──
    fx = Fight("fight_wushen", YARD("night", well=0.5),
               {"ren": C(640, weapon="broom", face=1), "wushen": C(1300, weapon="oar", face=-1), "tao": C(300, fighter=False, pose="kneel", s=0.9)},
               music=("battle_dark", 0.6), amb="night_calm", lead=0.2)
    t = fx.cur
    fx.fx("splash", t, 960, y=-120, c="#9ab0e8")
    fx.sfx("water_splash_big", 0.9, at=t)
    fx.fx("land", t + 0.4, fx.pos["wushen"], y=0, c=QI["wushen"])
    fx.cur = t + 1.0
    fx.say("WuShen", "gravel", "Good evening, Keeper. I came up the short way.", hold=True)
    fx.say("Ren", "cold", "Wu Shen. You promised me you'd stay on the river.", hold=True)
    fx.say("WuShen", "gravel", "The river runs into the sea, boy. And the sea has my daughter's thread. If Ah-Mei is not standing in the tide on the third night, it pulls her in.", hold=True)
    fx.say("WuShen", "gravel", "I'm sorry. I've come for her.", hold=True)
    fx.attack("wushen", "ren", "swing", "block", d=0.5, push=170, power=1.8, name="Ferryman's Oar: Low Tide")
    fx.attack("wushen", "ren", "sweep", "dodge", d=0.45, push=130)
    fx.trade("wushen", "ren", n=6, d=0.3)
    fx.phase("wushen", "ren", 16, seed=821)
    fx.say("Narrator", "cold", "In my first life, Wu Shen drowned the Hall of Lamps. Then he found his daughter's lamp in it, and walked into the sea. He was the only enemy I ever mourned.", hold=False)
    fx.phase("ren", "wushen", 14, seed=822)
    fx.say("Ren", "hard", "She's asleep in the kitchen. She's warm. She calls me Broom Brother. Don't do this.", hold=True)
    fx.say("WuShen", "gravel", "Every father on that sea has said those words to me, Keeper. I ferried them anyway.", hold=True)
    fx.phase("wushen", "ren", 14, seed=823)
    fx.attack("wushen", "ren", "swing", "fall", d=0.5, push=120, power=2.0)
    fx.guard(0.6)
    fx.say("Tao", "shout", "Jade Rain Palm!", hold=False)
    t = fx.cur
    fx.fx("blast", t + 0.3, fx.pos["wushen"], c=QI["tao"], p=1.3)
    fx.sfx("impact_med", 0.7, at=t + 0.3)
    fx.mv("wushen", "stagger", 0.6, at=t + 0.3, x1=fx.pos["wushen"] + 80)
    fx.cur = t + 1.0
    fx.rise("ren", d=0.8)
    fx.phase("ren", "wushen", 20, seed=824)
    fx.say("WuShen", "gravel", "You fight like someone who's already lost this fight once.", hold=True)
    fx.say("Ren", "cold", "Twice. I'm getting better at it.", hold=True)
    fx.phase("wushen", "ren", 8, seed=825)
    fx.say("WuShen", "gravel", "You've grown, boy. Then let us finish it like ferrymen. Last Crossing.", hold=True)
    t = fx.cur
    fx.mv("wushen", "cast", 2.0, name="Ferryman's Oar: Last Crossing")
    fx.fx("aura", t, fx.pos["wushen"], who="wushen", c="#cfe0ff", d=F(3.0), p=2.2)
    fx.fx("dragon", t + 0.6, fx.pos["wushen"], c="#9ab0e8", d=F(3.6), tx=fx.pos["ren"])
    fx.camhint("wide", 2.0, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.mv("ren", "guard", 2.0, at=t)
    fx.cur = t + 2.0
    fx.attack("wushen", "ren", "swing", "heavy", d=0.5, push=140, power=2.6, close=False)
    fx.sys("OPENING DETECTED", ["LAST CROSSING · user is blind", "for three breaths.", "Strike now? (Recommended!)"], d=4.8)
    fx.say("System", "cheerful", "Opening detected! The user is blind for three breaths. Strike now? Recommended!", hold=True, circle=0)
    fx.say("Narrator", "heavy", "One breath. Two. I could hear him counting them too.", hold=True, circle=0)
    fx.say("Ren", "cold", "No.", hold=True, circle=0)
    fx.sfx("heartbeat", 0.7)
    fx.guard(1.2)
    fx.say("WuShen", "gravel", "Three. You could have killed me.", hold=True)
    fx.say("Ren", "quiet", "Ah-Mei needs a father who can see.", hold=True)
    fx.mv("wushen", "kneel", 1.4)
    fx.cur += 1.4
    fx.end(0.2)

    # ═══ MIDPOINT — what the well is ═══
    cast = {"wushen": C(1260, pose="kneel", face=-1), "ren": C(840, weapon="broom"), "tao": C(480)}
    sc = Talk("wushen_truth", YARD("night", well=0.55), cast, music=("mystery", 0.46), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("WuShen", "gravel", "You stole the Lampfire Scripture out of this well, Keeper. Two years before you were meant to.", shot="mcu")
    sc.L("Ren", "cold", "The founder hid it at the bottom. I needed it.", shot="cu")
    sc.L("WuShen", "gravel", "The founder didn't hide it. He used it. Moonwell is not the name of a sect, boy. It's a warning.", shot="mcu", react=True)
    sc.L("WuShen", "gravel", "Under this mountain, the sea keeps a second moon. The drowned one. Your well is its mouth. And that book was the stopper.", shot="insert:drowned_moon")
    sc.L("Tao", "quiet", "One finger a night.", shot="mcu")
    sc.L("WuShen", "gravel", "When the water reaches the rim, the Drowned Moon rises. The drowned climb out of the sea caves, up the only path there is.", shot="mcu", react=True)
    sc.L("Ren", "hard", "The north stairs.", shot="cu")
    sc.beat(1.6, "cu", who="ren")
    sc.L("Narrator", "heavy", "In my first life, I took the Scripture two years later. And two years later, Lu Jun held the north stairs alone. I had thought I'd saved Moonwell two years early.", shot="ren")
    sc.L("Narrator", "heavy", "I had only opened the door two years early.", shot="ren")
    sc.sys("HIDDEN QUEST", ["Where is the water coming from?", "Answer: you.", "Quest complete!"], d=5.0, glitch=True)
    sc.L("System", "cheerful", "Hidden quest complete! Where is the water coming from? You!", shot="wide")
    sc.L("WuShen", "gravel", "And one more thing, Keeper, since you let me see. Someone in your sect feeds it. A drop of black water down this well, every night. The Tide Lord calls him his little fish.", shot="mcu", react=True)
    sc.act("ren", "turn", face=-1)
    sc.beat(1.2, "mcu", who="tao")
    sc.L("Tao", "soft", "It isn't me, Ren.", shot="cu")
    sc.L("WuShen", "gravel", "No. That one's gloves are wet from rope. The fish's hands are wet from the inside.", shot="mcu")
    sc.end(0.4)

    # ═══ Ah-Mei and her father ═══
    cast = {"ahmei": C(820, s=0.75), "wushen": C(1180, face=-1, pose="kneel"), "ren": C(1640, face=-1, weapon="broom", s=0.9)}
    sc = Talk("ahmei_father", YARD("night", well=0.55), cast, music=("lament", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("AhMei", "tiny", "Papa. You're all wet.", shot="mcu")
    sc.L("WuShen", "gravel", "I came the short way, little one.", shot="mcu")
    sc.act("ahmei", "boat")
    sc.L("AhMei", "tiny", "I made you a boat. Broom Brother says it floats if you believe in it hard enough.", shot="insert:paper_boat")
    sc.L("WuShen", "gravel", "Broom Brother is right about a great many things. Don't tell him.", shot="mcu")
    sc.act("ahmei", "hug")
    sc.beat(2.4, "two", who="ahmei", other="wushen")
    sc.L("Narrator", "heavy", "In my first life, he found her lamp among the drowned. In this one, she found him at a well, and handed him a boat.", shot="ren")
    sc.L("WuShen", "gravel", "Keeper. On the third night, I'll be in this courtyard. Not for the Tide Lord. For her.", shot="cu", to="ren")
    sc.end(0.4)

    # ═══ Lan — and the sword ═══
    cast = {"lan": C(780), "ren": C(1120, weapon="broom", face=-1)}
    sc = Talk("lan_ren", HALL, cast, music=("family", 0.42), amb="interior_dusk", lead=1.2, narr=("ren", "wide"))
    sc.L("Ren", "quiet", "I've been wrong about Tao twice, Master. I trusted him, and he opened this Hall. I suspected him, and he was measuring the well.", shot="cu", react=True)
    sc.L("Lan", "firm", "Then stop guessing, and start watching hands. Traitors lie with their mouths. Their hands are honest idiots.", shot="mcu")
    sc.L("Lan", "warm", "And Ren. While you're watching hands. Mine are empty.", shot="mcu")
    sc.L("Ren", "cold", "Your sword.", shot="cu")
    sc.L("Lan", "firm", "The Red Kite. Twenty years on that rack. This morning, gone. And somebody left a puddle where it lay.", shot="insert:empty_rack")
    sc.L("Narrator", "cold", "Bring the boy his master's sword, little fish. The Tide Lord had said it to the sea, three nights ago. The sea had listened.", shot="ren")
    sc.L("Lan", "warm", "Don't make the coffin face. I've got two hands and a temper. That was always most of the sword anyway.", shot="two")
    sc.end(0.4)

    # ── FIGHT 4 (skirmish): the thief at the sword rack ──
    fx = Fight("fight_thief", YARD("night", well=0.65, rain=True),
               {"ren": C(700, weapon="broom", face=1), "thief": C(1260, look="cultist", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="night_rain", lead=0.2)
    fx.say("Narrator", "cold", "The second night, I didn't sleep. I swept. At the third bell, a hooded man came out of the armoury, carrying a scabbard that wasn't his.", hold=True)
    fx.attack("ren", "thief", "swing", "parry", d=0.4)
    fx.attack("thief", "ren", "thrust", "block", d=0.38, push=140, power=1.5)
    fx.trade("thief", "ren", n=6, d=0.26)
    fx.phase("thief", "ren", 9, seed=831, waves=False)
    fx.say("Ren", "cold", "Low stance. Back foot turned out. Spear held at the third ring.", hold=True)
    fx.attack("thief", "ren", "thrust", "dodge", d=0.36, push=120)
    fx.say("Ren", "hard", "That's Azure Tide footwork.", hold=True)
    fx.phase("ren", "thief", 6, seed=832, waves=False)
    fx.attack("ren", "thief", "sweep", "hit", d=0.45, push=80, power=1.6)
    t = fx.cur
    fx.mv("thief", "jump", 0.8, x1=960, h=300)
    fx.fx("splash", t + 0.8, 960, y=-120, c="#3fb8a8")
    fx.sfx("water_splash_big", 0.9, at=t + 0.8)
    fx.mv("thief", "fall", 0.05, at=t + 0.85, x1=3400)
    fx.cur = t + 1.6
    fx.say("Narrator", "cold", "He went down the well like a man going home.", hold=True)
    fx.end(0.2)

    # ═══ Yin Yu — a letter, and a hint ═══
    cast = {"ren": C(860, weapon="broom"), "yinyu": C(1360, look="yinyu", face=-1, pose="wall")}
    sc = Talk("yinyu", YARD("night", well=0.7, rain=True), cast, music=("mystery", 0.4), amb="night_rain", lead=0.8, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Night Courier. One letter, for the Keeper. Prepaid, for once. It's from the Crane boy.", shot="mcu")
    sc.act("ren", "read")
    sc.L("Feng", "posh", "Bai Ren. My father signed the seal. Tomorrow night he brings the Alliance up your road. I'm coming too. On which side, I haven't told him. Don't thank me. Feng Tai.", shot="insert:feng_letter")
    sc.L("Ren", "cold", "And from you?", shot="cu")
    sc.L("YinYu", "quiet", "From me, a free gift, which should worry you. Watch who doesn't drink.", shot="mcu")
    sc.L("Ren", "cold", "That's all?", shot="cu")
    sc.L("YinYu", "amused", "Water disagrees with some people, Keeper. You've met one already.", shot="mcu")
    sc.end(0.4)

    # ═══ Tea — the little fish ═══
    cast = {"ahmei": C(700, pose="tea", s=0.75), "qiao": C(1040, look="qiao", pose="sit", face=-1), "ren": C(1600, face=-1, s=0.9)}
    sc = Talk("tea", HALL, cast, music=("tension", 0.36), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.act("ahmei", "tea")
    sc.sfx("teapot", 0.5)
    sc.L("AhMei", "tiny", "Tea, Mister Spear. You didn't drink yesterday's.", shot="mcu")
    sc.L("QiaoBai", "quiet", "I'm not thirsty. I haven't been thirsty in days.", shot="mcu")
    sc.L("AhMei", "tiny", "Your sleeves are wet.", shot="cu")
    sc.L("QiaoBai", "quiet", "It's raining, little fish. Go to sleep.", shot="mcu")
    sc.beat(1.4, "cu", who="ren")
    sc.L("Narrator", "cold", "Little fish. He said it the way you say a word you've heard a thousand times, from someone else's mouth.", shot="ren")
    sc.act("ren", "walk", x=1340)
    sc.L("Ren", "cold", "Qiao Bai. Have some tea.", shot="two", to="qiao")
    sc.L("QiaoBai", "cold", "I said I'm not thirsty, frog.", shot="mcu")
    sc.L("Ren", "cold", "Your lamp hasn't gone down a single day since the finals.", shot="cu")
    sc.beat(1.6, "mcu", who="qiao")
    sc.L("QiaoBai", "quiet", "Every night I wake up at the well. With my hands wet. I thought it was a dream. I thought, if I don't drink anything, it can't get in.", shot="mcu", react=True)
    sc.L("QiaoBai", "broken", "It's already in, isn't it.", shot="cu")
    sc.L("Ren", "quiet", "Where's the sword, Qiao Bai?", shot="cu")
    sc.L("QiaoBai", "broken", "I don't know. I don't know where I put it. I don't know what I've been putting down that well.", shot="mcu")
    sc.end(0.4)

    # ═══ The smart villain — Gao's voice in the well ═══
    cast = {"ren": C(700, weapon="broom")}
    sc = Talk("gao_well", YARD("night", well=0.85, drowned=0.5), cast, music=("villain", 0.46), amb="night_calm", lead=1.4, narr=("insert:drowned_moon", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Good evening, Keeper. Don't be cross with the boy. He only drank what I poured.", shot="insert:drowned_moon")
    sc.L("Ren", "cold", "Gao.", shot="cu")
    sc.L("GaoTide", "velvet", "Let me save us both some time. You have a choice, and you'll hate all of it. That's how you know it's honest.", shot="wide")
    sc.L("GaoTide", "velvet", "Put the Scripture back in the well, and the door shuts. But the book is what holds your cracked little dantian together. No more Kindle. No more borrowed fire. Just a servant with a broom.", shot="wide")
    sc.L("GaoTide", "velvet", "Or keep it, and tomorrow night the moon comes up through your courtyard, and the boy with the ducks climbs the stairs. As he always does.", shot="wide")
    sc.L("Ren", "cold", "And the third choice.", shot="cu")
    sc.L("GaoTide", "velvet", "Give me Moonwell. Walk away with the Lu boy. He lives his whole seven hundred days. I only want the well. Forty lamps is a very small price for one friend. You've paid worse.", shot="wide")
    sc.L("Narrator", "cold", "He wasn't lying. He never was. That was what made him a monster. He always told you the price.", shot="ren")
    sc.L("Ren", "cold", "You never want just one thing, Gao.", shot="cu")
    sc.L("GaoTide", "velvet", "No. I want everything. One at a time. Good night, Keeper. Count the steps.", shot="wide")
    sc.end(0.4)

    # ═══ The third night — the plan, and Jun ═══
    cast = {"lan": C(520), "tao": C(760), "jun": C(1000), "ren": C(1300, weapon="broom", face=-1), "wushen": C(1620, face=-1)}
    sc = Talk("plan", YARD("dusk", well=0.9), cast, music=("tension", 0.44), amb="mountain_wind", lead=0.8, narr=("ren", "wide"))
    sc.L("Lan", "firm", "So. A moon in the well, the Alliance at the gate, a sword in the sea, and a guest who sleepwalks. Anything else, brat?", shot="mcu")
    sc.L("Ren", "cold", "I put the Scripture back.", shot="cu")
    sc.L("Lan", "quiet", "It's what holds you together.", shot="cu")
    sc.L("Ren", "cold", "I read it a thousand times in my first life, Master. The well needs the book. I only need the words.", shot="cu", react=True)
    sc.L("WuShen", "gravel", "I'll stand in the courtyard with my oar. Ah-Mei stays inside the Hall, with the lamps. If the thread pulls, it'll have to pull through me.", shot="mcu")
    sc.L("Tao", "soft", "I'll take the gate. The Alliance will want to talk first. Inspectors always want to talk.", shot="mcu")
    sc.L("Ren", "hard", "And Jun stays in the Hall. Whatever he hears.", shot="cu", to="jun")
    sc.L("Jun", "quiet", "Ren. If I'm in the Hall, who's on the stairs?", shot="mcu")
    sc.L("Ren", "hard", "Nobody. That's the point.", shot="cu")
    sc.L("Jun", "quiet", "Last time, nobody was on the stairs either. Except me.", shot="mcu")
    sc.beat(1.6, "two", who="ren", other="jun")
    sc.L("Jun", "warm", "Inside. Promise. I'll draw the big door.", shot="mcu")
    sc.end(0.5)

    # ═══ The third night — the gate ═══
    cast = {"tao": C(620), "gu": C(1080, look="gu", weapon="sword", face=-1), "patriarch": C(1360, look="crane", face=-1), "feng": C(1640, look="feng", face=-1),
            "guard": C(1900, look="guard", face=-1)}
    sc = Talk("gate", YARD("night", well=0.95), cast, music=("villain_light", 0.44), amb="night_calm", lead=1.2, narr=("wide",))
    sc.L("Patriarch", "cold", "First disciple. By writ of the Alliance, Moonwell Sect is dissolved. Open the gate and no one need be hurt.", shot="mcu")
    sc.L("Tao", "soft", "Patriarch. With respect, there is a moon coming up through our courtyard. Could you possibly come back tomorrow?", shot="mcu")
    sc.L("GuSheng", "smug", "He's stalling. They've always got a story. Give the order, Patriarch.", shot="mcu")
    sc.L("Patriarch", "cold", "Iron Crane. Forward.", shot="wide")
    sc.act("feng", "walk", x=820)
    sc.sfx("footsteps", 0.6)
    sc.L("Feng", "posh", "I told the Keeper I hadn't decided which side I was on, Father. I've decided.", shot="mcu", react=True)
    sc.L("Patriarch", "cold", "Feng Tai. Come back here.", shot="cu")
    sc.L("Feng", "cold", "You signed a seal on a Hall of Lamps the night the sea comes for it. Either you didn't know, or you did. I don't like either answer.", shot="mcu", react=True)
    sc.L("GuSheng", "furious", "The heir of the Iron Crane, standing with beggars!", shot="mcu")
    sc.L("Feng", "posh", "Inspector. You're still damp. Go and stand somewhere dry.", shot="cu")
    sc.L("Tao", "soft", "Thank you, Young Master.", shot="two", to="feng")
    sc.L("Feng", "posh", "Don't. I owe the Keeper two lives. I'm only paying interest.", shot="cu")
    sc.end(0.4)

    # ═══ The well overflows — Qiao, and the sword ═══
    cast = {"qiao": C(1200, look="qiao_dark", weapon="sword", face=-1), "ren": C(700, weapon="broom")}
    sc = Talk("rise", YARD("night", well=1.0, drowned=1.0), cast, music=("villain", 0.5), amb="hall_flood", lead=1.0, narr=("insert:drowned_moon", "wide"))
    sc.sfx("water_rise", 0.9, at=sc.t0 + 0.2)
    sc.sys("WARNING", ["THE DROWNED MOON", "is rising.", "Please hold on to something!"], d=4.6, glitch=True)
    sc.L("System", "cheerful", "Warning! The Drowned Moon is rising. Please hold on to something!", shot="insert:drowned_moon")
    sc.L("Narrator", "cold", "At midnight, the well overflowed. Black water, silver foam. And out of it walked our guest, carrying my master's sword.", shot="wide")
    sc.L("QiaoBai", "broken", "Frog. I can't stop my hands.", shot="mcu")
    sc.L("GaoTide", "velvet", "He's doing beautifully, Keeper. The Red Kite sword. Twenty years of Hu Lan's flame soaked into the steel. A fine key for a fine corridor.", shot="mcu", to="ren")
    sc.lamp("qiao", "QIAO BAI", "ASCENSION: TONIGHT", d=4.4, red=True)
    sc.L("Ren", "hard", "Qiao Bai. Hold on.", shot="cu")
    sc.L("QiaoBai", "broken", "I don't owe you, frog. So you'd better not owe me either. Stop me.", shot="mcu")
    sc.end(0.0)

    # ── FIGHT 5 (finale): the Drowned Moon ──
    fx = Fight("fight_moon", YARD("night", well=1.0, drowned=1.0, rain=True),
               {"ren": C(640, weapon="broom", face=1), "qiao": C(1280, look="qiao_dark", weapon="sword", face=-1),
                "lan": C(-600, weapon="none", face=1)},
               music=("battle_final", 0.62), amb="hall_flood", lead=0.2)
    fx.attack("qiao", "ren", "thrust", "block", d=0.4, push=150, power=1.8, color="#3fb8a8", name="Drowned Tide")
    fx.attack("qiao", "ren", "swing", "block", d=0.36, push=130, power=1.6, color="#3fb8a8")
    fx.trade("qiao", "ren", n=8, d=0.26)
    fx.phase("qiao", "ren", 20, seed=841)
    fx.say("Narrator", "cold", "It was Qiao Bai's footwork and my master's sword, and neither of them belonged to the thing moving them.", hold=False)
    fx.phase("ren", "qiao", 16, seed=842)
    fx.say("GaoTide", "velvet", "Strike him, Keeper. He's only a guest.", hold=True)
    fx.say("Ren", "cold", "Nobody in Moonwell is only a guest.", hold=True)
    fx.phase("qiao", "ren", 14, seed=843)
    fx.wave("qiao", "ren", "block", name="Second Wave", charge=0.5, travel=0.35, power=2.0, color="#3fb8a8", kind="whipwave")
    fx.attack("qiao", "ren", "swing", "fall", d=0.5, push=120, power=2.2, color="#3fb8a8")
    fx.sys("STATUS", ["FLAME: 54%", "Opponent's sword:", "very sharp. Sorry!"], d=3.8, glitch=True)
    fx.guard(0.8)
    fx.cur = fx.say("WuShen", "shout", "Keeper! The drowned are on the stairs! Dozens!", hold=False) + 0.2
    te = fx.say("Tao", "shout", "And the Alliance is at the gate! Gu Sheng's brought the whole Hall!", hold=False)
    fx.rise("ren", d=0.8)
    # Lan enters bare-handed
    t = fx.cur
    side = -1 if fx.pos["qiao"] > fx.pos["ren"] else 1
    fx.jump("lan", fx.pos["ren"] + side * 220, h=420, d=0.8)
    fx.fx("land", fx.cur, fx.pos["lan"], y=0, c=QI["lan"])
    fx.cur = max(fx.cur, te + 0.3)
    fx.say("Lan", "firm", "Boy. That's my sword. You're holding it wrong.", hold=True)
    fx.attack("lan", "qiao", "palm", "hit", d=0.38, push=90, power=1.8, color=QI["lan"], name="Red Kite: Empty Hand")
    fx.trade("lan", "qiao", n=6, d=0.25)
    fx.phase("lan", "qiao", 10, seed=844, waves=False)
    fx.say("Narrator", "cold", "I had never seen my master fight without a sword. It turned out the sword had been holding her back.", hold=False)
    fx.phase("ren", "qiao", 12, seed=845)
    fx.say("Lan", "firm", "Brat! The book! Now, while I've got his elbows!", hold=False)
    fx.lock("lan", "qiao", d=1.8)
    t = fx.cur
    fx.mv("ren", "cast", 2.0, name="Return the Scripture")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c="#ffe2a0", d=F(2.4), p=1.8)
    fx.sfx("riser", 0.7, at=t)
    fx.cur = t + 2.0
    fx.sys("CONFIRM", ["Return the Lampfire Scripture?", "KINDLE will be disabled.", "Wick: cracked. Proceed?"], d=5.0)
    fx.say("System", "cheerful", "Return the Lampfire Scripture? Kindle will be disabled forever. Proceed?", hold=True, circle=0)
    fx.say("Ren", "cold", "Proceed.", hold=True, circle=0)
    fx.camhint("wide", 3.2)
    fx.fx("splash", fx.cur + 0.4, 960, y=-120, c=P_AMBER)
    fx.sfx("water_splash_big", 0.9, at=fx.cur + 0.4)
    fx.cur += 1.2
    fx.say("Narrator", "heavy", "The book went down into the black water like a lamp going into a cellar. For a moment, the whole well was gold.", hold=True, circle=0)
    fx.say("GaoTide", "roar", "Clever boy. But the moon is already up!", hold=False)
    t = fx.cur
    fx.mv("qiao", "cast", 2.4, name="Drowned Moon Dragon")
    fx.fx("aura", t, fx.pos["qiao"], who="qiao", c="#3fb8a8", d=F(6.0), p=2.6)
    fx.fx("dragon", t + 0.5, fx.pos["qiao"], c="#3fb8a8", d=F(5.2), tx=fx.pos["ren"])
    fx.camhint("wide", 2.4, at=t)
    fx.sfx("low_drone", 0.8, at=t)
    fx.mv("ren", "guard", 2.4, at=t)
    fx.cur = t + 2.4
    fx.attack("qiao", "lan", "swing", "fall", d=0.5, push=160, power=2.6, color="#3fb8a8")
    fx.attack("qiao", "ren", "thrust", "fall", d=0.5, push=140, power=2.6, color="#3fb8a8")
    fx.sys("STATUS", ["FLAME: 19%", "Kindle: unavailable.", "Have you tried not dying?"], d=4.0, glitch=True)
    fx.guard(1.0)
    fx.cur = fx.say("Narrator", "heavy", "No borrowed fire. Nineteen percent of my own. And a broom.", hold=False) + 0.2
    fx.rise("ren", d=0.9)
    fx.say("Ren", "cold", "That's enough.", hold=True)
    fx.phase("ren", "qiao", 18, seed=846)
    fx.cur = fx.say("Jun", "shout", "Nine Heavens Thunder Talisman! Forty of them!", hold=False) + 0.3
    ne = fx.say("Narrator", "cold", "His voice came from above. From the north stairs. Where he had promised not to be.", hold=False)
    fx.phase("qiao", "ren", 6, seed=847)
    fx.cur = max(fx.cur, ne + 0.3)
    fx.say("Ren", "hard", "Jun! Get inside!", hold=True)
    fx.end(0.0)

    # ── FINALE, the stairs: Jun and Tao against the drowned ──
    fx = Fight("fight_stairs", STAIRS("night", rain=True),
               {"jun": C(620, weapon="none", face=1), "tao": C(900, weapon="none", face=1), "cultist": C(1300, look="cultist", face=-1),
                "cultist2": C(1620, look="cultist", face=-1)},
               music=("battle", 0.62), amb="night_rain", lead=0.2)
    fx.say("Jun", "shout", "Can't! I'm holding the stairs! Somebody has to, and you're busy!", hold=True)
    fx.attack("cultist", "tao", "palm", "block", d=0.4, push=120)
    fx.attack("tao", "cultist", "palm", "hit", d=0.38, push=100, power=1.6, color=QI["tao"], name="Jade Rain Palm")
    fx.trade("tao", "cultist", n=6, d=0.27)
    fx.phase("tao", "cultist", 10, seed=851, waves=False)
    fx.say("Tao", "soft", "Lu Jun. You promised your brother you'd stay inside.", hold=True)
    fx.say("Jun", "fast", "I'm inside the stairs! It's a technicality! He'll respect it!", hold=True)
    fx.attack("cultist2", "jun", "swing", "dodge", d=0.4, push=130, close=False)
    fx.phase("cultist2", "jun", 8, seed=852, waves=False, aerial=False)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["cultist2"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.sfx("thunder", 0.8, at=t + 1.15)
    fx.fx("blast", t + 1.1, fx.pos["cultist2"], c="#fff27a", p=1.8)
    fx.mv("cultist2", "fall", 1.0, at=t + 1.1, x1=fx.pos["cultist2"] + 260)
    fx.cur = t + 1.8
    fx.say("Narrator", "cold", "He had forty ducks. There were more of the drowned than that. There always were.", hold=False)
    fx.rise("cultist2", d=0.8)
    fx.phase("cultist", "tao", 8, seed=853, waves=False)
    fx.attack("cultist", "tao", "palm", "fall", d=0.45, push=120, power=2.0)
    fx.attack("cultist2", "jun", "thrust", "fall", d=0.45, push=120, power=2.2)
    fx.guard(0.8)
    fx.say("Jun", "quiet", "Okay. Okay. Last one. The big door.", hold=True)
    t = fx.cur
    fx.mv("jun", "throw", 0.6)
    fx.fx("aura", t + 0.3, fx.pos["jun"], who="jun", c=QI["jun"], d=F(2.0), p=2.0)
    fx.fx("blast", t + 0.8, fx.pos["jun"] + 300, c="#b8ffb0", p=2.4)
    fx.sfx("quack", 0.9, at=t + 0.5)
    fx.sfx("nova", 0.8, at=t + 0.8)
    fx.mv("cultist", "fall", 1.0, at=t + 0.9, x1=2900)
    fx.mv("cultist2", "fall", 1.0, at=t + 0.9, x1=3100)
    fx.camhint("wide", 2.0, at=t)
    fx.cur = t + 2.2
    fx.mv("jun", "fall", 1.2)
    fx.sys("TALISMAN", ["NINE HEAVENS DOOR", "Effect: loaded!", "Cost: everything he had."], d=4.6, glitch=True)
    fx.cur = fx.say("System", "cheerful", "Talisman effect, loaded! Cost: everything he had!", hold=False) + 0.6
    fx.end(0.1)

    # ── FINALE, the well: the wick ──
    fx = Fight("fight_moon2", YARD("night", well=1.0, drowned=1.0, rain=True),
               {"ren": C(640, weapon="broom", face=1), "qiao": C(1280, look="qiao_dark", weapon="sword", face=-1)},
               music=("battle_final", 0.62), amb="hall_flood", lead=0.1)
    fx.phase("ren", "qiao", 14, seed=848)
    fx.say("Narrator", "heavy", "Somewhere above me, a door made of ducks held. I didn't know it yet. I only knew the stairs had gone quiet.", hold=False)
    fx.phase("qiao", "ren", 12, seed=849)
    fx.say("QiaoBai", "broken", "Why are you holding back, frog? You beat me with a mop in front of nine thousand people!", hold=True)
    fx.say("Ren", "cold", "Because you're still in there. I can hear you complaining.", hold=True)
    fx.phase("ren", "qiao", 12, seed=850)
    fx.attack("qiao", "ren", "swing", "heavy", d=0.45, push=110, power=2.2, color="#3fb8a8")
    fx.guard(0.6)
    fx.say("QiaoBai", "broken", "Frog. The wick. It's in me. It's always been in me. Do it!", hold=True)
    fx.sys("WICK LOCATED", ["Inside QIAO BAI.", "One drop of the Drowned Moon.", "Snuffing it will hurt. A lot!"], d=4.8)
    fx.say("System", "cheerful", "Wick located! One drop of the Drowned Moon, inside Qiao Bai. Snuffing it will hurt. A lot!", hold=True, circle=0)
    fx.lock("ren", "qiao", d=1.6)
    fx.cur = fx.say("GaoTide", "roar", "You will kill the boy!", hold=False) + 0.2
    fx.say("Ren", "cold", "He told me to stop him. I don't owe him. He doesn't owe me.", hold=False)
    fx.snuff("ren", "qiao", d=2.6, name="Snuff")
    fx.fx("rain", fx.cur - 0.6, 960, d=F(4.0), c="#3fb8a8")
    fx.flurry("ren", "qiao", n=5, res=("hit", "hit", "block", "hit", "hit"), d=0.22, kinds=("swing", "swing2", "sweep"))
    fx.attack("ren", "qiao", "palm", "heavy", d=0.45, push=80, power=2.4, color="#ffd08a", name="Broom Form: Wringing")
    fx.fx("splash", fx.cur, fx.pos["qiao"], y=-300, c="#3fb8a8")
    fx.sfx("bubble", 1.0)
    fx.attack("ren", "qiao", "sweep", "fall", d=0.5, push=180, power=2.0)
    fx.fx("threadcut", fx.cur, 1840, d=F(3.0))
    fx.sfx("nova", 0.9, at=fx.cur + 0.05)
    fx.sfx("low_boom", 0.9, at=fx.cur + 0.1)
    fx.camhint("wide", 2.0)
    fx.cur += 1.4
    fx.sys("THE DROWNED MOON", ["Has set.", "The well: sealed.", "We apologize for the moon!"], d=4.6, glitch=True)
    fx.say("System", "cheerful", "The Drowned Moon has set! The well is sealed. We apologize for the moon!", hold=True, circle=0)
    fx.say("GaoTide", "whisper", "And the sword, Keeper? Look down. It sank with your little book. It's mine now. Thirty-eight days.", hold=True, circle=0)
    fx.cur += 0.6
    fx.end(0.3)

    # ═══ The stairs — the living who died ═══
    cast = {"jun": C(980, pose="sleep"), "ren": C(1400, weapon="broom", face=-1), "cultist": C(560, look="cultist", pose="kneel")}
    sc = Talk("stairs_after", STAIRS("night", rain=True), cast, music=("lament", 0.5), amb="night_rain", lead=1.4, narr=("wide", "ren"))
    sc.act("cultist", "dissolve")
    sc.sfx("bubble", 0.6)
    sc.L("Narrator", "heavy", "There were forty talismans on the steps, all ducks. The drowned had stopped on the top step, in front of a paper door with a duck drawn on it.", shot="wide")
    sc.act("ren", "kneel")
    sc.L("Ren", "quiet", "Jun.", shot="cu")
    sc.lamp("jun", "LU JUN", "OIL: —", d=4.6)
    sc.beat(3.0, "insert", what="lamp_relight")
    sc.beat(1.8, "cu", who="ren")
    sc.L("Ren", "broken", "You said you'd stay inside.", shot="cu")
    sc.beat(2.4, "wide")
    sc.sfx("lamp_chime", 0.6)
    sc.L("System", "glitch_soft", "Oil is conserved, Keeper.", shot="insert:lamp_relight")
    sc.lamp("jun", "LU JUN", "OIL: 731 DAYS", d=4.6)
    sc.act("jun", "idle")
    sc.L("Jun", "quiet", "Did they remember my name?", shot="mcu")
    sc.L("Ren", "broken", "Everybody's going to remember your name.", shot="cu")
    sc.end(0.3)

    # ═══ CLIFFHANGER — whose oil ═══
    cast = {"ren": C(780, weapon="broom"), "lan": C(1120, face=-1), "suqing": C(1500, face=-1, weapon="sword", s=0.9)}
    sc = Talk("cliff", YARD("dawn", well=0.2), cast, music=("cliff", 0.48), amb="dawn_calm", lead=1.2, narr=("ren", "wide"))
    sc.L("Narrator", "cold", "His lamp had gone out. I'd watched it. And then it had lit again, and the name on it was written in a hand I'd known since I was six.", shot="ren")
    sc.L("SuQing", "cold", "The Ledger didn't write that, Keeper. I checked.", shot="mcu")
    sc.L("Ren", "hard", "Then who pays for it? Oil is conserved. Somebody's lamp paid for his.", shot="cu")
    sc.act("lan", "smile")
    sc.L("Lan", "warm", "Don't look at me like that, brat. I'm standing right here. Loudly.", shot="mcu")
    sc.lamp("lan", "HU LAN", "OIL: 3 DAYS", d=6.0, red=True)
    sc.beat(2.0, "cu", who="ren")
    sc.L("Narrator", "heavy", "Forty-one days. That was the day she died, the first time. I'd built my whole second life around that number.", shot="ren")
    sc.L("Narrator", "heavy", "Three days.", shot="ren")
    sc.sys("NOTICE", ["Chin up, br—", "We apologize for the", "interruption!"], d=4.6, glitch=True)
    sc.L("SystemLan", "glitch_soft", "Chin up...", shot="wide")
    sc.L("System", "cheerful", "We apologize for the interruption!", shot="wide")
    sc.L("Ren", "hard", "Who said that?", shot="cu")
    sc.sfx("gong", 0.6)
    sc.L("Tao", "shout", "Ren! The gate! The Iron Crane is here, with a hundred swords, and a writ to dissolve the sect!", shot="wide")
    sc.L("Lan", "firm", "Three days, then. Let's not waste the first one.", shot="mcu")
    sc.L("Ren", "hard", "Master. Whatever paid for Jun's lamp, I'm going to find it. And I'm going to make it give the days back.", shot="cu")
    sc.L("Lan", "warm", "Good. Find it after the gate. Chin up, brat.", shot="mcu")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1, weapon="sword")},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "Twenty years of her flame, in one blade. She'll come for it, Keeper. They always come for their swords.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "Low tide in three days. I'll have the corridor ready.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "Low Tide"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "One well. One duck man on the stairs. One master with three days.", shot="wide")
    sc.L("Narrator", "warm", "Next time, Low Tide. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


P_AMBER = "#ffd08a"

if __name__ == "__main__":
    episode()
    D.write("ep8")
