#!/usr/bin/env python3
"""Episode 13 — "Heaven's Audit" — the director script.

    python3 tools/ep13.py && python3 tools/make_audio.py tools/cues/ep13.json

Story spine (the One Murim road, third step: Heaven checks its books):
  hook      the Court of the Ledger; a gold brush over BAI REN. Heaven's Scrapers come early for the "pre-audit inventory";
            whatever their brushes touch goes pale (skirmish). Jun forgets Ren — for one second.
  setup     the Registrar's rules: thirty days, nine witnesses signing in Heaven's ink, each witness's own entry read.
            The world forgets Ren a little every day; Lan cannot (she's in the Ledger as his creditor).
            The Demon: books have margins, and Heaven never reads its margins (plant; the price is his lamp).
  hunt      Mei Ruyi (dangerous AND merciful) · Hei Lang (signs twice: unorthodox counts half) · Ye Hua (TWIST: she was
            Ye Qing, Emei's dead heir) · Qiao Bai (the sea reads him the witness list at night — a leak) ·
            Song Lian of Wudang, the Pure Sword, comes to arrest the witnesses (medium fight) — into the duck pond ·
            Feng signs for Iron Crane when his father won't · the Abbot on the shore road (the Registrar's cuffs are wet).
  wordless  the Heavenly Demon, in the Hall at night, trims his own wick so it lasts, covers the sleeping Keeper, fades.
  midpoint  Yin Yu, half-forgotten (Gao throws away blunt tools), sells one truth: watch the Registrar's ink DRY.
            Gold turns sea-green. Witnesses signed in Tide ink are scraped WITH the name they vouch for. The scraped go to
            the sea — the novice, the drowned monks. Gao never wanted the vote: he wanted the audience. All nine.
  act 3     Ren burns the list; the witnesses come anyway (no un-signing, no refunds). The Patriarch and Jun sign: eight.
            Lan can't (a creditor can't witness her own debt). The Registrar: scraped himself, forty years; Gao promised
            his name back. "Within thirty days" — the audit is TONIGHT (fight). Song Lian returns as a HOSTILE witness: nine.
  finale    the Court. Auditor Heng Yue (respected enemy, fair): trial by lamp — she tries to snuff it; Ren uses amber only.
            Gao's claim: ink is a contract. The sea comes up through the clouds (fight). Gao himself waits Ren out (fight).
            The Demon: "The margin." Ren writes his own name in the margin with the Demon's light, and ten names under it.
            Heaven doesn't read its margins: the sea can't claim them. PASSED (provisional). The Registrar fades.
  cliff     the Demon's lamp is an ember. Jun: "Who's the lady with the sword?" — HU LAN, ARREARS, COLLECTION BEGUN.
            NEW QUEST · THE DEBT. Gao: "I always collect, Keeper. Just not from whom you expect."
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402
from director import C, EP, F, QI, Fight, Scene, Talk  # noqa: E402

D.setup("ep13")
D.KEYS.update({"GaoTide": "gao", "Patriarch": "patriarch", "Cultist": "drowned", "Demon": "demon", "YeHua": "yehua",
               "HeiLang": "heilang", "QiaoBai": "qiao", "Abbot": "abbot", "MeiRuyi": "mei", "NangongAo": "ao",
               "Registrar": "registrar", "Auditor": "auditor", "SongLian": "song", "Scraper": "scraper", "YinYu": "yinyu"})
QI.update({"gao": "#5fd6e8", "patriarch": "#eef2fa", "drowned": "#3fb8a8", "drowned2": "#3fb8a8", "demon": "#ff2a4a",
           "yehua": "#d03a5a", "heilang": "#e0a040", "qiao": "#7ab0ea", "abbot": "#5fd6e8", "mei": "#f08aa8", "ao": "#e0b050",
           "registrar": "#3fb8a8", "auditor": "#ffe8a0", "song": "#9fe0e0", "scraper": "#f4f0e8", "scraper2": "#f4f0e8", "yinyu": "#b07cff"})

YARD = lambda tod, **kw: {"kind": "moonwell", "view": "yard", "tod": tod, **kw}  # noqa: E731
HALL = lambda **kw: {"kind": "moonwell", "view": "hall", "tod": "night", **kw}  # noqa: E731
CONC = lambda tod="day", **kw: {"kind": "conclave", "view": "hall", "tod": tod, **kw}  # noqa: E731
ROAD = lambda tod="dusk": {"kind": "conclave", "view": "road", "tod": tod}  # noqa: E731
SHORE = lambda tod="morning", **kw: {"kind": "lowtide", "view": "flats", "tod": tod, **kw}  # noqa: E731
SANCT = {"kind": "seat", "view": "sanctuary", "tod": "night", "lit": 1}
COURT = lambda **kw: {"kind": "heaven", "view": "court", "tod": "day", **kw}  # noqa: E731
STACKS = {"kind": "heaven", "view": "stacks", "tod": "night"}
P_AMBER = "#ffd08a"
P_BLACK = "#ff2a4a"
P_SEA = "#5fd6e8"
P_ERASE = "#f4f0e8"
P_HEAVEN = "#ffe8a0"
DM = "demon"
V_PEACE = "WWWWPPPPP"


def episode():
    # ═══ COLD OPEN — the Court of the Ledger ═══
    sc = Talk("hook_ledger", COURT(brush=True), {}, music=("mystery", 0.46), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("Narrator", "cold", "Above the clouds there's a court with no doors, and a book with every name in the world in it. Mine was on a page near the middle. Under review.", shot="wide")
    sc.beat(4.4, "insert", what="ledger_entry")
    sc.L("Narrator", "heavy", "Heaven doesn't kill you. It's far too tidy for that. It just makes sure you were never there.", shot="wide")
    sc.end(0.1)

    cast = {"ren": C(900, look="ren_demon", weapon="broom"), "lan": C(520, weapon="sword"), "jun": C(260, s=0.9)}
    sc = Talk("hook_yard", YARD("night"), cast, music=("tension", 0.46), amb="night_calm", lead=0.6, narr=("ren", "wide"))
    sc.sys("HEAVEN'S AUDIT", ["Day 1 of 30.", "Pre-audit inventory: begun.", "Clerks on the roof: 2"], d=4.6, theme=DM)
    sc.L("SystemDemon", "calm", "Successor. Two of Heaven's clerks on the roof. They brought brushes, not swords. I'd rather they'd brought swords.", shot="wide")
    sc.L("Jun", "fast", "Why are they wearing plates on their faces?", shot="mcu")
    sc.L("Lan", "shout", "Jun, inside! Brat, don't let them touch you!", shot="mcu")
    sc.end(0.1)

    # ── FIGHT 1 (skirmish): Heaven's Scrapers ──
    fx = Fight("hook_fight", YARD("night"),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "scraper": C(1240, look="scraper", weapon="spear", face=-1),
                "lan": C(420, weapon="sword", face=1), "scraper2": C(1560, look="scraper", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.2)
    fx.say("Scraper", "cold", "Inventory. One Keeper. Unregistered. Remove.", hold=False)
    fx.attack("scraper", "ren", "thrust", "block", d=0.4, push=140, color=P_ERASE, name="Ledger Brush: Strike Through")
    fx.trade("ren", "scraper", n=6, d=0.26)
    fx.phase("ren", "scraper", 7, seed=1301, aerial=False)
    fx.attack("lan", "scraper2", "swing", "block", d=0.38, push=120, close=True, color="#ff6a5a")
    fx.phase("lan", "scraper2", 6, seed=1302, waves=False, aerial=False)
    fx.say("Ren", "cold", "Whatever that brush touches goes pale. The fence. The lantern. Master, don't let it touch you!", hold=False)
    fx.phase("scraper", "ren", 7, seed=1303, aerial=False)
    fx.say("Lan", "firm", "I've been touched by worse than stationery.", hold=False)
    fx.phase("scraper2", "lan", 5, seed=1304, waves=False, aerial=False)
    fx.phase("scraper", "ren", 6, seed=1305, aerial=False)
    fx.attack("ren", "scraper", "sweep", "fall", d=0.5, push=110, power=1.8, color=P_AMBER, name="Broom Form: Sweeping")
    fx.attack("lan", "scraper2", "swing", "fall", d=0.45, push=160, power=2.2, color="#ff6a5a", name="Red Kite: First Light")
    fx.mv("scraper", "dissolve", 1.2)
    fx.mv("scraper2", "dissolve", 1.2)
    fx.sfx("paper_burn", 0.6)
    fx.cur += 1.0
    fx.guard(0.4)
    fx.say("Narrator", "cold", "They didn't bleed. They folded, like paper, and were gone. But one of them had brushed Jun's sleeve on the way down.", hold=True, circle=0)
    fx.end(0.1)

    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "jun": C(1120, s=0.9, face=-1), "lan": C(440, weapon="sword")}
    sc = Talk("hook_after", YARD("night"), cast, music=("lament", 0.44), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Jun", "quiet", "Sorry. Who are you?", shot="cu")
    sc.beat(2.2, "cu", who="ren")
    sc.L("Jun", "sheepish", "Oh. Ren. Ren! Sorry. It was only for a second. Like a word on the tip of your tongue.", shot="mcu")
    sc.L("Narrator", "heavy", "Jun had known me for years. For one second, he didn't. That was the first day of Heaven's audit.", shot="ren")
    sc.end(0.3)

    # ═══ TITLE ═══
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 13 · Heaven's Audit"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ═══ The rules ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "registrar": C(1220, look="registrar", face=-1), "lan": C(440, weapon="sword")}
    sc = Talk("audit_rules", YARD("morning"), cast, music=("system", 0.4), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "The Registrar came the next morning, up the front stairs, which was new. He used to arrive from nowhere.", shot="wide")
    sc.L("Registrar", "cold", "Keeper. My condolences, in advance. Procedure first. Within thirty days, the Court of the Ledger will audit your entry.", shot="mcu")
    sc.L("Registrar", "cold", "Until then, the pre-audit. Every day, the world forgets you a little. Heaven likes to know how much you weigh before it lifts you out.", shot="mcu", react=True)
    sc.L("Ren", "cold", "How do I pass?", shot="cu")
    sc.L("Registrar", "cold", "Witnesses. Nine. Living, registered, signing under their own names in Heaven's ink. And each witness's own entry is opened and read. Few people enjoy being read.", shot="mcu")
    sc.act("registrar", "ledger")
    sc.L("Registrar", "quiet", "Who will you ask? I'll need the names. For the paperwork.", shot="cu")
    sc.L("Lan", "firm", "Why are you helping him?", shot="mcu")
    sc.L("Registrar", "cold", "I'm not. I'm helping procedure. Heaven loves a fair hearing. It loves it so much, it almost never holds one.", shot="mcu", react=True)
    sc.sys("HEAVEN'S AUDIT", ["Day 2 of 30.", "Witnesses: 0 / 9", "Forgotten by: a little"], d=5.0, theme=DM)
    sc.L("SystemDemon", "calm", "Witnesses, zero of nine. Forgotten by, a little. I'm not fond of the word little, Successor.", shot="wide")
    sc.L("Narrator", "cold", "He wrote my answers down in gold ink. It glittered on the page. I didn't stay to watch it dry.", shot="ren")
    sc.end(0.4)

    # ═══ Forgetting ═══
    cast = {"jun": C(320, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, look="ren_demon", weapon="broom", face=-1), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("forgetting", YARD("morning"), cast, music=("family", 0.42), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Feng", "posh", "Keeper. Ah. Bai. Something. Forgive me, it was right there.", shot="mcu")
    sc.L("Jun", "proud", "I've written it on my hand. Look. Ren. If I forget you, I'll read my hand. If I forget how to read, we're all in trouble.", shot="mcu")
    sc.beat(4.4, "insert", what="fading_roster")
    sc.L("Narrator", "cold", "On the gate, my name on Moonwell's roster had gone the colour of weak tea. Hers hadn't moved at all.", shot="ren")
    sc.L("Ren", "quiet", "Master. You haven't forgotten anything.", shot="cu")
    sc.L("Lan", "firm", "I'm in that Ledger as your debt, brat. Nineteen years of it. Heaven doesn't let a creditor forget what she's owed.", shot="mcu", react=True)
    sc.L("Lan", "quiet", "It's the only nice thing I've ever heard about owing Heaven anything.", shot="mcu")
    sc.end(0.4)

    # ═══ The Demon: margins ═══
    sc = Talk("demon_margin", HALL(), {"ren": C(900, look="ren_demon", weapon="broom")}, music=("mystery", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That night, I asked the only man in the Murim who'd already been scraped.", shot="wide")
    sc.beat(3.2, "insert", what="nameless_lamp")
    sc.L("Demon", "whisper", "Nine witnesses signed me out of the Ledger, Successor. Witnesses can't sign anybody back in. They only watch.", shot="wide")
    sc.L("Ren", "cold", "Then the audit can't be passed.", shot="cu")
    sc.L("Demon", "calm", "Every audit can be passed. A Ledger is a book. Books have margins. And Heaven never reads its margins. It hasn't the patience.", shot="wide")
    sc.L("Ren", "quiet", "What goes in the margin?", shot="cu")
    sc.L("Demon", "whisper", "Your own name, in your own hand, in ink Heaven can't see. You know whose ink that is.", shot="wide")
    sc.L("Ren", "hard", "Yours. Your lamp's already burning lower.", shot="cu")
    sc.L("Demon", "calm", "Then don't waste it. Find your nine. Keep the margin for when the book shuts on your fingers.", shot="wide")
    sc.end(0.4)

    # ═══ The smart villain — proper ink ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "gao": C(1300, look="tidelord", face=-1)}
    sc = Talk("gao_visit", SHORE("night", tide=0.3), cast, music=("villain", 0.46), amb="night_calm", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bubble", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "velvet", "Keeper. An audit. How exciting. I always attend the hearings. I'm told I'm very good company.", shot="mcu")
    sc.L("Ren", "cold", "You're not on my list.", shot="cu")
    sc.L("GaoTide", "velvet", "Nobody puts me on lists, Keeper. Lists are for things that run out. A word of advice, free. When your witnesses sign, make sure they use proper ink. Heaven's ink. Nothing cheap.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Why would you care what they sign with?", shot="cu")
    sc.L("GaoTide", "whisper", "I'm sentimental about paperwork. Bring heavy witnesses, Keeper. Good names. The sea has been on a diet.", shot="cu")
    sc.L("Narrator", "cold", "He never lied. That's what I kept forgetting. He told me exactly what he'd do, and I filed it under threats.", shot="ren")
    sc.end(0.4)

    # ═══ Witness one: the Sword Saint ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "mei": C(1180, look="meiruyi", weapon="sword", face=-1), "registrar": C(1620, look="registrar", face=-1)}
    sc = Talk("witness_mei", CONC("day", votes=V_PEACE, crate=True), cast, music=("tension", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "I started with the hardest one. Mount Hua. She'd promised to watch every one of my hundred days. Not as my friend.", shot="wide")
    sc.L("MeiRuyi", "cold", "Keeper. You want me to stand in Heaven and say you're harmless.", shot="mcu")
    sc.L("Ren", "cold", "No. I want you to say what you saw.", shot="cu")
    sc.L("MeiRuyi", "cold", "Then I'll say you're dangerous. And that you spared me, when you didn't have to. Both are true. Heaven can choose.", shot="mcu", react=True)
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["1 / 9", "Mei Ruyi, Mount Hua", "Testimony: hostile, but honest"], d=4.6, theme=DM)
    sc.L("Registrar", "cold", "Witness noted. Mei Ruyi. Thank you.", shot="mcu")
    sc.L("MeiRuyi", "cold", "Who invited him?", shot="mcu")
    sc.L("Ren", "quiet", "Nobody. He just keeps arriving. Right after.", shot="cu")
    sc.end(0.4)

    # ═══ Witness two: the Free Roads ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "heilang": C(1140, look="heilang", weapon="spear", face=-1), "registrar": C(1560, look="registrar", face=-1)}
    sc = Talk("witness_heilang", ROAD("dusk"), cast, music=("journey", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("HeiLang", "smug", "Testimony! Fresh today! Two taels a sentence, three if you want me to cry!", shot="mcu")
    sc.L("Ren", "cold", "I need you to sign. In Heaven's ink.", shot="cu")
    sc.L("HeiLang", "smug", "For the Successor? Free. That's twice now. People will think I've gone soft.", shot="mcu", react=True)
    sc.L("Registrar", "cold", "A note of procedure. Unorthodox testimony counts as half a witness.", shot="mcu")
    sc.L("HeiLang", "furious", "Half? Half! Give me that brush. I'll sign twice. Half and half is one, Registrar. I sell abacuses too.", shot="mcu")
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["2 / 9", "Hei Lang, the Free Roads", "(signed twice. accepted.)"], d=4.6, theme=DM)
    sc.L("Narrator", "warm", "The Registrar accepted it. I think it was the only joke Heaven has ever allowed.", shot="ren")
    sc.end(0.4)

    # ═══ Witness three: the Hidden Flame — and a dead heir ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "yehua": C(1180, look="yehua", weapon="sword", face=-1)}
    sc = Talk("witness_yehua", SANCT, cast, music=("mystery", 0.44), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("YeHua", "cold", "I'll sign, Successor. Gladly. But Heaven doesn't read red ink. A demonic witness is no witness.", shot="mcu")
    sc.L("Ren", "quiet", "Then I'm one short already.", shot="cu")
    sc.L("YeHua", "quiet", "Not yet. I have a registered name, Successor. I had one, before the Hidden Flame.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "What name?", shot="cu")
    sc.L("YeHua", "heavy", "Ye Qing. Heir of Emei. Forty years ago, I walked out of Emei for a man with a black flame. Emei held my funeral the next morning.", shot="cu")
    sc.beat(4.6, "insert", what="emei_record")
    sc.L("YeHua", "cold", "Emei voted for war. If I sign under that name, Emei learns its dead heir is alive and keeps demonic company. Good. They never let me finish an argument.", shot="mcu")
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["3 / 9", "Ye Qing, of Emei (deceased?)", "Ye Hua, of the Hidden Flame"], d=4.6, theme=DM)
    sc.L("Narrator", "cold", "Three people in the Murim knew Ye Qing was alive that afternoon. Her. Me. And whoever had sold Heaven its ink.", shot="ren")
    sc.end(0.4)

    # ═══ Witness four: Qiao Bai — the roll call ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "qiao": C(1180, look="qiao", weapon="spear", face=-1)}
    sc = Talk("witness_qiao", YARD("night"), cast, music=("mystery", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("QiaoBai", "quiet", "Give me the brush, Ren. My father's chair voted peace. My name can go with it.", shot="mcu")
    sc.sfx("jade_chime", 0.6)
    sc.L("QiaoBai", "quiet", "I still don't sleep. When I try, the sea reads me a list. Names, slowly. Like a teacher at roll call.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Whose names?", shot="cu")
    sc.L("QiaoBai", "heavy", "Mei Ruyi. Hei Lang. Ye Qing. I don't know any Ye Qing.", shot="cu")
    sc.L("Narrator", "cold", "Ye Qing had been a dead woman until that afternoon. Somebody was reading my witnesses to the sea, in order, every night.", shot="ren")
    sc.sys("WITNESSES", ["4 / 9", "Qiao Bai, Azure Tide", "Leak: somebody reads the list aloud"], d=4.6, theme=DM)
    sc.end(0.4)

    # ═══ The war sects answer ═══
    cast = {"song": C(780, look="songlian", weapon="sword"), "ao": C(1200, look="nangong_lord", face=-1)}
    sc = Talk("nangong_warrant", CONC("night", votes=V_PEACE, crate=True), cast, music=("villain_light", 0.44), amb="interior_dusk", lead=1.0, narr=("wide",))
    sc.L("NangongAo", "cold", "Song Lian. The Keeper is collecting witnesses. Nine names. Every one of them, Heaven will open and read.", shot="mcu")
    sc.L("SongLian", "proud", "Then let me collect them first, Lord Nangong. In irons.", shot="mcu")
    sc.L("NangongAo", "cold", "Wudang, Emei and Kunlun have signed the warrant. A witness for a demon is an accomplice. Arrest whoever he asks. Start with the weakest.", shot="mcu", react=True)
    sc.L("SongLian", "smug", "And the Keeper himself? What's his name again?", shot="mcu")
    sc.L("NangongAo", "heavy", "It doesn't matter. By the end of the month, nobody will be able to tell you.", shot="cu")
    sc.L("Narrator", "cold", "The four sects who'd voted for war didn't need to win the audit. They only needed my witnesses too frightened to climb the stair.", shot="wide")
    sc.end(0.4)

    # ═══ The Pure Sword of Wudang ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "song": C(1260, look="songlian", weapon="sword", face=-1),
            "jun": C(280, s=0.9), "lan": C(520, weapon="sword")}
    sc = Talk("song_arrives", YARD("day", ducks=True), cast, music=("villain_light", 0.44), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.sfx("footsteps", 0.6)
    sc.L("SongLian", "proud", "Song Lian. The Pure Sword of Wudang. By warrant of the four sects, a witness for a demon is an accomplice. I'm here to arrest your witnesses. Starting with that one.", shot="mcu")
    sc.L("Jun", "fast", "Me? I haven't signed anything. I can't even spell accomplice.", shot="mcu")
    sc.L("SongLian", "smug", "Keeper. Bai. Um. Whatever your name is. Kneel down, and I'll only arrest half of them.", shot="mcu", react=True)
    sc.L("Lan", "firm", "He forgot your name halfway through threatening you, brat. Heaven's doing half the work.", shot="mcu")
    sc.L("Ren", "cold", "Put your sword away, Young Master. There are ducks.", shot="cu")
    sc.L("SongLian", "furious", "Wudang does not fear ducks!", shot="mcu")
    sc.end(0.2)

    # ── FIGHT 2 (medium): Song Lian ──
    fx = Fight("fight_song", YARD("day", ducks=True),
               {"ren": C(640, look="ren_demon", weapon="broom", face=1), "song": C(1260, look="songlian", weapon="sword", face=-1)},
               music=("battle", 0.6), amb="mountain_wind", lead=0.3)
    fx.attack("song", "ren", "thrust", "block", d=0.42, push=160, power=1.8, color="#9fe0e0", name="Wudang Sword: Seven Stars")
    fx.trade("song", "ren", n=8, d=0.26)
    fx.phase("song", "ren", 12, seed=1311)
    fx.say("SongLian", "proud", "Seven stars! Seven perfect cuts! Wudang has practised this form for six hundred years!", hold=False)
    fx.phase("ren", "song", 12, seed=1312)
    fx.say("Ren", "cold", "Then it's had six hundred years to get predictable.", hold=False)
    fx.phase("song", "ren", 10, seed=1313)
    fx.wave("song", "ren", "dodge", name="Wudang Sword: Taiji Circle", charge=0.6, travel=0.4, power=1.8, color="#9fe0e0")
    fx.sys("OPPONENT", ["Song Lian, Wudang (orthodox)", "Form: flawless", "Ducks: not accounted for"], d=4.4, theme=DM)
    fx.say("SystemDemon", "calm", "His form is perfect, Successor. He has never once fought in a yard with ducks in it.", hold=True)
    fx.phase("ren", "song", 12, seed=1314)
    fx.say("SongLian", "furious", "Demon! Whatever your name is! Stand still!", hold=False)
    fx.phase("song", "ren", 10, seed=1315)
    fx.attack("song", "ren", "swing", "fall", d=0.5, push=150, power=2.2, color="#9fe0e0")
    fx.guard(0.6)
    fx.cur = fx.say("Narrator", "cold", "He was good. Wudang's best don't lose to tricks. They lose to yards they've never swept.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "song", 12, seed=1316)
    fx.say("Jun", "shout", "Not near the pond! Dumpling's nesting!", hold=False)
    fx.phase("song", "ren", 10, seed=1317)
    fx.say("SongLian", "smug", "Running out of yard, Keeper?", hold=False)
    fx.lock("song", "ren", d=1.6)
    fx.phase("ren", "song", 10, seed=1318)
    fx.say("Ren", "cold", "No. You're running out of yard.", hold=False)
    fx.phase("song", "ren", 8, seed=1319)
    fx.attack("ren", "song", "sweep", "hit", d=0.45, push=120, power=1.8, color=P_AMBER, name="Broom Form: Dustpan")
    t = fx.cur
    fx.mv("ren", "dash", 0.3, x1=fx.pos["song"] - 120)
    fx.fx("dash", t, fx.pos["ren"], dir=1, c=P_AMBER)
    fx.sfx("whoosh", 0.7, at=t)
    fx.cur = t + 0.4
    fx.attack("ren", "song", "sweep", "fall", d=0.45, push=200, power=2.0, color=P_AMBER, name="Broom Form: Clearing the Step")
    t = fx.cur
    fx.mv("song", "slide", 0.6, at=t, x1=1660)
    fx.fx("splash", t + 0.5, 1660, y=-100, c="#9fdcff")
    fx.sfx("water_splash_big", 0.8, at=t + 0.5)
    fx.sfx("quack", 0.9, at=t + 0.9)
    fx.cur = t + 1.3
    fx.sfx("crowd_laugh", 0.5)
    fx.say("Narrator", "warm", "The Pure Sword of Wudang went into the duck pond. The ducks, who had lived there first, sat on him.", hold=True, circle=0)
    fx.say("Jun", "proud", "Tickets! Wudang's finest, under new management!", hold=True, circle=0)
    fx.end(0.2)

    cast = {"song": C(1660, look="songlian", weapon="sword", face=-1, pose="sit"), "jun": C(1200, s=0.9, face=1), "ren": C(800, look="ren_demon", weapon="broom")}
    sc = Talk("song_after", YARD("day", ducks=True), cast, music=("family", 0.42), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.sfx("quack", 0.8)
    sc.L("SongLian", "furious", "Wudang will remember this!", shot="mcu")
    sc.L("Jun", "fast", "Will they remember you, though? Everybody's forgetting everybody this month.", shot="mcu")
    sc.L("SongLian", "quiet", "That's. Actually. A fair question.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "He left dripping, and thinking. I didn't know yet that he'd be back. Or why.", shot="ren")
    sc.end(0.4)

    # ═══ Witness five: Iron Crane's heir ═══
    cast = {"patriarch": C(1180, look="crane", face=-1), "ren": C(760, look="ren_demon", weapon="broom"), "feng": C(420, look="feng", weapon="sword")}
    sc = Talk("witness_feng", YARD("dusk"), cast, music=("family", 0.42), amb="mountain_wind", lead=1.0, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "No, Keeper. Iron Crane voted peace at the Conclave. That was all the courage it had this year. I've spent it.", shot="mcu")
    sc.L("Feng", "posh", "Father. Then I'll sign. Feng Tai, heir of Iron Crane. I'm registered. I checked. Twice.", shot="mcu")
    sc.L("Patriarch", "heavy", "If they read your entry, they'll find every lesson you ever skipped.", shot="mcu", react=True)
    sc.L("Feng", "posh", "Then Heaven will learn I'm a better swordsman than student. It's only fair. You did.", shot="mcu")
    sc.L("Patriarch", "quiet", "Sign neatly.", shot="cu")
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["5 / 9", "Feng Tai, Iron Crane (heir)", "Patriarch: undecided"], d=4.6, theme=DM)
    sc.end(0.4)

    # ═══ Witness six: the Abbot on the shore road ═══
    cast = {"abbot": C(1160, look="kongjian", face=-1), "ren": C(760, look="ren_demon", weapon="broom"), "registrar": C(1560, look="registrar", face=-1)}
    sc = Talk("witness_abbot", SHORE("morning", tide=0.15), cast, music=("lament", 0.4), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "The Abbot was on the shore road, walking to the island temple the long way round. His hem was dry.", shot="wide")
    sc.L("Abbot", "warm", "Keeper. You've come a long way to borrow a name with nine bad days in it.", shot="mcu")
    sc.L("Ren", "quiet", "Ten. You finished.", shot="cu")
    sc.act("abbot", "beads")
    sc.sfx("bead_click", 0.6)
    sc.L("Abbot", "warm", "So I did. Give me the brush. If Heaven reads my entry, it will find the nine days I prayed to the sea. Let it read them. I did.", shot="mcu", react=True)
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["6 / 9", "Kong Jian, Shaolin", "Entry: nine bad days, one good one"], d=4.6, theme=DM)
    sc.L("Registrar", "cold", "Witness noted. Kong Jian.", shot="mcu")
    sc.L("Abbot", "quiet", "Registrar. You've walked the flats this morning. Your cuffs are wet.", shot="mcu")
    sc.L("Registrar", "cold", "The tide was in when I came, Abbot. Heaven keeps odd hours.", shot="mcu", react=True)
    sc.end(0.4)

    # ═══ The north stairs — her lamp ═══
    cast = {"lan": C(760, weapon="sword", pose="sit"), "ren": C(1060, look="ren_demon", pose="sit", face=-1)}
    sc = Talk("lan_stairs", {"kind": "moonwell", "view": "stairs", "tod": "night"}, cast, music=("family", 0.42), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "That night my master sat on the north stairs with her lamp in her lap. She never takes it off the shelf.", shot="wide")
    sc.beat(3.4, "insert", what="two_flames")
    sc.L("Lan", "quiet", "Look, brat. It's lower. Since the audit began. A finger's width a night.", shot="mcu")
    sc.L("Ren", "quiet", "Mine isn't.", shot="cu")
    sc.L("Lan", "quiet", "Heaven reads both sides of a ledger. What you're owed. And who paid for you.", shot="mcu", react=True)
    sc.L("Ren", "hard", "Then I'll pay it back.", shot="cu")
    sc.L("Lan", "warm", "You can't pay my debts, brat. You can barely pay for buns. Go to sleep. Sweep tomorrow. Find me three more fools.", shot="mcu")
    sc.end(0.4)

    # ═══ WORDLESS — the Demon trims his own wick ═══
    cast = {"ren": C(560, look="ren_demon", pose="sit"), "demon": C(1300, look="tianmo", face=-1, ghost=0.85)}
    sc = Talk("wordless", HALL(), cast, music=("lament", 0.55), amb="interior_dusk", lead=0.0)
    sc.beat(3.4, "wide")
    sc.act("demon", "walk", x=1080)
    sc.beat(3.2, "mcu", who="demon")
    sc.act("demon", "reach")
    sc.beat(3.4, "insert", what="nameless_lamp")
    sc.act("demon", "turn")
    sc.beat(2.8, "cu", who="ren")
    sc.act("demon", "walk", x=760)
    sc.beat(3.0, "two", who="ren", other="demon")
    sc.act("demon", "ruffle")
    sc.beat(3.0, "mcu", who="demon")
    sc.act("demon", "smile")
    sc.beat(2.4, "cu", who="demon")
    sc.act("demon", "dissolve")
    sc.beat(3.6, "wide")
    sc.end(0.4)

    # ═══ Day fourteen ═══
    cast = {"jun": C(320, s=0.9), "lan": C(600, weapon="sword"), "ren": C(900, look="ren_demon", weapon="broom", face=-1)}
    sc = Talk("forgetting2", YARD("morning"), cast, music=("lament", 0.42), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.sys("HEAVEN'S AUDIT", ["Day 14 of 30.", "Witnesses: 6 / 9", "Forgotten by: most of the market"], d=5.0, theme=DM)
    sc.L("Narrator", "cold", "By the fourteenth day, the market had forgotten me. Shopkeepers sold me the same bun twice, and charged me as a stranger.", shot="wide")
    sc.L("Jun", "quiet", "Ren. This morning I fed your bowl to the ducks. I couldn't remember who it was for. I'm sorry.", shot="mcu")
    sc.L("Lan", "furious", "Jun. Read your hand.", shot="mcu")
    sc.L("Jun", "quiet", "I did. It says Ren. I didn't know what it meant until lunch.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "Three more witnesses. Sixteen days.", shot="cu")
    sc.L("Lan", "firm", "Then go. I'll stand at the gate and tell everybody who you are. Loudly. With the sword out.", shot="mcu")
    sc.end(0.4)

    # ═══ MIDPOINT — Yin Yu and the ink ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "lan": C(440, weapon="sword"), "yinyu": C(1260, look="yinyu", face=-1, ghost=0.9)}
    sc = Talk("yinyu_ink", YARD("night"), cast, music=("mystery", 0.46), amb="night_calm", lead=1.0, narr=("wide", "ren"))
    sc.sfx("wind", 0.5)
    sc.L("Narrator", "cold", "On the sixteenth night, someone sat on Moonwell's wall who should have been in a cell. Or a river.", shot="wide")
    sc.L("YinYu", "quiet", "Keeper. Don't call the guards. They wouldn't remember why they'd come.", shot="mcu")
    sc.L("Lan", "furious", "Yin Yu. You sold us to the Tide.", shot="mcu")
    sc.L("YinYu", "quiet", "I did. And the Tide's done with me. Gao throws his tools into the sea when they're blunt. My own mother walked past me this morning.", shot="mcu", react=True)
    sc.L("Ren", "cold", "What do you want?", shot="cu")
    sc.L("YinYu", "heavy", "To be remembered. By anybody. I'll pay for it with one true thing. Watch the Registrar's ink, Keeper. Not when he writes. When it dries.", shot="cu")
    sc.beat(5.4, "insert", what="green_ink")
    sc.L("Narrator", "cold", "Heaven's ink is gold. His dried the colour of the sea. I'd seen it a dozen times. I'd never once stayed to watch.", shot="ren")
    sc.L("YinYu", "heavy", "Every witness who signs in that ink is bound to the name they vouch for. When you're scraped, they go with you. All nine. Into the sea.", shot="mcu")
    sc.sfx("glitch", 0.7)
    sc.sys("RECORD", ["Witness ink: TIDE.", "Bound to: BAI REN", "If scraped: witnesses scraped with you."], d=5.6, glitch=True, theme=DM)
    sc.L("SystemDemon", "calm", "Confirmed, Successor. Six people have signed their names to yours. If you fall, they fall.", shot="wide")
    sc.L("Demon", "whisper", "So that's where the scraped go. Not nowhere. The sea. He's been fishing in Heaven's wastepaper for three hundred years.", shot="wide")
    sc.L("Ren", "broken", "The novice. The drowned monks. No lamps on any shelf.", shot="cu")
    sc.L("YinYu", "quiet", "Scraped, every one. The sea collects what Heaven throws away. Gao never wanted your vote, Keeper. He wanted your audience. Nine witnesses, all at once. The biggest catch of his life.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And Qiao hears the list, because the Registrar reads it to the sea.", shot="cu")
    sc.L("YinYu", "quiet", "Roll call. The sea likes to know who's coming.", shot="mcu")
    sc.L("Narrator", "heavy", "I'd spent fourteen days walking across the Murim, asking good people to sign their lives to mine.", shot="ren")
    sc.end(0.4)

    # ═══ The list burns ═══
    cast = {"ren": C(1000, look="ren_demon", weapon="broom"), "lan": C(640, weapon="sword")}
    sc = Talk("tear_list", HALL(), cast, music=("lament", 0.46), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.act("ren", "palm_glow")
    sc.sfx("fire_whoomp", 0.6)
    sc.beat(5.0, "insert", what="witness_burn")
    sc.L("Narrator", "cold", "I couldn't unsign them. But a list that doesn't exist can't be read aloud.", shot="ren")
    sc.L("Lan", "firm", "Brat. Without witnesses, you go into that court alone.", shot="mcu")
    sc.L("Ren", "hard", "Then I go alone. I'm a Keeper, Master. I don't spend other people's oil.", shot="cu")
    sc.L("Demon", "calm", "That's exactly what I said, Successor. The night before they scraped me.", shot="wide")
    sc.L("Lan", "quiet", "And who did he leave behind, thinking he'd saved them?", shot="mcu", react=True)
    sc.L("Demon", "whisper", "Everyone. It's the one thing I'd do differently.", shot="wide")
    sc.end(0.4)

    # ═══ They come anyway ═══
    cast = {"ren": C(960, look="ren_demon", weapon="broom", face=-1), "mei": C(1300, look="meiruyi", weapon="sword", face=-1),
            "heilang": C(1600, look="heilang", weapon="spear", face=-1), "yehua": C(620, look="yehua", weapon="sword"),
            "qiao": C(360, look="qiao", weapon="spear"), "feng": C(140, look="feng", weapon="sword")}
    sc = Talk("witnesses_refuse", YARD("morning"), cast, music=("resolve", 0.44), amb="dawn_calm", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "warm", "In the morning they came anyway. All of them. Nobody had invited them. That's twice in one month.", shot="wide")
    sc.L("Ren", "cold", "You've heard what the ink does. If I'm scraped, you go into the sea with me.", shot="cu")
    sc.L("MeiRuyi", "cold", "I don't un-sign, Keeper. Mount Hua has never once taken back a cut.", shot="mcu")
    sc.L("HeiLang", "smug", "No refunds. It's painted on every cart.", shot="mcu")
    sc.L("YeHua", "cold", "Emei already knows its dead heir is alive. I'm not going back to being dead to save myself a little drowning.", shot="mcu")
    sc.L("QiaoBai", "quiet", "My father's in the sea, Ren. If I go, at least I'll know where to look.", shot="mcu")
    sc.L("Feng", "posh", "And I've told my father I'm brave. In writing. I can't take that back either.", shot="mcu")
    sc.L("MeiRuyi", "cold", "So you'd better not lose.", shot="mcu", react=True)
    sc.end(0.3)

    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "patriarch": C(1180, look="crane", face=-1), "jun": C(1460, s=0.9, face=-1), "lan": C(420, weapon="sword")}
    sc = Talk("witnesses_more", YARD("morning"), cast, music=("resolve", 0.42), amb="dawn_calm", lead=0.8, narr=("wide", "ren"))
    sc.L("Patriarch", "cold", "Give me the brush. I've reread the Code again. It says nothing about cowardice. I checked twice. Iron Crane signs.", shot="mcu")
    sc.sfx("jade_chime", 0.6)
    sc.L("Jun", "proud", "Lu Jun. Moonwell. Duck keeper. Spell it right.", shot="mcu")
    sc.sfx("jade_chime", 0.6)
    sc.sys("WITNESSES", ["8 / 9", "Bound: all of them", "One short."], d=4.6, theme=DM)
    sc.L("Lan", "quiet", "I can't sign, brat. A creditor can't witness for her own debt. Heaven calls it a conflict of interest.", shot="mcu")
    sc.L("Ren", "quiet", "Eight. One short. Fourteen days to find one more.", shot="cu")
    sc.L("Narrator", "cold", "I thought I had fourteen days. I'd never read the notice properly either.", shot="ren")
    sc.end(0.4)

    # ═══ The stacks — the Registrar ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "registrar": C(1240, look="registrar", face=-1)}
    sc = Talk("registrar_trap", STACKS, cast, music=("villain", 0.44), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "That night I followed the ink. The Registrar's stair goes up from behind the Hall, if you know where nobody looks.", shot="wide")
    sc.L("Registrar", "cold", "Keeper. You found the ink.", shot="mcu")
    sc.L("Ren", "hard", "You read my witnesses to the sea.", shot="cu")
    sc.L("Registrar", "quiet", "Every night. The sea likes a roll call.", shot="mcu", react=True)
    sc.L("Registrar", "quiet", "I was scraped, Keeper. Forty years ago. A clerical error. My own. Nobody remembers my mother's name, not even me. Gao said, nine names and one Keeper, and he'd write mine back in.", shot="cu")
    sc.L("Ren", "cold", "You had thirty days to tell me.", shot="cu")
    sc.L("Registrar", "cold", "Did I say thirty? I said within thirty. The audit is tonight.", shot="mcu")
    sc.sfx("low_boom", 0.8)
    sc.sys("HEAVEN'S AUDIT", ["Scheduled: within thirty days.", "Moved to: TONIGHT.", "Witnesses: 8 / 9"], d=5.0, glitch=True, theme=DM)
    sc.end(0.2)

    # ── FIGHT 3 (skirmish): the Registrar's brush ──
    fx = Fight("fight_registrar", STACKS,
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "registrar": C(1240, look="registrar", weapon="spear", face=-1)},
               music=("battle_dark", 0.6), amb="interior_dusk", lead=0.2)
    fx.attack("registrar", "ren", "thrust", "block", d=0.42, push=150, power=1.8, color=P_SEA, name="Ledger Brush: Strike Through")
    fx.trade("registrar", "ren", n=6, d=0.26)
    fx.phase("registrar", "ren", 8, seed=1321, aerial=False)
    fx.say("Registrar", "cold", "Everything this brush crosses out stays crossed out. Even you.", hold=False)
    fx.phase("ren", "registrar", 8, seed=1322, aerial=False)
    fx.say("Ren", "cold", "I've swept up after worse handwriting.", hold=False)
    fx.phase("registrar", "ren", 7, seed=1323, aerial=False)
    fx.wave("registrar", "ren", "dodge", name="Ledger Brush: Line Through the Page", charge=0.5, travel=0.4, power=1.6, color=P_SEA)
    fx.phase("ren", "registrar", 7, seed=1324, aerial=False)
    fx.attack("ren", "registrar", "swing", "hit", d=0.4, push=110, power=1.6, color=P_AMBER, name="Broom Form: Dustpan")
    fx.attack("ren", "registrar", "sweep", "fall", d=0.45, push=160, power=2.0, color=P_AMBER)
    fx.guard(0.5)
    fx.say("Registrar", "broken", "I'd like my mother to remember me. That's all. Just once. Just her.", hold=True, circle=0)
    fx.say("Ren", "quiet", "I'm a Keeper. If I live through tonight, I'll keep a lamp for you. It won't have a name on it. I'll know who it's for.", hold=True, circle=0)
    fx.end(0.3)

    # ═══ The gold stair — and a ninth witness ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "lan": C(440, weapon="sword"), "song": C(1260, look="songlian", weapon="sword", face=-1), "jun": C(1560, s=0.9, face=-1)}
    sc = Talk("gold_stair", YARD("dusk", ducks=True), cast, music=("tension", 0.46), amb="mountain_wind", lead=0.6, narr=("wide", "ren"))
    sc.beat(4.4, "insert", what="gold_stair")
    sc.L("Narrator", "heavy", "At dusk, Heaven sent a stair. Gold, all the way down to the duck pond. Eight witnesses climbed it behind me. We needed nine.", shot="insert:gold_stair")
    sc.L("SongLian", "shout", "Wait! Wait for me!", shot="mcu")
    sc.L("SongLian", "proud", "Song Lian, of Wudang. I've come to testify. Against him. He's a menace who put me in a duck pond.", shot="mcu")
    sc.L("Lan", "firm", "A hostile witness is still a witness, boy. Sign.", shot="mcu")
    sc.L("SongLian", "quiet", "And. If I sign, and he loses, I drown?", shot="mcu")
    sc.L("Ren", "cold", "Yes.", shot="cu")
    sc.L("SongLian", "proud", "Then you'd better not lose, whatever your name is. I'd hate to drown next to the ducks' landlord.", shot="mcu", react=True)
    sc.sfx("jade_chime", 0.7)
    sc.sys("WITNESSES", ["9 / 9", "Song Lian, Wudang (hostile)", "Hostile witnesses: admissible"], d=4.6, theme=DM)
    sc.end(0.4)

    # ═══ THE AUDIT — the Court of the Ledger ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "lan": C(500, weapon="sword"), "auditor": C(1180, look="auditor", face=-1),
            "gao": C(1460, look="tidelord", face=-1), "ao": C(1700, look="nangong_lord", face=-1)}
    sc = Talk("court_open", COURT(brush=True, witnesses=9), cast, music=("villain_light", 0.44), amb="interior_dusk", lead=1.2, narr=("wide", "ren"))
    sc.sfx("bell_far", 0.7)
    sc.L("Narrator", "cold", "The Court of the Ledger has no walls. Just columns, clouds and the book. Everyone I'd ever met was in it. Most of them didn't know.", shot="wide")
    sc.L("Auditor", "cold", "I am Heng Yue, Auditor of this court. The entry under review is Bai Ren, Keeper of Moonwell. The court has three questions.", shot="mcu")
    sc.L("Auditor", "cold", "One. Is the lamp registered? It is not. Two. Who lit it? Three. Who will say it should stay lit?", shot="mcu", react=True)
    sc.L("GaoTide", "velvet", "Your Honour. The sea appears as claimant. For anything Heaven decides it no longer needs. As usual.", shot="mcu")
    sc.L("Auditor", "cold", "Noted. The sea always appears. It's the most punctual party in Heaven.", shot="mcu")
    sc.L("NangongAo", "cold", "And Nangong appears for the prosecution. The founders scraped the Heavenly Demon. I'm here to see the job finished.", shot="mcu")
    sc.L("Lan", "firm", "And I'm here to stand behind him, Your Honour. Looking rude.", shot="mcu")
    sc.L("Auditor", "cold", "Noted. Rudely.", shot="mcu", react=True)
    sc.end(0.3)

    cast = {"ren": C(600, look="ren_demon", weapon="broom"), "mei": C(860, look="meiruyi", weapon="sword", face=-1), "heilang": C(1080, look="heilang", weapon="spear", face=-1),
            "yehua": C(1300, look="yehua", weapon="sword", face=-1), "song": C(1520, look="songlian", weapon="sword", face=-1), "auditor": C(1760, look="auditor", face=-1)}
    sc = Talk("testimony", COURT(witnesses=9), cast, music=("tension", 0.42), amb="interior_dusk", lead=0.8, narr=("wide", "ren"))
    sc.L("Auditor", "cold", "Witnesses. Briefly. Heaven is old, and the clouds are cold.", shot="mcu")
    sc.L("MeiRuyi", "cold", "He's dangerous. He spared me. Both are true.", shot="mcu")
    sc.L("HeiLang", "smug", "Honest customer. Paid in full. Never burned a stall. Write that down.", shot="mcu")
    sc.L("YeHua", "cold", "Ye Qing, of Emei. I've lived beside the black flame for forty years. His is the first one I've seen ask permission.", shot="mcu")
    sc.L("SongLian", "proud", "He's a menace! He threw me in a pond! And. He could have thrown me off a mountain, and didn't. I'm not sure that's relevant.", shot="mcu")
    sc.L("Auditor", "cold", "It is. Annoyingly.", shot="mcu", react=True)
    sc.L("Narrator", "warm", "Qiao spoke for the Tide. Feng for Iron Crane. The Patriarch for the Code. Jun for the ducks. The Abbot's letter said only, I counted to ten.", shot="wide")
    sc.L("NangongAo", "furious", "Your Honour! He burned the black flame in the founders' hall! The whole Conclave saw it!", shot="wide")
    sc.L("Auditor", "cold", "The whole Conclave saw him snuff twenty-four cuts and kill no one. Testimony shows the lamp exists. Not that it should.", shot="mcu")
    sc.L("Auditor", "cold", "So the lamp will testify for itself. Trial by lamp, Keeper. I will try to put yours out. If it's still burning when I stop, Heaven registers it.", shot="mcu", react=True)
    sc.L("Ren", "cold", "And the black flame?", shot="cu")
    sc.L("Auditor", "cold", "Heaven can't see it, so Heaven can't count it. Use it if you like. It will prove nothing to me.", shot="mcu")
    sc.end(0.2)

    # ── FINALE I: trial by lamp — the Auditor (respected enemy) ──
    fx = Fight("fight_auditor", COURT(brush=True, witnesses=9),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "auditor": C(1260, look="auditor", face=-1)},
               music=("battle_final", 0.62), amb="interior_dusk", lead=0.2)
    fx.attack("auditor", "ren", "palm", "block", d=0.45, push=170, power=2.0, color=P_HEAVEN, name="Heaven's Hand: Lights Out")
    fx.trade("auditor", "ren", n=8, d=0.25)
    fx.phase("auditor", "ren", 12, seed=1331, aerial=False)
    fx.say("Auditor", "cold", "Heaven has put out a million lamps, Keeper. It has never once needed to hurry.", hold=False)
    fx.phase("ren", "auditor", 12, seed=1332, aerial=False)
    fx.say("Narrator", "cold", "She fought like an accountant. Every blow was a line item. Nothing wasted. Nothing personal.", hold=False)
    fx.phase("auditor", "ren", 10, seed=1333, aerial=False)
    fx.wave("auditor", "ren", "block", name="Heaven's Hand: Closing the Book", charge=0.6, travel=0.4, power=2.2, color=P_HEAVEN)
    fx.attack("auditor", "ren", "palm", "fall", d=0.5, push=150, power=2.4, color=P_HEAVEN)
    fx.guard(0.6)
    fx.cur = fx.say("Auditor", "cold", "Get up, Keeper. The book isn't closed until I close it.", hold=False) + 0.3
    fx.rise("ren", d=0.8)
    fx.phase("ren", "auditor", 12, seed=1334, aerial=False)
    fx.say("Lan", "shout", "Brat! Amber! Only amber! Show her what fifteen years of oil looks like!", hold=False)
    fx.phase("auditor", "ren", 10, seed=1335, aerial=False)
    fx.say("Ren", "cold", "Every night for fifteen years, Your Honour, I filled the lamps of people who'll never know my name.", hold=False)
    fx.phase("ren", "auditor", 10, seed=1336, aerial=False)
    fx.say("Auditor", "cold", "You're holding the black back, Keeper. Why? It's the stronger flame.", hold=False)
    fx.phase("auditor", "ren", 10, seed=1338, aerial=False)
    fx.say("Ren", "cold", "Because you asked me to prove something. Not to win.", hold=False)
    fx.phase("ren", "auditor", 8, seed=1339, aerial=False)
    fx.lock("auditor", "ren", d=1.6)
    fx.phase("auditor", "ren", 8, seed=1337, aerial=False)
    t = fx.cur
    fx.mv("ren", "cast", 1.8, name="Keeper's Lamp: Fifteen Years of Nights")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(3.4), p=2.4)
    fx.sfx("riser", 0.7, at=t)
    fx.cur = t + 1.8
    fx.snuff("auditor", "ren", d=2.4, name="Heaven's Hand: Snuff")
    t = fx.cur
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_AMBER, d=F(2.6), p=2.8)
    fx.sfx("lamp_chime", 0.8, at=t)
    fx.cur = t + 0.6
    fx.say("Narrator", "cold", "She closed her hand around my flame. It burned between her fingers. Not black. Just stubborn.", hold=True, circle=0)
    fx.attack("ren", "auditor", "sweep", "stagger", d=0.45, push=80, power=1.6, color=P_AMBER)
    fx.guard(0.5)
    fx.say("Auditor", "quiet", "Your lamp is still lit.", hold=True, circle=0)
    fx.say("Auditor", "cold", "Registered. Provisionally.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The claim ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "auditor": C(1180, look="auditor", face=-1),
            "gao": C(1500, look="tidelord", face=-1), "registrar": C(1760, look="registrar_wet", face=-1)}
    sc = Talk("gao_claim", COURT(witnesses=9, flood=0.3), cast, music=("villain", 0.46), amb="hall_flood", lead=0.8, narr=("wide", "ren"))
    sc.L("GaoTide", "velvet", "Lovely. Then the claimant would like his property. Your Honour, nine witnesses signed in my ink. Ink is a contract. Their entries are mine.", shot="mcu")
    sc.L("Auditor", "cold", "Ink is ink. The claim is procedurally valid.", shot="mcu")
    sc.L("Ren", "furious", "They're not property!", shot="cu")
    sc.L("Auditor", "quiet", "Nothing in Heaven is property, Keeper. Everything in Heaven is paperwork. I'm sorry. I'm bound by it, just as they are.", shot="mcu", react=True)
    sc.sfx("water_rise", 0.9)
    sc.L("GaoTide", "whisper", "Come up, all of you. The audience is waiting.", shot="cu")
    sc.L("Narrator", "heavy", "And the sea came up through the clouds.", shot="wide")
    sc.end(0.1)

    # ── FINALE II: the sea in Heaven ──
    fx = Fight("fight_tide", COURT(witnesses=9, flood=0.85),
               {"ren": C(880, look="ren_demon", weapon="broom", face=1), "drowned": C(1360, look="drowned", face=-1),
                "mei": C(600, look="meiruyi", weapon="sword", face=1), "drowned2": C(1660, look="drowned", face=-1),
                "song": C(340, look="songlian", weapon="sword", face=1)},
               music=("battle_final", 0.64), amb="hall_flood", lead=0.2)
    fx.sfx("water_rise", 0.8)
    fx.say("Cultist", "cold", "Roll call. Answer when you hear your name.", hold=False)
    fx.attack("drowned", "ren", "palm", "block", d=0.4, push=150, color=P_SEA)
    fx.trade("ren", "drowned", n=6, d=0.25)
    fx.phase("drowned", "ren", 8, seed=1341, aerial=False)
    fx.say("MeiRuyi", "cold", "Wudang. Seven Stars. Now. Mount Hua takes the other three.", hold=True)
    fx.attack("song", "drowned2", "thrust", "hit", d=0.4, push=120, power=1.8, color="#9fe0e0", close=True, name="Wudang Sword: Seven Stars")
    fx.say("SongLian", "proud", "Six hundred years of practice! Finally useful!", hold=False)
    fx.phase("drowned2", "song", 6, seed=1342, aerial=False)
    fx.attack("mei", "drowned2", "thrust", "hit", d=0.4, push=120, power=1.8, color="#f08aa8", close=True, name="Plum Blossom Sword: First Petal")
    fx.phase("ren", "drowned", 8, seed=1343, aerial=False)
    fx.say("Lan", "shout", "Hold the bench! If the water reaches the witness lamps, they're gone!", hold=False)
    fx.phase("drowned", "ren", 8, seed=1344, aerial=False)
    fx.sys("WITNESSES", ["9 / 9", "Water: at the bench", "Lamps going green: 3"], d=4.6, theme=DM)
    fx.say("SystemDemon", "calm", "Successor. The water's at the witness bench. Three lamps are going green.", hold=True)
    fx.phase("ren", "drowned2", 8, seed=1345, aerial=False)
    fx.say("HeiLang", "smug", "I'm holding the bench! I'm also charging the bench rent!", hold=False)
    fx.phase("drowned2", "ren", 8, seed=1346, aerial=False)
    fx.say("YeHua", "shout", "Successor! They're calling Jun's name! Hurry!", hold=False)
    fx.phase("mei", "drowned", 8, seed=1347, aerial=False)
    fx.say("MeiRuyi", "cold", "Wudang. You're still alive. Good. Keep doing that.", hold=False)
    fx.phase("song", "drowned2", 7, seed=1349, aerial=False)
    fx.say("SongLian", "proud", "Sword Saint! I just saved your life! Write that down!", hold=False)
    fx.phase("drowned2", "mei", 7, seed=1350, aerial=False)
    fx.say("MeiRuyi", "cold", "Mount Hua keeps its own ledger, boy. You're in it now.", hold=False)
    fx.phase("drowned", "ren", 8, seed=1348, aerial=False)
    fx.lock("ren", "drowned", d=1.6)
    t = fx.cur
    fx.mv("ren", "cast", 1.8, name="Black Broom: One Court")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(2.8), p=2.4)
    fx.fx("aura", t + 0.2, fx.pos["mei"], who="mei", c="#f08aa8", d=F(2.4), p=1.8)
    fx.fx("aura", t + 0.4, fx.pos["song"], who="song", c="#9fe0e0", d=F(2.2), p=1.8)
    fx.camhint("wide", 1.8, at=t)
    fx.sfx("nova", 0.9, at=t + 1.6)
    fx.cur = t + 1.8
    fx.attack("ren", "drowned", "sweep", "fall", d=0.5, push=160, power=2.6, color=P_BLACK)
    fx.attack("mei", "drowned2", "thrust", "fall", d=0.45, push=160, power=2.4, color="#f08aa8", close=True)
    fx.mv("drowned", "dissolve", 1.2)
    fx.mv("drowned2", "dissolve", 1.2)
    fx.cur += 1.2
    fx.guard(0.4)
    fx.say("Narrator", "cold", "We pushed them back down. The water didn't go. It was rising around one man in a white robe, who hadn't moved at all.", hold=True, circle=0)
    fx.end(0.2)

    # ── FINALE III: Gao — and the margin ──
    fx = Fight("fight_gao", COURT(witnesses=9, flood=1.0),
               {"ren": C(700, look="ren_demon", weapon="broom", face=1), "gao": C(1260, look="tidelord", face=-1)},
               music=("battle_dark", 0.64), amb="hall_flood", lead=0.2)
    fx.say("GaoTide", "velvet", "I'm not going to fight you, Keeper. I'm going to wait. The sea is very good at waiting.", hold=False)
    fx.attack("gao", "ren", "palm", "block", d=0.45, push=180, power=2.2, color=P_SEA, name="Tide: Undertow")
    fx.trade("gao", "ren", n=8, d=0.26)
    fx.phase("gao", "ren", 10, seed=1351, aerial=False)
    fx.say("Narrator", "cold", "He didn't fight. He leaned. Every time I hit the water, there was more of it.", hold=False)
    fx.phase("ren", "gao", 10, seed=1352, aerial=False)
    fx.say("Ren", "hard", "Give them back!", hold=False)
    fx.phase("gao", "ren", 8, seed=1353, aerial=False)
    fx.say("Lan", "shout", "Brat! The tide goes out! It always goes out! Wait for it!", hold=False)
    fx.phase("ren", "gao", 10, seed=1354, aerial=False)
    fx.say("GaoTide", "velvet", "Not in Heaven, Madam. Up here, I'm the only tide there is.", hold=False)
    fx.phase("gao", "ren", 10, seed=1355, aerial=False)
    fx.wave("gao", "ren", "block", name="Tide: High Water", charge=0.6, travel=0.4, power=2.4, color=P_SEA)
    fx.attack("gao", "ren", "palm", "fall", d=0.5, push=150, power=2.6, color=P_SEA)
    fx.guard(0.6)
    fx.say("GaoTide", "whisper", "There. On your knees, in Heaven, in my water. Ask nicely, and I'll take them one at a time.", hold=True)
    fx.say("Demon", "whisper", "Now, Successor. The margin.", hold=True)
    fx.say("Ren", "broken", "It's your lamp. It's all you've got left.", hold=True)
    fx.say("Demon", "calm", "Three hundred years of nights. I'll spend them how I like. Write small.", hold=True)
    fx.rise("ren", d=0.8)
    t = fx.cur
    fx.mv("ren", "cast", 2.2, name="Black Flame: The Margin")
    fx.fx("aura", t, fx.pos["ren"], who="ren", c=P_BLACK, d=F(3.6), p=2.8)
    fx.camhint("wide", 2.2, at=t)
    fx.sfx("low_drone", 0.8, at=t)
    fx.cur = t + 2.2
    fx.snuff("ren", "gao", d=2.6, name="Black Flame: Snuffing Hand")
    fx.sfx("water_splash_big", 0.9)
    fx.sfx("low_boom", 0.7)
    fx.cur += 0.8
    fx.say("Narrator", "heavy", "I didn't write with the broom. I wrote with his light. Every line I wrote, his lamp burned lower.", hold=True, circle=0)
    fx.end(0.2)

    # ═══ The margin ═══
    cast = {"ren": C(700, look="ren_demon", weapon="broom"), "registrar": C(1000, look="registrar_wet", face=-1),
            "auditor": C(1300, look="auditor", face=-1), "gao": C(1620, look="tidelord", face=-1)}
    sc = Talk("margin", COURT(witnesses=9, flood=0.5, margin=1.0), cast, music=("resolve", 0.46), amb="hall_flood", lead=0.4, narr=("wide", "ren"))
    sc.beat(7.0, "insert", what="margin_name")
    sc.L("Narrator", "cold", "Bai Ren. Kept by his own hand. And under it, small, ten names. Nine witnesses. And one woman on a wall, who'd asked to be remembered.", shot="insert:margin_name")
    sc.L("Registrar", "quiet", "Margins are a registrar's business, Your Honour. I certify the hand. It's his.", shot="mcu")
    sc.L("GaoTide", "cold", "A margin. How very untidy.", shot="mcu")
    sc.L("Auditor", "cold", "Irregular. Admissible. Heaven does not read its margins. Therefore the sea cannot claim what's written in them.", shot="mcu")
    sc.L("Auditor", "quiet", "Heaven will allow it. Until the day Heaven learns to read its margins.", shot="mcu", react=True)
    sc.sfx("water_splash_big", 0.7)
    sc.L("GaoTide", "velvet", "Then I'll wait for that day, Your Honour. I'm good at waiting. Keeper, you've saved ten names with the last of an old man's oil. Remember that I let you.", shot="cu")
    sc.act("gao", "dissolve")
    sc.beat(2.2, "wide")
    sc.end(0.3)

    # ═══ The verdict ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "registrar": C(1100, look="registrar_wet", face=-1), "auditor": C(1440, look="auditor", face=-1), "lan": C(460, weapon="sword")}
    sc = Talk("verdict", COURT(witnesses=9, margin=1.0), cast, music=("lament", 0.44), amb="interior_dusk", lead=0.8, narr=("wide", "ren"))
    sc.sys("HEAVEN'S AUDIT", ["Entry: BAI REN", "Result: PASSED (provisional)", "Kept in the margin: 11 names"], d=5.4, theme=DM)
    sc.L("SystemDemon", "calm", "Audit passed. Provisionally. Eleven names in the margin. Your witnesses are written beside you now, Successor. If you fall, the margin falls.", shot="wide")
    sc.L("Registrar", "quiet", "And mine's gone, Keeper. Completely, now. I can feel it going. Like a word on the tip of your tongue.", shot="mcu")
    sc.L("Ren", "quiet", "I'll know who the lamp's for.", shot="cu")
    sc.act("registrar", "dissolve")
    sc.L("Narrator", "heavy", "He smiled, the way people do when they've stopped expecting anything. Then the clouds had him, and Heaven was one clerk short.", shot="wide")
    sc.end(0.4)

    cast = {"auditor": C(1160, look="auditor", face=-1), "ren": C(760, look="ren_demon", weapon="broom")}
    sc = Talk("auditor_after", COURT(witnesses=9, margin=1.0), cast, music=("lament", 0.42), amb="interior_dusk", lead=0.6, narr=("wide", "ren"))
    sc.L("Auditor", "cold", "You fought my hand without the black flame, because I said it would prove nothing. Most men lie in my court. You only refused me. I'll remember that.", shot="mcu")
    sc.L("Ren", "cold", "Will Heaven?", shot="cu")
    sc.L("Auditor", "quiet", "Heaven? No. Heaven doesn't remember. That's what it has me for.", shot="mcu", react=True)
    sc.L("Auditor", "quiet", "One more thing, Keeper. Off the record. Your entry passed. Your master's did not.", shot="cu")
    sc.end(0.4)

    # ═══ A lamp with no name ═══
    sc = Talk("registrar_lamp", HALL(), {"ren": C(900, look="ren_demon", weapon="broom")}, music=("family", 0.42), amb="interior_dusk", lead=1.0, narr=("wide", "ren"))
    sc.act("ren", "reach")
    sc.beat(5.0, "insert", what="forgotten_lamp")
    sc.L("Narrator", "warm", "I put a new lamp on the lowest shelf, beside the nameless one. Its tag is blank. Nobody knows who it's for. I do. That's what Keepers are for.", shot="insert:forgotten_lamp")
    sc.L("Narrator", "cold", "Beside it, the black flame was an ember now. Smaller than a grain of rice.", shot="ren")
    sc.L("Demon", "whisper", "Don't look at me like that, Successor. I've got one fight left in me. Two, if you let me sleep in.", shot="wide")
    sc.L("Ren", "quiet", "You spent it on me.", shot="cu")
    sc.L("Demon", "calm", "I spent it on eleven names. You're only one of them. Don't be vain.", shot="wide")
    sc.end(0.4)

    # ═══ Home ═══
    cast = {"jun": C(320, s=0.9), "ren": C(820, look="ren_demon", weapon="broom"), "feng": C(1300, look="feng", weapon="sword", face=-1)}
    sc = Talk("home", YARD("morning", ducks=True), cast, music=("family", 0.44), amb="dawn_calm", lead=1.2, narr=("wide", "ren"))
    sc.L("Jun", "proud", "I remember you! All day! I didn't even need my hand!", shot="mcu")
    sc.L("Feng", "posh", "My father has written to Heaven to complain about the paperwork. Twelve pages. He says it's the most fun he's had in years.", shot="mcu")
    sc.L("Narrator", "warm", "Yin Yu was at the gate in the morning, solid again. Her mother had known her at breakfast. She didn't say thank you. She left a chalk feather on the step.", shot="ren")
    sc.L("Narrator", "warm", "Song Lian went home to Wudang and told them everything. They're still arguing about the ducks.", shot="wide")
    sc.end(0.4)

    # ═══ CLIFFHANGER — the debt ═══
    cast = {"ren": C(760, look="ren_demon", weapon="broom"), "jun": C(1160, s=0.9, face=-1), "lan": C(440, weapon="sword")}
    sc = Talk("cliff", YARD("night"), cast, music=("cliff", 0.48), amb="night_calm", lead=1.2, narr=("ren", "wide"))
    sc.L("Jun", "quiet", "Ren. Who's the lady with the sword? She's been standing at our gate all evening. She seems to know you.", shot="mcu")
    sc.beat(2.4, "cu", who="lan")
    sc.L("Lan", "quiet", "Jun. It's me. It's Lan.", shot="mcu")
    sc.L("Jun", "sheepish", "Sorry. Who?", shot="mcu", react=True)
    sc.beat(5.4, "insert", what="lan_arrears")
    sc.L("Lan", "heavy", "Heaven collects its debts, brat. I always knew it'd come for mine. Nineteen years, paid to a lamp it couldn't see.", shot="mcu")
    sc.sfx("low_boom", 0.8)
    sc.sys("NEW QUEST · THE DEBT", ["Debtor: HU LAN", "Owed: nineteen years", "Failure: a woman nobody remembers."], d=6.0, theme=DM)
    sc.L("SystemDemon", "calm", "New quest. The Debt. Failure condition. Your master becomes a woman nobody remembers. Except you.", shot="wide")
    sc.L("Ren", "hard", "Then I'll remember for everyone.", shot="cu")
    sc.L("Lan", "firm", "Good. Start now. I'm going to bed. If I'm gone in the morning, I'm the rude one with the sword.", shot="mcu", react=True)
    sc.end(0.3)

    sc = Talk("tide_return", {"kind": "cliff", "tod": "night"}, {"gao": C(1000, look="tidelord", face=-1)},
              music=("villain", 0.45), amb="night_calm", lead=1.2, narr=("wide",))
    sc.sfx("drip", 0.8, at=sc.t0 + 0.4)
    sc.L("GaoTide", "whisper", "The Keeper passed his audit. His master did not.", shot="mcu")
    sc.act("gao", "smile")
    sc.L("GaoTide", "whisper", "I always collect, Keeper. Just not from whom you expect.", shot="mcu")
    sc.beat(1.8, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard", "next": "The Debt"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "Eleven names in Heaven's margin. One ember in the Demon's lamp. And a master the whole world is forgetting.", shot="wide")
    sc.L("Narrator", "warm", "Next time, The Debt. Subscribe, and remember her name.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


episode()
D.write("ep13")
