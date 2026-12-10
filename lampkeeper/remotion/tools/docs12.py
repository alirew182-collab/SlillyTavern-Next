#!/usr/bin/env python3
"""YouTube package for Episode 12: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep12.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep12.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "Nine chairs, one already bought"),
    (S["hook_yard"], "Day 1 of 7: six on the wall"),
    (S["hook_fight"], "FIGHT: the hired blades"),
    (S["hook_after"], "Somebody in Nangong can read"),
    (S["title"], "Title"),
    (S["quest"], "The seal under the nameless lamp"),
    (S["who_sits"], "Who sits for Moonwell?"),
    (S["free_roads"], "The Free Roads: a tenth chair"),
    (S["fight_heilang"], "FIGHT: Hei Lang's headband — no black flame"),
    (S["road_pact"], "Forty sacks of sea salt"),
    (S["abbot_visit"], "The Abbot of Shaolin promises peace"),
    (S["wordless"], "The boy with no lamp"),
    (S["second_flame"], "The second flame: who made him this way"),
    (S["conclave_open"], "The Hall of Nine Chairs"),
    (S["fight_nangong"], "FIGHT: Nangong Che, into the founders' pool"),
    (S["sword_saint"], "The Sword Saint's challenge"),
    (S["fight_mei"], "FINALE I: Mei Ruyi — Twenty-Four Petals"),
    (S["vote"], "The vote"),
    (S["fight_drowned"], "FINALE II: the sea comes up through the pool"),
    (S["fight_abbot"], "FINALE III: the Abbot"),
    (S["amended"], "A vote that was bought is no vote"),
    (S["home"], "A chair, a crate, a hundred days"),
    (S["cliff"], "Heaven's Audit"),
    (S["tide_return"], "The audience"),
    (S["endcard"], "Next time: Heaven's Audit"),
    (S["yehua_arms"], "The Hidden Flame wants to come armed"),
    (S["gao_offer"], "Whatever they vote"),
    (S["patriarch_rules"], "Article sixty"),
    (S["qiao_awake"], "Qiao Bai, awake"),
    (S["demon_lamp"], "The lamp burns lower"),
    (S["doors"], "Lord Nangong at the doors"),
]
CH.sort(key=lambda c: c[0])

TITLES = [
    "Nine Sects Voted on the Heavenly Demon's Heir — One Vote Was Bought | The Lamp Keeper Returns Ep 12",
    "His Master Made Him a Demon to Save His Life | The Lamp Keeper Returns Ep 12",
    "The Orthodox, the Demonic and the Bandits — One Table | The Lamp Keeper Returns Ep 12",
    "He Won the Vote. Heaven Decided to Erase Him. | The Lamp Keeper Returns Ep 12",
    "The Conclave of Nine Chairs | The Lamp Keeper Returns Ep 12",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 12 — THE CONCLAVE. Nine sects signed the petition that erased the Heavenly Demon. In seven days they meet in the Hall of Nine Chairs to decide whether to finish the job — and one chair has already been bought. Ren, the Demon's successor, needs a seat at that table: Moonwell's lost seal, the Free Roads' price, and a Shaolin Abbot who promises peace with a damp hem and beads he never counts past nine. And his master finally remembers a night from her first life — the night she made him this way.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "heavenly demon", "demonic cult", "orthodox vs demonic", "successor", "conclave", "sect alliance", "Moonwell", "Bai Ren", "Hu Lan", "black flame", "traitor twist",
        "original animated series", "2D animation", "broom fighting", "anime fight", "sword fight", "plot twist", "episode 12"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep12_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 12 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the vote is the episode's spine and the bought chair is the mystery; pairs with thumbnail A.\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep12_thumbnail_PICK.png) — the Abbot casting the bought vote in the Hall of Nine Chairs, \"ONE VOTE WAS BOUGHT\" with THE CONCLAVE OF NINE badge: the mystery is the click. B (Hu Lan, SHE MADE HIM A DEMON) is the A/B-test backup — the emotional hook. C (Sword Saint vs the black flame, 24 PETALS) is the action option.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
