"""YouTube package for Episode 3 (used by src/docs.py when EP=3)."""

CHAPTERS = [("s01", "The cup"), ("s03", "Day nine — the tea"), ("s04", "The ribbon"),
            ("s05", "Fight: the Iron Crane gate"), ("s06", "Forty jars"), ("s07", "Seven hours"),
            ("s08", "Let him pour"), ("s09", "The toast in the dark"), ("s10", "Duel: Fourth Wing"),
            ("s11", "The ride"), ("s12", "Fight: the inn at Crane Ford"), ("s13", "A Crane gives"),
            ("s14", "Black gloves")]


def text(ch, endlen):
    return f"""# YouTube package — Episode 3

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. He Knew It Was Poison. He Drank It Anyway. | Lamp Keeper Ep3  (61)
2. The Lamp Keeper Returns — Episode 3: The Iron Crane Banquet  (59)
3. Servant Takes His Master's Seat at the Poison Banquet | Ep 3  (60)
4. The System Said Don't Drink. | The Lamp Keeper Returns Ep3  (58)
5. Broom Form: Mopping — Gold Heir Goes in the Pond | Lamp Keeper Ep3  (66)

**Pick → `He Knew It Was Poison. He Drank It Anyway. | Lamp Keeper Ep3`** — the episode's cold open in one line, a decision the viewer wants explained, honest to the plot, series name for search.

## Description (paste as is)
In his first life, Hu Lan drank her death at the Iron Crane banquet. This time Bai Ren takes her seat, her sword and her cup — and the System warns him: lethal oil.

He drinks it anyway.

A gold-ledger heir learns three broom forms the wet way. Feng Tai brings a fourth wing to an honourable duel. Lu Jun holds the stairs of a flooded inn with a fistful of paper ducks. And when the oil runs out, the answer comes from the last person Ren expected.

📜 THE LAMP KEEPER RETURNS — an original murim / cultivation regression series.
Start from Episode 1, “Forty-One Days”, then Episode 2, “Nine Days”.
Next: Episode 4 — “Jade Rain”.

⏱ Chapters
{ch}

🔥 Subscribe and mind the flame, Keeper.
💬 Who poured the cup? Put your guess in the comments — I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #animerecap #system #donghua #TheLampKeeperReturns

Story, characters and world are original. Visuals, voices and music were made with AI tools and procedural audio, then written, edited and directed for this series.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, op mc, revenge story, time travel, second chance, sect, martial arts anime, poison banquet, the lamp keeper returns, lamp keeper, episode 3, iron crane, anime story, animated series, original series

## Thumbnail
**Use `thumbnail_BEST.jpg` (variant B)** — Ren with the cup | Feng reaching to stop him, "HE KNEW IT WAS POISON". Two faces, one clear question, readable at phone size. A (Ren drinking, "LETHAL OIL. HE DRANK IT.") is the A/B-test alternative; C (Jin Hao in the pond) is a comedy option.

## Trailer — YouTube Short (`trailer_shorts.mp4`, 1080×1920)
**Title:** The System said DON'T drink it ☠️ The Lamp Keeper Returns Ep3 #shorts
**Description:** One banquet. One cup. He knew it was poison. Full episode on the channel — “The Iron Crane Banquet”. #murim #manhua #donghua #anime #shorts
Upload it as a Short, then in Studio set **Related video → Episode 3** so the Short links straight to the full episode. Same AI disclosure (Yes).

## AI-content disclosure (YouTube Studio → Details → “Altered or synthetic content”)
Select **Yes** (synthetic voices and AI-generated images). Disclosure does not hurt reach; keep the last line of the description.
Also: **Made for kids → No**, **Category → Film & Animation**, add this video to the **“The Lamp Keeper Returns” playlist** after Episode 2, put the end screen elements over the end card (Episode 4 / playlist on the left frame, subscribe on the circle, 0:{endlen:02d} long), and pin a comment linking Episode 1. Upload `episode3_en.srt` as English captions if you prefer closed captions over the burned-in ones.
"""
