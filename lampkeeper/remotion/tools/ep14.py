#!/usr/bin/env python3
"""Episode 14 — "The Debt" — the director script.

    python3 tools/ep14.py && python3 tools/make_audio.py tools/cues/ep14.json

Story spine (Heaven passed the Keeper; now it bills the woman who paid for him):
  hook      HU LAN's lamp tag losing its letters. The world is forgetting her. Collector Wen arrives at the gate with two
            bailiffs (skirmish) — Lan forbids the black flame. NOTICE OF COLLECTION: ten days, midnight.
  setup     the rules: pay nineteen years from any lamp, poured willingly, or prove the oil never vanished. Every day a
            tenth of the world forgets her. TWIST 1: the black flame never had a lamp of its own; ten years were the
            fever, nine are every black flame Ren ever burned. He's been spending her. Vow: amber only.
  hunt      the Patriarch knows the sum to the month, has gold dust on his sleeves, a new ring, never forgets her, and
            recommends the Golden Ledger auction (traitor plants). Gao offers to buy and forgive it, for Ren's entry.
            Auditor Heng Yue, off the record: a gift between REGISTERED lamps is not a debt — sign a receipt on the
            original note. Nangong Che (arrogant young master) brings a writ for Moonwell's deed (medium fight): he can't
            see Lan any more, and she takes his belt. Hei Lang: the catalogue, paid in salt. Qiao: the sea reads her name
            "as stock". Blind training: "When nobody can see me, brat, listen."
  wordless  the north stairs: Lan, fading; the Demon's ghost offers his ember; she pushes his hand back; they sit.
  midpoint  Yin Yu steals the bank's private book: Lot IX was SOLD three days before the collection began, to "below the
            waterline". Any oil bid or paid goes to the holder — the sea. Not paying sends her to the sea too. Both
            roads go to the sea. Gao never bids on what he hasn't already bought.
  act 3     the Collector, fair: "I collect at midnight on the tenth, whoever holds the paper. I'd like to collect
            nothing." The auction: Madam Qian, Che in a new belt, Hei Lang, a drowned proxy. TWIST: the seller of record
            is Iron Crane — Feng was pledged to the Golden Ledger at one year old; Gao bought the pledge; one note for one
            son. The guarantor never forgets the debtor. Ren grabs the lot (skirmish): the proxy drags it into the vault.
  finale    the vault under the sea wall, high tide, the tenth night. I: the drowned in the dark — Ren fights by ear
            (Lan's training). II: Gao waits him out and begs him to burn black ("every flame of it is hers").
            The Demon lights the vault with his last ember, unasked. III: midnight — the Collector must collect; she
            fights Ren fairly while he writes the receipt in his own amber. "Received, with thanks." Nothing to collect.
  cliff     everyone remembers Lan. Gao keeps Feng's pledge; the Patriarch offers himself. The Demon's lamp is dark.
            In the sea, Gao: "Welcome home, Heavenly Demon. I've kept you a chair." NEW QUEST · THE DROWNED DEMON.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep14")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "Cultist": "drowned", "Demon": "demon", "YeHua": "yehua",
               "HeiLang": "heilang", "QiaoBai": "qiao", "Auditor": "auditor", "Scraper": "scraper", "YinYu": "yinyu",
               "Collector": "collector", "Auctioneer": "qian", "Nangong": "che", "NangongAo": "ao"})
QI.update({"gao": "#5fd6e8", "patriarch": "#eef2fa", "drowned": "#3fb8a8", "drowned2": "#3fb8a8", "demon": "#ff2a4a",
           "yehua": "#d03a5a", "heilang": "#e0a040", "qiao": "#7ab0ea", "auditor": "#ffe8a0", "scraper": "#f4f0e8",
           "scraper2": "#f4f0e8", "yinyu": "#b07cff", "collector": "#c8ccd8", "qian": "#ffd860", "che": "#f0c850", "ao": "#e0b050"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
STAIRS = {"kind": "moonwell", "view": "stairs", "tod": "night"}
ROAD = lambda tod="dusk": {"kind": "conclave", "view": "road", "tod": tod}  # noqa: E731
SHORE = lambda tod="night", **kw: {"kind": "lowtide", "view": "flats", "tod": tod, **kw}  # noqa: E731
BANK = lambda **kw: {"kind": "bank", "view": "auction", "tod": "night", **kw}  # noqa: E731
VAULT = lambda **kw: {"kind": "bank", "view": "vault", "tod": "night", **kw}  # noqa: E731
CAVE = {"kind": "lowtide", "view": "cave", "tod": "night", "flood": 0.6}
P_AMBER = "#ffd08a"
P_BLACK = "#ff2a4a"
P_SEA = "#5fd6e8"
P_IRON = "#c8ccd8"
P_LAN = "#ff6a5a"
P_GOLD = "#f0c850"
DM = "demon"

REN = dict(look="ren_demon", weapon="broom")


def episode():
    # ═══ COLD OPEN — a name tag going blank ═══
    sc = Talk("hook_tag", HALL(), {"ren": C(900, pose="sit", **REN)}, music=("mystery", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "Every lamp on Moonwell's shelves has a name tag. I wrote most of them myself. Nine days after Heaven passed me, one of them started losing its letters.", shot="wide")
    sc.beat(4.6, "insert", what="lan_tag")
    sc.L("Narrator", "heavy", "Hu Lan. My master. The ink wasn't fading. The world was. Heaven had finished with me, and sent the bill to her.", shot="insert:lan_tag")
    sc.end(0.1)

    cast = {"lan": C(620, weapon="sword"), "jun": C(1000, s=0.9, face=-1), "ren": C(1340, face=-1, **REN)}
    sc = Talk("hook_yard", YARD("morning", ducks=True), cast, music=("family", 0.42), amb="dawn_calm", lead=0.6, narr=("wide", "ren"))
    sc.sys("THE DEBT", ["Day 1 of 10.", "Debtor: HU LAN", "Forgotten by: Jun (sometimes)"], d=4.6, theme=DM)
    sc.L("Lan", "shout", "Morning forms! Jun! Sword up, elbow in, mouth shut!", shot="mcu")
    sc.L("Jun", "sheepish", "Sorry, Miss. Are you new? You shout like somebody I know.", shot="mcu")
    sc.L("Lan", "furious", "I've been shouting at you for eleven years, you duck-brained.", shot="mcu", react=True)
    sc.sfx("chain_rattle", 0.7)
    sc.L("Narrator", "cold", "That's when the gate opened by itself, and three men in iron grey walked into the yard as if they'd bought it.", shot="wide")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the bailiffs ──
    fx = Fight("hook_fight", YARD("morning", ducks=True),
               {"lan": C(560, weapon="sword", face=1), "scraper": C(1100, look="scraper", weapon="spear", face=-1),
                "ren": C(820, face=1, **REN), "scraper2": C(1480, look="scraper", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="dawn_calm", lead=0.2)
    fx.say("Scraper", "cold", "Debtor Hu Lan. Come quietly. Or come forgotten.", hold=False)
    fx.attack("scraper", "lan", "thrust", "block", d=0.4, push=130, color=P_IRON, name="Bailiff's Chain: Attachment")
    fx.trade("lan", "scraper", n=6, d=0.26)
    fx.phase("lan", "scraper", 7, seed=1401, aerial=False)
    fx.attack("scraper2", "ren", "swing", "block", d=0.38, push=120, close=True, color=P_IRON)
    fx.phase("ren", "scraper2", 6, seed=1402, waves=False, aerial=False)
    fx.say("Ren", "hard", "Master, get behind me. I'll burn them off the—", hold=True)
    fx.say("Lan", "shout", "No black! Not in my yard! Amber, brat, or nothing!", hold=True)
    fx.phase("scraper", "lan", 6, seed=1403, aerial=False)
    fx.phase("scraper2", "ren", 6, seed=1404, waves=False, aerial=False)
    fx.attack("ren", "scraper2", "sweep", "fall", d=0.5, push=120, power=1.8, color=P_AMBER, name="Broom Form: Sweeping")
    fx.attack("lan", "scraper", "swing", "fall", d=0.45, push=160, power=2.2, color=P_LAN, name="Red Kite: First Light")
    fx.mv("scraper", "dissolve", 1.2)
    fx.mv("scraper2", "dissolve", 1.2)
    fx.sfx("paper_burn", 0.6)
    fx.cur += 1.0
    fx.guard(0.4)
    fx.say("Narrator", "cold", "They folded like paper. The third man hadn't moved. He'd watched the whole thing, and taken notes.", hold=True, circle=0)
    fx.end(0.1)

    cast = {"lan": C(560, weapon="sword"), "ren": C(840, **REN), "collector": C(1300, look="collector", weapon="spear", face=-1)}
    sc = Talk("hook_after", YARD("morning", ducks=True), cast, music=("tension", 0.44), amb="dawn_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Collector", "cold", "Collector Wen, of the Court of the Ledger. Forgive the bailiffs, Madam. They're new. They think debts can be hurried.", shot="mcu")
    sc.sfx("wood_knock", 0.8)
    sc.beat(4.6, "insert", what="collection_notice")
    sc.L("Collector", "cold", "Ten days. I'll collect on the tenth, at midnight. With your permission, or without it. I'd prefer with.", shot="mcu")
    sc.L("Lan", "firm", "You'll get neither.", shot="mcu")
    sc.L("Collector", "quiet", "Then I'll come back with both, Madam. I always do.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "Heaven had sent a debt collector with manners. That was worse.", shot="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 14 · The Debt"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ The rules ═══
    cast = {"lan": C(440, weapon="sword"), "ren": C(760, **REN), "collector": C(1220, look="collector", weapon="spear", face=-1)}
    sc = Talk("debt_rules", YARD("morning", ducks=True), cast, music=("system", 0.4), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Collector", "cold", "The account is simple, Keeper. Nineteen years of oil, poured from her lamp into a lamp Heaven couldn't see. Heaven calls oil that vanishes theft.", shot="mcu")
    sc.L("Ren", "cold", "How is it paid?", shot="cu")
    sc.L("Collector", "cold", "Two ways. Nineteen years from any lamp, poured willingly. Or prove the oil never vanished. Nobody has ever managed the second.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Then take mine. Nineteen years.", shot="cu")
    sc.L("Collector", "quiet", "Your lamp has twenty-six left, Keeper. You'd die at thirty-one. Heaven wouldn't mind. Heaven likes round numbers.", shot="mcu")
    sc.L("Lan", "furious", "Over my dead body.", shot="mcu")
    sc.L("Collector", "cold", "That's the third way, Madam. Every day, a tenth of the world forgets you. On the tenth night, you're scraped. Nobody will mourn. They won't know to.", shot="mcu", react=True)
    sc.sys("THE DEBT", ["Owed: nineteen years", "Payment: any lamp, poured willingly", "Default: scraped, day 10, midnight"], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Successor. Payment from any lamp, poured willingly. I notice the word willingly. Heaven only puts that in when it's counting on somebody stupid.", shot="wide")
    sc.end(0.4)

    # ═══ TWIST 1 — whose oil the black flame burns ═══
    cast = {"lan": C(640, weapon="sword"), "ren": C(1000, face=-1, **REN)}
    sc = Talk("lan_secret", HALL(), cast, music=("lament", 0.44), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Ren", "cold", "Why did you stop me, Master? In the yard. The black would have finished them in one breath.", shot="cu")
    sc.L("Lan", "quiet", "Because it's mine, brat.", shot="mcu")
    sc.L("Lan", "heavy", "The drop I put in you when you were nine never had a lamp of its own. It burns from mine. Ten years for the fever. And every time since that you've burned black, it's drunk a little more.", shot="mcu", react=True)
    sc.beat(5.4, "insert", what="black_interest")
    sc.L("Narrator", "heavy", "The Ascension. The Conclave. The margin in Heaven. I'd been so proud of that flame. I'd been spending her.", shot="insert:black_interest")
    sc.sys("RECORD", ["Black flame: fuelled by HU LAN", "Every use: charged to her account", "Balance: nineteen years"], d=5.2, glitch=True, theme=DM)
    sc.L("Ren", "broken", "Why didn't you tell me?", shot="cu")
    sc.L("Lan", "firm", "Because you'd have stopped using it, and died. I'd rather owe Heaven than bury you. Simple sums.", shot="mcu")
    sc.L("Ren", "hard", "Then I'm done with it. No black. Not one spark, until you're paid.", shot="cu")
    sc.L("Lan", "quiet", "Then you'll lose, brat. Choose something better than losing.", shot="mcu", react=True)
    sc.end(0.4)

    sc = Talk("demon_ember", HALL(), {"ren": C(900, pose="sit", **REN)}, music=("mystery", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.beat(3.2, "insert", what="nameless_lamp")
    sc.L("Demon", "whisper", "I knew, Successor. She asked me not to tell you. She has a way of asking.", shot="wide")
    sc.L("Ren", "cold", "You could have fed it. Your lamp.", shot="cu")
    sc.L("Demon", "calm", "My lamp is an ember. I spent the rest writing your name in Heaven's margin. Whatever you burn black now is all her.", shot="wide")
    sc.L("Ren", "hard", "Then amber only. Until the debt's paid.", shot="cu")
    sc.L("Demon", "whisper", "Then get very good at amber. And remember, Successor. In the dark, a small honest light is all anyone can see by.", shot="wide")
    sc.end(0.4)

    # ═══ Forgetting her — and a man who doesn't ═══
    cast = {"jun": C(300, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, **REN), "feng": C(1240, look="feng", weapon="sword", face=-1),
            "patriarch": C(1560, look="crane", face=-1)}
    sc = Talk("forgetting_lan", YARD("day", ducks=True), cast, music=("family", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sys("THE DEBT", ["Day 3 of 10.", "Forgotten by: three in ten", "Remembered by: Ren. And?"], d=4.6, theme=DM)
    sc.L("Feng", "posh", "Keeper. Your sword instructor, the rude one. Red hair. Was she, um. Is she.", shot="mcu")
    sc.L("Jun", "proud", "I've written it on my hand again. Lan. Sword. Rude. Do not argue. That's all four rules.", shot="mcu")
    sc.L("Lan", "firm", "Rude? Write it bigger. I want it legible from the gate.", shot="mcu", react=True)
    sc.L("Patriarch", "cold", "Madam Hu. Nineteen years and two months, I hear. A terrible sum.", shot="mcu")
    sc.L("Lan", "cold", "I never said the two months.", shot="mcu")
    sc.L("Patriarch", "quiet", "Rumour, Madam. Everyone talks of it.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "Everyone was forgetting her. Nobody was talking about her at all. I noticed that a week too late.", shot="ren")
    sc.L("Patriarch", "cold", "Heaven sells the debts it can't collect, Keeper. At the Golden Ledger, on the ninth day. My wife's family runs the house. It's fair. Buy her note, and the debt is yours to forgive.", shot="mcu")
    sc.beat(4.2, "insert", what="crane_ring")
    sc.L("Narrator", "cold", "Gold dust in the creases of his sleeve. A new ring with an abacus bead. I noticed both, and filed them under rich.", shot="insert:crane_ring")
    sc.L("Lan", "quiet", "You remember me, Patriarch. All of me. Even Feng doesn't.", shot="mcu")
    sc.L("Patriarch", "cold", "I have a good memory for accounts, Madam. It's a family failing.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The smart villain makes an offer ═══
    cast = {"ren": C(700, **REN), "gao": C(1300, look="tidelord", face=-1)}
    sc = Talk("gao_offer", SHORE("night", tide=0.35), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Keeper. I hear your master is in arrears. Debts are my favourite kind of people. They always come back.", shot="mcu")
    sc.L("Ren", "cold", "Say what you came to say.", shot="cu")
    sc.L("GaoTide", "velvet", "An offer. On the ninth day, I'll buy her note at auction, and tear it up in front of you. All I ask is your entry. As collateral. You'd hardly notice.", shot="mcu", react=True)
    sc.L("Ren", "hard", "No.", shot="cu")
    sc.L("GaoTide", "whisper", "Then somebody else will buy her. Nangong, perhaps. They've always wanted a sword instructor on a lead.", shot="cu")
    sc.L("Narrator", "cold", "I took it for a threat about Nangong. It was a confession about the ninth day. Gao never bids on anything he hasn't already bought.", shot="ren")
    sc.end(0.4)

    # ═══ The respected enemy's colleague — off the record ═══
    cast = {"ren": C(760, **REN), "auditor": C(1180, look="auditor", face=-1)}
    sc = Talk("auditor_night", YARD("night"), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "On the fourth night, the Auditor came down the gold stair alone, which I suspect was against the rules.", shot="wide")
    sc.L("Auditor", "quiet", "Off the record, Keeper. Heaven calls her oil stolen because it went into a lamp it couldn't see. But your lamp is registered now. Provisionally.", shot="mcu")
    sc.L("Ren", "cold", "So?", shot="cu")
    sc.L("Auditor", "cold", "So a gift between registered lamps is not a debt. If the lamp that received the oil signs a receipt, on the original note, then the oil never vanished. It was given. Heaven reconciles.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Where's the note?", shot="cu")
    sc.L("Auditor", "quiet", "Sold. Heaven doesn't keep paper it can't collect on.", shot="mcu")
    sc.L("Ren", "cold", "Sold to whom?", shot="cu")
    sc.L("Auditor", "cold", "That I can't tell you. Not because I won't. Because Heaven didn't write it down. Somebody asked it not to.", shot="mcu", react=True)
    sc.sys("THE DEBT", ["Option found: a RECEIPT", "Signed by: the lamp that received", "On: the original note (location unknown)"], d=5.0, theme=DM)
    sc.end(0.4)

    # ═══ The arrogant young master — a writ ═══
    cast = {"ren": C(760, **REN), "lan": C(460, weapon="sword", ghost=0.9), "che": C(1260, look="nangong", weapon="sword", face=-1), "jun": C(220, s=0.9)}
    sc = Talk("che_arrives", YARD("day", ducks=True), cast, music=("villain_light", 0.44), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sfx("footsteps", 0.6)
    sc.L("Nangong", "smug", "Keeper! Nangong Che. You may remember me. You threw me off a stage last year. I've grown.", shot="mcu")
    sc.L("Nangong", "smug", "Moonwell's deed is written in Hu Lan's name. When she's scraped, her estate goes to auction. Nangong has bought the right to bid first. Paper beats brooms.", shot="mcu", react=True)
    sc.L("Lan", "cold", "Over my dead body, boy.", shot="mcu")
    sc.L("Nangong", "sheepish", "Who said that? Keeper, did you hear a woman?", shot="mcu")
    sc.L("Jun", "fast", "It's Lan. Sword. Rude. It's on my hand. Do you want to read it?", shot="mcu")
    sc.L("Nangong", "smug", "I can't see anybody. Moonwell's haunted as well as bankrupt. Kneel, Keeper, and I'll let you keep the ducks.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Last year you brought forty men.", shot="cu")
    sc.L("Nangong", "proud", "This year I brought a writ. And Nangong's Golden Rain. Draw, if you still remember how.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 2 (medium): Nangong Che ──
    fx = Fight("fight_che", YARD("day", ducks=True),
               {"ren": C(640, face=1, **REN), "che": C(1260, look="nangong", weapon="sword", face=-1), "lan": C(300, weapon="sword", face=1, ghost=0.8)},
               music=("battle", 0.6), amb="mountain_wind", lead=0.3)
    fx.attack("che", "ren", "thrust", "block", d=0.42, push=160, power=1.8, color=P_GOLD, name="Nangong Sword: Golden Rain")
    fx.trade("che", "ren", n=8, d=0.26)
    fx.phase("che", "ren", 11, seed=1411)
    fx.say("Nangong", "proud", "A year with three masters, Keeper! Golden Rain has nine falling cuts now! Nine!", hold=False)
    fx.phase("ren", "che", 11, seed=1412)
    fx.say("Ren", "cold", "And all nine land where the first one did.", hold=False)
    fx.phase("che", "ren", 10, seed=1413)
    fx.wave("che", "ren", "dodge", name="Nangong Sword: Gilded Storm", charge=0.6, travel=0.4, power=1.8, color=P_GOLD)
    fx.sys("OPPONENT", ["Nangong Che (orthodox)", "Writ: laminated", "Blind spot: one rude woman"], d=4.4, theme=DM)
    fx.say("SystemDemon", "calm", "Successor. He has forgotten your master exists. Which means she's standing in the one place he never looks.", hold=True)
    fx.attack("lan", "che", "swing", "hit", d=0.38, push=80, power=1.2, color=P_LAN, name="Red Kite: Sheath")
    fx.say("Nangong", "furious", "Who hit me? Something hit me!", hold=False)
    fx.phase("ren", "che", 10, seed=1414)
    fx.say("Ren", "hard", "Keep your eyes on me, Young Master. It's the polite thing.", hold=False)
    fx.phase("che", "ren", 10, seed=1415)
    fx.attack("che", "ren", "swing", "fall", d=0.5, push=150, power=2.2, color=P_GOLD)
    fx.guard(0.6)
    fx.cur = fx.say("Nangong", "smug", "Get up, Keeper. Or burn your famous black. Show everyone what Moonwell really is.", hold=False) + 0.3
    fx.say("Narrator", "cold", "One spark would have ended it. One spark would have cost her a month. I got up instead.", hold=True, circle=0)
    fx.rise("ren", d=0.8)
    fx.phase("ren", "che", 11, seed=1416)
    fx.attack("lan", "che", "thrust", "hit", d=0.38, push=70, power=1.2, color=P_LAN)
    fx.say("Lan", "smug", "Elbow in, boy. Your mother would weep.", hold=False)
    fx.phase("che", "ren", 9, seed=1417)
    fx.say("Nangong", "furious", "Ghosts! Your yard has ghosts! Nangong does not fight ghosts!", hold=False)
    fx.lock("che", "ren", d=1.6)
    fx.phase("ren", "che", 9, seed=1418)
    fx.attack("ren", "che", "sweep", "hit", d=0.45, push=120, power=1.8, color=P_AMBER, name="Broom Form: Dustpan")
    t = fx.cur
    fx.mv("lan", "dash", 0.3, x1=fx.pos["che"] - 140)
    fx.fx("dash", t, fx.pos["lan"], dir=1, c=P_LAN)
    fx.sfx("cloth_tear", 0.8, at=t + 0.3)
    fx.cur = t + 0.5
    fx.attack("ren", "che", "sweep", "fall", d=0.45, push=200, power=2.0, color=P_AMBER, name="Broom Form: Clearing the Step")
    fx.sfx("crowd_laugh", 0.5)
    fx.say("Narrator", "warm", "Somebody he couldn't see had cut his belt. The heir of Nangong left Moonwell holding his trousers up with his writ.", hold=True, circle=0)
    fx.say("Jun", "proud", "Paper beats brooms! Ha! Paper holds up trousers!", hold=True, circle=0)
    fx.end(0.2)

    cast = {"ren": C(760, **REN), "lan": C(460, weapon="sword", ghost=0.85), "collector": C(1420, look="collector", weapon="spear", face=-1)}
    sc = Talk("che_after", YARD("dusk", ducks=True), cast, music=("tension", 0.42), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.L("Collector", "cold", "You didn't burn black, Keeper. Even when he cut your sleeve. Even when he begged you to.", shot="mcu")
    sc.L("Ren", "cold", "It isn't mine to burn.", shot="cu")
    sc.L("Collector", "quiet", "Noted. In four hundred years, I've collected from a great many people who thought it was theirs.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Are you going to stand on my wall all week?", shot="mcu")
    sc.L("Collector", "cold", "Until the tenth, Madam. A good collector watches the account. I'm also, between ourselves, curious.", shot="mcu")
    sc.end(0.4)

    # ═══ Nangong, at home ═══
    cast = {"che": C(780, look="nangong", weapon="sword"), "ao": C(1220, look="nangong_lord", face=-1)}
    sc = Talk("ao_rebuke", {"kind": "conclave", "view": "hall", "tod": "night"}, cast, music=("villain_light", 0.42), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("NangongAo", "furious", "You lost your belt. To a yard. In front of our retainers. Do you know what the Conclave is calling you?", shot="mcu")
    sc.L("Nangong", "sheepish", "The Heir of Nangong?", shot="mcu")
    sc.L("NangongAo", "cold", "The Heir of Nothing Much. Go to the Golden Ledger on the ninth day. Bid on her note. Gao says the lot is spoken for, but a Nangong must be seen bidding.", shot="mcu", react=True)
    sc.L("Nangong", "proud", "Spoken for by whom, Father?", shot="mcu")
    sc.L("NangongAo", "heavy", "By the only buyer who never loses. Wear a better belt.", shot="cu")
    sc.end(0.4)

    # ═══ The Free Roads sell a catalogue ═══
    cast = {"ren": C(700, **REN), "heilang": C(1140, look="heilang", weapon="spear", face=-1), "qiao": C(1560, look="qiao", weapon="spear", face=-1)}
    sc = Talk("catalogue", ROAD("dusk"), cast, music=("journey", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("HeiLang", "smug", "Successor! The Golden Ledger's catalogue. Stolen fresh. Lot nine. Look.", shot="mcu")
    sc.beat(4.6, "insert", what="auction_catalogue")
    sc.L("Ren", "cold", "Payment in salt accepted.", shot="cu")
    sc.L("HeiLang", "smug", "Salt again. Remember the Abbot's forty sacks? The Golden Ledger bought Heaven's bad paper by the cartload this year, and paid in salt. Somebody's shopping with the sea.", shot="mcu", react=True)
    sc.L("QiaoBai", "quiet", "And the sea read me a new name last night, Ren. Hu Lan. Not at roll call. In a different voice. The voice it uses for stock.", shot="mcu")
    sc.L("Ren", "hard", "Stock? Like goods?", shot="cu")
    sc.L("QiaoBai", "heavy", "Like a fishmonger counting what's already in the barrel.", shot="cu")
    sc.L("YeHua", "cold", "Successor. One more thing, before you hear it from Emei. They've written. They want their dead heir back, for a trial. I'll go after your master's debt is settled. Not before.", shot="wide")
    sc.end(0.4)

    # ═══ The market — a woman nobody serves ═══
    cast = {"lan": C(620, weapon="sword", ghost=0.85), "ren": C(900, face=-1, **REN), "heilang": C(1300, look="heilang", weapon="spear", face=-1)}
    sc = Talk("market", ROAD("day"), cast, music=("family", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "On the fifth day she made me take her to the Free Roads market. She said she wanted a hairpin. She wanted to see who'd still sell her one.", shot="wide")
    sc.L("Lan", "firm", "That one. The red one. How much?", shot="mcu")
    sc.L("HeiLang", "smug", "Successor! Who are you talking to? Is it the System again? Tell it I said hello.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "Two coppers, it says. I'll leave four. He always undercharges women with swords. He's frightened of them.", shot="mcu")
    sc.sfx("coins", 0.6)
    sc.L("HeiLang", "sheepish", "Four coppers on my counter. Out of nowhere. I'll take it, I'm not proud. Thank you, nobody.", shot="mcu")
    sc.L("Ren", "hard", "She's not nobody. Her name is Hu Lan. She beat you at dice three years running.", shot="cu")
    sc.L("HeiLang", "quiet", "Did she? Funny. I've always hated losing at dice. I just can't remember who to hate.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Sword Saint offers ═══
    cast = {"ren": C(760, **REN), "mei": C(1180, look="meiruyi", weapon="sword", face=-1), "lan": C(440, weapon="sword", ghost=0.8)}
    sc = Talk("mei_offer", YARD("dusk", ducks=True), cast, music=("tension", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("MeiRuyi", "cold", "Keeper. Mount Hua keeps its own ledger. In it, a woman beat me once, twenty years ago. Red Kite sword. I can't remember her face any more. I remember the bruise.", shot="mcu")
    sc.L("MeiRuyi", "cold", "I've come to lend her five years. I don't like owing a woman I can't remember.", shot="mcu", react=True)
    sc.L("Ren", "cold", "No. Thank you. I don't spend other people's oil.", shot="cu")
    sc.L("Lan", "firm", "Tell her she dropped her guard on the ninth exchange. She'll know.", shot="mcu")
    sc.L("Ren", "quiet", "She says you dropped your guard on the ninth exchange.", shot="cu")
    sc.L("MeiRuyi", "quiet", "I did. I've never told anyone that. Not even my own ledger.", shot="mcu", react=True)
    sc.L("MeiRuyi", "cold", "Then she's still here. Good. Tell her the rematch stands, whenever she's visible.", shot="mcu")
    sc.end(0.4)

    # ═══ Blind training ═══
    fx = Fight("training", YARD("night"),
               {"ren": C(700, face=1, **REN), "lan": C(1200, weapon="sword", face=-1, ghost=0.75)},
               music=("tension", 0.5), amb="night_calm", lead=0.3)
    fx.say("Lan", "firm", "Close your eyes, brat. When nobody can see me any more, you'll still have to hear me.", hold=True)
    fx.attack("lan", "ren", "thrust", "hit", d=0.4, push=80, power=1.2, color=P_LAN)
    fx.say("Lan", "smug", "That's one. You heard nothing. Again.", hold=False)
    fx.phase("lan", "ren", 6, seed=1421, waves=False, aerial=False)
    fx.say("Lan", "firm", "My left foot lands before my blade. Every time, for thirty years. Listen for the foot.", hold=False)
    fx.phase("ren", "lan", 6, seed=1422, waves=False, aerial=False)
    fx.attack("lan", "ren", "swing", "block", d=0.4, push=90, power=1.4, color=P_LAN)
    fx.say("Ren", "quiet", "Left foot.", hold=True)
    fx.attack("lan", "ren", "thrust", "parry", d=0.4, push=90, power=1.4, color=P_LAN)
    fx.say("Lan", "warm", "There. Now you can find me in the dark. Don't make me prove it.", hold=True, circle=0)
    fx.end(0.3)

    # ═══ WORDLESS — the stairs ═══
    cast = {"lan": C(820, weapon="sword", pose="sit", ghost=0.7), "demon": C(1340, look="tianmo", face=-1, ghost=0.8)}
    sc = Talk("wordless", STAIRS, cast, music=("lament", 0.55), amb="night_calm", lead=0.0)
    sc.beat(3.6, "wide")
    sc.beat(3.0, "mcu", who="lan")
    sc.act("demon", "walk", x=1080)
    sc.beat(3.0, "two", who="lan", other="demon")
    sc.act("demon", "palm_glow")
    sc.beat(3.2, "mcu", who="demon")
    sc.act("lan", "turn")
    sc.beat(2.8, "cu", who="lan")
    sc.act("demon", "sit")
    sc.beat(3.4, "two", who="lan", other="demon")
    sc.act("demon", "smile")
    sc.beat(2.6, "cu", who="demon")
    sc.act("demon", "dissolve")
    sc.beat(3.8, "wide")
    sc.end(0.4)

    # ═══ The sea wall — a box at night ═══
    cast = {"ren": C(560, **REN), "patriarch": C(1100, look="crane", face=-1), "drowned": C(1460, look="drowned", face=-1)}
    sc = Talk("sea_wall", SHORE("night", tide=0.45), cast, music=("villain", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "I couldn't sleep, so I walked the sea wall. Behind the Golden Ledger, a door I'd never noticed was open. The Patriarch was standing in it.", shot="wide")
    sc.L("Cultist", "cold", "The house thanks Iron Crane. The other half of the payment, as agreed.", shot="mcu")
    sc.sfx("coins", 0.5)
    sc.L("Patriarch", "cold", "Keep your voice down. And tell him the debtor's name is not to be read aloud again. Not in my hearing.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Patriarch?", shot="cu")
    sc.L("Patriarch", "cold", "Keeper. The accounts. Iron Crane banks here. Even at night, money needs minding. Go home. Mind your master.", shot="mcu")
    sc.L("Narrator", "heavy", "The debtor, he'd called her. Not Madam Hu. Not Lan. And the clerk at the door was dripping on a dry night.", shot="ren")
    sc.end(0.4)

    # ═══ Day six ═══
    cast = {"jun": C(320, s=0.9), "lan": C(620, weapon="sword", ghost=0.7), "ren": C(920, face=-1, **REN), "feng": C(1280, look="feng", weapon="sword", face=-1)}
    sc = Talk("forgetting2", YARD("morning", ducks=True), cast, music=("lament", 0.42), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.sys("THE DEBT", ["Day 6 of 10.", "Forgotten by: six in ten", "Her reflection: gone from the well"], d=5.0, theme=DM)
    sc.L("Narrator", "cold", "By the sixth day, the well had stopped showing her face. She checked her hair in it anyway. Out of spite.", shot="wide")
    sc.L("Jun", "quiet", "Ren. My hand says Lan, sword, rude, do not argue. I've read it nine times. I believe it. I just can't see who it's about.", shot="mcu")
    sc.L("Feng", "posh", "And my father's at the Golden Ledger every night this month. He says it's the accounts. He's never once done his own accounts.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Three days to the auction, brat. Bring money. Or a very big broom.", shot="mcu")
    sc.L("Ren", "quiet", "I'll bring both.", shot="cu")
    sc.end(0.4)

    # ═══ MIDPOINT — the private book ═══
    cast = {"ren": C(760, **REN), "lan": C(440, weapon="sword", ghost=0.7), "yinyu": C(1240, look="yinyu", face=-1)}
    sc = Talk("sale_book", YARD("night"), cast, music=("mystery", 0.46), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.sfx("wind", 0.5)
    sc.L("Narrator", "cold", "On the seventh night, Yin Yu came over the wall again. Solid, this time. Her mother had known her at breakfast every day since the audit.", shot="wide")
    sc.L("YinYu", "quiet", "I owe you a name, Keeper. So I went and stole you a book. The Golden Ledger keeps two. One for the floor. One for the truth.", shot="mcu")
    sc.beat(5.4, "insert", what="sale_record")
    sc.L("YinYu", "heavy", "Lot nine was sold three days before the collection even began. Privately. To a buyer below the waterline.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Then the auction—", shot="cu")
    sc.L("YinYu", "cold", "Is theatre. Whatever's bid on lot nine is paid into the note. And whoever holds the note keeps every drop. Bid nineteen years, and you've poured nineteen years into the sea.", shot="mcu")
    sc.sfx("glitch", 0.7)
    sc.sys("RECORD", ["Holder of the note: THE TIDE", "Payment: flows to the holder", "Default: debtor to the holder"], d=5.6, glitch=True, theme=DM)
    sc.L("SystemDemon", "calm", "Confirmed, Successor. If you pay, the sea drinks it. If you don't, she's scraped, and the scraped go to the sea. Both roads run downhill to the same water.", shot="wide")
    sc.L("Lan", "quiet", "So that's why he offered to buy it, brat. He'd already bought it. He just wanted your entry for the trouble.", shot="mcu")
    sc.L("YinYu", "quiet", "And the seller's seal was torn off. Whoever sold her to the sea was in a hurry to be forgotten. Gao never pays in salt for something that doesn't come with a seller.", shot="mcu", react=True)
    sc.L("Narrator", "heavy", "I'd spent a week getting ready to outbid the sea. You can't outbid the man who's selling the auction.", shot="ren")
    sc.end(0.4)

    # ═══ The plan ═══
    cast = {"ren": C(760, **REN), "lan": C(440, weapon="sword", ghost=0.7), "feng": C(1080, look="feng", weapon="sword", face=-1),
            "heilang": C(1380, look="heilang", weapon="spear", face=-1), "yinyu": C(1660, look="yinyu", face=-1)}
    sc = Talk("plan", HALL(), cast, music=("resolve", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Ren", "cold", "The note never leaves the vault, except once. On the ninth night, they show the lot on the stand. That's when I take it, and sign.", shot="cu")
    sc.L("HeiLang", "smug", "Steal from the Golden Ledger in the middle of their own auction. I love it. I'll bid with a cart of turnips. Somebody has to cause a scene.", shot="mcu")
    sc.L("YinYu", "quiet", "I'll be in the rafters. I'm good at rafters.", shot="mcu")
    sc.L("Feng", "posh", "And I'll ask my father to get us seats. Iron Crane always has seats. He'll be glad to help. He's been so worried about Madam Hu.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "He has, hasn't he. Worried enough to remember me.", shot="mcu")
    sc.end(0.4)

    # ═══ Wudang sends help ═══
    cast = {"ren": C(760, **REN), "song": C(1200, look="songlian", weapon="sword", face=-1), "jun": C(1500, s=0.9, face=-1)}
    sc = Talk("song_help", YARD("day", ducks=True), cast, music=("family", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sfx("quack", 0.6)
    sc.L("SongLian", "proud", "Song Lian, of Wudang. I've come to guard your gate for three days. Wudang has voted that it owes your ducks an apology.", shot="mcu")
    sc.L("Jun", "fast", "Dumpling accepts. Second Dumpling is still thinking about it.", shot="mcu")
    sc.L("SongLian", "quiet", "Also. My master said I wasn't to come back until I could say whose debt I was guarding. Who is it?", shot="mcu", react=True)
    sc.L("Ren", "cold", "My master. Hu Lan.", shot="cu")
    sc.L("SongLian", "proud", "Hu Lan. Hu Lan. I'll write it on my sword. Wudang does not forget names. Usually.", shot="mcu")
    sc.end(0.4)

    # ═══ In case ═══
    cast = {"lan": C(700, weapon="sword", pose="sit", ghost=0.6), "ren": C(1040, face=-1, pose="sit", **REN)}
    sc = Talk("lan_will", STAIRS, cast, music=("lament", 0.44), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Lan", "quiet", "Moonwell's deed. Take it. If I'm gone, it goes to whoever's holding it. Hold it.", shot="mcu")
    sc.L("Ren", "hard", "You won't be gone.", shot="cu")
    sc.L("Lan", "firm", "Then you'll give it back, and I'll shout at you for creasing it. Either way, take it.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "And brat. If I go, don't come looking for me in the sea. I mean it. Whatever he offers you for me, it'll cost more than I'm worth.", shot="mcu")
    sc.L("Ren", "quiet", "I've never once done what you told me.", shot="cu")
    sc.L("Lan", "warm", "I know. It's the only reason I'm still in the Ledger at all.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Collector's fair warning ═══
    cast = {"ren": C(760, **REN), "collector": C(1200, look="collector", weapon="spear", face=-1)}
    sc = Talk("collector_warning", YARD("night"), cast, music=("tension", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Collector", "cold", "Keeper. I know where the note is. I'm not allowed to say. I'm allowed to say this.", shot="mcu")
    sc.L("Collector", "cold", "I collect on the tenth night at midnight, wherever the paper is, whoever holds it. If the paper is signed before then, I collect nothing.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And you'd rather collect nothing.", shot="cu")
    sc.L("Collector", "quiet", "In four hundred years, I've never once collected nothing. I'd like to see what it looks like. Before I retire.", shot="mcu")
    sc.L("Ren", "cold", "And if I'm not done by midnight?", shot="cu")
    sc.L("Collector", "cold", "Then I'll do my job, Keeper. With both hands. You'll find I'm good at it.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ A cup on the wall ═══
    cast = {"lan": C(720, weapon="sword", pose="sit", ghost=0.55), "collector": C(1120, look="collector", weapon="spear", face=-1, pose="sit")}
    sc = Talk("collector_cup", YARD("night"), cast, music=("mystery", 0.4), amb="night_calm", lead=1.0, narr=("wide",))
    sc.L("Narrator", "warm", "On the eighth night, I found my master on the wall, sharing a jar of wine with the man who'd come to collect her.", shot="wide")
    sc.L("Lan", "firm", "You can see me, Collector. Clear as day. How?", shot="mcu")
    sc.L("Collector", "quiet", "I see debtors, Madam. Only debtors. It's a lonely way to see the world. Everyone I've ever looked at clearly owed something.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "And when it's paid?", shot="mcu")
    sc.L("Collector", "cold", "Then they go faint, and I forget them. Four hundred years, and I can't recall a single face that ever got away.", shot="mcu")
    sc.L("Lan", "warm", "Then I'll be the first one you can't see. Drink up. I'm not paying for this either.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The auction ═══
    cast = {"qian": C(1500, look="auctioneer", face=-1), "che": C(1150, look="nangong", weapon="sword", face=-1),
            "drowned": C(860, look="drowned", face=1), "ren": C(520, **REN), "heilang": C(240, look="heilang", weapon="spear")}
    sc = Talk("auction", BANK(lot=1.0, bids=4), cast, music=("villain_light", 0.44), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.sfx("crowd", 0.5)
    sc.L("Auctioneer", "fast", "Lot nine! One debt, nineteen years, slightly forgotten! Reserve, nine years of oil! Do I hear nine?", shot="mcu")
    sc.L("Nangong", "smug", "Ten. Of my servants' years. They won't miss them. They don't know about them.", shot="mcu")
    sc.L("HeiLang", "smug", "Three years and a cart of turnips! Excellent turnips! Famous turnips!", shot="mcu")
    sc.L("Auctioneer", "fast", "Turnips are not oil, sir! Ten to the young master in the new belt!", shot="mcu", react=True)
    sc.sfx("crowd_laugh", 0.45)
    sc.L("Cultist", "cold", "Nineteen.", shot="mcu")
    sc.L("Narrator", "cold", "The drowned man in the third row never raised his lantern. He just said the number, and the lantern raised itself.", shot="wide")
    sc.L("Auctioneer", "fast", "Nineteen from the gentleman who is dripping on my carpet! Do I hear twenty?", shot="mcu")
    sc.L("Ren", "cold", "Show me the lot first. I don't bid on paper I can't see.", shot="cu")
    sc.L("Auctioneer", "fast", "Of course, sir. The Golden Ledger hides nothing. Seller of record, Iron Crane, as guarantor. Lot nine, on the stand!", shot="mcu", react=True)
    sc.end(0.2)

    # ═══ TWIST — the guarantor ═══
    cast = {"ren": C(560, **REN), "feng": C(880, look="feng", weapon="sword"), "patriarch": C(1260, look="crane", face=-1), "lan": C(300, weapon="sword", ghost=0.6)}
    sc = Talk("guarantor", BANK(lot=1.0, bids=6), cast, music=("lament", 0.46), amb="interior_dusk", lead=0.8, narr=("wide", "ren"))
    sc.sfx("crowd_hush", 0.6)
    sc.L("Feng", "posh", "Iron Crane? Father. Father, she's made a mistake. Tell her.", shot="mcu")
    sc.L("Patriarch", "heavy", "She hasn't, Feng.", shot="mcu")
    sc.beat(5.0, "insert", what="feng_pledge")
    sc.L("Patriarch", "heavy", "When you were one year old, Iron Crane pledged you to the Golden Ledger, for the war debts. Everyone did it. It was a formality. Last spring, the Golden Ledger sold our paper to the sea.", shot="mcu", react=True)
    sc.L("Patriarch", "broken", "Gao came to me with your pledge in his hand. One note for one son, he said. I signed for hers, as guarantor. I sold Madam Hu to buy you back.", shot="cu")
    sc.L("Feng", "broken", "You sold her to buy me?", shot="mcu")
    sc.L("Patriarch", "heavy", "I'd sell anyone to buy you. That's what fathers are, Feng. It isn't a virtue.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "Nineteen years and two months. Gold dust from the counting rooms. A new ring from the house. And the one thing I should have seen first. A guarantor never forgets the debtor.", shot="ren")
    sc.L("Lan", "quiet", "That's why you remembered me, Patriarch. Every single day.", shot="mcu")
    sc.L("Patriarch", "broken", "Every single day, Madam. It was the least of what I deserved.", shot="mcu", react=True)
    sc.end(0.2)

    # ── FIGHT 3 (skirmish): the lot ──
    fx = Fight("fight_lot", BANK(lot=1.0, bids=6),
               {"ren": C(700, face=1, **REN), "drowned": C(1240, look="drowned", face=-1),
                "feng": C(420, look="feng", weapon="sword", face=1), "drowned2": C(1560, look="drowned", face=-1)},
               music=("battle_dark", 0.6), amb="interior_dusk", lead=0.2)
    fx.say("Ren", "hard", "Hei Lang! Now!", hold=False)
    fx.sfx("crash", 0.7)
    fx.attack("ren", "drowned", "swing", "block", d=0.4, push=150, power=1.6, color=P_AMBER, name="Broom Form: Lot Nine")
    fx.trade("drowned", "ren", n=6, d=0.26)
    fx.phase("ren", "drowned", 8, seed=1431, aerial=False)
    fx.say("Auctioneer", "shout", "Security! Turnips on the floor! Somebody's robbing the stand!", hold=True)
    fx.attack("feng", "drowned2", "thrust", "hit", d=0.4, push=120, power=1.8, color="#e8f2ff", close=True, name="Iron Crane: Wind Steel")
    fx.say("Feng", "furious", "I'm not a formality!", hold=False)
    fx.phase("drowned2", "feng", 6, seed=1432, aerial=False)
    fx.phase("drowned", "ren", 7, seed=1433, aerial=False)
    fx.attack("ren", "drowned", "sweep", "hit", d=0.45, push=120, power=1.8, color=P_AMBER)
    fx.say("Narrator", "cold", "I had the note in my hand for one breath. Then the drowned man took my wrist, and the floor of the Golden Ledger opened like water.", hold=True, circle=0)
    t = fx.cur
    fx.mv("drowned", "dissolve", 1.2)
    fx.fx("splash", t + 0.4, fx.pos["drowned"], y=-100, c="#9fdcff")
    fx.sfx("water_splash_big", 0.8, at=t + 0.4)
    fx.cur = t + 1.4
    fx.say("Patriarch", "shout", "The vault! It's under the sea wall. It floods at high tide. Tonight, the tide is high at midnight.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ Into the vault ═══
    cast = {"ren": C(700, **REN), "lan": C(420, weapon="sword", ghost=0.55), "patriarch": C(1000, look="crane", face=-1), "collector": C(1440, look="collector", weapon="spear", face=-1)}
    sc = Talk("vault_door", BANK(lot=0.2, bids=0, flood=0.2), cast, music=("tension", 0.46), amb="hall_flood", lead=0.6, narr=("wide", "ren"))
    sc.sys("THE DEBT", ["Day 10 of 10.", "Forgotten by: nearly everyone", "Midnight: one hour"], d=5.0, glitch=True, theme=DM)
    sc.L("Patriarch", "heavy", "I built half that vault, Keeper. Iron Crane's money, my design. The door's below the counting room. It opens when the sea wants it to.", shot="mcu")
    sc.L("Collector", "cold", "It's the tenth night, Keeper. Midnight is in an hour. Wherever the paper is, I'll be there.", shot="mcu")
    sc.L("Lan", "firm", "Then we've got an hour.", shot="mcu")
    sc.L("Collector", "quiet", "We, Madam? If you're beside the paper at midnight, I'll have to collect you there. In the dark. In the water.", shot="mcu", react=True)
    sc.L("Lan", "firm", "It's my debt. I'm not having it settled in another room while I wait outside. Bring a lamp.", shot="mcu")
    sc.L("Collector", "cold", "I never need one, Madam. I find debtors by the sound of them owing.", shot="mcu")
    sc.end(0.2)

    # ── FINALE I: the dark ──
    fx = Fight("fight_dark", VAULT(flood=0.4, dark=0.8, light=0.9),
               {"ren": C(820, face=1, **REN), "drowned": C(1300, look="drowned", face=-1), "drowned2": C(1600, look="drowned", face=-1),
                "lan": C(520, weapon="sword", face=1, ghost=0.55)},
               music=("battle_final", 0.6), amb="hall_flood", lead=0.2)
    fx.sfx("water_drip", 0.7)
    fx.say("Narrator", "cold", "The vault had no lamps. Paper and lamps don't get on. My amber reached about as far as my own hands.", hold=True)
    fx.say("Cultist", "cold", "Roll call. Hu Lan. Hu Lan. Answer, debtor.", hold=False)
    fx.attack("drowned", "ren", "palm", "block", d=0.4, push=150, color=P_SEA)
    fx.trade("ren", "drowned", n=6, d=0.25)
    fx.phase("drowned", "ren", 8, seed=1441, aerial=False)
    fx.say("Lan", "firm", "Shut your eyes, brat. They're no use to you here. Listen.", hold=False)
    fx.phase("ren", "drowned", 8, seed=1442, aerial=False)
    fx.say("Ren", "quiet", "Water. Water. A foot. Left.", hold=False)
    fx.attack("ren", "drowned2", "sweep", "hit", d=0.42, push=120, power=1.8, color=P_AMBER, name="Broom Form: Listening")
    fx.phase("drowned2", "ren", 8, seed=1443, aerial=False)
    fx.attack("lan", "drowned2", "swing", "hit", d=0.4, push=120, power=1.6, color=P_LAN, close=True, name="Red Kite: Low Wing")
    fx.say("Lan", "smug", "Good. You only hit me twice in that, and I'm mostly invisible.", hold=False)
    fx.phase("ren", "drowned", 8, seed=1444, aerial=False)
    fx.sys("THE DEBT", ["Tide: rising", "Her outline: thinning", "Midnight: 40 minutes"], d=4.4, theme=DM)
    fx.say("SystemDemon", "calm", "Successor. Forty minutes. And I can't see her any more either. Tell me she's still there.", hold=True)
    fx.say("Ren", "hard", "She's there. Left foot first. Every time.", hold=False)
    fx.phase("drowned", "ren", 7, seed=1445, aerial=False)
    fx.say("Cultist", "cold", "Stock, barrel nine. Hu Lan. Stock does not fight back.", hold=False)
    fx.phase("drowned2", "lan", 6, seed=1446, aerial=False)
    fx.say("Lan", "furious", "Barrel? I'll show you a barrel!", hold=False)
    fx.phase("ren", "drowned2", 7, seed=1447, aerial=False)
    fx.say("Narrator", "cold", "I couldn't see either of them. I could hear her breathing, and I could hear that it was getting quieter.", hold=False)
    fx.phase("drowned", "ren", 6, seed=1448, aerial=False)
    fx.lock("ren", "drowned", d=1.6)
    t = fx.cur
    fx.mv("ren", "cast", 1.6, name="Keeper's Lamp: By Ear")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(2.6), p=2.2)
    fx.sfx("riser", 0.6, at=t)
    fx.cur = t + 1.6
    fx.attack("ren", "drowned", "sweep", "fall", d=0.5, push=160, power=2.4, color=P_AMBER)
    fx.attack("lan", "drowned2", "thrust", "fall", d=0.45, push=160, power=2.2, color=P_LAN, close=True)
    fx.mv("drowned", "dissolve", 1.2)
    fx.mv("drowned2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.say("Narrator", "cold", "The water went still. At the end of the vault, a man in a white robe was reading my master's note by the light of the sea.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE II: Gao waits ──
    fx = Fight("fight_gao", VAULT(flood=0.65, dark=0.7, light=1.0),
               {"ren": C(700, face=1, **REN), "gao": C(1260, look="tidelord", face=-1), "lan": C(380, weapon="sword", face=1, ghost=0.45)},
               music=("battle_dark", 0.64), amb="hall_flood", lead=0.2)
    fx.say("GaoTide", "velvet", "Keeper. You're early. The tide isn't. I'll wait for it with you.", hold=False)
    fx.attack("gao", "ren", "palm", "block", d=0.45, push=180, power=2.2, color=P_SEA, name="Tide: Undertow")
    fx.trade("gao", "ren", n=8, d=0.26)
    fx.phase("gao", "ren", 10, seed=1451, aerial=False)
    fx.say("Narrator", "cold", "He didn't fight in the dark. He was the dark. The water leaned on me from everywhere at once.", hold=False)
    fx.phase("ren", "gao", 8, seed=1456, aerial=False)
    fx.say("GaoTide", "velvet", "Burn black, Keeper. One flame, and you'd beat me. It'd only cost her a month. She'd say yes. She always says yes.", hold=False)
    fx.phase("ren", "gao", 10, seed=1452, aerial=False)
    fx.say("Ren", "hard", "That's why I'm not asking.", hold=False)
    fx.phase("gao", "ren", 8, seed=1453, aerial=False)
    fx.attack("lan", "gao", "thrust", "block", d=0.4, push=120, power=1.8, color=P_LAN, close=True, name="Red Kite: Crimson Dive")
    fx.say("GaoTide", "whisper", "Madam. I can see you. The sea never forgets a debtor either.", hold=False)
    fx.attack("gao", "lan", "palm", "fall", d=0.45, push=160, power=2.2, color=P_SEA)
    fx.phase("ren", "gao", 10, seed=1454, aerial=False)
    fx.say("Lan", "shout", "Brat! Don't you dare! Amber! You promised!", hold=False)
    fx.phase("gao", "ren", 9, seed=1455, aerial=False)
    fx.wave("gao", "ren", "block", name="Tide: High Water", charge=0.6, travel=0.4, power=2.4, color=P_SEA)
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=150, power=2.6, color=P_SEA)
    fx.guard(0.6)
    fx.say("GaoTide", "whisper", "There. In the dark, in my water, holding nothing. Do you even know where the note is, Keeper? I've put it down somewhere. Find it.", hold=True)
    fx.say("Narrator", "heavy", "I couldn't see the note. I couldn't see my own hand. And then the vault was full of red light, and I hadn't lit it.", hold=True, circle=0)
    t = fx.cur
    fx.fx("aura", t, 1420, who="gao", c=P_BLACK, d=F(3.0), p=2.6)
    fx.sfx("low_drone", 0.8, at=t)
    fx.cur = t + 1.0
    fx.say("Demon", "whisper", "Don't argue, Successor. It's my oil, not hers. The last of it. The note is on the third drawer. Go.", hold=True)
    fx.rise("ren", d=0.8)
    fx.attack("ren", "gao", "sweep", "stagger", d=0.45, push=120, power=2.2, color=P_AMBER, name="Broom Form: Third Drawer")
    fx.attack("ren", "gao", "swing", "fall", d=0.5, push=200, power=2.6, color=P_AMBER)
    fx.sfx("water_splash_big", 0.9)
    fx.cur += 0.6
    fx.say("GaoTide", "velvet", "Clever old man. Spending his last ember on paperwork. I'll have him for that, Keeper. Eventually.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE III: midnight — the Collector ──
    fx = Fight("fight_collector", VAULT(flood=0.8, dark=0.55, light=1.1, ember=0.6),
               {"ren": C(700, face=1, **REN), "collector": C(1260, look="collector", weapon="spear", face=-1), "lan": C(380, weapon="sword", face=1, ghost=0.35)},
               music=("battle_final", 0.64), amb="hall_flood", lead=0.2)
    fx.sfx("bell_far", 0.9)
    fx.say("Collector", "cold", "Midnight, Keeper. I'm sorry. Step away from the debtor.", hold=True)
    fx.say("Ren", "hard", "Give me one line. I've got the note. I just need to write.", hold=False)
    fx.attack("collector", "ren", "thrust", "block", d=0.45, push=170, power=2.0, color=P_IRON, name="Bailiff's Chain: Final Notice")
    fx.trade("collector", "ren", n=8, d=0.25)
    fx.phase("collector", "ren", 10, seed=1461, aerial=False)
    fx.say("Collector", "cold", "I can't give you a line. I can only fail to stop you. Write faster.", hold=False)
    fx.phase("ren", "collector", 10, seed=1462, aerial=False)
    fx.say("Narrator", "cold", "He fought like a man paying off his own debt. Every blow was fair. None of them were slow.", hold=False)
    fx.phase("collector", "ren", 9, seed=1463, aerial=False)
    fx.wave("collector", "ren", "block", name="Bailiff's Chain: Seizure", charge=0.6, travel=0.4, power=2.2, color=P_IRON)
    fx.say("Collector", "cold", "Four hundred years, Keeper. Do you know how many people asked me for one more line?", hold=False)
    fx.phase("ren", "collector", 9, seed=1465, aerial=False)
    fx.say("Ren", "hard", "How many got one?", hold=False)
    fx.phase("collector", "ren", 9, seed=1466, aerial=False)
    fx.say("Collector", "cold", "None. They asked. You're writing. Keep writing.", hold=True)
    fx.attack("collector", "ren", "swing", "fall", d=0.5, push=150, power=2.4, color=P_IRON)
    fx.guard(0.6)
    fx.say("Lan", "quiet", "Brat. Left foot. His. He's got one too. Everybody does.", hold=True, circle=0)
    fx.rise("ren", d=0.8)
    fx.phase("ren", "collector", 10, seed=1467, aerial=False)
    fx.say("Narrator", "cold", "His left foot landed half a breath before his chain. Four hundred years, and nobody had ever listened for it.", hold=False)
    fx.phase("collector", "ren", 8, seed=1468, aerial=False)
    fx.say("SystemDemon", "calm", "Successor. A receipt must be written in the receiving lamp's own oil. Yours. Amber. The ink is you.", hold=True)
    fx.phase("ren", "collector", 9, seed=1464, aerial=False)
    fx.lock("collector", "ren", d=1.6)
    t = fx.cur
    fx.mv("ren", "cast", 2.0, name="Keeper's Lamp: Received")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(3.4), p=2.6)
    fx.camhint("wide", 2.0, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.cur = t + 2.0
    fx.attack("collector", "ren", "thrust", "block", d=0.45, push=120, power=2.0, color=P_IRON)
    fx.say("Ren", "hard", "Received!", hold=True)
    fx.sfx("lamp_chime", 0.9)
    fx.say("Collector", "quiet", "With thanks?", hold=True)
    fx.say("Ren", "broken", "With thanks.", hold=True, circle=0)
    fx.attack("ren", "collector", "sweep", "stagger", d=0.45, push=80, power=1.6, color=P_AMBER)
    fx.guard(0.6)
    fx.say("Collector", "quiet", "Then there's nothing to collect.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The receipt ═══
    cast = {"ren": C(700, **REN), "lan": C(420, weapon="sword"), "collector": C(1100, look="collector", weapon="spear", face=-1), "gao": C(1560, look="tidelord", face=-1)}
    sc = Talk("receipt", VAULT(flood=0.5, dark=0.3, light=1.3), cast, music=("resolve", 0.46), amb="hall_flood", lead=0.4, narr=("wide", "ren"))
    sc.beat(6.8, "insert", what="receipt")
    sc.L("Narrator", "warm", "Received, with thanks. Bai Ren. I wrote it in my own light, across the green seal. The seal let go of the paper like a hand that's been told no.", shot="insert:receipt")
    sc.sys("THE DEBT", ["Note: RECEIVED", "Gift between registered lamps: not a debt", "HU LAN: remembered"], d=5.4, theme=DM)
    sc.L("Collector", "cold", "A gift between registered lamps. Reconciled. The account of Hu Lan is closed.", shot="mcu")
    sc.L("GaoTide", "velvet", "A receipt. You're learning paperwork, Keeper. But you've just written in Heaven's books that you received nineteen years of a woman's life. Heaven will want to know what you did with them.", shot="mcu", react=True)
    sc.L("GaoTide", "cold", "And Iron Crane's paper is still mine, Patriarch. One note for one son. Your note is void. So the son is still mine.", shot="cu")
    sc.L("Patriarch", "heavy", "Then take me instead.", shot="wide")
    sc.L("GaoTide", "velvet", "I'll think about it. I'm very good at thinking.", shot="mcu")
    sc.act("gao", "dissolve")
    sc.beat(2.2, "wide")
    sc.end(0.3)

    cast = {"ren": C(760, **REN), "lan": C(460, weapon="sword"), "collector": C(1180, look="collector", weapon="spear", face=-1)}
    sc = Talk("collector_after", VAULT(flood=0.3, dark=0.2, light=1.4), cast, music=("lament", 0.42), amb="hall_flood", lead=0.6, narr=("wide", "ren"))
    sc.L("Collector", "quiet", "Nothing to collect. Four hundred years, and it looks exactly the way I hoped. Like an empty hand.", shot="mcu")
    sc.L("Collector", "cold", "Madam. Your name, please. For my own records. Not Heaven's.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Hu Lan. Spell it right.", shot="mcu")
    sc.L("Collector", "quiet", "I'll remember. Keeper. You fought me without the black flame, with a pen in one hand. Next time I come to Moonwell, I'll knock.", shot="mcu")
    sc.end(0.4)

    # ═══ The Auditor reads the receipt ═══
    cast = {"ren": C(760, **REN), "auditor": C(1180, look="auditor", face=-1)}
    sc = Talk("auditor_receipt", YARD("night"), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Auditor", "cold", "Keeper. Your receipt arrived in Heaven an hour ago. It's very neat. It's also the first thing in your entry anyone up there has actually read.", shot="mcu")
    sc.L("Auditor", "cold", "Bai Ren. Received, nineteen years of Hu Lan. Heaven has a question. What did you do with them?", shot="mcu", react=True)
    sc.L("Ren", "cold", "I lived. I swept. I kept lamps.", shot="cu")
    sc.L("Auditor", "quiet", "Then you'll have to show your working. Heaven audits gifts too, Keeper. Just more slowly. I'd keep the broom handy.", shot="mcu")
    sc.end(0.4)

    # ═══ Home ═══
    cast = {"jun": C(320, s=0.9), "lan": C(620, weapon="sword"), "ren": C(920, face=-1, **REN), "feng": C(1240, look="feng", weapon="sword", face=-1),
            "patriarch": C(1560, look="crane", face=-1, weapon="broom")}
    sc = Talk("home", YARD("morning", ducks=True), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Jun", "proud", "Lan! Sword! Rude! Do not argue! I remember everything! Can I wash my hand now?", shot="mcu")
    sc.L("Lan", "firm", "No. Keep it. In case.", shot="mcu", react=True)
    sc.L("Narrator", "warm", "Feng didn't speak to his father for three days. The Patriarch swept Moonwell's steps every morning of them. Badly. Nobody stopped him.", shot="wide")
    sc.L("Feng", "posh", "He's missed a bit, Keeper. He always misses that bit. I'm not going to tell him.", shot="mcu")
    sc.L("Narrator", "warm", "Nangong Che sent a letter of complaint to the Conclave, and a very large order to a belt maker.", shot="ren")
    sc.L("Narrator", "warm", "Song Lian went home with Hu Lan written on his sword. Wudang has asked him, politely, to polish it off. He hasn't.", shot="wide")
    sc.L("Jun", "fast", "And Ye Hua left for Emei this morning. She said to tell you she's going to be tried for being alive. She seemed quite cheerful about it.", shot="mcu")
    sc.end(0.4)

    # ═══ CLIFFHANGER — a dark lamp ═══
    cast = {"ren": C(900, **REN), "lan": C(560, weapon="sword")}
    sc = Talk("dark_lamp", HALL(), cast, music=("cliff", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That night I went to thank him. The lowest shelf. The lamp with no name.", shot="wide")
    sc.beat(5.0, "insert", what="dark_lamp")
    sc.L("Ren", "quiet", "Master Demon?", shot="cu")
    sc.sfx("glitch", 0.6)
    sc.L("SystemDemon", "calm", "Successor. The Heavenly Demon's lamp is out. He is not in the Ledger. He is not in the margin.", shot="wide")
    sc.L("Lan", "quiet", "Brat. Where do the scraped go?", shot="mcu")
    sc.L("Ren", "broken", "To the sea.", shot="cu", react=True)
    sc.end(0.3)

    sc = Talk("sea_chair", CAVE, {"gao": C(1200, look="tidelord", face=-1)}, music=("villain", 0.46), amb="hall_flood", lead=1.0, narr=("wide",))
    sc.beat(5.0, "insert", what="sea_chair")
    sc.L("GaoTide", "whisper", "Welcome home, Heavenly Demon. I've kept you a chair for three hundred years. It's been so very quiet down here without you.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("Demon", "whisper", "Successor. Is that you? It's very dark down here.", shot="wide")
    sc.sfx("low_boom", 0.8)
    sc.sys("NEW QUEST · THE DROWNED DEMON", ["Location: the bottom of the sea", "Holder: THE TIDE", "Failure: the black flame answers to Gao."], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "New quest, Successor. The Drowned Demon. Failure condition. The black flame learns a new master.", shot="wide")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The Drowned Demon"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "A debt paid with a receipt. A father who sold the wrong person. And an old man who spent his last light so I could read.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The Drowned Demon. Subscribe, and keep a light on.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep14")
