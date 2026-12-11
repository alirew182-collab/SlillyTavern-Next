#!/usr/bin/env python3
"""YouTube package for Episode 15: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep15.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep15.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "The bottom of the sea"),
    (S["hook_well"], "A black flame that lit itself"),
    (S["hook_fight"], "FIGHT: the drowned come up the well"),
    (S["hook_after"], "The chair has two sons"),
    (S["title"], "Title"),
    (S["rules"], "Ownership review: seven tides"),
    (S["patriarch_gone"], "Mind the steps"),
    (S["qiao_sea"], "Two ways down"),
    (S["collector_knock"], "The Collector knocks"),
    (S["qianbao_arrives"], "The Golden Ledger sends a bill"),
    (S["fight_qianbao"], "FIGHT: Compound Interest"),
    (S["sea_key"], "A key that drips on a dry day"),
    (S["auditor_rule"], "What Heaven can see"),
    (S["lan_pour"], "Pour carefully"),
    (S["training"], "Under water, push"),
    (S["wushen_terms"], "The Ferryman's toll"),
    (S["old_letter"], "A letter three hundred years late"),
    (S["the_toll"], "One name each"),
    (S["tide_road"], "The Tide Road"),
    (S["fight_road"], "FIGHT: the kitchens"),
    (S["system_reveal"], "Water in the wick"),
    (S["court_gate"], "The Drowned Court"),
    (S["wordless"], "The Registrar's chair"),
    (S["elder_brother"], "The elder brother"),
    (S["fight_wushen"], "FINALE I: the Ferryman's three breaths"),
    (S["fight_gao"], "FINALE II: his own flame against him"),
    (S["fight_demon"], "FINALE III: the letter, the lamp, the master"),
    (S["court_after"], "Paid, and not yet"),
    (S["ferry_back"], "Rowing the other way"),
    (S["home"], "Lamps on a rope"),
    (S["first_student"], "The first student"),
    (S["well_lamp"], "A lamp at the bottom of the well"),
    (S["endcard"], "Next time: The First Keeper"),
    (S["madam_qian"], "Madam Qian's ledger"),
    (S["gao_parley"], "An offer from family"),
    (S["qiao_flats"], "Two words on the flats"),
    (S["jun_lamps"], "Every lamp on one rope"),
    (S["gao_memory"], "Ten years of sweeping"),
    (S["feng_stairs"], "Are you angry?"),
    (S["courier_oath"], "Delivered by hand"),
    (S["topside"], "Meanwhile, up top"),
    (S["the_rows"], "Count the rest"),
    (S["gao_alone"], "Let them meet my little brother"),
    (S["auditor_after"], "A column for friends"),
]
CH.sort(key=lambda c: c[0])

TITLES = [
    "The Villain Was His Elder Brother All Along | The Lamp Keeper Returns Ep 15",
    "He Went to the Bottom of the Sea for the Heavenly Demon | The Lamp Keeper Returns Ep 15",
    "The Traitor Was the Voice in His Head | The Lamp Keeper Returns Ep 15",
    "A Letter Three Hundred Years Late | The Lamp Keeper Returns Ep 15",
    "The Drowned Demon | The Lamp Keeper Returns Ep 15",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 15 — THE DROWNED DEMON. The Heavenly Demon's lamp is dark, and his black flame is looking for a new master: the eldest successor, in seven tides. Bai Ren goes to the bottom of the sea to bring him back — with a broom, a dark lamp, a Ferryman who will have to stop him, and a letter the Night Couriers have carried for three hundred years. At the bottom: the Drowned Court, where the forgotten sit in rows. And a smiling man who has been waiting for his little brother to deliver the lamp.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and keep a light on.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "heavenly demon", "successor", "drowned demon", "bottom of the sea", "ferryman", "betrayal",
        "traitor twist", "Moonwell", "Bai Ren", "Hu Lan", "black flame", "Gao of the Tide", "Golden Ledger", "original animated series",
        "2D animation", "broom fighting", "anime fight", "plot twist", "episode 15"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep15_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 15 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the twist and the stakes in one line (Gao is the Heavenly Demon's elder successor); pairs with thumbnail A (“HIS ELDER BROTHER”).\n\n"
    "## Thumbnail\nThree options rendered at 1280×720 from real episode frames:\n- **A (PICK)** — Gao Chen smiling in the Drowned Court beside the green lamp: “HIS ELDER BROTHER / THE VILLAIN”. Clear face, strong contrast, matches title #1.\n- **B** — Ren and Qiao on the Tide Road: “THE TRAITOR WAS THE SYSTEM”. Good for A/B testing against title #3.\n- **C** — Qian Bao arriving at Moonwell: “THE BANK’S SON / HUMILIATED”. Bright daylight palette, stands out in a dark feed.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
