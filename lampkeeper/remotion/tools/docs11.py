#!/usr/bin/env python3
"""YouTube package for Episode 11: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep11.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep11.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "The line Heaven scraped out"),
    (S["hook_hall"], "Ascension: tonight"),
    (S["hook_fight"], "FIGHT: the Long Road's pallbearers"),
    (S["hook_after"], "A thread that won't cut"),
    (S["title"], "Title"),
    (S["quests"], "The shop never says no"),
    (S["lan_offer"], "Twenty years, offered"),
    (S["nameless"], "The lamp with no name"),
    (S["article_one"], "Article One: no Keeper shall cultivate the black flame"),
    (S["yinyu"], "Bright lamps go up. Dark ones fall."),
    (S["stairs"], "Fifty ducks on the roof"),
    (S["midnight"], "Midnight"),
    (S["fight_qiao"], "FIGHT: sleeping Qiao Bai, the Long Road's escort"),
    (S["trial"], "The trial: demonic qi — 97% of users die"),
    (S["fight_black"], "FIGHT: the black flame"),
    (S["wordless"], "The one who swept there"),
    (S["seat"], "The Forgotten Seat — the Heavenly Demon"),
    (S["rewrite"], "The shop is closed: a new System"),
    (S["well_return"], "Out of the well, with red eyes"),
    (S["black_wave"], "Black lamps across the Murim"),
    (S["surface"], "The hidden sects surface"),
    (S["fight_nangong"], "FIGHT: Young Master Nangong vs a broom"),
    (S["sanct_secret"], "Only the heir may know the way"),
    (S["roof"], "A man who won't pick a side"),
    (S["gao_shore"], "The tenth hand"),
    (S["sanctuary"], "Chalk feathers"),
    (S["fight_gate"], "FINALE I: holding both sides"),
    (S["fight_patriarch"], "FINALE II: the Patriarch"),
    (S["fight_tide"], "FINALE III: back to back"),
    (S["truce"], "One night's truce"),
    (S["petition"], "Nine seals — and the first"),
    (S["home"], "A lovely view"),
    (S["cliff"], "Somebody made you this way"),
    (S["tide_return"], "Nine chairs"),
    (S["endcard"], "Next time: The Conclave"),
]

TITLES = [
    "His System Tested Demonic Qi — and Found a Name Heaven Erased | The Lamp Keeper Returns Ep 11",
    "The Forgotten Heavenly Demon Chose a Sweeper | The Lamp Keeper Returns Ep 11",
    "97% Die Cultivating It. He Scored 131%. | The Lamp Keeper Returns Ep 11",
    "His Sect Was Built to Lock the Heavenly Demon Away | The Lamp Keeper Returns Ep 11",
    "Ascension — the Shop Is Closed | The Lamp Keeper Returns Ep 11",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 11 — ASCENSION. Someone has bought Ren's ascension: Heaven comes for him at midnight. His System is a shop, and a shop never says no — it finds him one product Heaven can't see: demonic qi, fatal to 97% of users. When it scans his meridians, they match a record Heaven deleted three hundred years ago. Even the System doesn't know whose. Below the well, in the gap in Heaven's Ledger, a forgotten man is waiting — the one who once sat the orthodox, the unorthodox and the demonic sects at one table.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "heavenly demon", "demonic cult", "orthodox vs demonic", "successor", "Moonwell", "Bai Ren", "Hu Lan", "black flame", "traitor twist",
        "original animated series", "2D animation", "broom fighting", "anime fight", "sword fight", "plot twist", "episode 11"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep11_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 11 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — states the hook the whole arc hangs on (the System itself discovers the erased Heavenly Demon); pairs with thumbnail A (\"THE HEAVENLY DEMON\").\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep11_thumbnail_PICK.png) — the white-haired Heavenly Demon with red eyes beside his black seat, "
    "\"THE HEAVENLY DEMON\" with the HEIR: THE LAMP KEEPER badge — the genre keyword is the click. B (Ren with red eyes, UNITE EVERY SECT) is the A/B-test backup. C (back to back) is the action option.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
