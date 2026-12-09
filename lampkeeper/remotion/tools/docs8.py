#!/usr/bin/env python3
"""YouTube package for Episode 8: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep8.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep8.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "The rain runs uphill"),
    (S["hook_fight"], "FIGHT: the drowned on the North Stairs"),
    (S["hook_after"], "Schedule update — 730 days become 3 nights"),
    (S["title"], "Title"),
    (S["quests"], "Main quest: keep Lu Jun alive for three nights"),
    (S["hall"], "The Hall of Lamps — \"we never round\""),
    (S["alliance"], "The Alliance seals Moonwell"),
    (S["fight_gu"], "FIGHT: Bai Ren vs Gu Sheng — Broom Form: Dustpan"),
    (S["gu_after"], "Collateral to the sea"),
    (S["jun_stairs"], "Jun counts the stairs"),
    (S["wordless"], "Paper boats"),
    (S["night_one"], "Night one — the duck-door talisman"),
    (S["tao_well"], "Wet gloves"),
    (S["fight_wushen"], "FIGHT: Wu Shen the Ferryman rises from the well"),
    (S["wushen_truth"], "The stopper — who opened the door"),
    (S["ahmei_father"], "A father who can see"),
    (S["lan_ren"], "The empty sword rack"),
    (S["fight_thief"], "FIGHT: the thief with Azure Tide footwork"),
    (S["yinyu"], "Feng Wuji's letter — \"watch who doesn't drink\""),
    (S["tea"], "Tea — the little fish"),
    (S["gao_well"], "The Elder's three choices"),
    (S["plan"], "The plan"),
    (S["gate"], "The gate"),
    (S["rise"], "Ascension: tonight"),
    (S["fight_moon"], "FINALE I: the Drowned Moon Dragon"),
    (S["fight_stairs"], "FINALE II: Jun holds the stairs — the big door"),
    (S["fight_moon2"], "FINALE III: Broom Form: Wringing — the moon sets"),
    (S["stairs_after"], "Oil is conserved"),
    (S["cliff"], "Whose oil?"),
    (S["tide_return"], "Low tide in three days"),
    (S["endcard"], "Next time: Low Tide"),
]

TITLES = [
    "He Saved His Best Friend. His Master Paid for It. | The Lamp Keeper Returns Ep 8",
    "His Friend Was Meant to Die in 2 Years. Now It's 3 Nights. | The Lamp Keeper Returns Ep 8",
    "The Traitor Didn't Know He Was the Traitor | The Lamp Keeper Returns Ep 8",
    "A Broom vs the Drowned Moon Dragon | The Lamp Keeper Returns Ep 8",
    "The Drowned Moon — The Well Was a Door | The Lamp Keeper Returns Ep 8",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 8 — THE DROWNED MOON. In his first life, Bai Ren's best friend Lu Jun died on the North Stairs. That night was two years away. Then the System posts a schedule update: three nights.

The Alliance seals the sect. A Ferryman climbs out of the well for his daughter. Someone steals Hu Lan's sword. Someone feeds black water into the well every night — and doesn't know it. And the Elder offers Ren a deal that is honest only because he will hate every part of it.

Three nights. One well. One duck man on the stairs. And oil is always conserved.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "Drowned Moon", "Moonwell", "Bai Ren", "Lu Jun", "Hu Lan", "Tide Lord", "traitor twist",
        "original animated series", "2D animation", "broom fighting", "anime fight", "dragon fight", "plot twist", "episode 8"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep8_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 8 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the cliffhanger as a promise (a rescue with a price), matches thumbnail A word for word and makes viewers ask \"what did she pay?\".\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep8_thumbnail_PICK.png) — Hu Lan's face, red/gold contrast, huge 4-line text, "
    "her 3-day oil badge; reads at phone size. B (the traitor angle, teal) is the A/B-test backup. C (Jun on the stairs) is the safest, least spoiling.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
