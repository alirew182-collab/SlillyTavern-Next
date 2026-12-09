#!/usr/bin/env python3
"""Ep6 opening recap ("Previously on…", ~10 min): narration lines + what is on screen for each.

Visual kinds:
  ("still", image, (x0, y0, z0), (x1, y1, z1))   – a frame from an earlier episode, slow Ken Burns
  ("clip", episode, start_seconds)                 – footage from the Ep4 / Ep5 masters (muted)
  ("card", title, subtitle)                         – chapter card for an episode
Optional "sys": (title, [lines]) shows a System window over the shot; "lamp": (name, oil) a Life Lamp tag.

Writes tools/cues/recap6.json (for make_audio.py) and src/gen/recap6.json (for Remotion).
Lines are laid end to end with a short breath between them, so the recap length follows the voices.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
LK = HERE.parent
OUT = LK / "output"

T1, T2, T3 = "ep1", "ep2", "ep3"
R = [
    # ── opening ──
    dict(v=("clip", "ep5", 1508.0), dur=6.0, t=""),
    dict(v=("card", "PREVIOUSLY", "The Lamp Keeper Returns · Episodes 1–5"), pause=1.2,
         t="Fifteen years from now, every lamp in Moonwell's Hall of Lamps goes out in one night. I watched all of them."),
    dict(v=("still", "ep1/thumb_A", (0.72, 0.42, 1.8), (0.7, 0.38, 1.95)),
         t="Four hundred and eleven soul lamps. One for every disciple. I was the servant who kept them lit."),
    dict(v=("still", "refs/oldren", (0.5, 0.45, 1.0), (0.5, 0.4, 1.2)),
         t="I watched them go out one by one, the Drowning Night. Master Hu Lan's had gone out long before. Lu Jun's on the north stairs. Then everyone else's."),
    dict(v=("still", "refs/oldren_full", (0.5, 0.4, 1.0), (0.5, 0.35, 1.2)),
         t="My name is Bai Ren. In my first life, they called me the Lampless Blade. I had a cracked dantian and nothing left to lose."),
    dict(v=("still", "refs/yanshu_full", (0.5, 0.4, 1.05), (0.5, 0.3, 1.2)),
         t="I burned my own life on the Moon Altar to kill Patriarch Yan Shu, the man who drowned my sect."),
    dict(v=("still", "ep1/thumb_C", (0.24, 0.55, 2.1), (0.25, 0.5, 2.2)),
         t="Then I woke up. Sixteen years old again. Fifteen years in the past.",
         sys=("THE LAMP", ["Welcome back, Keeper!", "Your flame is very important to us."])),
    dict(v=("still", "refs/ren_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="Same grey servant robe. Same rope belt. Same cracked dantian. But I remembered fifteen years of everyone's mistakes. Including mine."),
    dict(v=("still", "refs/ren", (0.5, 0.45, 1.0), (0.5, 0.4, 1.25)),
         t="Above the head of everyone who mattered, I could see a lamp. And a number. How many days they had left, in the life I remembered.",
         lamp=("LU JUN", "2 YEARS")),
    # ── episode 1 ──
    dict(v=("card", "EPISODE 1", "Forty-One Days"), pause=0.8,
         t="Episode one. Forty-one days."),
    dict(v=("still", "refs/lan_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.18)),
         t="Master Hu Lan raised me from the age of six. Red Kite sword. Crimson hair. A voice that could crack a roof tile.",
         lamp=("HU LAN", "41 DAYS")),
    dict(v=("still", "refs/lan", (0.5, 0.45, 1.0), (0.5, 0.4, 1.15)),
         t="In my first life she was poisoned at the Iron Crane banquet. Forty-one days after the morning I woke up."),
    dict(v=("still", "ep1/thumb_B", (0.25, 0.38, 2.1), (0.26, 0.35, 2.2)),
         t="The Lamp came back with me. A cheerful System that speaks like the clerk of an ancient inn, and runs on Memory Oil. Years of my future.",
         sys=("STATUS", ["Memory Oil: 15 years", "Every failure has a price."])),
    dict(v=("still", "refs/feng_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="On the first day I humiliated Feng Tai, heir of the Iron Crane Clan, with a broom. His left foot plants before the third wing beat. It always has."),
    dict(v=("still", "refs/tao_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="Senior Brother Tao Ming poured everyone's tea and never once complained. White and teal. A jade pin. Black gloves he never took off."),
    dict(v=("still", "refs/jun_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="Lu Jun, my best friend, sold talismans that were mostly drawings of ducks. In my first life he held the north stairs alone, at nineteen."),
    dict(v=("still", "refs/yinyu_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="A Night Courier in a fox mask, Yin Yu, had no lamp at all. My System couldn't read her. She said, you said that last time too.",
         lamp=("YIN YU", "—")),
    dict(v=("still", "refs/wushen_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.18)),
         t="On the Drowning Night, two years early, the Ferryman came for the Hall of Lamps. Wu Shen, Third Tide Lord. I spared him."),
    dict(v=("clip", "ep5", 560.0), dur=7.0, t=""),
    dict(v=("still", "refs/wushen", (0.5, 0.45, 1.0), (0.5, 0.4, 1.2)),
         t="I let him walk away, because in my first life he had found his daughter's lamp among the dead, and walked into the sea. I didn't want to see that twice."),
    dict(v=("still", "ep1/thumbnail_BEST", (0.79, 0.445, 2.4), (0.79, 0.435, 2.5)),
         t="And at the end of that night there was a new lamp in the hall. My name on it, in my master's handwriting. Thirty-two days of oil. Exactly the days she lost.",
         lamp=("BAI REN", "32 DAYS")),
    # ── episode 2 ──
    dict(v=("card", "EPISODE 2", "Nine Days"), pause=0.8, t="Episode two. Nine days."),
    dict(v=("still", "ep2/thumb_A", (0.5, 0.4, 1.7), (0.5, 0.36, 1.85)),
         t="I tried to pour the stolen oil back into her lamp. The Lamp said no. Then it showed me rule four.",
         sys=("RULE 4", ["Oil is conserved.", "A lamp can only be filled from another lamp."])),
    dict(v=("still", "ep2/thumb_C", (0.36, 0.65, 2.0), (0.38, 0.62, 2.15)),
         t="Day by day, I counted. Nine days to the banquet. Nine days to the cup."),
    dict(v=("still", "refs/tao", (0.5, 0.45, 1.0), (0.5, 0.4, 1.2)),
         t="Tao Ming asked me a kind question every day. Where I'd learned to fight. Where I went at night. I answered every one with a lie."),
    dict(v=("still", "refs/moling", (0.5, 0.4, 1.0), (0.5, 0.35, 1.15)),
         t="The Drowned Bride of the cult came to Moonwell for one lamp. Mine. She left with less water than she came with."),
    dict(v=("still", "refs/eel", (0.5, 0.45, 1.0), (0.5, 0.4, 1.2)),
         t="The cult sent scouts too. The Eel. Masked, wet, always low to the ground. Black Undertow, a whip of water with silver foam in it."),
    dict(v=("still", "ep2/thumb_B", (0.25, 0.38, 2.1), (0.26, 0.35, 2.2)),
         t="A Golden Ledger heir came to buy our sect's children against our debts. He learned that a servant's broom has three forms."),
    dict(v=("still", "refs/yanshu", (0.5, 0.45, 1.0), (0.5, 0.4, 1.2)),
         t="And the Patriarch began to change his questions. He read ahead, the way I did. He just read a different book."),
    dict(v=("still", "ep2/thumbnail_BEST", (0.79, 0.445, 2.4), (0.79, 0.435, 2.5)),
         t="And on day nine, Yin Yu delivered a letter from a sender who doesn't exist yet. It was in my handwriting. It said, don't give it back."),
    # ── episode 3 ──
    dict(v=("card", "EPISODE 3", "The Iron Crane Banquet"), pause=0.8, t="Episode three. The Iron Crane Banquet."),
    dict(v=("still", "ep3/thumb_A", (0.5, 0.4, 1.7), (0.5, 0.36, 1.85)),
         t="I took my master's seat at the banquet. Her sword. Her cup. The System warned me it was lethal.",
         sys=("WARNING", ["Lethal oil detected.", "We strongly advise against drinking."])),
    dict(v=("still", "ep3/thumb_B", (0.25, 0.38, 2.1), (0.26, 0.35, 2.2)),
         t="I drank it anyway. Then I drugged her tea, so she would stay home and live."),
    dict(v=("still", "ep3/thumb_C", (0.62, 0.7, 1.7), (0.6, 0.68, 1.85)),
         t="Then I rode to the Crane's gate with her Red Kite sword on my back and seven hours to live."),
    dict(v=("still", "refs/jun", (0.5, 0.45, 1.0), (0.5, 0.4, 1.18)),
         t="Lu Jun held the stairs of a flooded inn with a fistful of paper ducks. Feng Tai brought a fourth wing to an honourable duel."),
    dict(v=("still", "refs/feng_full", (0.5, 0.35, 1.05), (0.5, 0.3, 1.2)),
         t="Years ago my master had beaten Feng Tai's father in a duel, and given him back his sword. The Crane remembered that."),
    dict(v=("still", "refs/feng", (0.5, 0.45, 1.0), (0.5, 0.4, 1.18)),
         t="And when her lamp ran down to four minutes, the answer came from the last person I expected. A Crane doesn't get robbed, he said. A Crane gives.",
         sys=("TRANSFER COMPLETE", ["Donor: Feng Tai · 1 year", "Hu Lan: alive."])),
    dict(v=("still", "ep3/thumbnail_BEST", (0.76, 0.38, 2.05), (0.75, 0.34, 2.15)),
         t="She lived past the day she died. But the hand that poured her poison wore a black glove. On our mountain, only one man wears black gloves."),
    # ── episode 4 ──
    dict(v=("card", "EPISODE 4", "Jade Rain"), pause=0.8, t="Episode four. Jade Rain."),
    dict(v=("clip", "ep4", 0.5), t="Senior Brother Tao Ming. The kindest man on the mountain. He taught me to sweep."),
    dict(v=("clip", "ep4", 240.0), t="A Censor's nephew learned not to stand on a servant's path. Two buckets. One very wet afternoon."),
    dict(v=("clip", "ep4", 390.0), t="I built a trap out of three lies. Somebody else turned it into a choice. Save my best friend, or catch my brother."),
    dict(v=("clip", "ep4", 780.0), t="Lu Jun guarded a lamp that wasn't there, at the top of a bell tower, against the Eel."),
    dict(v=("clip", "ep4", 820.0), dur=6.5, t=""),
    dict(v=("clip", "ep4", 960.0), t="At midnight the rain stopped in the air, and turned to jade. My brother fought me with everything he had."),
    dict(v=("clip", "ep4", 1010.0), dur=8.0, t=""),
    dict(v=("clip", "ep4", 1100.0), t="I won. I forgave him. I didn't know yet why he'd done it."),
    dict(v=("clip", "ep4", 1150.0), dur=7.0, t=""),
    dict(v=("clip", "ep4", 1490.0), t="His mother. Asleep in a bubble of air at the bottom of the sea, held hostage by Yan Shu.",
         lamp=("TAO MEI-LIN", "9 DAYS")),
    dict(v=("clip", "ep4", 1518.0), t="Nine days, the Patriarch told him. At the Nine Peaks qualifiers, bring me the Keeper's lamp."),
    # ── episode 5 ──
    dict(v=("card", "EPISODE 5", "The Ferry Goes Back"), pause=0.8, t="Episode five. The Ferry Goes Back."),
    dict(v=("clip", "ep5", 1.0), t="Only one boat could reach the bottom of the sea. It belonged to the man who once drowned our Hall of Lamps."),
    dict(v=("clip", "ep5", 186.0), t="At Willow Ferry I met a little girl who folds paper boats for the dead. Ah-Mei. The Ferryman's daughter."),
    dict(v=("clip", "ep5", 640.0), t="Wu Shen wanted a duel on a boat the length of a coffin. I stood on his boat until he took me where I needed to go."),
    dict(v=("clip", "ep5", 820.0), dur=7.0, t=""),
    dict(v=("clip", "ep5", 700.0), dur=7.0, t=""),
    dict(v=("clip", "ep5", 650.0), t="Last Crossing. His strongest stroke leaves him blind for three breaths. I knew that. I used two of them to talk."),
    dict(v=("clip", "ep5", 1235.0), t="Under the Drowned Gate there was a hall of lamps, like ours. Hundreds of sleepers. Every one with a white crescent on their palm."),
    dict(v=("clip", "ep5", 1000.0), dur=7.5, t=""),
    dict(v=("clip", "ep5", 1265.0), t="The Patriarch drowns the chosen before their full moon. Heaven can't see under the sea. He calls it saving them."),
    dict(v=("clip", "ep5", 1290.0), t="Old Gao, the harbor man, had sold us to the cult. Not for silver. So his chosen brother could keep sleeping under the sea."),
    dict(v=("clip", "ep5", 1100.0), dur=7.0, t=""),
    dict(v=("clip", "ep5", 1415.0), t="We brought Tao's mother home. He held her like a lamp in the wind. With both hands. Without gloves."),
    dict(v=("clip", "ep5", 1440.0), t="He asked what he owed me. I said, pour the tea tomorrow, with your right hand. For three years he'd poured with his left, to keep the cult's brand away from the cups."),
    dict(v=("clip", "ep5", 1508.0), t="Then, two bays north, a pillar of white light went up from the beach to the moon. Ascension. An honour."),
    dict(v=("clip", "ep5", 1528.0), t="A fisherman named Lu Hai. Forty-three years of oil. I watched it leave him, in a thread, the way a wick drinks. And the moon got a little brighter.",
         sys=("ASCENSION COMPLETE", ["Lu Hai · 43 years", "Thank you for your contribution!"])),
    dict(v=("clip", "ep5", 1590.0), t="Heaven doesn't take the worthy. It takes the full ones."),
    dict(v=("clip", "ep5", 1545.0), t="Contribution, the Lamp called it. Thank you for your contribution. It always said my flame was very important to it. I'd never asked who us was."),
    dict(v=("clip", "ep5", 1563.0), t="And on the jetty, Ah-Mei was asleep with a paper boat in her hand. Her palm was glowing.",
         sys=("REMINDER", ["Upcoming Ascension: Ah-Mei · 61 years", "Scheduled: 7 days"])),
    dict(v=("still", "refs/ahmei", (0.5, 0.45, 1.0), (0.5, 0.4, 1.22)),
         t="Sixty-one years of oil in one small girl. Seven days. Now six. And the cult wants my lamp before the day is out.",
         lamp=("AH-MEI", "6 DAYS")),
    dict(v=("card", "NOW", "Day 6 · The Nine Peaks Qualifiers"), pause=1.5,
         t="That was yesterday. Today the Nine Peaks qualifiers begin. And Heaven keeps its appointments."),
]


def main():
    sys.path.insert(0, str(LK / "src"))
    cue = {"name": "recap6", "dur": 0, "music": [], "amb": [], "sfx": [], "lines": []}
    # durations come from the voices: synthesize through make_audio once with provisional times
    t = 2.5
    gen = []
    import os
    os.environ.setdefault("EP", "1")
    import voices as V
    import audio as A
    vox = HERE / "public" / "recap6" / "vox"
    vox.mkdir(parents=True, exist_ok=True)
    for i, r in enumerate(R):
        lid = f"r6_{i:02d}"
        if not r["t"]:
            gen.append({"id": lid, "from": int(round(t * 60)), "voice": int(round(t * 60)), "to": int(round((t + r["dur"]) * 60)), "v": r["v"], "beat": True})
            t += r["dur"]
            continue
        wav = vox / f"{lid}.wav"
        tag = wav.with_suffix(".txt")
        if wav.exists() and tag.exists() and tag.read_text() == r["t"] + "Narrator":
            x = A.read_wav(wav)
        else:
            raw, _ = V.synth_raw(lid, "Narrator", r["t"], "cold")
            x = V.process(raw, "Narrator", "cold")
            A.write_wav(wav, x)
            tag.write_text(r["t"] + "Narrator")
        d = len(x) / A.SR
        pre = r.get("pause", 0.0)
        t += pre
        cue["lines"].append({"id": lid, "speaker": "Narrator", "emotion": "cold", "text": r["t"], "at": round(t, 3)})
        g = {"id": lid, "from": int(round((t - pre) * 60)), "voice": int(round(t * 60)), "to": int(round((t + d) * 60)), "v": r["v"]}
        if "sys" in r:
            g["sys"] = r["sys"]
        if "lamp" in r:
            g["lamp"] = r["lamp"]
        gen.append(g)
        t += d + 0.75
    total = t + 6.0
    # shots last until the next one starts
    for a, b in zip(gen, gen[1:]):
        a["to"] = b["from"]
    gen[-1]["to"] = int(total * 60)
    cue["dur"] = round(total, 2)
    cue["music"] = [
        {"mood": "lament", "at": 0.0, "dur": round(total * 0.45, 2), "gain": 0.42, "seed": 61},
        {"mood": "mystery", "at": round(total * 0.45 - 1, 2), "dur": round(total * 0.55 + 1, 2), "gain": 0.42, "seed": 62},
    ]
    cue["amb"] = [{"kind": "night_calm", "at": 0.0, "dur": round(total, 2), "gain": 0.35}]
    cue["sfx"] = [{"name": "chime", "at": round(g["voice"] / 60 - 0.2, 2), "gain": 0.5} for g in gen if "sys" in g]
    cue["sfx"] += [{"name": "bell_far", "at": round(g["from"] / 60, 2), "gain": 0.5} for g in gen if g["v"][0] == "card"]
    (HERE / "tools" / "cues" / "recap6.json").write_text(json.dumps(cue, indent=1, ensure_ascii=False))
    (HERE / "src" / "gen").mkdir(exist_ok=True)
    (HERE / "src" / "gen" / "recap6.json").write_text(json.dumps({"frames": int(total * 60), "shots": gen}, ensure_ascii=False))
    print(f"recap: {len(R)} lines, {total / 60:.2f} min")

    # stills + clips into public/recap (clips: 9 s windows, muted, 24 fps)
    pub = HERE / "public" / "recap"
    pub.mkdir(parents=True, exist_ok=True)
    for g in gen:
        v = g["v"]
        if v[0] == "still":
            src = (LK / "build" / f"{v[1]}.png") if v[1].startswith("refs/") else (OUT / (v[1].replace("ep1/", "") + ".jpg") if v[1].startswith("ep1/") else OUT / f"{v[1]}.jpg")
            dst = pub / (v[1].replace("/", "_") + src.suffix)
            if not dst.exists():
                dst.write_bytes(src.read_bytes())
            g["src"] = "recap/" + dst.name
        elif v[0] == "clip":
            dur = (g["to"] - g["from"]) / 60 + 0.5
            name = f"{v[1]}_{int(v[2])}_{int(dur * 10)}.mp4"
            dst = pub / name
            if not dst.exists():
                src = OUT / v[1] / f"The_Lamp_Keeper_Returns_{v[1].capitalize()}.mp4"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(v[2]), "-i", str(src), "-t", f"{dur:.2f}", "-an",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(dst)], check=True)
            g["src"] = "recap/" + name
    (HERE / "src" / "gen" / "recap6.json").write_text(json.dumps({"frames": int(total * 60), "shots": gen}, ensure_ascii=False))


if __name__ == "__main__":
    main()
