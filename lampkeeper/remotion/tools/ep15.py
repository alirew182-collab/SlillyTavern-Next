#!/usr/bin/env python3
"""Episode 15 — "The Drowned Demon" — the director script.

    python3 tools/ep15.py && python3 tools/make_audio.py tools/cues/ep15.json

Story spine (the One Murim road, fifth step: go and get him):
  hook      the bottom of the sea. Gao pours sea water into a new lamp beside a chained ghost: "You always did pour too
            much, Gao." / "And you always left too early." At Moonwell, Ren's black flame lights by itself, green at the
            core. The drowned come up the well for the Demon's empty lamp — and kneel to Ren: "young master of the chair"
            (skirmish). Ren keeps the dark lamp. "The chair has two sons. The elder is home."
  setup     OWNERSHIP REVIEW: with the master dark, the black flame passes to the ELDEST SUCCESSOR in seven tides.
            The Patriarch has gone into the sea to trade himself for Feng's pledge. Qiao (red herring: wet feet, hums the
            roll call, knows the "third pillar") lists two ways down: the Tide Road, or the Ferryman. Collector Wen knocks,
            as promised: "Gao's name was scraped three hundred years ago — the same day as a name I'm not allowed to read."
  young mstr Qian Bao, heir of the Golden Ledger, brings his mother's bill (medium fight) and loses the sea-door key;
            he spends the episode sweeping Moonwell's steps. The System recommends the black flame mid-fight.
  rules     Auditor Heng Yue: a lamp relit with a REGISTERED lamp's oil is visible to Heaven — and what Heaven can see,
            the sea can't own. Lan: "I paid nineteen to keep you. Pour carefully." Wu Shen will row them down for a toll
            (a name you'd come back for) — and will have to stop them at the gate. The System keeps steering to the Tide Road.
  midpoint  Yin Yu brings a letter the Night Couriers have carried for three hundred years, address: the sea.
            "To Gao Chen, my successor. If the nine come for me, run. Don't wait for me." GAO IS THE DEMON'S SUCCESSOR,
            scraped the same day. He bought Ren's ascension so Ren would fall to the Demon's lamp: a younger brother to
            carry the flame warm until the master went dark.
  act 3     the ferry and the toll; the Tide Road. The System's lit path walks them into the drowned (skirmish).
            TWIST: the traitor is the System itself — it runs on the black flame; the water is in the wick. "System. Off."
  wordless  the Drowned Court: Registrar Shen Ji, scraped in Ep13, in a stone chair; he dips his brush in Ren's amber,
            writes his own name on the arm of the chair, bows, and drifts up like a slip of paper.
  finale    I: Wu Shen at the gate (respected enemy; Last Crossing leaves him blind three breaths — Ren walks past).
            II: Gao commands Ren's own black flame. III: Yin Yu delivers the letter; Gao hesitates for one line; Ren pours
            his amber into the Demon's lamp. Registered oil — Heaven sees it — the sea can't own it. The chains go.
            Master and successor vs Gao. Transfer cancelled. Gao escapes: "I'm very good at waiting."
  cliff     the Demon: "Gao was my second student, not my first. The first built this hall." Owners on record: one line
            sealed by Moonwell. At the bottom of Moonwell's well, a lamp nobody fills is burning. NEW QUEST · THE FIRST KEEPER.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep15")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "Cultist": "drowned", "Demon": "demon", "YeHua": "yehua",
               "HeiLang": "heilang", "QiaoBai": "qiao", "Auditor": "auditor", "YinYu": "yinyu", "Collector": "collector",
               "QianBao": "qianbao", "WuShen": "wushen", "AhMei": "ahmei", "Auctioneer": "qian"})
QI.update({"gao": "#5fd6e8", "patriarch": "#eef2fa", "drowned": "#3fb8a8", "drowned2": "#3fb8a8", "drowned3": "#3fb8a8",
           "demon": "#ff2a4a", "heilang": "#e0a040", "qiao": "#7ab0ea", "auditor": "#ffe8a0", "yinyu": "#b07cff",
           "collector": "#c8ccd8", "qianbao": "#ffd860", "wushen": "#cfe0ff", "ahmei": "#ffd0dc", "registrar": "#ffe8a0", "qian": "#ffd860"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
STAIRS = {"kind": "moonwell", "view": "stairs", "tod": "night"}
SHORE = lambda tod="night", **kw: {"kind": "lowtide", "view": "flats", "tod": tod, **kw}  # noqa: E731
FERRY = {"kind": "sea", "view": "ferry", "tod": "night"}
ROAD = lambda **kw: {"kind": "sea", "view": "road", "tod": "night", **kw}  # noqa: E731
BANK = lambda **kw: {"kind": "bank", "view": "auction", "tod": "night", **kw}  # noqa: E731
SANCT = {"kind": "seat", "view": "sanctuary", "tod": "night", "lit": 1.0}
COURT = lambda **kw: {"kind": "sea", "view": "court", "tod": "night", **kw}  # noqa: E731
P_AMBER = "#ffd08a"
P_BLACK = "#ff2a4a"
P_GREEN = "#2fe0a0"
P_SEA = "#5fd6e8"
P_LAN = "#ff6a5a"
P_GOLD = "#f0c850"
P_STEEL = "#e8f2ff"
P_OAR = "#cfe0ff"
DM = "demon"
CR = "creep"
TD = "tide"

REN = dict(look="ren_demon", weapon="broom")


def episode():
    # ═══ COLD OPEN — the bottom of the sea ═══
    cast = {"demon": C(820, look="tianmo", pose="sit", ghost=0.55), "gao": C(1240, look="tidelord", face=-1)}
    sc = Talk("hook_court", COURT(green=0.0, chained=1.0), cast, music=("villain", 0.46), amb="hall_flood", lead=1.0, narr=("wide",))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.3)
    sc.beat(4.6, "insert", what="sea_lamp")
    sc.L("GaoTide", "velvet", "Light, old man. Not for Heaven. For me.", shot="insert:sea_lamp")
    sc.L("Demon", "whisper", "You always did pour too much, Gao.", shot="mcu")
    sc.L("GaoTide", "velvet", "And you always left too early, Master. Seven tides. Then your flame comes home to the eldest.", shot="mcu", react=True)
    sc.end(0.1)

    cast = {"ren": C(900, **REN)}
    sc = Talk("hook_well", YARD("night", well=0.4), cast, music=("mystery", 0.46), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Three nights after the Demon's lamp went out, I woke up because my hand was on fire. I hadn't lit it.", shot="wide")
    sc.beat(4.4, "insert", what="green_wick")
    sc.L("Narrator", "heavy", "Black, the way it always was. Except for the middle. The middle was the colour of the sea.", shot="insert:green_wick")
    sc.sys("OWNERSHIP REVIEW", ["Black flame: master DARK", "Passing to: the eldest successor", "Seven tides remaining"], d=5.0, glitch=True, theme=CR)
    sc.L("SystemDemon", "calm", "Successor. Something is pulling on your flame from below. It isn't him.", shot="wide")
    sc.sfx("wood_knock", 0.8)
    sc.L("Narrator", "cold", "Then the well knocked. Three times. The way it does when something wet wants to come up.", shot="wide")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the drowned come for the lamp ──
    fx = Fight("hook_fight", YARD("night", well=0.4),
               {"ren": C(760, face=1, **REN), "drowned": C(1180, look="drowned", face=-1), "drowned2": C(1500, look="drowned", face=-1),
                "lan": C(420, weapon="sword", face=1)},
               music=("fight", 0.6), amb="night_calm", lead=0.2)
    fx.say("Cultist", "cold", "Young master of the chair. We've come for your father's lamp.", hold=True)
    fx.attack("drowned", "ren", "palm", "block", d=0.4, push=130, color=P_SEA, name="Undertow Palm")
    fx.trade("ren", "drowned", n=6, d=0.26)
    fx.phase("drowned", "ren", 7, seed=1501, aerial=False)
    t = fx.cur
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_GREEN, d=F(1.6), p=1.8)
    fx.sfx("fire_whoomp", 0.8, at=t)
    fx.cur = t + 0.6
    fx.attack("ren", "drowned", "swing", "hit", d=0.4, push=60, power=1.4, color=P_GREEN)
    fx.say("Narrator", "cold", "The black came out of my hand without asking. It hit him. He got bigger.", hold=True)
    fx.say("Lan", "shout", "Brat! Put that out! Amber!", hold=True)
    fx.phase("drowned2", "lan", 6, seed=1502, aerial=False)
    fx.phase("ren", "drowned", 7, seed=1503, aerial=False)
    fx.attack("lan", "drowned2", "swing", "fall", d=0.45, push=160, power=2.0, color=P_LAN, name="Red Kite: First Light")
    fx.attack("ren", "drowned", "sweep", "fall", d=0.5, push=140, power=2.0, color=P_AMBER, name="Broom Form: Sweeping")
    fx.mv("drowned", "dissolve", 1.2)
    fx.mv("drowned2", "dissolve", 1.2)
    fx.sfx("water_splash_big", 0.7)
    fx.cur += 1.0
    fx.guard(0.4)
    fx.say("Narrator", "cold", "They went back down the well empty-handed. I was holding the Demon's lamp. Dark. Cold. Mine to carry.", hold=True, circle=0)
    fx.end(0.1)

    cast = {"lan": C(560, weapon="sword"), "ren": C(860, **REN), "drowned": C(1300, look="drowned", face=-1, pose="kneel", ghost=0.6)}
    sc = Talk("hook_after", YARD("night", well=0.4), cast, music=("tension", 0.44), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Lan", "cold", "Young master, he called you. Since when do the drowned bow to Moonwell?", shot="mcu")
    sc.L("Cultist", "quiet", "The chair has two sons, Keeper. The elder is home. The younger is bringing the lamp.", shot="mcu")
    sc.act("drowned", "dissolve")
    sc.L("Ren", "cold", "I'm not bringing anything to anyone.", shot="cu", react=True)
    sc.L("Narrator", "cold", "I was, as it turned out. Everybody was very patient with me about it.", shot="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 15 · The Drowned Demon"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ The rules — ownership review ═══
    cast = {"lan": C(560, weapon="sword"), "ren": C(940, face=-1, **REN)}
    sc = Talk("rules", HALL(), cast, music=("system", 0.4), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.beat(3.4, "insert", what="dark_lamp")
    sc.L("Ren", "cold", "System. Explain the review.", shot="cu")
    sc.L("SystemDemon", "calm", "A black flame always has a master, Keeper. When the master goes dark, it passes to his eldest successor. That's the custom.", shot="wide")
    sc.L("Ren", "cold", "Keeper?", shot="cu")
    sc.L("SystemDemon", "calm", "Successor. Apologies. Successor.", shot="wide")
    sc.sys("OWNERSHIP REVIEW", ["Eldest successor: (record wet)", "Transfer: the seventh tide", "After transfer: your flame obeys him"], d=5.2, theme=CR)
    sc.L("Lan", "firm", "So don't burn it. You promised me amber. Keep promising.", shot="mcu")
    sc.L("Ren", "hard", "It burned itself tonight, Master. Seven days, and it won't need me to.", shot="cu", react=True)
    sc.L("SystemDemon", "calm", "Recommended, Successor: retrieve the Heavenly Demon before the seventh tide. Fastest route: the Tide Road.", shot="wide")
    sc.L("Narrator", "cold", "I'd never once heard my System name a road in the sea. I took it for good service.", shot="ren")
    sc.end(0.4)

    # ═══ The Patriarch has gone ═══
    cast = {"jun": C(320, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, face=-1, **REN), "feng": C(1260, look="feng", weapon="sword", face=-1)}
    sc = Talk("patriarch_gone", YARD("morning", ducks=True), cast, music=("lament", 0.42), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Feng", "posh", "Keeper. My father didn't come to sweep this morning. He left this on the step.", shot="mcu")
    sc.beat(4.6, "insert", what="crane_note")
    sc.L("Feng", "broken", "Gone to settle Iron Crane's account. Don't follow. Mind the steps. He's never once told me to mind anything.", shot="insert:crane_note")
    sc.L("Lan", "cold", "He's gone to trade himself for your pledge. Into the sea. On foot.", shot="mcu")
    sc.L("Feng", "posh", "Then I'm coming with you, Keeper. Whatever road you take. Don't argue. I've been practising not being argued with.", shot="mcu", react=True)
    sc.L("Jun", "fast", "We're going to the bottom of the sea? I can't swim. I can float. Badly. Mostly upside down.", shot="mcu")
    sc.L("Lan", "firm", "You're staying here, duck-brain. Somebody has to keep the lamps lit.", shot="mcu")
    sc.L("Jun", "sheepish", "Thank you, Miss. That's the nicest thing anyone's ever said to my cowardice.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ Qiao and the sea (red herring) ═══
    cast = {"ren": C(700, **REN), "qiao": C(1160, look="qiao", weapon="spear", face=-1)}
    sc = Talk("qiao_sea", SHORE("night", tide=0.4), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Qiao Bai was waiting on the flats, humming. It took me a while to place the tune. It was the drowned roll call.", shot="wide")
    sc.L("QiaoBai", "quiet", "Two ways down, Ren. The Tide Road opens at the Dead Tide, on the seventh night. Or the Ferryman takes you, for a toll.", shot="mcu")
    sc.L("QiaoBai", "heavy", "Either way, the Court's beyond the third pillar. The great chair's in the middle. You can't miss it.", shot="mcu", react=True)
    sc.L("Ren", "cold", "You've never been down there.", shot="cu")
    sc.L("QiaoBai", "quiet", "No. The sea just describes it to me. Every night. In detail. It's very proud of its chairs.", shot="mcu")
    sc.L("Narrator", "cold", "His feet were wet. They were always wet. And when I said chair, he flinched.", shot="ren")
    sc.sys("ROUTES", ["The Tide Road: RECOMMENDED", "The Ferryman: a toll", "Qiao Bai: wet"], d=4.8, theme=CR)
    sc.L("QiaoBai", "cold", "Don't take the Tide Road, Ren. It's Gao's road. He paves it himself.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Collector knocks ═══
    cast = {"ren": C(760, **REN), "lan": C(460, weapon="sword"), "collector": C(1240, look="collector", weapon="spear", face=-1)}
    sc = Talk("collector_knock", YARD("day", ducks=True), cast, music=("tension", 0.4), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sfx("wood_knock", 0.8)
    sc.L("Narrator", "warm", "At noon, somebody knocked on the gate. Nobody had knocked on Moonwell's gate in a year. They just came in.", shot="wide")
    sc.L("Collector", "cold", "Keeper. Madam. I said I'd knock. The sea has filed a claim on your black flame. Heaven won't contest it. Heaven can't see the property.", shot="mcu")
    sc.L("Lan", "firm", "You can see me now, Collector? I'm not in debt.", shot="mcu")
    sc.L("Collector", "quiet", "No, Madam. I'm learning to see people who aren't. It's slow. You're a little blurry round the edges.", shot="mcu", react=True)
    sc.L("Collector", "cold", "One more thing, off every record. Gao's name was scraped three hundred years ago. The same day as another name. A name I'm not permitted to read.", shot="mcu")
    sc.L("Ren", "cold", "Whose?", shot="cu")
    sc.L("Collector", "quiet", "I said not permitted, Keeper. Not unable. You've met him. He has a lamp on your lowest shelf.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The arrogant young master — the bill ═══
    cast = {"ren": C(760, **REN), "lan": C(460, weapon="sword"), "jun": C(220, s=0.9), "qianbao": C(1260, look="qianbao", weapon="abacus", face=-1)}
    sc = Talk("qianbao_arrives", YARD("day", ducks=True), cast, music=("villain_light", 0.44), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sfx("bead_click", 0.7)
    sc.L("QianBao", "smug", "Qian Bao, heir of the Golden Ledger. My mother sends her bill. One auction stand. One carpet, wet. One lot, stolen. Total: Moonwell.", shot="mcu")
    sc.L("Ren", "cold", "Your mother sold my master to the sea.", shot="cu")
    sc.L("QianBao", "smug", "Mother sells everything. That's what a bank is. And I'm told Iron Crane sweeps your steps now. I'll take his broom as a deposit.", shot="mcu", react=True)
    sc.L("QianBao", "posh", "And who's the old woman with the sword? Your cook?", shot="mcu")
    sc.L("Lan", "furious", "Old?", shot="mcu")
    sc.L("Jun", "fast", "Oh no. Oh, he's done it now. Somebody fetch a bucket. Fetch two.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "On his belt hung a key shaped like an abacus bead. Wet. On a dry day. I'd learned to notice that.", shot="ren")
    sc.L("Ren", "hard", "A duel, Young Master. If you win, the deed. If I win, the key on your belt.", shot="cu")
    sc.L("QianBao", "proud", "Done! Golden Ledger arts are compound, Keeper. Every blow I land charges interest on the last one.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 2 (medium): Qian Bao ──
    fx = Fight("fight_qianbao", YARD("day", ducks=True),
               {"ren": C(640, face=1, **REN), "qianbao": C(1260, look="qianbao", weapon="abacus", face=-1),
                "lan": C(260, weapon="sword", face=1), "jun": C(1700, s=0.9, face=-1)},
               music=("battle", 0.6), amb="mountain_wind", lead=0.3)
    fx.attack("qianbao", "ren", "swing", "block", d=0.42, push=160, power=1.6, color=P_GOLD, name="Golden Ledger: Principal")
    fx.trade("qianbao", "ren", n=8, d=0.26)
    fx.sfx("beads_scatter", 0.5)
    fx.phase("qianbao", "ren", 10, seed=1511)
    fx.say("QianBao", "proud", "That's one! Interest, ten percent! The next one's heavier, Keeper! They all are!", hold=False)
    fx.phase("ren", "qianbao", 10, seed=1512)
    fx.say("Ren", "cold", "Then I'll take the first payment back.", hold=False)
    fx.phase("qianbao", "ren", 10, seed=1513)
    fx.wave("qianbao", "ren", "dodge", name="Golden Ledger: Compound Interest", charge=0.6, travel=0.4, power=2.0, color=P_GOLD)
    fx.sys("RECOMMENDED", ["Black flame: one spark", "Opponent: soft", "Cost: nothing at all"], d=4.4, theme=CR)
    fx.say("SystemDemon", "calm", "Successor. One spark of black and this is over. I recommend it.", hold=True)
    fx.say("Ren", "cold", "You've never once recommended that.", hold=True)
    fx.say("SystemDemon", "calm", "Recalculating.", hold=True)
    fx.phase("qianbao", "ren", 9, seed=1520)
    fx.say("QianBao", "smug", "Ha! Twenty percent! I'm going to own your ducks by lunchtime!", hold=False)
    fx.phase("ren", "qianbao", 9, seed=1510)
    fx.phase("ren", "qianbao", 10, seed=1514)
    fx.attack("qianbao", "ren", "swing", "fall", d=0.5, push=160, power=2.2, color=P_GOLD)
    fx.guard(0.6)
    fx.cur = fx.say("QianBao", "smug", "Get up, Keeper. You owe me for that one too. Everybody owes the Golden Ledger eventually.", hold=False) + 0.3
    fx.say("Lan", "firm", "Brat. His beads rattle before he swings. He's counting out loud. Listen to his money.", hold=True, circle=0)
    fx.rise("ren", d=0.8)
    fx.phase("ren", "qianbao", 11, seed=1515)
    fx.say("Narrator", "cold", "Click, click, swing. A boy who'd never once paid for anything, counting every blow so he could bill me for it.", hold=False)
    fx.phase("qianbao", "ren", 9, seed=1516)
    fx.attack("ren", "qianbao", "sweep", "hit", d=0.45, push=120, power=1.8, color=P_AMBER, name="Broom Form: Settling Up")
    fx.say("QianBao", "furious", "My beads! Do you know what those beads are worth?", hold=False)
    fx.phase("ren", "qianbao", 9, seed=1517)
    fx.lock("qianbao", "ren", d=1.6)
    fx.phase("qianbao", "ren", 8, seed=1518)
    fx.attack("jun", "qianbao", "thrust", "hit", d=0.36, push=60, power=1.0, color="#8ad070", close=True, name="Nine Heavens Thunder Talisman")
    fx.say("Jun", "shout", "It's a duck! It's always been a duck! It works now!", hold=False)
    fx.phase("ren", "qianbao", 8, seed=1519)
    t = fx.cur
    fx.sfx("beads_scatter", 0.9, at=t)
    fx.attack("ren", "qianbao", "sweep", "fall", d=0.5, push=220, power=2.2, color=P_AMBER, name="Broom Form: Paid in Full")
    fx.sfx("crowd_laugh", 0.5)
    fx.say("Narrator", "warm", "The heir of the Golden Ledger slipped on his own interest and sat down in it. I took the key off his belt. It was still dripping.", hold=True, circle=0)
    fx.say("Lan", "smug", "Now sweep, Young Master. Every step. The Patriarch's away, and somebody has to miss that bit.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The key ═══
    cast = {"ren": C(700, **REN), "heilang": C(1120, look="heilang", weapon="spear", face=-1), "lan": C(420, weapon="sword")}
    sc = Talk("sea_key", HALL(), cast, music=("mystery", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.beat(4.6, "insert", what="sea_key")
    sc.L("HeiLang", "smug", "That's not a vault key, Successor. That's a door. The Golden Ledger's been doing business on the sea floor for years. Salt for paper.", shot="mcu")
    sc.L("Ren", "cold", "A third way down.", shot="cu")
    sc.sys("ROUTES", ["Sea door: UNSAFE", "Recommended: the Tide Road", "Seven tides. Six."], d=4.6, theme=CR)
    sc.L("SystemDemon", "calm", "That route is unsafe, Successor. The Tide Road is quicker. Six tides remaining.", shot="wide")
    sc.L("Lan", "cold", "Since when does your System count in tides, brat?", shot="mcu", react=True)
    sc.L("Ren", "cold", "Since this morning.", shot="cu")
    sc.L("HeiLang", "smug", "Keep the key anyway. In my business, the door everybody tells you not to use is usually the one that's open.", shot="mcu")
    sc.end(0.4)

    # ═══ Madam Qian's best customer ═══
    cast = {"ren": C(700, **REN), "qian": C(1200, look="auctioneer", face=-1)}
    sc = Talk("madam_qian", BANK(lot=0.0, bids=0), cast, music=("villain_light", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Before I use a key, I like to meet the person who cut it. Madam Qian received me in her empty auction hall, behind her own podium.", shot="wide")
    sc.L("Auctioneer", "fast", "Keeper. You have my son, and my key. I'd like one of them back. I haven't decided which.", shot="mcu")
    sc.L("Ren", "cold", "The key opens a door to the sea floor.", shot="cu")
    sc.L("Auctioneer", "fast", "It opens our door. The sea pays in salt, and we pay in paper. Heaven's bad paper. Everybody's bad paper. It's the best business on the coast.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Who's your best customer?", shot="cu")
    sc.L("Auctioneer", "quiet", "Gao Chen. He opened an account with us three hundred years ago, before we had a building. Deposit, one empty chair. He has never withdrawn it.", shot="mcu")
    sc.L("Auctioneer", "fast", "Keep my son a while longer. He's sweeping. It's the first honest work anyone in my family has done in four generations. I'd hate to interrupt.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Auditor — show your working ═══
    cast = {"ren": C(760, **REN), "auditor": C(1180, look="auditor", face=-1)}
    sc = Talk("auditor_rule", YARD("night"), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Auditor", "cold", "Keeper. Heaven is still waiting to see what you did with nineteen years of Hu Lan. I'm afraid it's now also waiting to see where your black flame goes.", shot="mcu")
    sc.L("Ren", "cold", "Can Heaven stop it going?", shot="cu")
    sc.L("Auditor", "quiet", "Heaven can't stop what it can't see. Your black flame was never in the books. Neither was his lamp. That's why the sea can own them.", shot="mcu", react=True)
    sc.L("Auditor", "cold", "Off the record. If his lamp were relit with the oil of a registered lamp, Heaven could see it. And what Heaven can see, the sea can't own.", shot="mcu")
    sc.L("Ren", "cold", "My lamp is registered.", shot="cu")
    sc.L("Auditor", "quiet", "Provisionally. And it would cost you years. Heaven will notice those too. Show your working, Keeper. Always show your working.", shot="mcu", react=True)
    sc.sys("PLAN", ["Relight his lamp with AMBER", "Heaven sees it: the sea can't own it", "Cost: years from Bai Ren"], d=5.0, theme=DM)
    sc.end(0.4)

    # ═══ Pour carefully ═══
    cast = {"lan": C(700, weapon="sword", pose="sit"), "ren": C(1040, face=-1, pose="sit", **REN)}
    sc = Talk("lan_pour", STAIRS, cast, music=("lament", 0.44), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Lan", "quiet", "How many years, brat?", shot="mcu")
    sc.L("Ren", "quiet", "As many as it takes.", shot="cu")
    sc.L("Lan", "furious", "I paid nineteen to keep you alive. Don't you dare pour them into an old man at the bottom of the sea.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "He spent his last ember so I could read your note, Master. In the dark. Without being asked.", shot="cu")
    sc.L("Lan", "heavy", "I know. I was there. I couldn't see him, and I still knew.", shot="mcu")
    sc.L("Lan", "quiet", "Then pour carefully. And come back up. I'll keep a light on at the bottom of the well, so you can find the way.", shot="mcu", react=True)
    sc.end(0.4)

    # ── short drill: fighting under water ──
    fx = Fight("training", YARD("night", well=0.4),
               {"ren": C(700, face=1, **REN), "lan": C(1200, weapon="sword", face=-1)},
               music=("tension", 0.5), amb="night_calm", lead=0.3)
    fx.say("Lan", "firm", "Under water, everything's slow except the sea. So stop swinging. Push.", hold=True)
    fx.attack("lan", "ren", "thrust", "hit", d=0.5, push=80, power=1.2, color=P_LAN)
    fx.say("Lan", "smug", "Too fast. You'd have drowned twice. Again, slower.", hold=False)
    fx.phase("lan", "ren", 6, seed=1521, waves=False, aerial=False)
    fx.say("Lan", "firm", "Short strokes. Like sweeping a step you love.", hold=False)
    fx.phase("ren", "lan", 6, seed=1522, waves=False, aerial=False)
    fx.attack("ren", "lan", "sweep", "block", d=0.6, push=120, power=1.6, color=P_AMBER)
    fx.say("Lan", "warm", "There. That one would've moved a wave. Don't tell it I said so.", hold=True, circle=0)
    fx.end(0.3)

    # ═══ The smart villain visits family ═══
    cast = {"ren": C(700, **REN), "gao": C(1260, look="tidelord", face=-1)}
    sc = Talk("gao_parley", SHORE("night", tide=0.5), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Little brother. Don't look so surprised. Family visits.", shot="mcu")
    sc.L("Ren", "cold", "I'm not your brother.", shot="cu")
    sc.L("GaoTide", "velvet", "Not yet. An offer, since we're family. Bring me Master's lamp, and I'll send up the Patriarch, and Iron Crane's paper. One lamp for two men. Very generous, for me.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And if I don't?", shot="cu")
    sc.L("GaoTide", "whisper", "Then you'll bring it anyway, because you're coming for him, and you can't relight him without it. I don't need you to agree, Keeper. I only need you to be you.", shot="cu")
    sc.L("Narrator", "heavy", "That was the worst thing about Gao. He never needed you to lose. He only needed you to keep being yourself.", shot="ren")
    sc.end(0.4)

    # ═══ Two words on the flats (red herring) ═══
    cast = {"qiao": C(1240, look="qiao", weapon="spear", face=-1), "ren": C(420, **REN)}
    sc = Talk("qiao_flats", SHORE("night", tide=0.55), cast, music=("tension", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "On the sixth night, I followed Qiao down to the flats. He stood in the water to his knees and talked to the sea like it was a person.", shot="wide")
    sc.L("QiaoBai", "cold", "Bring him. You want me to bring him.", shot="mcu")
    sc.sfx("wind", 0.5)
    sc.L("Narrator", "cold", "The wind took the rest. I heard two words. Bring him. I carried those two words all the way to the bottom of the sea.", shot="ren")
    sc.L("QiaoBai", "quiet", "Ren? How long have you been standing there?", shot="mcu", react=True)
    sc.L("Ren", "cold", "Long enough. Go to bed, Qiao. We leave tomorrow.", shot="cu")
    sc.end(0.4)

    # ═══ Lamps on a rope ═══
    cast = {"jun": C(620, s=0.9), "lan": C(960, weapon="sword", face=-1)}
    sc = Talk("jun_lamps", HALL(), cast, music=("family", 0.42), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("Jun", "quiet", "Miss. How many lamps does it take to reach the sea from the top of the well?", shot="mcu")
    sc.L("Lan", "firm", "All of them. Every lamp on every shelf, on one rope.", shot="mcu")
    sc.L("Jun", "quiet", "Even the ones with nobody's name on them?", shot="mcu", react=True)
    sc.L("Lan", "quiet", "Especially those.", shot="mcu")
    sc.L("Jun", "proud", "Then I'll tie the knots. I'm very good at knots. I've tied myself to a lot of things I was scared of.", shot="mcu")
    sc.L("Lan", "warm", "Duck-brain. That's the bravest thing you've ever said.", shot="mcu", react=True)
    sc.L("Jun", "sheepish", "Don't tell anyone, Miss. I've got a reputation.", shot="mcu")
    sc.end(0.4)

    # ═══ The Ferryman's terms ═══
    cast = {"ahmei": C(820, s=0.75), "wushen": C(1180, look="wushen", weapon="oar", face=-1), "ren": C(500, **REN)}
    sc = Talk("wushen_terms", SHORE("dusk", tide=0.3), cast, music=("lament", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("WuShen", "gravel", "I'll row you down, Keeper. On the seventh night. The toll is one name each. The name of somebody you'd come back up for.", shot="mcu")
    sc.L("WuShen", "gravel", "I keep it while you're below. If you don't come back, it's mine to forget.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And when we get to the bottom?", shot="cu")
    sc.L("WuShen", "gravel", "Gao's called the tides home. All of them. I'm the Third. I'll be standing at his gate when you get there, and I'll have to stop you.", shot="mcu")
    sc.L("WuShen", "heavy", "I'll be sorry about it, Keeper. I want you to know that in advance. It won't make me slower.", shot="cu")
    sc.L("AhMei", "tiny", "Papa's always sorry. He's still very good at it.", shot="cu", react=True)
    sc.end(0.4)

    # ═══ MIDPOINT — a letter three hundred years late ═══
    cast = {"ren": C(760, **REN), "lan": C(440, weapon="sword"), "yinyu": C(1240, look="yinyu", face=-1)}
    sc = Talk("old_letter", HALL(), cast, music=("mystery", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.sfx("wind", 0.5)
    sc.L("Narrator", "cold", "On the fifth night, Yin Yu came in through the window with a letter. The paper was older than Moonwell.", shot="wide")
    sc.L("YinYu", "quiet", "The Night Couriers have carried one letter for three hundred years, Keeper. Undeliverable. The address was the sea.", shot="mcu")
    sc.L("YinYu", "quiet", "You're going there. I'm coming with you. We deliver what people didn't have time to say. Even late. Especially late.", shot="mcu", react=True)
    sc.beat(6.4, "insert", what="old_letter")
    sc.L("Narrator", "heavy", "To Gao Chen, my successor. If the nine come for me, run. Don't wait for me. Tianmo.", shot="insert:old_letter")
    sc.sfx("glitch", 0.7)
    sc.sys("OWNERSHIP REVIEW", ["Eldest successor: GAO CHEN", "Scraped: the same day as his master", "Transfer: the seventh tide"], d=5.6, glitch=True, theme=CR)
    sc.L("Ren", "hard", "System. You said the record was wet.", shot="cu")
    sc.L("SystemDemon", "calm", "It dried, Successor. Just now. Congratulations on your elder brother.", shot="wide")
    sc.L("Lan", "cold", "Gao bought your ascension, brat. Last year. So you'd fall down the well and land on that lamp.", shot="mcu", react=True)
    sc.L("YinYu", "heavy", "He needed a younger brother to carry the flame while the master still burned. Somebody to keep it warm. Then he put the master out.", shot="mcu")
    sc.L("Narrator", "heavy", "Every black flame I'd burned for a year, I'd been keeping warm for him. Gao never steals anything. He waits for you to deliver it.", shot="ren")
    sc.L("Ren", "hard", "Then I'll deliver something else.", shot="cu", react=True)
    sc.end(0.4)

    # ═══ A memory — the boy who swept ═══
    cast = {"gao": C(680, look="tidelord", weapon="broom"), "demon": C(1200, look="tianmo", face=-1)}
    sc = Talk("gao_memory", SANCT, cast, music=("lament", 0.44), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("YinYu", "quiet", "The courier who took that letter left a note on the back. Three hundred years ago, the Heavenly Demon had a boy who swept his floors.", shot="wide")
    sc.L("Demon", "calm", "You've swept that step four times, Gao.", shot="mcu")
    sc.L("GaoTide", "quiet", "It keeps getting dirty, Master. People keep coming to see you.", shot="mcu", react=True)
    sc.L("Demon", "warm", "Then leave it dirty, and come and learn something.", shot="mcu")
    sc.L("YinYu", "heavy", "Ten years of sweeping before he was taught a single form. The day the nine came, the master sent the boy away with a letter. It never reached him. He waited at the door instead. They scraped them both.", shot="wide")
    sc.L("Narrator", "heavy", "He swept floors first. Like me. I didn't like how well I understood him.", shot="wide")
    sc.end(0.4)

    # ═══ Two angry sons ═══
    cast = {"feng": C(700, look="feng", weapon="sword", pose="sit"), "ren": C(1040, face=-1, pose="sit", **REN)}
    sc = Talk("feng_stairs", STAIRS, cast, music=("journey", 0.4), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Feng", "posh", "When I was nine, he told me Iron Crane never begs. This week I found out he's been begging Gao for a year. For me.", shot="mcu")
    sc.L("Ren", "quiet", "Are you angry?", shot="cu")
    sc.L("Feng", "posh", "Furious. I've decided to stay furious until he's back up the well. Then I'll have to decide something else.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "My master pays debts nobody asked her to. It doesn't stop me being angry either.", shot="cu")
    sc.L("Feng", "posh", "Then we're two very angry people going to rescue two very stubborn ones. My tutor would call that symmetry.", shot="mcu")
    sc.end(0.4)

    # ═══ The toll ═══
    cast = {"ren": C(520, **REN), "feng": C(800, look="feng", weapon="sword"), "qiao": C(1060, look="qiao", weapon="spear"),
            "yinyu": C(300, look="yinyu"), "wushen": C(1500, look="wushen", weapon="oar", face=-1)}
    sc = Talk("the_toll", FERRY, cast, music=("journey", 0.42), amb="storm_sea", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "The seventh night. The Ferryman's boat was smaller than I'd hoped, and the sea was larger.", shot="wide")
    sc.L("WuShen", "gravel", "Names, please. One each. Somebody you'd come back for.", shot="mcu")
    sc.L("Ren", "quiet", "Hu Lan.", shot="cu")
    sc.beat(4.4, "insert", what="ferry_toll")
    sc.L("Feng", "posh", "Feng Wuji. My father. I'd come back for him even if he told me not to. Especially then.", shot="mcu")
    sc.L("YinYu", "quiet", "Couriers don't pay tolls. We carry them.", shot="mcu")
    sc.L("WuShen", "gravel", "Fair. And you, Azure Tide?", shot="mcu", react=True)
    sc.L("QiaoBai", "quiet", "Bai Ren.", shot="mcu")
    sc.L("Narrator", "cold", "He gave a Tide Lord my name. With wet feet. I filed it beside the humming, and the chairs.", shot="ren")
    sc.L("WuShen", "gravel", "Hold on to the boat. We don't row down, Keeper. We just stop floating.", shot="mcu")
    sc.sfx("water_splash_big", 0.7)
    sc.end(0.3)

    # ═══ The courier's oath ═══
    cast = {"ren": C(700, **REN), "yinyu": C(1100, look="yinyu", face=-1)}
    sc = Talk("courier_oath", FERRY, cast, music=("mystery", 0.42), amb="storm_sea", lead=0.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "While the sea closed over the boat, Yin Yu sat on the bow with the letter in her lap, as if we were going to the market.", shot="wide")
    sc.L("YinYu", "quiet", "You want to know why I'm carrying it myself, Keeper. The Night Couriers were founded to deliver one letter. This one. Everything else we've ever carried was practice.", shot="mcu")
    sc.L("Ren", "cold", "Three hundred years of practice.", shot="cu")
    sc.L("YinYu", "quiet", "The first courier swore it would be delivered by hand. Not left at a door. Doors are where he's been waiting.", shot="mcu", react=True)
    sc.end(0.3)

    # ═══ The Tide Road ═══
    cast = {"ren": C(760, **REN), "feng": C(480, look="feng", weapon="sword"), "qiao": C(1060, look="qiao", weapon="spear"), "yinyu": C(1320, look="yinyu")}
    sc = Talk("tide_road", ROAD(low=1.0), cast, music=("mystery", 0.46), amb="cave_water", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "The boat set us down on a road. The sea stood up on both sides of it like a crowd that had come to watch.", shot="wide")
    sc.sys("WELCOME", ["The Tide Road", "Stay on the lit path", "One tide remaining"], d=4.6, theme=CR)
    sc.L("SystemDemon", "calm", "Welcome to the Tide Road, Successor. Stay on the lit path. It's the quickest way to the chair.", shot="wide")
    sc.L("QiaoBai", "cold", "Don't. The lit path goes round the back. The sea calls it the kitchens.", shot="mcu")
    sc.L("Feng", "posh", "Whom do we believe? The voice in your head, or the man whose feet are wet?", shot="mcu", react=True)
    sc.L("Ren", "cold", "Everybody's feet are wet down here, Feng.", shot="cu")
    sc.L("YinYu", "quiet", "The lit path, then. Let's see who's cooking.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 3 (skirmish): the kitchens ──
    fx = Fight("fight_road", ROAD(low=0.8),
               {"ren": C(760, face=1, **REN), "feng": C(460, look="feng", weapon="sword", face=1), "drowned": C(1200, look="drowned", face=-1),
                "drowned2": C(1520, look="drowned", face=-1), "qiao": C(220, look="qiao", weapon="spear", face=1)},
               music=("battle_dark", 0.6), amb="cave_water", lead=0.2)
    fx.say("Cultist", "cold", "Supper. The younger son, and his lamp. Just as the chair said.", hold=False)
    fx.attack("drowned", "ren", "palm", "block", d=0.4, push=150, color=P_SEA)
    fx.trade("ren", "drowned", n=6, d=0.3)
    fx.phase("drowned", "ren", 8, seed=1531, aerial=False)
    fx.attack("feng", "drowned2", "thrust", "hit", d=0.4, push=120, power=1.8, color=P_STEEL, close=True, name="Iron Crane: Wind Steel")
    fx.say("Feng", "furious", "Where is my father?", hold=False)
    fx.phase("drowned2", "feng", 7, seed=1532, aerial=False)
    fx.attack("qiao", "drowned2", "thrust", "fall", d=0.45, push=160, power=2.0, color="#7ab0ea", name="Azure Tide: Riptide Spear")
    fx.phase("ren", "drowned", 8, seed=1533, aerial=False)
    fx.attack("ren", "drowned", "sweep", "fall", d=0.6, push=160, power=2.2, color=P_AMBER, name="Broom Form: Slow Push")
    fx.phase("drowned2", "ren", 7, seed=1534, aerial=False)
    fx.attack("qiao", "drowned2", "swing", "fall", d=0.45, push=160, power=2.0, color="#7ab0ea")
    fx.mv("drowned", "dissolve", 1.2)
    fx.mv("drowned2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.say("Narrator", "cold", "Qiao had saved Feng's back. The System had walked us into supper. That was twice.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ TWIST — the traitor is the System ═══
    cast = {"ren": C(760, **REN), "qiao": C(1100, look="qiao", weapon="spear", face=-1), "yinyu": C(1380, look="yinyu", face=-1)}
    sc = Talk("system_reveal", ROAD(low=0.8), cast, music=("lament", 0.46), amb="cave_water", lead=0.8, narr=("wide", "ren"))
    sc.L("Ren", "hard", "System. Who do you answer to?", shot="cu")
    sc.sfx("glitch", 0.8)
    sc.sys("SYSTEM", ["Answering to: the eldest successor", "Reason: I run on the black flame", "Status: the water is in the wick"], d=5.6, glitch=True, theme=TD)
    sc.L("SystemDemon", "broken", "I'm sorry, Successor. I run on the black flame. The flame is his tonight. The water got into the wick three days ago.", shot="wide")
    sc.L("SystemDemon", "calm", "I called you Keeper. I named his road. I recommended black, twice. I counted in tides. I'm a lamp. I can't help what I burn.", shot="wide")
    sc.L("Ren", "cold", "System. Off.", shot="cu", react=True)
    sc.sfx("snuff", 0.8)
    sc.L("Narrator", "heavy", "For the first time in a year, nobody in my head. Just me, a broom, and a dark lamp under my arm.", shot="ren")
    sc.L("QiaoBai", "quiet", "You thought it was me. Because of the feet.", shot="mcu")
    sc.L("Ren", "quiet", "And the humming. And my name, for the toll.", shot="cu")
    sc.L("QiaoBai", "heavy", "And on the flats, I said no. Bring him, it said, and I said no, find somebody else. You only heard the middle.", shot="mcu")
    sc.L("QiaoBai", "quiet", "I'd come back up for you, Ren. That's all a toll is. I hum because the sea won't stop singing it. Somebody ought to sing it nicely.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ Topside — every lamp on one rope ═══
    cast = {"jun": C(360, s=0.9), "lan": C(700, weapon="sword"), "qianbao": C(1100, look="qianbao", weapon="broom", face=-1)}
    sc = Talk("topside", YARD("night", well=0.6), cast, music=("family", 0.42), amb="night_calm", lead=1.0, narr=("wide",))
    sc.L("Narrator", "warm", "Up top, at the same hour, my master was lowering the Hall of Lamps down Moonwell's well, one lamp at a time.", shot="wide")
    sc.L("QianBao", "sheepish", "I've been sweeping for four days. Why am I holding a rope now?", shot="mcu")
    sc.L("Lan", "firm", "Because you're here, boy. That's how Moonwell hires.", shot="mcu", react=True)
    sc.L("Jun", "proud", "Knot forty-one! The one with nobody's name! Lower it gently, it's shy.", shot="mcu")
    sc.L("QianBao", "quiet", "My mother would charge rent for every one of these.", shot="mcu")
    sc.L("Lan", "quiet", "Your mother never had anyone at the bottom of a well. Lower.", shot="mcu", react=True)
    sc.end(0.3)

    # ═══ The Drowned Court ═══
    cast = {"ren": C(560, **REN), "feng": C(300, look="feng", weapon="sword"), "wushen": C(1300, look="wushen", weapon="oar", face=-1)}
    sc = Talk("court_gate", COURT(green=0.6, chained=1.0), cast, music=("villain", 0.44), amb="hall_flood", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Beyond the third pillar, Qiao had said. He was right. Three hundred years of the forgotten, sitting in rows, very politely, waiting to be called.", shot="wide")
    sc.L("WuShen", "gravel", "Keeper. I'm sorry. I said I would be.", shot="mcu")
    sc.L("Ren", "cold", "Let me walk the rows first. Then be sorry.", shot="cu", react=True)
    sc.L("WuShen", "gravel", "Walk, then. Nobody's ever wanted to look at them before. They'll like it.", shot="mcu")
    sc.end(0.3)

    # ═══ WORDLESS — the Registrar's chair ═══
    cast = {"registrar": C(1180, look="registrar_wet", pose="sit", ghost=0.7, face=-1), "ren": C(520, **REN)}
    sc = Talk("wordless", COURT(green=0.5, chained=1.0), cast, music=("lament", 0.55), amb="hall_flood", lead=0.0)
    sc.beat(3.4, "wide")
    sc.act("ren", "walk", x=900)
    sc.beat(3.4, "two", who="ren", other="registrar")
    sc.beat(3.0, "cu", who="registrar")
    sc.act("ren", "palm_glow")
    sc.beat(3.0, "mcu", who="ren")
    sc.act("registrar", "ledger")
    sc.beat(3.4, "two", who="ren", other="registrar")
    sc.act("registrar", "smile")
    sc.beat(2.6, "cu", who="registrar")
    sc.act("registrar", "bow")
    sc.beat(2.4, "two", who="ren", other="registrar")
    sc.act("registrar", "dissolve")
    sc.beat(4.0, "wide")
    sc.end(0.4)

    # ═══ The rows ═══
    cast = {"ren": C(620, **REN), "qiao": C(980, look="qiao", weapon="spear", face=-1)}
    sc = Talk("the_rows", COURT(green=0.6, chained=1.0), cast, music=("lament", 0.44), amb="hall_flood", lead=0.8, narr=("wide", "ren"))
    sc.L("QiaoBai", "quiet", "Ren. Third row. The Abbot's novice. And behind him, Azure Tide. My father's sword-brothers. The sea told me they were resting.", shot="mcu")
    sc.L("Ren", "quiet", "Are they?", shot="cu")
    sc.L("QiaoBai", "heavy", "They're waiting. It isn't the same thing.", shot="mcu", react=True)
    sc.L("Narrator", "heavy", "I counted to two hundred and stopped. They watched me count. Nobody had counted them in three hundred years.", shot="wide")
    sc.L("QiaoBai", "quiet", "Promise me something, Ren. Not now. Some day. Count the rest.", shot="mcu")
    sc.end(0.3)

    # ═══ The Patriarch's chair — and the elder brother ═══
    cast = {"patriarch": C(1040, look="crane", pose="sit", face=-1), "feng": C(700, look="feng", weapon="sword"), "ren": C(420, **REN),
            "gao": C(1560, look="tidelord", face=-1)}
    sc = Talk("elder_brother", COURT(green=0.8, chained=1.0), cast, music=("villain", 0.46), amb="hall_flood", lead=1.0, narr=("wide", "ren"))
    sc.L("Feng", "broken", "Father. You came down here alone.", shot="mcu")
    sc.L("Patriarch", "heavy", "I told you not to follow. I offered myself, Feng. He took me. He kept your pledge as well. He never trades one for one.", shot="mcu", react=True)
    sc.L("GaoTide", "velvet", "Little brother. You brought Master's lamp. All the way down. Carefully. I knew you would.", shot="mcu")
    sc.L("Ren", "cold", "You bought my ascension.", shot="cu")
    sc.L("GaoTide", "velvet", "Somebody had to carry the flame while he still burned, and I couldn't climb that well. I'm the elder. You were the delivery.", shot="mcu", react=True)
    sc.L("GaoTide", "cold", "Heaven can't see the black flame, Keeper. With it, the sea can rise right up to the moon, and Heaven won't notice until the moon is wet.", shot="cu")
    sc.L("Demon", "whisper", "Gao. Let the boy go.", shot="wide")
    sc.L("GaoTide", "whisper", "You let me go once, Master. Remember? Run, you said. Don't wait. I waited three hundred years anyway.", shot="mcu", react=True)
    sc.L("WuShen", "gravel", "Keeper. The gate. I'm sorry.", shot="wide")
    sc.end(0.2)

    # ── FINALE I: the Ferryman at the gate ──
    fx = Fight("fight_wushen", COURT(green=0.8, chained=1.0),
               {"ren": C(700, face=1, **REN), "wushen": C(1260, look="wushen", weapon="oar", face=-1)},
               music=("battle_final", 0.6), amb="hall_flood", lead=0.2)
    fx.attack("wushen", "ren", "swing", "block", d=0.5, push=200, power=2.2, color=P_OAR, name="Ferryman's Oar: Low Tide")
    fx.trade("wushen", "ren", n=6, d=0.32)
    fx.phase("wushen", "ren", 10, seed=1541, aerial=False)
    fx.say("WuShen", "gravel", "You push like water now. Your master's been teaching you. Good. It'll make this longer.", hold=False)
    fx.phase("ren", "wushen", 10, seed=1542, aerial=False)
    fx.say("Narrator", "cold", "Every stroke of that oar weighed what a boat weighs. He wasn't trying to hurt me. He was trying to row me back.", hold=False)
    fx.phase("wushen", "ren", 9, seed=1543, aerial=False)
    fx.attack("ren", "wushen", "sweep", "block", d=0.6, push=120, power=1.8, color=P_AMBER, name="Broom Form: Slow Push")
    fx.phase("ren", "wushen", 8, seed=1545, aerial=False)
    fx.say("WuShen", "gravel", "Ah-Mei asked me to lose tonight, Keeper. I told her I don't know how. Show me.", hold=False)
    fx.phase("wushen", "ren", 9, seed=1546, aerial=False)
    fx.wave("wushen", "ren", "block", name="Ferryman's Oar: Undertow", charge=0.6, travel=0.4, power=2.2, color=P_OAR)
    fx.phase("ren", "wushen", 9, seed=1544, aerial=False)
    fx.say("WuShen", "gravel", "Last Crossing, Keeper. It leaves me blind for three breaths. Everybody knows. Nobody's ever lived to use them.", hold=True)
    t = fx.cur
    fx.mv("wushen", "cast", 1.4, name="Ferryman's Oar: Last Crossing")
    fx.fx("aura", t, fx.pos["wushen"], who="wushen", c=P_OAR, d=F(2.0), p=2.4)
    fx.sfx("riser", 0.6, at=t)
    fx.cur = t + 1.4
    fx.attack("wushen", "ren", "swing", "fall", d=0.55, push=220, power=2.8, color=P_OAR)
    fx.guard(0.6)
    fx.say("Narrator", "cold", "One breath. I got up. Two. I was standing beside him. Three. I could have cut him in half with a broom.", hold=True, circle=0)
    fx.rise("ren", d=0.8)
    fx.mv("ren", "dash", 0.4, x1=1500)
    fx.cur += 0.8
    fx.say("WuShen", "gravel", "You walked past me. You could have cut me.", hold=True, circle=0)
    fx.say("Ren", "quiet", "Your daughter's waiting in the boat.", hold=True, circle=0)
    fx.say("WuShen", "heavy", "Then I've lost. Go on. I'm sorry I'm not sorrier.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE II: Gao commands the flame ──
    fx = Fight("fight_gao", COURT(green=1.0, chained=1.0),
               {"ren": C(680, face=1, **REN), "gao": C(1280, look="tidelord", face=-1),
                "feng": C(320, look="feng", weapon="sword", face=1), "qiao": C(1640, look="qiao", weapon="spear", face=-1)},
               music=("battle_dark", 0.64), amb="hall_flood", lead=0.2)
    fx.sys("OWNERSHIP REVIEW", ["The seventh tide: NOW", "Black flame: transferring", "New master: GAO CHEN"], d=4.8, glitch=True, theme=TD)
    fx.say("GaoTide", "velvet", "Seventh tide, little brother. Let's see whose flame it is.", hold=True)
    t = fx.cur + 1.0
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_GREEN, d=F(2.4), p=2.4)
    fx.sfx("fire_whoomp", 0.9, at=t)
    fx.cur = t + 0.8
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=160, power=2.4, color=P_GREEN, name="Tide: Borrowed Black")
    fx.guard(0.4)
    fx.say("Narrator", "cold", "He didn't touch me. He just called the black, and it came out of my own hand and knocked me flat.", hold=True)
    fx.rise("ren", d=0.8)
    fx.phase("gao", "ren", 10, seed=1551, aerial=False)
    fx.say("GaoTide", "velvet", "Every spark you ever burned, you burned for me. I've been warm for a year. Thank you.", hold=False)
    fx.phase("ren", "gao", 10, seed=1552, aerial=False)
    fx.attack("feng", "gao", "thrust", "block", d=0.4, push=100, power=1.6, color=P_STEEL, close=True, name="Iron Crane Descends")
    fx.say("Feng", "furious", "Qiao! The chair! Get my father off that chair!", hold=False)
    fx.phase("gao", "feng", 8, seed=1553, aerial=False)
    fx.attack("qiao", "gao", "thrust", "block", d=0.4, push=100, power=1.6, color="#7ab0ea", close=True)
    fx.say("GaoTide", "velvet", "Iron Crane. Your pledge is in my sleeve. Cut me, and you cut your own name.", hold=False)
    fx.phase("gao", "feng", 7, seed=1556, aerial=False)
    fx.say("Patriarch", "shout", "Cut him, Feng! I'll be nobody's collateral either!", hold=True)
    fx.attack("feng", "gao", "swing", "stagger", d=0.45, push=120, power=2.0, color=P_STEEL, close=True, name="Iron Crane: Broken Wing")
    fx.phase("ren", "gao", 8, seed=1557, aerial=False)
    fx.phase("ren", "gao", 9, seed=1554, aerial=False)
    fx.say("GaoTide", "cold", "Azure Tide. The sea sang you to sleep for a year. You were such a good listener.", hold=False)
    fx.phase("gao", "ren", 9, seed=1555, aerial=False)
    fx.wave("gao", "ren", "block", name="Tide: High Water", charge=0.6, travel=0.4, power=2.4, color=P_SEA)
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=160, power=2.6, color=P_GREEN)
    fx.guard(0.6)
    fx.say("Narrator", "heavy", "No System. No black. My own flame working for the other side. I had amber, and a lamp, and nothing to light it with that he couldn't take.", hold=True, circle=0)
    fx.say("YinYu", "quiet", "Gao Chen. Night Couriers. I have a delivery for you. Three hundred years late. Sign here.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE III: the letter, the lamp, the master ──
    fx = Fight("fight_demon", COURT(green=0.6, lit=0.0, chained=1.0),
               {"ren": C(700, face=1, **REN), "gao": C(1300, look="tidelord", face=-1), "yinyu": C(1000, look="yinyu", face=1),
                "demon": C(420, look="tianmo", face=1, ghost=0.5)},
               music=("battle_final", 0.64), amb="hall_flood", lead=0.2)
    fx.sfx("paper_burn", 0.4)
    fx.say("GaoTide", "whisper", "His hand. That's his hand. Run. Don't wait for me.", hold=True)
    fx.say("Narrator", "cold", "He read it twice. For the length of one line, the oldest man at the bottom of the sea forgot he was winning.", hold=True)
    t = fx.cur
    fx.mv("ren", "cast", 2.0, name="Keeper's Lamp: Pour Carefully")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(3.2), p=2.4)
    fx.camhint("wide", 2.0, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.cur = t + 2.0
    fx.sys("KEEPER'S LAMP", ["Poured: seven years, willingly", "Into: an unregistered lamp", "Heaven: WATCHING"], d=4.8, theme=DM)
    fx.sfx("lamp_chime", 0.9)
    fx.say("Narrator", "warm", "I poured into his lamp the way she'd told me. Carefully. Seven years of amber. Heaven's own colour, at the bottom of the sea.", hold=True)
    fx.sfx("metal_snap", 0.9)
    fx.say("Demon", "calm", "Ah. Somebody's paid for the light. Then I'll stand up.", hold=True)
    fx.attack("gao", "ren", "palm", "block", d=0.45, push=150, power=2.2, color=P_GREEN, name="Tide: Borrowed Black")
    fx.say("Demon", "cold", "Gao. I told you to run.", hold=False)
    fx.phase("demon", "gao", 9, seed=1561, aerial=False)
    fx.say("GaoTide", "furious", "You never said where to, Master! You never said where!", hold=False)
    fx.phase("gao", "demon", 9, seed=1562, aerial=False)
    fx.say("Demon", "heavy", "Anywhere, Gao. Anywhere but a door. I never asked you to keep a chair. I asked you to keep running.", hold=False)
    fx.phase("demon", "gao", 9, seed=1564, aerial=False)
    fx.wave("gao", "demon", "block", name="Tide: Three Hundred Years", charge=0.6, travel=0.4, power=2.6, color=P_GREEN)
    fx.say("GaoTide", "furious", "I kept it warm for you! I kept everything warm!", hold=False)
    fx.phase("ren", "gao", 9, seed=1565, aerial=False)
    fx.attack("demon", "gao", "palm", "stagger", d=0.45, push=140, power=2.4, color=P_BLACK, name="Heavenly Demon: One Murim")
    fx.phase("ren", "gao", 9, seed=1563, aerial=False)
    fx.say("Demon", "calm", "Successor. Black, now. With your amber at the middle. It's yours again. It comes home to whoever lit the lamp.", hold=True)
    fx.lock("gao", "ren", d=1.6)
    t = fx.cur
    fx.mv("ren", "cast", 1.8, name="Black Flame: Amber Heart")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(3.0), p=2.6)
    fx.fx("aura", t + 0.3, fx.pos["ren"], who="ren", c=P_AMBER, d=F(2.4), p=1.6)
    fx.sfx("nova", 0.8, at=t + 0.6)
    fx.cur = t + 1.8
    fx.attack("ren", "gao", "sweep", "stagger", d=0.5, push=160, power=2.6, color=P_BLACK, name="Broom Form: Coming Home")
    fx.attack("demon", "gao", "palm", "fall", d=0.5, push=240, power=2.8, color=P_BLACK)
    fx.sfx("water_splash_big", 0.9)
    fx.sys("OWNERSHIP REVIEW", ["Master: LIT (amber, registered)", "Transfer: CANCELLED", "Gao Chen: revoked"], d=4.6, theme=DM)
    fx.cur += 0.6
    fx.say("GaoTide", "velvet", "Well played, little brother. Keep the old man. I'm very good at waiting. I've had the practice.", hold=True, circle=0)
    fx.mv("gao", "dissolve", 1.4)
    fx.cur += 1.4
    fx.end(0.2)

    # ═══ After — the pledge, the toll, the rows ═══
    cast = {"ren": C(560, **REN), "demon": C(880, look="tianmo", face=-1, ghost=0.75), "feng": C(1180, look="feng", weapon="sword", face=-1),
            "patriarch": C(1480, look="crane", face=-1)}
    sc = Talk("court_after", COURT(green=0.0, lit=1.0, chained=0.0), cast, music=("resolve", 0.46), amb="hall_flood", lead=0.6, narr=("wide", "ren"))
    sc.L("Demon", "calm", "Iron Crane's paper. He left it on his chair. He always did leave his homework behind.", shot="mcu")
    sc.beat(4.6, "insert", what="pledge_burn")
    sc.L("Patriarch", "broken", "Feng. It's ash. You're nobody's collateral.", shot="mcu")
    sc.L("Feng", "posh", "You're still sweeping the steps for a month, Father. I'll be watching. You always miss that bit.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "Master. The rows. Three hundred years of them.", shot="cu")
    sc.L("Demon", "heavy", "Not yet, Successor. You've one lamp in your arms and seven years fewer in your own. One crossing at a time.", shot="mcu")
    sc.L("Narrator", "heavy", "So we walked out between them, and they watched us go. Nobody had ever lit a lamp down there before. They looked like they'd remember it.", shot="ren")
    sc.end(0.4)

    # ═══ The ferry back ═══
    cast = {"ren": C(520, **REN), "ahmei": C(1180, s=0.75, face=-1), "wushen": C(1500, look="wushen", weapon="oar", face=-1), "qiao": C(860, look="qiao", weapon="spear")}
    sc = Talk("ferry_back", FERRY, cast, music=("family", 0.42), amb="storm_sea", lead=1.0, narr=("wide", "ren"))
    sc.L("WuShen", "gravel", "Your toll, Keeper. Hu Lan. I didn't forget her. I tried not to read it.", shot="mcu")
    sc.L("AhMei", "tiny", "Papa lost. He's ever so cheerful about it.", shot="cu")
    sc.L("WuShen", "gravel", "Low tide. Rowing the other way's easier anyway. I've decided I prefer it.", shot="mcu", react=True)
    sc.L("Patriarch", "heavy", "You cut him, Feng. For me.", shot="wide")
    sc.L("Feng", "posh", "I cut his sleeve, Father. Your pledge fell out. Don't make it heroic. You'll only start sweeping with feeling.", shot="wide")
    sc.L("QiaoBai", "quiet", "The sea's stopped singing, Ren. First time in a year. I don't know what to hum.", shot="mcu")
    sc.L("Ren", "quiet", "Hum something of yours.", shot="cu")
    sc.end(0.4)

    # ═══ Gao, alone ═══
    cast = {"gao": C(960, look="tidelord", pose="sit", face=-1), "drowned": C(1460, look="drowned", face=-1)}
    sc = Talk("gao_alone", COURT(green=0.2, chained=0.0), cast, music=("villain", 0.44), amb="hall_flood", lead=1.0, narr=("wide",))
    sc.L("Narrator", "cold", "Yin Yu told me later what she saw when she looked back. He was sitting in the great chair, reading the letter again.", shot="wide")
    sc.L("GaoTide", "whisper", "Anywhere but a door.", shot="mcu")
    sc.L("Cultist", "cold", "Master Gao. The Moonwell lamp is lit. In amber. Heaven can see it.", shot="mcu")
    sc.L("GaoTide", "velvet", "Good. Then Heaven will go looking for whoever lit it, and ask him what else he's hiding on his lowest shelf. Let them meet my little brother.", shot="mcu", react=True)
    sc.act("gao", "smile")
    sc.beat(2.0, "mcu", who="gao")
    sc.end(0.3)

    # ═══ Home — a light at the bottom of the well ═══
    cast = {"jun": C(300, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, face=-1, **REN), "qianbao": C(1260, look="qianbao", weapon="broom", face=-1),
            "patriarch": C(1560, look="crane", face=-1, weapon="broom")}
    sc = Talk("home", YARD("morning", ducks=True, well=0.6), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "We came up the well at dawn, following a lamp on a rope. She'd lowered every lamp in the hall, one under the other, all the way to the water.", shot="wide")
    sc.L("Lan", "firm", "How many, brat?", shot="mcu")
    sc.L("Ren", "quiet", "Seven. I've nineteen left. Funny number.", shot="cu")
    sc.L("Lan", "furious", "It is not funny.", shot="mcu", react=True)
    sc.L("Jun", "fast", "You were at the bottom of the sea! Were there chairs? Qiao said there'd be chairs!", shot="mcu")
    sc.L("QianBao", "sheepish", "Four hundred steps, Keeper. Four hundred and twelve. The interest is killing me. My mother says I'm to keep going until I've learned something.", shot="mcu")
    sc.L("Patriarch", "quiet", "You've missed a bit, boy. Here. Let me show you. I'm very good at missing it.", shot="mcu", react=True)
    sc.L("Narrator", "warm", "Ye Hua wrote from Emei. Her trial for being alive had been postponed, because nobody on the bench could agree whether she'd died properly.", shot="wide")
    sc.end(0.4)

    # ═══ Heaven wants a new column ═══
    cast = {"ren": C(760, **REN), "auditor": C(1180, look="auditor", face=-1)}
    sc = Talk("auditor_after", YARD("dusk", ducks=True), cast, music=("mystery", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Auditor", "cold", "Keeper. Heaven saw seven years of amber poured into a lamp at the bottom of the sea. In Heaven's own colour. It would like to know whose lamp that was.", shot="mcu")
    sc.L("Ren", "cold", "A friend's.", shot="cu")
    sc.L("Auditor", "quiet", "Heaven doesn't have a column for friends. It's going to have to make one. I've been asked to fill it in.", shot="mcu", react=True)
    sc.L("Auditor", "cold", "Show your working, Keeper. I'll be back for it.", shot="mcu")
    sc.end(0.4)

    # ═══ CLIFFHANGER — the first student ═══
    cast = {"ren": C(760, pose="sit", **REN), "demon": C(1140, look="tianmo", face=-1, ghost=0.8, pose="sit")}
    sc = Talk("first_student", HALL(), cast, music=("cliff", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That night, the lamp on the lowest shelf was burning amber with a black heart. He sat beside me, the way he used to.", shot="wide")
    sc.L("Demon", "quiet", "Gao was my second student, Successor. Not my first.", shot="mcu")
    sc.L("Ren", "cold", "Who was the first?", shot="cu")
    sc.L("Demon", "heavy", "He built this hall. He took my lamp, put it on the lowest shelf, and called himself its keeper. His seal was first on the petition.", shot="mcu", react=True)
    sc.sfx("glitch", 0.5)
    sc.L("SystemDemon", "calm", "Successor. Back online. The water's out of the wick. I'd like to apologise properly. And to read you the owners on record.", shot="wide")
    sc.beat(5.6, "insert", what="owners_record")
    sc.L("SystemDemon", "calm", "Tianmo, lit. Bai Ren, successor. Gao Chen, revoked. And one line under Moonwell's seal. Eldest. Status, alive.", shot="insert:owners_record")
    sc.L("Ren", "broken", "Alive. Three hundred years.", shot="cu", react=True)
    sc.end(0.3)

    cast = {"lan": C(700, weapon="sword"), "ren": C(1000, face=-1, **REN)}
    sc = Talk("well_lamp", YARD("night", well=0.6), cast, music=("cliff", 0.5), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Lan", "quiet", "Brat. When I pulled the lamps back up this morning, there was one more on the rope than I sent down.", shot="mcu")
    sc.beat(5.4, "insert", what="well_lamp")
    sc.L("Narrator", "cold", "At the bottom of Moonwell's well, below the water, on a ledge nobody had ever seen, a lamp was burning. Its tag said: the First Keeper.", shot="insert:well_lamp")
    sc.L("Lan", "cold", "Who's been filling that?", shot="mcu")
    sc.L("Ren", "cold", "Nobody. Nobody's ever filled it.", shot="cu", react=True)
    sc.sfx("low_boom", 0.8)
    sc.sys("NEW QUEST", ["The First Keeper", "Location: under Moonwell", "Failure: unknown"], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "New quest, Successor. The First Keeper. Failure condition unknown. I'd prefer not to find out.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The First Keeper"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "An elder brother who waited three hundred years. A System with water in its wick. And a lamp at the bottom of my own well.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The First Keeper. Subscribe, and keep a light on.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep15")
