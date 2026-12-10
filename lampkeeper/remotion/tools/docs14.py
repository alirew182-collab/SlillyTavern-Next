#!/usr/bin/env python3
"""YouTube package for Episode 14: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep14.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep14.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "A name tag losing its letters"),
    (S["hook_fight"], "FIGHT: Heaven's bailiffs"),
    (S["hook_after"], "Collector Wen: ten days"),
    (S["title"], "Title"),
    (S["debt_rules"], "Nineteen years, poured willingly"),
    (S["lan_secret"], "Whose oil the black flame burns"),
    (S["demon_ember"], "Amber only"),
    (S["forgetting_lan"], "Nineteen years and two months"),
    (S["gao_offer"], "Gao makes an offer"),
    (S["auditor_night"], "Off the record: a receipt"),
    (S["che_arrives"], "Nangong Che brings a writ"),
    (S["fight_che"], "FIGHT: Golden Rain vs a woman he can't see"),
    (S["ao_rebuke"], "The Heir of Nothing Much"),
    (S["catalogue"], "Lot nine, payment in salt"),
    (S["market"], "A hairpin nobody will sell her"),
    (S["mei_offer"], "The Sword Saint remembers a bruise"),
    (S["training"], "Listen for the left foot"),
    (S["wordless"], "The stairs"),
    (S["sea_wall"], "A door in the sea wall"),
    (S["forgetting2"], "Day six: no reflection"),
    (S["sale_book"], "The private book: already sold"),
    (S["plan"], "The plan"),
    (S["song_help"], "Wudang apologises to the ducks"),
    (S["lan_will"], "In case"),
    (S["collector_warning"], "The Collector's fair warning"),
    (S["collector_cup"], "A cup with the man who came to collect her"),
    (S["auction"], "The Golden Ledger auction"),
    (S["guarantor"], "The guarantor never forgets"),
    (S["fight_lot"], "FIGHT: stealing lot nine"),
    (S["vault_door"], "The tenth night"),
    (S["fight_dark"], "FINALE I: fighting by ear in the dark"),
    (S["fight_gao"], "FINALE II: Gao waits — and an old man's last light"),
    (S["fight_collector"], "FINALE III: midnight — the Collector"),
    (S["receipt"], "Received, with thanks"),
    (S["collector_after"], "Nothing to collect"),
    (S["auditor_receipt"], "Heaven reads the receipt"),
    (S["home"], "Home"),
    (S["dark_lamp"], "A dark lamp"),
    (S["sea_chair"], "A chair at the bottom of the sea"),
    (S["endcard"], "Next time: The Drowned Demon"),
]
CH.sort(key=lambda c: c[0])

TITLES = [
    "Every Black Flame He Burned Was Her Life — Now Heaven Wants It Back | The Lamp Keeper Returns Ep 14",
    "Heaven Is Erasing His Master. He Has Ten Days. | The Lamp Keeper Returns Ep 14",
    "Her Debt Was Sold to the Sea — By Someone She Trusted | The Lamp Keeper Returns Ep 14",
    "He Paid a Debt to Heaven With a Receipt | The Lamp Keeper Returns Ep 14",
    "The Debt | The Lamp Keeper Returns Ep 14",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 14 — THE DEBT. Heaven passed Bai Ren's audit, and sent the bill to his master. Hu Lan owes nineteen years of oil, and every day a tenth of the world forgets she exists. Heaven's Collector gives her ten days. Then Ren learns where those nineteen years went: every black flame he ever burned was hers. No more black flame. Just a broom, a woman nobody can see, an heir of Nangong who can't find his belt, an auction at the Golden Ledger that was rigged before it opened — and a father who sold the wrong person to save his son.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and keep a light on.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "heavenly demon", "successor", "debt", "heavenly collector", "auction", "betrayal", "traitor twist",
        "Moonwell", "Bai Ren", "Hu Lan", "black flame", "Nangong", "Iron Crane", "original animated series", "2D animation", "broom fighting",
        "anime fight", "sword fight", "plot twist", "episode 14"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep14_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 14 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the twist and the stakes in one line (his power was her life); pairs with thumbnail A.\n\n"
    "## Thumbnail\nTHUMB_NOTE\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
