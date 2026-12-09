#!/usr/bin/env python3
"""Episode 6 — "Nine Peaks: Qualifiers" — the director.

The script lives here as data. Running it:
  1. synthesizes every voice line (Kokoro, cached in public/ep6/vox) to learn its length,
  2. lays the episode out end to end (talk scenes, fights, cards, inserts),
  3. plans camera shots for dialogue and choreography timings for fights,
  4. writes tools/cues/ep6.json (sound: voices + music + ambience + SFX on every hit)
     and src/gen/ep6.json (everything Remotion draws).

    python3 tools/ep6.py && python3 tools/make_audio.py tools/cues/ep6.json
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
VOX = HERE / "public" / "ep6" / "vox"
VOX.mkdir(parents=True, exist_ok=True)

QI = {"ren": "#ffb347", "qiao": "#4fb6ff", "suqing": "#ffd36a", "eel": "#cfe0ff", "jun": "#7ee07a", "feng": "#e8f2ff", "ox": "#c8742c", "tao": "#4fc49a", "guard": "#b8a0e0"}
_n = [0]


def voice_len(speaker, emotion, text):
    import hashlib
    lid = "e6_" + hashlib.md5((text + speaker).encode()).hexdigest()[:10]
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

    def sys(self, title, lines, d=4.5, glitch=False, at=None):
        at = self.cur if at is None else at
        self.ev("sys", at=at, d=F(d), title=title, lines=lines, glitch=glitch)
        EP.S(at, "glitch" if glitch else "chime", 0.55)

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
        key = {"SuQing": "suqing", "QiaoBai": "qiao", "AhMei": "ahmei", "YinYu": "yinyu"}.get(speaker, speaker.lower())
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

    REACH = {"broom": 250, "spear": 300, "sword": 230, "whip": 520, "none": 160}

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
        key = {"SuQing": "suqing", "QiaoBai": "qiao", "AhMei": "ahmei", "YinYu": "yinyu"}.get(speaker, speaker.lower())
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
                          kind="ledger" if x == "suqing" else "whipwave" if x == "eel" else "wave")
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


# ═══════════════════════════════ THE EPISODE ═══════════════════════════════
def C(x, look=None, face=1, s=None, **kw):
    d = {"x": x, "face": face, **kw}
    if look:
        d["look"] = look
    if s:
        d["s"] = s
    return d


def episode():
    # ── S00 HOOK: the cliff road, night ──
    sc = Talk("hook_open", {"kind": "cliff", "tod": "night"},
              {"ren": C(1080, weapon="broom"), "jun": C(560, pose="sleep", s=0.7), "ahmei": C(700, pose="sleep", s=0.7)},
              music=("tension", 0.45), amb="night_calm", lead=2.2, narr=("drift", "ren", "wide"))
    sc.sfx("wind", 0.5, at=sc.t0)
    sc.L("Narrator", "cold", "Six days. That's what the Lamp gave her.", shot="insert:sleepers")
    sc.sys("REMINDER", ["UPCOMING ASCENSION", "AH-MEI · 61 YEARS", "Scheduled: 6 days", "We look forward to serving you!"], d=5.2)
    sc.L("System", "cheerful", "Reminder! Upcoming Ascension: Ah-Mei. Six days. We look forward to serving you!", shot="wide")
    sc.L("Narrator", "cold", "So I stopped sleeping.", shot="cu", react=False)
    sc.sfx("drip", 0.7)
    sc.act("ren", "turn", face=-1)
    sc.beat(1.2, "wide")
    sc.L("Eel", "whisper", "Keeper. You're standing between me and a scheduled delivery.", shot="insert:eel_eyes")
    sc.L("Ren", "cold", "She's asleep. Come back never.", shot="cu")
    sc.end(0.2)

    fx = Fight("hook_fight", {"kind": "cliff", "tod": "night"},
               {"ren": C(1000, weapon="broom", face=1), "eel": C(1500, look="eel", weapon="whip", face=-1)},
               music=("fight", 0.6), amb="night_calm", lead=0.4)
    fx.guard(0.8)
    fx.attack("eel", "ren", "lash", "dodge", d=0.6, push=90, close=False)
    fx.attack("eel", "ren", "lash", "dodge", d=0.5, push=90, close=False)
    fx.say("Narrator", "cold", "A cult scout. Black Undertow. Water that remembers where it wants to go.", hold=False)
    fx.attack("eel", "ren", "lash", "block", d=0.55, push=80, close=False)
    fx.guard(0.5, circle=30)
    fx.attack("ren", "eel", "swing", "dodge", d=0.4)
    fx.trade("ren", "eel", n=5, d=0.32)
    fx.phase("ren", "eel", 13, seed=1, aerial=False)
    fx.attack("eel", "ren", "lash", "hit", d=0.55, push=60, close=False)
    fx.say("Eel", "whisper", "You can't sweep water, Keeper.", hold=True)
    fx.attack("ren", "eel", "sweep", "hit", d=0.5, push=70, name="Broom Form: Sweeping")
    fx.attack("ren", "eel", "thrust", "heavy", d=0.45, push=60)
    fx.guard(0.6)
    fx.wave("eel", "ren", "dodge", charge=0.6, travel=0.4, kind="whipwave")
    fx.attack("eel", "ren", "lash", "block", d=0.5, close=False)
    fx.attack("eel", "ren", "lash", "block", d=0.45, close=False)
    fx.say("Narrator", "cold", "Every technique has a wick. A point where the qi turns. Pinch it, and the whole thing goes out.", hold=False)
    fx.guard(0.7)
    fx.attack("eel", "ren", "lash", "dodge", d=0.5, close=False)
    fx.snuff("ren", "eel", d=2.2)
    fx.attack("ren", "eel", "palm", "fall", d=0.55, push=80, power=2.0)
    fx.guard(0.8)
    fx.end(0.1)

    # the existing hand-animated finisher (the test fight the user approved)
    sc = Scene("eel_finisher", "eelfight", {"kind": "cliff"}, {})
    sc.cur = sc.t0 + 360 / 60
    EP.S(sc.t0 + 20 / 60, "water_whip", 0.8)
    EP.S(sc.t0 + 44 / 60, "impact_med", 0.7)
    EP.S(sc.t0 + 95 / 60, "water_whip", 0.8)
    EP.S(sc.t0 + 130 / 60, "heartbeat", 0.6)
    EP.S(sc.t0 + 200 / 60, "snuff", 1.0)
    EP.S(sc.t0 + 250 / 60, "whoosh_heavy", 0.7)
    EP.S(sc.t0 + 280 / 60, "impact", 0.95)
    EP.S(sc.t0 + 282 / 60, "low_boom", 0.8)
    sc.music = ("fight", 0.62)
    sc.end(0.0)

    sc = Talk("hook_after", {"kind": "cliff", "tod": "night"},
              {"ren": C(900, weapon="broom", face=1), "eel": C(1320, look="eel", face=-1, pose="kneel")},
              music=("mystery", 0.45), amb="night_calm", lead=0.6, narr=("wide", "ren"))
    sc.L("Eel", "whisper", "Cut me. Burn me. Doesn't matter.", shot="mcu")
    sc.act("eel", "palm")
    sc.L("Eel", "whisper", "We're all on the schedule, Keeper.", shot="insert:crescent_palm")
    sc.act("eel", "dissolve")
    sc.sfx("bubble", 0.8)
    sc.sfx("water_whip", 0.5)
    sc.beat(1.6, "wide")
    sc.L("Narrator", "heavy", "The cult had started marking its own people. Like cattle. Like oil.", shot="ren")
    sc.L("Narrator", "cold", "And the only road to stopping it ran straight through a tournament.", shot="insert:peaks_dawn")
    sc.end(0.3)

    # ── TITLE ──
    sc = Scene("title", "card", {"card": "title", "title": "THE LAMP KEEPER RETURNS", "sub": "Episode 6 · Nine Peaks: Qualifiers"}, {})
    EP.S(sc.t0, "gong", 0.8)
    EP.S(sc.t0 + 0.2, "chime3", 0.5)
    sc.cur += 7.5
    sc.music = ("hook", 0.55)
    sc.end(0.0)

    # ── S01b The System's morning briefing ──
    sc = Talk("quests", {"kind": "arena", "tod": "dawn", "view": "plaza"}, {"ren": C(960, weapon="broom")}, music=("system", 0.42), amb="arena_wind", lead=1.0, narr=("ren", "wide"))
    sc.sys("GOOD MORNING, KEEPER!", ["New quests are available!"], d=3.6)
    sc.L("System", "cheerful", "Good morning, Keeper! New quests are available!", shot="mcu", to=None)
    sc.sys("MAIN QUEST", ["Win a seat at the Nine Peaks.", "Reward: your sect survives the year."], d=5.0)
    sc.L("System", "cheerful", "Main quest. Win a seat at the Nine Peaks. Reward: your sect survives the year!", shot="cu", to=None)
    sc.sys("HIDDEN QUEST", ["Keep the ferryman's daughter", "out of the sky.", "Reward: calculating…"], d=5.4)
    sc.L("System", "cheerful", "Hidden quest. Keep the ferryman's daughter out of the sky. Reward is being calculated!", shot="mcu", to=None)
    sc.L("Ren", "quiet", "And the price?", shot="cu")
    sc.sys("RULE 2", ["Every failure has a price.", "We'll let you know!"], d=4.0)
    sc.L("System", "cheerful", "Every failure has a price, Keeper! We'll let you know.", shot="wide", to=None)
    sc.L("Narrator", "cold", "It always did.", shot="cu")
    sc.end(0.4)

    # ── S02 ARRIVAL: arena plaza, dawn ──
    cast = {"lan": C(620), "jun": C(860), "ahmei": C(1000), "ren": C(1200, weapon="broom", face=-1), "tao": C(1480, face=-1)}
    sc = Talk("arrival", {"kind": "arena", "tod": "dawn", "view": "plaza"}, cast, music=("journey", 0.4), amb="arena_wind", lead=3.4,
              narr=("wide", "drift", "insert:peaks_dawn", "ren", "wide"))
    sc.sfx("drums_far", 0.5, at=sc.t0)
    sc.sfx("crowd_far", 0.5, at=sc.t0 + 0.5)
    sc.L("Narrator", "warm", "The Nine Peaks Tournament. Every three years, the Righteous Alliance gathers its sects on one mountain and pretends it isn't a marketplace.", shot="insert:peaks_dawn")
    sc.L("Narrator", "cold", "Win a seat, and your sect gets patrons, medicine and a future. Lose, and you get pity. Nobody has ever eaten pity.", shot="wide")
    sc.act("jun", "cheer")
    sc.L("Jun", "delighted", "Look at it! Nine flags, nine peaks, nine thousand people who have never heard of Moonwell. This is my moment.", shot="mcu")
    sc.L("Lan", "firm", "Your moment is carrying the luggage, Jun.", shot="mcu")
    sc.act("jun", "idle")
    sc.L("Jun", "sheepish", "A sword saint has to start somewhere, Master.", shot="two")
    sc.L("Lan", "firm", "A sword saint starts by owning a sword.", shot="mcu")
    sc.L("Jun", "proud", "I'm saving up!", shot="cu")
    sc.act("ahmei", "point")
    sc.L("AhMei", "tiny", "Is that the moon? In the daytime?", shot="mcu")
    sc.beat(1.8, "insert", what="day_moon")
    sc.act("ahmei", "idle")
    sc.L("Ren", "quiet", "It's just a moon. Stay next to Jun. Hold his sleeve.", shot="two", to="ahmei")
    sc.L("AhMei", "tiny", "His sleeve is full of ducks.", shot="cu")
    sc.act("jun", "proud")
    sc.L("Jun", "proud", "Talismans. Thunder talismans. They just happen to be shaped like ducks.", shot="mcu")
    sc.act("jun", "idle")
    sc.L("Narrator", "cold", "In my first life I came here as a servant, carrying the luggage. I remembered every match, every winner, every broken leg. Fifteen years of the future, in order.", shot="ren")
    sc.L("Narrator", "cold", "It's a strange kind of confidence, knowing the ending. It lasts right up until the ending changes.", shot="drift")
    sc.act("tao", "tea")
    sc.sfx("teapot", 0.6)
    sc.L("Tao", "soft", "Tea, before the registration line? It will be a long morning.", shot="mcu")
    sc.L("Lan", "warm", "Thank you, Tao. At least one of my disciples was raised properly.", shot="two", to="tao")
    sc.act("tao", "idle")
    sc.L("Narrator", "cold", "I checked their lamps the way other people check the weather.", shot="ren")
    sc.lamp("lan", "HU LAN", "OIL: STEADY", d=3.4)
    sc.beat(1.4, "mcu", who="lan")
    sc.L("Narrator", "cold", "Master Lan. Steady.", shot="mcu", to=None)
    sc.lamp("jun", "LU JUN", "OIL: 731 DAYS", d=3.6)
    sc.L("Narrator", "cold", "Jun. Seven hundred and thirty-one days.", shot="mcu")
    sc.lamp("ahmei", "AH-MEI", "ASCENSION: 6 DAYS", d=3.8, red=True)
    sc.L("Narrator", "heavy", "Ah-Mei.", shot="cu")
    sc.beat(0.6, "cu", who="ahmei")
    sc.L("Narrator", "heavy", "Six.", shot="cu")
    sc.act("lan", "hands_hips")
    sc.L("Lan", "firm", "You're doing it again.", shot="mcu", to="ren")
    sc.L("Ren", "quiet", "Doing what?", shot="cu")
    sc.L("Lan", "firm", "Counting. You've got the face of a man counting coffins.", shot="two", to="ren")
    sc.act("lan", "idle")
    sc.L("Lan", "warm", "Chin up, brat. Today we register. Tomorrow we win. The day after that, you're allowed to brood.", shot="mcu")
    sc.L("Ren", "quiet", "Yes, Master.", shot="two")
    sc.end(0.8)

    # ── S03 REGISTRATION ──
    cast = {"lan": C(520), "jun": C(320, s=0.92), "ren": C(760, weapon="broom"), "suqing": C(1180, face=-1, pose="desk"),
            "gao": C(1560, look="judge", face=-1), "qiao": C(2300, look="qiao", face=-1)}
    sc = Talk("registration", {"kind": "arena", "tod": "morning", "view": "desk"}, cast, music=("villain_light", 0.36), amb="arena_wind", lead=2.4,
              narr=("wide", "drift", "ren"))
    sc.L("Announcer", "shout", "Sects of the Nine Peaks! Registration closes at the third bell! The Golden Ledger thanks you for your patience!", shot="wide")
    sc.L("Narrator", "cold", "The Golden Ledger ran the registration desk. Of course it did. Half the sects in that line owed it money.", shot="drift")
    sc.L("SuQing", "cold", "Next. Sect?", shot="mcu")
    sc.L("Lan", "firm", "Moonwell.", shot="mcu")
    sc.sfx("bead_click", 0.6)
    sc.act("suqing", "ledger")
    sc.L("SuQing", "cold", "Moonwell Sect. Forty disciples. One well. Outstanding debt to the Ledger, four hundred taels. Entry fee, forty.", shot="cu", react=True)
    sc.L("Lan", "firm", "We'll pay the fee in silver.", shot="two")
    sc.L("SuQing", "cold", "The fee, yes. Sects in arrears also post collateral. Something of value. A sword. A deed. A disciple's contract.", shot="mcu", react=True)
    sc.act("jun", "lean")
    sc.L("Jun", "whisper", "Did she just offer to buy one of us?", shot="two", to="ren")
    sc.act("jun", "idle")
    sc.act("ren", "walk", x=980)
    sc.beat(1.2, "two", who="ren", other="suqing")
    sc.act("ren", "place_broom")
    sc.sfx("wood_knock", 0.9)
    sc.L("Ren", "cold", "Collateral.", shot="insert:broom_desk")
    sc.L("SuQing", "cold", "A broom.", shot="cu")
    sc.L("Ren", "cold", "My broom.", shot="cu")
    sc.beat(1.0, "two", who="suqing", other="ren")
    sc.L("SuQing", "cold", "Name?", shot="cu")
    sc.L("Ren", "quiet", "Bai Ren. Lamp Keeper of Moonwell.", shot="mcu")
    sc.L("Narrator", "cold", "I knew everyone who mattered at this tournament. Every champion, every judge, every cheat. I looked at her and waited for the memory.", shot="cu", to="suqing")
    sc.sys("SCANNING…", ["LIFE LAMP · SU QINGHE", "Please hold.", "Your flame is very important to us."], d=5.6)
    sc.L("System", "cheerful", "Scanning life lamp. Please hold. Your flame is very important to us.", shot="mcu")
    sc.L("Narrator", "heavy", "Nothing came. Fifteen years of the future, and she wasn't in any of them.", shot="ren")
    sc.act("suqing", "stamp")
    sc.sfx("wood_knock", 1.0)
    sc.L("SuQing", "cold", "Accepted. One broom, held against four hundred taels. Lose your first match and the Ledger keeps it.", shot="mcu")
    sc.L("Ren", "cold", "And if I win?", shot="cu")
    sc.L("SuQing", "smug", "Then you'll own a very valuable broom.", shot="cu")
    sc.act("qiao", "walk", x=1380)
    sc.sfx("footsteps", 0.6)
    sc.L("QiaoBai", "smug", "Moonwell? They let Moonwell register now? I thought it was a well with a few frogs in it.", shot="wide")
    sc.L("Narrator", "cold", "Qiao Bai. Heir of the Azure Tide Sect. In my first life, he broke three servants' arms at this tournament for blocking his view.", shot="mcu", to="qiao")
    sc.act("qiao", "point")
    sc.L("QiaoBai", "smug", "And they brought their janitor. Is that your weapon, boy? Do you sweep at people until they feel clean?", shot="mcu")
    sc.sfx("crowd_laugh", 0.6)
    sc.act("qiao", "idle")
    sc.L("Jun", "delighted", "That's exactly what he does, actually.", shot="mcu")
    sc.L("Lan", "cold", "Jun.", shot="cu")
    sc.L("QiaoBai", "smug", "Tell you what, frog. Draw me in the first round. I'll mop the ring with you, and you can watch how it's done.", shot="ots", to="ren")
    sc.L("Ren", "cold", "Broom Form doesn't have a mopping technique.", shot="cu")
    sc.L("QiaoBai", "smug", "No?", shot="cu")
    sc.L("Ren", "cold", "Not yet.", shot="cu")
    sc.act("gao", "walk", x=1180)
    sc.act("gao", "beads")
    sc.L("Gao", "velvet", "Young masters. Save it for the ring. The Alliance does not pay for brawls in the registration line.", shot="mcu")
    sc.L("Gao", "velvet", "First bell in one hour. Moonwell against Azure Tide. Heaven keeps the schedule, young men. We merely keep the peace.", shot="insert:beads", react=False)
    sc.lamp("gao", "GAO WEN", "OIL: 9 YEARS", d=3.4)
    sc.beat(1.6, "mcu", who="gao")
    sc.L("QiaoBai", "smug", "See you in the ring, frog.", shot="mcu")
    sc.end(0.6)

    # ── S04 FIGHT 1 (medium): Ren vs Qiao Bai ──
    fx = Fight("fight_qiao", {"kind": "arena", "tod": "day", "view": "ring"},
               {"ren": C(700, weapon="broom", face=1), "qiao": C(1260, look="qiao", weapon="spear", face=-1)},
               music=("fight", 0.6), amb="arena_wind", lead=0.3)
    fx.sfx("crowd_roar", 0.6, at=fx.t0)
    fx.camhint("wide", 3.0)
    fx.say("Announcer", "shout", "First round! Azure Tide's Qiao Bai, against Moonwell's... broom!", hold=True, circle=20)
    fx.sfx("crowd_laugh", 0.6)
    fx.say("QiaoBai", "smug", "Last chance to forfeit, frog. Keep your broom.", hold=True)
    fx.say("Ren", "cold", "The Ledger has it. I'm borrowing it back.", hold=True)
    fx.say("QiaoBai", "shout", "Azure Tide. First Wave!", hold=False)
    fx.cur += 0.9
    fx.attack("qiao", "ren", "thrust", "dodge", d=0.45, push=120, name="First Wave")
    fx.attack("qiao", "ren", "thrust", "dodge", d=0.4, push=110)
    fx.attack("qiao", "ren", "swing", "dodge", d=0.45, push=120)
    fx.say("Narrator", "cold", "Wick Step. Every technique breathes in and out. Step into the gap between the breaths, and nothing can touch you.", hold=False)
    fx.trade("qiao", "ren", n=6, d=0.3)
    fx.phase("qiao", "ren", 16, seed=2, waves=False)
    fx.say("QiaoBai", "smug", "Is that all Moonwell teaches? Running away?", hold=True)
    fx.say("Ren", "cold", "Moonwell teaches sweeping. Running away, I taught myself.", hold=True)
    fx.sfx("crowd_laugh", 0.5)
    fx.phase("qiao", "ren", 12, seed=21, waves=False)
    fx.attack("qiao", "ren", "thrust", "dodge", d=0.4, push=130)
    fx.guard(0.6, circle=40)
    fx.say("QiaoBai", "furious", "Stand still!", hold=True)
    fx.say("Ren", "cold", "Broom Form. Sweeping.", hold=False)
    fx.cur += 0.4
    fx.attack("ren", "qiao", "sweep", "fall", d=0.5, push=60, name="Broom Form: Sweeping")
    fx.sfx("crowd_laugh", 0.7)
    fx.guard(0.8)
    fx.rise("qiao")
    fx.say("QiaoBai", "furious", "Second Wave! Third Wave!", hold=False)
    fx.wave("qiao", "ren", "dodge", name="Second Wave", charge=0.6, travel=0.4)
    fx.wave("qiao", "ren", "block", name="Third Wave", charge=0.5, travel=0.35)
    fx.say("Narrator", "cold", "He was good. Torch realm at nineteen. Qi leaving the body in clean blue arcs. In my first life, he reached the quarterfinals.", hold=False)
    fx.trade("ren", "qiao", n=8, d=0.28)
    fx.phase("ren", "qiao", 22, seed=3)
    fx.say("Jun", "shout", "Hit him with the bristly end, Ren!", hold=False)
    fx.phase("qiao", "ren", 14, seed=31)
    fx.say("Announcer", "shout", "The Moonwell boy is still standing! Nobody told him brooms can't parry!", hold=False)
    fx.phase("ren", "qiao", 10, seed=32)
    fx.attack("qiao", "ren", "swing", "block", d=0.4, push=80, power=1.3)
    fx.guard(0.5)
    fx.say("Narrator", "cold", "In my first life, nobody had ever hit him with a broom.", hold=True)
    fx.say("Ren", "cold", "Broom Form. Dusting.", hold=False)
    fx.cur += 0.5
    fx.flurry("ren", "qiao", n=6, res=("hit", "block", "hit", "hit", "block", "hit"), d=0.22, kinds=("swing", "swing2", "thrust"))
    fx.attack("ren", "qiao", "swing", "heavy", d=0.4, push=70, name="Broom Form: Dusting")
    fx.sfx("crowd_roar", 0.7)
    fx.guard(0.9, circle=-30)
    fx.say("QiaoBai", "roar", "Enough! Ninth Wave. Tide of the Azure Sea!", hold=True)
    t = fx.cur
    fx.mv("qiao", "cast", 2.2, name="Ninth Wave")
    fx.fx("aura", t, fx.pos["qiao"], who="qiao", c=QI["qiao"], d=F(6.4), p=2.2)
    fx.fx("dragon", t + 0.6, fx.pos["qiao"], c=QI["qiao"], d=F(5.5), tx=fx.pos["ren"])
    fx.camhint("wide", 2.2, at=t)
    fx.sfx("riser", 0.7, at=t)
    fx.sfx("low_drone", 0.5, at=t)
    fx.mv("ren", "guard", 2.2, at=t)
    fx.cur = t + 2.2
    fx.sys("TECHNIQUE DETECTED", ["NINTH WAVE · TORCH REALM", "Wick located.", "Would you like to snuff it?"], d=4.6)
    fx.say("System", "cheerful", "Technique detected. Ninth Wave. Wick located! Would you like to snuff it?", hold=True, circle=0)
    fx.say("Ren", "cold", "Yes.", hold=True, circle=0)
    fx.snuff("ren", "qiao", d=2.4)
    fx.fx("rain", fx.cur - 0.6, 960, d=F(4.0), c=QI["qiao"])
    fx.sfx("crowd_hush", 0.6)
    fx.say("Ren", "cold", "Broom Form.", hold=True, circle=0)
    fx.say("QiaoBai", "panic", "Wait—", hold=False)
    fx.cur += 0.3
    fx.say("Ren", "cold", "Mopping.", hold=False)
    fx.cur += 0.4
    fx.attack("ren", "qiao", "sweep", "fall", d=0.55, push=160, power=1.8, name="Broom Form: Mopping")
    fx.mv("qiao", "slide", 1.4, x1=fx.pos["qiao"] + 700)
    fx.fx("splash", fx.cur + 1.3, fx.pos["qiao"], y=0, c=QI["qiao"])
    fx.sfx("bubble", 0.9, at=fx.cur + 1.3)
    fx.camhint("track", 1.6, who="qiao")
    fx.cur += 1.6
    fx.sfx("crowd_roar", 0.9)
    fx.sfx("crowd_laugh", 0.8, at=fx.cur + 0.5)
    fx.guard(0.8)
    fx.say("Announcer", "shout", "Out of the ring! Moonwell advances!", hold=True)
    fx.say("SuQing", "smug", "The broom appreciates in value.", hold=True)
    fx.say("QiaoBai", "furious", "This isn't over, frog!", hold=True)
    fx.sfx("crowd_roar", 0.6)
    fx.say("Announcer", "shout", "The crowd is chanting. They are chanting... mop?", hold=True)
    fx.say("Ren", "cold", "It was over at registration.", hold=True)
    fx.guard(1.0)
    fx.end(0.3)

    # ── S05 FIGHT 2 (skirmish): Lu Jun vs the Iron Ox ──
    fx = Fight("fight_jun", {"kind": "arena", "tod": "noon", "view": "ring"},
               {"jun": C(760, weapon="none", face=1), "ox": C(1220, look="ox", weapon="none", face=-1, s=1.15)},
               music=("journey", 0.55), amb="arena_wind", lead=0.3)
    fx.say("Announcer", "shout", "Second ring! Iron Ox Hall's Niu Da, against Moonwell's Lu Jun!", hold=True, circle=10)
    fx.say("Ox", "gravel", "Little frog. I'll fold you like a letter.", hold=True)
    fx.say("Jun", "fast", "Funny you should say letter. I have a few.", hold=True)
    fx.attack("ox", "jun", "palm", "dodge", d=0.5, push=140)
    fx.attack("ox", "jun", "swing", "dodge", d=0.45, push=140)
    fx.phase("ox", "jun", 12, seed=4, waves=False)
    fx.say("Jun", "panic", "Okay! Okay, he's very strong, this is fine!", hold=False)
    fx.attack("ox", "jun", "palm", "hit", d=0.5, push=120)
    fx.guard(0.5)
    fx.say("Jun", "shout", "Nine Heavens Thunder Talisman!", hold=True, circle=0)
    t = fx.cur
    fx.mv("jun", "throw", 0.5)
    fx.fx("duck", t + 0.3, fx.pos["jun"], tx=fx.pos["ox"], d=F(0.9), c=QI["jun"])
    fx.sfx("quack", 0.9, at=t + 0.5)
    fx.sfx("thunder", 0.9, at=t + 1.25)
    fx.fx("blast", t + 1.2, fx.pos["ox"], c="#fff27a", p=2.0)
    fx.mv("ox", "fall", 1.2, at=t + 1.2, x1=fx.pos["ox"] + 200)
    fx.camhint("punch", 0.6, at=t + 1.2)
    fx.cur = t + 2.6
    fx.sfx("crowd_roar", 0.8)
    fx.say("Announcer", "shout", "Moonwell's Lu Jun advances! By... duck?", hold=True)
    fx.say("Jun", "proud", "Thunder talisman! It's a thunder talisman!", hold=True)
    fx.end(0.3)

    # ── S05b THE LEDGER DESK, afternoon ──
    cast = {"ren": C(820, weapon="broom"), "suqing": C(1180, face=-1, pose="desk")}
    sc = Talk("ledger_talk", {"kind": "arena", "tod": "day", "view": "desk"}, cast, music=("mystery", 0.36), amb="arena_wind", lead=1.6, narr=("ren", "wide"))
    sc.sfx("bead_click", 0.6, at=sc.t0 + 0.4)
    sc.L("SuQing", "cold", "Moonwell. Your debt is now three hundred and sixty taels. The broom paid forty.", shot="mcu")
    sc.L("Ren", "cold", "The broom did more than that.", shot="cu")
    sc.L("SuQing", "cold", "The broom humiliated an heir of the Azure Tide. The Azure Tide owes the Ledger eleven thousand taels. You have made my week very complicated.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "Sorry.", shot="cu")
    sc.L("SuQing", "smug", "No, you're not.", shot="two")
    sc.act("suqing", "ledger")
    sc.L("SuQing", "cold", "Wick Step. It isn't in any manual the Ledger has ever bought. And the Ledger has bought all of them. Where did you learn it?", shot="mcu", react=True)
    sc.L("Ren", "cold", "From a man who died.", shot="cu")
    sc.L("SuQing", "quiet", "Did he die well?", shot="cu")
    sc.L("Ren", "quiet", "He died tired.", shot="cu")
    sc.L("SuQing", "quiet", "Most of my clients do.", shot="two")
    sc.L("SuQing", "cold", "A piece of advice, Keeper, free of charge, which is unusual for me. The Ledger keeps every debt. Even the ones nobody remembers making.", shot="mcu", react=True)
    sc.L("Narrator", "cold", "I didn't know what she meant. I would.", shot="ren")
    sc.end(0.4)

    # ── S05c Qiao Bai wants a rematch ──
    cast = {"ren": C(760, weapon="broom"), "qiao": C(1240, look="qiao", weapon="spear", face=-1), "feng": C(2300, look="feng", face=-1)}
    sc = Talk("rematch", {"kind": "arena", "tod": "day", "view": "plaza"}, cast, music=("tension", 0.38), amb="arena_wind", lead=1.0, narr=("ren", "wide"))
    sc.act("qiao", "point")
    sc.L("QiaoBai", "furious", "Frog! Nobody saw it coming, that's the only reason. Fight me again. Here. No judges.", shot="mcu")
    sc.act("qiao", "idle")
    sc.L("Ren", "cold", "No.", shot="cu")
    sc.L("QiaoBai", "furious", "No?", shot="cu")
    sc.L("Ren", "cold", "I already know your spear form. Fighting you twice is just free practice for you.", shot="two")
    sc.act("qiao", "cast")
    sc.L("QiaoBai", "roar", "Azure Tide—", shot="mcu")
    sc.act("feng", "walk", x=1560)
    sc.sfx("footsteps", 0.5)
    sc.L("Feng", "cold", "Qiao Bai. You're blocking my view.", shot="wide")
    sc.act("qiao", "idle")
    sc.L("QiaoBai", "smug", "Feng Tai. This doesn't concern the Iron Crane.", shot="mcu", to="feng")
    sc.L("Feng", "posh", "Everything on this mountain concerns the Iron Crane. My father owns half of it. The Ledger owns the other half. Walk away while your sect still owns your spear.", shot="mcu", react=True)
    sc.act("qiao", "walk", x=-500)
    sc.sfx("crowd_laugh", 0.4)
    sc.beat(1.6, "wide")
    sc.L("Ren", "quiet", "Thank you.", shot="two", to="feng")
    sc.L("Feng", "posh", "Don't. I'm only practising being insufferable at someone other than you.", shot="mcu")
    sc.end(0.4)

    # ── S06 WORDLESS: dusk on the stands ──
    sc = Talk("wordless", {"kind": "arena", "tod": "dusk", "view": "stands"},
              {"jun": C(820, pose="sit"), "ahmei": C(1020, pose="sit", face=-1), "ren": C(1420, pose="sit", face=-1), "lan": C(1700, face=-1)},
              music=("lament", 0.55), amb="arena_dusk", lead=0.0)
    sc.beat(5.0, "wide")
    sc.act("jun", "laugh")
    sc.sfx("crowd_far", 0.3)
    sc.beat(3.4, "two", who="jun", other="ahmei")
    sc.act("ahmei", "boat")
    sc.beat(3.0, "insert", what="paper_boat")
    sc.act("jun", "boat_head")
    sc.beat(3.6, "two", who="jun", other="ahmei")
    sc.beat(3.6, "cu", who="ren")
    sc.lamp("jun", "LU JUN", "OIL: 731 DAYS", d=5.2)
    sc.beat(2.6, "mcu", who="jun")
    sc.sfx("wind", 0.4)
    sc.beat(2.6, "insert", what="north_stairs")
    sc.sfx("snuff", 0.5, at=sc.cur - 0.8)
    sc.beat(3.0, "cu", who="ren")
    sc.act("lan", "walk", x=1560)
    sc.beat(3.2, "two", who="ren", other="lan")
    sc.act("lan", "give_bun")
    sc.beat(3.2, "two", who="ren", other="lan")
    sc.act("ren", "smile")
    sc.beat(3.2, "cu", who="ren")
    sc.beat(4.0, "wide")
    sc.end(0.5)

    # ── S06b Lan and Ren, still on the stands ──
    cast = {"ren": C(1100, pose="sit", face=-1), "lan": C(800, pose="sit")}
    sc = Talk("lan_ren", {"kind": "arena", "tod": "dusk", "view": "stands"}, cast, music=("family", 0.42), amb="arena_dusk", lead=1.0, narr=("ren", "wide"))
    sc.L("Lan", "warm", "You were looking at Jun like he was already a memory.", shot="mcu")
    sc.L("Ren", "quiet", "I was looking at the boat on his head.", shot="cu")
    sc.L("Lan", "firm", "Don't lie to me, brat. I taught you how. You're still bad at it.", shot="two")
    sc.L("Lan", "warm", "When you were six, you couldn't sleep unless you'd counted every lamp in the hall. Forty lamps. Every night. If one flickered, you'd sit up until dawn watching it.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "I remember.", shot="cu")
    sc.L("Lan", "warm", "Whatever you saw. Whatever's coming. You don't carry it alone. That's what a master is for.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "And if the master is one of the things I'm carrying?", shot="cu")
    sc.beat(1.2, "cu", who="lan")
    sc.L("Lan", "warm", "Then put me down once in a while. I can walk, you know.", shot="mcu")
    sc.act("lan", "ruffle")
    sc.L("Narrator", "quiet", "In my first life, she died on day forty-one. In this one, she was eating my bun.", shot="two")
    sc.L("Lan", "firm", "It was getting cold. Waste is a sin.", shot="mcu")
    sc.end(0.6)

    # ── S06c Elder Gao announces the Rite ──
    cast = {"gao": C(960, look="judge", face=1), "ren": C(300, face=1, s=0.8), "lan": C(160, face=1, s=0.8)}
    sc = Talk("gao_speech", {"kind": "arena", "tod": "dusk", "view": "ring"}, cast, music=("villain_light", 0.4), amb="arena_dusk", lead=1.6, narr=("wide", "ren"))
    sc.sfx("gong", 0.7, at=sc.t0 + 0.2)
    sc.sfx("crowd_hush", 0.5, at=sc.t0 + 0.6)
    sc.L("Gao", "velvet", "Sects of the Nine Peaks. For three hundred years, the Alliance has asked Heaven for nothing.", shot="mcu")
    sc.act("gao", "arms_wide")
    sc.L("Gao", "velvet", "Tonight, we give. Every contestant will light a lantern and send it up to Heaven's Lantern, so that Heaven may see who we are.", shot="wide")
    sc.sfx("crowd_roar", 0.5)
    sc.L("Gao", "velvet", "The Lantern Rite. At the third watch. Bring your families. Bring your hopes. Heaven keeps the schedule.", shot="mcu", react=True)
    sc.act("gao", "idle")
    sc.L("Narrator", "cold", "There was no Lantern Rite in my first life. Not this year. Not any year.", shot="ren")
    sc.L("Lan", "cold", "Three hundred years, and they invent a festival on a Tuesday.", shot="two", to="ren")
    sc.end(0.4)

    # ── S06d Ah-Mei's boats ──
    cast = {"ahmei": C(860, pose="sit"), "ren": C(1160, face=-1)}
    sc = Talk("ahmei_boats", {"kind": "courtyard", "tod": "night"}, cast, music=("lament", 0.38), amb="night_calm", lead=1.4, narr=("ren", "wide"))
    sc.act("ahmei", "boat")
    sc.L("AhMei", "tiny", "Papa says every boat carries one person across. I made one for you.", shot="mcu")
    sc.L("Ren", "quiet", "I'm not dead, Ah-Mei.", shot="cu")
    sc.L("AhMei", "tiny", "Not yet. Papa says everybody gets one eventually, so it's better to have it early.", shot="mcu", react=True)
    sc.beat(1.2, "insert", what="paper_boat")
    sc.act("ren", "take_boat")
    sc.L("Ren", "quiet", "Did you make one for yourself?", shot="two")
    sc.L("AhMei", "tiny", "No. Papa will make mine. He promised. He makes them better.", shot="cu")
    sc.lamp("ahmei", "AH-MEI", "ASCENSION: 6 DAYS", d=3.6, red=True)
    sc.beat(1.6, "cu", who="ren")
    sc.L("Narrator", "heavy", "Wu Shen was three bays north, ferrying a village's dead. He had asked me for one thing. Keep her out of the sky.", shot="ren")
    sc.end(0.4)

    # ── S06e Jun and Ren, the courtyard steps ──
    cast = {"jun": C(820, pose="sit"), "ren": C(1120, pose="sit", face=-1)}
    sc = Talk("jun_steps", {"kind": "courtyard", "tod": "night"}, cast, music=("family", 0.36), amb="night_calm", lead=1.2, narr=("ren", "wide"))
    sc.L("Jun", "quiet", "Hey. You've been weird all day. Weirder than usual.", shot="mcu")
    sc.L("Ren", "quiet", "Thanks.", shot="cu")
    sc.L("Jun", "warm", "When I'm a Sword Saint, they'll carve my name on the Nine Peaks wall. Lu Jun, the Duck Saint. Probably. People will remember.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "People will remember.", shot="cu")
    sc.L("Jun", "quiet", "You say that like you know.", shot="two")
    sc.L("Ren", "quiet", "I do.", shot="cu")
    sc.act("jun", "laugh")
    sc.L("Jun", "warm", "See, that's the weird part. You say things like you've already read the end of the book.", shot="mcu")
    sc.act("jun", "idle")
    sc.lamp("jun", "LU JUN", "OIL: 731 DAYS", d=4.2)
    sc.L("Narrator", "heavy", "In my first life, Jun held the north stairs alone. He was nineteen. Nobody carved his name on any wall. I was the only one who remembered him. And then I died too.", shot="ren")
    sc.L("Jun", "quiet", "Ren? If I ever do something stupid and brave, make sure somebody tells it right.", shot="mcu")
    sc.L("Ren", "quiet", "I'll tell it right.", shot="cu")
    sc.L("Jun", "warm", "With the ducks.", shot="two")
    sc.L("Ren", "quiet", "With the ducks.", shot="two")
    sc.end(0.6)

    # ── S07 MIDPOINT: the lodging courtyard, night ──
    cast = {"ren": C(980), "feng": C(1400, look="feng", face=-1)}
    sc = Talk("feng_visit", {"kind": "courtyard", "tod": "night"}, cast, music=("mystery", 0.4), amb="night_calm", lead=2.0, narr=("wide", "ren"))
    sc.L("Narrator", "cold", "By the second watch, the whole town smelled of lantern paper.", shot="wide")
    sc.L("Feng", "posh", "Bai Ren.", shot="mcu")
    sc.L("Feng", "posh", "I watched your match. You humiliated the heir of a great sect in front of nine thousand people.", shot="mcu", react=True)
    sc.L("Ren", "cold", "I've done it before.", shot="cu")
    sc.L("Feng", "cold", "I remember.", shot="cu")
    sc.L("Feng", "posh", "My father says the Lantern Rite is an honor. Every contestant lights a lantern and sends it up to Heaven.", shot="two")
    sc.L("Feng", "quiet", "He also told me not to send mine. My father has never once refused an honor.", shot="mcu", react=True)
    sc.L("Ren", "cold", "Why are you telling me this?", shot="ots")
    sc.L("Feng", "cold", "Because the last time someone humiliated me, he also saved my life on the way out. I dislike owing people.", shot="mcu")
    sc.act("feng", "walk", x=2400)
    sc.sfx("footsteps", 0.5)
    sc.beat(1.8, "wide")
    sc.end(0.2)

    cast = {"ren": C(900), "yinyu": C(1420, look="yinyu", face=-1, pose="wall")}
    sc = Talk("delivery", {"kind": "courtyard", "tod": "night"}, cast, music=("mystery", 0.4), amb="night_calm", lead=0.4, narr=("ren", "wide"))
    sc.L("YinYu", "amused", "Delivery for the Keeper. Sign here. Or don't. I'll know either way.", shot="mcu")
    sc.L("Ren", "cold", "Who's it from?", shot="cu")
    sc.L("YinYu", "amused", "The Alliance. Nobody ever reads their invitations. It's always the fine print that kills you.", shot="mcu")
    sc.act("ren", "read")
    sc.sfx("paper_burn", 0.25)
    sc.L("Ren", "quiet", "Lantern Rite. Tonight, at the third watch. All contestants, guests, and their households are invited to offer a lantern to Heaven's Lantern.", shot="insert:scroll")
    sc.L("Ren", "cold", "Households.", shot="cu")
    sc.L("YinYu", "quiet", "That's the word I'd underline too.", shot="mcu")
    sc.L("Ren", "cold", "You knew before you brought it.", shot="cu")
    sc.L("YinYu", "amused", "I always know before I bring it. That's what makes me a good courier and a terrible friend.", shot="mcu")
    sc.L("Ren", "cold", "Are you going to tell me how tonight ends?", shot="cu")
    sc.L("YinYu", "quiet", "Last time, I didn't. This time... I haven't decided.", shot="cu")
    sc.sys("SCHEDULE UPDATE", ["ASCENSION · AH-MEI", "Rescheduled to: TONIGHT", "We apologize for any inconvenience!"], d=5.4, glitch=True)
    sc.L("System", "cheerful", "Schedule update! Ascension, Ah-Mei. Rescheduled to tonight. We apologize for any inconvenience!", shot="cu", to=None)
    sc.L("Ren", "hard", "Six days. You said six days.", shot="cu")
    sc.L("System", "cheerful", "Our schedules are subject to change. Thank you for your patience!", shot="wide")
    sc.L("Narrator", "heavy", "Somebody had moved a child's death forward by six days. You don't do that by accident. You do that with a calendar, and a seal.", shot="ren")
    sc.end(0.3)

    cast = {"gao": C(780, look="judge"), "suqing": C(1240, face=-1)}
    sc = Talk("balcony", {"kind": "courtyard", "tod": "night", "view": "balcony"}, cast, music=("villain", 0.42), amb="night_calm", lead=1.6, narr=("wide",))
    sc.act("gao", "beads")
    sc.L("Gao", "velvet", "A harvest needs a festival, Miss Su. Frightened people run. Happy people hold still and look up.", shot="mcu")
    sc.L("SuQing", "cold", "The Ledger doesn't care about your festival, Elder. The Ledger cares that the debt is collected on time.", shot="mcu")
    sc.L("Gao", "velvet", "Then we are partners in punctuality.", shot="two")
    sc.L("SuQing", "cold", "We are partners in nothing. I'm the auditor.", shot="cu")
    sc.L("Gao", "velvet", "And what does the auditor think of the Moonwell boy?", shot="mcu")
    sc.L("SuQing", "cold", "That he holds a broom like a man who has buried someone with it.", shot="cu")
    sc.beat(1.4, "insert", what="beads")
    sc.end(0.2)

    cast = {"lan": C(560), "jun": C(800), "tao": C(1040), "ren": C(1330, face=-1), "yinyu": C(1640, look="yinyu", face=-1, pose="wall")}
    sc = Talk("plan", {"kind": "courtyard", "tod": "night"}, cast, music=("tension", 0.4), amb="night_calm", lead=0.8, narr=("ren", "wide"))
    sc.L("Lan", "firm", "If we pull the girl out, they'll know. If we leave, Moonwell forfeits. And they'll still come for her.", shot="mcu")
    sc.L("Ren", "cold", "Then we don't run. We go to the Rite. All of us. And when the thread comes down, I cut it.", shot="mcu", react=True)
    sc.L("Jun", "fast", "Cut it with what? It's moonlight, Ren. You can't cut moonlight with a broom.", shot="mcu")
    sc.L("Ren", "cold", "I can snuff anything with a wick.", shot="cu")
    sc.act("tao", "gloves")
    sc.L("Tao", "soft", "My mother wrote this morning. She says the sea air is good for her. She says to thank the boy with the broom.", shot="mcu", react=True)
    sc.L("Ren", "quiet", "Tell her the boy says she's welcome.", shot="cu")
    sc.L("Tao", "soft", "I owe you a life, Ren. Let me spend it on the eastern stairs. I know the judges' guards. I trained half of them.", shot="mcu")
    sc.act("tao", "idle")
    sc.L("Tao", "soft", "And if the Lamp charges you for it?", shot="two")
    sc.L("Ren", "cold", "Then I pay.", shot="cu")
    sc.L("YinYu", "quiet", "Careful, Keeper. Everything you pay with tonight is something you'll need later.", shot="mcu")
    sc.lamp("yinyu", "YIN YU", "OIL: —", d=3.6)
    sc.L("Narrator", "cold", "She always said things like that. I had started writing them down.", shot="mcu", to="yinyu")
    sc.L("Lan", "firm", "Jun, you stay on the girl. Tao, the eastern stairs. Ren.", shot="mcu")
    sc.L("Lan", "warm", "Come back with all your fingers. I've only just taught you to hold a cup properly.", shot="cu", react=True)
    sc.L("Ren", "quiet", "Yes, Master.", shot="two")
    sc.end(0.6)

    # ── S08 THE LANTERN RITE ──
    cast = {"jun": C(700), "ahmei": C(860), "ren": C(1160, weapon="broom", face=-1), "gao": C(1800, look="judge", face=-1, s=0.8)}
    sc = Talk("rite", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True}, cast, music=("system", 0.45), amb="arena_dusk", lead=3.0,
              narr=("insert:lanterns_rise", "wide", "insert:moon_thread"))
    sc.sfx("crowd_hush", 0.5, at=sc.t0)
    sc.sfx("gong", 0.7, at=sc.t0 + 0.4)
    sc.L("Announcer", "shout", "Honored sects! The Lantern Rite begins! Light your lanterns, and let Heaven see you!", shot="insert:lanterns_rise")
    sc.sfx("lanterns", 0.6)
    sc.beat(3.0, "insert", what="lanterns_rise")
    sc.L("Narrator", "quiet", "Three thousand lanterns went up at once. It was the most beautiful thing I have ever seen. I hated every one of them.", shot="wide")
    sc.L("Jun", "quiet", "Ah-Mei. Hold my sleeve. Both hands. Whatever happens, you don't let go.", shot="mcu")
    sc.L("AhMei", "tiny", "Even if the ducks come out?", shot="cu")
    sc.L("Jun", "quiet", "Especially if the ducks come out.", shot="two")
    sc.act("ahmei", "palm_glow")
    sc.L("AhMei", "tiny", "Ren? My hand is warm.", shot="mcu")
    sc.beat(1.6, "insert", what="crescent_child")
    sc.L("Narrator", "heavy", "And then the moon looked down.", shot="insert:moon_thread")
    sc.sfx("low_drone", 0.6)
    sc.lamp("ahmei", "AH-MEI", "ASCENSION: NOW", d=4.0, red=True)
    sc.beat(1.4, "mcu", who="ahmei")
    sc.sys("ASCENSION IN PROGRESS", ["AH-MEI · 61 YEARS", "Please remain still", "for the best experience!"], d=4.8)
    sc.L("System", "cheerful", "Ascension in progress! Please remain still for the best experience!", shot="wide")
    sc.act("ren", "run", x=1500)
    sc.sfx("whoosh_heavy", 0.7)
    sc.beat(0.6, "wide")
    sc.act("gao", "beads")
    sc.end(0.0)

    # ── S08b Tao holds the eastern stairs ──
    fx = Fight("fight_tao", {"kind": "arena", "tod": "night", "view": "stands", "lanterns": True},
               {"tao": C(760, weapon="none", face=1), "guard": C(1240, look="guard", weapon="spear", face=-1)},
               music=("battle", 0.55), amb="arena_dusk", lead=0.2)
    fx.say("Guard", "gravel", "Step aside, Moonwell. Elder's orders.", hold=True)
    fx.say("Tao", "soft", "The Elder can come and ask me himself.", hold=True)
    fx.say("Tao", "cold", "Jade Rain Palm.", hold=False)
    fx.cur += 0.8
    fx.phase("guard", "tao", 14, seed=9, waves=False)
    fx.attack("tao", "guard", "palm", "heavy", d=0.45, power=1.6)
    fx.attack("tao", "guard", "palm", "fall", d=0.45, power=2.0)
    fx.guard(0.8)
    fx.say("Tao", "soft", "Forgive me. I'm the one who taught you that stance.", hold=True)
    fx.end(0.3)

    # ── S09 FIGHT 3 (finale): Ren vs Su Qinghe ──
    fx = Fight("fight_su", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "thread": True},
               {"ren": C(760, weapon="broom", face=1), "suqing": C(1240, weapon="sword", face=-1),
                "ahmei": C(1840, fighter=False, pose="float"), "jun": C(2060, fighter=False)},
               music=("battle_final", 0.6), amb="arena_dusk", lead=0.2)
    fx.sfx("sword_draw", 0.9, at=fx.t0)
    fx.fx("land", fx.t0 + 0.1, 1240, y=0, c=QI["suqing"])
    fx.camhint("talk", 3.0, who="suqing")
    fx.say("SuQing", "cold", "Stop, Keeper. That girl's oil was entered into the Ledger before she was born.", hold=True)
    fx.say("Ren", "cold", "Then I'm disputing the entry.", hold=True)
    fx.say("SuQing", "cold", "Disputes are settled in the ring.", hold=True)
    fx.say("Ren", "cold", "Fine.", hold=True)
    fx.say("SuQing", "cold", "Ledger Sword. First Entry. Debit.", hold=False)
    fx.cur += 1.6
    fx.wave("suqing", "ren", "dodge", name="Debit", charge=0.5, travel=0.35, power=1.8, kind="ledger")
    fx.attack("suqing", "ren", "swing", "block", d=0.4, push=110, power=1.4)
    fx.attack("suqing", "ren", "thrust", "parry", d=0.35)
    fx.attack("suqing", "ren", "swing2", "block", d=0.35, push=90)
    fx.say("Narrator", "cold", "She fought like an accountant. Every move took something from you, and wrote it down.", hold=False)
    fx.trade("suqing", "ren", n=8, d=0.27)
    fx.phase("suqing", "ren", 30, seed=5)
    fx.say("SuQing", "cold", "You're wasting motion, Keeper. Every wasted step is a debt.", hold=True)
    fx.say("Ren", "cold", "Then bill me.", hold=True)
    fx.phase("ren", "suqing", 20, seed=51)
    fx.attack("suqing", "ren", "swing", "hit", d=0.4, push=90, power=1.5)
    fx.guard(0.8, circle=40)
    fx.sys("STATUS", ["FLAME: 64%", "Mind the flame, Keeper."], d=3.2)
    fx.say("SuQing", "cold", "Your footwork is from the Moonwell manual. Your timing isn't from any manual at all. Who taught you?", hold=True)
    fx.say("Ren", "cold", "A war.", hold=True)
    fx.phase("ren", "suqing", 26, seed=6)
    fx.say("Narrator", "cold", "In my first life, I fought the Tide Lords of the Drowned Moon. Three of them at once, on the Moon Altar. None of them was this precise.", hold=False)
    fx.phase("suqing", "ren", 14, seed=61)
    fx.say("SuQing", "cold", "Again.", hold=True)
    fx.phase("ren", "suqing", 18, seed=62)
    fx.attack("ren", "suqing", "thrust", "parry", d=0.35)
    fx.attack("ren", "suqing", "sweep", "dodge", d=0.4, push=140)
    fx.jump("suqing", fx.pos["suqing"] - 380, h=300, d=0.75)
    fx.attack("suqing", "ren", "swing", "heavy", d=0.45, push=80, power=1.8, close=False)
    fx.guard(0.6)
    fx.attack("suqing", "ren", "thrust", "fall", d=0.45, push=90, power=2.0)
    fx.sys("STATUS", ["FLAME: 41%", "We recommend lying down.", "Permanently, if possible."], d=3.8, glitch=True)
    fx.guard(1.2)
    fx.say("SuQing", "cold", "Stay down. This isn't your debt.", hold=True)
    fx.rise("ren", d=1.0)
    fx.say("Ren", "hard", "Every lamp in that hall was my debt.", hold=True)
    fx.camhint("thread", 2.6)
    fx.cur += 2.6
    fx.say("Jun", "shout", "Ren! She's lifting off the ground!", hold=True)
    fx.say("Jun", "shout", "Nine Heavens Thunder Talisman! All of them!", hold=False)
    t = fx.cur
    for i in range(5):
        fx.fx("duck", t + i * 0.18, fx.pos["jun"], tx=fx.pos["suqing"] + (i - 2) * 60, d=F(0.8), c=QI["jun"])
        fx.sfx("quack", 0.6, at=t + i * 0.18 + 0.2)
    for i in range(5):
        fx.fx("blast", t + 0.85 + i * 0.18, fx.pos["suqing"] + (i - 2) * 70, c="#fff27a", p=1.3)
        fx.sfx("thunder", 0.6, at=t + 0.85 + i * 0.18)
    fx.mv("suqing", "parry", 1.6, at=t)
    fx.cur = t + 1.9
    fx.say("SuQing", "cold", "Ducks.", hold=True)
    fx.say("Ren", "cold", "Thunder talismans.", hold=False)
    fx.cur += 0.4
    fx.trade("ren", "suqing", n=8, d=0.26)
    fx.phase("ren", "suqing", 24, seed=7)
    fx.say("Lan", "shout", "Bai Ren! Your left shoulder! You always drop your left shoulder!", hold=False)
    fx.phase("suqing", "ren", 10, seed=71)
    fx.say("SuQing", "cold", "Second Entry. Credit.", hold=False)
    fx.cur += 0.9
    fx.attack("ren", "suqing", "swing", "parry", d=0.35)
    fx.wave("suqing", "ren", "block", name="Credit", charge=0.4, travel=0.3, power=2.0, kind="ledger")
    fx.say("Narrator", "cold", "Credit. Everything I hit her with came back with interest. I couldn't outpay her. Not with my own flame.", hold=False)
    fx.attack("suqing", "ren", "swing", "block", d=0.4, push=120)
    fx.attack("suqing", "ren", "swing2", "block", d=0.4, push=120)
    fx.guard(0.6)
    fx.say("Ren", "cold", "So I borrowed someone else's.", hold=True)
    t = fx.cur
    fx.mv("ren", "kindle", 3.2)
    fx.fx("kindle", t, fx.pos["ren"], d=F(3.6), c=QI["ren"])
    fx.camhint("wide", 3.2, at=t)
    fx.sfx("fire_whoomp", 0.8, at=t + 0.4)
    fx.sfx("riser", 0.8, at=t + 0.8)
    fx.sys("KINDLE", ["Borrowing flame from 3,000 lanterns.", "Interest applies!"], d=4.0, at=t + 0.6)
    fx.cur = t + 3.2
    fx.say("System", "cheerful", "Kindle! Borrowing flame from three thousand lanterns. Interest applies!", hold=True, circle=0)
    fx.say("Ren", "cold", "Put it on my tab.", hold=True, circle=0)
    fx.trade("ren", "suqing", n=6, d=0.24)
    fx.phase("ren", "suqing", 28, seed=8)
    fx.say("SuQing", "cold", "Borrowed flame burns twice as fast, Keeper. Who pays it back?", hold=True)
    fx.say("Ren", "cold", "Whoever's left.", hold=True)
    fx.phase("ren", "suqing", 12, seed=81)
    fx.attack("ren", "suqing", "palm", "heavy", d=0.45, push=90, power=2.2, color="#ffd08a")
    fx.attack("suqing", "ren", "swing", "block", d=0.4, push=40, power=2.0)
    t = fx.cur
    fx.mv("ren", "clash", 2.0)
    fx.mv("suqing", "clash", 2.0, at=t)
    fx.fx("beamclash", t, (fx.pos["ren"] + fx.pos["suqing"]) / 2, c=QI["ren"], c2=QI["suqing"], d=F(2.0))
    fx.camhint("slow", 2.0, at=t, who="ren")
    fx.sfx("sword_ring", 0.8, at=t)
    fx.sfx("low_drone", 0.6, at=t)
    fx.cur = t + 2.0
    fx.fx("blast", fx.cur, (fx.pos["ren"] + fx.pos["suqing"]) / 2, c="#ffffff", p=2.6)
    fx.fx("crack", fx.cur, (fx.pos["ren"] + fx.pos["suqing"]) / 2, y=0)
    fx.sfx("impact", 1.0)
    fx.sfx("stone_crack", 0.9)
    fx.mv("ren", "hit", 0.8, x1=fx.pos["ren"] - 220)
    fx.mv("suqing", "hit", 0.8, x1=fx.pos["suqing"] + 220)
    fx.camhint("punch", 0.6)
    fx.cur += 0.9
    fx.guard(0.8)
    fx.say("SuQing", "quiet", "You fight like someone who has already lost everything once.", hold=True)
    fx.say("Ren", "cold", "Twice.", hold=True)
    fx.say("Feng", "shout", "Bai Ren! Up!", hold=True)
    t = fx.cur
    fx.fx("wings", t, fx.pos["ren"], c=QI["feng"], d=F(2.2))
    fx.sfx("wind_burst", 0.9, at=t)
    fx.say("Feng", "shout", "Iron Crane Descends!", hold=False)
    fx.cur = t + 0.8
    fx.jump("ren", 1740, h=520, d=1.3)
    fx.say("Feng", "posh", "I'm only doing this because it annoys my father!", hold=False)
    t = fx.cur
    fx.sys("WARNING", ["Snuffing a Heaven's Lantern thread", "requires payment.", "Price: 1 year of Memory Oil.", "Proceed?"], d=5.6, at=t)
    fx.mv("ren", "reach", 4.8, at=t, h=520)
    fx.camhint("thread", 4.8, at=t)
    fx.cur = t
    fx.say("System", "cheerful", "Snuffing a Heaven's Lantern thread requires payment. Price, one year of Memory Oil. Proceed?", hold=False)
    fx.cur = t + 5.0
    fx.say("Ren", "cold", "Proceed.", hold=False)
    fx.cur += 0.8
    t = fx.cur
    fx.mv("ren", "snuff", 2.4, at=t, h=520)
    fx.fx("wick", t, 1830, y=-1000, c="#ffffff", d=F(1.6))
    fx.fx("snuffwave", t + 1.6, 1830, y=-1000, c="#ffffff", p=3)
    fx.fx("threadcut", t + 1.6, 1840, d=F(3.0))
    fx.camhint("slow", 2.4, at=t, who="ren")
    fx.sfx("heartbeat", 0.7, at=t)
    fx.sfx("snuff", 1.0, at=t + 1.6)
    fx.sfx("nova", 0.9, at=t + 1.65)
    fx.sfx("low_boom", 0.9, at=t + 1.7)
    fx.sys("MEMORY OIL", ["Year 23 · burned.", "Thank you for your payment!"], d=4.4, at=t + 2.0, glitch=True)
    fx.cur = t + 2.4
    fx.mv("ren", "fall", 1.2, x1=1700)
    fx.mv("ahmei", "caught", 1.2, at=fx.cur)
    fx.sfx("land_heavy", 0.7, at=fx.cur + 1.1)
    fx.cur += 1.4
    fx.say("Narrator", "heavy", "Year twenty-three. Afterwards I reached for it, the way you touch the gap of a missing tooth. There was nothing there.", hold=True, circle=0)
    fx.say("Narrator", "heavy", "I don't know what I lost. That's how the Lamp likes it.", hold=True, circle=0)
    fx.end(0.4)

    # ── S10 AFTERMATH + CLIFFHANGER ──
    cast = {"gao": C(960, look="judge", face=1), "ren": C(320, face=1, s=0.8, weapon="broom"), "jun": C(140, face=1, s=0.8, pose="hold_child")}
    sc = Talk("spin", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "after": True}, cast, music=("villain_light", 0.4), amb="arena_dusk", lead=1.2, narr=("wide",))
    sc.sfx("crowd_roar", 0.5, at=sc.t0)
    sc.L("Announcer", "shout", "What a display! The Lantern Rite has concluded early! Moonwell advances to the finals!", shot="wide")
    sc.act("gao", "arms_wide")
    sc.L("Gao", "velvet", "Heaven has seen us. That is enough for one night. Go home, all of you. Sleep well.", shot="mcu")
    sc.act("gao", "beads")
    sc.L("Narrator", "cold", "Nine thousand people went home believing they had watched fireworks.", shot="wide")
    sc.L("Jun", "quiet", "She's asleep. She's just asleep, Ren. She's warm.", shot="mcu")
    sc.end(0.4)

    cast = {"jun": C(520, pose="hold_child"), "ren": C(900, weapon="broom"), "suqing": C(1300, face=-1, weapon="sword")}
    sc = Talk("cliff", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "after": True}, cast, music=("cliff", 0.5), amb="arena_dusk", lead=1.4,
              narr=("ren", "wide"))
    sc.act("suqing", "sheathe")
    sc.sfx("sword_sheathe", 0.8)
    sc.L("SuQing", "cold", "Entry disputed. The Ledger will review your case, Keeper.", shot="mcu")
    sc.act("suqing", "toss_broom")
    sc.L("SuQing", "smug", "Keep the broom. It's earned interest.", shot="two")
    sc.L("Ren", "cold", "Who are you? I know everyone at this tournament. You weren't here. You weren't here before.", shot="cu", react=True)
    sc.beat(1.4, "cu", who="suqing")
    sc.sys("SCAN COMPLETE", ["LIFE LAMP · SU QINGHE", "OIL: —"], d=5.0, glitch=True)
    sc.lamp("suqing", "SU QINGHE", "OIL: —", d=8.0)
    sc.L("System", "cheerful", "Scan complete!", shot="mcu", to="suqing")
    sc.L("Ren", "cold", "You don't have a lamp.", shot="cu")
    sc.beat(1.2, "cu", who="suqing")
    sc.act("suqing", "smile")
    sc.L("SuQing", "soft", "You said that last time too.", shot="cu", react=False)
    sc.beat(1.6, "cu", who="ren")
    sc.act("suqing", "walk", x=2500)
    sc.sfx("heartbeat", 0.6)
    sc.beat(2.2, "wide")
    sc.end(0.2)

    sc = Talk("gao_reveal", {"kind": "arena", "tod": "night", "view": "stands", "lanterns": True}, {"gao": C(980, look="judge")},
              music=("villain", 0.45), amb="arena_dusk", lead=0.4, narr=("insert:gao_sleeve", "wide", "insert:beads"))
    sc.beat(2.0, "mcu", who="gao")
    sc.beat(2.4, "insert", what="gao_sleeve")
    sc.sfx("drip", 0.8, at=sc.cur - 1.8)
    sc.act("gao", "smile")
    sc.L("Gao", "velvet", "Rescheduled, then.", shot="cu")
    sc.L("Narrator", "heavy", "Somebody at this tournament had written a child's death into the Alliance calendar. Somebody else had just told me I'd lived this night before.", shot="insert:beads")
    sc.L("Narrator", "heavy", "And I didn't remember either of them.", shot="wide")
    sc.end(0.6)

    cast = {"ren": C(1060, weapon="broom", face=-1, pose="sit"), "lan": C(720)}
    sc = Talk("lan_after", {"kind": "arena", "tod": "night", "view": "ring", "lanterns": True, "after": True}, cast, music=("family", 0.4), amb="arena_dusk", lead=1.0, narr=("ren",))
    sc.L("Lan", "quiet", "What did it cost?", shot="mcu")
    sc.L("Ren", "quiet", "I don't know. That's the problem.", shot="cu")
    sc.act("lan", "walk", x=960)
    sc.beat(1.6, "two", who="lan", other="ren")
    sc.act("lan", "hug")
    sc.beat(3.4, "two", who="ren", other="lan")
    sc.L("Lan", "quiet", "Then we'll find out together. Chin up, brat.", shot="two")
    sc.beat(2.0, "wide")
    sc.end(0.3)

    sc = Scene("tbc", "card", {"card": "tbc", "title": "To be continued…"}, {})
    EP.S(sc.t0, "bell_far", 0.7)
    sc.cur += 4.0
    sc.music = ("cliff", 0.5)
    sc.end(0.0)

    sc = Talk("endcard", {"kind": "endcard"}, {}, music=("endcard", 0.55), amb=None, lead=0.6, narr=("wide",))
    sc.L("Narrator", "cold", "One thread cut. One year gone. One stranger who remembers me.", shot="wide")
    sc.L("Narrator", "warm", "Next time, Nine Peaks: Finals. Subscribe, and mind the flame.", shot="wide")
    sc.beat(8.0, "wide")
    sc.end(0.0)


def main():
    episode()
    total = EP.t
    merged = []
    for m in EP.music:  # one continuous cue when consecutive scenes share a mood
        if merged and merged[-1]["mood"] == m["mood"] and abs(merged[-1]["at"] + merged[-1]["dur"] - 1.2 - m["at"]) < 0.5:
            merged[-1]["dur"] = round(m["at"] + m["dur"] - merged[-1]["at"], 2)
        else:
            merged.append(m)
    EP.music = merged
    cue = {"name": "ep6", "dur": round(total + 0.5, 2), "music": EP.music, "amb": EP.amb, "sfx": EP.sfx, "lines": EP.lines}
    (HERE / "tools" / "cues" / "ep6.json").write_text(json.dumps(cue, indent=1, ensure_ascii=False))
    out = {"frames": F(total), "scenes": EP.scenes}
    (HERE / "src" / "gen" / "ep6.json").write_text(json.dumps(out, ensure_ascii=False))
    words = sum(len(l["text"].split()) for l in EP.lines)
    print(f"ep6: {len(EP.scenes)} scenes, {len(EP.lines)} lines, {words} words, {total / 60:.2f} min")
    for s in EP.scenes:
        print(f"  {s['id']:<16} {s['kind']:<8} {s['from'] / 60 / 60:6.2f}m  {(s['to'] - s['from']) / 60:6.1f}s")


if __name__ == "__main__":
    main()
