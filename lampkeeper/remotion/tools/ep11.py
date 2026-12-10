#!/usr/bin/env python3
"""Episode 11 — "Ascension" — the director script.

    python3 tools/ep11.py && python3 tools/make_audio.py tools/cues/ep11.json

Story spine (the Heavenly Demon road begins — and nobody, not even the System, knows it is his):
  hook      the Gap in Heaven's Ledger: one line scraped so often the paper tore. Then: ASCENSION · BAI REN · TONIGHT.
  fight 1   the Long Road's pallbearers come to carry him (skirmish); a thread of Heaven locks on his wrist
  plant     the nameless lamp on the lowest shelf — Moonwell's first rule: fill it every night, never ask.
            The System: "Unregistered. Not in Heaven's Ledger. Please ignore!" The Alliance Code, Article One:
            "No Keeper of Lamps shall ever cultivate the black flame. (The reason is not to be recorded.)"
  fight 2   midnight: the threads lift him; Gao sends sleeping Qiao as an escort (medium). The System is a shop —
            it "restocks" a product from a lamp that belongs to nobody: DEMONIC QI (TRIAL), 97% of users die.
            It tests him. COMPATIBILITY 131%. MATCH: a DELETED RECORD. The System has no idea who he resembles.
            The black flame casts no light; Heaven's threads lose him; he falls down the well.
  midpoint  the Forgotten Seat. First-life Lan, wordless, sweeping the scraps. The Heavenly Demon: "My lamp, your oil."
            He united orthodox, unorthodox and demonic; nine founders had him scraped out; Moonwell was built as the lock.
            He sits in the empty chair in Ren's head: the shop closes. NEW SYSTEM: ONE MURIM.
  act 3     the demonic sects surface; the Alliance issues the Demon-Hunt Edict; the unorthodox sell tickets.
  fight 3   Young Master Nangong Che vs Ren and a broom — upside down in the well bucket (skirmish)
  twist     Gao bought the ascension so Ren would fall: a war is the sea's best harvest. Yin Yu delivered the sanctuary.
  finale    the Hidden Flame sanctuary: Ren stops both sides; the Patriarch, fair to the end; Gao's drowned dead —
            orthodox and demonic back to back for the first time in three hundred years.
  cliff     the petition that scraped his name: nine seals, and the first is Moonwell's — the First Keeper.
            "You were like me before you ever touched my lamp." NEW QUEST: the Conclave of Nine. 7 days.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep11")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "Cultist": "cultist", "SystemLan": "langhost", "Demon": "demon",
               "YeHua": "yehua", "HeiLang": "heilang", "Nangong": "nangong", "QiaoBai": "qiao"})
QI.update({"gao": "#5fd6e8", "patriarch": "#eef2fa", "guard": "#d8d0e8", "guard2": "#d8d0e8", "cultist": "#3fb8a8", "cultist2": "#3fb8a8",
           "demon": "#ff2a4a", "yehua": "#d03a5a", "heilang": "#e0a040", "nangong": "#a8c8ff", "qiao": "#7ab0ea"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
FLATS = lambda **kw: {"kind": "lowtide", "view": "flats", "tod": "night", **kw}  # noqa: E731
GAP = lambda lit=0: {"kind": "seat", "view": "gap", "tod": "night", "lit": lit}  # noqa: E731
SANCT = lambda lit=1, tod="night": {"kind": "seat", "view": "sanctuary", "tod": tod, "lit": lit}  # noqa: E731
P_AMBER = "#ffd08a"
P_RED = "#ff6a5a"
P_BLACK = "#ff2a4a"  # the black flame's crimson rim
P_GHOST = "#9fdcff"
DM = "demon"


def episode():
    # ═══ COLD OPEN — the Gap ═══
    sc = Talk("hook_open", GAP(0), {}, music=("mystery", 0.46), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("Narrator", "cold", "Heaven keeps a ledger of everyone who ever lived. There is one line in it that has been scraped out so many times, the paper wore through.", shot="wide")
    sc.L("Narrator", "cold", "Three hundred years ago, the man on that line sat every sect in the Murim at one table. Orthodox. Unorthodox. Demonic.", shot="wide")
    sc.L("Narrator", "heavy", "Nobody remembers his name. Not the sects. Not Heaven. Not even my System.", shot="wide")
    sc.end(0.1)

    sc = Talk("hook_hall", YARD("dusk", threads=True), {"ren": C(900, weapon="broom"), "lan": C(560, weapon="sword")},
              music=("tension", 0.46), amb="mountain_wind", lead=0.6, narr=("ren", "wide"))
    sc.sys("ASCENSION · BAI REN", ["Today!", "Departure: midnight.", "Please remain bright!"], d=4.6)
    sc.L("System", "cheerful", "Ascension, Bai Ren! Departure at midnight! Please remain bright!", shot="wide")
    sc.L("Lan", "shout", "Brat! The gate!", shot="mcu")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the Long Road's pallbearers ──
    fx = Fight("hook_fight", YARD("dusk", threads=True),
               {"ren": C(700, weapon="broom", face=1), "cultist": C(1240, look="cultist", face=-1),
                "lan": C(420, weapon="sword", face=1), "cultist2": C(1560, look="cultist", face=-1)},
               music=("fight", 0.6), amb="mountain_wind", lead=0.2)
    fx.say("Cultist", "cold", "Keeper. Your ascension has been paid for. We have come to carry you.", hold=False)
    fx.attack("cultist", "ren", "palm", "block", d=0.4, push=140, color="#3fb8a8")
    fx.trade("ren", "cultist", n=6, d=0.26)
    fx.phase("ren", "cultist", 7, seed=1101, aerial=False)
    fx.attack("lan", "cultist2", "swing", "block", d=0.38, push=120, close=True, color=P_RED)
    fx.phase("lan", "cultist2", 6, seed=1102, waves=False, aerial=False)
    fx.say("Lan", "firm", "Paid for? By whom? I'd like a word with the customer.", hold=False)
    fx.phase("cultist", "ren", 7, seed=1103, aerial=False)
    fx.say("Ren", "cold", "Master, they're not trying to kill me. They're trying to lift me.", hold=False)
    fx.phase("lan", "cultist2", 6, seed=1104, waves=False, aerial=False)
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=110, power=1.8, name="Broom Form: Sweeping")
    fx.attack("lan", "cultist2", "swing", "fall", d=0.45, push=160, power=2.2, color=P_RED, name="Red Kite: First Light")
    fx.mv("cultist", "dissolve", 1.2)
    fx.mv("cultist2", "dissolve", 1.2)
    fx.sfx("water_splash_big", 0.6)
    fx.cur += 1.2
    t = fx.cur
    fx.fx("aura", t, fx.pos["ren"], who="ren", c="#eef4ff", d=F(2.2), p=1.2)
    fx.sfx("jade_chime", 0.7, at=t)
    fx.sys("THREAD ATTACHED", ["Passenger: BAI REN", "Departure: midnight.", "Thank you for choosing Heaven!"], d=4.6, at=t + 0.2)
    fx.cur = t + 0.6
    fx.say("System", "cheerful", "Thread attached! Thank you for choosing Heaven!", hold=True, circle=0)
    fx.end(0.1)

    cast = {"ren": C(760, weapon="broom"), "lan": C(1100, weapon="sword", face=-1)}
    sc = Talk("hook_after", YARD("dusk", threads=True), cast, music=("tension", 0.44), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.act("lan", "palm")
    sc.L("Narrator", "cold", "A white thread had come down out of the dusk and closed around my wrist, light as a hair. My master cut at it three times. The Red Kite went straight through.", shot="wide")
    sc.L("Lan", "furious", "It won't cut.", shot="mcu")
    sc.L("System", "cheerful", "Please don't cut Heaven! It's rude!", shot="wide")
    sc.lamp("ren", "BAI REN", "ASCENSION: TONIGHT", d=4.4, red=True)
    sc.L("Narrator", "heavy", "In my first life, I died at twenty-nine, in a corridor. This time, somebody had bought me a much better room.", shot="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 11 · Ascension"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ The shop ═══
    sc = Talk("quests", YARD("dusk"), {"ren": C(760, weapon="broom")}, music=("system", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.sys("MAIN QUEST", ["Ascend on time!", "Reward: a lovely view!"], d=4.4)
    sc.L("System", "cheerful", "Main quest! Ascend on time! Reward, a lovely view!", shot="wide")
    sc.L("Ren", "cold", "Cancel it.", shot="cu")
    sc.sys("SHOP", ["Cancel ascension", "Price: 20 YEARS", "Payer: HU LAN (her oil)"], d=5.0)
    sc.L("System", "cheerful", "Of course! Cancellation costs twenty years. Hu Lan has exactly twenty years! What a coincidence!", shot="wide")
    sc.L("Ren", "hard", "No.", shot="cu")
    sc.L("System", "cheerful", "Other products are available! Lamp oil. Luck. Forgetting. Would you like to browse?", shot="wide")
    sc.L("Ren", "cold", "Is there anything that Heaven can't find?", shot="cu")
    sc.sys("SHOP · SEARCH", ["'Things Heaven can't find'", "Results: 0", "Restocking soon!"], d=4.6)
    sc.L("System", "cheerful", "Searching! Nothing in stock! We're restocking soon!", shot="wide")
    sc.L("Narrator", "cold", "The Registrar had warned me. Heaven keeps a ledger. That thing keeps a shop. A shop never says no. It only says, not yet.", shot="ren")
    sc.end(0.4)

    # ═══ Lan's offer ═══
    cast = {"lan": C(700, weapon="sword"), "ren": C(1160, weapon="broom", face=-1)}
    sc = Talk("lan_offer", HALL(), cast, music=("family", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Lan", "firm", "Twenty years, brat. I got them yesterday. I'll spend them on whatever I like. I like you. Mostly.", shot="mcu")
    sc.L("Ren", "hard", "No.", shot="cu")
    sc.L("Lan", "furious", "You don't get a vote. I'm your master.", shot="mcu")
    sc.L("Ren", "quiet", "The last time you paid for me, you went into a lamp for fifteen years. I'm not doing that sum again.", shot="cu", react=True)
    sc.beat(1.6, "mcu", who="lan")
    sc.L("Lan", "quiet", "Then think of something rude, brat. You have until midnight.", shot="mcu")
    sc.end(0.4)

    # ═══ The nameless lamp ═══
    cast = {"ren": C(900, weapon="broom")}
    sc = Talk("nameless", HALL(), cast, music=("mystery", 0.42), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Moonwell had one rule older than any of its founders. On the lowest shelf of the Hall, there is a lamp with no name. Fill it every night. Never ask.", shot="wide")
    sc.beat(3.8, "insert", what="nameless_lamp")
    sc.L("Narrator", "cold", "I'd filled it since I was twelve. My own oil, a drop at a time. Nobody had ever told me why.", shot="ren")
    sc.L("Ren", "cold", "System. Whose lamp is this?", shot="cu")
    sc.sys("UNREGISTERED LAMP", ["Owner: —", "Not in Heaven's Ledger.", "Please ignore!"], d=4.6)
    sc.L("System", "cheerful", "Unregistered lamp! It isn't in Heaven's Ledger! Please ignore it!", shot="wide")
    sc.L("Ren", "cold", "Fifteen years, and that's all you've ever said about it.", shot="cu")
    sc.L("System", "cheerful", "Because it isn't anybody! Things that aren't anybody can't be in my catalogue!", shot="wide")
    sc.L("Narrator", "heavy", "I never ignored it. It was the only lamp in the Hall that ever seemed to look back.", shot="ren")
    sc.end(0.4)

    # ═══ The Patriarch — Article One ═══
    cast = {"patriarch": C(1180, look="crane", face=-1), "ren": C(720, weapon="broom"),
            "nangong": C(1500, look="nangong", weapon="sword", face=-1), "feng": C(420, look="feng", weapon="sword")}
    sc = Talk("article_one", YARD("dusk"), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "Keeper. An ascension is the highest honour the Alliance knows. By custom, an Elder must witness it. I've brought a witness. And a young man who insisted.", shot="mcu")
    sc.L("Nangong", "smug", "Nangong Che, of the Nangong clan. A sweeper, ascending before me. Heaven's standards are slipping.", shot="mcu")
    sc.L("Feng", "posh", "Ignore him, Ren. His clothes are very tight. It affects his breathing.", shot="mcu")
    sc.L("Patriarch", "cold", "I also brought you this. You asked me once why the Alliance never let Keepers past the second gate. Read the first page.", shot="mcu", to="ren")
    sc.beat(4.2, "insert", what="alliance_law")
    sc.L("Ren", "cold", "No Keeper of Lamps shall ever cultivate the black flame. Why Keepers?", shot="cu")
    sc.L("Patriarch", "heavy", "Sixty years, I've asked. The answer is always the same. Look above it. One line, scraped out before I was born.", shot="cu", react=True)
    sc.L("Nangong", "smug", "Who cares what sweepers can't do? Heaven's taking him in four hours.", shot="mcu")
    sc.L("Patriarch", "cold", "Young Master. When Heaven takes you, I'll make sure someone cares about it.", shot="mcu")
    sc.end(0.4)

    # ═══ Yin Yu — a note from the sea ═══
    cast = {"ren": C(860, weapon="broom"), "yinyu": C(1360, look="yinyu", face=-1, pose="wall")}
    sc = Talk("yinyu", YARD("night"), cast, music=("mystery", 0.4), amb="night_calm", lead=0.8, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Night Courier. One delivery, Keeper. From the sea. It was very wet. I've dried it, for a small fee.", shot="mcu")
    sc.beat(3.6, "insert", what="gao_note")
    sc.L("Ren", "cold", "Bright lamps go up. Dark ones fall. Choose.", shot="cu")
    sc.L("YinYu", "amused", "Poetry. He's in a good mood. Where will you be at midnight, Keeper? For deliveries.", shot="mcu")
    sc.L("Ren", "cold", "In the Hall. Where I always am.", shot="cu")
    sc.L("YinYu", "quiet", "Good. I like to know where everybody is.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "In two years, Yin Yu had never once asked me where I'd be. She'd always already known.", shot="ren")
    sc.end(0.4)

    # ═══ Jun and Feng — the last four hours ═══
    cast = {"jun": C(700, pose="sit", s=0.9), "ren": C(1000, pose="sit", face=-1), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("stairs", {"kind": "moonwell", "view": "stairs", "tod": "night"}, cast, music=("family", 0.44), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Jun", "proud", "I've tied fifty ducks to the Hall roof. If Heaven takes you, they're going up with you. Heaven needs to know you were loved. And loud.", shot="mcu")
    sc.L("Feng", "posh", "My father says ascension is an honour. I've thought about it carefully. It's a kidnapping with good manners.", shot="mcu")
    sc.L("Ren", "quiet", "If I go up tonight, keep filling the lamp on the lowest shelf.", shot="cu")
    sc.L("Jun", "warm", "The nobody lamp? Ren. Nobody's ever told us what happens if we stop.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "That's why you don't stop.", shot="cu")
    sc.end(0.4)

    # ═══ Midnight — the threads ═══
    cast = {"ren": C(900, weapon="broom"), "lan": C(520, weapon="sword")}
    sc = Talk("midnight", YARD("night", threads=True), cast, music=("tension", 0.48), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.sys("DEPARTURE", ["In one minute!", "Please stand still.", "Please remain bright!"], d=4.4)
    sc.L("System", "cheerful", "Departure in one minute! Please stand still, and remain bright!", shot="wide")
    sc.act("ren", "float")
    sc.sfx("wind_burst", 0.6)
    sc.L("Narrator", "cold", "At midnight, the thread on my wrist became a hundred threads. My feet left the stones of the yard.", shot="wide")
    sc.L("Lan", "shout", "Brat! Hold on to something!", shot="mcu")
    sc.sfx("footsteps", 0.6)
    sc.L("Narrator", "cold", "Then someone walked through the gate with his eyes shut.", shot="ren")
    sc.end(0.2)

    # ── FIGHT 2 (medium) part 1: sleeping Qiao, the Long Road's escort ──
    fx = Fight("fight_qiao", YARD("night", threads=True),
               {"ren": C(640, weapon="broom", face=1), "qiao": C(1300, look="qiao_dark", weapon="spear", face=-1)},
               music=("battle_dark", 0.6), amb="night_calm", lead=0.3)
    fx.say("GaoTide", "whisper", "Good evening, Keeper. The Long Road sends an escort. Please don't make him carry you. He has a bad back.", hold=True)
    fx.attack("qiao", "ren", "thrust", "block", d=0.42, push=170, power=1.8, color="#7ab0ea", name="Azure Tide: Undertow")
    fx.trade("qiao", "ren", n=8, d=0.27)
    fx.phase("qiao", "ren", 12, seed=1121)
    fx.say("Ren", "cold", "Qiao! Wake up! Not again!", hold=True)
    fx.phase("ren", "qiao", 12, seed=1122)
    fx.sys("STATUS", ["FLAME: 40%", "Altitude: rising!", "Departure: on schedule!"], d=4.2)
    fx.phase("qiao", "ren", 10, seed=1123)
    fx.wave("qiao", "ren", "block", name="Azure Tide: Second Wave", charge=0.6, travel=0.4, power=2.0, color="#7ab0ea")
    fx.attack("qiao", "ren", "thrust", "fall", d=0.45, push=150, power=2.2, color="#7ab0ea")
    fx.guard(0.6)
    fx.cur = fx.say("GaoTide", "whisper", "Bright lamps go up, Keeper. You're very bright. It's the nicest thing about you.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "qiao", 12, seed=1124)
    fx.say("Narrator", "cold", "Every time I lit my flame to fight, the threads pulled harder. Heaven follows light. I was a lantern, waving at it.", hold=False)
    fx.phase("qiao", "ren", 10, seed=1125)
    fx.say("GaoTide", "whisper", "He's quite good asleep, isn't he? I've always thought so. Awake, he worries.", hold=False)
    fx.phase("ren", "qiao", 10, seed=1126)
    fx.lock("qiao", "ren", d=1.6)
    fx.phase("qiao", "ren", 8, seed=1127)
    fx.attack("qiao", "ren", "swing", "heavy", d=0.45, push=120, power=2.0, color="#7ab0ea")
    fx.guard(0.5)
    fx.end(0.1)

    # ═══ The trial — the shop restocks ═══
    cast = {"ren": C(700, weapon="broom", pose="kneel"), "qiao": C(1300, look="qiao_dark", weapon="spear", face=-1)}
    sc = Talk("trial", YARD("night", threads=True), cast, music=("mystery", 0.5), amb="night_calm", lead=0.4, narr=("ren", "wide"))
    sc.sfx("chime3", 0.7)
    sc.sys("SHOP · RESTOCKED!", ["NEW PRODUCT FOUND", "Source: Hall of Lamps, lowest shelf", "Owner: nobody. Free stock!"], d=5.2)
    sc.L("System", "cheerful", "Good news, Keeper! We've restocked! A new product, found on the lowest shelf of your Hall. It belongs to nobody, so it's free!", shot="wide")
    sc.sys("DEMONIC QI · TRIAL", ["Heaven's threads follow light.", "A black flame casts none.", "Warning: fatal to 97% of users."], d=5.4, glitch=True)
    sc.L("System", "cheerful", "Demonic qi! Heaven's threads follow light, and a black flame casts none! Warning, it's fatal to ninety-seven percent of users!", shot="wide")
    sc.L("Ren", "cold", "And the other three percent?", shot="cu")
    sc.L("System", "cheerful", "Unknown! Nobody's ever been in the other three percent! Shall we find out?", shot="wide")
    sc.sys("TRIAL QUEST", ["Cultivate one cycle of demonic qi.", "Survive.", "Reward: we'll see!"], d=4.6)
    sc.L("Narrator", "cold", "Twenty years of my master's life, or a ninety-seven percent chance of dying. It wasn't a hard sum.", shot="ren")
    sc.act("ren", "palm_glow")
    sc.sfx("heartbeat", 0.8)
    sc.beat(2.2, "cu", who="ren")
    sc.sys("COMPATIBILITY", ["Scanning meridians…", "12%… 48%… 100%…", "131%?"], d=5.0, glitch=True)
    sc.L("System", "cheerful", "Scanning! Twelve percent. Forty-eight. A hundred. A hundred and thirty-one? That's not a number I have!", shot="wide")
    sc.beat(5.0, "insert", what="meridian_scan")
    sc.sys("MATCH FOUND", ["Meridian pattern matches:", "DELETED RECORD", "Name: — (scraped)"], d=5.2, glitch=True)
    sc.L("System", "glitch_soft", "Keeper. Your meridians match a record I don't have. Someone Heaven deleted. Who are you so similar to?", shot="wide")
    sc.L("Ren", "quiet", "I don't know.", shot="cu")
    sc.L("System", "glitch_soft", "Neither do I. That's never happened before.", shot="wide")
    sc.end(0.1)

    # ── FIGHT 2 part 2: the black flame ──
    fx = Fight("fight_black", YARD("night", threads=True),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "qiao": C(1240, look="qiao_dark", weapon="spear", face=-1)},
               music=("battle_final", 0.6), amb="night_calm", lead=0.2)
    t = fx.cur
    fx.mv("ren", "cast", 1.6, name="Black Flame: First Wick")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(2.2), p=2.0)
    fx.sfx("low_drone", 0.8, at=t)
    fx.sfx("snuff", 0.9, at=t + 1.2)
    fx.cur = t + 1.6
    fx.say("Narrator", "cold", "The flame came up black, with a red rim, like a coal that remembered being a fire. And the threads went slack.", hold=False)
    fx.attack("qiao", "ren", "thrust", "dodge", d=0.4, push=150, color="#7ab0ea")
    fx.trade("ren", "qiao", n=8, d=0.25)
    fx.phase("ren", "qiao", 10, seed=1131)
    fx.say("GaoTide", "whisper", "Oh, Keeper. Just look at you now.", hold=True)
    fx.phase("qiao", "ren", 8, seed=1132)
    fx.snuff("ren", "qiao", d=2.2, name="Black Flame: Snuffing Hand")
    fx.attack("ren", "qiao", "sweep", "fall", d=0.5, push=140, power=2.2, color=P_BLACK, name="Black Broom: Threshold")
    fx.guard(0.4)
    fx.sys("ASCENSION · BAI REN", ["Passenger: NOT FOUND", "Lamp: NOT FOUND", "Threads: searching…"], d=4.6, glitch=True)
    fx.say("System", "glitch_soft", "Passenger not found. Keeper? I can't see you. Nobody can see you.", hold=True, circle=0)
    t = fx.cur
    fx.mv("ren", "fall", 1.4, x1=fx.pos["ren"] + 40)
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(1.6), p=1.6)
    fx.sfx("stone_crack", 0.9, at=t + 0.2)
    fx.sfx("low_boom", 0.9, at=t + 0.6)
    fx.cur = t + 1.6
    fx.say("Narrator", "heavy", "Heaven couldn't see me any more. Neither could the ground. I fell straight down, through the stones of the yard, like a word somebody had rubbed out.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ MIDPOINT I — WORDLESS: the one who swept here ═══
    cast = {"ren": C(700, look="ren_demon", pose="sleep"), "langhost": C(1160, look="lan", face=-1, ghost=0.6, weapon="broom")}
    sc = Talk("wordless", GAP(0), cast, music=("lament", 0.55), amb="interior_dusk", lead=0.0)
    sc.beat(3.6, "wide")
    sc.act("langhost", "walk", x=900)
    sc.beat(3.4, "mcu", who="langhost")
    sc.act("ren", "idle")
    sc.beat(2.8, "cu", who="ren")
    sc.act("langhost", "ruffle")
    sc.beat(3.6, "two", who="ren", other="langhost")
    sc.act("langhost", "smile")
    sc.beat(3.0, "mcu", who="langhost")
    sc.act("langhost", "point")
    sc.beat(3.4, "wide")
    sc.act("langhost", "dissolve")
    sc.beat(3.4, "wide")
    sc.end(0.4)

    # ═══ MIDPOINT II — the Forgotten Seat ═══
    cast = {"ren": C(640, look="ren_demon", weapon="broom"), "demon": C(1240, look="tianmo", face=-1, pose="sit")}
    sc = Talk("seat", GAP(1), cast, music=("mystery", 0.48), amb="interior_dusk", lead=1.6, narr=("wide", "ren"))
    sc.L("Demon", "calm", "Sweeper. You're late. Fifteen years of oil, and you never once came down to see who was drinking it.", shot="mcu")
    sc.L("Ren", "cold", "The lamp on the lowest shelf.", shot="cu")
    sc.L("Demon", "calm", "My lamp. Your oil. Every night since you were twelve. Did you never wonder why your flame grew crooked? It was leaning toward mine.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Who are you?", shot="cu")
    sc.L("Demon", "calm", "Nobody. That's what this room is for. Heaven keeps a ledger, and this is where it keeps what it rubbed out. My name was here, once. They scraped it so many times the paper tore, and I fell through.", shot="mcu", react=True)
    sc.L("Ren", "cold", "They?", shot="cu")
    sc.L("Demon", "calm", "Three hundred years ago I did something very stupid. I sat the orthodox, the unorthodox and the demonic at one table. I gave each of them a lamp, in one Hall. Same oil. Same Keeper. For eleven years, there was no war in the Murim.", shot="mcu", react=True)
    sc.L("Demon", "cold", "Nine founders found that very bad for business. Wars make heroes, and heroes make sects. So they petitioned Heaven, and Heaven, which keeps whatever it's given, scraped me out.", shot="mcu")
    sc.L("Demon", "heavy", "The demonic sects went underground. The orthodox wrote the history. And on top of my Hall, they built a little sect, and called its Keepers guardians.", shot="cu")
    sc.L("Ren", "broken", "That's Moonwell.", shot="cu")
    sc.L("Demon", "calm", "Every night for three hundred years, a Keeper filled my lamp. They thought they were feeding a ghost. They were keeping a door shut. Then one of them cultivated the black flame, in front of a shop.", shot="mcu", react=True)
    sc.L("Demon", "calm", "A shop will always sell the door.", shot="mcu")
    sc.L("Ren", "hard", "I'm not a demon.", shot="cu")
    sc.L("Demon", "calm", "Neither was I. Heavenly Demon is what frightened people call a man who won't pick a side.", shot="cu")
    sc.L("Demon", "heavy", "I'm a remnant. A scrap. When my lamp goes out, so do I. I don't need someone to sit on a throne. It was never a throne. It's a broom cupboard. I need a sweeper.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "To do what?", shot="cu")
    sc.L("Demon", "calm", "What I failed to. Finish the table. Sit them down again, the ones who hunt and the ones who hide. Not with me, this time. With you.", shot="mcu")
    sc.L("Demon", "calm", "There's an empty chair in your head. Somebody cleared it yesterday. May I?", shot="mcu")
    sc.L("Ren", "quiet", "She was my master.", shot="cu")
    sc.L("Demon", "calm", "Then I'll sit very carefully.", shot="mcu", react=True)
    sc.end(0.2)

    # ═══ The rewrite ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "demon": C(1240, look="tianmo", face=-1, pose="sit")}
    sc = Talk("rewrite", GAP(1), cast, music=("tension", 0.5), amb="interior_dusk", lead=0.4, narr=("ren", "wide"))
    sc.act("demon", "palm_glow")
    sc.sfx("glitch", 0.9)
    sc.sys("WARNING", ["Unknown operator requesting access.", "Not in my catalogue.", "Not in ANY catalogue."], d=4.6, glitch=True)
    sc.L("System", "glitch_soft", "Warning! Unknown operator! Keeper, I don't know this man. He isn't in my catalogue. He isn't anywhere.", shot="wide")
    sc.sfx("low_boom", 0.9)
    sc.sys("SYSTEM REWRITE", ["Previous system: SHOP (closed)", "Operator: ████ (no name on record)", "Successor: BAI REN"], d=5.4, theme=DM)
    sc.L("SystemDemon", "calm", "Rewrite complete. Successor, the shop is closed. From tonight, nothing in you is for sale.", shot="wide")
    sc.sys("ASCENSION · BAI REN", ["Purchased by: THE LONG ROAD", "Lamp: cannot be seen", "Status: VOID"], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Your ascension is void. Heaven cannot collect a lamp it cannot see.", shot="wide")
    sc.sys("MAIN QUEST · ONE MURIM", ["Orthodox sects: 0 / 1", "Unorthodox sects: 0 / 1", "Demonic sects: 0 / 1"], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "Main quest. One Murim. Sit the orthodox, the unorthodox and the demonic at one table. Failure condition. They destroy each other.", shot="wide")
    sc.L("Ren", "cold", "What's the reward?", shot="cu")
    sc.L("SystemDemon", "calm", "There isn't one. That was the last operator's mistake too.", shot="wide")
    sc.L("Demon", "calm", "Go home, Successor. Climb. The well is the only door I ever left.", shot="mcu")
    sc.end(0.4)

    # ═══ Out of the well ═══
    cast = {"lan": C(560, weapon="sword"), "ren": C(860, look="ren_demon", weapon="broom", pose="kneel"), "jun": C(300, s=0.9),
            "patriarch": C(1300, look="crane", face=-1), "nangong": C(1580, look="nangong", weapon="sword", face=-1)}
    sc = Talk("well_return", YARD("dawn", well=0.6), cast, music=("family", 0.42), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.sfx("rope", 0.8)
    sc.L("Narrator", "warm", "My master spent the night at the well, pulling up the bucket every hour, because nobody could tell her I wasn't in it. At dawn, I was.", shot="wide")
    sc.L("Jun", "fast", "Ren! Your eyes are red. That's terrifying. Mostly it's cool.", shot="mcu")
    sc.L("Lan", "firm", "Brat. What did you do?", shot="mcu")
    sc.L("Ren", "quiet", "I fell. Somebody caught me.", shot="cu")
    sc.act("ren", "palm")
    sc.sfx("pot_smash", 0.6)
    sc.L("Narrator", "cold", "The Patriarch saw the flame on my palm. His teacup hit the stones.", shot="wide")
    sc.L("Patriarch", "cold", "Keeper. Close your hand.", shot="mcu")
    sc.L("Nangong", "furious", "The black flame! Article One! Patriarch, by the Code, he dies right here!", shot="mcu")
    sc.L("Patriarch", "cold", "By the Code, he dies after a hearing. I wrote half the Code, boy. Read the other half.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The black wave ═══
    sc = Talk("black_wave", HALL(), {"ren": C(900, look="ren_demon", weapon="broom")}, music=("hook", 0.46), amb="interior_dusk", lead=0.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That same night, across the Murim, in caves nobody had entered for three hundred years, lamps began to light.", shot="wide")
    sc.beat(4.6, "insert", what="black_wave")
    sc.L("Narrator", "heavy", "Black ones. Hundreds of them. Every sect that had hidden from the Alliance felt the Seat fill, and came up to see who was sitting in it.", shot="insert:black_wave")
    sc.end(0.3)

    # ═══ The sects surface ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "yehua": C(1240, look="yehua", weapon="sword", face=-1),
            "heilang": C(1580, look="heilang", weapon="spear", face=-1), "lan": C(460, weapon="sword"),
            "nangong": C(200, look="nangong", weapon="sword")}
    sc = Talk("surface", YARD("morning"), cast, music=("villain_light", 0.44), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.act("yehua", "kneel")
    sc.L("YeHua", "quiet", "Ye Hua, Elder of the Hidden Flame. Three hundred years my sect has lived in the dark. Last night, the Seat was filled. We came to see who sits in it.", shot="mcu")
    sc.L("HeiLang", "smug", "Hei Lang. The Free Roads. I don't kneel, I came to look. And to sell tickets. Front row's going fast.", shot="mcu")
    sc.L("Nangong", "furious", "Demons and bandits, in an orthodox yard! The Alliance will burn this place to the well!", shot="mcu")
    sc.L("Ren", "cold", "Elder. Stand up. Nobody kneels here.", shot="cu", to="yehua")
    sc.act("yehua", "idle")
    sc.L("YeHua", "quiet", "The last one said that too. Word for word.", shot="mcu", react=True)
    sc.sfx("bell_alarm", 0.6)
    sc.L("Narrator", "cold", "By noon, the Alliance had answered. It didn't hold a hearing.", shot="wide")
    sc.beat(4.4, "insert", what="hunt_edict")
    sc.sys("QUEST UPDATE", ["Demonic: SURFACED", "Orthodox: MOBILISING", "Unorthodox: selling tickets"], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Quest update. The demonic sects have surfaced. The orthodox are mobilising. The unorthodox are selling tickets.", shot="wide")
    sc.end(0.3)

    # ── FIGHT 3 (skirmish): the arrogant young master ──
    fx = Fight("fight_nangong", YARD("noon", well=0.3),
               {"ren": C(760, look="ren_demon", weapon="broom", face=1), "nangong": C(1260, look="nangong", weapon="sword", face=-1),
                "yehua": C(1640, look="yehua", weapon="sword", face=-1, fighter=False)},
               music=("journey", 0.58), amb="mountain_wind", lead=0.3)
    fx.say("Nangong", "smug", "Nangong Sword, ninth form. I'll take the demon's head home for my coming-of-age.", hold=True)
    fx.attack("nangong", "ren", "thrust", "parry", d=0.4, push=130, color="#a8c8ff", name="Nangong Sword: Ninth Form")
    fx.trade("nangong", "ren", n=6, d=0.26)
    fx.phase("nangong", "ren", 7, seed=1141, waves=False, aerial=False)
    ne = fx.say("Nangong", "furious", "Use your black flame, demon! Show them what you are!", hold=False)
    fx.phase("ren", "nangong", 7, seed=1142, waves=False, aerial=False)
    fx.cur = max(fx.cur, ne + 0.3)
    fx.say("Ren", "cold", "For you? A broom is plenty.", hold=True)
    fx.attack("ren", "nangong", "swing", "hit", d=0.38, push=120, power=1.6, color=P_AMBER, name="Broom Form: Dustpan")
    fx.attack("ren", "nangong", "sweep", "fall", d=0.45, push=200, power=2.0, color=P_AMBER)
    t = fx.cur
    fx.mv("nangong", "slide", 0.6, at=t, x1=1560)
    fx.fx("splash", t + 0.5, 1560, y=-160, c="#9fdcff")
    fx.sfx("water_splash_big", 0.8, at=t + 0.5)
    fx.cur = t + 1.2
    fx.sfx("crowd_laugh", 0.5)
    fx.say("HeiLang", "smug", "Tickets! Front row for the Young Master! He's in the bucket!", hold=True, circle=0)
    fx.say("Narrator", "warm", "Nangong Che spent the afternoon upside down in our well bucket. It's becoming a tradition. Jun has started charging admission.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ Ye Hua — where the flame hides (and who is listening) ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "yehua": C(1140, look="yehua", weapon="sword", face=-1),
            "yinyu": C(1600, look="yinyu", face=-1, pose="wall")}
    sc = Talk("sanct_secret", YARD("dusk", well=0.2), cast, music=("mystery", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("YeHua", "quiet", "Successor. The Alliance will come for my people tonight. We'll go back into the dark, to the sanctuary under Mount Cang. Only the Seat's heir may know the way.", shot="mcu")
    sc.L("Ren", "cold", "Go. I'll come before they do.", shot="cu")
    sc.L("YeHua", "quiet", "The last one said that too. He was late.", shot="mcu", react=True)
    sc.L("YinYu", "amused", "Night Courier. Outgoing mail for the Young Master in the bucket. He's dictating. Very angrily.", shot="mcu")
    sc.L("Narrator", "cold", "She took a letter from Nangong Che, upside down, and walked out of the gate. I didn't think about it until much later. She'd been on the wall the whole time.", shot="ren")
    sc.end(0.4)

    # ═══ The roof — whatever you're sitting down to ═══
    cast = {"lan": C(760, pose="sit", weapon="sword"), "ren": C(1120, look="ren_demon", pose="sit", face=-1)}
    sc = Talk("roof", YARD("dusk"), cast, music=("family", 0.44), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("Lan", "firm", "You came back from the dead sweeping. Now you come back from the well with red eyes. Next time, brat, come back through the door, like a person.", shot="mcu")
    sc.L("Ren", "quiet", "He said Heavenly Demon is what frightened people call someone who won't pick a side.", shot="cu")
    sc.L("Lan", "warm", "Then I've been a demon for years. Ask the Alliance. Ask my mother.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "Master. The one at my desk now. It isn't you any more.", shot="cu")
    sc.beat(1.6, "mcu", who="lan")
    sc.L("Lan", "quiet", "I know. I've stopped hearing myself in your silences.", shot="mcu")
    sc.act("lan", "ruffle")
    sc.L("Lan", "firm", "Brat. Whatever table you're sitting down to, I'm sitting next to you. That's not a vote.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The smart villain — the tenth hand ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "gao": C(1300, look="tidelord", face=-1)}
    sc = Talk("gao_shore", FLATS(tide=0.2), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Congratulations, Successor. Red suits you. I did wonder what colour you'd come up.", shot="mcu")
    sc.L("Ren", "cold", "You bought my ascension. And I'm still here.", shot="cu")
    sc.L("GaoTide", "velvet", "I bought it knowing you'd never pay with her. I knew the shop would find you something. Shops always do. And I knew which way black flames fall.", shot="mcu", react=True)
    sc.L("GaoTide", "velvet", "I never wanted you up, Keeper. I wanted you down. Now the Alliance has an Edict, the hidden sects have three hundred years of grudges, and tonight they meet in the dark.", shot="mcu")
    sc.L("GaoTide", "whisper", "Everyone who dies in a war goes into the sea. A war is the best harvest there is. I lose the first nine hands, Keeper. This is the tenth.", shot="cu")
    sc.L("Ren", "hard", "You told the Alliance where they're hiding.", shot="cu")
    sc.L("GaoTide", "velvet", "Me? I've never written to the Alliance in my life. I don't need to. Somebody in your yard delivers.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "He never lied. I'd learned that. He just always arrived knowing what I'd do with the truth. This time, it was run.", shot="ren")
    sc.end(0.4)

    # ═══ The sanctuary — the chalk ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "yehua": C(1180, look="yehua", weapon="sword", face=-1),
            "yinyu": C(1620, look="yinyu", face=-1, pose="wall")}
    sc = Talk("sanctuary", SANCT(1), cast, music=("tension", 0.46), amb="interior_dusk", lead=1.4, narr=("wide", "ren"))
    sc.L("YeHua", "quiet", "His crest, Successor. A flame inside a circle. A lamp, with everyone inside it. We kept it three hundred years.", shot="mcu")
    sc.sfx("drums_far", 0.7)
    sc.L("YeHua", "furious", "Drums. The Alliance, at the gate. You brought them!", shot="mcu")
    sc.beat(3.6, "insert", what="chalk_feather")
    sc.L("Ren", "cold", "No. Someone marked the road. A chalk feather at every turn.", shot="cu")
    sc.L("Narrator", "cold", "The Night Courier marks every road she delivers on. So she can find her way back for the payment.", shot="ren")
    sc.L("YinYu", "quiet", "I only deliver, Keeper. I never choose what's in the envelope.", shot="mcu")
    sc.L("Ren", "hard", "You chose who to hand it to.", shot="cu")
    sc.L("YinYu", "cold", "Heaven pays late. The sea pays in people. The Alliance pays on time. I like being paid on time.", shot="mcu", react=True)
    sc.act("yinyu", "walk", x=2400, face=1)
    sc.L("Narrator", "cold", "She stepped back into the dark she'd come from. She didn't mark that road.", shot="wide")
    sc.end(0.2)

    # ── FINALE I: the gate — Ren holds both sides ──
    fx = Fight("fight_gate", SANCT(1),
               {"ren": C(900, look="ren_demon", weapon="broom", face=1), "guard": C(1360, look="guard", weapon="spear", face=-1),
                "yehua": C(520, look="yehua", weapon="sword", face=1), "guard2": C(1660, look="guard", weapon="spear", face=-1)},
               music=("battle_final", 0.62), amb="interior_dusk", lead=0.2)
    fx.say("Guard", "command", "By the Edict! Every black flame!", hold=False)
    fx.attack("guard", "ren", "thrust", "block", d=0.42, push=150, power=1.8, color="#d8d0e8")
    fx.trade("ren", "guard", n=6, d=0.26)
    fx.phase("guard", "ren", 8, seed=1151, aerial=False)
    fx.say("YeHua", "furious", "Sisters! Brothers! Kill them all!", hold=False)
    fx.attack("yehua", "guard2", "swing", "block", d=0.4, push=120, color="#d03a5a", name="Hidden Flame: Ash Lotus", close=True)
    fx.phase("yehua", "guard2", 6, seed=1152, waves=False, aerial=False)
    fx.say("Ren", "hard", "Elder! No killing! Not one!", hold=False)
    t = fx.cur
    fx.mv("ren", "dash", 0.3, x1=fx.pos["yehua"] + 160)
    fx.fx("dash", t, fx.pos["ren"], dir=-1, c=P_BLACK)
    fx.cur = t + 0.35
    fx.attack("yehua", "ren", "thrust", "parry", d=0.4, push=120, color="#d03a5a", close=False)
    fx.trade("yehua", "ren", n=6, d=0.25)
    fx.say("YeHua", "furious", "They burned our halls! They'll burn us tonight!", hold=True)
    fx.say("Ren", "hard", "And if you kill them, they'll be right.", hold=True)
    fx.phase("guard", "ren", 8, seed=1153, aerial=False)
    fx.phase("ren", "guard2", 8, seed=1154, aerial=False)
    fx.say("Guard", "command", "He's protecting them! Take him too!", hold=False)
    fx.phase("guard2", "ren", 8, seed=1155, aerial=False)
    fx.sys("STATUS", ["Orthodox wounded: 0", "Demonic wounded: 0", "Successor: tired"], d=4.4, theme=DM)
    fx.attack("ren", "guard", "sweep", "fall", d=0.5, push=140, power=2.0, color=P_BLACK, name="Black Broom: Threshold")
    fx.attack("ren", "guard2", "swing", "fall", d=0.45, push=160, power=2.0, color=P_BLACK)
    fx.guard(0.5)
    fx.say("Patriarch", "cold", "Enough. Stand aside, Keeper. If this is to be done, I'll do it myself. And I'll do it fairly.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE II: the Patriarch — the respected enemy ──
    fx = Fight("fight_patriarch", SANCT(1),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "patriarch": C(1260, look="crane", weapon="sword", face=-1)},
               music=("battle_final", 0.62), amb="interior_dusk", lead=0.2)
    fx.attack("patriarch", "ren", "thrust", "block", d=0.42, push=170, power=2.0, color="#eef2fa", name="Iron Crane: White Feather")
    fx.trade("patriarch", "ren", n=8, d=0.25)
    fx.phase("patriarch", "ren", 12, seed=1161)
    fx.say("Patriarch", "cold", "Sixty years I've served the Code, Keeper. I've never once enjoyed it. Don't make tonight the first time.", hold=False)
    fx.phase("ren", "patriarch", 12, seed=1162)
    fx.sys("OPPONENT", ["Patriarch Feng Wuji (orthodox)", "Respect: HIGH", "Do not kill. He is on the list."], d=4.6, theme=DM)
    fx.say("SystemDemon", "calm", "Do not kill him, Successor. He is on the list.", hold=True)
    fx.phase("patriarch", "ren", 10, seed=1163)
    fx.wave("patriarch", "ren", "block", name="Iron Crane: Winter Wing", charge=0.6, travel=0.4, power=2.2, color="#eef2fa")
    fx.attack("patriarch", "ren", "swing", "fall", d=0.5, push=150, power=2.4, color="#eef2fa")
    fx.guard(0.6)
    fx.cur = fx.say("Patriarch", "cold", "Stay down. There is no shame in it. I've put better men down for worse codes.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "patriarch", 12, seed=1164)
    fx.say("Narrator", "cold", "He fought the way he played cards with Gao Wen. Fair, patient, and certain that being fair would be enough.", hold=False)
    fx.phase("patriarch", "ren", 10, seed=1165)
    fx.say("Ren", "hard", "Patriarch. You read the Code all your life. Did you ever read who it was written against?", hold=False)
    fx.phase("ren", "patriarch", 12, seed=1166)
    fx.say("Patriarch", "cold", "Every night, Keeper. That's why I'm still holding back.", hold=False)
    fx.phase("patriarch", "ren", 10, seed=1167)
    fx.lock("patriarch", "ren", d=1.6)
    fx.phase("ren", "patriarch", 8, seed=1168)
    fx.say("Patriarch", "roar", "Iron Crane. Final Feather.", hold=True)
    t = fx.cur
    fx.mv("patriarch", "cast", 2.0, name="Iron Crane: Final Feather")
    fx.fx("aura", t, fx.pos["patriarch"], who="patriarch", c="#eef2fa", d=F(3.4), p=2.4)
    fx.fx("wings", t + 0.4, fx.pos["patriarch"], c="#eef2fa", d=F(3.0))
    fx.sfx("low_drone", 0.8, at=t)
    fx.cur = t + 2.0
    fx.snuff("ren", "patriarch", d=2.4, name="Black Flame: Snuffing Hand")
    fx.say("Patriarch", "quiet", "That's the Keeper's snuff. With a black flame.", hold=True, circle=0)
    fx.say("Ren", "cold", "It's the same hand, Patriarch. It always was.", hold=True, circle=0)
    fx.lock("ren", "patriarch", d=1.8)
    fx.attack("ren", "patriarch", "sweep", "heavy", d=0.45, push=120, power=2.2, color=P_BLACK)
    fx.guard(0.5)
    t = fx.cur
    fx.sfx("water_splash_big", 0.9, at=t)
    fx.sfx("low_boom", 0.8, at=t + 0.3)
    fx.cur = t + 0.8
    fx.say("Narrator", "cold", "And then the floor of the sanctuary started to breathe. Salt water came up through the cracks.", hold=True, circle=0)
    fx.end(0.1)

    # ── FINALE III: the tenth hand — back to back ──
    fx = Fight("fight_tide", SANCT(1),
               {"ren": C(900, look="ren_demon", weapon="broom", face=1), "cultist": C(1400, look="cultist", face=-1),
                "patriarch": C(620, look="crane", weapon="sword", face=1), "cultist2": C(1700, look="cultist", face=-1),
                "yehua": C(360, look="yehua", weapon="sword", face=1)},
               music=("battle_final", 0.64), amb="night_calm", lead=0.2)
    fx.say("GaoTide", "whisper", "Don't stop on my account. Orthodox, demonic, it all tastes the same to the sea.", hold=False)
    fx.attack("cultist", "ren", "palm", "block", d=0.4, push=150, color="#3fb8a8")
    fx.trade("ren", "cultist", n=6, d=0.25)
    fx.phase("cultist", "ren", 8, seed=1171, aerial=False)
    fx.say("Ren", "shout", "Alliance! Hidden Flame! Back to back! Now!", hold=True)
    fx.attack("patriarch", "cultist2", "thrust", "hit", d=0.4, push=120, power=1.8, color="#eef2fa", name="Iron Crane: Folded Wing", close=True)
    fx.phase("cultist2", "patriarch", 6, seed=1172, aerial=False)
    fx.say("Patriarch", "cold", "Elder. On your left.", hold=True)
    fx.attack("yehua", "cultist2", "swing", "hit", d=0.4, push=120, power=1.8, color="#d03a5a", close=True)
    fx.say("YeHua", "cold", "Patriarch. Your everything.", hold=True)
    fx.phase("ren", "cultist", 8, seed=1173, aerial=False)
    fx.say("HeiLang", "smug", "The Free Roads, late as usual! Tickets cost extra tonight!", hold=False)
    fx.phase("cultist", "ren", 8, seed=1174, aerial=False)
    fx.say("Lan", "firm", "Brat! I said I'd sit next to you. I meant it literally.", hold=False)
    fx.phase("ren", "cultist2", 8, seed=1175, aerial=False)
    fx.say("GaoTide", "whisper", "Lovely. Orthodox and demonic, side by side. I'll have to send more.", hold=False)
    fx.phase("cultist", "ren", 10, seed=1176, aerial=False)
    fx.lock("ren", "cultist", d=1.6)
    fx.phase("cultist2", "patriarch", 8, seed=1177, aerial=False)
    fx.sys("ONE NIGHT", ["Orthodox: fighting beside", "Demonic: fighting beside", "Unorthodox: charging for it"], d=4.6, theme=DM)
    fx.say("SystemDemon", "calm", "Successor. Look around you. Three hundred years. Nobody has seen this.", hold=True)
    t = fx.cur
    fx.mv("ren", "cast", 2.0, name="Black Broom: One Hall")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(3.0), p=2.6)
    fx.fx("aura", t + 0.2, fx.pos["patriarch"], who="patriarch", c="#eef2fa", d=F(2.6), p=1.8)
    fx.fx("aura", t + 0.4, fx.pos["yehua"], who="yehua", c="#d03a5a", d=F(2.4), p=1.8)
    fx.fx("dragon", t + 0.6, fx.pos["ren"], c=P_BLACK, d=F(3.4), tx=fx.pos["cultist2"])
    fx.camhint("wide", 2.0, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.sfx("nova", 0.9, at=t + 1.8)
    fx.cur = t + 2.0
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=160, power=2.6, color=P_BLACK)
    fx.attack("patriarch", "cultist2", "thrust", "fall", d=0.45, push=160, power=2.4, color="#eef2fa", close=True)
    fx.mv("cultist", "dissolve", 1.2)
    fx.mv("cultist2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.say("Narrator", "cold", "For one night, the Alliance and the Hidden Flame fought back to back. In three hundred years, I don't think anyone had seen it. Except one man. And he was on the shelf.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The truce ═══
    cast = {"patriarch": C(1300, look="crane", face=-1, weapon="sword"), "ren": C(860, look="ren_demon", weapon="broom"),
            "yehua": C(520, look="yehua", weapon="sword"), "heilang": C(1600, look="heilang", weapon="spear", face=-1), "lan": C(240, weapon="sword")}
    sc = Talk("truce", SANCT(1, "dawn"), cast, music=("lament", 0.44), amb="dawn_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "One night, Keeper. The Alliance owes you one night. The Edict stands. I can't tear up what nine sects signed.", shot="mcu")
    sc.act("yehua", "kneel")
    sc.L("YeHua", "quiet", "The Hidden Flame owes you its lamps, Successor. All of them.", shot="mcu")
    sc.L("Ren", "cold", "Stand up, Elder. Nobody kneels at this table.", shot="cu")
    sc.act("yehua", "idle")
    sc.L("HeiLang", "smug", "The Free Roads owe you nothing. But I'll give you a discount. Ten percent. I've never given anyone ten percent.", shot="mcu")
    sc.sys("MAIN QUEST · ONE MURIM", ["Demonic: 1 / 1 (Hidden Flame — pledged)", "Unorthodox: 0 / 1 (negotiating)", "Orthodox: 0 / 1 (Patriarch: undecided)"], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "Quest progress. Demonic, one of one. Unorthodox, negotiating. Orthodox, undecided.", shot="wide")
    sc.end(0.4)

    # ═══ The petition ═══
    cast = {"patriarch": C(1160, look="crane", face=-1), "ren": C(760, look="ren_demon", weapon="broom")}
    sc = Talk("petition", SANCT(1, "dawn"), cast, music=("mystery", 0.44), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Patriarch", "heavy", "The Feng family archive. The petition that had his name scraped out. I've kept it fifty years. I never understood why my family's seal was on it.", shot="mcu")
    sc.beat(5.0, "insert", what="erasure_petition")
    sc.L("Patriarch", "cold", "Nine seals, Keeper. Read the first.", shot="mcu")
    sc.L("Ren", "broken", "Moonwell. The First Keeper.", shot="cu")
    sc.L("Patriarch", "heavy", "Your sect's founder signed first. Moonwell wasn't built to keep the lamps. It was built to keep him in.", shot="cu", react=True)
    sc.L("Ren", "quiet", "Then the lock just became the key.", shot="cu")
    sc.L("Patriarch", "cold", "Yes. That's what frightens me. Go home, Keeper. Fill your lamps. I have a Code to reread.", shot="mcu")
    sc.end(0.4)

    # ═══ Home ═══
    cast = {"jun": C(320, s=0.9), "lan": C(560, weapon="sword"), "ren": C(820, look="ren_demon", weapon="broom"), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("home", YARD("morning"), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.lamp("ren", "BAI REN", "ASCENSION: VOID", d=4.6)
    sc.L("Jun", "proud", "Your lamp's gone black, Ren! It's very stylish. I've told the ducks. They're scared.", shot="mcu")
    sc.L("Feng", "posh", "My father came home and read the Code all morning. Out loud. To the wall. I've never seen him do that.", shot="mcu")
    sc.L("Lan", "warm", "Brat. You didn't ascend. Don't make a habit of it. I can't afford the bucket.", shot="mcu")
    sc.L("Narrator", "warm", "I'd been promised a lovely view. It turned out to be the yard, my master, and fifty ducks. I'd have bought it, if anything in me was still for sale.", shot="ren")
    sc.end(0.4)

    # ═══ CLIFFHANGER ═══
    cast = {"ren": C(900, look="ren_demon", weapon="broom")}
    sc = Talk("cliff", HALL(), cast, music=("cliff", 0.48), amb="interior_dusk", lead=1.2, narr=("ren", "wide"))
    sc.L("Narrator", "cold", "That night I filled the lamp on the lowest shelf. For the first time, I knew whose it was.", shot="wide")
    sc.beat(3.4, "insert", what="nameless_lamp")
    sc.L("Demon", "whisper", "Successor. One more thing. I didn't choose you because you were like me.", shot="wide")
    sc.L("Ren", "quiet", "Then why?", shot="cu")
    sc.L("Demon", "whisper", "You were like me before you ever touched my lamp. Somebody made you that way. In your first life.", shot="wide")
    sc.beat(2.2, "cu", who="ren")
    sc.sfx("low_boom", 0.8)
    sc.sys("NEW QUEST · THE CONCLAVE", ["The nine sects that signed", "will meet in seven days.", "Failure: WAR."], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "New quest. The Conclave of Nine. The sects that signed his erasure meet in seven days. Failure condition. War.", shot="wide")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1)},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "Nine seals, Successor. Nine chairs at the Conclave.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "And I've just bought one of them.", shot="mcu")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The Conclave"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "A Seat nobody remembers. A sect built as a lock. And nine chairs, one of them bought.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The Conclave. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep11")
