"""YouTube package for Episode 7 (used by src/docs.py when EP=7)."""

CHAPTERS = [("s01", "The lantern arena"), ("s03", "Four days"), ("s04", "Fold the flame"), ("s05", "The letter"),
            ("s06", "Fight: the lotus heir"), ("s07", "The man from the north"), ("s08", "The Ledger Tower"),
            ("s09", "Fight: nine floors down"), ("s10", "The handwriting"), ("s11", "The night before"),
            ("s11b", "The master's arm"), ("s12", "Stroke nine hundred"), ("s13", "Final: the Collector"),
            ("s14", "Early collection"), ("s15", "The north stairs")]


def text(ch, endlen):
    return f"""# YouTube package — Episode 7

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. He Collects Debts in Years. I Owe Sixty-One. | Lamp Keeper Ep7  (64)
2. The Lamp Keeper Returns — Episode 7: Nine Peaks: Finals  (55)
3. One-Armed Master Clears Nine Floors, Then the Coin-Masked Champion Arrives  (70)
4. Stroke Nine Hundred | The Lamp Keeper Returns Ep7  (49)
5. Lose and She Lives. Win and She Pays. | The Lamp Keeper Returns Ep7  (67)

**Pick → `He Collects Debts in Years. I Owe Sixty-One. | Lamp Keeper Ep7`**. It names the villain and the stakes in nine words, it uses a number that makes people curious, it matches the thumbnail, and it hides both twists.

## Description (paste as is)
Four days. A little girl is folding paper lanterns, and a letter nobody wants to open is waiting on the windowsill.

The Nine Peaks finals are held at night under four thousand paper lanterns, and Bai Ren's opponent is the champion of the Golden Ledger House: a faceless man in a mask of coins who doesn't fight to win. He fights to collect.

Before the final come a Lotus Pavilion heir and a pond, a banquet on the ninth floor of the Ledger Tower with a very generous offer, nine floors of stairs with a one-armed master, and a letter written in handwriting that should not exist.

📜 THE LAMP KEEPER RETURNS: an original murim / cultivation regression series.
Start from Episode 1, "Forty-One Days". Previously: Episode 6, "Nine Peaks: Qualifiers".
Next: Episode 8, "The North Stairs".

🎬 This is real 2D cut-out animation. The characters are rigged drawings that breathe, blink, talk and fight frame by frame.

⏱ Chapters
{ch}

🔥 Subscribe, and mind the flame, Keeper.
💬 Would you have taken Jin Hao's offer? Tell me in the comments. I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #donghua #system #TheLampKeeperReturns

The story, characters and world are original. Character art and backgrounds were drawn with AI image tools and then rigged and animated frame by frame (cut-out animation, no AI video). The voices are synthetic and the music is procedural.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, tournament arc, tournament final, sword fight, one armed master, young master humiliated, masked villain, second chance, sect, martial art

## Thumbnail
**Use `thumbnail_BEST.jpg` (variant A)**: stroke nine hundred, one white cut across the frozen lantern arena, with the text "STROKE NINE HUNDRED". It's the episode's biggest image and the text works as a question. Variant B (the air clash under the falling lanterns) is the backup for a CTR test. Variant C (the cracked coin mask) is darker and reads worse at small sizes.

## Trailer: YouTube Short (`trailer_shorts.mp4`, 1080×1920)
**Title:** He doesn't fight to win. He fights to collect. 🪙 The Lamp Keeper Returns Ep7 #shorts
**Description:** Sixty-one years outstanding. Full episode on the channel: "Nine Peaks: Finals". #murim #manhua #donghua #anime #shorts
Upload it as a Short, then in Studio set **Related video → Episode 7** so the Short links straight to the full episode. Use the same AI disclosure (Yes).

## AI-content disclosure (YouTube Studio → Details → "Altered or synthetic content")
Select **Yes**: the voices are synthetic and the drawings were made with AI image tools. Disclosing doesn't hurt reach. Keep the last line of the description.
Other settings:
- **Made for kids:** No.
- **Category:** Film & Animation.
- **Playlist:** add the video to "The Lamp Keeper Returns" after Episode 6.
- **End screen:** put the elements over the end card. The left frame is Episode 8 or the playlist, the circle is Subscribe, and the end card runs 0:{endlen:02d}.
- **Pinned comment:** link Episode 1.
- **Captions:** upload `episode7_en.srt` as English captions if you'd rather have closed captions than the burned-in ones.
"""
