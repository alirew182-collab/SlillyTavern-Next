"""YouTube package for Episode 6 (used by src/docs.py when EP=6)."""

CHAPTERS = [("s01", "The unknown sword"), ("s03", "Six days"), ("s04", "The letter"), ("s04b", "The well"),
            ("s05", "The road to Cloudstep"), ("s06", "The girl with the hawthorn"), ("s07", "Registration"),
            ("s08", "Fight: the ink vat"), ("s09", "The Abacus Sword"), ("s10", "The banker's offer"),
            ("s11", "Fight: the inn at night"), ("s12", "The Moon Account"), ("s12b", "Paper boats"),
            ("s13", "Day two"), ("s14", "Fight: the ninth seat"), ("s15", "The price"), ("s16", "No lamp")]


def text(ch, endlen):
    return f"""# YouTube package — Episode 6

## Series title
**The Lamp Keeper Returns**

## Episode title options (≤70 chars)
1. She Wasn't in My Past Life. Three Strikes. | Lamp Keeper Ep6  (61)
2. The Lamp Keeper Returns — Episode 6: Nine Peaks: Qualifiers  (59)
3. Servant Puts a Noble in the Ink Vat, Then Meets a Sword With No Fate  (68)
4. The Bank That Keeps Heaven's Books | The Lamp Keeper Returns Ep6  (65)
5. "Paying in Full" — the Swordswoman Who Counts Strokes | Lamp Keeper Ep6  (70)

**Pick → `She Wasn't in My Past Life. Three Strikes. | Lamp Keeper Ep6`**. It gives the regression hook in six words (the future is breaking) and the episode's signature line, it matches the thumbnail word for word, and it doesn't spoil the twist.

## Description (paste as is)
Six days. That's how long the System gave a little girl who folds paper boats for the dead.

To read the book where Heaven's schedule is written, Bai Ren has to win a seat at the Nine Peaks qualifiers. The bracket is full of names he remembers from his first life, plus one he doesn't: Xue Ning, a Golden Ledger swordswoman who counts her strokes on an abacus and has never needed more than three.

Also on the program: a censor's nephew, a vat of registration ink, a very aggressive duck, a banker who knows too much, and a midnight ambush at the worst inn on the mountain.

📜 THE LAMP KEEPER RETURNS: an original murim / cultivation regression series.
Start from Episode 1, "Forty-One Days". Previously: Episode 5, "The Ferry Goes Back".
Next: Episode 7, "Nine Peaks: Finals".

🎬 New from this episode: real 2D cut-out animation. The characters are rigged drawings that breathe, blink, talk and fight frame by frame.

⏱ Chapters
{ch}

🔥 Subscribe, and mind the flame, Keeper.
💬 Who do you think paid for Ren's miracles? Tell me in the comments. I read them all.

#murim #manhua #regression #cultivation #wuxia #anime #donghua #system #TheLampKeeperReturns

The story, characters and world are original. Character art and backgrounds were drawn with AI image tools and then rigged and animated frame by frame (cut-out animation, no AI video). The voices are synthetic and the music is procedural.

## Tags (paste into the Tags field)
murim, murim regression, regressor, return of the, cultivation anime, wuxia, xianxia, donghua, manhua, manhwa recap, system anime, op mc, tournament arc, sword fight, swordswoman, young master humiliated, time travel, second chance, sect, martial arts anime, 2d animation, the lamp keeper returns, lamp keeper, episode 6, nine peaks qualifiers, animated series, original series

## Thumbnail
**Use `thumbnail_BEST.jpg` (variant A)**: Xue Ning in close-up holding the gold abacus, with the text "SHE WASN'T IN MY PAST LIFE". It shows a new face and a clear mystery, and the text matches the chosen title. Variant B (Ren catching the blade with flaming palms, "THREE STRIKES") is the action alternative for an A/B test. Variant C (Gu Shan dripping with ink) is the comedy option.

## Trailer: YouTube Short (`trailer_shorts.mp4`, 1080×1920)
**Title:** She's never needed more than three strikes. Then she met me. ⚔️ The Lamp Keeper Returns Ep6 #shorts
**Description:** A sword that never existed in my past life. Full episode on the channel: "Nine Peaks: Qualifiers". #murim #manhua #donghua #anime #shorts
Upload it as a Short, then in Studio set **Related video → Episode 6** so the Short links straight to the full episode. Use the same AI disclosure (Yes).

## AI-content disclosure (YouTube Studio → Details → "Altered or synthetic content")
Select **Yes**: the voices are synthetic and the drawings were made with AI image tools. Disclosing doesn't hurt reach. Keep the last line of the description.
Other settings:
- **Made for kids:** No.
- **Category:** Film & Animation.
- **Playlist:** add the video to "The Lamp Keeper Returns" after Episode 5.
- **End screen:** put the elements over the end card. The left frame is Episode 7 or the playlist, the circle is Subscribe, and the end card runs 0:{endlen:02d}.
- **Pinned comment:** link Episode 1.
- **Captions:** upload `episode6_en.srt` as English captions if you'd rather have closed captions than the burned-in ones.
"""
