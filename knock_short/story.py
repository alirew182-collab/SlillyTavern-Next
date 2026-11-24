"""Story data shared by every step: concepts, the chosen script, shot plan."""

CONCEPTS = [
    {
        "title": "Three Knocks",
        "logline": "Grandma's only house rule: real people knock twice, never open for "
                   "three. At 3 AM something knocks three times with Mom's voice — and "
                   "the knocking turns out to be coming from inside the closet. The rule "
                   "was never about keeping it out.",
    },
    {
        "title": "The Night Clerk's List",
        "logline": "A new gas-station night clerk follows a laminated rule list "
                   "(don't sell to anyone who pays in wet coins...). The last rule "
                   "describes the clerk himself — he is what the customers were warned about.",
    },
    {
        "title": "Baby Monitor Static",
        "logline": "A dad hears a second voice on the baby monitor singing his "
                   "daughter's lullaby wrong. He runs upstairs; the crib is empty, and "
                   "the voice on the monitor is now downstairs, in the room he just left.",
    },
]

PICK_REASON = ("\"Three Knocks\" wins: a simple rule the viewer learns in 5 seconds, "
               "a sound-driven scare (knocks) that works great in audio, and a twist "
               "that flips the very first line, so the loop rewards an instant rewatch.")

# (line, shot id). Hook first; escalation roughly every 8–10 s; twist at the end
# recontextualizes the hook (the knocks came from INSIDE — it wants out).
LINES = [
    ("Someone knocked three times at 3 AM.", "front_door"),
    ("Grandma had one rule in this house.", "hallway"),
    ("Real people knock twice. Never open for three.", "note"),
    ("So I didn't move.", "bedroom"),
    ("Then my mom's voice came through the door.", "door_light"),
    ("Honey, it's freezing. Let me in.", "door_close"),
    ("Mom lives four hours away.", "window"),
    ("I texted her. Are you outside?", "phone_1"),
    ("She answered instantly. Don't open it. Check the peephole.", "phone_2"),
    ("The porch was empty.", "peephole"),
    ("But the knocking didn't stop.", "hallway_dark"),
    ("Because it wasn't coming from the front door.", "front_door_far"),
    ("It was coming from my closet.", "closet"),
    ("Knock. Knock. Knock.", "closet_close"),
    ("I called Mom. Her phone was off.", "phone_3"),
    ("So who was texting me?", "phone_4"),
    ("I scrolled up. Every message came from my own number.", "phone_5"),
    ("That's when I understood Grandma's rule.", "note_burn"),
    ("It was never about keeping it out.", "front_door_locks"),
    ("It was about keeping it in.", "closet_open"),
    ("And tonight, it knocked three times.", "closet_black"),
]

# Index of the twist line (scare frame + sting land on its last word).
TWIST_LINE = 19

RED_WORDS = {"knocked", "knock", "knock.", "three", "3", "never", "closet", "closet.",
             "freezing", "empty", "own", "number", "in", "inside", "dead", "off",
             "who", "it", "tonight"}
# 'it'/'in' only red in the twist lines (see captions logic)
RED_ONLY_IN_TWIST = {"it", "in", "tonight"}

VOICE = "en-US-ChristopherNeural"
RATE = "-5%"
PITCH = "-6Hz"
