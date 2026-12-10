#!/usr/bin/env python3
"""Episode 12 — "The Conclave" — the director script.

    python3 tools/ep12.py && python3 tools/make_audio.py tools/cues/ep12.json

Story spine (the One Murim road, second step: a chair at the table, and the price of being seen there):
  hook      the Hall of Nine Chairs, empty; one chair under a wet black cloth. "One chair had already been bought."
  fight 1   Nangong's hired blades come over Moonwell's wall to stop the Keeper reaching the Conclave (skirmish)
  twist 1   Moonwell's chair needs the First Keeper's seal, "lost" three hundred years. It was under the nameless lamp.
  fight 2   the Free Roads: Hei Lang's price is a tenth chair, and his test is his headband — no black flame (medium).
            Unorthodox 1/1. A free tip: the Abbot of Shaolin bought forty sacks of sea salt.
  plant     Abbot Kong Jian promises Shaolin's vote for peace. Damp hem, his own flask, beads counted to nine and no further,
            a silent novice. WORDLESS: the novice in the Hall at night, no lamp on any shelf, wet footprints that just stop.
  midpoint  Lan's second flame flares: the first life comes back to her. Ren's childhood fever; Heaven was taking him;
            she tipped one black drop from the lowest shelf into his mouth and paid the lamp nineteen years.
            "Somebody made you that way" — it was her. The System finds the source of the 131%.
  act 3     the Conclave. Qiao Bai awake in the Azure Tide chair (the wet chair was grief, not the sea's).
  fight 3   Nangong Che challenges for Moonwell's chair — into the pool (skirmish).
  finale    Sword Saint Mei Ruyi, the respected enemy, tests the Code fairly. The vote ties four-four; Shaolin breaks it
            for WAR. The sea rises through the pool; drowned monks; orthodox, demonic and unorthodox fight side by side.
            Ren vs the Abbot: the novice was his drowned disciple, returned by Gao for one vote. Ren snuffs the sea.
            A vote bought is no vote: PEACE 5, WAR 4. The Edict is suspended. Hei Lang sits on a crate: the tenth chair.
  cliff     Registrar Shen Ji: nine sects witnessed the black flame. Heaven's Audit. Thirty days. Recommended: SCRAPE.
            Gao: "I never wanted the vote, Keeper. I wanted the audience."
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep12")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "Cultist": "drowned", "Demon": "demon", "YeHua": "yehua",
               "HeiLang": "heilang", "Nangong": "nangong", "QiaoBai": "qiao", "Abbot": "abbot", "MeiRuyi": "mei",
               "NangongAo": "ao", "Registrar": "registrar", "Guard": "guard"})
QI.update({"gao": "#5fd6e8", "patriarch": "#eef2fa", "guard": "#e0b050", "guard2": "#e0b050", "drowned": "#3fb8a8", "drowned2": "#3fb8a8",
           "demon": "#ff2a4a", "yehua": "#d03a5a", "heilang": "#e0a040", "nangong": "#a8c8ff", "qiao": "#7ab0ea",
           "abbot": "#5fd6e8", "mei": "#f08aa8", "ao": "#e0b050", "registrar": "#e8c060"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
CONC = lambda tod="day", **kw: {"kind": "conclave", "view": "hall", "tod": tod, **kw}  # noqa: E731
ROAD = lambda tod="dusk": {"kind": "conclave", "view": "road", "tod": tod}  # noqa: E731
FLATS = lambda **kw: {"kind": "lowtide", "view": "flats", "tod": "night", **kw}  # noqa: E731
P_AMBER = "#ffd08a"
P_BLACK = "#ff2a4a"
P_SEA = "#5fd6e8"
DM = "demon"
# chair order on the arc: KUNLUN EMEI WUDANG NANGONG MOONWELL IRON-CRANE MOUNT-HUA SHAOLIN AZURE-TIDE
V_NONE = "---------"
V_TIE = "WWWWPPP-P"
V_WAR = "WWWWPPPWP"
V_PEACE = "WWWWPPPPP"


def episode():
    # ═══ COLD OPEN — the Hall of Nine Chairs ═══
    sc = Talk("hook_open", CONC("night", votes=V_NONE, draped=8), {}, music=("mystery", 0.46), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("Narrator", "cold", "Nine sects signed the petition that scraped his name out of Heaven. Afterwards, they built a hall with nine chairs, so they could decide things like that together.", shot="wide")
    sc.L("Narrator", "heavy", "In seven days, they would sit in it to decide whether to finish the job. One of the chairs had already been bought. And I didn't have a chair at all.", shot="wide")
    sc.end(0.1)

    cast = {"ren": C(900, look="ren_demon", weapon="broom"), "lan": C(520, weapon="sword")}
    sc = Talk("hook_yard", YARD("night"), cast, music=("tension", 0.46), amb="night_calm", lead=0.6, narr=("ren", "wide"))
    sc.sys("THE CONCLAVE", ["Day 1 of 7.", "Intruders on the wall: 6", "Gold tags. Expensive ones."], d=4.6, theme=DM)
    sc.L("SystemDemon", "calm", "Successor. Six on the wall. Somebody would prefer Moonwell not to arrive.", shot="wide")
    sc.L("Lan", "shout", "Brat! The left wall!", shot="mcu")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): the hired blades ──
    fx = Fight("hook_fight", YARD("night"),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "guard": C(1240, look="guard", weapon="sword", face=-1),
                "lan": C(420, weapon="sword", face=1), "guard2": C(1560, look="guard", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.2)
    fx.say("Guard", "command", "The Keeper. Nobody else. Quietly.", hold=False)
    fx.attack("guard", "ren", "thrust", "block", d=0.4, push=140, color="#e0b050")
    fx.trade("ren", "guard", n=6, d=0.26)
    fx.phase("ren", "guard", 7, seed=1201, aerial=False)
    fx.attack("lan", "guard2", "swing", "block", d=0.38, push=120, close=True, color="#ff6a5a")
    fx.phase("lan", "guard2", 6, seed=1202, waves=False, aerial=False)
    fx.say("Lan", "firm", "Quietly? In my yard? You've been badly briefed.", hold=False)
    fx.phase("guard", "ren", 7, seed=1203, aerial=False)
    fx.say("Ren", "cold", "No black flame. Not for hired men.", hold=False)
    fx.phase("guard", "ren", 6, seed=1205, aerial=False)
    fx.phase("lan", "guard2", 5, seed=1204, waves=False, aerial=False)
    fx.attack("ren", "guard", "sweep", "fall", d=0.5, push=110, power=1.8, color=P_AMBER, name="Broom Form: Sweeping")
    fx.attack("lan", "guard2", "swing", "fall", d=0.45, push=160, power=2.2, color="#ff6a5a", name="Red Kite: First Light")
    fx.guard(0.4)
    fx.sfx("jade_chime", 0.6)
    fx.say("Lan", "cold", "Nangong gold. They don't even hire cheap.", hold=True, circle=0)
    fx.end(0.1)

    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "lan": C(1100, weapon="sword", face=-1)}
    sc = Talk("hook_after", YARD("night"), cast, music=("tension", 0.44), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "The Nangong clan wanted Moonwell kept away from the Conclave. Which was strange, because Moonwell had no chair there. Everybody knew that.", shot="wide")
    sc.L("Ren", "quiet", "Then why pay to keep us out of it?", shot="cu")
    sc.L("Lan", "firm", "Because somebody in Nangong can read, brat. That's always the dangerous one.", shot="mcu")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 12 · The Conclave"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ The quest — and the seal ═══
    sc = Talk("quest", HALL(), {"ren": C(900, look="ren_demon", weapon="broom")}, music=("system", 0.42), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.sys("QUEST · THE CONCLAVE", ["Win a chair.", "Win the Free Roads.", "Do not start a war."], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Quest. The Conclave. Win a chair. Win the Free Roads. Do not start a war. The third one is the hard one.", shot="wide")
    sc.L("Ren", "cold", "Only the nine signers sit. Moonwell signed first. Moonwell has a chair.", shot="cu")
    sc.sys("MOONWELL · CHAIR", ["Requires: the First Keeper's seal.", "Status: lost, three hundred years.", "Claimable: no."], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "The chair requires the First Keeper's seal. It has been lost for three hundred years.", shot="wide")
    sc.L("Demon", "whisper", "Not lost, Successor. Put somewhere nobody would look. Under something nobody was allowed to ask about.", shot="wide")
    sc.act("ren", "reach")
    sc.sfx("wood_knock", 0.6)
    sc.beat(4.6, "insert", what="first_seal")
    sc.L("Narrator", "cold", "Under the nameless lamp, in a hollow cut into the shelf, was a red seal. Fifteen years I'd filled that lamp. I'd never once lifted it.", shot="ren")
    sc.L("Demon", "calm", "He signed my erasure with that. Then he hid it under my lamp and told his Keepers never to ask. Even a jailer has a conscience. A small one.", shot="wide")
    sc.sys("ITEM · FIRST KEEPER'S SEAL", ["Moonwell's chair: CLAIMABLE.", "Holder: the Keeper.", "Popularity: low."], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Moonwell's chair is claimable. By whoever holds the seal. That's you.", shot="wide")
    sc.end(0.4)

    # ═══ Who sits ═══
    cast = {"jun": C(320, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, look="ren_demon", weapon="broom", face=-1), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("who_sits", YARD("dusk"), cast, music=("family", 0.44), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Jun", "fast", "Moonwell hasn't had a Sect Leader since Mo Shou. So who sits? Not me. I'd vote for the ducks.", shot="mcu")
    sc.L("Lan", "firm", "The brat sits. I stand behind him, with a sword, looking rude. It's a tradition. I've just started it.", shot="mcu")
    sc.L("Feng", "posh", "My father still reads the Code to the wall every morning. The wall is losing the argument.", shot="mcu")
    sc.act("lan", "lean")
    sc.L("Narrator", "cold", "My master rubbed her temple. She'd been doing it since the twenty years came back to her.", shot="ren")
    sc.L("Ren", "quiet", "Master. The dreams again?", shot="cu")
    sc.L("Lan", "quiet", "The same room. A small bed. A lamp I've never owned. I keep waking up with my hands cold.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Free Roads ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "heilang": C(1220, look="heilang", weapon="spear", face=-1)}
    sc = Talk("free_roads", ROAD("dusk"), cast, music=("journey", 0.44), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "The Free Roads aren't a sect. They're a market that never stays in the same valley twice. To find it, you have to want to buy something.", shot="wide")
    sc.L("HeiLang", "smug", "Successor! Welcome. Everything's for sale, except me. I'm a gift. Expensive, but a gift.", shot="mcu")
    sc.L("Ren", "cold", "I need the Free Roads at the Conclave.", shot="cu")
    sc.L("HeiLang", "smug", "Nine chairs, Successor. Not one of them for us. You know what unorthodox means? It means not invited.", shot="mcu", react=True)
    sc.L("HeiLang", "smug", "My price is a tenth chair.", shot="cu")
    sc.L("Ren", "cold", "Then the table gets bigger.", shot="cu")
    sc.L("HeiLang", "smug", "Words are cheap. I sell them by the cartload. Here's the real price. Take my headband off my head. No black flame. Burn one stall, and the deal's off.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 2 (medium): Hei Lang's headband ──
    fx = Fight("fight_heilang", ROAD("dusk"),
               {"ren": C(640, look="ren_demon", weapon="broom", face=1), "heilang": C(1300, look="heilang", weapon="spear", face=-1)},
               music=("battle", 0.6), amb="mountain_wind", lead=0.3)
    fx.attack("heilang", "ren", "thrust", "block", d=0.42, push=160, power=1.8, color="#e0a040", name="Free Roads: Toll Gate")
    fx.trade("heilang", "ren", n=8, d=0.26)
    fx.phase("heilang", "ren", 12, seed=1211)
    fx.say("HeiLang", "smug", "Every orthodox who came to buy from us burned something. They can't help it. It's in the robes.", hold=False)
    fx.phase("ren", "heilang", 12, seed=1212)
    fx.say("Ren", "cold", "I'm not wearing orthodox robes.", hold=False)
    fx.phase("heilang", "ren", 10, seed=1213)
    fx.wave("heilang", "ren", "dodge", name="Free Roads: Spilled Cart", charge=0.6, travel=0.4, power=1.8, color="#e0a040")
    fx.sys("STATUS", ["Stalls burned: 0", "Lantern oil on your sleeve: a lot", "Black flame: please don't"], d=4.4, theme=DM)
    fx.say("SystemDemon", "calm", "There is lantern oil on your sleeve, Successor. One spark, and you lose the Free Roads.", hold=True)
    fx.phase("ren", "heilang", 12, seed=1214)
    fx.say("HeiLang", "smug", "Go on! Light it up! Show the market what the Seat's heir looks like!", hold=False)
    fx.phase("heilang", "ren", 10, seed=1215)
    fx.attack("heilang", "ren", "swing", "fall", d=0.5, push=150, power=2.2, color="#e0a040")
    fx.guard(0.6)
    fx.cur = fx.say("Narrator", "cold", "He wasn't trying to beat me. He was trying to make me burn something. Everyone who'd ever lost a fight on the Free Roads had lost it to their own temper.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "heilang", 12, seed=1216)
    fx.say("HeiLang", "smug", "Still no flame? Huh. Who taught you to sweep like that?", hold=False)
    fx.phase("heilang", "ren", 10, seed=1217)
    fx.say("Ren", "cold", "My master. With a broom handle. On my knuckles.", hold=False)
    fx.lock("heilang", "ren", d=1.6)
    fx.phase("ren", "heilang", 8, seed=1218)
    fx.attack("ren", "heilang", "sweep", "hit", d=0.45, push=120, power=1.8, color=P_AMBER, name="Broom Form: Dustpan")
    t = fx.cur
    fx.mv("ren", "dash", 0.3, x1=fx.pos["heilang"] - 120)
    fx.fx("dash", t, fx.pos["ren"], dir=1, c=P_AMBER)
    fx.sfx("whoosh", 0.7, at=t)
    fx.cur = t + 0.4
    fx.attack("ren", "heilang", "swing", "stagger", d=0.4, push=60, power=1.4, color=P_AMBER, name="Broom Form: Taking the Cobweb")
    fx.guard(0.5)
    fx.say("Narrator", "warm", "The headband came off on the end of my broom handle, like a cobweb off a beam. Nothing burned. Not even him.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The pact ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "heilang": C(1180, look="heilang", weapon="spear", face=-1)}
    sc = Talk("road_pact", ROAD("night"), cast, music=("villain_light", 0.42), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.act("heilang", "laugh")
    sc.L("HeiLang", "smug", "Ha! Keep it. I've got forty. The Free Roads go where the table is, Successor. Get me that tenth chair.", shot="mcu")
    sc.sys("MAIN QUEST · ONE MURIM", ["Demonic: 1 / 1 (Hidden Flame)", "Unorthodox: 1 / 1 (Free Roads, conditional)", "Orthodox: 0 / 9"], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "Quest progress. Unorthodox, one of one. Conditional. They want furniture.", shot="wide")
    sc.L("HeiLang", "quiet", "And a tip. Free, which I never do. The Abbot of Shaolin bought forty sacks of sea salt off my carts last month.", shot="mcu")
    sc.L("Ren", "cold", "Monks don't salt anything.", shot="cu")
    sc.L("HeiLang", "smug", "That's why I remembered it. Customers who buy what they don't need are my favourite. They're always paying for something else.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The Hidden Flame wants to come armed ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "yehua": C(1180, look="yehua", weapon="sword", face=-1)}
    sc = Talk("yehua_arms", {"kind": "seat", "view": "sanctuary", "tod": "night", "lit": 1}, cast, music=("tension", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("YeHua", "cold", "Successor. The Hidden Flame will come to Mount Hua. Two hundred of us, under the windows. Armed.", shot="mcu")
    sc.L("Ren", "cold", "No.", shot="cu")
    sc.L("YeHua", "furious", "If they vote for war, they'll start it in that hall. With you in a chair, and your back to them.", shot="mcu")
    sc.L("Ren", "hard", "If they vote for war, and two hundred black flames are under the windows, the vote was right. Come unarmed, Elder. Or don't come.", shot="cu")
    sc.beat(1.6, "mcu", who="yehua")
    sc.L("YeHua", "quiet", "He'd have said that too. Then he'd have hidden a knife in his sleeve, in case he was wrong.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "I don't have sleeves worth hiding anything in.", shot="cu")
    sc.end(0.4)

    # ═══ The smart villain — whatever they vote ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "gao": C(1300, look="tidelord", face=-1)}
    sc = Talk("gao_offer", FLATS(tide=0.3), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Successor. Off to a meeting, I hear. Nine chairs. I've bought one of them. Would you like a hint?", shot="mcu")
    sc.L("Ren", "cold", "No.", shot="cu")
    sc.L("GaoTide", "velvet", "Here it is anyway. It isn't wet. I never buy anything that looks like me. People check those first.", shot="mcu", react=True)
    sc.L("Ren", "hard", "One vote won't give you a war.", shot="cu")
    sc.L("GaoTide", "whisper", "Keeper. Whatever they vote, I'm content. That's the nice thing about not wanting a chair. You get to enjoy the whole table.", shot="cu")
    sc.L("Narrator", "cold", "He never lied. He just told the truth in an order that made it useless. I spent three days trying to put it back in the right order.", shot="ren")
    sc.end(0.4)

    # ═══ The Patriarch — the rules of the room ═══
    cast = {"patriarch": C(1180, look="crane", face=-1), "ren": C(760, look="ren_demon", weapon="broom"), "feng": C(420, look="feng", weapon="sword")}
    sc = Talk("patriarch_rules", YARD("dusk"), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "Keeper. I'm told Nangong sent you a welcome over the wall. They're nervous. Good. Nervous men read the rules.", shot="mcu")
    sc.L("Patriarch", "cold", "So should you. In that hall, any heir may challenge for a chair. Lose, and the chair goes empty. And article sixty. A vote that was bought is no vote.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Has anyone ever used it?", shot="cu")
    sc.L("Patriarch", "heavy", "Never. To use it, you'd have to prove a vote was bought. In three hundred years, nobody has been foolish enough to try. Or honest enough.", shot="cu")
    sc.L("Feng", "posh", "Father. Which are you?", shot="mcu")
    sc.L("Patriarch", "cold", "Undecided. I've told you. Stop asking in front of guests.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ Qiao Bai — awake ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "qiao": C(1180, look="qiao", weapon="spear", face=-1)}
    sc = Talk("qiao_awake", YARD("night"), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("QiaoBai", "quiet", "Ren. I'll be at the Conclave. In my father's chair. If I fall asleep in it, hit me with the broom. Hard.", shot="mcu")
    sc.L("Ren", "quiet", "You haven't slept?", shot="cu")
    sc.L("QiaoBai", "quiet", "Not since the sanctuary. Every time I close my eyes, someone else opens them.", shot="mcu", react=True)
    sc.L("QiaoBai", "heavy", "And Ren. Years ago, my family sold the Tide Lord something. Father never said what. I don't know if he still owns it.", shot="cu")
    sc.L("Narrator", "cold", "The wet chair. The drowned father. The sect named for the tide. Everyone in the Murim would have bet on Azure Tide. That's exactly what worried me.", shot="ren")
    sc.end(0.4)

    # ═══ The Abbot ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "abbot": C(1180, look="kongjian", face=-1),
            "novice": C(1460, look="novice", face=-1), "lan": C(380, weapon="sword"), "jun": C(180, s=0.9)}
    sc = Talk("abbot_visit", YARD("morning"), cast, music=("family", 0.4), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "On the fourth day, the Abbot of Shaolin walked up Moonwell's stairs. Alone, except for a novice who carried nothing.", shot="wide")
    sc.act("abbot", "bow")
    sc.L("Abbot", "warm", "Keeper. I am Kong Jian. I'll be brief, because I'm old, and the stairs were not. Shaolin will vote for peace.", shot="mcu")
    sc.L("Ren", "quiet", "Why?", shot="cu")
    sc.L("Abbot", "warm", "Because I've buried enough young men to know which side the dead are on. Neither.", shot="mcu", react=True)
    sc.act("jun", "tea")
    sc.L("Jun", "proud", "Tea, Abbot? It's our best. It's our only.", shot="mcu")
    sc.L("Abbot", "warm", "Thank you, child. I drink only from my own flask. An old vow.", shot="mcu")
    sc.act("abbot", "beads")
    sc.sfx("bead_click", 0.6)
    sc.beat(3.6, "insert", what="nine_beads")
    sc.L("Jun", "fast", "You keep counting to nine and starting again.", shot="mcu")
    sc.L("Abbot", "warm", "Ten is a number for people who expect to finish.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Your novice is very quiet.", shot="mcu")
    sc.L("Abbot", "quiet", "He took a vow of silence. A long one.", shot="mcu")
    sc.sys("ORTHODOX", ["Shaolin: PROMISED (peace)", "Iron Crane: undecided", "Others: hostile"], d=4.8, theme=DM)
    sc.L("Narrator", "cold", "The hem of his robe was dark to the knee, as if he'd walked up through the tide instead of the stairs. It was a dry morning. I noticed. I didn't think.", shot="ren")
    sc.end(0.4)

    # ═══ WORDLESS — the boy with no lamp ═══
    cast = {"ren": C(560, look="ren_demon", weapon="broom"), "novice": C(1240, look="novice", face=-1, ghost=0.85)}
    sc = Talk("wordless", HALL(), cast, music=("lament", 0.55), amb="interior_dusk", lead=0.0)
    sc.beat(3.4, "wide")
    sc.act("novice", "walk", x=1060)
    sc.beat(3.2, "mcu", who="novice")
    sc.act("novice", "turn")
    sc.beat(2.8, "cu", who="ren")
    sc.beat(3.6, "insert", what="wet_prints")
    sc.act("novice", "smile")
    sc.beat(3.0, "mcu", who="novice")
    sc.act("novice", "point")
    sc.beat(3.0, "two", who="ren", other="novice")
    sc.act("novice", "dissolve")
    sc.beat(3.6, "wide")
    sc.end(0.4)

    # ═══ MIDPOINT — the second flame ═══
    cast = {"lan": C(760, weapon="sword", pose="sit"), "ren": C(1120, look="ren_demon", pose="sit", face=-1)}
    sc = Talk("second_flame", HALL(), cast, music=("mystery", 0.46), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That night my master's lamp on the top shelf did something it had never done. The second flame, the pale one, flared up taller than hers.", shot="wide")
    sc.beat(3.6, "insert", what="two_flames")
    sc.act("lan", "lean")
    sc.L("Lan", "broken", "Brat. I know that room. I've just remembered it. I've never been in it.", shot="mcu")
    sc.L("Ren", "quiet", "Which room?", shot="cu")
    sc.L("Lan", "quiet", "Yours. In the other life. You were nine. A fever no physician could name. Every night it got worse, and every night there was a white thread on your wrist.", shot="mcu", react=True)
    sc.L("Lan", "heavy", "Heaven was collecting you. Nine years old, and it had already sent the thread.", shot="cu")
    sc.L("Ren", "quiet", "I don't remember a fever.", shot="cu")
    sc.L("Lan", "quiet", "No. That was the point. I went down to the Hall at midnight. The lowest shelf. The lamp nobody asks about. Heaven follows light, so I thought, give him something it can't see.", shot="mcu", react=True)
    sc.beat(5.2, "insert", what="fever_memory")
    sc.L("Lan", "broken", "One drop. Black. On a spoon. The thread let go of you before morning. The lamp took nineteen years of my oil for it. I'd have given it all of them.", shot="cu")
    sc.sfx("glitch", 0.7)
    sc.sys("RECORD FOUND", ["Compatibility source: one drop, age 9.", "Paid by: HU LAN (first life)", "Price: 19 years"], d=5.6, theme=DM)
    sc.L("SystemDemon", "calm", "Successor. I've found where a hundred and thirty-one percent came from.", shot="wide")
    sc.L("Demon", "whisper", "So those were her hands. I felt them on my lamp, once, in my sleep. I never knew whose.", shot="wide")
    sc.L("Ren", "broken", "You made me like him.", shot="cu")
    sc.L("Lan", "firm", "I made you alive, brat. The rest was the price.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "And afterwards, I taught you the snuffing hand. Every morning, till your knuckles bled. So if the black ever got too big for you, you could put it out yourself.", shot="mcu")
    sc.L("Narrator", "heavy", "In my first life, I'd learned one technique from a woman I couldn't remember. I only knew her hands. I'd been sweeping beside them for fifteen years.", shot="ren")
    sc.beat(1.8, "two", who="ren", other="lan")
    sc.act("lan", "ruffle")
    sc.L("Lan", "firm", "I'm coming to the Conclave. If they want to hang the demon, they can start with the woman who made him.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The lamp burns lower ═══
    sc = Talk("demon_lamp", HALL(), {"ren": C(900, look="ren_demon", weapon="broom")}, music=("lament", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "After my master slept, I went down to the lowest shelf. The black flame was shorter than it had been a week ago.", shot="wide")
    sc.beat(3.4, "insert", what="nameless_lamp")
    sc.L("Demon", "whisper", "You noticed. Every time you burn my flame, my lamp burns lower. It's only fair. It's the same oil.", shot="wide")
    sc.L("Ren", "quiet", "Then I'll stop using it.", shot="cu")
    sc.L("Demon", "calm", "Don't you dare. I've had three hundred years of nights, Successor. I can spare a few for a table. Just don't waste them on men who hire their courage.", shot="wide")
    sc.L("Demon", "whisper", "And thank her for me. For the drop. She paid for my company, and never once got to enjoy it.", shot="wide")
    sc.end(0.4)

    # ═══ The last night — the stairs ═══
    cast = {"jun": C(700, pose="sit", s=0.9), "ren": C(1000, look="ren_demon", pose="sit", face=-1), "lan": C(1300, weapon="sword", face=-1)}
    sc = Talk("stairs", {"kind": "moonwell", "view": "stairs", "tod": "night"}, cast, music=("family", 0.44), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Jun", "proud", "I've sold forty tickets to the Conclave. Hei Lang says I'm a natural. Feng says I'm a disgrace. Both of them paid.", shot="mcu")
    sc.L("Lan", "firm", "Tomorrow, brat. Sit straight. Don't touch the black unless someone draws first. And if someone draws first, I'll be standing behind you being rude.", shot="mcu")
    sc.L("Ren", "quiet", "Master. In the other life. Did I ever say thank you? For the drop?", shot="cu")
    sc.L("Lan", "warm", "You were nine. You said you wanted a dumpling. I took that as yes.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ At the doors ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "lan": C(480, weapon="sword"),
            "ao": C(1220, look="nangong_lord", face=-1), "nangong": C(1480, look="nangong", weapon="sword", face=-1)}
    sc = Talk("doors", CONC("morning", votes=V_NONE), cast, music=("villain_light", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("NangongAo", "cold", "So you're the sweeper. My men said you fight with a broom, and my son says you fight with a well. I expected someone taller.", shot="mcu")
    sc.L("Ren", "cold", "Your men were very quiet, Lord Nangong. Until they weren't.", shot="cu")
    sc.L("NangongAo", "cold", "I don't know what you mean. I know exactly what you are. Three hundred years ago, my ancestor sealed that petition with his own blood. I intend to honour it.", shot="mcu", react=True)
    sc.L("Lan", "firm", "Then read it first, my lord. The seal at the top is ours.", shot="mcu")
    sc.L("Nangong", "smug", "Father. That's the woman who threw me down the well.", shot="mcu")
    sc.L("Lan", "warm", "Twice. I'm keeping count.", shot="mcu", react=True)
    sc.end(0.3)

    # ═══ The Conclave opens ═══
    cast = {"ren": C(860, look="ren_demon", weapon="broom"), "lan": C(600, weapon="sword"), "patriarch": C(1180, look="crane", face=-1),
            "ao": C(1460, look="nangong_lord", face=-1), "nangong": C(1660, look="nangong", weapon="sword", face=-1),
            "qiao": C(300, look="qiao", weapon="spear")}
    sc = Talk("conclave_open", CONC("day", votes=V_NONE), cast, music=("villain_light", 0.44), amb="mountain_wind", lead=1.2, narr=("wide", "ren"))
    sc.sfx("gong", 0.6)
    sc.L("Narrator", "cold", "On the seventh day, the Hall of Nine Chairs opened on Mount Hua. The wet black cloth was gone from the Azure Tide chair. Someone was sitting in it.", shot="wide")
    sc.L("QiaoBai", "quiet", "Ren. The chair was draped because my father drowned. I'm awake now. Mostly. I don't sleep much any more. I'd rather not.", shot="mcu")
    sc.L("Narrator", "cold", "So the wet chair was only grief. The bought one was somewhere else, and dry.", shot="ren")
    sc.act("ren", "place_broom")
    sc.sfx("thud", 0.8)
    sc.L("Ren", "cold", "Moonwell takes its chair.", shot="cu")
    sc.sfx("crowd_hush", 0.6)
    sc.L("NangongAo", "furious", "A black flame, in the founders' hall! Patriarch, that seal is three hundred years dead!", shot="mcu")
    sc.L("Patriarch", "cold", "Lord Nangong. Moonwell's seal is the first on the petition you've hung in your hall. By the Code, the seal sits. Whoever carries it.", shot="mcu", react=True)
    sc.L("NangongAo", "cold", "Then by the Code, I challenge for it. Any heir may. My son will take that chair from him.", shot="mcu")
    sc.L("Nangong", "smug", "Gladly, Father. And this time, there's no well.", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 3 (skirmish): Nangong Che, again ──
    fx = Fight("fight_nangong", CONC("day", votes=V_NONE),
               {"ren": C(760, look="ren_demon", weapon="broom", face=1), "nangong": C(1260, look="nangong", weapon="sword", face=-1),
                "ao": C(1680, look="nangong_lord", face=-1, fighter=False)},
               music=("journey", 0.58), amb="mountain_wind", lead=0.3)
    fx.attack("nangong", "ren", "thrust", "parry", d=0.4, push=130, color="#a8c8ff", name="Nangong Sword: Tenth Form")
    fx.trade("nangong", "ren", n=6, d=0.26)
    fx.phase("nangong", "ren", 7, seed=1221, waves=False, aerial=False)
    ne = fx.say("Nangong", "furious", "I learned a tenth form! Just for you!", hold=False)
    fx.phase("ren", "nangong", 7, seed=1222, waves=False, aerial=False)
    fx.cur = max(fx.cur, ne + 0.3)
    fx.phase("nangong", "ren", 6, seed=1223, waves=False, aerial=False)
    fx.say("Ren", "cold", "You should have learned to swim.", hold=True)
    fx.attack("ren", "nangong", "swing", "hit", d=0.38, push=120, power=1.6, color=P_AMBER, name="Broom Form: Dustpan")
    fx.attack("ren", "nangong", "sweep", "fall", d=0.45, push=200, power=2.0, color=P_AMBER)
    t = fx.cur
    fx.mv("nangong", "slide", 0.6, at=t, x1=1000)
    fx.fx("splash", t + 0.5, 1000, y=-120, c="#9fdcff")
    fx.sfx("water_splash_big", 0.8, at=t + 0.5)
    fx.cur = t + 1.2
    fx.sfx("crowd_laugh", 0.5)
    fx.say("HeiLang", "smug", "Tickets! From the window! The Young Master's in the founders' pool!", hold=True, circle=0)
    fx.say("Narrator", "warm", "There was no well on Mount Hua. There was a sacred pool. Nangong Che found it, upside down, in front of nine sects.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The Sword Saint ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "mei": C(1240, look="meiruyi", weapon="sword", face=-1),
            "abbot": C(1580, look="kongjian", face=-1), "patriarch": C(400, look="crane")}
    sc = Talk("sword_saint", CONC("day", votes=V_NONE), cast, music=("tension", 0.44), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("MeiRuyi", "cold", "Lord Nangong's son lost. It proves nothing, except that his son can't swim.", shot="mcu")
    sc.L("MeiRuyi", "cold", "Mei Ruyi, of Mount Hua. I challenge for Moonwell's chair. Not for my clan. For the Code. I've served it for thirty years, and never once seen it tested.", shot="mcu")
    sc.L("Abbot", "warm", "Sword Saint. Is this wise? The boy is barely grown.", shot="mcu")
    sc.L("MeiRuyi", "cold", "Abbot. If the Seat's heir can be beaten fairly, the Alliance needs no Edict. If he can't, it needs to know. Either way, nobody dies in my hall.", shot="mcu", react=True)
    sc.L("MeiRuyi", "firm", "Keeper. I came to see the black flame. Don't insult me by hiding it.", shot="cu")
    sc.end(0.2)

    # ── FINALE I: Mei Ruyi — the respected enemy ──
    fx = Fight("fight_mei", CONC("day", votes=V_NONE),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "mei": C(1260, look="meiruyi", weapon="sword", face=-1)},
               music=("battle_final", 0.62), amb="mountain_wind", lead=0.2)
    fx.attack("mei", "ren", "thrust", "block", d=0.42, push=170, power=2.0, color="#f08aa8", name="Plum Blossom Sword: First Petal")
    fx.trade("mei", "ren", n=8, d=0.24)
    fx.phase("mei", "ren", 12, seed=1231)
    fx.say("MeiRuyi", "cold", "Good. You don't waste anything. Not even your feet.", hold=False)
    fx.phase("ren", "mei", 12, seed=1232)
    fx.sys("OPPONENT", ["Mei Ruyi, Sword Saint (orthodox)", "Respect: HIGH", "She is on the list."], d=4.4, theme=DM)
    fx.phase("mei", "ren", 10, seed=1233)
    fx.wave("mei", "ren", "block", name="Plum Blossom Sword: Falling Petals", charge=0.6, travel=0.4, power=2.2, color="#f08aa8")
    fx.attack("mei", "ren", "swing", "fall", d=0.5, push=150, power=2.4, color="#f08aa8")
    fx.guard(0.6)
    fx.cur = fx.say("MeiRuyi", "cold", "Get up. I didn't come all this way for a broom.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "mei", 12, seed=1234)
    fx.say("Narrator", "cold", "She fought the way the Code is written when nobody's frightened. Clean. Every cut announced before it arrived.", hold=False)
    fx.phase("mei", "ren", 10, seed=1235)
    fx.say("MeiRuyi", "cold", "You're holding back. So am I. One of us has to stop being polite first.", hold=False)
    fx.phase("ren", "mei", 10, seed=1236)
    fx.lock("mei", "ren", d=1.6)
    fx.phase("mei", "ren", 8, seed=1237)
    fx.say("MeiRuyi", "roar", "Twenty-Four Petals. Show me what Heaven scraped out!", hold=True)
    t = fx.cur
    fx.mv("mei", "cast", 2.0, name="Plum Blossom Sword: Twenty-Four Petals")
    fx.fx("aura", t, fx.pos["mei"], who="mei", c="#f08aa8", d=F(3.2), p=2.4)
    fx.sfx("riser", 0.7, at=t)
    fx.cur = t + 2.0
    t = fx.cur
    fx.mv("ren", "cast", 1.4, name="Black Flame: First Wick")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(2.2), p=2.0)
    fx.sfx("low_drone", 0.8, at=t)
    fx.cur = t + 1.4
    fx.snuff("ren", "mei", d=2.4, name="Black Flame: Snuffing Hand")
    fx.sfx("crowd_hush", 0.7)
    fx.say("Narrator", "cold", "Twenty-four cuts of light came at me. I put them out one by one, the way you snuff the lamps at dawn. Nine sects watched the black flame do it.", hold=True, circle=0)
    fx.lock("ren", "mei", d=1.6)
    fx.attack("ren", "mei", "sweep", "stagger", d=0.45, push=80, power=1.6, color=P_BLACK)
    fx.guard(0.5)
    fx.say("MeiRuyi", "quiet", "You had my throat. You swept my feet instead.", hold=True, circle=0)
    fx.say("Ren", "cold", "Nobody dies in your hall, Sword Saint. You said so.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ Somewhere above ═══
    sc = Talk("gold_ink", HALL(), {}, music=("mystery", 0.42), amb="interior_dusk", lead=0.6, narr=("wide",))
    sc.beat(4.0, "insert", what="gold_witness")
    sc.L("Narrator", "cold", "I didn't see it. Nobody in that hall did. But somewhere above Mount Hua, someone wrote one line in gold ink, under my name. Witnessed.", shot="insert:gold_witness")
    sc.end(0.2)

    # ═══ The vote ═══
    cast = {"ren": C(860, look="ren_demon", weapon="broom"), "mei": C(1160, look="meiruyi", weapon="sword", face=-1),
            "abbot": C(1440, look="kongjian", face=-1), "ao": C(1700, look="nangong_lord", face=-1), "patriarch": C(480, look="crane")}
    sc = Talk("vote", CONC("dusk", votes=V_TIE), cast, music=("tension", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("MeiRuyi", "cold", "Mount Hua votes peace. I vote for the man who didn't kill me when he could.", shot="mcu")
    sc.L("Patriarch", "cold", "Iron Crane votes peace. I've reread the Code. All of it. It's mostly fear, with good handwriting.", shot="mcu")
    sc.L("NangongAo", "cold", "Nangong votes war. Wudang, Emei and Kunlun with us.", shot="mcu")
    sc.beat(4.4, "insert", what="vote_tally")
    sc.L("Narrator", "cold", "Four for peace. Four for war. The last chair was Shaolin's. The Abbot had climbed Moonwell's stairs to promise me that vote.", shot="ren")
    sc.act("abbot", "beads")
    sc.sfx("bead_click", 0.6)
    sc.L("Abbot", "quiet", "Seven. Eight. Nine.", shot="cu")
    sc.L("Abbot", "broken", "Shaolin votes for war. Forgive me, Keeper.", shot="mcu")
    sc.sfx("crowd_roar", 0.5)
    sc.L("NangongAo", "proud", "Five to four! The Edict stands! War on every black flame in the Murim!", shot="mcu")
    sc.sfx("bubble", 0.9)
    sc.L("GaoTide", "whisper", "A war, declared. How lovely. The sea collects in advance.", shot="wide")
    sc.end(0.1)

    # ── FINALE II: the sea comes up through the pool ──
    fx = Fight("fight_drowned", CONC("dusk", votes=V_WAR, flood=0.8),
               {"ren": C(880, look="ren_demon", weapon="broom", face=1), "drowned": C(1360, look="drowned", face=-1),
                "mei": C(600, look="meiruyi", weapon="sword", face=1), "drowned2": C(1660, look="drowned", face=-1),
                "yehua": C(340, look="yehua", weapon="sword", face=1)},
               music=("battle_final", 0.64), amb="hall_flood", lead=0.2)
    fx.sfx("water_rise", 0.8)
    fx.say("Cultist", "cold", "Abbot. We've come home. All of us.", hold=False)
    fx.attack("drowned", "ren", "palm", "block", d=0.4, push=150, color=P_SEA)
    fx.trade("ren", "drowned", n=6, d=0.25)
    fx.phase("drowned", "ren", 8, seed=1241, aerial=False)
    fx.say("YeHua", "furious", "Hidden Flame! Through the windows! The Successor's table is flooding!", hold=False)
    fx.attack("yehua", "drowned2", "swing", "hit", d=0.4, push=120, power=1.8, color="#d03a5a", close=True, name="Hidden Flame: Ash Lotus")
    fx.phase("drowned2", "yehua", 6, seed=1242, aerial=False)
    fx.say("MeiRuyi", "cold", "Demon Elder. You're standing in my hall.", hold=True)
    fx.say("YeHua", "cold", "Sword Saint. You're standing in my way. Duck.", hold=True)
    fx.attack("mei", "drowned2", "thrust", "hit", d=0.4, push=120, power=1.8, color="#f08aa8", close=True)
    fx.phase("ren", "drowned", 8, seed=1243, aerial=False)
    fx.say("HeiLang", "smug", "The Free Roads, through the front door, for once! Somebody hold my tickets!", hold=False)
    fx.phase("ren", "drowned", 6, seed=1249, aerial=False)
    fx.say("YeHua", "cold", "We came unarmed, Successor. As you asked. Hei Lang was selling swords at the door.", hold=True)
    fx.say("HeiLang", "smug", "Half price! For anyone not drowned!", hold=False)
    fx.phase("drowned", "ren", 8, seed=1244, aerial=False)
    fx.sys("WITNESSES", ["Orthodox: fighting beside", "Demonic: fighting beside", "Unorthodox: fighting beside (for a fee)"], d=4.6, theme=DM)
    fx.say("SystemDemon", "calm", "Successor. Nine sects are watching three sides fight as one. Remember this. So will they.", hold=True)
    fx.phase("ren", "drowned2", 8, seed=1245, aerial=False)
    fx.say("Lan", "shout", "Brat! Behind you! I said I'd be behind you, and I am, and so is a dead monk!", hold=False)
    fx.phase("drowned2", "ren", 10, seed=1246, aerial=False)
    fx.say("YeHua", "shout", "Sword Saint! Get down!", hold=False)
    fx.phase("mei", "drowned", 8, seed=1247, aerial=False)
    fx.say("MeiRuyi", "cold", "I saw it, Elder. I was letting you be useful.", hold=False)
    fx.phase("drowned", "ren", 8, seed=1248, aerial=False)
    fx.lock("ren", "drowned", d=1.6)
    t = fx.cur
    fx.mv("ren", "cast", 1.8, name="Black Broom: One Hall")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(2.8), p=2.4)
    fx.fx("aura", t + 0.2, fx.pos["mei"], who="mei", c="#f08aa8", d=F(2.4), p=1.8)
    fx.fx("aura", t + 0.4, fx.pos["yehua"], who="yehua", c="#d03a5a", d=F(2.2), p=1.8)
    fx.camhint("wide", 1.8, at=t)
    fx.sfx("nova", 0.9, at=t + 1.6)
    fx.cur = t + 1.8
    fx.attack("ren", "drowned", "sweep", "fall", d=0.5, push=160, power=2.6, color=P_BLACK)
    fx.attack("mei", "drowned2", "thrust", "fall", d=0.45, push=160, power=2.4, color="#f08aa8", close=True)
    fx.mv("drowned", "dissolve", 1.2)
    fx.mv("drowned2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.say("Narrator", "cold", "The drowned monks went back into the pool. The water didn't. It was rising around one old man, who hadn't moved from his chair.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE III: the Abbot ──
    fx = Fight("fight_abbot", CONC("dusk", votes=V_WAR, flood=1.0),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "abbot": C(1260, look="kongjian", face=-1),
                "novice": C(1640, look="novice", face=-1, fighter=False, ghost=0.85)},
               music=("battle_dark", 0.62), amb="hall_flood", lead=0.2)
    fx.say("GaoTide", "whisper", "He's mine for one more hand, Keeper. I paid for the whole evening.", hold=False)
    fx.attack("abbot", "ren", "palm", "block", d=0.45, push=180, power=2.2, color=P_SEA, name="Shaolin: Drowned Bell")
    fx.trade("abbot", "ren", n=8, d=0.26)
    fx.phase("abbot", "ren", 12, seed=1251, aerial=False)
    fx.say("Ren", "hard", "Abbot! The forty sacks of salt! The flask! The novice who never speaks!", hold=False)
    fx.phase("ren", "abbot", 10, seed=1252, aerial=False)
    fx.say("Abbot", "broken", "Drowned, Keeper. Two years ago, crossing to the island temple. Eleven years old. I prayed for nine days, and on the tenth, the sea answered.", hold=False)
    fx.phase("abbot", "ren", 12, seed=1253, aerial=False)
    fx.wave("abbot", "ren", "block", name="Shaolin: Tide Bell", charge=0.6, travel=0.4, power=2.2, color=P_SEA)
    fx.attack("abbot", "ren", "palm", "fall", d=0.5, push=150, power=2.4, color=P_SEA)
    fx.guard(0.6)
    fx.cur = fx.say("Abbot", "broken", "He came back wet. I didn't ask from where. One vote, Gao said. One vote, and he could stay.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "abbot", 10, seed=1254, aerial=False)
    fx.say("Ren", "quiet", "Abbot. He has no lamp. Not on any shelf in the Murim. I'm a Keeper. I looked.", hold=False)
    fx.phase("abbot", "ren", 8, seed=1255, aerial=False)
    fx.say("GaoTide", "whisper", "Careful, Keeper. Snuff him too hard, and you'll be the man who killed the Abbot of Shaolin. In front of everyone.", hold=False)
    fx.phase("ren", "abbot", 10, seed=1256, aerial=False)
    fx.lock("abbot", "ren", d=1.8)
    fx.say("Narrator", "cold", "The snuffing hand doesn't kill a flame. It takes away the air. I'd never tried it on the sea.", hold=True)
    fx.snuff("ren", "abbot", d=2.6, name="Black Flame: Snuffing Hand")
    fx.sfx("water_splash_big", 0.9)
    fx.sfx("low_boom", 0.7)
    fx.mv("novice", "dissolve", 2.4)
    fx.cur += 1.0
    fx.say("Abbot", "broken", "Forgive an old man, child. For not asking.", hold=True, circle=0)
    fx.say("Narrator", "heavy", "The novice smiled, the way he had in the Hall, with his finger to his lips. Then he was a puddle. Then he was nothing at all.", hold=True, circle=0)
    fx.end(0.3)

    # ═══ The vote, amended ═══
    cast = {"ren": C(860, look="ren_demon", weapon="broom"), "abbot": C(1180, look="kongjian", face=-1, pose="kneel"),
            "patriarch": C(560, look="crane"), "heilang": C(1700, look="heilang", weapon="spear", face=-1), "yehua": C(300, look="yehua", weapon="sword")}
    sc = Talk("amended", CONC("night", votes=V_PEACE, crate=True), cast, music=("lament", 0.44), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "The Code, article sixty. A vote that was bought is no vote. I wrote that one as well. I'd forgotten why.", shot="mcu")
    sc.L("Abbot", "quiet", "Shaolin votes peace. And Shaolin will pay for forty sacks of salt. Every grain.", shot="mcu")
    sc.beat(4.6, "insert", what="vote_final")
    sc.L("Ren", "cold", "Elder Ye. Hei Lang. Come in. There's room.", shot="cu")
    sc.act("heilang", "sit")
    sc.L("HeiLang", "smug", "A crate. For the Free Roads. In the founders' hall. Successor, it's the most beautiful chair I've ever seen.", shot="mcu")
    sc.L("YeHua", "quiet", "Three hundred years, the Hidden Flame waited outside this hall.", shot="mcu")
    sc.L("Ren", "cold", "Nobody waits outside this table, Elder.", shot="cu")
    sc.sys("MAIN QUEST · ONE MURIM", ["Demonic: 1 / 1", "Unorthodox: 1 / 1 (tenth chair: a crate)", "Orthodox: 5 / 9 — Edict suspended, 100 days"], d=6.2, theme=DM)
    sc.L("SystemDemon", "calm", "Quest progress. Orthodox, five of nine. The Edict is suspended for one hundred days. Nobody died. That has never happened in this room.", shot="wide")
    sc.end(0.4)

    # ═══ The respected enemy ═══
    cast = {"mei": C(1180, look="meiruyi", weapon="sword", face=-1), "ren": C(760, look="ren_demon", weapon="broom")}
    sc = Talk("mei_after", CONC("night", votes=V_PEACE, crate=True), cast, music=("lament", 0.42), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("MeiRuyi", "cold", "A hundred days, Keeper. Mount Hua will be watching every one of them. Not as your friend.", shot="mcu")
    sc.L("Ren", "cold", "As what?", shot="cu")
    sc.L("MeiRuyi", "quiet", "As the sword that comes for you fairly, if you ever stop sweeping feet. Somebody ought to. Better me than the sea.", shot="mcu", react=True)
    sc.end(0.3)

    cast = {"abbot": C(1100, look="kongjian", face=-1), "ren": C(760, look="ren_demon", weapon="broom")}
    sc = Talk("abbot_after", CONC("night", votes=V_PEACE, crate=True), cast, music=("lament", 0.44), amb="night_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("Abbot", "quiet", "I'll walk to the island temple, Keeper. On foot, the long way round, by the shore. I owe a boy the walk he never finished.", shot="mcu")
    sc.act("abbot", "beads")
    sc.sfx("bead_click", 0.6)
    sc.L("Abbot", "quiet", "Eight. Nine. Ten.", shot="cu")
    sc.L("Narrator", "warm", "For the first time, he counted to ten. Then he put the beads away, and his hem was dry.", shot="ren")
    sc.end(0.4)

    # ═══ Home ═══
    cast = {"jun": C(320, s=0.9), "lan": C(560, weapon="sword"), "ren": C(820, look="ren_demon", weapon="broom"), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("home", YARD("morning"), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Feng", "posh", "My father voted peace in front of nine sects. Then he came home and apologised to the wall.", shot="mcu")
    sc.L("Jun", "proud", "I've built a tenth chair for the ducks. Out of a crate. It's a tradition now.", shot="mcu")
    sc.L("Lan", "warm", "Brat. You got a chair, a crate, and a hundred days. Sit down for one of them.", shot="mcu")
    sc.L("Narrator", "warm", "Nineteen years of her life, for one black drop. She'd never told me. In the first life, she'd never had the chance. In this one, she'd had fifteen years, and chose to teach me to sweep.", shot="ren")
    sc.end(0.4)

    # ═══ CLIFFHANGER — Heaven's Audit ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "registrar": C(1260, look="registrar", face=-1), "lan": C(440, weapon="sword")}
    sc = Talk("cliff", YARD("night"), cast, music=("cliff", 0.48), amb="night_calm", lead=1.2, narr=("ren", "wide"))
    sc.sfx("bell_far", 0.7)
    sc.L("Registrar", "cold", "Keeper. Congratulations on the vote. It was very moving. Heaven was moved too. In its own way.", shot="mcu")
    sc.L("Registrar", "cold", "A lamp Heaven cannot see is not a crime. But Heaven requires witnesses before it corrects its Ledger. Tonight, nine sects watched you burn the black flame.", shot="mcu", react=True)
    sc.beat(5.0, "insert", what="audit_notice")
    sc.L("Ren", "quiet", "They'll scrape me.", shot="cu")
    sc.L("Registrar", "quiet", "The same way it was done to him. Thirty days. I'm sorry. I am, a little. You fought fairly in my presence once.", shot="mcu")
    sc.L("Lan", "furious", "Over my dead body.", shot="mcu")
    sc.L("Registrar", "cold", "Heaven has noted the offer.", shot="mcu", react=True)
    sc.sfx("low_boom", 0.8)
    sc.sys("NEW QUEST · HEAVEN'S AUDIT", ["Your entry is under review.", "Time: 30 days.", "Failure: your name is scraped."], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "New quest. Heaven's Audit. Thirty days. Failure condition. You become a man nobody remembers. Like the last operator.", shot="wide")
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1)},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "I lost the vote, Keeper. I never wanted the vote.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "I wanted the audience.", shot="mcu")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "Heaven's Audit"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "A chair, a crate, and a hundred days of peace. And thirty days before Heaven forgets me.", shot="wide")
    sc.L("Narrator", "warm", "Next time, Heaven's Audit. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep12")
