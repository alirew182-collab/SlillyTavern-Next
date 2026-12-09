#!/usr/bin/env python3
"""Episode 7 — "Nine Peaks: Finals" — the director script.

    python3 tools/ep7.py && python3 tools/make_audio.py tools/cues/ep7.json

Story spine (every fight moves the plot):
  hook      the Kindle debt comes due — charged to "whoever's left": Jun's lamp drops to 9 days
  quest     the only clause that forgives a sect's debts: Heaven's Pardon, for the champion
  fight 1   cultists come for the sleeping Ah-Mei (skirmish)
  fight 2   Jun spends one of his nine days in the ring against Feng (skirmish)
  fight 3   Qiao Bai, fed black water by Elder Gao, comes for revenge — and is scheduled himself (medium)
  midpoint  the champion lights Heaven's Lantern: winning IS the harvest. Losing kills Jun.
  fight 4   the final: Ren vs Feng, an honest fight between two people who both refuse to lose (medium)
  fight 5   the ceremony: Gao is the Tide Lord of the Drowned Moon; Su audits him (finale)
  cliff     Year 23 was Su Qinghe. The debt is forgiven — by moving it onto Ren: 41 days.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep7")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch"})
QI["gao"] = "#5fd6e8"


def episode():
    # ═══ COLD OPEN — the infirmary courtyard, the night after the Rite ═══
    sc = Talk("hook_open", {"kind": "courtyard", "tod": "night"},
              {"ahmei": C(700, pose="sleep", s=0.7), "jun": C(980, pose="sit"), "ren": C(1300, weapon="broom", face=-1)},
              music=("tension", 0.42), amb="night_calm", lead=2.0, narr=("drift", "ren", "wide"))
    sc.sfx("wind", 0.4, at=sc.t0)
    sc.L("Narrator", "cold", "The night after the Lantern Rite, nobody in Moonwell slept. We just took turns pretending.", shot="wide")
    sc.L("Jun", "quiet", "She's still warm. That's good, right? Warm is good.", shot="mcu")
    sc.L("Ren", "quiet", "Warm is good.", shot="cu")
    sc.sfx("drip", 0.8)
    sc.beat(1.0, "cu", who="ren")
    sc.sfx("drip", 0.9)
    sc.L("Narrator", "cold", "It hadn't rained in a week.", shot="insert:wet_prints")
    sc.act("ren", "turn", face=1)
    sc.L("Cultist", "whisper", "The child was entered into the schedule, Keeper. Schedules are kept.", shot="wide")
    sc.L("Ren", "cold", "Jun. Ducks.", shot="cu")
    sc.L("Jun", "fast", "Already holding them.", shot="mcu")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): two Undertow cultists come for Ah-Mei ──
    fx = Fight("hook_fight", {"kind": "courtyard", "tod": "night"},
               {"ahmei": C(260, fighter=False, pose="sleep", s=0.7), "jun": C(560, weapon="none"), "cultist2": C(860, look="cultist", face=-1),
                "ren": C(1160, weapon="broom"), "cultist": C(1500, look="cultist", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.3)
    fx.guard(0.6)
    fx.attack("cultist", "ren", "palm", "dodge", d=0.45, push=110)
    fx.attack("cultist", "ren", "swing", "block", d=0.4)
    fx.trade("ren", "cultist", n=6, d=0.28)
    fx.attack("cultist2", "jun", "palm", "dodge", d=0.45, push=110, close=False)
    fx.say("Jun", "panic", "Why is he wet? Why are they always wet?", hold=False)
    fx.phase("ren", "cultist", 9, seed=101, aerial=False)
    fx.attack("cultist2", "jun", "swing", "dodge", d=0.4, push=120, close=False)
    fx.attack("jun", "cultist2", "palm", "block", d=0.4)
    fx.phase("cultist2", "jun", 6, seed=103, waves=False, aerial=False)
    fx.say("Jun", "fast", "Hey! This one bites!", hold=False)
    fx.wave("cultist", "ren", "dodge", charge=0.45, travel=0.35, kind="whipwave")
    fx.say("Narrator", "cold", "Black Undertow. Last night they had lost a child to me. They had come to collect.", hold=False)
    fx.phase("cultist", "ren", 7, seed=102, waves=False)
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=80, power=1.8, name="Broom Form: Sweeping")
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["cultist2"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.sfx("thunder", 0.8, at=t + 1.15)
    fx.fx("blast", t + 1.1, fx.pos["cultist2"], c="#fff27a", p=1.6)
    fx.mv("cultist2", "fall", 1.0, at=t + 1.1, x1=fx.pos["cultist2"] + 260)
    fx.cur = t + 1.9
    fx.say("Jun", "proud", "Duck!", hold=False)
    fx.attack("ren", "cultist", "thrust", "fall", d=0.45, push=90, power=2.0)
    fx.guard(0.7)
    fx.end(0.1)

    sc = Talk("hook_after", {"kind": "courtyard", "tod": "night"},
              {"jun": C(600), "ren": C(960, weapon="broom"), "cultist": C(1320, look="cultist", face=-1, pose="kneel")},
              music=("mystery", 0.45), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Cultist", "whisper", "You think you won something last night, Keeper?", shot="mcu")
    sc.L("Cultist", "whisper", "You borrowed three thousand flames. Read your bill.", shot="mcu")
    sc.act("cultist", "dissolve")
    sc.sfx("bubble", 0.8)
    sc.sfx("water_whip", 0.4)
    sc.beat(1.4, "wide")
    sc.sys("INVOICE", ["KINDLE · 3,000 lantern-flames", "Interest: applied.", "Charged to: your household."], d=5.6, glitch=True)
    sc.L("System", "cheerful", "Invoice! Kindle, three thousand lantern flames, with interest. Charged to your household. Thank you for your business!", shot="insert:invoice")
    sc.L("Ren", "hard", "My household.", shot="cu")
    sc.L("Narrator", "heavy", "Su Qinghe had asked me who pays borrowed flame back. I'd said, whoever's left.", shot="ren")
    sc.act("ren", "turn", face=-1)
    sc.lamp("jun", "LU JUN", "OIL: 9 DAYS", d=5.0, red=True)
    sc.beat(1.8, "mcu", who="jun")
    sc.L("Narrator", "heavy", "Seven hundred and thirty-one days. Last night. Nine, this morning.", shot="cu", to="jun")
    sc.L("Jun", "quiet", "Ren? You're making the coffin face again.", shot="mcu")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 7 · Nine Peaks: Finals"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ DAWN — the System's quest, the only clause that forgives ═══
    sc = Talk("quests", {"kind": "arena", "tod": "dawn", "view": "plaza"}, {"ren": C(960, weapon="broom")}, music=("system", 0.42), amb="arena_wind", lead=1.0,
              narr=("ren", "wide"))
    sc.sys("GOOD MORNING, KEEPER!", ["Outstanding balance:", "3,000 flames + interest.", "Due: the final bell."], d=4.8)
    sc.L("System", "cheerful", "Good morning, Keeper! Your balance is due at the final bell. Collection will be automatic!", shot="mcu")
    sc.L("Ren", "cold", "Collected from whom?", shot="cu")
    sc.L("System", "cheerful", "From your household, in order of remaining oil. Lowest first! It's only fair.", shot="mcu")
    sc.L("Narrator", "cold", "Lowest first. Jun had nine days. Ah-Mei had none to give. The Lamp had already done the arithmetic.", shot="wide")
    sc.sys("MAIN QUEST", ["Become champion of the Nine Peaks.", "Reward: HEAVEN'S PARDON", "All debts of the champion's sect forgiven."], d=6.0)
    sc.L("System", "cheerful", "Main quest updated! Become champion. Reward: Heaven's Pardon. All debts of the champion's sect, forgiven!", shot="cu")
    sc.L("Ren", "quiet", "All of them?", shot="cu")
    sc.L("System", "cheerful", "That's what it says!", shot="wide")
    sc.L("Narrator", "cold", "In fifteen years, I had never once heard the Lamp say that's what it says. It always knew exactly what it said.", shot="ren")
    sc.end(0.4)

    # ═══ The Ledger desk — Su confirms the clause; Gao passes, dry-footed ═══
    cast = {"ren": C(780, weapon="broom"), "suqing": C(1180, face=-1, pose="desk"), "gao": C(2300, look="judge", face=-1)}
    sc = Talk("ledger_morning", {"kind": "arena", "tod": "morning", "view": "desk"}, cast, music=("mystery", 0.38), amb="arena_wind", lead=1.6, narr=("ren", "wide"))
    sc.sfx("bead_click", 0.6, at=sc.t0 + 0.3)
    sc.L("SuQing", "cold", "You look terrible, Keeper. Congratulations on the finals.", shot="mcu")
    sc.L("Ren", "cold", "Heaven's Pardon. Is it real?", shot="cu")
    sc.act("suqing", "ledger")
    sc.L("SuQing", "cold", "The Jubilee clause. Older than the Alliance. The sect that takes the final bell has every debt struck from the Ledger. Every one.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Even debts of flame?", shot="cu")
    sc.L("SuQing", "quiet", "Including those.", shot="cu")
    sc.L("Ren", "cold", "Then why is nobody fighting for it? Every sect on this mountain owes you money.", shot="two")
    sc.L("SuQing", "cold", "Because in three hundred years, no champion has ever collected. They light Heaven's Lantern at the closing ceremony. And then they are very, very honored.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Honored in what way?", shot="cu")
    sc.L("SuQing", "smug", "The Ledger charges for answers, Keeper. You can't afford that one.", shot="cu")
    sc.L("Ren", "quiet", "Last night you said I'd said something before. Last time. What last time?", shot="mcu")
    sc.L("SuQing", "quiet", "You really can't afford that one.", shot="cu")
    sc.act("gao", "walk", x=1560)
    sc.sfx("footsteps", 0.4)
    sc.L("Gao", "velvet", "Miss Su. Young Keeper. A fine morning for a final.", shot="mcu")
    sc.act("suqing", "tea")
    sc.sfx("teapot", 0.5)
    sc.L("SuQing", "cold", "Some tea, Elder?", shot="two", to="gao")
    sc.act("gao", "beads")
    sc.L("Gao", "velvet", "Never on duty. Water disagrees with me.", shot="mcu")
    sc.L("Narrator", "cold", "He walked away across the dust of the plaza. I watched his feet. Everyone else left footprints.", shot="insert:wet_prints")
    sc.L("Narrator", "cold", "He left puddles.", shot="cu", to="gao")
    sc.end(0.4)

    # ═══ Jun finds out ═══
    cast = {"jun": C(760), "ren": C(1080, weapon="broom", face=-1), "lan": C(1500, face=-1)}
    sc = Talk("jun_knows", {"kind": "arena", "tod": "morning", "view": "stands"}, cast, music=("family", 0.42), amb="arena_wind", lead=1.0, narr=("ren", "wide"))
    sc.L("Jun", "warm", "So. How many?", shot="mcu")
    sc.L("Ren", "quiet", "How many what?", shot="cu")
    sc.L("Jun", "quiet", "You've been looking at my head all morning like there's a number on it. How many days?", shot="mcu", react=True)
    sc.beat(1.4, "cu", who="ren")
    sc.L("Ren", "quiet", "Nine.", shot="cu")
    sc.beat(1.2, "cu", who="jun")
    sc.act("jun", "laugh")
    sc.L("Jun", "warm", "Nine! That's loads. You can do a lot in nine days. I once learned to juggle in three.", shot="mcu")
    sc.L("Ren", "hard", "It's my debt, Jun. I borrowed the flame. It came out of you.", shot="cu")
    sc.act("jun", "idle")
    sc.L("Jun", "quiet", "Ah-Mei is asleep and warm because you borrowed it. I'd have lent it. You just didn't ask first. That's rude, but it's not a crime.", shot="mcu", react=True)
    sc.act("lan", "walk", x=1300)
    sc.L("Lan", "firm", "Jun is fighting the Iron Crane boy in the third ring at the second bell.", shot="mcu")
    sc.L("Ren", "hard", "Withdraw him.", shot="cu", to="lan")
    sc.L("Jun", "firm", "Nope. Not happening.", shot="mcu")
    sc.L("Jun", "warm", "If I've got nine days, I'm spending one of them in the ring. With the ducks. You promised you'd tell it right.", shot="cu", react=True)
    sc.L("Lan", "warm", "You heard him, brat. He's a Moonwell disciple. He doesn't need your permission to be brave. Only mine.", shot="two", to="ren")
    sc.end(0.5)

    # ── FIGHT 2 (skirmish): Lu Jun vs Feng Tai ──
    fx = Fight("fight_jun", {"kind": "arena", "tod": "day", "view": "ring"},
               {"jun": C(740, weapon="none", face=1), "feng": C(1220, look="feng", weapon="none", face=-1)},
               music=("journey", 0.58), amb="arena_wind", lead=0.3)
    fx.sfx("crowd_roar", 0.5, at=fx.t0)
    fx.say("Announcer", "shout", "Quarterfinal! Iron Crane's Feng Tai, against Moonwell's Lu Jun! The duck man returns!", hold=True, circle=10)
    fx.say("Feng", "posh", "I don't throw matches, Lu Jun.", hold=True)
    fx.say("Jun", "fast", "Good. I'd hate to win by charity. I want to win by ducks.", hold=True)
    fx.attack("feng", "jun", "palm", "dodge", d=0.45, push=140)
    fx.attack("jun", "feng", "palm", "block", d=0.4)
    fx.phase("feng", "jun", 12, seed=201, waves=False)
    fx.say("Jun", "shout", "Nine Heavens Thunder Talisman!", hold=False)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["feng"], d=F(0.8), c=QI["jun"])
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.mv("feng", "jump", 0.9, at=t + 0.6, x1=fx.pos["feng"] + 60, h=360)
    fx.fx("wings", t + 0.6, fx.pos["feng"], c=QI["feng"], d=F(1.2))
    fx.sfx("wind_burst", 0.8, at=t + 0.6)
    fx.fx("blast", t + 1.1, fx.pos["feng"] + 40, c="#fff27a", p=1.4)
    fx.sfx("thunder", 0.7, at=t + 1.12)
    fx.cur = t + 1.6
    fx.say("Feng", "posh", "Cranes fly, Lu Jun.", hold=True)
    fx.say("Jun", "fast", "Ducks also fly! That was the whole point of ducks!", hold=True)
    fx.phase("jun", "feng", 10, seed=202, waves=False)
    fx.attack("feng", "jun", "palm", "heavy", d=0.45, push=90, power=1.8, name="Iron Crane Palm")
    fx.attack("feng", "jun", "sweep", "fall", d=0.5, push=70, power=1.8)
    fx.guard(1.0)
    fx.say("Announcer", "shout", "Lu Jun is down! The Iron Crane advances!", hold=True)
    fx.end(0.2)

    sc = Talk("jun_after", {"kind": "arena", "tod": "day", "view": "ring"},
              {"jun": C(860, pose="sit"), "feng": C(1160, look="feng", face=-1), "ren": C(300, face=1, s=0.85)},
              music=("family", 0.42), amb="arena_wind", lead=0.6, narr=("wide", "ren"))
    sc.act("feng", "bow")
    sc.L("Feng", "posh", "Lu Jun of Moonwell. Your third talisman was a feint. Nobody has feinted me with a duck before.", shot="mcu")
    sc.L("Jun", "warm", "Will you remember the name?", shot="mcu")
    sc.L("Feng", "quiet", "I'll remember the name.", shot="cu")
    sc.L("Narrator", "heavy", "He didn't know why that mattered. I did. In my first life, nobody remembered it at all.", shot="ren")
    sc.end(0.4)

    # ═══ Qiao Bai and the black pill ═══
    cast = {"qiao": C(900, look="qiao", weapon="spear"), "gao": C(1300, look="judge", face=-1)}
    sc = Talk("pill", {"kind": "arena", "tod": "day", "view": "stands"}, cast, music=("villain", 0.42), amb="arena_wind", lead=1.0, narr=("wide",))
    sc.L("Gao", "velvet", "They're still chanting it, you know. In the lodging houses. Mop. Mop.", shot="mcu")
    sc.L("QiaoBai", "furious", "I didn't come to be laughed at, Elder.", shot="mcu")
    sc.L("Gao", "velvet", "No. You came to be remembered. Heaven pays well for the humiliated, young master. They burn so brightly.", shot="mcu", react=True)
    sc.act("gao", "palm")
    sc.L("Gao", "velvet", "One drop. Before the semifinal. The Azure Sea, as it was meant to be.", shot="insert:black_pill")
    sc.act("qiao", "take_boat")
    sc.beat(1.6, "cu", who="qiao")
    sc.L("Narrator", "cold", "I didn't see this. Yin Yu did. She told me later, and charged me for it.", shot="wide")
    sc.end(0.4)

    # ── FIGHT 3 (medium): semifinal, Ren vs Qiao Bai on black water ──
    fx = Fight("fight_qiao", {"kind": "arena", "tod": "noon", "view": "ring"},
               {"ren": C(700, weapon="broom", face=1), "qiao": C(1260, look="qiao_dark", weapon="spear", face=-1)},
               music=("battle", 0.6), amb="arena_wind", lead=0.3)
    fx.sfx("crowd_roar", 0.6, at=fx.t0)
    fx.camhint("wide", 2.6)
    fx.say("Announcer", "shout", "Semifinal! Moonwell's Bai Ren, against Azure Tide's Qiao Bai! The mop, against the sea!", hold=True, circle=10)
    fx.sfx("crowd_laugh", 0.5)
    fx.say("QiaoBai", "cold", "Nobody's laughing after today, frog.", hold=True)
    t = fx.cur
    fx.fx("aura", t, fx.pos["qiao"], who="qiao", c="#3fb8a8", d=F(1.6), p=1.6)
    fx.sfx("low_drone", 0.6, at=t)
    fx.mv("qiao", "cast", 1.4)
    fx.cur = t + 1.6
    fx.sys("WARNING", ["Foreign qi detected:", "BLACK UNDERTOW", "Source: someone's lamp. Not his."], d=4.6, glitch=True)
    fx.say("System", "cheerful", "Warning! Foreign qi detected. Black Undertow. Source: somebody's lamp. Not his!", hold=True, circle=0)
    fx.say("QiaoBai", "roar", "Drowned Tide. First Wave!", hold=False)
    fx.cur += 0.8
    fx.attack("qiao", "ren", "thrust", "block", d=0.4, push=160, power=1.6, name="Drowned Tide")
    fx.attack("qiao", "ren", "thrust", "block", d=0.36, push=140, power=1.5)
    fx.attack("qiao", "ren", "swing", "hit", d=0.4, push=110, power=1.6)
    fx.say("Narrator", "cold", "Yesterday he was quick. Today he was quick and heavy, and the weight wasn't his. Every blow smelled of low tide.", hold=False)
    fx.trade("qiao", "ren", n=8, d=0.27)
    fx.phase("qiao", "ren", 18, seed=301)
    fx.say("Ren", "cold", "Who gave it to you?", hold=True)
    fx.say("QiaoBai", "furious", "Someone who keeps his promises! Unlike Heaven!", hold=True)
    fx.phase("qiao", "ren", 14, seed=302)
    fx.wave("qiao", "ren", "block", name="Second Wave", charge=0.5, travel=0.35, power=1.8, color="#3fb8a8", kind="whipwave")
    fx.wave("qiao", "ren", "dodge", name="Third Wave", charge=0.45, travel=0.32, power=1.8, color="#3fb8a8", kind="whipwave")
    fx.phase("ren", "qiao", 16, seed=303)
    fx.attack("qiao", "ren", "thrust", "fall", d=0.45, push=90, power=2.0)
    fx.guard(0.9)
    fx.say("Jun", "shout", "Ren! His lamp! Look at his lamp!", hold=False)
    fx.lamp("qiao", "QIAO BAI", "ASCENSION: TODAY", d=5.0, red=True)
    fx.rise("ren", d=1.0)
    fx.say("Narrator", "heavy", "Ascension, today. The Elder hadn't given him strength. He'd fattened him. Humiliation, rage, black water. Heaven pays well for the ones who burn bright.", hold=True, circle=0)
    fx.say("Ren", "hard", "Qiao Bai. Stop. You're burning your own lamp.", hold=True)
    fx.say("QiaoBai", "roar", "Let it burn! As long as you burn first!", hold=True)
    fx.phase("qiao", "ren", 18, seed=304, aerial=True)
    fx.say("Narrator", "cold", "In my first life, he died at the quarterfinals of a fever no physician could name. I'd thought it was luck. It was a schedule.", hold=False)
    fx.phase("ren", "qiao", 12, seed=305)
    fx.say("QiaoBai", "roar", "Ninth Wave. Drowned Moon Dragon!", hold=True)
    t = fx.cur
    fx.mv("qiao", "cast", 2.4, name="Drowned Moon Dragon")
    fx.fx("aura", t, fx.pos["qiao"], who="qiao", c="#3fb8a8", d=F(6.0), p=2.4)
    fx.fx("dragon", t + 0.6, fx.pos["qiao"], c="#3fb8a8", d=F(5.2), tx=fx.pos["ren"])
    fx.camhint("wide", 2.4, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.sfx("low_drone", 0.6, at=t)
    fx.mv("ren", "guard", 2.4, at=t)
    fx.cur = t + 2.4
    fx.sys("TECHNIQUE DETECTED", ["DROWNED MOON DRAGON", "Wick located: inside the user.", "Snuffing it may hurt him."], d=4.8)
    fx.say("System", "cheerful", "Wick located! It's inside the user. Snuffing it may hurt him. Proceed?", hold=True, circle=0)
    fx.say("Ren", "cold", "It's going to hurt him either way.", hold=True, circle=0)
    fx.snuff("ren", "qiao", d=2.6, name="Snuff")
    fx.fx("rain", fx.cur - 0.6, 960, d=F(3.6), c="#3fb8a8")
    fx.say("Ren", "cold", "Broom Form.", hold=False)
    fx.cur += 0.3
    fx.say("Ren", "cold", "Wringing.", hold=False)
    fx.cur += 0.3
    fx.flurry("ren", "qiao", n=5, res=("hit", "hit", "block", "hit", "hit"), d=0.22, kinds=("swing", "swing2", "thrust"))
    fx.attack("ren", "qiao", "palm", "heavy", d=0.45, push=70, power=2.2, color="#ffd08a", name="Broom Form: Wringing")
    fx.fx("splash", fx.cur, fx.pos["qiao"], y=-300, c="#3fb8a8")
    fx.sfx("bubble", 0.9)
    fx.attack("ren", "qiao", "sweep", "fall", d=0.5, push=150, power=1.8)
    fx.mv("qiao", "slide", 1.2, x1=fx.pos["qiao"] + 600)
    fx.camhint("track", 1.4, who="qiao")
    fx.cur += 1.4
    fx.sfx("crowd_roar", 0.8)
    fx.lamp("qiao", "QIAO BAI", "OIL: 41 YEARS", d=4.2)
    fx.say("Announcer", "shout", "Out of the ring! Moonwell's Bai Ren goes to the final!", hold=True)
    fx.end(0.3)

    sc = Talk("qiao_after", {"kind": "arena", "tod": "noon", "view": "ring"},
              {"qiao": C(900, look="qiao", pose="kneel"), "ren": C(1240, weapon="broom", face=-1)},
              music=("lament", 0.42), amb="arena_wind", lead=0.8, narr=("wide", "ren"))
    sc.L("QiaoBai", "quiet", "You could have let it eat me. Nobody would have blamed you. Half of them would have cheered.", shot="mcu")
    sc.L("Ren", "quiet", "Last time, nobody saved you. I didn't even know there was anything to save you from.", shot="cu")
    sc.L("QiaoBai", "quiet", "Last time?", shot="cu")
    sc.L("Ren", "cold", "Who gave you the water?", shot="cu")
    sc.L("QiaoBai", "quiet", "Elder Gao. He said the champion's flame belongs to Heaven. He said I'd be remembered.", shot="mcu", react=True)
    sc.L("QiaoBai", "cold", "And he's meeting the Iron Crane Patriarch on the judges' balcony. Right now. I was supposed to bring him your head.", shot="mcu")
    sc.L("Ren", "cold", "Go home, Qiao Bai. Bring your spear.", shot="two")
    sc.end(0.3)

    # ═══ MIDPOINT — the judges' balcony: what the champion really is ═══
    cast = {"gao": C(760, look="judge"), "patriarch": C(1220, look="crane", face=-1)}
    sc = Talk("balcony", {"kind": "courtyard", "tod": "night", "view": "balcony"}, cast, music=("villain", 0.46), amb="night_calm", lead=1.6, narr=("wide",))
    sc.L("Narrator", "cold", "I didn't go to the balcony. I went under it.", shot="wide")
    sc.L("Patriarch", "cold", "Your semifinal was a disaster, Gao. The Azure boy was supposed to win.", shot="mcu")
    sc.act("gao", "beads")
    sc.L("Gao", "velvet", "And instead the Moonwell boy will face your son in the final. Either way, Patriarch, a champion is crowned. Either way, the Lantern is lit.", shot="mcu", react=True)
    sc.L("Patriarch", "cold", "Explain it again. Plainly. I'm paying for plain.", shot="mcu")
    sc.L("Gao", "velvet", "Every lantern sent up last night carries a thread back down to the household that lit it. Three thousand threads. Three thousand families.", shot="insert:moon_thread")
    sc.L("Gao", "velvet", "The champion lights Heaven's Lantern with his own flame. One flame, to open every thread at once. The champion is not the winner, Patriarch. He is the wick.", shot="mcu", react=True)
    sc.L("Patriarch", "quiet", "And the champion himself?", shot="cu")
    sc.L("Gao", "velvet", "Champions are always remembered.", shot="cu")
    sc.L("Patriarch", "cold", "If my son wins, I lose a son. If the Moonwell boy wins, I lose nothing.", shot="mcu")
    sc.L("Gao", "velvet", "Then pray for Moonwell. Heaven keeps the schedule.", shot="mcu")
    sc.beat(1.6, "insert", what="beads")
    sc.L("Narrator", "heavy", "So there it was. If I lost the final, the Lamp collected Jun. If I won it, I lit the harvest of three thousand families with my own hand.", shot="wide")
    sc.L("Narrator", "heavy", "Heaven's Pardon. Every debt forgiven. Of course it was. Nobody would be left to owe anything.", shot="wide")
    sc.end(0.4)

    # ═══ Feng comes to Ren ═══
    cast = {"ren": C(900, weapon="broom"), "feng": C(1320, look="feng", face=-1)}
    sc = Talk("feng_pact", {"kind": "arena", "tod": "day", "view": "plaza"}, cast, music=("tension", 0.4), amb="arena_wind", lead=1.0, narr=("ren", "wide"))
    sc.L("Feng", "cold", "You were under the balcony. I was on the roof. My father has never once looked up.", shot="mcu")
    sc.L("Ren", "cold", "Then you heard what he said.", shot="cu")
    sc.L("Feng", "quiet", "If I lose, I lose nothing. If you win, you light it. If I win, he gets to mourn me in public. He'll be very good at it.", shot="mcu", react=True)
    sc.L("Ren", "cold", "I can't lose the final. The Lamp collects Jun at the bell.", shot="cu")
    sc.L("Feng", "cold", "And I won't throw it. I told your duck man so. I don't throw matches.", shot="mcu")
    sc.L("Ren", "quiet", "Good.", shot="cu")
    sc.L("Feng", "posh", "Good?", shot="cu")
    sc.L("Ren", "cold", "If I can't beat you honestly, I can't beat him at all. Fight me with everything. Whoever wins doesn't light the Lantern.", shot="two")
    sc.L("Feng", "posh", "And when the Elder insists?", shot="mcu")
    sc.L("Ren", "cold", "Then he'll have to light it himself. And everybody will see whose hands are wet.", shot="cu")
    sc.L("Feng", "posh", "Bai Ren. You are the most irritating person I have ever owed my life to. Twice now.", shot="mcu")
    sc.end(0.4)

    # ═══ WORDLESS — the living who died: Lan ═══
    sc = Talk("wordless", {"kind": "arena", "tod": "dusk", "view": "stands"},
              {"ahmei": C(800, pose="sit"), "lan": C(1040, pose="sit", face=-1), "jun": C(600, pose="sit"), "ren": C(1500, face=-1)},
              music=("lament", 0.55), amb="arena_dusk", lead=0.0)
    sc.beat(4.0, "wide")
    sc.act("lan", "tea")
    sc.sfx("teapot", 0.4)
    sc.beat(3.4, "two", who="lan", other="ahmei")
    sc.act("ahmei", "tea")
    sc.beat(3.2, "two", who="ahmei", other="lan")
    sc.act("jun", "boat_head")
    sc.beat(3.0, "mcu", who="jun")
    sc.beat(3.4, "cu", who="ren")
    sc.lamp("lan", "HU LAN", "OIL: STEADY", d=4.0)
    sc.beat(2.6, "mcu", who="lan")
    sc.beat(3.0, "insert", what="hall_lamp")
    sc.sfx("snuff", 0.45, at=sc.cur - 0.9)
    sc.beat(3.0, "cu", who="ren")
    sc.act("lan", "idle")
    sc.act("ren", "walk", x=1260)
    sc.beat(2.8, "two", who="ren", other="lan")
    sc.act("lan", "tea")
    sc.beat(3.0, "two", who="lan", other="ren")
    sc.act("ren", "smile")
    sc.beat(3.0, "cu", who="ren")
    sc.act("ahmei", "boat")
    sc.beat(3.4, "insert", what="paper_boat")
    sc.beat(3.6, "wide")
    sc.end(0.5)

    cast = {"lan": C(820, pose="sit"), "ren": C(1120, pose="sit", face=-1)}
    sc = Talk("lan_ren", {"kind": "arena", "tod": "dusk", "view": "stands"}, cast, music=("family", 0.4), amb="arena_dusk", lead=1.0, narr=("ren", "wide"))
    sc.L("Lan", "warm", "You're looking at me like I'm a memory again. I'm sitting right here, eating rice crackers. Loudly.", shot="mcu")
    sc.L("Ren", "quiet", "Master. If I win tonight, they want me to light the Lantern. If I lose, Jun pays my debt.", shot="cu", react=True)
    sc.L("Lan", "firm", "And you're going to find a third door.", shot="mcu")
    sc.L("Ren", "quiet", "I don't know if there is one.", shot="cu")
    sc.L("Lan", "warm", "There always is. It's usually small, and on fire, and you hate it. Go through it anyway.", shot="mcu", react=True)
    sc.L("Lan", "firm", "And Ren. Whatever you lost last night. Year whatever. If it mattered, it'll come back to find you. The things that matter are very rude like that.", shot="two")
    sc.end(0.5)

    # ═══ Yin Yu decides ═══
    cast = {"ren": C(900, weapon="broom"), "yinyu": C(1400, look="yinyu", face=-1, pose="wall")}
    sc = Talk("yinyu", {"kind": "arena", "tod": "dusk", "view": "plaza"}, cast, music=("mystery", 0.4), amb="arena_dusk", lead=0.8, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Keeper. You owe me for the balcony. And for the pill. I'll put it on your tab. Everyone's putting things on your tab today.", shot="mcu")
    sc.L("Ren", "cold", "Last night you said you hadn't decided.", shot="cu")
    sc.L("YinYu", "quiet", "I've decided.", shot="cu")
    sc.act("yinyu", "point")
    sc.L("YinYu", "quiet", "Gao Wen drowned in the Black Sea forty years ago. His body was never found. Something wearing him came home a month later, and the Alliance made it an Elder.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Something.", shot="cu")
    sc.L("YinYu", "quiet", "You've met it. Year twenty-three. On an altar, under the moon. You won. That's why it asked the Lamp for that year, of all of them.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Asked the Lamp?", shot="cu")
    sc.L("YinYu", "amused", "Who do you think set the price, Keeper? One year of Memory Oil. Not any year. That one.", shot="mcu")
    sc.lamp("yinyu", "YIN YU", "OIL: —", d=3.6)
    sc.L("Narrator", "cold", "I had paid the price without asking what it bought. The Lamp hadn't just taken a year. It had sold it.", shot="ren")
    sc.end(0.4)

    # ═══ The smart villain makes an offer ═══
    cast = {"ren": C(820, weapon="broom"), "gao": C(1260, look="judge", face=-1)}
    sc = Talk("gao_offer", {"kind": "arena", "tod": "dusk", "view": "stands"}, cast, music=("villain_light", 0.42), amb="arena_dusk", lead=1.0, narr=("ren", "wide"))
    sc.act("gao", "beads")
    sc.L("Gao", "velvet", "Young Keeper. A word before the bell. Between two men who keep schedules.", shot="mcu")
    sc.L("Ren", "cold", "I sweep floors, Elder.", shot="cu")
    sc.L("Gao", "velvet", "Lose the final. Gracefully. And I will see that the Lu boy's debt is quietly misplaced. The Ledger loses things for me, now and then.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And if I win?", shot="cu")
    sc.L("Gao", "velvet", "Then you'll light the Lantern, and I'll misplace three thousand families instead. You see? I am not asking you to do anything terrible. Only to choose which terrible thing.", shot="mcu", react=True)
    sc.L("Ren", "cold", "You'd let Jun go. Just like that.", shot="cu")
    sc.L("Gao", "velvet", "Nine days of a boy who throws ducks? I've eaten better. I want the champion's flame, Keeper. Win or lose, I always get a champion.", shot="two")
    sc.L("Narrator", "cold", "He wasn't lying. That was the worst part. Every road in his offer ended in his mouth.", shot="ren")
    sc.L("Ren", "cold", "Then I'll take the road you didn't build.", shot="cu")
    sc.L("Gao", "velvet", "There isn't one.", shot="mcu")
    sc.L("Ren", "cold", "There wasn't one last time either.", shot="cu")
    sc.end(0.4)

    # ── FIGHT 4 (medium): the final — Ren vs Feng Tai, sunset ──
    fx = Fight("fight_final", {"kind": "arena", "tod": "dusk", "view": "ring"},
               {"ren": C(700, weapon="broom", face=1), "feng": C(1260, look="feng", weapon="none", face=-1)},
               music=("battle_final", 0.6), amb="arena_dusk", lead=0.3)
    fx.sfx("crowd_roar", 0.8, at=fx.t0)
    fx.camhint("wide", 2.8)
    fx.say("Announcer", "shout", "The final of the Nine Peaks! The Iron Crane, against the broom! Nine thousand people! One bell!", hold=True, circle=10)
    fx.say("Feng", "posh", "Everything, Bai Ren.", hold=True)
    fx.say("Ren", "cold", "Everything.", hold=True)
    fx.attack("feng", "ren", "palm", "block", d=0.4, push=130, power=1.6, name="Iron Crane Palm")
    fx.attack("ren", "feng", "swing", "dodge", d=0.36, push=140)
    fx.trade("feng", "ren", n=8, d=0.26)
    fx.phase("feng", "ren", 20, seed=401)
    fx.say("Narrator", "cold", "Feng Tai fought the way he talked. Precise, a little contemptuous, and kinder than he wanted anyone to notice.", hold=False)
    fx.phase("ren", "feng", 18, seed=402)
    t = fx.cur
    fx.fx("wings", t, fx.pos["feng"], c=QI["feng"], d=F(1.6))
    fx.sfx("wind_burst", 0.8, at=t)
    fx.jump("feng", fx.pos["ren"] + 120, h=420, d=0.9)
    fx.attack("feng", "ren", "palm", "heavy", d=0.45, push=100, power=2.0, close=False, name="Crane Descends")
    fx.guard(0.7)
    fx.say("Feng", "cold", "You're holding back. I can tell. Don't insult me in front of my father.", hold=True)
    fx.say("Ren", "cold", "I'm saving something for after.", hold=True)
    fx.say("Feng", "posh", "There is no after if you lose!", hold=True)
    fx.phase("feng", "ren", 16, seed=403)
    fx.lock("ren", "feng", d=1.6)
    fx.phase("ren", "feng", 14, seed=404)
    fx.say("Lan", "shout", "Left shoulder, brat!", hold=False)
    fx.phase("feng", "ren", 8, seed=405)
    fx.say("Patriarch", "cold", "Feng Tai! Finish it! You are an Iron Crane!", hold=False)
    fx.phase("ren", "feng", 12, seed=406)
    fx.say("Feng", "cold", "I know what I am, Father. I just heard what you are.", hold=True)
    fx.say("Narrator", "cold", "I had one technique I had never used in front of anyone. In my first life I learned it from a woman I couldn't remember. I only knew her hands.", hold=False)
    fx.guard(0.8)
    fx.say("Ren", "cold", "Broom Form. Last Leaf.", hold=True, circle=0)
    t = fx.cur
    fx.mv("ren", "cast", 0.8, name="Broom Form: Last Leaf")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c="#ffe2a0", d=F(1.2), p=1.6)
    fx.sfx("riser", 0.6, at=t)
    fx.cur = t + 0.8
    fx.attack("ren", "feng", "sweep", "hit", d=0.28, push=40, power=1.4)
    fx.attack("ren", "feng", "swing2", "hit", d=0.28, push=40, power=1.4)
    fx.attack("ren", "feng", "thrust", "fall", d=0.42, push=120, power=2.4)
    fx.sfx("crowd_hush", 0.6)
    fx.guard(1.4)
    fx.say("Feng", "quiet", "Last Leaf. That's a Ledger technique, Bai Ren. Who taught it to you?", hold=True)
    fx.say("Ren", "quiet", "I don't know.", hold=True)
    fx.sfx("gong", 0.9)
    fx.sfx("crowd_roar", 0.9)
    fx.say("Announcer", "shout", "The final bell! Moonwell! The champion of the Nine Peaks is Moonwell's Bai Ren!", hold=True)
    fx.end(0.3)

    # ═══ Before the ceremony — the plan, and an unexpected spear ═══
    cast = {"lan": C(520), "tao": C(760), "jun": C(980), "ren": C(1240, weapon="broom", face=-1), "qiao": C(2400, look="qiao", weapon="spear", face=-1)}
    sc = Talk("plan", {"kind": "arena", "tod": "night", "view": "plaza"}, cast, music=("tension", 0.42), amb="arena_dusk", lead=0.8, narr=("ren", "wide"))
    sc.L("Lan", "firm", "Champion. Wonderful. Now tell me how we stop a ceremony we can't refuse.", shot="mcu")
    sc.L("Ren", "cold", "I refuse to light it. He'll have to show his hands. When he does, the threads come down on everyone who sent a lantern.", shot="mcu", react=True)
    sc.L("Tao", "soft", "Three thousand people. We're five.", shot="mcu")
    sc.act("qiao", "walk", x=1520)
    sc.sfx("footsteps", 0.6)
    sc.L("QiaoBai", "cold", "Six. And forty Azure Tide disciples who are very tired of being laughed at.", shot="wide")
    sc.L("Jun", "fast", "The mop man! He brought the sea!", shot="mcu")
    sc.L("QiaoBai", "cold", "You told me to bring my spear, frog. I don't owe you. I'm here because he poisoned me in front of nine thousand people, and I'd like to return the favour.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Azure Tide takes the western stands. Tao, the east. Jun, the girl. Feng's already on the roof, sulking.", shot="mcu")
    sc.L("Lan", "warm", "And I take the ring, beside you.", shot="cu")
    sc.L("Ren", "quiet", "Master, you don't have to.", shot="cu")
    sc.L("Lan", "firm", "Brat. I'm a sword saint's teacher. I've been carrying this sword up and down this mountain for three days. Let me use it.", shot="mcu", react=True)
    sc.end(0.5)

    # ═══ The closing ceremony — the torch ═══
    cast = {"gao": C(1240, look="judge", face=-1), "ren": C(760, weapon="broom"), "feng": C(380, look="feng", s=0.85), "suqing": C(1760, face=-1, s=0.85)}
    sc = Talk("ceremony", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True}, cast, music=("villain_light", 0.42), amb="arena_dusk", lead=2.0,
              narr=("insert:lanterns_rise", "wide"))
    sc.sfx("gong", 0.7, at=sc.t0 + 0.3)
    sc.sys("QUEST COMPLETE", ["CHAMPION OF THE NINE PEAKS", "Heaven's Pardon: pending", "the lighting of the Lantern."], d=5.0)
    sc.L("System", "cheerful", "Quest complete! Heaven's Pardon is pending the lighting of the Lantern!", shot="wide")
    sc.act("gao", "arms_wide")
    sc.L("Gao", "velvet", "Champion. Heaven has waited three hundred years for a flame like yours. Light the Lantern, and every debt on this mountain is forgiven.", shot="mcu", react=True)
    sc.act("gao", "idle")
    sc.L("Ren", "cold", "No.", shot="cu")
    sc.sfx("crowd_hush", 0.6)
    sc.L("Gao", "velvet", "The Pardon cannot be granted unless the champion lights it.", shot="mcu")
    sc.L("Ren", "cold", "Then light it yourself, Elder. In front of everyone. Your hands are already wet.", shot="cu")
    sc.beat(1.4, "insert", what="gao_sleeve")
    sc.sfx("drip", 0.9, at=sc.cur - 1.0)
    sc.L("Gao", "velvet", "Sharp boy. You always were. Year twenty-three, you were very sharp indeed.", shot="cu")
    sc.L("Ren", "hard", "You bought my year.", shot="cu")
    sc.L("Gao", "velvet", "I bought the only memory in the world where my face is on a dead man. Thank you for burning it. It saved me so much trouble.", shot="mcu", react=True)
    sc.act("gao", "cast")
    sc.sfx("low_drone", 0.8)
    sc.sfx("water_whip", 0.8)
    sc.L("GaoTide", "velvet", "Heaven keeps the schedule. I am the schedule.", shot="wide")
    sc.L("Narrator", "heavy", "The Tide Lord of the Drowned Moon. I had killed him on the Moon Altar fifteen years from now. He remembered. I didn't.", shot="ren")
    sc.end(0.0)

    # ── FIGHT (skirmish): Hu Lan on the stands, cultists rising out of the crowd ──
    fx = Fight("fight_lan", {"kind": "arena", "tod": "night", "view": "stands", "lanterns": True},
               {"jun": C(300, fighter=False, pose="hold_child", s=0.85), "lan": C(720, weapon="sword"), "cultist": C(1200, look="cultist", face=-1),
                "cultist2": C(1560, look="cultist", face=-1)},
               music=("battle", 0.6), amb="arena_dusk", lead=0.2)
    fx.say("Cultist", "whisper", "The schedule is kept. Give us the child.", hold=True)
    fx.say("Lan", "cold", "Moonwell. Swords.", hold=False)
    fx.sfx("sword_draw", 0.9)
    fx.cur += 0.6
    fx.attack("lan", "cultist", "swing", "hit", d=0.32, push=90, power=1.6, name="Moonwell Sword: Still Water")
    fx.attack("cultist2", "lan", "palm", "parry", d=0.36)
    fx.trade("lan", "cultist2", n=6, d=0.26)
    fx.phase("lan", "cultist", 12, seed=601, waves=False)
    fx.say("Narrator", "cold", "In my first life, I never saw my master fight. She died on day forty-one, alone, in a corridor. I had always wondered what it looked like.", hold=False)
    fx.phase("lan", "cultist2", 10, seed=602, waves=False)
    fx.say("Jun", "shout", "Master! Behind you!", hold=False)
    fx.attack("cultist", "lan", "palm", "dodge", d=0.4, push=120)
    fx.phase("lan", "cultist", 5, seed=603, waves=False)
    fx.attack("lan", "cultist2", "thrust", "fall", d=0.4, push=100, power=2.0)
    fx.attack("lan", "cultist", "swing2", "fall", d=0.42, push=110, power=2.0)
    fx.guard(0.8)
    fx.say("Lan", "firm", "It looks like that, brat. Eyes front.", hold=True)
    fx.end(0.3)

    # ── FIGHT 5 (finale): Ren vs the Tide Lord, the threads coming down ──
    fx = Fight("fight_tide", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "threads": True},
               {"ren": C(700, weapon="broom", face=1), "gao": C(1260, look="tidelord", weapon="none", face=-1),
                "suqing": C(3600, weapon="sword", face=-1)},
               music=("battle_final", 0.62), amb="arena_dusk", lead=0.2)
    t = fx.cur
    fx.fx("aura", t, fx.pos["gao"], who="gao", c=QI["gao"], d=F(2.0), p=2.4)
    fx.sfx("riser", 0.8, at=t)
    fx.camhint("thread", 2.4, at=t)
    fx.sys("MASS ASCENSION", ["3,012 HOUSEHOLDS", "Threads descending.", "Please remain still!"], d=5.0, glitch=True, at=t + 0.4)
    fx.cur = t + 2.4
    fx.say("System", "cheerful", "Mass Ascension in progress! Three thousand and twelve households. Please remain still!", hold=True, circle=0)
    fx.say("GaoTide", "velvet", "Look up, Keeper. Every one of those threads ends in someone you've met.", hold=True)
    fx.wave("gao", "ren", "block", name="Drowned Moon", charge=0.6, travel=0.4, power=2.2, kind="whipwave")
    fx.wave("gao", "ren", "dodge", charge=0.5, travel=0.35, power=2.0, kind="whipwave")
    fx.attack("gao", "ren", "palm", "heavy", d=0.45, push=110, power=2.2, name="Undertow Palm")
    fx.say("Narrator", "cold", "In my first life, it took three of us to kill one Tide Lord. Two of them didn't come home.", hold=False)
    fx.phase("ren", "gao", 14, seed=500)
    fx.say("GaoTide", "velvet", "Do you know what the Drowned Moon is, Keeper? It's a stomach. Every lamp in this world is a meal it hasn't eaten yet.", hold=True)
    fx.say("Ren", "cold", "Then I'm the man who keeps the lamps.", hold=True)
    fx.trade("ren", "gao", n=8, d=0.26)
    fx.phase("gao", "ren", 22, seed=501)
    fx.say("GaoTide", "velvet", "You fight like you remember me. You don't. I took that year. I know exactly how you won.", hold=True)
    fx.phase("gao", "ren", 16, seed=502)
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=100, power=2.4)
    fx.sys("STATUS", ["FLAME: 38%", "Recommended action:", "almost anything else."], d=3.8, glitch=True)
    fx.guard(1.0)
    fx.say("Tao", "shout", "Eastern stairs are held! Ren, the threads are reaching the crowd!", hold=False)
    fx.say("Jun", "shout", "Ah-Mei's thread is back! It's coming for her again!", hold=False)
    fx.rise("ren", d=0.9)
    fx.say("Ren", "hard", "Feng! The threads!", hold=True)
    t = fx.cur
    fx.fx("wings", t, 300, c=QI["feng"], d=F(2.0))
    fx.sfx("wind_burst", 0.9, at=t)
    fx.say("Feng", "shout", "Iron Crane Descends! Every thread you can't reach, I'll cut!", hold=False)
    fx.fx("blast", t + 1.4, 400, y=-700, c=QI["feng"], p=1.6)
    fx.sfx("impact_med", 0.7, at=t + 1.4)
    fx.phase("ren", "gao", 20, seed=503)
    fx.say("QiaoBai", "shout", "Azure Tide! Spears up! Cut every thread above the western stands!", hold=False)
    fx.phase("gao", "ren", 14, seed=507)
    fx.attack("gao", "ren", "palm", "hit", d=0.45, push=90, power=2.0)
    fx.sys("STATUS", ["FLAME: 21%", "This is the part where", "we usually say goodbye!"], d=3.8, glitch=True)
    fx.guard(0.9)
    fx.say("Narrator", "heavy", "Twenty-one percent. My hands knew this feeling. Somewhere in the year I'd lost, I had been exactly this tired, on exactly this kind of night, and someone had stood next to me.", hold=False)
    fx.phase("ren", "gao", 10, seed=508)
    fx.say("GaoTide", "velvet", "Moonwell. Forty disciples, one well, four hundred taels. You were always so cheap to buy.", hold=True)
    fx.say("Ren", "cold", "Three hundred and sixty. The broom paid forty.", hold=True)
    fx.phase("ren", "gao", 14, seed=504)
    t = fx.cur
    fx.mv("gao", "cast", 2.2, name="Tide of the Drowned Moon")
    fx.fx("aura", t, fx.pos["gao"], who="gao", c=QI["gao"], d=F(6.0), p=2.8)
    fx.fx("dragon", t + 0.5, fx.pos["gao"], c=QI["gao"], d=F(5.0), tx=fx.pos["ren"])
    fx.camhint("wide", 2.2, at=t)
    fx.sfx("low_drone", 0.8, at=t)
    fx.mv("ren", "guard", 2.2, at=t)
    fx.cur = t + 2.2
    fx.sys("TECHNIQUE DETECTED", ["TIDE OF THE DROWNED MOON", "Wick: not found.", "We're as surprised as you are!"], d=4.6, glitch=True)
    fx.say("System", "cheerful", "Technique detected! Wick, not found. We're as surprised as you are!", hold=True, circle=0)
    fx.say("GaoTide", "velvet", "Water has no wick, Keeper.", hold=True, circle=0)
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=140, power=2.8)
    fx.fx("splash", fx.cur, fx.pos["ren"], y=0, c=QI["gao"])
    fx.guard(1.2)
    # Su arrives — the audit
    fx.say("SuQing", "cold", "This is an audit.", hold=False)
    side = -1 if fx.pos["gao"] > fx.pos["ren"] else 1
    fx.sfx("sword_draw", 0.9)
    fx.jump("suqing", fx.pos["ren"] + side * 230, h=520, d=0.8)
    fx.fx("land", fx.cur, fx.pos["suqing"], y=0, c=QI["suqing"])
    fx.wave("suqing", "gao", "hit", name="Ledger Sword: Audit", charge=0.4, travel=0.35, power=2.2, kind="ledger")
    fx.guard(0.5)
    fx.say("SuQing", "cold", "Gao Wen. Elder of the Alliance. Your entries are fraudulent. Three thousand and twelve households, written into a calendar without their consent.", hold=True)
    fx.say("GaoTide", "velvet", "You have no lamp, auditor. You are nobody's debt. What can the Ledger possibly do to me?", hold=True)
    fx.say("SuQing", "cold", "Strike you out.", hold=True)
    fx.say("Narrator", "cold", "For one breath, the most precise sword on the mountain and the most stubborn broom fought on the same side. I had the strangest feeling we had done it before.", hold=False)
    fx.trade("gao", "ren", n=6, d=0.25)
    fx.wave("suqing", "gao", "block", name="Third Entry", charge=0.4, travel=0.3, power=2.2, kind="ledger")
    fx.phase("ren", "gao", 16, seed=505)
    fx.say("SuQing", "cold", "Keeper! Water has no wick. But a debt does. Every thread is a line in his book. Find the first entry!", hold=False)
    fx.phase("gao", "ren", 12, seed=506)
    fx.attack("gao", "ren", "palm", "block", d=0.4, push=90, power=2.0)
    fx.camhint("thread", 2.4)
    fx.cur += 2.4
    fx.say("Narrator", "heavy", "Three thousand threads. All of them ran up to the Lantern. And one of them ran the other way. Down. Into his sleeve.", hold=False)
    fx.sys("WICK LOCATED", ["The first entry:", "GAO WEN · drowned, 40 years ago.", "Price to snuff: 1 year. Proceed?"], d=5.2)
    fx.say("System", "cheerful", "Wick located! The first entry. Gao Wen, drowned forty years ago. Price, one year. Proceed?", hold=True, circle=0)
    fx.say("SuQing", "cold", "Put it on the Ledger.", hold=True, circle=0)
    fx.say("Ren", "cold", "Proceed.", hold=False)
    fx.cur += 0.4
    fx.lock("ren", "gao", d=1.8)
    fx.say("GaoTide", "roar", "You cannot snuff the sea!", hold=False)
    fx.snuff("ren", "gao", d=2.6, name="Snuff")
    t = fx.cur
    fx.fx("threadcut", t, 1840, d=F(3.0))
    fx.sfx("nova", 0.9, at=t + 0.05)
    fx.sfx("low_boom", 0.9, at=t + 0.1)
    fx.attack("ren", "gao", "palm", "heavy", d=0.45, push=90, power=2.6, color="#ffd08a", name="Broom Form: Sweeping the Sea")
    fx.attack("ren", "gao", "sweep", "fall", d=0.55, push=200, power=2.8)
    fx.fx("splash", fx.cur + 0.4, fx.pos["gao"], y=0, c=QI["gao"])
    fx.sfx("bubble", 1.0, at=fx.cur + 0.4)
    fx.fx("rain", fx.cur, 960, d=F(4.0), c=QI["gao"])
    fx.camhint("wide", 2.0)
    fx.cur += 1.6
    fx.sys("MASS ASCENSION", ["Cancelled.", "We apologize for", "any convenience!"], d=4.6, glitch=True)
    fx.say("System", "cheerful", "Mass Ascension, cancelled! We apologize for any convenience!", hold=True, circle=0)
    fx.say("GaoTide", "whisper", "Delayed, Keeper. Only delayed. Water always comes back down.", hold=True, circle=0)
    fx.mv("gao", "slide", 1.6, x1=2600)
    fx.camhint("track", 1.6, who="gao")
    fx.cur += 1.8
    fx.end(0.4)

    # ═══ AFTERMATH — the Pardon ═══
    cast = {"suqing": C(1180, face=-1, weapon="sword"), "ren": C(780, weapon="broom", pose="kneel"), "jun": C(420), "ahmei": C(560, s=0.85)}
    sc = Talk("pardon", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "after": True}, cast, music=("family", 0.42), amb="arena_dusk", lead=1.2,
              narr=("wide", "ren"))
    sc.act("suqing", "ledger")
    sc.sfx("bead_click", 0.6)
    sc.L("SuQing", "cold", "By the authority of the Golden Ledger, the champion is recognized. The Jubilee clause applies. Moonwell's debts are struck.", shot="mcu", react=True)
    sc.sys("HEAVEN'S PARDON", ["All debts of Moonwell: cleared.", "Thank you for your patience!"], d=4.6)
    sc.lamp("jun", "LU JUN", "OIL: 731 DAYS", d=4.6)
    sc.L("Jun", "delighted", "Seven hundred and thirty-one! I'm rich! I can learn to juggle twice!", shot="mcu")
    sc.act("ahmei", "point")
    sc.L("AhMei", "tiny", "Ren. Your broom is all wet.", shot="cu")
    sc.L("Ren", "quiet", "It's been a long day for the broom.", shot="two")
    sc.act("jun", "cheer")
    sc.L("Jun", "warm", "Ren. You said you'd tell it right. Tell them about the ducks. Feng said I feinted him with a duck. Put that in.", shot="mcu")
    sc.L("Ren", "quiet", "I'll put that in.", shot="cu")
    sc.L("Narrator", "warm", "Across the ring, the Patriarch of the Iron Crane was telling everyone he had planned this all along. Feng was letting him. Qiao Bai was soaking wet and, for the first time in his life, laughing at himself.", shot="wide")
    sc.L("Narrator", "cold", "For about a minute, it felt like winning.", shot="ren")
    sc.end(0.4)

    # ═══ CLIFFHANGER — Year 23 ═══
    cast = {"ren": C(840, weapon="broom"), "suqing": C(1240, face=-1, weapon="sword")}
    sc = Talk("year23", {"kind": "arena", "tod": "night", "view": "stands", "lanterns": True}, cast, music=("cliff", 0.48), amb="arena_dusk", lead=1.4,
              narr=("ren", "wide"))
    sc.L("Ren", "quiet", "Last Leaf. Feng said it was a Ledger technique. I learned it from someone whose face I can't remember.", shot="cu")
    sc.L("SuQing", "quiet", "You held the broom too low. I told you that every morning for a year.", shot="mcu")
    sc.beat(1.6, "cu", who="ren")
    sc.L("Ren", "hard", "Year twenty-three.", shot="cu")
    sc.L("SuQing", "quiet", "Year twenty-three. You couldn't remember me before the Rite, either. The Ledger took me first. The Lamp only took the rest.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Took you for what?", shot="cu")
    sc.L("SuQing", "soft", "For this. You came to the Ledger at the end of the world and asked to go back. Everything has a price, Keeper. I was yours. You agreed.", shot="cu", react=False)
    sc.beat(1.4, "insert", what="year23")
    sc.L("Ren", "hard", "Then why are you here? If you were the price, you should be gone.", shot="cu")
    sc.L("SuQing", "quiet", "I am gone, Keeper. I have no lamp. Nobody can scan me, nobody can schedule me, and nobody remembers me. The Ledger found that useful. It hired me.", shot="mcu", react=True)
    sc.L("Narrator", "heavy", "I had bought my second life with her. And I had agreed.", shot="ren")
    sc.sys("NOTICE", ["Heaven's Pardon: complete.", "Debts are never destroyed.", "Only transferred."], d=5.0, glitch=True)
    sc.L("System", "cheerful", "Notice! Debts are never destroyed, Keeper. Only transferred!", shot="wide")
    sc.lamp("ren", "BAI REN", "ASCENSION: 41 DAYS", d=7.0, red=True)
    sc.beat(2.0, "cu", who="ren")
    sc.L("SuQing", "quiet", "Forty-one days.", shot="cu")
    sc.L("Ren", "quiet", "The same day my master died. Last time.", shot="cu")
    sc.L("SuQing", "cold", "The Ledger keeps every debt, Keeper. I told you. Even the ones nobody remembers making.", shot="mcu")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1, pose="kneel")},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.sfx("bubble", 0.6, at=sc.t0 + 0.8)
    sc.L("GaoTide", "whisper", "Forty-one days, Keeper. The schedule is very patient.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "And so is the sea.", shot="cu")
    sc.L("GaoTide", "whisper", "Bring the boy his master's sword, little fish. We have a corridor to prepare. Day forty-one.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The Drowned Moon"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "One champion. One drowned Elder. One debt that wouldn't die.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The Drowned Moon. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


if __name__ == "__main__":
    episode()
    D.write("ep7")
