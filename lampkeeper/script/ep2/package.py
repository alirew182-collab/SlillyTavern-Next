"""YouTube package for Episode 2 (used by src/docs.py when EP=2)."""

CHAPTERS = [("s01", "Day eight — the Drowned Bride"), ("s03", "Day one — no returns"), ("s03b", "Her handwriting"),
            ("s04", "Brooms"), ("s05", "Fight: the Golden Ledger"), ("s06", "Day three — a kind question"),
            ("s07", "Salt on the roof"), ("s08", "Rule four"), ("s09", "The Patriarch changes the question"),
            ("s09b", "Forty jars"), ("s10", "Duel: touch my sleeve"), ("s10b", "Day six — Confirm?"),
            ("s11", "The courier"), ("s12", "Day seven — gloves"), ("s12b", "Why the Red Kite quit"),
            ("s13", "Fight: the Drowned Bride"), ("s14", "Day nine — the letter")]


def text(ch, endlen):
    return f"""# YouTube package — Episode 2

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. Steal a Life to Save Hers? | The Lamp Keeper Returns Ep2  (55)
2. The Lamp Keeper Returns — Episode 2: Nine Days  (46)
3. Cracked-Dantian Servant Makes the Gold Heir Kneel in Mud | Ep 2  (63)
4. The Oil Has to Come From Somewhere… | Lamp Keeper Returns Ep2  (60)
5. A Drowned Bride Hunts His Lamp — 9 Days Left | Lamp Keeper Ep2  (62)

**Pick → `Steal a Life to Save Hers? | The Lamp Keeper Returns Ep2`** — the episode's real moral hook (rule four: oil is conserved), a question that begs a click, honest to the plot, series name for search.

## Description (paste as is)
Nine days until the Iron Crane banquet. Nine days until someone pours poison into Hu Lan's cup.
Bai Ren tries to give the stolen oil back — and the Lamp says no. Then it shows him rule four: a lamp can only be filled from another lamp. Somebody always pays.

A gold-ledger heir comes to buy the sect's children. A drowned bride comes for Ren's lamp. A kind brother keeps asking the wrong question. And on day nine, a letter arrives… in Ren's own handwriting.

📜 THE LAMP KEEPER RETURNS — an original murim / cultivation regression series.
Missed Episode 1? Watch “Forty-One Days” first.
Next: Episode 3 — “The Iron Crane Banquet”.

⏱ Chapters
{ch}

🔥 Subscribe and mind the flame, Keeper.
💬 Would YOU take Feng Tai's oil to save her? Comment your answer — I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #animerecap #system #donghua #TheLampKeeperReturns

Story, characters and world are original. Visuals, voices and music were made with AI tools and procedural audio, then written, edited and directed for this series.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, op mc, revenge story, time travel, second chance, sect, martial arts anime, the lamp keeper returns, lamp keeper, episode 2, drowned bride, anime story, animated series, original series

## Trailer — YouTube Short (`trailer_shorts.mp4`, 1080×1920)
**Title:** Whose oil are you burning? 🔥 The Lamp Keeper Returns Ep2 #shorts
**Description:** Nine days to save her. Rule four: a lamp can only be filled from another lamp. Full episode on the channel — “Nine Days”. #murim #manhua #donghua #anime #shorts
Upload it as a Short, then in Studio set **Related video → Episode 2** so the Short links straight to the full episode. Same AI disclosure (Yes).

## AI-content disclosure (YouTube Studio → Details → “Altered or synthetic content”)
Select **Yes** (synthetic voices and AI-generated images). Disclosure does not hurt reach; keep the last line of the description.
Also: **Made for kids → No**, **Category → Film & Animation**, add this video to a **“The Lamp Keeper Returns” playlist** right after Episode 1, put the end screen elements over the end card (Episode 3 / playlist on the left frame, subscribe on the circle, 0:{endlen:02d} long), and pin a comment linking Episode 1. Upload `episode2_en.srt` as English captions if you prefer closed captions over the burned-in ones.
"""
