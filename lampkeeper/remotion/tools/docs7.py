#!/usr/bin/env python3
"""YouTube package for Episode 7: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep7.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep7.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "Wet footprints at midnight"),
    (S["hook_fight"], "FIGHT: Ren & Jun vs the Drowned cultists"),
    (S["hook_after"], "The invoice — nine days of oil"),
    (S["title"], "Title"),
    (S["ledger_morning"], "The Jubilee clause: no champion has ever collected"),
    (S["fight_jun"], "FIGHT: Lu Jun vs Feng (Crane Sect)"),
    (S["pill"], "The black water"),
    (S["fight_qiao"], "FIGHT: Bai Ren vs a corrupted Qiao Bai — the Drowned Moon Dragon"),
    (S["balcony"], "The balcony — \"the champion is the wick\""),
    (S["wordless"], "Tea lessons"),
    (S["yinyu"], "The boy who drowned forty years ago"),
    (S["gao_offer"], "The Elder's offer"),
    (S["fight_final"], "FINAL: Bai Ren vs Feng — Broom Form: Last Leaf"),
    (S["ceremony"], "The ceremony — \"I am the schedule\""),
    (S["fight_lan"], "FIGHT: Lan holds the stairs"),
    (S["fight_tide"], "FINALE: Mass Ascension — Ren, Su, Feng & the Azure Tide vs the Tide Lord"),
    (S["pardon"], "Heaven's Pardon"),
    (S["year23"], "Year twenty-three"),
    (S["tide_return"], "Day forty-one"),
    (S["endcard"], "Next time: The Drowned Moon"),
]

TITLES = [
    "He Won the Tournament — and That Was the Trap | The Lamp Keeper Returns Ep 7",
    "The Elder Was Never Human. He Was the Schedule. | The Lamp Keeper Returns Ep 7",
    "He Sold One Year of His Life — It Was the Year She Died | Lamp Keeper Returns Ep 7",
    "Broom vs Crane, Broom vs Dragon, Broom vs the Sea | The Lamp Keeper Returns Ep 7",
    "Nine Peaks: Finals — The Champion Is the Wick | The Lamp Keeper Returns Ep 7",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 7 — NINE PEAKS: FINALS. The Kindle debt comes due: Lu Jun's lamp drops to nine days. The only cure is Heaven's Pardon — the prize for the tournament champion. But no champion in the history of the Nine Peaks has ever collected it. Black pills, a corrupted rival, a Crane Sect prodigy who fights with honour, an Elder who leaves puddles wherever he stands… and a Lantern that does not light the sky. It eats the city.

To save Jun, Bai Ren has to win. Winning is the trap.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "tournament arc", "tournament final", "Nine Peaks", "Bai Ren", "Su Qinghe", "Tide Lord",
        "original animated series", "2D animation", "broom fighting", "anime fight", "dragon fight", "plot twist", "episode 7"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep7_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 7 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the episode's core twist in plain words (winning = losing), pairs with thumbnail A (\"NOW HE HAS 41 DAYS\").\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep7_thumbnail_PICK.png) — single face, huge 3-line text, red/gold contrast, "
    "reads at phone size. B is the backup for an A/B test (strong but busier: two figures + staff). C spoils the year-23 reveal.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
