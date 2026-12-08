#!/usr/bin/env python3
"""Episode 6 — "Unwritten" (Season 2 opener). Writes shotlist.json and script.md.

Each shot: id, plan, dur (target seconds), kf (first keyframe tags), ref (character ref key or None),
kf_end (optional last keyframe tags), motion (LTX prompt: concrete movement + camera), lines, overlay, sfx.
{me}/{hero}/{ym}/{maid} expand to the character tags below.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAST = {
    "me": "1boy, solo, young man, black hair, messy hair bun, brown eyes, tired, half-closed eyes, plain grey-blue hanfu",
    "hero": "1boy, solo, young man, very long black hair, high ponytail, golden eyes, white hanfu with gold trim",
    "ym": "1boy, solo, young man, purple hanfu with gold embroidery, small gold crown, violet eyes, black hair",
    "maid": "1girl, solo, young woman, brown hair, low ponytail, plain beige servant hanfu, white apron",
}
LOOK = {
    "me": "a young man with black hair in a messy bun and a plain grey-blue robe",
    "hero": "a young man with a very long black ponytail, golden eyes and a white robe with gold trim",
    "ym": "a young man in a purple and gold robe with a small gold crown",
    "maid": "a young woman with a brown low ponytail, beige servant robe and white apron",
}
TAIL = "Clean lineart, cel shading, consistent face, 2D anime."


def M(text):
    """Motion prompt with character looks expanded."""
    for k, v in LOOK.items():
        text = text.replace("{" + k + "}", v)
    return f"2D anime animation. {text} {TAIL}"


def L(who, text):
    return {"who": who, "text": text}


SHOTS = [
    # ---- HOOK ----
    dict(id="s01", plan="extreme close-up", dur=3.6, ref=None,
         kf="close-up of a young man's hand, half of the hand is an unfinished pencil sketch on paper, other half fully coloured, grey-blue sleeve, wooden noodle counter, steam, morning light",
         motion=M("Close-up of a hand over a noodle counter. Grey pencil sketch lines slowly creep up the fingers, the colour fades from the fingertips, the fingers twitch nervously. Steam drifts past. Static camera."),
         lines=[L("narrator", "[deadpan] Season two, day one. My hand is a pencil sketch.")], sfx=["pencil_scratch"], fx="sketch_wipe"),
    dict(id="s02", plan="medium close-up", dur=2.6, ref="me",
         kf="{me}, shocked, wide eyes, raising his own hand in front of his face, upper body, noodle shop, morning, steam",
         motion=M("{me} stares at his own raised hand, his eyes go wide in shock, he slowly brings the hand closer to his face and leans back. Steam in the background. Slow push in."),
         lines=[L("narrator", "[panicked] That's... not a good sign.")]),
    dict(id="s03", plan="wide establishing", dur=3.2, ref=None,
         kf="small chinese noodle shop at the foot of a mountain, wooden sign, red paper lanterns, steam from pots, morning sun, no humans, scenery",
         motion=M("A small noodle shop at the foot of a misty mountain at sunrise. Red lanterns sway in the breeze, steam rises from the pots, morning birds fly across the sky. Slow crane up."),
         lines=[], overlay="title", sfx=["title_sting"]),
    # ---- SHOP ----
    dict(id="s04", plan="medium", dur=2.2, ref="maid",
         kf="{maid}, holding a mop, deadpan, half-closed eyes, glancing to the side, noodle shop interior, morning",
         motion=M("{maid} stops mopping the floor, leans on the mop handle and slowly turns her head to look at someone, deadpan, she blinks once. Static camera."),
         lines=[L("stranger_girl", "[deadpan] That's new.")]),
    dict(id="s05", plan="medium close-up", dur=2.0, ref="me",
         kf="{me}, worried, holding up his left hand toward viewer, upper body, noodle shop interior, morning",
         motion=M("{me} holds his hand up toward the camera, worried, and asks a question, his mouth moving, eyebrows raised. Slight handheld sway."),
         lines=[L("narrator", "[nervous] Is it bad?")]),
    dict(id="s06", plan="close-up", dur=3.0, ref="maid",
         kf="{maid}, leaning on a mop, deadpan, talking, upper body, noodle shop interior, morning light",
         motion=M("{maid} leans her chin on the mop handle and talks calmly, her mouth moving, she shrugs one shoulder. A strand of hair moves. Static camera, slow push in."),
         lines=[L("stranger_girl", "[flat] It means nobody's drawing you anymore.")]),
    dict(id="s07", plan="wide", dur=4.6, ref="me",
         kf="{me}, standing in a noodle shop, the room behind him is an unfinished pencil sketch on white paper, half coloured, full body",
         motion=M("{me} stands in a noodle shop while the room behind him fades into a grey pencil sketch on white paper, the colours drain away from the walls one by one, he looks around nervously. Slow pull back."),
         lines=[L("system", "[excited] Ding! Warning: host has no script. Background budget: zero!")],
         overlay="sys_warning", sfx=["ding"], fx="sketch_edges"),
    dict(id="s08", plan="close-up", dur=1.8, ref="me",
         kf="{me}, annoyed, flat expression, half-closed eyes, close-up, noodle shop",
         motion=M("{me} looks up at something floating, annoyed and flat, and says a short line, his mouth moving. He blinks slowly. Static camera."),
         lines=[L("narrator", "[flat] I'm not your host.")]),
    # ---- YOUNG MASTER ----
    dict(id="s09", plan="medium", dur=2.8, ref="ym",
         kf="{ym}, laughing, pointing, washing dishes at a wooden tub, soap bubbles, rolled up sleeves, noodle shop kitchen",
         motion=M("{ym} stands at a wooden tub full of dishes and soap bubbles, throws his head back laughing and points at someone with a wet hand, bubbles fly. Static camera."),
         lines=[L("young_master", "[laughs] Ha! Even the art team forgot you!")]),
    dict(id="s10", plan="close-up", dur=2.0, ref=None,
         kf="small golden crown falling into a wooden tub of soapy water, splash, soap bubbles, dishes, close-up, no humans",
         motion=M("A small golden crown slips and falls into a wooden tub of soapy dish water with a big splash, water and bubbles burst upward in slow motion. Static camera."),
         lines=[L("young_master", "[shocked] My crown!")], sfx=["splash"]),
    # ---- PROTAGONIST ----
    dict(id="s11", plan="medium full", dur=3.4, ref="hero",
         kf="{hero}, standing in a doorway, backlit, golden glow, wind, serious, noodle shop entrance, morning",
         motion=M("{hero} steps through the doorway of the noodle shop, golden light glowing around him, his long ponytail and sleeves blowing in the wind, he looks ahead seriously and speaks. Slow push in."),
         lines=[L("protagonist", "[calm] The world is wrong around you, brother.")], sfx=["shine"]),
    dict(id="s12", plan="close-up", dur=1.9, ref="me",
         kf="{me}, deadpan, half-closed eyes, unimpressed, close-up, noodle shop",
         motion=M("{me} gives an unimpressed deadpan look, sighs, his shoulders drop, and he says a short line. Static camera."),
         lines=[L("narrator", "[sighs] Thanks. Very helpful.")]),
    # ---- THE EDITOR ----
    dict(id="s13", plan="extreme wide", dur=3.0, ref=None,
         kf="giant red calligraphy brush descending from a torn sky above a small chinese town, red ink dripping from the brush tip, dramatic clouds, no humans, scenery",
         motion=M("The sky above a small town tears open like paper and a giant red calligraphy brush slowly descends through the tear, red ink drips fall, clouds swirl around it. Slow tilt up."),
         lines=[L("editor", "[cold] Unscripted character detected.")], sfx=["paper_tear", "low_boom"]),
    dict(id="s14", plan="medium two-shot", dur=3.4, ref=None,
         kf="1boy, 1girl, young man with black hair bun and grey-blue robe, young woman with brown ponytail and apron, looking up at the sky, red light on faces, shocked",
         motion=M("A young man and a young woman look up at the sky in shock, red light flickers on their faces, the wind blows their hair and clothes. Slow push in."),
         lines=[L("editor", "[polite] Ink is expensive. Scheduling deletion.")]),
    dict(id="s15", plan="wide", dur=2.4, ref=None,
         kf="a huge wave of red ink sweeping down a chinese town street, houses behind it turned into blank white paper, dramatic, no humans",
         motion=M("A huge wave of red ink rushes down the town street toward the camera, the houses it passes turn into blank white paper and vanish. Fast push in."),
         lines=[], sfx=["water_roar"]),
    dict(id="s16", plan="close-up", dur=1.6, ref="maid",
         kf="{maid}, urgent, grabbing a sleeve, shouting, red light, chinese street",
         motion=M("{maid} grabs someone's sleeve and pulls hard, shouting urgently, her ponytail swings. Quick handheld shake."),
         lines=[L("stranger_girl", "[urgent] Run!")], sfx=["whoosh"]),
    dict(id="s17", plan="tracking", dur=2.6, ref=None,
         kf="1boy, 1girl, running toward viewer, holding hands, young man in grey-blue hanfu with hair bun, young woman in beige hanfu and apron, chinese street, red sky behind",
         seed=1717,
         motion=M("A young man and a young woman run toward the camera down a town street, red ink sweeping behind them, their clothes flapping. Tracking shot moving backward."),
         lines=[L("narrator", "[panting] Why is it always running?")], sfx=["footsteps"]),
    dict(id="s18", plan="low angle", dur=1.8, ref=None,
         kf="towering red ink wave about to crash, low angle, white paper houses, red sky, no humans",
         motion=M("A towering red ink wave curls overhead and starts to crash down, red droplets fly. Low angle, camera shakes."),
         lines=[], sfx=["water_roar"]),
    dict(id="s19", plan="medium", dur=2.2, ref="me",
         kf="{me}, determined, turning around, raising a ladle like a sword, red light, chinese street",
         motion=M("{me} skids to a stop, spins around and raises a soup ladle like a sword, determined, his robe swirling. Fast push in."),
         lines=[L("narrator", "[determined] Wait! If you delete me...")], sfx=["whoosh"]),
    dict(id="s20", plan="close-up", dur=2.2, ref="me",
         kf="{me}, shouting, open mouth, determined, close-up, red light, wind",
         motion=M("Close-up of {me} shouting up at the sky with all his strength, wind and red light hitting his face, hair whipping. Static camera."),
         lines=[L("narrator", "[shouts] ...who feeds your main character?!")]),
    dict(id="s21", plan="wide", dur=2.0, ref=None,
         kf="giant red calligraphy brush frozen in the sky, single drop of red ink trembling at its tip, quiet, no humans",
         motion=M("A giant red calligraphy brush hangs frozen in the sky, a single drop of red ink trembles at its tip and does not fall. Everything else is still except slow clouds. Static camera."),
         lines=[], sfx=["silence"]),
    dict(id="s22", plan="medium", dur=2.4, ref="hero",
         kf="{hero}, thoughtful, hand on chin, nodding, chinese street, red light",
         motion=M("{hero} strokes his chin thoughtfully and nods slowly, then says a short line, his ponytail moving in the wind. Static camera."),
         lines=[L("protagonist", "[thoughtful] ...He does make good noodles.")]),
    dict(id="s23", plan="wide", dur=1.6, ref=None,
         kf="giant red calligraphy brush hanging in the sky, tilted diagonally, red ink drop at the tip, dramatic clouds, no humans, scenery",
         seed=2323,
         motion=M("The giant red calligraphy brush in the sky slowly tilts sideways as if thinking it over. Slow push in."),
         lines=[L("editor", "[pause] Hm. Fine.")]),
    dict(id="s24", plan="medium close-up", dur=3.2, ref="me",
         kf="{me}, red ink stamp mark on chest of his robe, stunned, looking down at his chest, upper body",
         motion=M("A red stamp slams onto the chest of {me}'s robe, he jolts back from the impact and looks down at the stamp, stunned. Quick zoom in then settle."),
         lines=[L("editor", "One chapter. Prove you're worth the ink.")], overlay="stamp", sfx=["stamp"]),
    dict(id="s25", plan="medium", dur=3.6, ref="me",
         kf="{me}, looking up, tired, blue light on face, upper body, chinese street",
         motion=M("{me} looks up at a glowing blue window floating in front of him, blue light on his face, he slowly blinks. Slight push in."),
         lines=[L("system", "[excited] Ding! New quest: Be Worth The Ink. Failure: deletion!")], overlay="sys_quest", sfx=["ding"]),
    dict(id="s26", plan="close-up", dur=2.0, ref="me",
         kf="{me}, exhausted, half-closed eyes, deadpan, close-up, sunset sky",
         motion=M("{me} closes his eyes, exhales a long tired breath and says a short line, his shoulders sag. Wind moves his hair. Static camera."),
         lines=[L("narrator", "[tired] I hate this genre.")]),
    dict(id="s27", plan="wide", dur=3.0, ref=None,
         kf="giant red calligraphy brush in a sunset sky above a small noodle shop, red ink dripping slowly, ominous, no humans, scenery",
         motion=M("At sunset, the giant red calligraphy brush waits in the sky above a small noodle shop, red ink drips slowly, the lanterns of the shop sway. Slow pull back."),
         lines=[], overlay="endcard", sfx=["tbc_sting"]),
]

if __name__ == "__main__":
    for s in SHOTS:
        for k in ("kf", "kf_end"):
            if s.get(k):
                for c, tags in CAST.items():
                    s[k] = s[k].replace("{" + c + "}", tags)
        s.setdefault("overlay", None)
        s.setdefault("sfx", [])
    (HERE / "shotlist.json").write_text(json.dumps(SHOTS, indent=1))
    md = ["# Episode 6 — Unwritten (Season 2 opener)\n"]
    words = 0
    for s in SHOTS:
        md.append(f"**{s['id']}** _{s['plan']}, {s['dur']}s_ — {s['motion'][len('2D anime animation. '):-len(TAIL) - 1]}  ")
        for l in s["lines"]:
            md.append(f"> **{l['who']}:** {l['text']}  ")
            words += len(l["text"].split())
    (HERE / "script.md").write_text("\n".join(md) + "\n")
    print("shots", len(SHOTS), "target", round(sum(s["dur"] for s in SHOTS), 1), "s, words", words,
          "chars", sum(len(l["text"]) for s in SHOTS for l in s["lines"]))
