#!/usr/bin/env python3
"""YouTube package for Episode 13: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep13.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep13.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "Heaven's Ledger: under review"),
    (S["hook_fight"], "FIGHT: Heaven's Scrapers"),
    (S["hook_after"], "Sorry. Who are you?"),
    (S["title"], "Title"),
    (S["audit_rules"], "The rules of the audit: nine witnesses"),
    (S["forgetting"], "The world forgets him (she can't)"),
    (S["demon_margin"], "Heaven never reads its margins"),
    (S["witness_mei"], "Witness 1: the Sword Saint"),
    (S["witness_heilang"], "Witness 2: Hei Lang signs twice"),
    (S["witness_yehua"], "Witness 3: a dead heir of Emei"),
    (S["witness_qiao"], "Witness 4: the sea's roll call"),
    (S["song_arrives"], "The Pure Sword of Wudang"),
    (S["fight_song"], "FIGHT: Song Lian — and the ducks"),
    (S["witness_feng"], "Witness 5: Iron Crane's heir"),
    (S["witness_abbot"], "Witness 6: the Abbot on the shore road"),
    (S["wordless"], "The Demon trims his own wick"),
    (S["forgetting2"], "Day fourteen"),
    (S["yinyu_ink"], "Yin Yu returns: watch the ink dry"),
    (S["tear_list"], "The list burns"),
    (S["witnesses_refuse"], "No un-signing, no refunds"),
    (S["registrar_trap"], "The Registrar's stair"),
    (S["fight_registrar"], "FIGHT: the Ledger Brush"),
    (S["gold_stair"], "A stair from Heaven, and a ninth witness"),
    (S["court_open"], "The Court of the Ledger"),
    (S["testimony"], "Testimony"),
    (S["fight_auditor"], "FINALE I: trial by lamp — Auditor Heng Yue"),
    (S["gao_claim"], "The sea's claim"),
    (S["fight_tide"], "FINALE II: the sea comes up through the clouds"),
    (S["fight_gao"], "FINALE III: Gao, and the margin"),
    (S["margin"], "Eleven names in the margin"),
    (S["verdict"], "The verdict"),
    (S["registrar_lamp"], "A lamp with no name"),
    (S["cliff"], "Who's the lady with the sword?"),
    (S["tide_return"], "Not from whom you expect"),
    (S["endcard"], "Next time: The Debt"),
]
CH.sort(key=lambda c: c[0])

TITLES = [
    "Heaven Put Him on Trial — Every Witness Would Drown With Him | The Lamp Keeper Returns Ep 13",
    "The World Started Forgetting Him. Heaven Called It an Audit. | The Lamp Keeper Returns Ep 13",
    "He Saved His Name by Writing in Heaven's Margin | The Lamp Keeper Returns Ep 13",
    "Nine Witnesses, One Traitor, and a Court Above the Clouds | The Lamp Keeper Returns Ep 13",
    "Heaven's Audit | The Lamp Keeper Returns Ep 13",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 13 — HEAVEN'S AUDIT. Heaven doesn't kill you; it makes sure you were never there. In thirty days the Court of the Ledger will decide whether Bai Ren ever existed, and every day the world forgets him a little more. To pass he needs nine witnesses who'll sign their own names in Heaven's ink: a Sword Saint who calls him dangerous, a bandit who signs twice, a demonic elder hiding a dead heir's name, and a Wudang prodigy who ends the day in a duck pond. Then a forgotten traitor tells him to watch the ink dry — and Ren learns what the sea has been collecting all along.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and remember her name.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "heavenly demon", "successor", "heaven's audit", "heavenly court", "trial", "witnesses", "traitor twist",
        "Moonwell", "Bai Ren", "Hu Lan", "black flame", "Wudang", "Sword Saint", "original animated series", "2D animation", "broom fighting",
        "anime fight", "sword fight", "plot twist", "episode 13"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep13_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 13 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the stakes in one line (a trial where every witness shares the hero's fate); pairs with thumbnail A.\n\n"
    "## Thumbnail\nA (PICK) — Ren with the broom raised in the flooded Court of the Ledger, the open Ledger with BAI REN behind him: 'Heaven put him on trial / EVERY WITNESS DROWNS', badge HEAVEN'S AUDIT. Same promise as title #1.\nB — Lan alone at night with her sword: 'The whole world is forgetting her / WHO IS SHE?', badge THE DEBT BEGINS (cliffhanger hook).\nC — the haloed Auditor gripping Ren before the Ledger: 'Trial by lamp / PUT OUT HIS FLAME', badge THE COURT OF THE LEDGER.\nUse YouTube Test & Compare with A vs B; keep A if CTR is within 10%.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
