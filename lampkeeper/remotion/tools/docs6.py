#!/usr/bin/env python3
"""YouTube package for Episode 6: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (recap + episode scenes)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
recap = json.loads((HERE / "src/gen/recap6.json").read_text())["frames"] / 60
ep = json.loads((HERE / "src/gen/ep6.json").read_text())
S = {s["id"]: s["from"] / 60 + recap for s in ep["scenes"]}
total = recap + ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "Previously on The Lamp Keeper Returns (Episodes 1–5)"),
    (S["hook_open"], "Six days — the Eel on the cliff road"),
    (S["title"], "Title"),
    (S["arrival"], "The Nine Peaks Tournament"),
    (S["registration"], "The Golden Ledger desk — a broom as collateral"),
    (S["fight_qiao"], "FIGHT: Bai Ren vs Qiao Bai (Broom Form)"),
    (S["fight_jun"], "FIGHT: Lu Jun vs the Iron Ox (by duck)"),
    (S["ledger_talk"], "Su Qinghe, the auditor"),
    (S["wordless"], "Dusk on the stands"),
    (S["gao_speech"], "The Lantern Rite is announced"),
    (S["delivery"], "The fine print — Ascension rescheduled"),
    (S["plan"], "The plan"),
    (S["rite"], "The Lantern Rite"),
    (S["fight_su"], "FINAL FIGHT: Bai Ren vs Su Qinghe — Debit / Credit"),
    (S["cliff"], "\"You said that last time too.\""),
    (S["endcard"], "Next time: Nine Peaks — Finals"),
]

TITLES = [
    "He Remembers Every Fight of the Tournament — Except Her | The Lamp Keeper Returns Ep 6",
    "He Paid His Entry Fee With a Broom. Then He Mopped the Ring. | Lamp Keeper Returns Ep 6",
    "The Moon Scheduled a Child's Death. He Cut the Thread. | The Lamp Keeper Returns Ep 6",
    "She Has No Life Lamp — and She Remembers His Last Life | The Lamp Keeper Returns Ep 6",
    "Nine Peaks: Qualifiers — Broom vs Spear, Broom vs Ledger Sword | Lamp Keeper Returns 6",
]
PICK = 3

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 6 — NINE PEAKS: QUALIFIERS. Ah-Mei's Ascension is six days away. The only road to stopping it runs through the Nine Peaks Tournament, where Bai Ren pays his entry fee with a broom, humiliates the heir of the Azure Tide in front of nine thousand people — and meets Su Qinghe, a Golden Ledger swordswoman who was never in his first life. Then the Alliance announces a Lantern Rite… and the moon moves a child's death up by six days.

This video includes a 10-minute recap of Episodes 1–5, then the full new episode.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "tournament arc", "Nine Peaks", "Bai Ren", "Su Qinghe", "original animated series",
        "2D animation", "broom fighting", "anime fight", "returner", "revenge fantasy", "episode 6"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed. The recap section reuses Episode 1–3 key art that was AI-generated.
- The new episode's animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the
  sets and effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about voices + recap art only."""

out = HERE / "out" / "ep6_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 6 · YouTube package\n\n"
    f"Runtime: {ts(total)} (recap {ts(recap)} + episode {ts(total - recap)})\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the strongest curiosity gap (who has no lamp?) and the series' signature mechanic in one line.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
print(desc)
