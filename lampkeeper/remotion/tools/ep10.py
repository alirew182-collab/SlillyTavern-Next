#!/usr/bin/env python3
"""Episode 10 — "The Operator" — the director script.

    python3 tools/ep10.py && python3 tools/make_audio.py tools/cues/ep10.json

Story spine (every fight moves the plot):
  hook      Ren speaks to the System as his master. OPERATOR · RUNNING ON: ████. The well knocks: the sea's bailiffs.
  fight 1   Ren and Lan (with the Red Kite) vs the drowned bailiffs: Mo Shou's payment plan has ended (skirmish)
  fight 2   Gu Sheng comes to impound the Hall; Lan beats him without drawing and puts him in the well bucket (skirmish)
  fight 3   Qiao Bai sleepwalks to the sea; Gao talks through him: "the Registrar is coming. Someone sent for him." (medium)
  midpoint  the Operator holds the living Lan's twenty years — and she MOVED Ren's ascension to Lan's day, so he'd be there
  twist     Su Qinghe wrote to Heaven: she sold the Operator for her year twenty-three
  finale    Shen Ji, Registrar of Heaven, contests the desk: Ren vs the Registrar; Ren vs Su (her own form, from his hands);
            the Operator returns the twenty years and retires herself. Heaven does not fine an empty chair.
  cliff     the default System: ASCENSION · BAI REN — schedule purchased by THE LONG ROAD — TONIGHT. Gao: "Thank you for clearing her chair."
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep10")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "GuSheng": "gu", "WuShen": "wushen", "Registrar": "registrar",
               "Cultist": "cultist", "SystemLan": "langhost"})
QI.update({"gu": "#c89cff", "wushen": "#cfe0ff", "gao": "#5fd6e8", "patriarch": "#eef2fa", "guard": "#d8d0e8",
           "registrar": "#f0d890", "cultist": "#3fb8a8", "cultist2": "#3fb8a8"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
CHAMBER = {"kind": "moonwell", "view": "chamber", "tod": "night", "salt": 0.3}
FLATS = lambda **kw: {"kind": "lowtide", "view": "flats", "tod": "night", **kw}  # noqa: E731
P_AMBER = "#ffd08a"
P_RED = "#ff6a5a"
P_GOLD = "#f0d890"
P_GHOST = "#9fdcff"


def episode():
    # ═══ COLD OPEN — talking to the System ═══
    sc = Talk("hook_open", HALL(out=0.3), {"ren": C(900, weapon="broom")}, music=("mystery", 0.45), amb="interior_dusk", lead=1.2,
              narr=("wide", "ren"))
    sc.L("Narrator", "cold", "For fifteen years, a cheerful voice in my head told me who was going to die, and when. Two nights ago, I found out whose voice it was.", shot="wide")
    sc.L("Ren", "quiet", "Master. I know it's you.", shot="cu")
    sc.sys("OPERATOR", ["HU LAN · First life", "OIL: 0 DAYS", "RUNNING ON: ████████"], d=5.0, glitch=True)
    sc.L("SystemLan", "glitch_soft", "Don't read the bottom line, brat.", shot="wide")
    sc.sfx("drip", 0.8)
    sc.L("Narrator", "cold", "Then the well in the yard began to knock. Slowly. Politely. Like somebody holding a bill.", shot="ren")
    sc.L("Lan", "shout", "Brat! The well!", shot="wide")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the sea's bailiffs ──
    fx = Fight("hook_fight", YARD("night", well=0.6, seal=False),
               {"ren": C(700, weapon="broom", face=1), "cultist": C(1240, look="cultist", face=-1),
                "lan": C(420, weapon="sword", face=1), "cultist2": C(1560, look="cultist", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.2)
    fx.say("Cultist", "cold", "Moonwell. Your payment is late.", hold=False)
    fx.attack("cultist", "ren", "palm", "block", d=0.4, push=140, color="#3fb8a8")
    fx.trade("ren", "cultist", n=6, d=0.26)
    fx.phase("ren", "cultist", 7, seed=1001, aerial=False)
    fx.attack("lan", "cultist2", "swing", "block", d=0.38, push=120, close=True, color=P_RED)
    fx.phase("lan", "cultist2", 6, seed=1002, waves=False, aerial=False)
    fx.say("Lan", "firm", "Three days ago I'd have fought you with a ladle. Look what I've got now.", hold=False)
    fx.phase("cultist", "ren", 7, seed=1003, aerial=False)
    fx.say("Ren", "cold", "Master, they don't stay down.", hold=False)
    fx.phase("lan", "cultist2", 6, seed=1004, waves=False, aerial=False)
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=110, power=1.8, name="Broom Form: Sweeping")
    fx.attack("lan", "cultist2", "swing", "fall", d=0.45, push=160, power=2.2, color=P_RED, name="Red Kite: First Light")
    fx.fx("splash", fx.cur, fx.pos["cultist2"], y=-200, c="#3fb8a8")
    fx.sfx("water_splash_big", 0.7)
    fx.mv("cultist", "dissolve", 1.2)
    fx.mv("cultist2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.cur = fx.say("Lan", "firm", "Neither do I, brat.", hold=False) + 0.4
    fx.end(0.1)

    cast = {"ren": C(760, weapon="broom"), "lan": C(1100, weapon="sword", face=-1)}
    sc = Talk("hook_after", YARD("night", well=0.3), cast, music=("tension", 0.44), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "On the well stone, where the bailiff had stood, there was a sheet of wet paper.", shot="wide")
    sc.beat(3.4, "insert", what="arrears")
    sc.L("Narrator", "heavy", "Mo Shou had paid the sea a little every year for twenty years. Three nights ago he'd paid the last of it with himself. The sea had taken that as a cancellation.", shot="ren")
    sc.sys("LATE PAYMENT NOTICE", ["MOONWELL · 20 YEARS", "Collection: nightly.", "Thank you for your patience!"], d=5.0, glitch=True)
    sc.L("System", "cheerful", "Late payment notice! Moonwell Sect, twenty years outstanding. Collection, nightly. Thank you for your patience!", shot="wide")
    sc.lamp("lan", "HU LAN", "OIL: 34 DAYS", d=4.4, red=True)
    sc.lamp("ren", "BAI REN", "ASCENSION: 34 DAYS", d=4.4, red=True, at=sc.cur + 1.6)
    sc.beat(1.2, "two", who="ren", other="lan")
    sc.L("Lan", "warm", "Thirty-four days, brat. Same as yours. We'll be very punctual together.", shot="mcu")
    sc.beat(1.4, "cu", who="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 10 · The Operator"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ Quests ═══
    sc = Talk("quests", YARD("morning"), {"ren": C(760, weapon="broom")}, music=("system", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.sys("MAIN QUEST", ["Keep Moonwell lit.", "Do not ask about the Operator.", "Reward: peace of mind!"], d=5.2)
    sc.L("System", "cheerful", "Main quest! Keep Moonwell lit. Do not ask about the operator. Reward, peace of mind!", shot="wide")
    sc.L("Ren", "cold", "That's not a quest. That's a warning.", shot="cu")
    sc.sys("HIDDEN QUEST", ["Stop talking to the walls.", "People are starting to notice."], d=4.4, glitch=True)
    sc.L("SystemLan", "glitch_soft", "Stop talking to the walls, brat. People are starting to notice.", shot="wide")
    sc.L("Narrator", "cold", "She only ever spoke when she was breaking something. I'd started to wonder what it cost her to break it.", shot="ren")
    sc.end(0.4)

    # ═══ Lan at dawn — the Red Kite again ═══
    cast = {"lan": C(700, weapon="sword"), "ren": C(1180, weapon="broom", face=-1)}
    sc = Talk("lan_morning", YARD("dawn"), cast, music=("family", 0.42), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "My master trained at dawn with the sword she'd taken back from the sea. She'd decided to spend her thirty-four days the way she spent everything. Loudly.", shot="wide")
    sc.act("lan", "sheathe")
    sc.L("Lan", "firm", "Brat. Your sweeping's gone quiet. You used to hum. Badly.", shot="mcu")
    sc.L("Ren", "quiet", "I'm listening.", shot="cu")
    sc.L("Lan", "firm", "To what? The broom?", shot="mcu")
    sc.L("Ren", "quiet", "To the Hall.", shot="cu")
    sc.L("Lan", "warm", "The Hall doesn't talk back. Whatever's talking back to you, tell it I'd like a word.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ Su's audit — Gao's books ═══
    cast = {"ren": C(760, weapon="broom"), "suqing": C(1160, face=-1, weapon="sword", s=0.95)}
    sc = Talk("su_book", HALL(), cast, music=("mystery", 0.42), amb="interior_dawn", lead=1.2, narr=("wide", "ren"))
    sc.act("suqing", "ledger")
    sc.sfx("bead_click", 0.6)
    sc.L("SuQing", "cold", "Gao's books. I took them off the cave wall while you were busy being heroic. Every lamp he ever bought on the Long Road.", shot="mcu")
    sc.beat(3.6, "insert", what="gao_book")
    sc.L("SuQing", "cold", "Every line balances. Except one. Your master's twenty years were in the Red Kite sword. When she took it back, they left the sword. Nobody received them.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Then where are they?", shot="cu")
    sc.L("SuQing", "quiet", "Oil is conserved, Keeper. Somewhere, something is burning very well on about twenty years.", shot="mcu")
    sc.L("Ren", "cold", "About. You rounded.", shot="cu")
    sc.L("SuQing", "cold", "Twenty years and four days. I was tired.", shot="mcu")
    sc.L("SuQing", "quiet", "What does she sound like? Your System. When she isn't being cheerful.", shot="cu")
    sc.L("Ren", "quiet", "Like somebody who's already said goodbye.", shot="cu")
    sc.sfx("chime", 0.6)
    sc.act("suqing", "walk", x=2300, face=1)
    sc.L("Narrator", "cold", "The System chimed. Su Qinghe picked up her books and left. She never stayed in a room when the System spoke. I'd always thought it was manners.", shot="wide")
    sc.end(0.4)

    # ═══ Gu Sheng — the impound ═══
    cast = {"lan": C(520, weapon="sword"), "ren": C(780, weapon="broom"), "jun": C(260, s=0.9),
            "gu": C(1300, look="gu", weapon="sword", face=-1), "guard": C(1580, look="guard", weapon="spear", face=-1)}
    sc = Talk("gu_arrives", YARD("noon"), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("GuSheng", "smug", "By order of the Enforcement Hall. Your Sect Leader is dead, without an heir. A sect without a head has no Hall. Its lamps are impounded.", shot="mcu")
    sc.L("Lan", "firm", "The Keeper of the Hall is the heir. That's me.", shot="mcu")
    sc.L("GuSheng", "smug", "A woman with thirty-four days? The Alliance doesn't register heirs with an expiry date.", shot="mcu", react=True)
    sc.L("Jun", "fast", "He's back! Inspector! Did you bring the book? I want to check my spelling.", shot="mcu")
    sc.L("GuSheng", "furious", "This time it's done properly. Instructor Hu. A duel, sword to sword. Unless you're saving your days.", shot="mcu")
    sc.L("Lan", "firm", "Brat. Hold my soup.", shot="mcu")
    sc.end(0.3)

    # ── FIGHT 2 (skirmish): Lan vs Gu Sheng, sword never drawn ──
    fx = Fight("fight_gu", YARD("noon", well=0.2),
               {"lan": C(700, weapon="sword", face=1), "gu": C(1240, look="gu", weapon="sword", face=-1)},
               music=("journey", 0.58), amb="mountain_wind", lead=0.3)
    fx.say("GuSheng", "smug", "Enforcement Sword. Draw, Instructor.", hold=True)
    fx.attack("gu", "lan", "thrust", "parry", d=0.4, push=130, name="Enforcement Sword: First Seal")
    fx.trade("gu", "lan", n=6, d=0.26)
    fx.phase("gu", "lan", 6, seed=1011, waves=False, aerial=False)
    ge = fx.say("GuSheng", "furious", "Draw your sword!", hold=False)
    fx.phase("lan", "gu", 6, seed=1012, waves=False, aerial=False)
    fx.cur = max(fx.cur, ge + 0.3)
    fx.say("Lan", "firm", "For you? I'd have to clean it afterwards.", hold=True)
    fx.attack("lan", "gu", "swing", "hit", d=0.38, push=120, power=1.6, color=P_RED, name="Scabbard: Manners")
    fx.attack("lan", "gu", "sweep", "fall", d=0.45, push=200, power=2.0, color=P_RED)
    t = fx.cur
    fx.mv("gu", "slide", 0.6, at=t, x1=1620)
    fx.fx("splash", t + 0.5, 1620, y=-160, c="#9fdcff")
    fx.sfx("water_splash_big", 0.8, at=t + 0.5)
    fx.cur = t + 1.2
    fx.sfx("crowd_laugh", 0.5)
    fx.say("Narrator", "warm", "Gu Sheng spent the afternoon in our well bucket. Jun lowered him down twice more, to make sure he'd learned something.", hold=True, circle=0)
    fx.end(0.2)

    cast = {"gu": C(1560, look="gu", pose="kneel", face=-1), "jun": C(1260, s=0.9, face=1), "lan": C(700, weapon="sword"),
            "patriarch": C(300, look="crane", face=1)}
    sc = Talk("gu_after", YARD("noon", well=0.2), cast, music=("family", 0.42), amb="mountain_wind", lead=0.4, narr=("wide",))
    sc.L("GuSheng", "furious", "This is an outrage. I'm wet. I'm an inspector, and I'm wet.", shot="mcu")
    sc.L("Jun", "proud", "You're also spelled wrong. It's G, U. One more time?", shot="mcu")
    sc.L("Patriarch", "cold", "Gu Sheng. Out of the bucket.", shot="mcu")
    sc.L("Patriarch", "cold", "Instructor Hu. I'll register you as Sect Leader of Moonwell. Not for you. For the lamps.", shot="mcu", to="lan")
    sc.L("Lan", "firm", "And what does that cost me, Patriarch?", shot="mcu")
    sc.L("Patriarch", "cold", "Nothing. It cost me something. A man came to my study last night, dripping wet. He left one word on my desk, written in sea water. Operator.", shot="mcu", react=True)
    sc.L("Patriarch", "heavy", "Sixty years in the Alliance, and I've only ever read that word in one place. Heaven's own Ledger. Heaven keeps a desk for every System it lends a mortal. Someone sits at it.", shot="cu")
    sc.end(0.4)

    # ═══ The Hall — the lamp that won't balance ═══
    cast = {"ren": C(900, weapon="broom")}
    sc = Talk("hall_lamps", HALL(), cast, music=("mystery", 0.42), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Every lamp in the Hall burns on its owner's oil. I'd counted them every night since I was twelve. That night, one of them didn't add up.", shot="wide")
    sc.beat(3.0, "insert", what="hall_lamp")
    sc.L("Ren", "cold", "System. My master's lamp. How much oil?", shot="cu")
    sc.sys("HU LAN", ["OIL: 34 DAYS", "Flame: brighter than expected!", "This is fine!"], d=4.6, glitch=True)
    sc.L("System", "cheerful", "Hu Lan! Thirty-four days! The flame is brighter than expected! This is fine!", shot="wide")
    sc.L("Narrator", "heavy", "For a moment I thought her lamp had two flames. Then I blinked, and it had one. I'd been awake a long time.", shot="ren")
    sc.end(0.4)

    # ── FIGHT (skirmish): the second night — the bailiffs come for the Hall ──
    fx = Fight("fight_bailiffs", YARD("night", well=0.6),
               {"ren": C(760, weapon="broom", face=1), "cultist": C(1280, look="cultist", face=-1),
                "feng": C(440, look="feng", weapon="sword", face=1), "jun": C(160, s=0.9, face=1), "cultist2": C(1600, look="cultist", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.2)
    fx.say("Narrator", "cold", "Collection, nightly, the bill had said. The sea was very good at keeping appointments.", hold=False)
    fx.attack("cultist", "ren", "palm", "block", d=0.4, push=140, color="#3fb8a8")
    fx.trade("ren", "cultist", n=6, d=0.26)
    fx.phase("ren", "cultist", 7, seed=1061, aerial=False)
    fx.attack("feng", "cultist2", "thrust", "hit", d=0.38, push=110, power=1.6, name="Iron Crane: Folded Wing")
    fx.phase("cultist2", "feng", 6, seed=1062, waves=False, aerial=False)
    fx.say("Feng", "posh", "Second night running. I'm starting to think they like us.", hold=False)
    fx.phase("ren", "cultist", 7, seed=1063, aerial=False)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["cultist2"], d=F(0.8), c="#9cf07a")
    fx.sfx("quack", 0.8, at=t + 0.5)
    fx.fx("blast", t + 1.1, fx.pos["cultist2"], c="#fff27a", p=1.2)
    fx.mv("cultist2", "fall", 1.0, at=t + 1.1, x1=fx.pos["cultist2"] + 200)
    fx.cur = t + 1.6
    fx.say("Jun", "proud", "Duck number one! Forty-nine to go!", hold=True)
    fx.attack("ren", "cultist", "sweep", "fall", d=0.5, push=120, power=1.8, name="Broom Form: Sweeping")
    fx.mv("cultist", "dissolve", 1.2)
    fx.mv("cultist2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.sys("ARREARS", ["Collection: HALL OF LAMPS", "Payment: DECLINED", "Declined by: OPERATOR"], d=4.8, glitch=True)
    fx.say("SystemLan", "glitch_soft", "Not tonight. Not from my Hall.", hold=True, circle=0)
    fx.say("Narrator", "cold", "In fifteen years, the System had never declined anything on my behalf. It had only ever charged me.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ Wu Shen — the sea is shopping ═══
    cast = {"ahmei": C(820, s=0.75), "wushen": C(1180, face=-1, weapon="oar"), "ren": C(500, weapon="broom")}
    sc = Talk("wushen", YARD("dusk", well=0.3), cast, music=("lament", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("WuShen", "gravel", "The ferrymen say the sea's stopped collecting at the docks, Keeper. It's buying instead. Dates. Futures. Anything somebody will sell.", shot="mcu")
    sc.L("AhMei", "tiny", "Papa says the sea has gone shopping.", shot="cu")
    sc.L("WuShen", "gravel", "When the sea shops, it's for something it can't take by force. Something somebody has to sell it.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Nobody in Moonwell is selling.", shot="cu")
    sc.L("WuShen", "gravel", "Everybody sells, Keeper. They only argue about who signs.", shot="mcu")
    sc.end(0.4)

    # ═══ WORDLESS — the living who died: soup for an empty bed ═══
    sc = Talk("wordless", CHAMBER, {"lan": C(980, pose="sit", weapon="sword"), "ren": C(500, face=1)}, music=("lament", 0.55), amb="interior_dusk", lead=0.0)
    sc.beat(3.6, "wide")
    sc.act("lan", "give_bun")
    sc.beat(3.2, "mcu", who="lan")
    sc.beat(3.6, "insert", what="soup_bowl")
    sc.beat(2.8, "cu", who="ren")
    sc.act("ren", "walk", x=820)
    sc.beat(2.6, "wide")
    sc.act("ren", "tea")
    sc.beat(3.2, "two", who="ren", other="lan")
    sc.act("lan", "laugh")
    sc.beat(3.0, "mcu", who="lan")
    sc.act("lan", "smile")
    sc.beat(3.4, "wide")
    sc.end(0.5)

    # ═══ Yin Yu — two deliveries ═══
    cast = {"ren": C(860, weapon="broom"), "yinyu": C(1360, look="yinyu", face=-1, pose="wall")}
    sc = Talk("yinyu", YARD("dusk", well=0.3), cast, music=("mystery", 0.4), amb="mountain_wind", lead=0.8, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Night Courier. Two deliveries tonight, Keeper. One came down. One went up.", shot="mcu")
    sc.L("Ren", "cold", "Up?", shot="cu")
    sc.L("YinYu", "quiet", "From your auditor. Postage was a memory. I didn't ask whose. Addressed in gold ink, to an office that doesn't have a door.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Su writes to the Alliance every week.", shot="cu")
    sc.L("YinYu", "amused", "The Alliance doesn't take gold ink, Keeper. Free advice. People who don't round don't make mistakes. They make choices.", shot="mcu")
    sc.L("YinYu", "quiet", "And the one that came down. It's from the sea. It's for Qiao Bai. He's already reading it. With his eyes shut.", shot="mcu")
    sc.end(0.4)

    # ═══ Jun on the north stairs ═══
    cast = {"jun": C(760, pose="sit", s=0.9), "ren": C(1120, pose="sit", face=-1)}
    sc = Talk("jun_stairs", {"kind": "moonwell", "view": "stairs", "tod": "night"}, cast, music=("family", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Jun", "quiet", "Ren. When you came back. From the other life. Did you come back alone?", shot="mcu")
    sc.L("Ren", "quiet", "I thought so.", shot="cu")
    sc.L("Jun", "warm", "Nobody comes back alone. I didn't. I came back with you yelling at me on these stairs.", shot="mcu", react=True)
    sc.L("Jun", "proud", "Also, I've named all fifty ducks. Forty-nine of them are called Gu Sheng.", shot="mcu")
    sc.L("Ren", "quiet", "And the fiftieth?", shot="cu")
    sc.L("Jun", "warm", "Ren. Obviously. It's the one that comes back.", shot="mcu")
    sc.end(0.4)

    # ── FIGHT 3 (medium): Qiao Bai sleepwalks to the sea ──
    fx = Fight("fight_qiao", FLATS(tide=0.3),
               {"ren": C(640, weapon="broom", face=1), "qiao": C(1300, look="qiao", weapon="spear", face=-1)},
               music=("battle_dark", 0.6), amb="night_calm", lead=0.3)
    fx.say("Narrator", "cold", "I found him on the shore below the cliff, walking into the sea in his sleep. He'd asked me to hit him. I'd promised the bucket.", hold=True)
    fx.say("Ren", "cold", "Qiao. Wake up. You told me to do this.", hold=True)
    fx.attack("qiao", "ren", "thrust", "block", d=0.42, push=170, power=1.8, color="#7ab0ea", name="Azure Tide: Undertow")
    fx.attack("qiao", "ren", "swing", "parry", d=0.38, push=130, power=1.6, color="#7ab0ea")
    fx.trade("qiao", "ren", n=8, d=0.27)
    fx.phase("qiao", "ren", 14, seed=1021)
    fx.say("Narrator", "cold", "Asleep, he was better than he'd ever been awake. No pride in it. Just the sea, moving his arms for him.", hold=False)
    fx.phase("ren", "qiao", 12, seed=1022)
    fx.say("GaoTide", "whisper", "Good evening, Keeper. I write through whoever's asleep. It's cheaper than pearls.", hold=True)
    fx.phase("qiao", "ren", 12, seed=1023)
    fx.sys("STATUS", ["FLAME: 21%", "Opponent: asleep.", "Do not wake him gently!"], d=4.2, glitch=True)
    fx.wave("qiao", "ren", "block", name="Azure Tide: Second Wave", charge=0.6, travel=0.4, power=2.0, color="#7ab0ea")
    fx.attack("qiao", "ren", "thrust", "fall", d=0.45, push=150, power=2.2, color="#7ab0ea")
    fx.guard(0.6)
    fx.cur = fx.say("GaoTide", "whisper", "Heaven's Registrar is coming down at dawn, Keeper. For the woman at your desk. Somebody sent for him.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "qiao", 14, seed=1024)
    fx.say("Ren", "hard", "Who sent for him?", hold=True)
    fx.phase("qiao", "ren", 10, seed=1025)
    fx.say("GaoTide", "whisper", "Somebody with very good handwriting. Somebody who never rounds.", hold=True)
    fx.phase("ren", "qiao", 12, seed=1026)
    fx.phase("qiao", "ren", 8, seed=1027)
    fx.say("GaoTide", "whisper", "He's never lost a case, you know. I'd love to see you try.", hold=True)
    fx.phase("ren", "qiao", 12, seed=1028)
    fx.say("Narrator", "cold", "I hit him with the broom four times. He didn't wake. The sea doesn't feel brooms. It only feels the shore.", hold=False)
    fx.phase("qiao", "ren", 12, seed=1029)
    fx.wave("qiao", "ren", "dodge", charge=0.45, travel=0.35, kind="whipwave", color="#7ab0ea")
    fx.phase("ren", "qiao", 8, seed=1030, waves=False)
    fx.attack("qiao", "ren", "swing", "heavy", d=0.45, push=120, power=2.0, color="#7ab0ea")
    fx.say("Ren", "cold", "Qiao. I'm sorry. I promised.", hold=True)
    t = fx.cur
    fx.mv("ren", "throw", 0.5, name="Moonwell Bucket: Rude Awakening")
    fx.fx("blast", t + 0.6, fx.pos["qiao"], c="#fff27a", p=1.4)
    fx.sfx("wood_crash", 0.9, at=t + 0.6)
    fx.mv("qiao", "fall", 1.0, at=t + 0.6, x1=fx.pos["qiao"] + 200)
    fx.cur = t + 2.0
    fx.say("QiaoBai", "broken", "Frog. Did you just hit me with the bucket?", hold=True, circle=0)
    fx.say("Ren", "cold", "You asked.", hold=True, circle=0)
    fx.say("QiaoBai", "quiet", "I did. Thank you. Ow.", hold=True, circle=0)
    fx.end(0.3)

    cast = {"qiao": C(1240, look="qiao", pose="sit", face=-1), "ren": C(760, weapon="broom")}
    sc = Talk("qiao_after", FLATS(tide=0.3), cast, music=("tension", 0.42), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("QiaoBai", "quiet", "He talks through me when I sleep. Whatever he said, frog, he meant you to hear it. Gao never wastes a word.", shot="mcu")
    sc.L("Ren", "cold", "He wants me to fight the Registrar.", shot="cu")
    sc.L("QiaoBai", "cold", "Or he wants you to find out who sent for him. And be standing there when you do.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Patriarch — how Gao Wen played cards ═══
    cast = {"patriarch": C(1180, look="crane", face=-1), "ren": C(720, weapon="broom")}
    sc = Talk("patriarch_cards", YARD("night", well=0.2), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "I'm still looking for Gao Wen, Keeper. I keep finding his footprints. Wet, and always one step ahead.", shot="mcu")
    sc.L("Patriarch", "heavy", "When we were young, we played cards every night. He'd lose the first nine hands. On purpose. Smiling. So you'd bet everything you had on the tenth.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And the tenth?", shot="cu")
    sc.L("Patriarch", "cold", "I never once saw him lose the tenth. Count your wins against him, Keeper. If you've won nine, stop playing.", shot="cu")
    sc.end(0.4)

    # ═══ MIDPOINT — the Operator ═══
    cast = {"ren": C(720, weapon="broom", pose="sit"), "langhost": C(1180, look="lan", face=-1, ghost=0.55)}
    sc = Talk("operator", HALL(out=0.6), cast, music=("lament", 0.46), amb="interior_dusk", lead=1.4, narr=("wide", "ren"))
    sc.L("Ren", "quiet", "Master. Your twenty years. Gao's books say nobody received them.", shot="cu")
    sc.sys("OPERATOR SESSION", ["Speaking costs oil.", "Keep it short, brat."], d=4.4, glitch=True)
    sc.L("SystemLan", "glitch_soft", "I received them.", shot="mcu")
    sc.L("Ren", "hard", "You're stealing from her.", shot="cu")
    sc.L("SystemLan", "glitch_soft", "From me, brat. It's my own oil. I'm only holding it where she can't spend it.", shot="mcu", react=True)
    sc.L("SystemLan", "glitch_soft", "She'd spend it on you in a week. I know. I did. In your first life I traded the Lamp nineteen years to get you through a fever. You don't remember the fever. That's how good a trade it was.", shot="mcu")
    sc.beat(1.6, "cu", who="ren")
    sc.L("SystemLan", "glitch_soft", "Your ascension. Thirty-four days. Do you know who set the date?", shot="mcu")
    sc.sys("ASCENSION · BAI REN", ["Heaven's date: next spring", "Moved by: OPERATOR", "New date: day 34"], d=5.4, glitch=True)
    sc.L("Ren", "broken", "You moved my death.", shot="cu")
    sc.L("SystemLan", "glitch_soft", "Your ascension. Heaven comes down for the bright ones on their day. In thirty-four days it comes down for her. Last time she died alone, in a corridor.", shot="mcu", react=True)
    sc.L("SystemLan", "glitch_soft", "This time, Heaven will find you standing right next to her. With twenty years in your hand to throw at it.", shot="mcu")
    sc.L("SystemLan", "glitch_soft", "That's the plan. It's a terrible plan. It's the only one I had oil for.", shot="two")
    sc.L("Ren", "quiet", "Does it hurt? Talking like this?", shot="cu")
    sc.L("SystemLan", "glitch_soft", "I'm a voice, brat. Voices don't hurt. They just get quieter.", shot="mcu")
    sc.L("Ren", "quiet", "Then talk less.", shot="cu")
    sc.L("SystemLan", "glitch_soft", "Ha! Not a chance.", shot="mcu")
    sc.L("Ren", "quiet", "And you? What happens to you on day thirty-four?", shot="cu")
    sc.L("SystemLan", "glitch_soft", "Chin up, brat. Chin up.", shot="mcu")
    sc.L("Narrator", "heavy", "She'd been dead for fifteen years, and she was still making plans for me in a language I wasn't allowed to read.", shot="ren")
    sc.end(0.4)

    # ═══ Lan learns ═══
    cast = {"lan": C(760, weapon="sword"), "ren": C(1160, weapon="broom", face=-1)}
    sc = Talk("lan_learns", HALL(out=0.4), cast, music=("family", 0.42), amb="interior_dusk", lead=1.0, narr=("ren", "wide"))
    sc.L("Lan", "firm", "Brat. Who are you talking to? And don't say nobody. You said nobody last night, and then you cried on the broom.", shot="mcu")
    sc.beat(1.4, "cu", who="ren")
    sc.L("Ren", "quiet", "You. From my first life. She's my System, Master. She's been in my head for fifteen years.", shot="cu", react=True)
    sc.beat(2.0, "mcu", who="lan")
    sc.L("Lan", "quiet", "Is she very rude?", shot="mcu")
    sc.L("Ren", "quiet", "Very.", shot="cu")
    sc.L("Lan", "warm", "Good. Then it's me.", shot="mcu")
    sc.L("Lan", "firm", "Does she have my twenty years?", shot="mcu")
    sc.L("Ren", "cold", "Yes. And she moved my ascension to your day. So I'd be there.", shot="cu")
    sc.L("Lan", "firm", "Then let her keep them. If she's me, she has a plan. And if she's me, it's a terrible one. Let's go and find out which part.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ Su — gold on her fingers ═══
    cast = {"suqing": C(1100, weapon="sword", s=0.95, face=-1), "ren": C(700, weapon="broom")}
    sc = Talk("su_ink", YARD("night", well=0.2), cast, music=("tension", 0.4), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.act("suqing", "beads")
    sc.sfx("bead_click", 0.6)
    sc.L("Narrator", "cold", "Su Qinghe was in the yard at midnight, counting her beads. She counted thirty-three. The System hadn't said thirty-three yet.", shot="wide")
    sc.beat(3.2, "insert", what="gold_ink")
    sc.L("Ren", "cold", "Your fingers. That's not your ink.", shot="cu")
    sc.L("SuQing", "cold", "Lamp oil. I was in the Hall.", shot="mcu")
    sc.L("Ren", "cold", "Lamp oil is not gold, Su.", shot="cu")
    sc.L("SuQing", "quiet", "Go to bed, Keeper.", shot="mcu")
    sc.L("SuQing", "quiet", "What does she sound like? When she says your name.", shot="cu")
    sc.L("Ren", "quiet", "She doesn't. She calls me brat.", shot="cu")
    sc.L("SuQing", "quiet", "Mm. I'd have liked somebody to remember me that badly.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The smart villain — Gao on the shore ═══
    cast = {"ren": C(700, weapon="broom"), "gao": C(1300, look="tidelord", face=-1)}
    sc = Talk("gao_shore", FLATS(tide=0.2), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Keeper. You got my letter. You hit the envelope with a bucket, but you got it.", shot="mcu")
    sc.L("GaoTide", "velvet", "The Registrar is honest. That's what makes him dangerous. He'll lift the woman off your desk, put the twenty years back where they belong, and your ascension back on Heaven's calendar. Next spring.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Why tell me?", shot="cu")
    sc.L("GaoTide", "velvet", "Because you'll fight him. You always fight. And a Keeper with no one at his desk is a Keeper nobody is protecting. I can wait for spring. I'm the sea. I'm very patient.", shot="wide")
    sc.L("Ren", "cold", "You never tell me anything that's only true.", shot="cu")
    sc.L("GaoTide", "velvet", "And you never stop listening. That's why we get on.", shot="mcu")
    sc.L("Narrator", "cold", "He never lied. I'd learned that. He just always arrived knowing what you'd do with the truth.", shot="ren")
    sc.end(0.4)

    # ═══ The vigil ═══
    cast = {"lan": C(460, weapon="sword"), "feng": C(720, look="feng", weapon="sword"), "ren": C(1000, weapon="broom"),
            "jun": C(1300, face=-1, s=0.9)}
    sc = Talk("vigil", YARD("night", well=0.2), cast, music=("tension", 0.44), amb="night_calm", lead=0.8, narr=("ren", "wide"))
    sc.L("Feng", "posh", "My father says Heaven's Registrar has never lost a case. He also says he's never been rude to anyone. Even the ones he collected.", shot="mcu")
    sc.L("Jun", "warm", "I made fifty ducks. They're useless against Heaven. I checked. But they're very loud.", shot="mcu")
    sc.L("Lan", "firm", "Nobody fights Heaven over me. I said that about the sea, too. Nobody listened then, either.", shot="mcu")
    sc.L("Ren", "cold", "It's not over you, Master. It's over her.", shot="cu")
    sc.L("Lan", "quiet", "Brat. She is me.", shot="mcu")
    sc.L("Feng", "posh", "For the record, I've never fought Heaven. My father will want to know if I win.", shot="mcu")
    sc.L("Jun", "fast", "And if you lose?", shot="mcu")
    sc.L("Feng", "posh", "Then he'll want to know how. In writing.", shot="mcu")
    sc.L("Narrator", "cold", "We waited for dawn in the yard. Four people, fifty ducks, and a woman nobody else could hear.", shot="wide")
    sc.end(0.5)

    # ═══ The Registrar descends ═══
    cast = {"lan": C(420, weapon="sword"), "ren": C(700, weapon="broom"), "feng": C(180, look="feng", weapon="sword"),
            "registrar": C(1240, look="registrar", weapon="spear", face=-1), "suqing": C(1580, weapon="sword", s=0.95, face=-1)}
    sc = Talk("registrar", YARD("dawn", threads=True), cast, music=("villain_light", 0.46), amb="dawn_calm", lead=1.6, narr=("wide", "ren"))
    sc.sfx("bell_far", 0.8, at=sc.t0 + 0.3)
    sc.L("Narrator", "cold", "At dawn, the threads came down. Not for anyone's lamp. For a desk.", shot="wide")
    sc.L("Registrar", "calm", "Moonwell Sect. Good morning. I am Shen Ji, Registrar of the Ledger of Heaven. I apologise for the hour. Heaven keeps early accounts.", shot="mcu")
    sc.L("Registrar", "calm", "A complaint has been lodged. An unlicensed operator is seated at the desk of a mortal System, in this sect, burning oil that is on no ledger.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Who lodged it?", shot="cu")
    sc.L("Registrar", "calm", "The complainant asked to be named. It was part of her price.", shot="mcu")
    sc.act("suqing", "walk", x=1440)
    sc.beat(3.4, "insert", what="su_report")
    sc.L("SuQing", "quiet", "Me, Keeper.", shot="mcu")
    sc.beat(1.8, "cu", who="ren")
    sc.L("Ren", "broken", "Why?", shot="cu")
    sc.L("SuQing", "cold", "Year twenty-three. You don't remember me in it. Heaven does. It offered me the year back. The year somebody remembered me.", shot="mcu", react=True)
    sc.L("SuQing", "quiet", "I don't round, Keeper. I just did the sum. A hundred times. It came out the same every time.", shot="cu")
    sc.L("Lan", "firm", "And the one in his head. What does she get?", shot="mcu")
    sc.L("Registrar", "calm", "Retirement. The oil returns to its owner. The Keeper's ascension returns to Heaven's schedule. I'm told it is a kindness.", shot="mcu")
    sc.L("Ren", "hard", "If you take her, my master dies alone on day thirty-four. Again.", shot="cu")
    sc.L("Registrar", "calm", "That is her schedule, Keeper. Heaven did not write it. Heaven only keeps it.", shot="mcu")
    sc.L("Ren", "hard", "Then I challenge it.", shot="cu")
    sc.L("Registrar", "calm", "Heaven accepts contests, by combat, by custom. I should warn you. I have never lost one. I have also never enjoyed one.", shot="mcu", react=True)
    sc.end(0.2)

    # ── FINALE I: Ren vs the Registrar ──
    fx = Fight("fight_reg", YARD("dawn", threads=True),
               {"ren": C(640, weapon="broom", face=1), "registrar": C(1300, look="registrar", weapon="spear", face=-1),
                "suqing": C(2300, weapon="sword", face=-1), "lan": C(-600, weapon="sword", face=1)},
               music=("battle_final", 0.62), amb="dawn_calm", lead=0.2)
    fx.attack("registrar", "ren", "thrust", "block", d=0.42, push=170, power=2.0, color=P_GOLD, name="Heavenly Writ: First Article")
    fx.trade("registrar", "ren", n=8, d=0.25)
    fx.phase("registrar", "ren", 14, seed=1031)
    fx.say("Registrar", "calm", "You hold a broom like a sword, Keeper. And a sword like a broom. Where did you learn both?", hold=False)
    fx.phase("ren", "registrar", 12, seed=1032)
    fx.say("Ren", "cold", "Sweeping. Fifteen years of it.", hold=True)
    fx.phase("registrar", "ren", 12, seed=1033)
    fx.sys("STATUS", ["FLAME: 18%", "Opponent: HEAVEN.", "Recommendation: apologise!"], d=4.4, glitch=True)
    fx.wave("registrar", "ren", "block", name="Heavenly Writ: Second Article", charge=0.6, travel=0.4, power=2.2, color=P_GOLD)
    fx.attack("registrar", "ren", "swing", "fall", d=0.5, push=150, power=2.4, color=P_GOLD)
    fx.guard(0.6)
    fx.cur = fx.say("Registrar", "calm", "Stay down, Keeper. There is no shame in losing to the calendar.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "registrar", 14, seed=1034)
    fx.say("Narrator", "cold", "He fought like a clerk. Every blow filed exactly where it belonged. I couldn't find a single one out of place.", hold=False)
    fx.phase("registrar", "ren", 12, seed=1035)
    fx.say("Registrar", "calm", "The decommission has begun, Keeper. You can feel it, I think.", hold=True)
    fx.sys("DECOMMISSION", ["OPERATOR · HU LAN (first life)", "Progress: 31%"], d=4.6, glitch=True)
    fx.say("SystemLan", "glitch_soft", "Brat. Elbows.", hold=True)
    fx.phase("ren", "registrar", 10, seed=1036)
    fx.attack("ren", "registrar", "sweep", "block", d=0.45, push=120, power=2.0, color=P_AMBER, name="Broom Form: Threshold")
    fx.attack("registrar", "ren", "thrust", "heavy", d=0.45, push=140, power=2.2, color=P_GOLD)
    t = fx.cur
    fx.mv("suqing", "run", 0.8, x1=1560)
    fx.fx("dash", t, 2000, dir=-1, c="#e8c060")
    fx.cur = t + 0.9
    fx.cur = fx.say("SuQing", "cold", "Registrar. Step back. This one is mine. I paid for it.", hold=False) + 0.3
    fx.end(0.1)

    # ── FINALE II: Ren vs Su — her own form ──
    fx = Fight("fight_su", YARD("dawn", threads=True),
               {"ren": C(700, weapon="broom", face=1), "suqing": C(1240, weapon="sword", face=-1)},
               music=("lament", 0.6), amb="dawn_calm", lead=0.2)
    fx.attack("suqing", "ren", "thrust", "parry", d=0.4, push=140, color="#e8c060", name="Ledger Sword: Exact Change")
    fx.trade("suqing", "ren", n=8, d=0.25)
    fx.phase("suqing", "ren", 10, seed=1041, waves=False)
    fx.say("SuQing", "cold", "Don't make me audit you, Keeper. I'm very thorough.", hold=False)
    fx.phase("ren", "suqing", 10, seed=1042, waves=False)
    fx.say("Narrator", "cold", "I had one technique I'd never used in front of her. In my first life, I learned it from a woman I couldn't remember. I only knew her hands.", hold=False)
    fx.phase("suqing", "ren", 8, seed=1043, waves=False)
    t = fx.cur
    fx.mv("ren", "cast", 1.4, name="Unnamed Form: Her Hands")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c="#e8c060", d=F(1.8), p=1.4)
    fx.sfx("riser", 0.6, at=t)
    fx.cur = t + 1.4
    fx.flurry("ren", "suqing", n=5, res=("block", "block", "parry", "block", "hit"), d=0.24, kinds=("swing", "thrust", "swing2"))
    fx.lock("ren", "suqing", d=1.8)
    fx.say("SuQing", "broken", "That's mine. That's my form. I made that.", hold=True)
    fx.say("Ren", "quiet", "I don't remember year twenty-three, Su. My hands do.", hold=True)
    t = fx.cur
    fx.mv("suqing", "kneel", 1.2)
    fx.sfx("sword_ring", 0.7, at=t + 0.3)
    fx.cur = t + 1.4
    fx.say("SuQing", "broken", "Go on, then. Go and lose to Heaven properly.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE III: Ren and Lan vs the Registrar; the Operator does the sum ──
    fx = Fight("fight_desk", YARD("dawn", threads=True),
               {"ren": C(640, weapon="broom", face=1), "registrar": C(1300, look="registrar", weapon="spear", face=-1),
                "lan": C(360, weapon="sword", face=1)},
               music=("battle_final", 0.62), amb="dawn_calm", lead=0.2)
    fx.say("Lan", "firm", "Registrar. You're collecting a woman with my name. I'd like a word with the collector.", hold=True)
    fx.attack("lan", "registrar", "swing", "block", d=0.4, push=150, power=2.0, color=P_RED, name="Red Kite: First Light")
    fx.trade("lan", "registrar", n=8, d=0.25)
    fx.phase("registrar", "lan", 12, seed=1051)
    fx.say("Registrar", "calm", "Instructor Hu. You are defending the thief who holds your own twenty years.", hold=False)
    fx.phase("lan", "registrar", 12, seed=1052)
    fx.say("Lan", "firm", "If she's a thief, she learned it from a very good teacher.", hold=True)
    fx.phase("ren", "registrar", 12, seed=1053)
    fx.sys("DECOMMISSION", ["OPERATOR · HU LAN (first life)", "Progress: 74%"], d=4.4, glitch=True)
    fx.say("SystemLan", "glitch_soft", "Brat. Stop. Let me do the sum.", hold=True)
    fx.say("Ren", "hard", "No. Not this time. You don't get to pay for everybody.", hold=True)
    fx.phase("registrar", "ren", 12, seed=1054)
    fx.say("Registrar", "roar", "Heavenly Writ. Final Article.", hold=True)
    t = fx.cur
    fx.mv("registrar", "cast", 2.2, name="Heavenly Writ: Final Article")
    fx.fx("aura", t, fx.pos["registrar"], who="registrar", c=P_GOLD, d=F(4.0), p=2.6)
    fx.fx("dragon", t + 0.5, fx.pos["registrar"], c=P_GOLD, d=F(4.4), tx=fx.pos["ren"])
    fx.camhint("wide", 2.2, at=t)
    fx.sfx("low_drone", 0.8, at=t)
    fx.mv("ren", "guard", 2.2, at=t)
    fx.cur = t + 2.2
    fx.attack("registrar", "lan", "swing", "fall", d=0.5, push=160, power=2.6, color=P_GOLD)
    fx.attack("registrar", "ren", "thrust", "heavy", d=0.5, push=140, power=2.4, color=P_GOLD)
    fx.guard(0.6)
    fx.cur = fx.say("Lan", "firm", "Get up, brat. Both of us. Now.", hold=False) + 0.2
    fx.rise("lan", d=0.8)
    fx.phase("lan", "registrar", 10, seed=1058, waves=False)
    fx.phase("ren", "registrar", 10, seed=1059)
    fx.lock("ren", "registrar", d=1.8)
    fx.say("Ren", "hard", "Master! Now!", hold=False)
    t = fx.cur
    fx.jump("lan", fx.pos["registrar"] - 160, h=420, d=0.8)
    fx.fx("land", fx.cur, fx.pos["lan"], y=0, c=P_RED)
    fx.attack("lan", "registrar", "swing", "heavy", d=0.45, push=120, power=2.6, color=P_RED, name="Red Kite: Last Light of Dusk")
    fx.attack("ren", "registrar", "sweep", "heavy", d=0.45, push=100, power=2.4, color=P_AMBER, name="Broom Form: Threshold")
    fx.guard(0.4)
    fx.say("Narrator", "cold", "We made him take one step back. One. In the whole history of Heaven, I don't think anyone had done that before.", hold=False)
    fx.phase("registrar", "ren", 10, seed=1056)
    fx.sys("DECOMMISSION", ["OPERATOR · HU LAN (first life)", "Progress: 99%"], d=3.8, glitch=True)
    fx.say("SystemLan", "glitch_soft", "Enough, brat. I'm doing it.", hold=True, circle=0)
    t = fx.cur
    fx.sfx("glitch", 0.9, at=t)
    fx.fx("aura", t + 0.3, fx.pos["lan"], who="lan", c=P_GHOST, d=F(4.0), p=2.2)
    fx.sfx("nova", 0.9, at=t + 0.6)
    fx.sys("TRANSFER", ["HU LAN (first life) → HU LAN", "OIL: 20 YEARS", "Oil is conserved."], d=5.0, at=t + 0.3)
    fx.cur = t + 1.2
    fx.say("SystemLan", "glitch_soft", "Twenty years, back where they belong. Chin up, brat. Both of you.", hold=True, circle=0)
    fx.sys("OPERATOR", ["Retired.", "By: herself."], d=4.4, glitch=True)
    fx.say("Lan", "quiet", "I'd have said it ruder.", hold=True, circle=0)
    fx.cur += 0.6
    fx.end(0.2)

    cast = {"registrar": C(1260, look="registrar", weapon="spear", face=-1), "ren": C(700, weapon="broom"), "lan": C(440, weapon="sword"),
            "suqing": C(1580, weapon="sword", s=0.95, face=-1, pose="kneel")}
    sc = Talk("verdict", YARD("dawn", threads=True), cast, music=("lament", 0.46), amb="dawn_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Registrar", "calm", "The operator has retired herself. There is nothing on the desk to collect. Heaven does not fine an empty chair.", shot="mcu")
    sc.act("registrar", "bow")
    sc.L("Registrar", "calm", "Keeper. You fought Heaven for a thief. Heaven notes it.", shot="mcu")
    sc.L("Ren", "quiet", "She was my master.", shot="cu")
    sc.L("Registrar", "calm", "Yes. Heaven has noted that as well.", shot="mcu", react=True)
    sc.L("Registrar", "calm", "Su Qinghe. Your fee. Heaven pays its debts. It is the only thing about Heaven that is never late.", shot="wide", to="suqing")
    sc.act("registrar", "palm_glow")
    sc.sfx("chime3", 0.7)
    sc.beat(2.2, "cu", who="suqing")
    sc.L("Narrator", "heavy", "He gave her back a year. She closed her eyes while it arrived, like somebody standing in rain they'd waited a long time for.", shot="ren")
    sc.end(0.4)

    cast = {"registrar": C(1160, look="registrar", weapon="spear", face=-1), "ren": C(760, weapon="broom")}
    sc = Talk("warning", YARD("dawn", threads=True), cast, music=("mystery", 0.42), amb="dawn_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Registrar", "calm", "A word, Keeper, from one clerk to another. Heaven's date for you is next spring. Keep it. Sell it to no one.", shot="mcu")
    sc.L("Ren", "cold", "I've never sold a day in my life.", shot="cu")
    sc.L("Registrar", "calm", "You won't have to. The System you'll wake up with tomorrow isn't Heaven, Keeper. Heaven keeps a ledger. That thing keeps a shop.", shot="mcu", react=True)
    sc.act("registrar", "float")
    sc.sfx("chime3", 0.6)
    sc.L("Narrator", "cold", "Then the threads went back up, and took him with them. Heaven, it turned out, didn't wait to be thanked.", shot="wide")
    sc.end(0.4)

    # ═══ Dawn — twenty years ═══
    cast = {"lan": C(560, weapon="sword"), "ren": C(820, weapon="broom"), "jun": C(320, s=0.9), "patriarch": C(1300, look="crane", face=-1),
            "feng": C(1560, look="feng", weapon="sword", face=-1)}
    sc = Talk("dawn", YARD("morning"), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.lamp("lan", "HU LAN", "OIL: 20 YEARS 33 DAYS", d=5.0)
    sc.L("Jun", "proud", "Twenty years! Instructor! You're rich! On a Wednesday!", shot="mcu")
    sc.L("Lan", "warm", "Twenty years. I'll waste them very carefully.", shot="mcu")
    sc.L("Patriarch", "cold", "Sect Leader Hu. Your registration. Signed. And a note from the Ledger of Heaven, which I've never received before and would like never to receive again.", shot="mcu")
    sc.L("Feng", "posh", "Father, you're smiling.", shot="mcu")
    sc.L("Patriarch", "cold", "I'm squinting. It's very early.", shot="cu")
    sc.end(0.4)

    cast = {"suqing": C(760, weapon="sword", s=0.95), "ren": C(1160, weapon="broom", face=-1)}
    sc = Talk("su_after", YARD("morning"), cast, music=("lament", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("SuQing", "quiet", "I remember it now, Keeper. Year twenty-three. All of it.", shot="mcu")
    sc.L("Ren", "quiet", "Was I kind to you?", shot="cu")
    sc.L("SuQing", "quiet", "You were. That's not the part I'll need time to forgive.", shot="mcu", react=True)
    sc.L("SuQing", "cold", "You didn't sell me to Gao, Keeper. I know who did, now. I'll tell you. Not today.", shot="cu")
    sc.act("suqing", "walk", x=-500, face=-1)
    sc.L("Narrator", "cold", "She walked out of the gate without counting her steps. It was the first time I'd ever seen her do that.", shot="wide")
    sc.end(0.4)

    # ═══ The roof — both of me ═══
    cast = {"lan": C(760, pose="sit", weapon="sword"), "ren": C(1120, pose="sit", face=-1)}
    sc = Talk("roof", YARD("dusk"), cast, music=("family", 0.44), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("Lan", "warm", "She gave me twenty years and gave you a lecture. I'd know my own handwriting anywhere.", shot="mcu")
    sc.L("Ren", "quiet", "She didn't say goodbye.", shot="cu")
    sc.L("Lan", "firm", "Of course she didn't. I never do. I leave very rude notes.", shot="mcu")
    sc.act("lan", "give_bun")
    sc.L("Lan", "warm", "Here. From me. Both of me. Don't read it in front of anyone. It's mostly insults.", shot="mcu", react=True)
    sc.L("Narrator", "warm", "It said, chin up, brat. Underneath, in smaller writing, it said, and the other one says so too.", shot="ren")
    sc.end(0.4)

    # ═══ CLIFFHANGER — default settings ═══
    cast = {"ren": C(900, weapon="broom")}
    sc = Talk("cliff", HALL(), cast, music=("cliff", 0.48), amb="interior_dusk", lead=1.2, narr=("ren", "wide"))
    sc.L("Narrator", "cold", "That night I swept the Hall, and for the first time in fifteen years, my head was quiet.", shot="wide")
    sc.L("Ren", "quiet", "System?", shot="cu")
    sc.sys("SYSTEM", ["Welcome back, Keeper!", "Previous operator: retired.", "Default settings restored."], d=5.0)
    sc.L("System", "cheerful", "Welcome back, Keeper! Your previous operator has been retired. Default settings restored!", shot="wide")
    sc.L("Ren", "quiet", "Master?", shot="cu")
    sc.beat(2.4, "cu", who="ren")
    sc.L("Narrator", "heavy", "Nothing. Then I looked at the top shelf.", shot="ren")
    sc.beat(3.8, "insert", what="two_flames")
    sc.L("Narrator", "heavy", "One wick. Two flames. I didn't know which one to talk to.", shot="insert:two_flames")
    sc.sfx("glitch", 0.9)
    sc.sys("ASCENSION · BAI REN", ["Heaven's date: next spring", "Purchased by: THE LONG ROAD", "New date: TONIGHT"], d=6.0, glitch=True)
    sc.L("System", "cheerful", "Ascension, Bai Ren! Your schedule has been purchased by the Long Road. New date, tonight! We look forward to serving you!", shot="wide")
    sc.beat(2.2, "cu", who="ren")
    sc.L("Narrator", "cold", "Every trade I'd ever tried, she'd denied. I'd thought it was stubbornness. It was the only lock on the door.", shot="ren")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1)},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "I gave your master her sword back, Keeper. Did you really think I lose swords?", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "Only one thing in the world ever said no to me. It sat at your desk. Thank you for clearing her chair.", shot="mcu")
    sc.L("GaoTide", "whisper", "I'll see you tonight, Keeper.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "Ascension"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "A Keeper with no one at his desk. A lamp with two flames. And a date, bought and paid for.", shot="wide")
    sc.L("Narrator", "warm", "Next time, Ascension. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep10")
