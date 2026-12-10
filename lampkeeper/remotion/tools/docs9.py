#!/usr/bin/env python3
"""YouTube package for Episode 9: 5 titles (+pick), description with chapters, tags, AI-disclosure advice.
Chapter times come from the real timeline (src/gen/ep9.json)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ep = json.loads((HERE / "src/gen/ep9.json").read_text())
S = {s["id"]: s["from"] / 60 for s in ep["scenes"]}
total = ep["frames"] / 60


def ts(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


CH = [
    (0, "The last thing she said"),
    (S["hook_fight"], "FIGHT: the Alliance at the gate"),
    (S["hook_after"], "Dissolved at the third dawn"),
    (S["title"], "Title"),
    (S["quests"], "Main quest: who paid for Jun's lamp?"),
    (S["jun_lamp"], "Sixty-one years of oil"),
    (S["patriarch"], "The petition — Moonwell asked to die"),
    (S["fight_jun"], "FIGHT: Lu Jun vs Gu Sheng — write it down"),
    (S["fight_patriarch"], "FIGHT: Bai Ren vs Patriarch Feng Wuji"),
    (S["patriarch_after"], "The sworn brother who came back dry"),
    (S["wordless"], "Two bowls"),
    (S["chamber"], "The Sect Leader who never wakes"),
    (S["audit"], "Same hand, different ink"),
    (S["lan_truth"], "Oil is conserved — who paid"),
    (S["fight_sleep"], "FIGHT: an old man with his eyes closed"),
    (S["sleep_after"], "A payment plan"),
    (S["roof"], "How did I die?"),
    (S["yinyu"], "A letter that arrived wet"),
    (S["gao_offer"], "The Elder's offer — your days for hers"),
    (S["qiao"], "The lamp that moves"),
    (S["su"], "Year twenty-three"),
    (S["ahmei"], "A paper boat for the road"),
    (S["plan"], "Nobody trades days for me"),
    (S["lowtide"], "Low tide — the Long Road"),
    (S["fight_flats"], "FINALE I: the drowned on the sand"),
    (S["cave"], "The trade — DENIED"),
    (S["fight_gao"], "FINALE II: Ren & Lan vs the Tide Lord — Red Kite: Homecoming"),
    (S["tide_turns"], "Back on schedule"),
    (S["fight_tide"], "FINALE III: the tide comes in early"),
    (S["keeper"], "Keep the lamp"),
    (S["dawn"], "The fourth dawn"),
    (S["cliff"], "The Operator"),
    (S["tide_return"], "Two Hu Lans"),
    (S["endcard"], "Next time: The Operator"),
]

TITLES = [
    "His System Was His Dead Master All Along | The Lamp Keeper Returns Ep 9",
    "She Paid for His Friend With Her Own Life | The Lamp Keeper Returns Ep 9",
    "The Sect Leader Slept for 20 Years — and Sold Them Slowly | The Lamp Keeper Returns Ep 9",
    "He Tried to Trade His Life for Hers. Something Said No. | The Lamp Keeper Returns Ep 9",
    "Low Tide — One Hour on the Long Road | The Lamp Keeper Returns Ep 9",
]
PICK = 1

desc = f"""A servant who watched every lamp of his sect go out returns fifteen years into the past — with a cheerful System that runs on his memories of the future.

Episode 9 — LOW TIDE. Jun is alive. Somebody paid for it: Hu Lan's lamp now reads three days. The Alliance comes to dissolve Moonwell — at Moonwell's own request. The Sect Leader has been asleep for twenty years, and his slippers are crusted with sea salt. And at low tide, the sea walks a mile out and leaves a road to the cave where Gao keeps her sword.

Ren is ready to trade his own days for his master's. Something inside his System refuses.

CHAPTERS
""" + "\n".join(f"{ts(t)} {name}" for t, name in CH) + """

New episodes of The Lamp Keeper Returns — an original murim / regression fantasy series.
Subscribe, and mind the flame.

Animation: hand-built 2D cut-out animation (vector puppets, parallax sets, effects) assembled in code.
Voices: synthetic text-to-speech voices. Music & SFX: procedurally generated, royalty-free.

#murim #regression #animation #wuxia #manhwa #lampkeeper #originalseries
"""

TAGS = ["The Lamp Keeper Returns", "murim", "regression", "regressor", "wuxia animation", "manhwa animation", "martial arts anime",
        "system fantasy", "cultivation", "Low Tide", "Moonwell", "Bai Ren", "Hu Lan", "Lu Jun", "Tide Lord", "sect leader traitor",
        "original animated series", "2D animation", "broom fighting", "anime fight", "sword fight", "plot twist", "episode 9"]

AI = """AI / ALTERED-CONTENT DISCLOSURE (advice)
- Tick "Altered or synthetic content: YES" in YouTube Studio. Reason: every voice is synthetic text-to-speech (Kokoro, local) —
  realistic-sounding speech that no human performed.
- The animation itself is NOT AI video: characters are vector puppets animated by keyframes/code (Remotion), the sets and
  effects are drawn shapes, music and SFX are procedural. Saying so in the description (as above) is honest and fine.
- No real people, places or events are depicted, so the label is about the voices only."""

out = HERE / "out" / "ep9_youtube.md"
out.write_text(
    "# The Lamp Keeper Returns — Episode 9 · YouTube package\n\n"
    f"Runtime: {ts(total)}\n\n"
    "## Titles\n" + "\n".join(f"{i + 1}. {t}{'  ← PICK' if i + 1 == PICK else ''}" for i, t in enumerate(TITLES)) +
    f"\n\nPick: #{PICK} — the episode's biggest reveal in plain words; pairs with thumbnail A (\"THE SYSTEM WAS HER\") and makes series viewers click.\n\n"
    "## Thumbnail\nPICK: A (out/The_Lamp_Keeper_Returns_Ep9_thumbnail_PICK.png) — Hu Lan in the Hall of Lamps, red contrast, 3-line text, "
    "OPERATOR badge; reads at phone size. B (Mo Shou, teal) is the A/B-test backup. C (Ren on the sand) spoils the least.\n\n"
    "## Description\n```\n" + desc + "```\n\n## Tags\n" + ", ".join(TAGS) + "\n\n## " + AI + "\n"
)
print(out)
