"""YouTube package for Episode 4 (used by src/docs.py when EP=4)."""

CHAPTERS = [("s01", "Jade rain"), ("s03", "Tomorrow"), ("s04", "The broom"), ("s05", "Fight: the Censor's nephew"),
            ("s06", "Three lies"), ("s07", "The kindest man"), ("s08", "Two doors"), ("s09", "Fight: the bell tower"),
            ("s10", "The courier on the roof"), ("s11", "Fight: Jade Rain"), ("s12", "The hook in the H"),
            ("s13", "Morning tea"), ("s14", "The basin")]


def text(ch, endlen):
    return f"""# YouTube package — Episode 4

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. The Traitor Taught Me to Sweep | The Lamp Keeper Returns Ep4  (58)
2. The Lamp Keeper Returns — Episode 4: Jade Rain  (46)
3. He Set a Trap for His Own Brother. The Villain Set a Better One | Ep4  (68)
4. Servant With Two Buckets Humiliates the Censor's Nephew | Lamp Keeper Ep4  (70)
5. Jade Rain: The Kindest Man on the Mountain | Lamp Keeper Ep4  (59)

**Pick → `The Traitor Taught Me to Sweep | The Lamp Keeper Returns Ep4`** — the episode's emotional core in seven words (betrayal by family), a line that creates a question, honest to the plot, series name for search.

## Description (paste as is)
The hand that poured Hu Lan's poison wore a black glove. On Moonwell's mountain, only one man wears black gloves — the kindest man Bai Ren has ever known.

Ren builds a trap out of three lies. Somebody else turns it into a choice: save his best friend, or catch his brother.

A Censor's nephew learns not to stand on a servant's path. Lu Jun guards a lamp that isn't there. And at midnight the rain stops in the air… and turns to jade.

📜 THE LAMP KEEPER RETURNS — an original murim / cultivation regression series.
Start from Episode 1, “Forty-One Days”. Previously: Episode 3, “The Iron Crane Banquet”.
Next: Episode 5 — “The Ferry Goes Back”.

⏱ Chapters
{ch}

🔥 Subscribe and mind the flame, Keeper.
💬 Would you have forgiven Tao? Tell me in the comments — I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #animerecap #system #donghua #TheLampKeeperReturns

Story, characters and world are original. Visuals, voices and music were made with AI tools and procedural audio, then written, edited and directed for this series.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, op mc, traitor, betrayal, time travel, second chance, sect, martial arts anime, the lamp keeper returns, lamp keeper, episode 4, jade rain, anime story, animated series, original series

## Thumbnail
**Use `thumbnail_BEST.jpg` (variant B)** — Ren | Tao in the rain, "THE TRAITOR IS FAMILY". Two faces, one emotional question, readable at phone size. A (Tao in the frozen jade rain) is the A/B-test alternative; C (the Censor's nephew covered in his own ink) is the comedy option.

## Trailer — YouTube Short (`trailer_shorts.mp4`, 1080×1920)
**Title:** He taught me to sweep. Now he's in my way. 🌧️ The Lamp Keeper Returns Ep4 #shorts
**Description:** The rain stopped in the air — and turned to jade. Full episode on the channel — “Jade Rain”. #murim #manhua #donghua #anime #shorts
Upload it as a Short, then in Studio set **Related video → Episode 4** so the Short links straight to the full episode. Same AI disclosure (Yes).

## AI-content disclosure (YouTube Studio → Details → “Altered or synthetic content”)
Select **Yes** (synthetic voices and AI-generated images). Disclosure does not hurt reach; keep the last line of the description.
Also: **Made for kids → No**, **Category → Film & Animation**, add this video to the **“The Lamp Keeper Returns” playlist** after Episode 3, put the end screen elements over the end card (Episode 5 / playlist on the left frame, subscribe on the circle, 0:{endlen:02d} long), and pin a comment linking Episode 1. Upload `episode4_en.srt` as English captions if you prefer closed captions over the burned-in ones.
"""
