#!/usr/bin/env python3
"""Episode 9 — "Low Tide" — the director script.

    python3 tools/ep9.py && python3 tools/make_audio.py tools/cues/ep9.json

Story spine (every fight moves the plot):
  hook      first life: the last lamp in the Hall goes out, and a dead woman says "Chin up, brat."
  fight 1   dawn, the gate: the Alliance storms Moonwell; Ren and Feng Tai hold it (skirmish)
  twist 1   the writ to dissolve Moonwell was REQUESTED — by Moonwell, with the founder's seal, in the Keeper's script
  fight 2   Gu Sheng mocks the boy who nearly died; Lu Jun humiliates him with talismans (skirmish, arrogant young master)
  fight 3   Ren vs Patriarch Feng Wuji of the Iron Crane, for one more dawn (medium, respected enemy)
  midpoint  Lan wrote Jun's new lamp: she paid for him with her own oil. The pledge is in the same script — older ink.
            The hand that taught her: Mo Shou, the Sect Leader who has slept for twenty years.
  fight 4   Mo Shou sleepwalks to the well; an old man fighting with his eyes closed (skirmish, traitor revealed)
  finale    low tide: the Long Road. The drowned on the sand; Gao in the cave with Lan's sword; Ren offers his own days —
            and the System REFUSES. Lan takes her sword back. The tide comes in early; the old Keeper writes on the sea.
  cliff     who refused the trade? OPERATOR: HU LAN (first life). "Chin up, brat. You weren't supposed to know yet."
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep9")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "GuSheng": "gu", "WuShen": "wushen", "MoShou": "moshou"})
QI.update({"gu": "#c89cff", "wushen": "#cfe0ff", "gao": "#5fd6e8", "moshou": "#cfe4ee", "patriarch": "#eef2fa", "guard": "#d8d0e8"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = {"kind": "moonwell", "view": "hall", "tod": "night"}
CHAMBER = {"kind": "moonwell", "view": "chamber", "tod": "night"}
FLATS = lambda **kw: {"kind": "lowtide", "view": "flats", "tod": "night", **kw}  # noqa: E731
CAVE = lambda **kw: {"kind": "lowtide", "view": "cave", "tod": "night", **kw}  # noqa: E731
P_AMBER = "#ffd08a"
P_RED = "#ff6a5a"


def episode():
    # ═══ COLD OPEN — the first life: the last lamp ═══
    sc = Talk("hook_open", {"kind": "moonwell", "view": "hall", "tod": "night", "out": 0.6}, {"ren": C(960, pose="kneel")},
              music=("lament", 0.45), amb="interior_dusk", lead=1.4, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "In my first life, on day forty-one, I was sweeping the Hall of Lamps when my master's lamp went out.", shot="wide")
    sc.beat(2.6, "insert", what="hall_lamp")
    sc.sfx("snuff", 0.6, at=sc.cur - 1.0)
    sc.L("SystemLan", "glitch_soft", "Keep your chin up, brat.", shot="cu")
    sc.L("Narrator", "heavy", "She had been dead for an hour when she said that. Somewhere far away, alone. I never told anyone.", shot="ren")
    sc.sfx("gong", 0.8)
    sc.L("Tao", "shout", "Ren! The gate!", shot="wide")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the Alliance storms the gate at dawn ──
    fx = Fight("hook_fight", YARD("dawn", seal=True),
               {"ren": C(700, weapon="broom", face=1), "guard": C(1240, look="guard", weapon="spear", face=-1),
                "feng": C(420, look="feng", weapon="sword", face=1), "guard2": C(1560, look="guard", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="mountain_wind", lead=0.2)
    fx.attack("guard", "ren", "thrust", "parry", d=0.4, push=140)
    fx.trade("ren", "guard", n=6, d=0.26)
    fx.say("Feng", "posh", "Good morning, Keeper. My father's men. Try not to break the expensive ones.", hold=False)
    fx.phase("ren", "guard", 7, seed=901, aerial=False)
    fx.attack("feng", "guard2", "swing", "block", d=0.38, push=120, close=True)
    fx.phase("feng", "guard2", 6, seed=902, waves=False, aerial=False)
    fx.say("Ren", "cold", "You're fighting your own father's men.", hold=False)
    fx.phase("guard", "ren", 7, seed=903, aerial=False)
    fx.say("Feng", "posh", "I'm fighting his paperwork. They're just holding it.", hold=False)
    fx.phase("feng", "guard2", 6, seed=904, waves=False, aerial=False)
    fx.attack("ren", "guard", "sweep", "fall", d=0.5, push=110, power=1.8, name="Broom Form: Sweeping")
    fx.attack("feng", "guard2", "thrust", "fall", d=0.45, push=120, power=1.8, name="Iron Crane: Folded Wing")
    fx.guard(0.6)
    fx.cur = fx.say("Patriarch", "cold", "Enough.", hold=False) + 0.4
    fx.end(0.1)

    cast = {"ren": C(700, weapon="broom"), "feng": C(420, look="feng", weapon="sword"), "lan": C(240),
            "patriarch": C(1260, look="crane", face=-1), "gu": C(1560, look="gu", weapon="sword", face=-1)}
    sc = Talk("hook_after", YARD("dawn", seal=True), cast, music=("mystery", 0.45), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "By writ of the Alliance, Moonwell Sect is dissolved at the third dawn. Its lamps pass into the keeping of the Alliance.", shot="mcu")
    sc.sys("SCHEDULE", ["Low tide · night 3", "Hu Lan · night 3", "Moonwell dissolved · dawn 3", "Everything is on time!"], d=5.6, glitch=True)
    sc.L("System", "cheerful", "Schedule! Low tide, night three. Hu Lan, night three. Moonwell, dissolved at dawn three. Everything is on time!", shot="wide")
    sc.lamp("lan", "HU LAN", "OIL: 3 DAYS", d=5.0, red=True)
    sc.L("Narrator", "heavy", "Three days for my master. Three days for my sect. Somebody up there had a very tidy calendar.", shot="ren")
    sc.lamp("ren", "BAI REN", "ASCENSION: 35 DAYS", d=4.0, red=True)
    sc.beat(1.4, "cu", who="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 9 · Low Tide"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ Quests ═══
    sc = Talk("quests", YARD("morning", seal=True), {"ren": C(760, weapon="broom")}, music=("system", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.sys("MAIN QUEST", ["Find who paid for Lu Jun's lamp.", "Make them give the days back.", "Reward: your master."], d=5.2)
    sc.L("System", "cheerful", "Main quest! Find who paid for Lu Jun's lamp, and make them give the days back. Reward: your master!", shot="wide")
    sc.L("Ren", "cold", "System. Last night. Somebody said 'chin up'. In her voice.", shot="cu")
    sc.sys("ERROR", ["That is not in our records.", "Your flame is very important to us!"], d=4.2, glitch=True)
    sc.L("System", "cheerful", "That is not in our records, Keeper! Your flame is very important to us!", shot="wide")
    sc.L("Narrator", "cold", "Fifteen years, and the System had never once lied to me. It had just never said anything true it didn't have to.", shot="ren")
    sc.end(0.4)

    # ═══ The Hall — Jun's lamp, and the Sect Leader's ═══
    cast = {"ren": C(760, weapon="broom"), "suqing": C(1160, face=-1, weapon="sword", s=0.95)}
    sc = Talk("jun_lamp", HALL, cast, music=("mystery", 0.42), amb="interior_dawn", lead=1.4, narr=("wide", "ren"))
    sc.act("suqing", "ledger")
    sc.sfx("bead_click", 0.6)
    sc.L("SuQing", "cold", "Lu Jun's lamp. Relit with seven hundred and thirty-one days, three nights ago. The name was rewritten by hand.", shot="mcu")
    sc.beat(2.8, "insert", what="lamp_relight")
    sc.L("SuQing", "cold", "Only one person in a sect can write on a lamp, Keeper. The Keeper of the Hall.", shot="mcu", react=True)
    sc.L("Ren", "cold", "That's me. I've kept this Hall since I was twelve.", shot="cu")
    sc.L("SuQing", "quiet", "You sweep it. That's not the same office. Someone in this sect holds the brush.", shot="cu")
    sc.L("Ren", "quiet", "The top shelf. Sect Leader Mo Shou.", shot="cu")
    sc.lamp("ren", "MO SHOU · SECT LEADER", "OIL: 61 YEARS", d=4.6)
    sc.L("SuQing", "cold", "A ninety-year-old man with sixty-one years of oil.", shot="mcu")
    sc.L("Ren", "cold", "He's been asleep for twenty years. Sleep burns slow.", shot="cu")
    sc.L("SuQing", "cold", "Nothing burns that slow, Keeper. I've audited volcanoes.", shot="mcu")
    sc.end(0.4)

    # ═══ The Patriarch — the request ═══
    cast = {"lan": C(380), "ren": C(640, weapon="broom"), "jun": C(180, s=0.9), "patriarch": C(1220, look="crane", face=-1),
            "gu": C(1500, look="gu", weapon="sword", face=-1), "feng": C(900, look="feng", weapon="sword")}
    sc = Talk("patriarch", YARD("morning", seal=True), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("Lan", "firm", "Patriarch Feng. You've brought a hundred swords to dissolve forty disciples. Is the Iron Crane short of real work?", shot="mcu")
    sc.L("Patriarch", "cold", "Instructor Hu. I don't dissolve sects for sport. I was asked to.", shot="mcu")
    sc.act("patriarch", "read")
    sc.L("Patriarch", "cold", "A petition, received at the Alliance a month ago. Moonwell asks to be dissolved. Sealed with your founder's seal. Written in your Keeper's script.", shot="mcu", react=True)
    sc.L("Feng", "cold", "Father. You never told me that.", shot="mcu")
    sc.L("Patriarch", "cold", "You never asked. You were busy choosing a side.", shot="cu")
    sc.beat(1.4, "cu", who="ren")
    sc.L("Narrator", "cold", "Moonwell had asked to die. In our own hand. Someone was very tired of paying for us.", shot="ren")
    sc.L("Ren", "hard", "Patriarch. A duel. If I win, the writ waits one more dawn.", shot="two", to="patriarch")
    sc.L("GuSheng", "smug", "Patriarch, let me have the servant first. I owe him a pond.", shot="mcu")
    sc.L("GuSheng", "smug", "Or the duck boy. The one who nearly died on the stairs. I hear he cried.", shot="mcu", to="jun")
    sc.L("Jun", "fast", "I did not cry. I was very wet. There's a difference.", shot="mcu")
    sc.L("Jun", "firm", "Inspector. Me first. Somebody has to warm you up.", shot="mcu")
    sc.end(0.3)

    # ── FIGHT 2 (skirmish): Lu Jun vs Gu Sheng ──
    fx = Fight("fight_jun", YARD("morning", seal=True), {"jun": C(700, weapon="none", face=1), "gu": C(1240, look="gu", weapon="sword", face=-1)},
               music=("journey", 0.58), amb="mountain_wind", lead=0.3)
    fx.say("GuSheng", "smug", "Enforcement Sword. I'll do it with my eyes closed.", hold=True)
    fx.attack("gu", "jun", "thrust", "dodge", d=0.4, push=150, name="Enforcement Sword: First Seal")
    fx.attack("gu", "jun", "swing", "dodge", d=0.36, push=120)
    fx.phase("gu", "jun", 6, seed=911, waves=False, aerial=False)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["gu"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.fx("blast", t + 1.1, fx.pos["gu"], c="#fff27a", p=1.1)
    fx.sfx("thunder", 0.6, at=t + 1.15)
    fx.mv("gu", "stagger", 0.6, at=t + 1.1, x1=fx.pos["gu"] + 90)
    fx.cur = t + 1.8
    fx.say("Jun", "proud", "Nine Heavens Duck Talisman! Small version. For inspectors.", hold=True)
    fx.phase("gu", "jun", 6, seed=912, waves=False, aerial=False)
    ge = fx.say("GuSheng", "furious", "Stand still, you paper-stuffed scarecrow!", hold=False)
    fx.attack("gu", "jun", "swing", "dodge", d=0.36, push=140)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["gu"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.9, at=t + 0.5)
    fx.fx("blast", t + 1.1, fx.pos["gu"], c="#b8ffb0", p=1.6)
    fx.sfx("nova", 0.6, at=t + 1.15)
    fx.mv("gu", "fall", 1.0, at=t + 1.1, x1=fx.pos["gu"] + 260)
    fx.cur = max(t + 2.0, ge + 0.3)
    fx.sfx("crowd_laugh", 0.5)
    fx.cur = fx.say("Jun", "proud", "Lu Jun. L, U. J, U, N. Write it down, Inspector. Everybody's going to remember it.", hold=False) + 0.4
    fx.end(0.2)

    cast = {"gu": C(1500, look="gu", pose="kneel", face=-1), "jun": C(900), "ren": C(600, weapon="broom")}
    sc = Talk("gu_after", YARD("morning", seal=True), cast, music=("family", 0.4), amb="mountain_wind", lead=0.4, narr=("wide", "ren"))
    sc.act("gu", "read")
    sc.L("GuSheng", "furious", "L, U. J, U, N. There. It's written. In the Enforcement Hall's own book. Are you happy?", shot="mcu")
    sc.L("Jun", "warm", "Very. Now underline it.", shot="mcu")
    sc.L("Narrator", "warm", "In my first life, nobody wrote his name down at all. In this one, the Alliance did. In an arrest book. It still counted.", shot="ren")
    sc.end(0.3)

    # ── FIGHT 3 (medium): Ren vs Patriarch Feng Wuji ──
    fx = Fight("fight_patriarch", YARD("noon", seal=True),
               {"ren": C(640, weapon="broom", face=1), "patriarch": C(1300, look="crane", weapon="sword", face=-1)},
               music=("battle_dark", 0.6), amb="mountain_wind", lead=0.3)
    fx.say("Patriarch", "cold", "Iron Crane. I'll show you the style my son keeps losing to you with.", hold=True)
    fx.attack("patriarch", "ren", "thrust", "block", d=0.42, push=170, power=1.8, name="Iron Crane: Grey Heron")
    fx.attack("patriarch", "ren", "swing", "parry", d=0.38, push=130, power=1.6)
    fx.trade("patriarch", "ren", n=8, d=0.27)
    fx.phase("patriarch", "ren", 16, seed=921)
    fx.sys("STATUS", ["FLAME: 22%", "Kindle: disabled.", "Opponent: very old. Very good."], d=4.2, glitch=True)
    fx.say("Narrator", "cold", "No Kindle. No borrowed fire. Twenty-two percent of a cracked dantian, against the man who taught the Iron Crane to fly.", hold=False)
    fx.phase("ren", "patriarch", 14, seed=922)
    fx.say("Patriarch", "cold", "You fight like a servant. Every blow is somebody else's chore.", hold=True)
    fx.say("Ren", "cold", "Somebody has to do them.", hold=True)
    fx.phase("patriarch", "ren", 12, seed=923)
    fx.wave("patriarch", "ren", "block", name="Iron Crane: Winter Migration", charge=0.6, travel=0.4, power=2.0, color=QI["patriarch"])
    fx.attack("patriarch", "ren", "thrust", "fall", d=0.45, push=150, power=2.2)
    fx.guard(0.8)
    fx.cur = fx.say("Feng", "shout", "Get up, Keeper! I lost to you! Don't make that a small thing!", hold=False) + 0.2
    fx.rise("ren", d=0.8)
    fx.phase("ren", "patriarch", 16, seed=924)
    fx.say("Patriarch", "cold", "Why? A sect that asked to be dissolved. Forty lamps that wanted to go out. Why bleed for it?", hold=True)
    fx.say("Ren", "hard", "Because I've seen this Hall dark. Nobody who asked for that had to sweep it.", hold=True)
    fx.phase("patriarch", "ren", 10, seed=925)
    fx.say("Patriarch", "cold", "Your stance is Moonwell. Your timing isn't. Who taught you to fight like a man who's already seen the blow?", hold=True)
    fx.say("Ren", "cold", "A very long life, Patriarch. Mostly spent watching.", hold=True)
    fx.phase("ren", "patriarch", 12, seed=926)
    fx.phase("patriarch", "ren", 8, seed=927)
    fx.attack("patriarch", "ren", "swing", "heavy", d=0.45, push=120, power=2.0)
    t = fx.cur
    fx.mv("ren", "cast", 1.6, name="Broom Form: Threshold")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(2.0), p=1.6)
    fx.sfx("riser", 0.6, at=t)
    fx.cur = t + 1.6
    fx.flurry("ren", "patriarch", n=5, res=("block", "block", "hit", "block", "hit"), d=0.22, kinds=("sweep", "swing", "swing2"))
    fx.attack("ren", "patriarch", "sweep", "heavy", d=0.5, push=160, power=2.0, name="Broom Form: Threshold")
    fx.guard(0.6)
    fx.say("Narrator", "cold", "He let me land it. I knew he had. He knew I knew. It was the most polite thing anyone had done for me in two lives.", hold=True, circle=0)
    fx.say("Patriarch", "cold", "One more dawn. Not because you won.", hold=True, circle=0)
    fx.end(0.3)

    cast = {"ren": C(700, weapon="broom"), "patriarch": C(1180, look="crane", face=-1)}
    sc = Talk("patriarch_after", YARD("noon", seal=True), cast, music=("lament", 0.4), amb="mountain_wind", lead=0.8, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "Forty years ago, I had a sworn brother. Gao Wen. He went down to the sea caves at low tide, to bring back a drowned boy's lamp.", shot="mcu")
    sc.L("Patriarch", "heavy", "They said he drowned. He came back a month later. Dry. Smiling. He has never been late for anything since.", shot="mcu", react=True)
    sc.L("Ren", "cold", "You know what he is.", shot="cu")
    sc.L("Patriarch", "cold", "I know what he isn't. I signed your writ because a dissolved sect's lamps come to the Alliance, and the Alliance keeps them dry. I was trying to get there first.", shot="mcu", react=True)
    sc.L("Patriarch", "cold", "If your Hall is still lit at the fourth dawn, I'll tear it up myself. If it isn't, I'll be the one sweeping.", shot="cu")
    sc.end(0.4)

    # ═══ WORDLESS — the living who died: Lan's noodles ═══
    sc = Talk("wordless", HALL, {"lan": C(820, pose="sit"), "ren": C(1220, pose="sit", face=-1)}, music=("lament", 0.55), amb="interior_dusk", lead=0.0)
    sc.beat(3.6, "wide")
    sc.act("lan", "give_bun")
    sc.beat(3.2, "two", who="lan", other="ren")
    sc.beat(3.6, "insert", what="two_bowls")
    sc.beat(3.0, "cu", who="ren")
    sc.act("lan", "laugh")
    sc.beat(3.0, "mcu", who="lan")
    sc.beat(3.2, "insert", what="hall_lamp")
    sc.sfx("snuff", 0.4, at=sc.cur - 1.2)
    sc.beat(3.0, "cu", who="ren")
    sc.act("lan", "sleep")
    sc.beat(3.4, "wide")
    sc.act("ren", "kneel")
    sc.beat(3.6, "two", who="ren", other="lan")
    sc.end(0.5)

    # ═══ The Sect Leader's chamber ═══
    cast = {"moshou": C(1240, look="moshou", pose="sleep_bed"), "ren": C(620, weapon="broom"), "tao": C(380)}
    sc = Talk("chamber", CHAMBER, cast, music=("tension", 0.4), amb="night_calm", lead=1.4, narr=("wide", "ren"))
    sc.L("Tao", "soft", "He's been asleep since I was a boy. Your master brings him soup every morning. He never wakes. The bowl always comes back empty.", shot="mcu")
    sc.L("Narrator", "cold", "Mo Shou. Sect Leader of Moonwell. In my first life, he died in his sleep, the night before the Drowning. I never once saw his eyes open.", shot="wide")
    sc.beat(2.8, "insert", what="salt_slippers")
    sc.L("Ren", "cold", "Tao. His slippers are crusted with salt.", shot="cu")
    sc.L("Tao", "soft", "The sea wind comes up the mountain.", shot="mcu")
    sc.L("Ren", "cold", "Not into a shut room. And his cup is full. Of sea water.", shot="cu", react=True)
    sc.sfx("drip", 0.6)
    sc.L("MoShou", "whisper", "Low tide. Three. I'll pay it. I always pay.", shot="wide")
    sc.L("Tao", "quiet", "He talks in his sleep. Numbers, mostly. We used to think it was the accounts.", shot="mcu")
    sc.L("Ren", "cold", "The seal box. The cord is wet.", shot="cu")
    sc.L("Narrator", "cold", "I wanted it to be a sleeping old man. I had wanted a lot of things to be a sleeping old man, in my first life.", shot="ren")
    sc.end(0.4)

    # ═══ Su's audit — the pledge, and the hand ═══
    cast = {"ren": C(760, weapon="broom"), "suqing": C(1160, face=-1, weapon="sword", s=0.95)}
    sc = Talk("audit", HALL, cast, music=("mystery", 0.44), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("SuQing", "cold", "I compared them. Jun's new label. And the Ledger entry that pledged his two years to the sea.", shot="mcu")
    sc.beat(3.4, "insert", what="pledge_compare")
    sc.L("SuQing", "cold", "The same script, Keeper. The same Keeper's hand. Moonwell has exactly one living person trained to write it.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "My master.", shot="cu")
    sc.L("SuQing", "quiet", "I'm sorry. I don't round, either.", shot="cu")
    sc.beat(1.6, "cu", who="ren")
    sc.L("Narrator", "heavy", "She'd paid for Jun. I knew that, the moment I saw the red ink. But the pledge. The pledge was the same red.", shot="ren")
    sc.end(0.4)

    # ═══ MIDPOINT — Lan ═══
    cast = {"lan": C(760), "ren": C(1160, weapon="broom", face=-1)}
    sc = Talk("lan_truth", HALL, cast, music=("tension", 0.44), amb="interior_dusk", lead=1.2, narr=("ren", "wide"))
    sc.L("Ren", "hard", "Master. Jun's lamp. You wrote it.", shot="cu")
    sc.L("Lan", "firm", "Yes.", shot="mcu")
    sc.L("Ren", "hard", "With your oil.", shot="cu")
    sc.L("Lan", "firm", "Oil is conserved, brat. I'm the Keeper of this Hall. I have been since before you could hold a broom. Who did you think taught the System that rule?", shot="mcu", react=True)
    sc.L("Ren", "broken", "Why?", shot="cu")
    sc.L("Lan", "warm", "Because you'd have done it. With your thirty-five days. And I would rather bury myself than you.", shot="mcu", react=True)
    sc.beat(1.8, "two", who="ren", other="lan")
    sc.L("Ren", "hard", "And the pledge? Jun's two years, to the sea. In your hand.", shot="cu")
    sc.L("Lan", "cold", "Look at the ink, brat. Mine is three days old. That one is twenty years old. It's not my hand.", shot="mcu")
    sc.L("Lan", "quiet", "It's the hand that taught mine.", shot="cu")
    sc.beat(1.4, "cu", who="ren")
    sc.L("Ren", "cold", "Mo Shou.", shot="cu")
    sc.L("Lan", "quiet", "My master. He was Keeper before me. He fell asleep the year the well first rose. I've brought him soup every morning for twenty years.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "And every morning, the bowl came back empty. I told myself he was eating.", shot="cu")
    sc.sys("NOTICE", ["Don't let her—", "We apologize for", "the interruption!"], d=4.0, glitch=True)
    sc.L("SystemLan", "glitch_soft", "Don't let her—", shot="wide")
    sc.L("System", "cheerful", "We apologize for the interruption!", shot="wide")
    sc.L("Lan", "firm", "Who are you listening to, brat? You've got that face again.", shot="mcu")
    sc.end(0.4)

    # ── FIGHT 4 (skirmish): the old Keeper sleepwalks to the well ──
    fx = Fight("fight_sleep", YARD("night", well=0.3, seal=True),
               {"ren": C(640, weapon="broom", face=1), "moshou": C(1300, look="moshou", weapon="none", face=-1),
                "lan": C(-600, weapon="none", face=1)},
               music=("tension", 0.58), amb="night_calm", lead=0.3)
    fx.say("Narrator", "cold", "At the third bell, the oldest man in Moonwell walked out of his room with his eyes shut, carrying the founder's seal, and went to the well.", hold=True)
    fx.say("Ren", "cold", "Sect Leader. Go back to bed.", hold=True)
    fx.attack("moshou", "ren", "palm", "block", d=0.42, push=160, power=1.6, color=QI["moshou"], name="Keeper's Script: Ebb")
    fx.trade("moshou", "ren", n=6, d=0.3)
    fx.phase("moshou", "ren", 9, seed=931, waves=False)
    fx.say("Narrator", "cold", "Ninety years old. Eyes closed. He moved like water finding the low place in a floor.", hold=False)
    fx.phase("ren", "moshou", 8, seed=932, waves=False)
    fx.attack("moshou", "ren", "palm", "fall", d=0.45, push=140, power=2.0, color=QI["moshou"])
    fx.guard(0.6)
    fx.cur = fx.say("MoShou", "whisper", "I only lent them, Gao. A few years each. So you wouldn't take them all at once.", hold=False) + 0.3
    fx.rise("ren", d=0.7)
    t = fx.cur
    fx.mv("lan", "walk", 1.2, x1=420)
    fx.cur = t + 1.2
    fx.say("Lan", "quiet", "Master. It's Hu Lan. Your soup's getting cold.", hold=True, circle=0)
    fx.mv("moshou", "kneel", 1.2)
    fx.cur += 1.2
    fx.say("MoShou", "whisper", "Little Lan. You were always late with the soup.", hold=True, circle=0)
    fx.cur += 0.6
    fx.end(0.2)

    cast = {"moshou": C(1260, look="moshou", pose="sit", face=-1), "lan": C(1000, pose="kneel", face=1), "ren": C(620, weapon="broom")}
    sc = Talk("sleep_after", YARD("night", well=0.3, seal=True), cast, music=("lament", 0.44), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("Ren", "cold", "He's the one, Master. Jun's two years. The petition. Twenty years of lamps, pledged to the sea a few years at a time.", shot="cu", react=True)
    sc.L("Lan", "firm", "He's the reason there was anything left to pledge. The sea wanted all of us, twenty years ago. He talked it down to a payment plan.", shot="mcu")
    sc.L("Ren", "hard", "With Jun.", shot="cu")
    sc.L("Lan", "quiet", "With all of us. Look at your own lamp some time, brat. I wonder whose name is on the bill.", shot="mcu", react=True)
    sc.L("Narrator", "heavy", "A traitor is a man who sells you. I'd never had a word for a man who sells you a little at a time, so that the buyer won't take all of you.", shot="ren")
    sc.end(0.4)

    # ═══ The roof — how did I die ═══
    cast = {"lan": C(760, pose="sit"), "ren": C(1120, pose="sit", face=-1)}
    sc = Talk("roof", YARD("night", well=0.3, seal=True), cast, music=("family", 0.42), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Lan", "warm", "So. Jun asked you, didn't he. How he died, last time. He told me. He was very proud of the ducks.", shot="mcu")
    sc.L("Lan", "quiet", "My turn, brat. How did I die?", shot="mcu")
    sc.beat(1.6, "cu", who="ren")
    sc.L("Ren", "quiet", "Alone. In a corridor. You'd gone to get something back for the Hall, and you didn't tell anyone where. For me, probably.", shot="cu", react=True)
    sc.L("Ren", "quiet", "A fisherman found your sword in the sand, at low tide. There wasn't a note.", shot="cu")
    sc.L("Lan", "firm", "That's a terrible story. No note? I'd have left a very rude note.", shot="mcu")
    sc.act("lan", "laugh")
    sc.L("Lan", "warm", "And this time?", shot="mcu")
    sc.L("Ren", "hard", "This time, I'm not letting you out of my sight. Not on any road. Not for thirty-five days, or three.", shot="cu")
    sc.L("Lan", "warm", "Good. You'll have to learn to cook, then. I'm not doing it with you staring.", shot="two")
    sc.end(0.4)

    # ═══ Yin Yu — the letter from the sea ═══
    cast = {"ren": C(860, weapon="broom"), "yinyu": C(1360, look="yinyu", face=-1, pose="wall")}
    sc = Talk("yinyu", YARD("night", well=0.3, seal=True), cast, music=("mystery", 0.4), amb="night_calm", lead=0.8, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Night Courier. This one arrived wet, Keeper. I didn't ask how. Postage was a single pearl. I've never been so frightened of a tip.", shot="mcu")
    sc.act("ren", "read")
    sc.L("GaoTide", "velvet", "Keeper. Low tide, tomorrow night. The Long Road will be dry. I have her sword, and her twenty years. Bring her. Come without her, and I keep both.", shot="insert:gao_letter")
    sc.L("YinYu", "quiet", "Free advice. The sea caves only stay dry for one hour. The ferrymen call it the Long Road because nobody's ever walked it twice.", shot="mcu")
    sc.end(0.4)

    # ═══ The smart villain — Gao in a tide pool ═══
    cast = {"ren": C(700, weapon="broom")}
    sc = Talk("gao_offer", FLATS(), cast, music=("villain", 0.46), amb="night_calm", lead=1.4, narr=("insert:drowned_moon", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("Narrator", "cold", "I went down to the shore alone, to look at the road. The sea had a face in it.", shot="wide")
    sc.L("GaoTide", "velvet", "You read the letter. Good. Now let me tell you what I didn't write, because you'll respect me more for it.", shot="insert:drowned_moon")
    sc.L("GaoTide", "velvet", "Hu Lan's twenty years are in the Red Kite sword. If she takes it from my hand at low tide, she lives. Back on her old schedule. You know the date.", shot="wide")
    sc.L("Ren", "cold", "The day she died in my first life.", shot="cu")
    sc.L("GaoTide", "velvet", "Thirty-five days. The same day as your ascension. I do love a tidy calendar.", shot="wide")
    sc.L("GaoTide", "velvet", "Or. Give me your thirty-five days, Keeper, and I'll give her the twenty years outright. Oil is conserved. Your master taught you that, didn't she? She paid for Jun. You pay for her. Everyone gets to be noble.", shot="wide")
    sc.L("Narrator", "cold", "He wasn't lying. He never lied. He just always arrived knowing what you'd pay.", shot="ren")
    sc.L("Ren", "cold", "And what do you get?", shot="cu")
    sc.L("GaoTide", "velvet", "The Keeper of Moonwell, standing on my road, at low tide. I'll let you guess which one.", shot="wide")
    sc.end(0.4)

    # ═══ Qiao Bai — the lamp that moves ═══
    cast = {"qiao": C(1100, look="qiao", face=-1), "ren": C(700, weapon="broom")}
    sc = Talk("qiao", YARD("dusk", well=0.3, seal=True), cast, music=("family", 0.4), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.lamp("qiao", "QIAO BAI (guest)", "OIL: 40 YEARS 364 DAYS", d=4.6)
    sc.L("QiaoBai", "quiet", "It moved, frog. My lamp. One day. I've never been so happy to be dying.", shot="mcu")
    sc.L("QiaoBai", "cold", "I'm coming tomorrow night. I know that road. I walked it in my sleep for a month. I know where it's soft.", shot="mcu")
    sc.L("Ren", "cold", "You don't owe Moonwell anything.", shot="cu")
    sc.L("QiaoBai", "cold", "I owe the sea a punch in the mouth. Moonwell can have the change.", shot="mcu")
    sc.L("QiaoBai", "quiet", "And frog. If I start walking in my sleep again, out there. Hit me. Hard. With the mop.", shot="mcu")
    sc.L("Ren", "cold", "I'll use the bucket. It's heavier.", shot="cu")
    sc.L("QiaoBai", "cold", "That's the first nice thing you've ever said to me.", shot="mcu")
    sc.end(0.4)

    # ═══ Su Qinghe — year twenty-three ═══
    cast = {"suqing": C(760, weapon="sword", s=0.95), "ren": C(1160, weapon="broom", face=-1)}
    sc = Talk("su", YARD("dusk", well=0.3, seal=True), cast, music=("mystery", 0.4), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("SuQing", "cold", "I'm coming tomorrow night. Not for your master. For the Ledger. Gao keeps his own books, down there. I want to read them.", shot="mcu")
    sc.L("Ren", "cold", "That's not the whole reason.", shot="cu")
    sc.L("SuQing", "quiet", "Year twenty-three, Keeper. You sold it to him. I was in it. I would like to know what he paid you for me.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "I don't remember.", shot="cu")
    sc.L("SuQing", "cold", "I know. That's the part I'm auditing.", shot="cu")
    sc.end(0.4)

    cast = {"ahmei": C(820, s=0.75), "wushen": C(1180, face=-1, weapon="oar")}
    sc = Talk("ahmei", YARD("dusk", well=0.3, seal=True), cast, music=("lament", 0.42), amb="mountain_wind", lead=1.0, narr=("wide",))
    sc.L("AhMei", "tiny", "Papa. Are you going on the long road?", shot="mcu")
    sc.L("WuShen", "gravel", "Only as far as the cave, little one. Ferrymen take people to the door. We don't go through it.", shot="mcu")
    sc.act("ahmei", "boat")
    sc.L("AhMei", "tiny", "Then take a boat. So you can come back on the water, if the road's gone.", shot="insert:paper_boat")
    sc.L("WuShen", "gravel", "A ferryman with a paper boat. The others will laugh at me.", shot="mcu")
    sc.L("AhMei", "tiny", "Let them laugh. They're dead.", shot="cu")
    sc.end(0.4)

    # ═══ The plan ═══
    cast = {"lan": C(460), "wushen": C(720, weapon="oar"), "feng": C(980, look="feng", weapon="sword"), "ren": C(1300, weapon="broom", face=-1),
            "jun": C(1600, face=-1, s=0.9)}
    sc = Talk("plan", YARD("dusk", well=0.3, seal=True), cast, music=("tension", 0.44), amb="mountain_wind", lead=0.8, narr=("ren", "wide"))
    sc.L("WuShen", "gravel", "The Long Road opens at the turn of the tide and closes an hour later. Ferrymen walk it once, to carry their own lamp in. I'll take you to the cave.", shot="mcu")
    sc.L("Feng", "posh", "My father thinks I'm at home sulking. I'd like to be back before he checks.", shot="mcu")
    sc.L("Lan", "firm", "And nobody trades days for me. Nobody. Am I understood, brat?", shot="mcu", to="ren")
    sc.L("Ren", "cold", "Nobody's trading, Master.", shot="cu")
    sc.L("Narrator", "cold", "I'd lied to her in my first life, too. About being fine. She'd always known. That was the thing about Lan. She let you keep your lies, like a coat that didn't fit.", shot="ren")
    sc.L("Jun", "quiet", "Ren. I'm not allowed on the road. I know. I made you something.", shot="mcu")
    sc.act("jun", "give_bun")
    sc.L("Jun", "warm", "It's a duck. It doesn't do anything. It's just so that you come back for it.", shot="mcu", react=True)
    sc.end(0.5)

    # ═══ Low tide — the Long Road ═══
    cast = {"wushen": C(560, weapon="oar"), "ren": C(860, weapon="broom"), "feng": C(1120, look="feng", weapon="sword"), "qiao": C(1380, look="qiao", weapon="spear")}
    sc = Talk("lowtide", FLATS(), cast, music=("mystery", 0.46), amb="night_calm", lead=1.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "At midnight, the sea walked a mile away from Moonwell and left its floor out to dry. There were lamps on it. Hundreds. Every lamp the sea had ever collected.", shot="wide")
    sc.L("WuShen", "gravel", "Don't pick them up. They're not yours. They're never yours.", shot="mcu")
    sc.L("QiaoBai", "cold", "The road's soft on the left. Step where the lamps are lit. The dark ones are still hungry.", shot="mcu")
    sc.sfx("bubble", 0.8)
    sc.L("Feng", "cold", "Keeper. The sand's standing up.", shot="wide")
    sc.end(0.1)

    # ── FINALE I: the drowned on the sand ──
    fx = Fight("fight_flats", FLATS(),
               {"ren": C(620, weapon="broom", face=1), "cultist": C(1180, look="cultist", face=-1), "feng": C(300, look="feng", weapon="sword", face=1),
                "cultist2": C(1520, look="cultist", face=-1), "wushen": C(-40, weapon="oar", face=1)},
               music=("battle", 0.62), amb="night_calm", lead=0.2)
    fx.attack("cultist", "ren", "palm", "block", d=0.4, push=130)
    fx.trade("ren", "cultist", n=6, d=0.26)
    fx.phase("ren", "cultist", 10, seed=941, aerial=False)
    fx.attack("feng", "cultist2", "thrust", "hit", d=0.38, push=110, power=1.6, name="Iron Crane: Folded Wing")
    fx.phase("cultist2", "feng", 8, seed=942, waves=False)
    fx.say("Feng", "posh", "They're very rude, for dead people.", hold=False)
    fx.phase("feng", "cultist2", 8, seed=943, waves=False)
    fx.wave("cultist", "ren", "dodge", charge=0.45, travel=0.35, kind="whipwave", color="#3fb8a8")
    fx.phase("ren", "cultist", 12, seed=944)
    fx.say("WuShen", "gravel", "Get down, Keeper!", hold=True)
    t = fx.cur
    fx.mv("wushen", "cast", 1.4, name="Ferryman's Oar: Low Tide")
    fx.fx("aura", t, fx.pos["wushen"], who="wushen", c="#cfe0ff", d=F(1.8), p=1.8)
    fx.mv("ren", "duck", 0.8, at=t + 0.4)
    fx.cur = t + 1.4
    fx.wave("wushen", "cultist", "fall", charge=0.3, travel=0.4, power=2.2, color="#9ab0e8")
    fx.wave("wushen", "cultist2", "fall", charge=0.2, travel=0.4, power=2.2, color="#9ab0e8")
    fx.guard(0.6)
    fx.cur = fx.say("Narrator", "cold", "They kept getting up. That's what the drowned do. They have nothing else on.", hold=False) + 0.2
    fx.rise("cultist", d=0.8)
    fx.rise("cultist2", d=0.8)
    fx.phase("cultist", "ren", 10, seed=945)
    fx.say("QiaoBai", "shout", "Left, frog! The dark lamps! Don't step on the dark ones!", hold=False)
    fx.phase("ren", "cultist", 9, seed=947, waves=False)
    fx.phase("feng", "cultist2", 8, seed=946, waves=False)
    fx.say("WuShen", "shout", "Go, Keeper! The cave! The tide doesn't wait for anybody's fight to finish!", hold=True)
    t = fx.cur
    fx.mv("ren", "run", 0.6, x1=2900)
    fx.fx("dash", t, fx.pos["ren"], dir=1, c=QI["ren"])
    fx.sfx("whoosh", 0.7, at=t)
    fx.cur = t + 0.8
    fx.attack("feng", "cultist2", "swing", "fall", d=0.45, push=150, power=2.0)
    fx.cur = fx.say("Feng", "posh", "Go on, then. I'll tell my father I was out walking.", hold=False) + 0.4
    fx.end(0.1)

    # ═══ The cave — Gao, the sword, and the trade ═══
    cast = {"ren": C(700, weapon="broom"), "gao": C(1300, look="tidelord", weapon="sword", face=-1), "lan": C(-500, weapon="none")}
    sc = Talk("cave", CAVE(), cast, music=("villain", 0.5), amb="hall_flood", lead=1.2, narr=("wide", "ren"))
    sc.L("GaoTide", "velvet", "Alone. You came alone. I'm touched, Keeper. And a little disappointed. I set a place for her.", shot="mcu")
    sc.L("Ren", "cold", "The trade. My thirty-five days, for her twenty years. Give her the sword.", shot="cu")
    sc.L("GaoTide", "velvet", "Done. Say it to your System. It does the paperwork.", shot="mcu")
    sc.sys("CONFIRM TRADE", ["BAI REN · 35 DAYS", "→ HU LAN", "Proceed?"], d=4.4)
    sc.L("Ren", "cold", "Proceed.", shot="cu")
    sc.sfx("glitch", 0.9)
    sc.sys("TRADE DENIED", ["Denied by OPERATOR.", "Don't you dare, brat."], d=5.0, glitch=True)
    sc.L("SystemLan", "glitch_soft", "Don't you dare, brat.", shot="wide")
    sc.beat(1.6, "cu", who="ren")
    sc.L("GaoTide", "velvet", "Well. Even your little god doesn't want your days. How embarrassing for both of us.", shot="mcu", react=True)
    sc.act("lan", "walk", x=420)
    sc.L("Lan", "firm", "Nobody trades days for me. I believe I said that out loud. In front of a ferryman.", shot="mcu")
    sc.L("Ren", "hard", "Master. You weren't supposed to come.", shot="cu")
    sc.L("Lan", "warm", "He has my sword, brat. They always come for their swords.", shot="mcu")
    sc.end(0.0)

    # ── FINALE II: Ren and Lan vs the Tide Lord ──
    fx = Fight("fight_gao", CAVE(),
               {"ren": C(640, weapon="broom", face=1), "gao": C(1300, look="tidelord", weapon="sword", face=-1), "lan": C(360, weapon="none", face=1)},
               music=("battle_final", 0.62), amb="hall_flood", lead=0.2)
    fx.attack("gao", "ren", "thrust", "block", d=0.4, push=160, power=2.0, color="#5fd6e8", name="Red Kite, Borrowed")
    fx.trade("gao", "ren", n=8, d=0.25)
    fx.phase("gao", "ren", 16, seed=951)
    fx.say("GaoTide", "velvet", "Her sword likes me, Keeper. Twenty years of her temper. It's like holding a grudge by the handle.", hold=False)
    fx.phase("ren", "gao", 14, seed=952)
    fx.attack("gao", "ren", "swing", "fall", d=0.5, push=140, power=2.4, color="#5fd6e8")
    fx.sys("STATUS", ["FLAME: 17%", "Hu Lan: 3 days.", "Tide: turning in 9 minutes."], d=4.4, glitch=True)
    fx.guard(0.6)
    fx.cur = fx.say("Lan", "firm", "Brat. Elbows. He holds it like a man who never had to earn it.", hold=False) + 0.2
    fx.rise("ren", d=0.8)
    fx.attack("lan", "gao", "palm", "hit", d=0.38, push=90, power=1.8, color=P_RED, name="Red Kite: Empty Hand")
    fx.trade("lan", "gao", n=6, d=0.25)
    fx.phase("lan", "gao", 12, seed=953, waves=False)
    fx.say("Narrator", "cold", "I'd seen my master fight for twenty years. I'd never seen her fight for herself. It turned out she was much worse at being careful.", hold=False)
    fx.phase("ren", "gao", 12, seed=954)
    fx.say("GaoTide", "roar", "Drowned Moon. Second Tide.", hold=True)
    t = fx.cur
    fx.mv("gao", "cast", 2.2, name="Drowned Moon: Second Tide")
    fx.fx("aura", t, fx.pos["gao"], who="gao", c="#3fb8a8", d=F(4.0), p=2.6)
    fx.fx("dragon", t + 0.5, fx.pos["gao"], c="#3fb8a8", d=F(4.4), tx=fx.pos["ren"])
    fx.camhint("wide", 2.2, at=t)
    fx.sfx("low_drone", 0.8, at=t)
    fx.mv("ren", "guard", 2.2, at=t)
    fx.cur = t + 2.2
    fx.attack("gao", "lan", "swing", "fall", d=0.5, push=160, power=2.6, color="#3fb8a8")
    fx.attack("gao", "ren", "thrust", "heavy", d=0.5, push=140, power=2.4, color="#3fb8a8")
    fx.guard(0.6)
    fx.cur = fx.say("Lan", "firm", "Is that all? Twenty years of my flame, and you swing it like a ladle!", hold=False) + 0.2
    fx.rise("lan", d=0.8)
    fx.phase("lan", "gao", 10, seed=958, waves=False)
    fx.say("GaoTide", "velvet", "I don't need to swing it well, Hu Lan. I only need to keep it until the water comes back.", hold=True)
    fx.phase("gao", "ren", 10, seed=959)
    fx.say("Ren", "cold", "Master. When I say now.", hold=True)
    fx.phase("ren", "gao", 10, seed=955)
    fx.lock("ren", "gao", d=1.8)
    fx.say("Ren", "hard", "Now!", hold=False)
    t = fx.cur
    fx.jump("lan", fx.pos["gao"] - 160, h=420, d=0.8)
    fx.fx("land", fx.cur, fx.pos["lan"], y=0, c=P_RED)
    fx.attack("lan", "gao", "palm", "heavy", d=0.4, push=120, power=2.4, color=P_RED, name="Red Kite: Homecoming")
    fx.sfx("nova", 0.9)
    fx.sys("ITEM RECOVERED", ["RED KITE SWORD", "Owner: Hu Lan.", "Welcome home!"], d=4.2)
    fx.say("System", "cheerful", "Item recovered! Red Kite sword. Owner, Hu Lan. Welcome home!", hold=True, circle=0)
    fx.say("Lan", "firm", "There you are, you stupid thing.", hold=True, circle=0)
    fx.phase("lan", "gao", 14, seed=956)
    fx.say("Narrator", "cold", "With her sword in her hand, my master was not a woman with three days left. She was a woman with one fight left, and all of it to spend.", hold=False)
    fx.phase("ren", "gao", 10, seed=957)
    fx.flurry("lan", "gao", n=5, res=("hit", "block", "hit", "hit", "hit"), d=0.22, kinds=("swing", "swing2", "thrust"))
    fx.attack("ren", "gao", "sweep", "heavy", d=0.45, push=100, power=2.2, color=P_AMBER, name="Broom Form: Threshold")
    fx.attack("lan", "gao", "swing", "fall", d=0.5, push=200, power=2.8, color=P_RED, name="Red Kite: Last Light of Dusk")
    fx.fx("splash", fx.cur, fx.pos["gao"], y=-200, c="#3fb8a8")
    fx.sfx("water_splash_big", 0.9)
    fx.mv("gao", "dissolve", 1.4)
    fx.mv("gao", "slide", 0.05, at=fx.cur + 1.4, x1=3400)
    fx.cur += 1.4
    fx.cur = fx.say("GaoTide", "whisper", "Thirty-five days, Keeper. Back on schedule. And listen. The tide's early tonight. I'm sure that's a coincidence.", hold=False) + 0.4
    fx.end(0.2)

    # ── FINALE III: the tide comes in early ──
    cast = {"ren": C(700, weapon="broom"), "lan": C(1000, weapon="sword", face=-1)}
    sc = Talk("tide_turns", CAVE(flood=0.4), cast, music=("battle_final", 0.5), amb="hall_flood", lead=0.4, narr=("wide", "ren"))
    sc.sfx("water_rise", 0.9, at=sc.t0 + 0.2)
    sc.lamp("lan", "HU LAN", "OIL: 35 DAYS", d=4.6, red=True)
    sc.L("System", "cheerful", "Hu Lan, thirty-five days! Back on schedule!", shot="wide")
    sc.L("Narrator", "heavy", "Thirty-five days. The day she died the first time. I'd fought the sea for my master and won her back her own funeral.", shot="ren")
    sc.sys("WARNING", ["THE TIDE IS TURNING", "Early!", "Please run!"], d=4.0, glitch=True)
    sc.L("Lan", "shout", "Run, brat! We can talk later!", shot="mcu")
    sc.end(0.0)

    fx = Fight("fight_tide", FLATS(tide=0.5),
               {"ren": C(900, weapon="broom", face=-1), "lan": C(1200, weapon="sword", face=-1), "cultist": C(1700, look="cultist", face=-1),
                "moshou": C(-600, look="moshou", weapon="none", face=1)},
               music=("battle_final", 0.6), amb="hall_flood", lead=0.1)
    fx.say("Narrator", "cold", "The Long Road was a mile of sand, and the sea was coming back across it like a man who'd forgotten his keys.", hold=False)
    fx.attack("cultist", "lan", "palm", "block", d=0.4, push=120)
    fx.phase("lan", "cultist", 8, seed=961, waves=False)
    fx.attack("lan", "cultist", "swing", "fall", d=0.45, push=200, power=2.2, color=P_RED)
    fx.guard(0.4)
    fx.cur = fx.say("Ren", "hard", "We won't make it. Not both of us.", hold=False) + 0.3
    t = fx.cur
    fx.mv("moshou", "walk", 2.0, x1=460)
    fx.cur = t + 2.0
    fx.say("MoShou", "quiet", "No. But all of you will. Good evening, little Lan. I'm awake.", hold=True, circle=0)
    fx.say("Lan", "broken", "Master? You're awake?", hold=True, circle=0)
    fx.say("MoShou", "quiet", "I lent the sea our years for twenty years, so it would only take us a little at a time. I called it keeping the lamps. It was only keeping the bill.", hold=True, circle=0)
    fx.say("MoShou", "quiet", "Tonight I'll pay it. All of it. In the right currency.", hold=True, circle=0)
    t = fx.cur
    fx.mv("moshou", "cast", 3.0, name="Keeper's Script: Keep the Lamp")
    fx.fx("aura", t, fx.pos["moshou"], who="moshou", c=P_AMBER, d=F(4.0), p=2.6)
    fx.camhint("wide", 3.0, at=t)
    fx.sfx("riser", 0.8, at=t)
    fx.cur = t + 3.0
    fx.end(0.0)

    sc = Talk("keeper", FLATS(tide=0.5), {"moshou": C(460, look="moshou", face=1), "ren": C(900, weapon="broom", face=-1), "lan": C(1200, weapon="sword", face=-1)},
              music=("lament", 0.55), amb="hall_flood", lead=0.0, narr=("wide", "ren"))
    sc.beat(4.0, "insert", what="keeper_script")
    sc.sfx("nova", 0.8, at=sc.cur - 2.0)
    sc.lamp("moshou", "MO SHOU", "OIL: 61 YEARS → 0", d=5.0, red=True)
    sc.L("MoShou", "quiet", "Sixty-one years. Every one of them borrowed from someone in that Hall. Give them back, sea. Oil is conserved.", shot="mcu")
    sc.L("MoShou", "quiet", "Keep the lamp, little Lan. You were always better at it.", shot="cu", to="lan")
    sc.act("moshou", "kneel")
    sc.beat(2.8, "cu", who="lan")
    sc.beat(2.4, "wide")
    sc.act("moshou", "dissolve")
    sc.sfx("snuff", 0.6)
    sc.beat(3.0, "two", who="ren", other="lan")
    sc.L("Narrator", "heavy", "He held the sea back with two words, for as long as it takes an old man to walk a mile. Then he sat down on the sand, and the tide came in over him very gently, as if it were sorry.", shot="ren")
    sc.end(0.5)

    # ═══ Dawn — the fourth dawn ═══
    cast = {"lan": C(560, weapon="sword"), "ren": C(820, weapon="broom"), "jun": C(320, s=0.9), "patriarch": C(1300, look="crane", face=-1),
            "feng": C(1560, look="feng", weapon="sword", face=-1)}
    sc = Talk("dawn", YARD("dawn", well=0.0), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "In the morning, every lamp in the Hall had a little more oil than it had the night before. Twenty years of payments, returned.", shot="wide")
    sc.lamp("jun", "LU JUN", "OIL: 2 YEARS 731 DAYS", d=4.6)
    sc.L("Jun", "proud", "Two years back! Ren! I'm rich again! On a Tuesday!", shot="mcu")
    sc.L("Patriarch", "cold", "The fourth dawn. Your Hall is lit.", shot="mcu")
    sc.act("patriarch", "read")
    sc.sfx("whoosh", 0.5)
    sc.L("Patriarch", "cold", "The petition is withdrawn. The writer is no longer with us. And the Alliance has a vacancy for a sworn brother. I'll be looking for Gao Wen.", shot="mcu", react=True)
    sc.L("Feng", "posh", "Father. You tore it up yourself.", shot="mcu")
    sc.L("Patriarch", "cold", "I said I would. Unlike some people, I keep my appointments. Even the ones I made with servants.", shot="cu")
    sc.L("Lan", "firm", "Mo Shou is entered in the Hall as Keeper. Not traitor. Keeper. Anyone who wants to argue can take it up with my sword.", shot="mcu")
    sc.end(0.4)

    # ═══ CLIFFHANGER — the operator ═══
    cast = {"ren": C(900, weapon="broom")}
    sc = Talk("cliff", {"kind": "moonwell", "view": "hall", "tod": "night", "out": 0.0}, cast, music=("cliff", 0.48), amb="interior_dusk", lead=1.2, narr=("ren", "wide"))
    sc.L("Narrator", "cold", "That night, I swept the Hall, and I asked the question I'd been not asking for fifteen years.", shot="wide")
    sc.L("Ren", "cold", "System. Who denied the trade?", shot="cu")
    sc.sys("SYSTEM", ["Denied by: OPERATOR.", "Operator: …", "We apologize for the—"], d=4.4, glitch=True)
    sc.L("System", "cheerful", "Denied by the operator! We apologize for the—", shot="wide")
    sc.L("Ren", "hard", "No. No more apologies. Who is the operator?", shot="cu")
    sc.sfx("glitch", 0.9)
    sc.sys("OPERATOR", ["HU LAN", "First life.", "OIL: 0 DAYS"], d=6.0, glitch=True)
    sc.beat(2.2, "cu", who="ren")
    sc.L("SystemLan", "glitch_soft", "Chin up, brat. You weren't supposed to find out until the end.", shot="wide")
    sc.L("Narrator", "heavy", "In my first life, my master died an hour before she told me to keep my chin up. I had always thought I'd imagined it.", shot="ren")
    sc.L("Narrator", "heavy", "I hadn't. She'd spent the last drop of her oil on one sentence. And fifteen years later, when I went back, she'd come with me.", shot="ren")
    sc.L("Lan", "firm", "Brat? Who are you talking to?", shot="wide")
    sc.L("Ren", "quiet", "Nobody, Master.", shot="cu")
    sc.L("SystemLan", "glitch_soft", "You're lying. Good. Keep it that way.", shot="wide")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1)},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "Two Hu Lans, Keeper. One with thirty-five days. One with none. I wonder which one I should be talking to.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "Oil is conserved. Ask your System what she's running on.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The Operator"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "One Keeper with thirty-five days. One with none. And a System that was never a system.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The Operator. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep9")
