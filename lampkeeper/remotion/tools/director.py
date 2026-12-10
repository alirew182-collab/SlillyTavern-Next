#!/usr/bin/env python3
"""The director engine shared by the Remotion episodes (ep7+): Ep / Scene / Talk / Fight.

An episode script imports this, calls setup("epN"), builds its scenes, then write("epN").
Voices are synthesized (Kokoro, cached by text hash) to learn their real length; the layout,
camera shots, choreography, FX and SFX all hang off those real timings.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
LK = HERE.parent
os.environ.setdefault("EP", "1")
sys.path.insert(0, str(LK / "src"))
import audio as A  # noqa: E402
import voices as V  # noqa: E402

FPS = 60
GAP = 0.42  # breath between dialogue lines
NAME = "ep"
VOX = HERE / "public" / "vox"


def setup(name):
    """Point the director at an episode: voices cache in public/<name>/vox, ids prefixed with the episode."""
    global NAME, VOX
    NAME = name
    VOX = HERE / "public" / name / "vox"
    VOX.mkdir(parents=True, exist_ok=True)

KEYS = {"SuQing": "suqing", "QiaoBai": "qiao", "AhMei": "ahmei", "YinYu": "yinyu"}
QI = {"ren": "#ffb347", "qiao": "#4fb6ff", "suqing": "#ffd36a", "eel": "#cfe0ff", "jun": "#7ee07a", "feng": "#e8f2ff", "ox": "#c8742c", "tao": "#4fc49a", "guard": "#b8a0e0", "gao": "#5fd6e8", "patriarch": "#e8f2ff", "cultist": "#3fb8a8", "cultist2": "#3fb8a8", "lan": "#ff6a5a"}
_n = [0]


def voice_len(speaker, emotion, text):
    import hashlib
    lid = NAME.replace("ep", "e") + "_" + hashlib.md5((text + speaker).encode()).hexdigest()[:10]
    wav = VOX / f"{lid}.wav"
    tag = wav.with_suffix(".txt")
    if wav.exists() and tag.exists() and tag.read_text() == text + speaker:
        x = A.read_wav(wav)
    else:
        raw, _ = V.synth_raw(lid, speaker, text, emotion)
        x = V.process(raw, speaker, emotion)
        A.write_wav(wav, x)
        tag.write_text(text + speaker)
    x = x if x.ndim == 1 else x.mean(axis=1)
    return lid, len(x) / A.SR


class Ep:
    def __init__(self):
        self.t = 0.0
        self.scenes = []
        self.lines = []
        self.sfx = []
        self.music = []
        self.amb = []

    def add_line(self, at, speaker, emotion, text):
        lid, d = voice_len(speaker, emotion, text)
        self.lines.append({"id": lid, "speaker": speaker, "emotion": emotion, "text": text, "at": round(at, 3)})
        return lid, d

    def S(self, at, name, gain=1.0):
        self.sfx.append({"name": name, "at": round(max(0.0, at), 3), "gain": gain})


EP = Ep()
F = lambda s: int(round(s * FPS))  # noqa: E731


class Scene:
    """Common bits: a set, a cast with positions, events, music + ambience over the scene."""

    def __init__(self, sid, kind, set_, cast, music=None, amb=None, lead=0.0):
        self.id, self.kind, self.set, self.cast = sid, kind, set_, cast
        self.t0 = EP.t
        self.cur = EP.t + lead
        self.events = []
        self.shots = []
        self.music, self.ambk = music, amb
        self.pos = {k: v["x"] for k, v in cast.items()}
        self.face = {k: v.get("face", 1) for k, v in cast.items()}

    def ev(self, kind, at=None, **kw):
        self.events.append({"k": kind, "f": F((self.cur if at is None else at) - self.t0), **kw})

    def shot(self, typ, a, b, **kw):
        self.shots.append({"type": typ, "from": F(a - self.t0), "to": F(b - self.t0), **kw})

    def sys(self, title, lines, d=4.5, glitch=False, at=None, theme=None):
        at = self.cur if at is None else at
        kw = {"theme": theme} if theme else {}
        self.ev("sys", at=at, d=F(d), title=title, lines=lines, glitch=glitch, **kw)
        EP.S(at, "low_boom" if theme == "demon" else "glitch" if glitch else "chime", 0.55)

    def lamp(self, who, name, oil, d=4.0, red=False, at=None):
        at = self.cur if at is None else at
        self.ev("lamp", at=at, d=F(d), who=who, name=name, oil=oil, red=red)
        EP.S(at, "lamp_chime", 0.4)

    def act(self, who, kind, at=None, **kw):
        self.ev("act", at=at, who=who, a=kind, **kw)
        if "x" in kw:
            self.pos[who] = kw["x"]
        if "face" in kw:
            self.face[who] = kw["face"]

    def sfx(self, name, gain=0.8, at=None):
        EP.S(self.cur if at is None else at, name, gain)

    def end(self, tail=0.6):
        self.cur += tail
        EP.t = self.cur
        d = {"id": self.id, "kind": self.kind, "from": F(self.t0), "to": F(self.cur), "set": self.set, "cast": self.cast,
             "events": sorted(self.events, key=lambda e: e["f"]), "shots": self.shots}
        d.update(self.extra())
        EP.scenes.append(d)
        dur = self.cur - self.t0
        if self.music:
            mood, gain = self.music
            EP.music.append({"mood": mood, "at": round(self.t0, 2), "dur": round(dur + 1.2, 2), "gain": gain, "seed": len(EP.scenes) * 7})
        if self.ambk:
            EP.amb.append({"kind": self.ambk, "at": round(self.t0, 2), "dur": round(dur + 0.6, 2), "gain": 0.55})

    def extra(self):
        return {}


class Talk(Scene):
    """Dialogue scene. Shots are planned from who is talking; every line can override them."""

    def __init__(self, sid, set_, cast, music=None, amb=None, lead=0.0, narr=("wide", "drift", "ren")):
        super().__init__(sid, "talk", set_, cast, music, amb, lead)
        self.last = None
        self.narr = list(narr)
        self.ni = 0
        self.n_on = 0
        if lead > 0:
            self.shot("establish", self.t0, self.cur)

    def L(self, speaker, emotion, text, shot=None, react=None, gap=GAP, pre=0.0, to=None):
        self.cur += pre
        at = self.cur
        lid, d = EP.add_line(at, speaker, emotion, text)
        end = at + d
        on_stage = speaker.lower() in self.cast or speaker in ("SuQing", "QiaoBai", "AhMei", "YinYu")
        key = KEYS.get(speaker, speaker.lower())
        on_stage = key in self.cast
        if shot is None:
            if not on_stage:
                shot = self.narr[self.ni % len(self.narr)]
                self.ni += 1
            else:
                self.n_on += 1
                shot = ["mcu", "cu", "two", "mcu", "ots", "cu"][self.n_on % 6] if self.last != key else ("cu" if self.n_on % 2 else "mcu")
        who = key if on_stage else None
        if shot == "ren":
            shot, who = "mcu", "ren"
        listener = to
        if shot.startswith("insert:"):
            self.shot("insert", at - 0.05, end + gap, what=shot[7:])
        else:
            listener = to or (self.last if self.last and self.last != key and self.last in self.cast else None)
            if listener is None and who:
                others = [k for k in self.cast if k != who]
                listener = min(others, key=lambda k: abs(self.pos[k] - self.pos[who])) if others else None
            if react is None:
                react = d > 5.0 and listener is not None and shot in ("mcu", "cu", "ots")
            if react:
                cut = at + d * 0.6
                self.shot(shot, at - 0.05, cut, who=who, other=listener)
                self.shot("react", cut, end + gap, who=listener, other=who)
            else:
                self.shot(shot, at - 0.05, end + gap, who=who, other=listener)
        self.ev("say", at=at, who=key if on_stage else None, d=F(d), to=to or listener, emo=emotion, id=lid)
        if on_stage:
            self.last = key
        self.cur = end + gap
        return at

    def beat(self, d, shot="wide", **kw):
        self.shot(shot, self.cur, self.cur + d, **kw)
        self.cur += d


class Fight(Scene):
    """Choreography: every exchange is written as moves with real times; hits make FX + SFX events."""

    REACH = {"broom": 250, "spear": 300, "sword": 230, "whip": 520, "none": 160, "oar": 330}

    def __init__(self, sid, set_, cast, music=("fight", 0.62), amb=None, lead=0.0):
        super().__init__(sid, "fight", set_, cast, music, amb, lead)
        self.moves = []
        self.cam = []
        self.y = {k: 0 for k in cast}
        self.state = {k: "guard" for k in cast}

    def extra(self):
        return {"moves": sorted(self.moves, key=lambda m: m["f"]), "cam": self.cam}

    def other(self, a):
        o = [k for k in self.cast if k != a and self.cast[k].get("fighter", True)]
        return min(o, key=lambda k: abs(self.pos[k] - self.pos[a])) if o else a

    def mv(self, a, kind, d, at=None, x1=None, h=0, face=None, **kw):
        at = self.cur if at is None else at
        x0 = self.pos[a]
        x1 = x0 if x1 is None else max(-700, min(2620, x1))
        if face is None:
            o = self.other(a)
            face = 1 if self.pos[o] >= x1 else -1
        self.moves.append({"a": a, "k": kind, "f": F(at - self.t0), "d": max(1, F(d)), "x0": round(x0), "x1": round(x1), "h": h, "face": face, **kw})
        self.pos[a] = x1
        self.face[a] = face
        return at + d

    def fx(self, kind, at, x, y=-320, **kw):
        self.ev("fx", at=at, fx=kind, x=round(x), y=y, **kw)

    def camhint(self, mode, d, at=None, **kw):
        at = self.cur if at is None else at
        self.cam.append({"m": mode, "f": F(at - self.t0), "d": F(d), **kw})

    # ── building blocks ──
    def guard(self, d, circle=0):
        for a in self.cast:
            if self.cast[a].get("fighter", True):
                self.mv(a, "guard", d, x1=self.pos[a] + circle * (1 if self.pos[a] < 960 else -1))
        self.cur += d

    def say(self, speaker, emotion, text, hold=True, circle=40, gap=0.25):
        at = self.cur
        lid, d = EP.add_line(at, speaker, emotion, text)
        key = KEYS.get(speaker, speaker.lower())
        self.ev("say", at=at, who=key if key in self.cast else None, d=F(d), emo=emotion, id=lid)
        if hold:
            for a in self.cast:
                if self.cast[a].get("fighter", True):
                    self.mv(a, "guard", d + gap, x1=self.pos[a] + circle * (1 if self.pos[a] < self.pos[self.other(a)] else -1) * (-1 if a == key else 1))
            if key in self.cast:
                self.camhint("talk", d + gap, who=key)
            self.cur = at + d + gap
        return at + d

    def close_in(self, a, b, weapon_reach, dash=0.24):
        dist = abs(self.pos[b] - self.pos[a])
        if dist > weapon_reach + 30:
            s = 1 if self.pos[b] > self.pos[a] else -1
            tx = self.pos[b] - s * weapon_reach
            self.mv(a, "dash", dash, x1=tx)
            self.fx("dash", self.cur, self.pos[a], dir=s, c=QI.get(a, "#fff"))
            EP.S(self.cur, "whoosh", 0.6)
            self.cur += dash

    def attack(self, a, b, kind="swing", res="block", d=0.5, push=70, power=1.0, color=None, sfx_hit=None, close=True, name=None):
        """a attacks b. res: block | hit | dodge | heavy | fall | parry"""
        w = self.cast[a].get("weapon", "none")
        if close:
            self.close_in(a, b, self.REACH.get(w, 200))
        s = 1 if self.pos[b] > self.pos[a] else -1
        t = self.cur
        contact = t + d * 0.55
        self.mv(a, kind, d, x1=self.pos[a] + s * 30, name=name)
        EP.S(t + d * 0.25, "whoosh_heavy" if power > 1.4 else "whoosh", 0.55)
        hx = (self.pos[a] + self.pos[b]) / 2 + s * 30
        c = color or QI.get(a, "#fff")
        if res == "block":
            self.mv(b, "block", d, at=t, x1=self.pos[b] + s * push * 0.5)
            self.fx("clash", contact, hx, c=c, p=power)
            EP.S(contact, sfx_hit or ("sword_clash" if w in ("sword", "spear") or self.cast[b].get("weapon") in ("sword", "spear") else "wood_knock"), 0.75)
        elif res == "parry":
            self.mv(b, "parry", d, at=t, x1=self.pos[b] + s * push * 0.2)
            self.fx("clash", contact, hx, c=c, p=power * 0.8)
            EP.S(contact, sfx_hit or "sword_ring", 0.6)
        elif res == "dodge":
            self.mv(b, "dodge", d, at=t, x1=self.pos[b] + s * push * 1.4)
            self.fx("ghost", contact - 0.05, self.pos[b], who=b, c=QI.get(b, "#fff"))
            EP.S(contact, "foot_slide", 0.5)
        elif res in ("hit", "heavy", "fall"):
            kb = push * (2.6 if res == "heavy" else 4.2 if res == "fall" else 1.2)
            self.mv(b, "fall" if res == "fall" else "hit", d + (0.6 if res == "fall" else 0.15), at=t + d * 0.5, x1=self.pos[b] + s * kb, h=0)
            self.fx("hit" if res == "hit" else "heavy", contact, hx, c=c, p=power * (1.6 if res != "hit" else 1))
            EP.S(contact, sfx_hit or ("impact" if res != "hit" else "impact_med"), 0.85 if res != "hit" else 0.7)
            if res != "hit":
                self.camhint("punch", 0.5, at=contact)
                if res == "fall":
                    EP.S(contact + 0.55, "land_heavy", 0.7)
        self.cur = t + d + (0.15 if res in ("heavy", "fall") else 0.04)

    def flurry(self, a, b, n=4, res=("block", "parry"), d=0.3, kinds=("swing", "thrust", "swing2")):
        for i in range(n):
            self.attack(a, b, kinds[i % len(kinds)], res[i % len(res)], d=d, push=30, close=(i == 0))

    def trade(self, a, b, n=6, d=0.3):
        """rapid back-and-forth exchange of blows, both blocking — the 'clash flurry' every fan loves"""
        for i in range(n):
            x, y = (a, b) if i % 2 == 0 else (b, a)
            self.attack(x, y, ("swing", "swing2", "thrust")[i % 3], "block" if i % 3 else "parry", d=d, push=24, close=(i == 0))

    def wave(self, a, b, res="dodge", name=None, color=None, charge=0.7, travel=0.45, power=1.4, kind="wave"):
        c = color or QI.get(a, "#fff")
        t = self.cur
        self.mv(a, "cast", charge, name=name)
        self.fx("aura", t, self.pos[a], who=a, c=c, d=F(charge + 0.2))
        EP.S(t, "riser", 0.4)
        t2 = t + charge
        s = 1 if self.pos[b] > self.pos[a] else -1
        self.mv(a, "release", travel + 0.2, at=t2)
        self.fx(kind, t2, self.pos[a] + s * 120, c=c, tx=self.pos[b], d=F(travel), p=power)
        EP.S(t2, "whoosh_heavy", 0.8)
        hit_t = t2 + travel
        if res == "dodge":
            self.mv(b, "dodge", travel + 0.25, at=t2, x1=self.pos[b] - s * 10, h=170)
            self.fx("ghost", hit_t - 0.05, self.pos[b], who=b, c=QI.get(b, "#fff"))
            self.fx("blast", hit_t, self.pos[b] + s * 200, c=c, p=power)
            EP.S(hit_t, "low_boom", 0.7)
        elif res == "block":
            self.mv(b, "block", travel + 0.3, at=t2, x1=self.pos[b] + s * 90)
            self.fx("blast", hit_t, self.pos[b] - s * 60, c=c, p=power)
            EP.S(hit_t, "impact", 0.8)
            self.camhint("punch", 0.5, at=hit_t)
        elif res in ("hit", "fall"):
            self.mv(b, "fall" if res == "fall" else "hit", travel + 0.8, at=hit_t - 0.05, x1=self.pos[b] + s * 300)
            self.fx("blast", hit_t, self.pos[b] - s * 200, c=c, p=power * 1.3)
            EP.S(hit_t, "impact", 0.9)
            self.camhint("punch", 0.6, at=hit_t)
        self.cur = hit_t + 0.35

    def snuff(self, a, b, d=2.2, name="Snuff"):
        """Ren's signature: time slows, the wick point of the technique glows; two fingers pinch it out."""
        t = self.cur
        self.close_in(a, b, 150, dash=0.2)
        t = self.cur
        s = 1 if self.pos[b] > self.pos[a] else -1
        self.mv(a, "snuff", d, x1=self.pos[a] + s * 40)
        self.camhint("slow", d, who=a)
        self.fx("wick", t, (self.pos[a] + self.pos[b]) / 2 + s * 40, c=QI.get(b, "#fff"), d=F(d * 0.7))
        EP.S(t, "heartbeat", 0.6)
        EP.S(t + d * 0.7, "snuff", 1.0)
        EP.S(t + d * 0.7, "low_boom", 0.8)
        self.fx("snuffwave", t + d * 0.7, (self.pos[a] + self.pos[b]) / 2 + s * 40, c="#ffffff", p=2)
        self.mv(b, "stagger", d * 0.5, at=t + d * 0.7, x1=self.pos[b] + s * 60)
        self.cur = t + d

    def jump(self, a, x1, h=260, d=0.7):
        self.mv(a, "jump", d, x1=x1, h=h)
        EP.S(self.cur, "cloth_snap", 0.5)
        EP.S(self.cur + d, "land_heavy", 0.5)
        self.fx("dust", self.cur + d, x1, y=0)
        self.cur += d

    def swap(self, a, b, h=320, d=0.8):
        """a vaults over b and lands on the far side (aerial exchange: both strike in mid-air)"""
        s = 1 if self.pos[b] > self.pos[a] else -1
        t = self.cur
        self.mv(a, "jump", d, x1=self.pos[b] + s * 260, h=h)
        self.mv(b, "swing2", d * 0.8, at=t + d * 0.2)
        self.fx("clash", t + d * 0.5, (self.pos[a] + self.pos[b]) / 2, y=-320 - h * 0.8, c=QI.get(a, "#fff"), p=1.2)
        EP.S(t, "cloth_snap", 0.6)
        EP.S(t + d * 0.5, "sword_clash" if "sword" in (self.cast[a].get("weapon"), self.cast[b].get("weapon")) else "wood_knock", 0.7)
        EP.S(t + d, "land_heavy", 0.5)
        self.fx("dust", t + d, self.pos[a], y=0)
        self.camhint("low", d + 0.3, at=t)
        self.cur = t + d + 0.1

    def lock(self, a, b, d=1.4):
        """blades locked: both push, sparks grind, then they spring apart"""
        self.close_in(a, b, 150, dash=0.22)
        t = self.cur
        self.mv(a, "clash", d)
        self.mv(b, "clash", d, at=t)
        self.fx("beamclash", t, (self.pos[a] + self.pos[b]) / 2, c=QI.get(a, "#fff"), c2=QI.get(b, "#fff"), d=F(d))
        self.camhint("slow", d, at=t, who=a)
        EP.S(t, "sword_ring", 0.6)
        self.cur = t + d
        s = 1 if self.pos[b] > self.pos[a] else -1
        self.fx("blast", self.cur, (self.pos[a] + self.pos[b]) / 2, c="#ffffff", p=1.4)
        EP.S(self.cur, "impact_med", 0.8)
        self.mv(a, "hit", 0.5, x1=self.pos[a] - s * 160)
        self.mv(b, "hit", 0.5, x1=self.pos[b] + s * 160, at=self.cur)
        self.cur += 0.6

    def phase(self, a, b, seconds, seed=0, waves=True, aerial=True):
        """Procedural choreography with authored building blocks — keeps long fights varied."""
        import random
        r = random.Random(seed)
        end = self.cur + seconds
        last = None
        while self.cur < end - 0.5:
            x, y = (a, b) if r.random() < 0.55 else (b, a)
            opts = ["trade", "flurry", "dodges", "guard", "push"]
            if waves:
                opts += ["wave"]
            if aerial:
                opts += ["swap"]
            opts += ["lock"] if r.random() < 0.3 else []
            k = r.choice([o for o in opts if o != last])
            last = k
            if k == "trade":
                self.trade(x, y, n=r.randint(4, 8), d=r.choice([0.24, 0.27, 0.3]))
            elif k == "flurry":
                self.flurry(x, y, n=r.randint(3, 5), res=r.choice([("block", "parry"), ("block", "block", "dodge"), ("parry", "hit")]), d=0.26)
            elif k == "dodges":
                for i in range(r.randint(2, 3)):
                    self.attack(x, y, r.choice(["thrust", "swing", "swing2", "sweep"]), "dodge", d=0.36, push=120, close=(i == 0))
            elif k == "guard":
                self.guard(r.choice([0.5, 0.7, 0.9]), circle=r.choice([-50, 40, 60]))
            elif k == "push":
                self.attack(x, y, r.choice(["palm", "swing"]), r.choice(["heavy", "hit"]), d=0.45, push=90, power=1.6)
                self.guard(0.4)
            elif k == "wave":
                self.wave(x, y, r.choice(["dodge", "block"]), charge=0.45, travel=0.35, power=1.5,
                          kind="ledger" if x == "suqing" else "whipwave" if x in ("eel", "gao", "cultist", "cultist2", "wushen") else "wave")
            elif k == "swap":
                self.swap(x, y, h=r.choice([260, 340, 420]), d=r.choice([0.7, 0.85]))
            elif k == "lock":
                self.lock(x, y, d=r.choice([1.2, 1.6]))
            # keep the fight in frame: drift back toward the ring centre
            mid = (self.pos[a] + self.pos[b]) / 2
            if abs(mid - 960) > 520:
                sh = 960 - mid
                self.mv(a, "step", 0.4, x1=self.pos[a] + sh * 0.7)
                self.mv(b, "step", 0.4, x1=self.pos[b] + sh * 0.7, at=self.cur)
                self.cur += 0.4

    def rise(self, a, d=0.8):
        self.mv(a, "rise", d)
        self.cur += d


def C(x, look=None, face=1, s=None, **kw):
    d = {"x": x, "face": face, **kw}
    if look:
        d["look"] = look
    if s:
        d["s"] = s
    return d




def write(name):
    """Merge music cues, write the sound cue sheet and the Remotion scene data, print the layout."""
    total = EP.t
    merged = []
    for m in EP.music:  # one continuous cue when consecutive scenes share a mood
        if merged and merged[-1]["mood"] == m["mood"] and abs(merged[-1]["at"] + merged[-1]["dur"] - 1.2 - m["at"]) < 0.5:
            merged[-1]["dur"] = round(m["at"] + m["dur"] - merged[-1]["at"], 2)
        else:
            merged.append(m)
    EP.music = merged
    cue = {"name": name, "dur": round(total + 0.5, 2), "music": EP.music, "amb": EP.amb, "sfx": EP.sfx, "lines": EP.lines}
    (HERE / "tools" / "cues" / f"{name}.json").write_text(json.dumps(cue, indent=1, ensure_ascii=False))
    out = {"frames": F(total), "scenes": EP.scenes}
    (HERE / "src" / "gen" / f"{name}.json").write_text(json.dumps(out, ensure_ascii=False))
    words = sum(len(l["text"].split()) for l in EP.lines)
    print(f"{name}: {len(EP.scenes)} scenes, {len(EP.lines)} lines, {words} words, {total / 60:.2f} min")
    for s in EP.scenes:
        print(f"  {s['id']:<16} {s['kind']:<8} {s['from'] / 60 / 60:6.2f}m  {(s['to'] - s['from']) / 60:6.1f}s")
