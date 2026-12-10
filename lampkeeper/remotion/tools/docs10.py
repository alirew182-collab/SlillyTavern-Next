#!/usr/bin/env python3
"""YouTube package for Episode 10: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep10.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep10.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "Talking to the System"),
    (S["hook_fight"], "FIGHT: the sea's bailiffs"),
    (S["hook_after"], "Arrears: twenty years"),
    (S["title"], "Title"),
    (S["quests"], "Do not ask about the Operator"),
    (S["lan_morning"], "The Red Kite at dawn"),
    (S["su_book"], "Gao's books — the line that doesn't balance"),
    (S["gu_arrives"], "The Hall is impounded"),
    (S["fight_gu"], "FIGHT: Hu Lan vs Gu Sheng — sword never drawn"),
    (S["gu_after"], "A word written in sea water"),
    (S["hall_lamps"], "The lamp that won't add up"),
    (S["fight_bailiffs"], "FIGHT: the second night — payment declined"),
    (S["wushen"], "The sea has gone shopping"),
    (S["wordless"], "Soup for an empty bed"),
    (S["yinyu"], "One letter came down. One went up."),
    (S["jun_stairs"], "Nobody comes back alone"),
    (S["fight_qiao"], "FIGHT: Bai Ren vs a sleepwalking Qiao Bai — the bucket"),
    (S["patriarch_cards"], "He always loses the first nine hands"),
    (S["operator"], "The Operator — she moved his death"),
    (S["lan_learns"], "Is she rude?"),
    (S["su_ink"], "Gold on her fingers"),
    (S["gao_shore"], "The sea is very patient"),
    (S["vigil"], "Fifty ducks"),
    (S["registrar"], "Heaven's Registrar — and who sent for him"),
    (S["fight_reg"], "FINALE I: Bai Ren vs Registrar Shen Ji"),
    (S["fight_su"], "FINALE II: her own form"),
    (S["fight_desk"], "FINALE III: the Operator does the sum"),
    (S["verdict"], "Heaven does not fine an empty chair"),
    (S["warning"], "A ledger and a shop"),
    (S["dawn"], "Twenty years"),
    (S["su_after"], "Year twenty-three, remembered"),
    (S["roof"], "From me. Both of me."),
    (S["cliff"], "Default settings restored"),
    (S["tide_return"], "Did you think I lose swords?"),
    (S["endcard"], "Next time: Ascension"),
]

TITLES = [
    "His Dead Master Moved His Death to Stand Beside Her | The Lamp Keeper Returns Ep 10",
    "His System Was Stealing From His Master — to Save Her | The Lamp Keeper Returns Ep 10",
    "Heaven Sent a Clerk Who Has Never Lost | The Lamp Keeper Returns Ep 10",
    "She Sold Him to Heaven for One Year of Memories | The Lamp Keeper Returns Ep 10",
    "The Operator — Default Settings Restored | The Lamp Keeper Returns Ep 10",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 10 — THE OPERATOR. Ren knows now: the voice in his head is his master — the one who died in his first life. But what is she running on? The sea sends bailiffs for twenty years of unpaid debt, the Alliance tries to seize the Hall, and someone writes a letter to Heaven in gold ink. At dawn, Heaven's Registrar comes down to retire the woman at Ren's desk — and he has never lost a case.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "The Operator", "Moonwell", "Bai Ren", "Hu Lan", "Su Qinghe", "Registrar", "heaven ledger", "traitor twist",
        "original animated series", "2D animation", "broom fighting", "anime fight", "sword fight", "plot twist", "episode 10"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep10_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 10 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the episode's emotional twist in plain words (the System moved his death to be with her); pairs with thumbnail A (\"SHE MOVED HIS DEATH\").\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep10_thumbnail_PICK.png) — the translucent first-life Hu Lan in the dark Hall, red text, "
    "SET BY: OPERATOR badge; eerie and readable at phone size. B (Registrar Shen Ji, black and gold) is the A/B-test backup. C (the two flames) spoils the least.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
