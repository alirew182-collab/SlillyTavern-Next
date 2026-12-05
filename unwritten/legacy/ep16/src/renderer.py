"""Frame renderer shared by the long video (16:9) and the trailer (9:16).

A 'shot' = one script line (cut a beat before the line starts). Its `visual` string decides
the background (parallax layers or a full-frame insert), characters + expressions, the System
window and extras. Events (shake, flash, impact frames, onomatopoeia) are tied to the line's
SFX and timecodes from the real audio."""
import math
import re
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

import backgrounds as BGS
import characters as CH
import rig as RIG
import effects as FX
import inserts as INS
import ui_system as UI
from common import (AUDIO, CYAN, FIRE, GOLD, INK, SPEAKER_COLOR, SPEAKER_NAME, SR, WHITE,
                    ease, ease_out, font, read_wav)

SQ = BGS.SQ
import cv2  # noqa: E402

_NP = {}


def _np_layer(key, img):
    if key not in _NP:
        _NP[key] = np.asarray(img.convert("RGBA"))
    return _NP[key]
CHARS = {"kai": "Kai", "lucien": "Lucien", "varn": "Varn", "elsa": "Elsa", "tobias": "Tobias",
         "guard": "Guard", "editor": "Editor", "mira": "Mira", "seren": "Seren", "corvin": "Corvin",
         "dorian": "Dorian", "finn": "Finn", "hollow": "Hollow", "king": "HollowKing", "aria": "Aria", "rook": "Rook", "celia": "Celia", "cassius": "Cassius", "bram": "Bram", "hal": "Hal", "pip": "Pip", "odile": "Odile", "draft": "DraftLucien", "queen": "Queen", "vesper": "Vesper"}
EXPR = {"shock": "shock", "panic": "shock", "confused": "shock", "nervous": "shock",
        "surprised": "shock", "awe": "shock", "pain": "angry", "shout": "angry", "angry": "angry",
        "determined": "angry", "urgent": "angry", "suspicious": "angry", "tense": "calm",
        "serious": "calm", "thoughtful": "calm", "sad": "calm", "calm": "calm", "smile": "smirk",
        "smirk": "smirk", "deadpan": "calm", "blade": "smirk", "sleep": "calm", "weak": "calm"}

BG_MAP = {
    "ink_throne": ("library", "ink"), "ink_throne_red": ("library", "ink_red"), "page_bridge": ("library", "pages"),
    "bedroom": ("modern", ""), "bedroom_phone": ("modern", ""),
    "servant_room": ("room", "servant"), "laundry": ("room", "laundry"), "pantry": ("room", "kitchen"),
    "kitchen": ("room", "kitchen"), "elsa_office": ("room", "office"), "tobias_room": ("room", "tobias"),
    "cellar_door": ("room", "cellar"),
    "corridor_day": ("corridor", "day"), "corridor_night": ("corridor", "night"),
    "east_wing_corridor": ("corridor", "night"), "corridor_loop": ("corridor", "night"),
    "servant_hall": ("corridor", "day"), "servant_hall_night": ("corridor", "night"),
    "stairs_shadow": ("hall", "night"), "west_tower": ("corridor", "night"), "east_door": ("corridor", "night"),
    "east_wing_fire": ("corridor", "fire"),
    "dining_hall": ("hall", "day"), "dining_hall_floor": ("hall", "day"),
    "great_hall_fire": ("hall", "fire"), "hall_fire": ("hall", "fire"),
    "garden_day": ("garden", "day"), "garden_night": ("garden", "night"),
    "manor_gate_day": ("manor_ext", "gate_day"), "manor_gate_night": ("manor_ext", "gate_night"),
    "manor_ext_night": ("manor_ext", "night"), "manor_dawn": ("garden", "dawn"),
    "flash_fire_memory": ("manor_ext", "fire"),
    "library": ("library", "night"), "archive": ("library", "archive"), "archive_red": ("library", "archive_red"),
    "great_hall": ("hall", "night"), "mirror": ("room", "servant"), "north_tower": ("room", "north"),
    "academy": ("manor_ext", "academy"), "academy_hall": ("hall", "academy"), "tower_top": ("tower", "day"),
    "carriage": ("carriage", "day"), "restricted": ("library", "restricted"),
    "restricted_red": ("library", "archive_red"), "archive_gold": ("library", "archive_gold"),
    "bell_tower": ("belltower", "day"), "bell_tower_sunset": ("belltower", "sunset"), "system_world": ("system", ""),
    "forest": ("garden", "forest"), "training_yard": ("garden", "yard"), "festival": ("garden", "festival"),
    "tavern": ("room", "tavern"), "infirmary": ("room", "infirmary"),
    "north_camp": ("garden", "snow"), "dungeon": ("corridor", "dungeon"), "drafts_tower": ("library", "archive"),
    "cathedral": ("hall", "cathedral"), "tower_night": ("tower", "night"), "chapel": ("hall", "night"), "lower_town": ("garden", "town"),
    "lower_town_night": ("garden", "town_night"), "arena": ("garden", "yard"), "banquet": ("hall", "night"), "lower_town_snow": ("garden", "town_snow"),
    "casino": ("hall", "casino"), "lark": ("garden", "lark"), "lark_bridge": ("garden", "lark_bridge"),
    "witch_archive": ("library", "witch"), "witch_archive_red": ("library", "witch_red"),
    "study": ("library", "study"), "rooftop_night": ("manor_ext", "roof"),
    "sky_tear": ("manor_ext", "tear"), "sky_tear_night": ("manor_ext", "tear_night"), "roof_dawn": ("manor_ext", "roof_dawn"),
    "author_room": ("modern", "author"), "train_night": ("modern", "train"), "garden_erase": ("garden", "erase"),
    "ink_storm": ("manor_ext", "ink"), "archive_blank": ("library", "blank"), "night_bus": ("modern", "bus"),
    "city_rain": ("modern", "street"), "kai_flat": ("modern", "flat"), "author_dawn": ("modern", "author_dawn"),
    "soup_shop": ("modern", "soup"), "bookshop": ("modern", "bookshop"), "manor_spring": ("manor_ext", "spring"),
    "coronation": ("hall", "coronation"), "lake": ("garden", "lake"),
    "tower_outline": ("draft", "outline"), "tower_sketch": ("draft", "sketch"), "tower_cut": ("draft", "cut"),
}
INSERT_MAP = {"book_cover": "book_cover", "book_page": "book_page", "phone_comment": "phone_comment",
              "uniform_tag": "uniform_tag", "evidence_board": "evidence_board",
              "tobias_hands": "tobias_hands", "drawing": "drawing", "letter": "letter",
              "blade_closeup": "blade_closeup", "flashback_north": "flashback_north",
              "map_north": "map_north", "cliche_panel": "cliche_panel", "varn_portrait": "varn_portrait",
              "fade_black": "fade_black", "black": "black", "series_logo": "series_logo",
              "name_tag": "name_tag", "draft_page": "draft_page", "kai_hands": "kai_hands",
              "red_mark": "red_mark", "quill": "quill", "quill_write": "quill_write",
              "window_rain": "window_rain", "window_clear": "window_clear", "memory_photo": "memory_photo",
              "calendar": "calendar", "lucien_hands": "lucien_hands", "manuscript": "manuscript",
              "bell_closeup": "bell_closeup", "class_select": "class_select", "class_card": "class_card",
              "difficulty": "difficulty", "card": "card"}
PARTICLES = {"fire": "embers", "room": "dust", "corridor": "dust", "hall": "dust", "library": "dust",
             "tower": None, "carriage": "dust", "belltower": None, "system": "dust",
             "garden": None, "manor_ext": None, "modern": "dust", "draft": "dust"}

SHAKE = {"impact": (11, 0.12), "impact_big": (16, 0.18), "crash": (13, 0.15), "sub_drop": (5, 0.2),
         "blade_swing": (8, 0.1), "door_slam": (8, 0.1), "magic_flare": (7, 0.12),
         "whoosh_fire": (10, 0.15), "impact_soft": (4, 0.08), "glass": (6, 0.1)}


def parse_visual(vis):
    toks = [t.strip() for t in vis.split("|") if t.strip()]
    out = {"bg": None, "insert": None, "chars": [], "ui": None, "flags": [], "text": None, "title": None}
    for i, tok in enumerate(toks):
        head = tok.split()[0]
        if ":" in head:
            k, v = head.split(":", 1)
            rest = tok[len(head):].strip()
            if k in CHARS:
                words = (v + " " + rest).split()
                out["chars"].append((CHARS[k], words))
                continue
            if k == "ui":
                out["ui"] = tok[3:].strip()
                continue
            if k == "text":
                out["text"] = tok[5:].strip()
                out["flags"].append(tok)
                continue
            if k == "title":
                out["title"] = tok[6:].strip()
                continue
            out["flags"].append(tok)
            continue
        if i == 0 and head in BG_MAP:
            out["bg"] = BG_MAP[head]
            out["flags"] += tok.split()[1:]
            out["bg_name"] = head
            continue
        if i == 0 and head in INSERT_MAP:
            out["insert"] = INSERT_MAP[head]
            out["flags"] += tok.split()[1:]
            continue
        if i == 0 and head in ("page_turn",):
            out["insert"] = "title"
            continue
        if i == 0 and head in ("montage_triptych", "split_panel"):
            out["insert"] = head
            continue
        out["flags"] += tok.split()
    return out


class Renderer:
    def __init__(self, tl, W=1920, H=1080, fps=24, subs=True, portrait=False, scene_fades=True,
                 shake_mult=1.0):
        self.tl, self.W, self.H, self.fps = tl, W, H, fps
        self.subs, self.portrait = subs, portrait
        self.scene_fades, self.shake_mult = scene_fades, shake_mult
        self.lines = tl["lines"]
        self.scenes = tl["scenes"]
        self._build_shots()
        self._mouth = {}
        self.dark = Image.new("RGBA", (W, H), (0, 0, 0, 255))

    # ------------------------------------------------------------------ shots
    def _build_shots(self):
        shots = []
        last_bg = {}
        for i, ln in enumerate(self.lines):
            v = parse_visual(ln["visual"])
            sc = ln["scene"]
            if v["bg"] is None and v["insert"] is None:
                v["bg"] = last_bg.get(sc, ("system", "") if sc == "s01_hook" else ("corridor", "night"))
                v["inherited"] = True
            if v["bg"] == ("belltower", "day") and "broken" in v["flags"]:
                v["bg"] = ("belltower", "day_broken")
            if v["bg"] is not None:
                last_bg[sc] = v["bg"]
            first_in_scene = i == 0 or self.lines[i - 1]["scene"] != sc
            sc_obj = next(s for s in self.scenes if s["scene"] == sc)
            start = sc_obj["start"] if first_in_scene else ln["start"] - 0.12
            if ln["chime_at"] is not None and not first_in_scene:
                start = ln["chime_at"] - 0.1
            if "shot_start" in ln:
                start = ln["shot_start"]
            shots.append({"i": i, "line": ln, "v": v, "start": start, "scene": sc})
        for k, s in enumerate(shots):
            nxt = shots[k + 1]["start"] if k + 1 < len(shots) else self.tl["story_end"]
            if k + 1 < len(shots) and shots[k + 1]["scene"] != s["scene"]:
                nxt = next(x for x in self.scenes if x["scene"] == shots[k + 1]["scene"])["start"]
            s["end"] = nxt
        self.shots = shots
        # whip-pan where the location changes inside a scene
        for k in range(1, len(shots)):
            a, b = shots[k - 1], shots[k]
            b["whip"] = (a["scene"] == b["scene"] and a["v"]["bg"] != b["v"]["bg"]
                         and a["v"]["insert"] is None and b["v"]["insert"] is None
                         and not b["v"].get("inherited"))

    def survival_at(self, idx):
        val = 0.3
        for ln in self.lines[:idx + 1]:
            if ln["speaker"] == "System":
                c = UI.parse_counter(" ".join(UI.ui_text(ln["text"])).lower())
                if c:
                    val = c[1]
        return val

    def shot_at(self, t):
        lo, hi = 0, len(self.shots) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.shots[mid]["start"] <= t:
                lo = mid
            else:
                hi = mid - 1
        return self.shots[lo]

    def scene_at(self, t):
        cur = self.scenes[0]
        for s in self.scenes:
            if t >= s["start"]:
                cur = s
        return cur

    # ------------------------------------------------------------------ audio-driven bits
    def mouth(self, line, t):
        lid = line["id"]
        if lid not in self._mouth:
            a = read_wav(AUDIO / "vox" / f"{lid}.wav")
            hop = SR // self.fps
            n = len(a) // hop + 1
            a = np.pad(a, (0, n * hop - len(a)))
            rms = np.sqrt((a.reshape(n, hop) ** 2).mean(1))
            rms = rms / (rms.max() + 1e-9)
            self._mouth[lid] = rms
        rms = self._mouth[lid]
        k = int((t - line["start"]) * self.fps)
        if k < 0 or k >= len(rms):
            return 0
        v = rms[k]
        return 0 if v < 0.12 else (1 if v < 0.45 else 2)

    # ------------------------------------------------------------------ layers
    def _layer(self, img, z, cx, cy, f):
        """Crop one SQxSQ layer with camera zoom z (>=1) and centre (cx, cy) scaled by depth f."""
        W, H = self.W, self.H
        if self.portrait:
            bw, bh = SQ * W / H, SQ
        else:
            bw, bh = SQ, SQ * H / W
        zz = 1 + (z - 1) * f + (0.04 if f > 1 else 0)
        w, h = bw / zz, bh / zz
        x = SQ / 2 + cx * f - w / 2
        y = SQ / 2 + cy * f - h / 2
        x = min(max(x, 0), SQ - w)
        y = min(max(y, 0), SQ - h)
        arr = _np_layer(id(img), img)
        sxs, sys_ = W / w, H / h
        M = np.array([[sxs, 0, -x * sxs], [0, sys_, -y * sys_]], np.float32)
        out = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return Image.fromarray(out, "RGBA")

    @lru_cache(maxsize=96)
    def _scaled_char(self, name, expr, m, blink, sil, size):
        return CH.get(name, expr, m, blink, sil).resize((size, int(size * 1100 / 900)), Image.BILINEAR)

    def camera(self, shot, t):
        k = shot["i"]
        p = (t - shot["start"]) / max(0.4, shot["end"] - shot["start"])
        p = ease(p)
        zin = k % 2 == 0
        z = 1.0 + 0.06 * (p if zin else 1 - p)
        if "breaking" in shot["v"]["flags"]:
            z = 1.0 + 0.12 * p
        dirx = (-1) ** (k // 2)
        cx = dirx * (p - 0.5) * 70
        cy = (-1) ** k * (p - 0.5) * 30
        return z, cx, cy

    # ------------------------------------------------------------------ characters
    def char_layout(self, shot):
        chars = shot["v"]["chars"]
        n = len(chars)
        W, H = self.W, self.H
        ui = self.has_ui(shot)
        out = []
        for j, (name, words) in enumerate(chars):
            close = "closeup" in words or "closeup" in shot["v"]["flags"]
            full = "full" in words
            if self.portrait:
                scale = (1.4 if close else 1.08) * W / 900
                x = W * (0.5 if n == 1 else (0.3 if j == 0 else 0.72))
                face_y = H * (0.31 if close else 0.29)
                if n == 2:
                    scale *= 0.72
            else:
                scale = (1.75 if close else (0.88 if not full else 0.98)) * H / 1100
                if n == 1:
                    x = W * (0.3 if ui else (0.5 if close else (0.38 if shot["i"] % 2 else 0.62)))
                else:
                    x = W * (0.27 if j == 0 else 0.73)
                face_y = H * (0.42 if close else 0.39)
            out.append((name, words, scale, x, face_y))
        return out

    def draw_head_flags(self, layer, X, top, size, n, t):
        """Nightmare mode: small red death flags floating over a character's head."""
        d = ImageDraw.Draw(layer)
        fw = max(16, size * 0.045)
        top = max(fw * 2.6, top)
        if n == 0:
            d.text((X, top - fw), "0", font=font("anton", int(fw * 2.2)), fill=(200, 210, 230),
                   anchor="mm", stroke_width=4, stroke_fill=INK)
            return
        gap = fw * 1.25
        per = 12 if n > 12 else n
        rows = [min(per, n - r * per) for r in range((n + per - 1) // per)]
        top = max(top, fw * 2.6 + (len(rows) - 1) * fw * 2.3)
        for k in range(n):
            r, j = divmod(k, per)
            m = rows[r]
            x0 = X - gap * (m - 1) / 2
            bob = math.sin(t * 2.2 + k * 0.9) * fw * 0.18
            fx, fy_ = x0 + j * gap, top - fw * 1.8 - r * fw * 2.3 + bob - (abs(j - (m - 1) / 2) * -fw * 0.25)
            d.line([(fx, fy_), (fx, fy_ + fw * 1.9)], fill=INK, width=max(3, int(fw * 0.16)))
            d.polygon([(fx, fy_), (fx + fw, fy_ + fw * 0.33), (fx, fy_ + fw * 0.7)], fill=(230, 40, 50),
                      outline=INK)

    def draw_chars(self, layer, shot, t, z, cx, cy, sx, sy):
        line = shot["line"]
        casual = shot["v"]["bg"] == ("modern", "")
        for name, words, scale, x, face_y in self.char_layout(shot):
            if casual and name == "Kai":
                name = "KaiCasual"
            if name == "Corvin" and "editor_eyes" in words:
                name = "CorvinEditor"
            exp = "calm"
            for w_ in words:
                if w_ in EXPR:
                    exp = EXPR[w_]
                    break
            sil = "silhouette" in words or "back" in words
            base_name = {"KaiCasual": "Kai", "CorvinEditor": "Corvin"}.get(name, name)
            if base_name == "Corvin" and line["speaker"] == "Editor":
                base_name = "Editor"
                speaking_override = True
            else:
                speaking_override = False
            speaking = (line["speaker"] == base_name and line["speaker"] != "Kai_inner") or speaking_override
            m = self.mouth(line, t) if speaking else 0
            if line["emotion"] == "shout" and speaking and m:
                m = 2
            ph = hash(name) % 100 / 10
            per = 3.6 + (hash(name) % 13) / 10
            blink = ((t + ph) % per) < 0.12 or "sleep" in words
            breath = 1.5 * math.sin(2 * math.pi * t / 3.3 + ph)
            s = scale * (1 + (z - 1))
            size = max(40, int(900 * s / 4) * 4)
            # ---- anime acting (ep13+): settle-in, shock push, talking head tilt/nod, idle sway
            age_sh = t - shot["start"]
            raw = next((w_ for w_ in words if w_ in EXPR), "calm")
            if exp == "shock" and age_sh < 0.3:
                size = int(size * (1 + 0.07 * (1 - ease(age_sh / 0.3))) / 4) * 4
            use_rig = not sil and "erasing" not in words and "erasing" not in shot["v"]["flags"] and "fade" not in words
            img = None if use_rig else self._scaled_char(name, exp, m, blink, sil, size)
            tilt = 0.0
            nod = 0.0
            if speaking and not sil:
                tilt = 1.4 * math.sin(2 * math.pi * t / 1.9 + ph) + (1.2 if line["emotion"] in ("shout", "angry") else 0)
                nod = 4 * abs(math.sin(2 * math.pi * t / 0.8)) * size / 900
            if tilt and img is not None:
                img = img.rotate(tilt, resample=Image.BICUBIC, center=(size / 2, 600 * size / 900))
            breath += nod + 3 * math.sin(2 * math.pi * t / 2.7 + ph) * size / 900
            sway = 4 * math.sin(2 * math.pi * t / 5.3 + ph) * size / 900
            if age_sh < 0.32:
                sway += (1 - ease(age_sh / 0.32)) * 36 * (1 if x > self.W / 2 else -1)
            x = x + sway / max(z, 0.01)
            fy = 425 * size / 900
            W2 = self.W / 2
            bw = SQ if not self.portrait else SQ * self.W / self.H
            kk = self.W / (bw / z)
            X = W2 + (x - W2) * z + (cx - sx) * kk
            Y = self.H / 2 + (face_y - self.H / 2) * z + (cy - sy) * kk + breath
            alpha = 1.0
            if "fade" in words:
                alpha = 1 - ease((t - shot["start"]) / max(0.5, shot["end"] - shot["start"]))
            if "rim_light" in shot["v"]["flags"] or any(f.startswith("rim_light") for f in shot["v"]["flags"]):
                col = GOLD if "gold" in shot["v"]["flags"] else CYAN
                BGS.glow(layer, col, (X - size * 0.45, Y - fy * 0.9, X + size * 0.45, Y + size * 0.9), 70, 90)
            if "erasing" in words or "erasing" in shot["v"]["flags"]:
                arr = np.asarray(img).copy()
                rng = np.random.default_rng(int(t * self.fps))
                rows = rng.random(arr.shape[0]) < 0.22 + 0.1 * math.sin(t * 7)
                arr[rows, :, 3] = (arr[rows, :, 3] * 0.1).astype(np.uint8)
                band = int((t * 140) % arr.shape[0])
                arr[band:band + 14] = np.roll(arr[band:band + 14], int(rng.integers(-30, 30)), axis=1)
                arr[..., 3] = (arr[..., 3] * (0.72 + 0.18 * math.sin(t * 11))).astype(np.uint8)
                img = Image.fromarray(arr, "RGBA")
                BGS.glow(layer, CYAN, (X - size * 0.4, Y - fy * 0.8, X + size * 0.4, Y + size * 0.8), 70, 50)
            if alpha < 1:
                img = img.copy()
                img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
            if sil and name == "Varn":
                BGS.glow(layer, FIRE, (X - size * 0.5, Y - fy, X + size * 0.5, Y + size), 90, 70)
            if use_rig:
                k_ = size / 900
                arms, bdx, bdy, wide = RIG.choose(name, words, line, speaking, t - line["start"], X > self.W / 2)
                # heights: taller people stand taller (feet share one floor), relative to Kai
                solo_close = len(shot["v"]["chars"]) <= 1 and ("closeup" in words or "closeup" in shot["v"]["flags"])
                # a solo close-up frames the face whatever the height (Pip was cropped to her hair)
                Yr = Y + (RIG.foot_offset("Kai") - RIG.foot_offset(name)) * k_ * (0.08 if solo_close else 0.55)
                if wide and "closeup" not in words and "closeup" not in shot["v"]["flags"]:
                    k_ *= 0.62
                    Yr = self.H * 0.97 - RIG.foot_offset(name) * k_
                trail = [] if "write_air" in str(arms) else None
                RIG.draw(layer, name, exp, m, blink, arms, k_, X, Yr, tilt, bdx, bdy)
                if not sil:
                    FX.manpu(layer, raw, X, Yr - 425 * k_, 900 * k_, t)
                nfl = next((int(w_[5:]) for w_ in words if re.fullmatch(r"flags\d+", w_)), None)
                if nfl is not None:
                    self.draw_head_flags(layer, X, Yr - 425 * k_ + 900 * k_ * 0.1, 900 * k_, nfl, t)
                continue
            layer.alpha_composite(img, (int(X - size / 2), int(Y - fy)))
            if not sil:
                FX.manpu(layer, raw, X, Y - fy, size, t)
            nfl = next((int(w_[5:]) for w_ in words if re.fullmatch(r"flags\d+", w_)), None)
            if nfl is not None:
                self.draw_head_flags(layer, X, Y - fy + size * 0.1, size, nfl, t)

    def has_ui(self, shot):
        if shot["v"]["insert"] == "difficulty" and shot["v"]["ui"] is None:
            return False        # the meter already shows the System's words
        return shot["line"]["speaker"] == "System" or shot["v"]["ui"] is not None

    # ------------------------------------------------------------------ extras
    def draw_extras(self, layer, shot, t, front):
        fl = " ".join(shot["v"]["flags"])
        W, H = self.W, self.H
        d = ImageDraw.Draw(layer)
        age = t - shot["start"]
        if not front:
            if "chandelier_fall" in fl:
                k = ease(min(1, age / 0.7))
                cy = -H * 0.2 + k * H * 0.75
                d.ellipse([W * 0.32, cy - 50, W * 0.68, cy + 50], outline=GOLD + (255,), width=16)
                for j in range(7):
                    a = j / 7 * 2 * math.pi
                    d.line([(W / 2, cy - 300), (W / 2 + math.cos(a) * W * 0.17, cy)], fill=(40, 30, 20, 255), width=5)
            if "crowd_silhouettes" in fl:
                for j in range(7):
                    x = (j * 0.17 + age * (0.25 if j % 2 else -0.3)) % 1.2 - 0.1
                    hh = H * (0.42 + (j % 3) * 0.06)
                    X = x * W
                    d.ellipse([X - 34, H - hh - 70, X + 34, H - hh], fill=(8, 6, 10, 255))
                    d.rounded_rectangle([X - 60, H - hh, X + 60, H + 20], 30, fill=(8, 6, 10, 255))
            if "uniform" in fl:
                x0, y0 = W * 0.72, H * 0.18
                d.polygon([(x0, y0), (x0 + 260, y0), (x0 + 300, y0 + 560), (x0 - 40, y0 + 560)], fill=(24, 26, 36, 255), outline=INK)
                d.rounded_rectangle([x0 + 60, y0 + 140, x0 + 220, y0 + 200], 8, fill=(200, 160, 80, 255), outline=INK, width=4)
                d.text((x0 + 140, y0 + 170), "BUTLER #2", font=font("anton", 30), fill=(50, 30, 10, 255), anchor="mm")
            if "crown_ghost" in fl:
                cx, cy = W * 0.62 if not self.portrait else W * 0.5, H * 0.12
                g = Image.new("RGBA", layer.size, (0, 0, 0, 0))
                gd = ImageDraw.Draw(g)
                s = 90
                gd.polygon([(cx - s, cy + s * 0.5), (cx - s, cy - s * 0.3), (cx - s * 0.5, cy + s * 0.1), (cx, cy - s * 0.6),
                            (cx + s * 0.5, cy + s * 0.1), (cx + s, cy - s * 0.3), (cx + s, cy + s * 0.5)], fill=GOLD + (120,))
                layer.alpha_composite(g)
            if "letters" in shot["v"]["flags"]:
                for j in range(4):
                    x, y = W * (0.55 + j * 0.07), H * (0.62 + (j % 2) * 0.05)
                    d.rectangle([x, y, x + 150, y + 100], fill=(230, 220, 200, 255), outline=INK, width=3)
                    d.ellipse([x + 55, y + 30, x + 95, y + 70], fill=(120, 120, 130, 255), outline=INK, width=2)
            if "mirror" in shot["v"].get("bg_name", "") or "mirror" in fl:
                cx_, cy_ = W * (0.62 if not self.portrait else 0.5), H * 0.45
                d.ellipse([cx_ - W * 0.17, cy_ - H * 0.42, cx_ + W * 0.17, cy_ + H * 0.42], fill=(30, 40, 70, 255),
                          outline=GOLD + (255,), width=18)
            if "secret_door" in fl or "door_text" in fl:
                x0, y0 = W * 0.56, H * 0.14
                d.rounded_rectangle([x0, y0, x0 + W * 0.22, H * 0.92], 30, fill=(50, 34, 28, 255), outline=INK, width=8)
                if "door_text" in fl:
                    l1, l2 = (("SPEAK TRUE", "OR STAY OUTSIDE") if shot["v"]["bg"] == ("library", "restricted")
                              else ("ONLY A READER", "MAY ENTER"))
                    k = min(40, int(age * 14))
                    d.text((x0 + W * 0.11, H * 0.45), l1[:k], font=font("anton", int(H * 0.04)),
                           fill=CYAN + (255,), anchor="mm")
                    if k > len(l1):
                        d.text((x0 + W * 0.11, H * 0.51), l2[:k - len(l1)], font=font("anton", int(H * 0.035)),
                               fill=CYAN + (255,), anchor="mm")
            if "raven" in fl:
                k = ease_out(min(1, age / 1.2))
                x, y = W * (1.1 - 0.5 * k), H * (0.2 + 0.25 * k)
                d.polygon([(x - 60, y), (x, y - 20), (x + 70, y - 60), (x + 30, y + 5), (x + 60, y + 30), (x, y + 20)],
                          fill=(8, 8, 14, 255))
            if "gold_light" in fl:
                BGS.glow(layer, GOLD, (W * 0.3, H * 0.1, W * 0.9, H * 0.8), 90, int(140 + 60 * math.sin(t * 3)))
            if "cup" in fl:
                a_ = 1 - ease(age / 1.5)
                x, y = W * 0.68, H * 0.62
                d.rounded_rectangle([x, y, x + 110, y + 120], 20, fill=(230, 230, 240, int(255 * a_)), outline=INK + (int(255 * a_),), width=5)
            if "slime" in fl:
                bx = W * 0.62 + 40 * math.sin(age * 2)
                by = H * 0.78 - abs(math.sin(age * 4)) * 60
                sq = 1 + 0.15 * math.sin(age * 8)
                d.ellipse([bx - 120 / sq, by - 110 * sq, bx + 120 / sq, by + 60], fill=(80, 170, 255, 235), outline=INK, width=6)
                d.ellipse([bx - 50, by - 50, bx - 20, by - 10], fill=INK)
                d.ellipse([bx + 20, by - 50, bx + 50, by - 10], fill=INK)
            if "crystal" in fl:
                cx_, cy_ = W * (0.5 if self.portrait else 0.62), H * 0.55
                d.rectangle([cx_ - 70, cy_ + 120, cx_ + 70, H], fill=(70, 60, 80, 255), outline=INK, width=6)
                if "explode" in fl:
                    k_ = ease_out(min(1, age / 0.5))
                    rng = np.random.default_rng(3)
                    for _ in range(26):
                        a_ = rng.uniform(0, 2 * math.pi)
                        rr = k_ * rng.uniform(150, 600)
                        px, py = cx_ + math.cos(a_) * rr, cy_ + math.sin(a_) * rr
                        d.polygon([(px, py - 20), (px + 14, py), (px, py + 26), (px - 12, py)], fill=CYAN + (230,))
                    BGS.glow(layer, CYAN, (cx_ - 400, cy_ - 400, cx_ + 400, cy_ + 400), 80, int(220 * (1 - k_ * 0.6)))
                else:
                    BGS.glow(layer, CYAN, (cx_ - 140, cy_ - 160, cx_ + 140, cy_ + 140), 40, 80)
                    d.polygon([(cx_, cy_ - 140), (cx_ + 80, cy_), (cx_, cy_ + 120), (cx_ - 80, cy_)], fill=(150, 220, 255, 220),
                              outline=INK)
            if "railing" in fl:
                y_ = H * 0.72
                if "break" in fl:
                    k_ = ease_out(min(1, age / 0.4))
                    d.line([(0, y_), (W * 0.45, y_ + 40 * k_)], fill=(110, 90, 70, 255), width=22)
                    d.line([(W * 0.55, y_ + 90 * k_), (W, y_)], fill=(110, 90, 70, 255), width=22)
                else:
                    d.line([(0, y_), (W, y_)], fill=(110, 90, 70, 255), width=22)
            if "silver_tray" in fl:
                x, y = W * 0.75, H * 0.45
                d.ellipse([x - 150, y - 150, x + 150, y + 150], fill=(200, 205, 215, 255), outline=INK, width=6)
                d.ellipse([x - 110, y - 110, x + 110, y + 110], outline=(240, 244, 255, 255), width=4)
                s = 60 + 20 * math.sin(t * 9)
                d.polygon([(x + 60, y - 60 - s), (x + 70, y - 70), (x + 60 + s, y - 60), (x + 70, y - 50),
                           (x + 60, y - 60 + s), (x + 50, y - 50), (x + 60 - s, y - 60), (x + 50, y - 70)], fill=(255, 255, 255, 255))
            return
        # front extras
        if "blue_flame" in fl or "flame_burst" in fl or "flame_wall" in fl:
            big = 2.2 if "flame_wall" in fl else (1.5 if "flame_burst" in fl else (0.6 if "weak" in fl else 1.0))
            cx = W * (0.5 if self.portrait else 0.5)
            cy = H * 0.78
            r = 110 * big * (1 + 0.08 * math.sin(t * 13))
            BGS.glow(layer, CYAN, (cx - r * 1.8, cy - r * 2.2, cx + r * 1.8, cy + r * 1.2), 50, 170)
            d = ImageDraw.Draw(layer)
            for j, c in enumerate(((61, 232, 255), (150, 245, 255), (240, 255, 255))):
                s = 1 - j * 0.3
                d.polygon([(cx - r * s, cy), (cx - r * 0.4 * s, cy - r * 1.2 * s + 10 * math.sin(t * 17 + j)),
                           (cx, cy - r * 2 * s), (cx + r * 0.5 * s, cy - r * 1.1 * s), (cx + r * s, cy)],
                          fill=c + (230,))
        if "fire_wall" in fl:           # Varn's fire: a row of real flames along the wall
            d = ImageDraw.Draw(layer)
            BGS.glow(layer, (255, 120, 40), (0, H * 0.45, W, H * 1.05), 60, 190)
            d = ImageDraw.Draw(layer)
            n_ = 9
            for k in range(n_):
                cx = W * (k + 0.5) / n_
                cy = H * 0.86
                r = W / n_ * 0.62 * (1 + 0.12 * math.sin(t * 11 + k * 1.7))
                for j, c in enumerate(((200, 40, 20), (255, 120, 30), (255, 210, 90))):
                    s_ = 1 - j * 0.3
                    d.polygon([(cx - r * s_, cy), (cx - r * 0.4 * s_, cy - r * 1.3 * s_ + 12 * math.sin(t * 17 + j + k)),
                               (cx + 8 * math.sin(t * 9 + k), cy - r * 2.3 * s_), (cx + r * 0.5 * s_, cy - r * 1.2 * s_),
                               (cx + r * s_, cy)], fill=c + (235,))
        if "red_rain" in fl or shot["v"]["bg"] == ("library", "archive_red"):
            rng = np.random.default_rng(7)
            for k in range(70):
                x0_ = rng.uniform(0, W)
                sp = rng.uniform(0.6, 1.4)
                y_ = ((rng.uniform(0, 1) + t * 0.45 * sp) % 1.1) * H
                d.line([(x0_, y_), (x0_ - 4, y_ + 40 * sp)], fill=(220, 20, 40, 200), width=4)
        if "pages" in fl or shot["v"]["bg"] == ("library", "archive"):
            rng = np.random.default_rng(9)
            for k in range(26):
                x0_ = (rng.uniform(0, 1) * W + math.sin(t * 0.7 + k) * 60) % W
                y_ = ((rng.uniform(0, 1) + t * 0.05 * rng.uniform(0.5, 1.5)) % 1.0) * H
                ang = t * rng.uniform(0.5, 2) + k
                sz = rng.uniform(26, 60) * (H / 1080)
                pts = [(x0_ + math.cos(ang + q * math.pi / 2) * sz * (0.6 if q % 2 else 0.8),
                        y_ + math.sin(ang + q * math.pi / 2) * sz * (0.6 if q % 2 else 0.8)) for q in range(4)]
                d.polygon(pts, fill=(236, 230, 210, 210), outline=(80, 70, 60, 220))
        if "levelup" in shot["v"]["flags"] and 0 <= age < 1.6:
            k_ = ease_out(min(1, age / 0.25))
            a_ = 1.0 if age < 1.2 else max(0, 1 - (age - 1.2) / 0.4)
            BGS.glow(layer, GOLD, (W * 0.2, H * 0.08, W * 0.8, H * 0.38), 60, int(170 * a_))
            d = ImageDraw.Draw(layer)
            fz = int(H * 0.11 * (1.4 - 0.4 * k_))
            d.text((W / 2, H * 0.22), "LEVEL UP!", font=font("bangers", fz), fill=GOLD + (int(255 * a_),), anchor="mm",
                   stroke_width=10, stroke_fill=INK + (int(255 * a_),))
        if "cracks" in fl:
            rng = np.random.default_rng(shot["i"] + 11)
            for _ in range(5):
                x_, y_ = rng.uniform(0, W), rng.uniform(0, H * 0.5)
                pts = [(x_, y_)]
                for _k in range(8):
                    x_ += rng.uniform(-90, 90)
                    y_ += rng.uniform(30, 110)
                    pts.append((x_, y_))
                d.line(pts, fill=(4, 4, 8, 255), width=6)
                d.line([(p_[0] + 3, p_[1]) for p_ in pts], fill=(255, 220, 120, 120), width=2)
        if "red_letters" in fl:
            rng = np.random.default_rng(4)
            f_ = font("anton", int(H * 0.04))
            for k_ in range(60):
                x_ = rng.uniform(0, W)
                y_ = ((rng.uniform(0, 1) + age * 0.25 * rng.uniform(0.6, 1.4)) % 1.1) * H - H * 0.05
                d.text((x_, y_), "ABCDEFGHIJKLMNOPRSTUVWY"[k_ % 23], font=f_, fill=(220, 30, 40, 220))
        if "light_beam" in fl:
            g = Image.new("RGBA", layer.size, (0, 0, 0, 0))
            k = ease_out(min(1, age / 0.4))
            ImageDraw.Draw(g).polygon([(W * 0.75, H * 0.45), (W * 0.75 - W * 0.9 * k, H * 0.1), (W * 0.75 - W * 0.9 * k, H * 0.35)],
                                      fill=(255, 255, 240, 170))
            layer.alpha_composite(g)
        if "blade" in fl or "sword_down" in fl:
            down = "sword_down" in fl
            x0, y0 = (W * 0.62, H * 0.55) if not down else (W * 0.6, H * 0.6)
            x1, y1 = (W * 0.95, H * 0.15) if not down else (W * 0.75, H * 1.05)
            d.polygon([(x0 - 10, y0), (x1, y1 - 8), (x1 + 6, y1 + 6), (x0 + 10, y0 + 12)], fill=(225, 230, 240, 255), outline=INK)
        if "smoke" in fl:
            g = Image.new("RGBA", layer.size, (130, 130, 140, int(60 + 30 * math.sin(t))))
            layer.alpha_composite(g)

    # ------------------------------------------------------------------ main frame
    def base_frame(self, t, shot=None):
        shot = shot or self.shot_at(t)
        v = shot["v"]
        line = shot["line"]
        age = t - shot["start"]
        sx, sy = FX.shake_offset(t, self.shake_events(shot))
        z, cx, cy = self.camera(shot, t)
        if v["insert"] == "title":
            return INS.title_card(self.W, self.H, age, v.get("title") or "THREE DAYS EARLIER")
        if v["insert"] in ("montage_triptych", "split_panel"):
            return self.panel_frame(shot, t)
        if v["insert"]:
            txt_ = v["text"]
            if v["insert"] == "phone_comment" and txt_ is None:
                txt_ = line["text"]
            fr = INS.render(v["insert"], self.W, self.H, age, tuple(v["flags"]), txt_)
            # gentle push-in on inserts too
            zz = 1 + 0.06 * ease((t - shot["start"]) / max(0.5, shot["end"] - shot["start"]))
            if zz > 1.001 or sx or sy:
                w, h = self.W / zz, self.H / zz
                x = (self.W - w) / 2 + cx * 0.3 - sx
                y = (self.H - h) / 2 - sy
                fr = fr.transform((self.W, self.H), Image.EXTENT, (x, y, x + w, y + h), Image.BILINEAR)
            # full-frame inserts carry their own art: no busts layered on top
            return fr
        kind, variant = v["bg"]
        far, mid, fg = BGS.layers(kind, variant)
        fr = self._layer(far, z, -cx + sx * 0.3, -cy + sy * 0.3, 0.35).convert("RGBA")
        fr.alpha_composite(self._layer(mid, z, -cx + sx * 0.7, -cy + sy * 0.7, 0.75))
        self.draw_extras(fr, shot, t, front=False)
        self.draw_chars(fr, shot, t, z, cx, cy, sx, sy)
        self.draw_extras(fr, shot, t, front=True)
        fr.alpha_composite(self._layer(fg, z, -cx + sx * 1.3, -cy + sy * 1.3, 1.35))
        pk = "embers" if variant == "fire" else PARTICLES.get(kind)
        if v["bg"] == ("garden", "night"):
            pk = "fireflies"
        if variant in ("snow", "town_snow"):
            pk = "snow"
        FX.particles(fr, pk, t)
        if variant == "fire":
            FX.particles(fr, "ash", t * 0.8, 1.3)
        return fr

    def panel_frame(self, shot, t):
        v = shot["v"]
        W, H = self.W, self.H
        age = t - shot["start"]
        if v["insert"] == "montage_triptych":
            specs = [(("manor_ext", "gate_night"), "shock"), (("garden", "night"), "shock"), (("room", "laundry"), "shock")]
        else:
            chs = [(n, EXPR.get(next((w_ for w_ in ws if w_ in EXPR), "calm"), "calm")) for n, ws in v["chars"]][:2]
            if len(chs) < 2:
                chs = [("Kai", "shock"), ("Elsa", "angry")]
            pbg = ("garden", "night") if shot["scene"] in ("s04_seren",) else ("garden", "day")
            specs = [(pbg, chs[0]), (pbg, chs[1])]
        n = len(specs)
        out = Image.new("RGBA", (W, H), (4, 5, 12, 255))
        for j, (bg, ch) in enumerate(specs):
            far, mid, fg = BGS.layers(*bg)
            sub = self._layer(far, 1.03, 0, 0, 0.35).convert("RGBA")
            sub.alpha_composite(self._layer(mid, 1.03, 0, 0, 0.75))
            name, ex = (ch if isinstance(ch, tuple) else ("Kai", ch))
            size = int(H * 0.85 * 900 / 1100) if not self.portrait else int(W * 0.9)
            im = CH.get(name, ex, 0, ((t + j) % 3.7) < 0.12).resize((size, int(size * 1100 / 900)))
            px = W * (j + 0.5) / n
            sub.alpha_composite(im, (int(px - size / 2), int(H * (0.12 if not self.portrait else 0.2))))
            mask = Image.new("L", (W, H), 0)
            md = ImageDraw.Draw(mask)
            sk = (W if not self.portrait else H) * 0.035
            slide = (1 - ease_out((age - j * 0.18) / 0.35)) * (W if j % 2 == 0 else -W)
            if not self.portrait:
                x0, x1 = W * j / n, W * (j + 1) / n
                md.polygon([(x0 + sk + slide, 0), (x1 + sk + slide, 0), (x1 - sk + slide, H), (x0 - sk + slide, H)], fill=255)
            else:
                y0, y1 = H * j / n, H * (j + 1) / n
                md.polygon([(slide, y0 + sk), (W + slide, y0 - sk), (W + slide, y1 - sk), (slide, y1 + sk)], fill=255)
            out.paste(sub, (0, 0), mask)
            ImageDraw.Draw(out).line([(x * 0, 0) for x in range(0)] or [(0, 0), (0, 0)], fill=INK)
        # ink gutters
        d = ImageDraw.Draw(out)
        for j in range(1, n):
            if not self.portrait:
                x = W * j / n
                sk = W * 0.035
                d.line([(x + sk, 0), (x - sk, H)], fill=INK + (255,), width=14)
            else:
                y = H * j / n
                sk = H * 0.035
                d.line([(0, y + sk), (W, y - sk)], fill=INK + (255,), width=14)
        return out

    @lru_cache(maxsize=512)
    def _shake_cache(self, i):
        sh = self.shots[i]
        ev = []
        for s in (sh["line"]["sfx"] + (["impact_big"] if "impact_frame" in sh["v"]["flags"] else [])):
            if s in SHAKE:
                a, dcy = SHAKE[s]
                ev.append((sh["line"]["start"] - 0.03, a * (max(self.W, self.H) / 1920) * self.shake_mult, dcy))
        return tuple(ev)

    def shake_events(self, shot):
        ev = list(self._shake_cache(shot["i"]))
        if shot["i"] > 0:
            ev += list(self._shake_cache(shot["i"] - 1))
        return ev

    # ------------------------------------------------------------------ overlays
    def draw_ui(self, fr, shot, t):
        line = shot["line"]
        v = shot["v"]
        if not self.has_ui(shot):
            return
        W, H = self.W, self.H
        t0 = line["chime_at"] if line["chime_at"] is not None else shot["start"] + 0.1
        if shot["i"] == 0:
            t0 = min(t0, 0.03)          # hook: the window is on screen from the very first frame
        age = t - t0
        if age < 0:
            return
        tag = v["ui"] or ""
        gold = "gold" in tag
        red = ("red" in tag or line["emotion"] == "glitch" or "glitch" in tag) and not gold
        if line["speaker"] == "System":
            lines = UI.ui_text(line["text"])
        elif "integrity" in tag:
            lines = ["PLOT INTEGRITY:"]
        elif tag.startswith("flags"):
            lines = ["DEATH FLAGS:"]
        elif tag.startswith("level"):
            lines = ["LEVEL:"]
        elif tag.startswith("stats"):
            lines = ["STATUS — KAI", "STRENGTH:    3", "MAGIC:       0", "LUCK:        99", "PLOT ARMOR:  1"]
        elif tag.startswith("skills"):
            lines = ["SKILLS", "POLISHING SILVERWARE  LV.3", "READER'S INSIGHT  (PASSIVE)", "CO-AUTHOR'S PEN  5%"]
        elif tag.startswith("inventory"):
            lines = ["INVENTORY", "1 x QUILL", "1 x PHONE  (2% BATTERY)", "1 x VERY TIRED BUTLER"]
        elif tag.startswith("flag icon"):
            lines = ["STATUS: KAI", "[!] DEATH FLAG"]
        elif tag.startswith("exp"):
            lines = ["EXPERIENCE GAINED:", "  ZERO"]
        elif tag.startswith("collapse"):
            lines = ["WORLD COLLAPSE IN:"]
        elif tag.startswith("search"):
            lines = ["SEARCH: INFINITE CLASSES", "SORT BY: NOT POWER", "FILTER: WHO I AM_"]
        else:
            lines = ["SURVIVAL CHANCE:"]
        counter = None
        if ("survival" in line["text"].lower() or "survival" in tag or tag.strip().endswith("%")
                or "integrity" in tag):
            counter = UI.parse_counter(tag) or UI.parse_counter(" ".join(lines).lower())
            fixed = []
            for l in lines:
                if "%" in l:
                    head = l.split(":")[0].strip()
                    if head and not head.endswith("%"):
                        fixed.append(head + ":")
                else:
                    fixed.append(l)
            lines = [l for l in fixed if l.strip()]
            if counter and not any(("SURVIVAL" in l) or ("INTEGRITY" in l) for l in lines):
                lines.append("SURVIVAL CHANCE:")
        timer = None
        if tag.startswith("timer"):
            m_ = re.search(r"timer\s+([\d.]+)", tag)
            hrs = float(m_.group(1)) if m_ else 72
            timer = hrs * 3600 - age
            counter = None
            lines = [l for l in lines if "DELETION" not in l or "IN" not in l] if line["speaker"] == "System" else []
            lines = (lines or []) + ["MIDNIGHT IN:" if "midnight" in tag else "SUNSET IN:"]
            if not ("red" in tag) and "cyan" in tag:
                red = False
        if tag.split(" ")[0] in ("stats", "skills", "inventory") or tag.startswith("flag icon"):
            counter = None
        if tag.startswith("collapse"):
            m_ = re.search(r"collapse\s+(\d+)", tag)
            n_ = float(m_.group(1)) if m_ else 30
            counter = (n_, n_, "DAYS" if n_ != 1 else "DAY")
            red = True
        if tag.startswith("level"):
            m_ = re.search(r"level\s+(\d+)(?:\s+to\s+(\d+))?", tag)
            n_ = float(m_.group(1)) if m_ else 1
            counter = (n_ - 1, n_, "")
            if m_ and m_.group(2):
                counter = (n_, float(m_.group(2)), "")
            lines = [l for l in lines if "%" not in l] or ["LEVEL UP"]
        if tag.startswith("flags"):
            m_ = re.search(r"flags\s+(\d+)", tag)
            n_ = float(m_.group(1)) if m_ else 0
            counter = (n_, n_, "")
            lines = [l for l in lines if "%" not in l and "DEATH FLAGS" not in l] + ["DEATH FLAGS:"]
        if lines == ["SURVIVAL CHANCE:"] and counter is None and not tag.startswith(("stats", "skills", "inventory")):
            v_ = self.survival_at(shot["i"])
            counter = (v_, v_)
        glitch = 0.0
        big = False
        if red and line["emotion"] == "glitch":
            glitch = 0.15 + 0.35 * abs(math.sin(t * 23)) ** 4
            big = line["scene"] == self.scenes[-1]["scene"]
        if "quest" in tag or tag.startswith("role"):
            big = True
        chars = v["chars"]
        if self.portrait:
            center, width, ts = (W * 0.47, H * 0.5), W * 0.78, 0.92
        elif chars or v["insert"]:
            center, width, ts = (W * 0.7, H * 0.42), 820, 0.95
        else:
            center, width, ts = (W / 2, H * 0.42), 1000, 1.0
        if big and not self.portrait:
            center, width, ts = (W / 2, H * 0.42), 1350, 1.45
        author_hdr = any(k_ in tag for k_ in ("author", "prove", "privileges")) or bool(re.search(r"(?<!Co-)\bAuthor\b", line["text"]))
        UI.draw_window(fr, lines, age, center, width, red, counter, glitch, ts, gold=gold, timer=timer,
                       author=author_hdr)

    def draw_ono(self, fr, shot, t):
        for k in (shot["i"], shot["i"] - 1):
            if k < 0:
                continue
            sh = self.shots[k]
            for s in sh["line"]["sfx"]:
                if s in FX.ONO:
                    age = t - sh["line"]["start"]
                    pos = (self.W * 0.72, self.H * 0.26) if not self.portrait else (self.W * 0.5, self.H * 0.2)
                    FX.onomatopoeia(fr, FX.ONO[s], age, pos, 1.0 if not self.portrait else 0.85)

    def draw_speed(self, fr, shot, t):
        fl = shot["v"]["flags"]
        line = shot["line"]
        age = t - line["start"]
        if ("speed_lines" in fl or line["emotion"] == "shout") and -0.1 < age < 1.2:
            sl = FX.speed_lines(self.W, self.H, int(t * 12) % 3)
            a = 1.0 if age < 0.6 else max(0, 1 - (age - 0.6) / 0.6)
            if a < 1:
                sl = sl.copy()
                sl.putalpha(sl.getchannel("A").point(lambda v: int(v * a)))
            fr.alpha_composite(sl)

    def draw_subs(self, fr, t):
        if not self.subs:
            return
        line = None
        for ln in self.lines:
            if ln["speaker"] == "none":
                continue
            if ln["start"] - 0.05 <= t <= ln["end"] + 0.25:
                line = ln
                break
        if line is None:
            return
        W, H = self.W, self.H
        f = font("sans", 46, "ExtraBold")
        d = ImageDraw.Draw(fr)
        words = line["text"].split()
        lines, cur = [], ""
        for w_ in words:
            test = (cur + " " + w_).strip()
            if d.textlength(test, font=f) > W * 0.72:
                lines.append(cur)
                cur = w_
            else:
                cur = test
        lines.append(cur)
        lines = lines[:2]
        y = H - 70 - 58 * len(lines)
        name = SPEAKER_NAME.get(line["speaker"], line["speaker"].upper())
        col = SPEAKER_COLOR.get(line["speaker"], WHITE)
        d.text((W / 2, y - 34), name, font=font("sans", 30, "ExtraBold"), fill=col + (255,), anchor="mm",
               stroke_width=4, stroke_fill=INK + (255,))
        for j, ln in enumerate(lines):
            fill = (255, 255, 255, 255) if line["speaker"] != "Kai_inner" else (215, 235, 255, 255)
            d.text((W / 2, y + 10 + j * 58), ln, font=f, fill=fill, anchor="mt", stroke_width=5,
                   stroke_fill=INK + (255,))

    def frame(self, t, n):
        shot = self.shot_at(t)
        fr = self.base_frame(t, shot)
        if shot.get("whip") and t - shot["start"] < 0.2:
            fr = FX.whip_blur(fr.convert("RGB"), 1 - (t - shot["start"]) / 0.2).convert("RGBA")
        self.draw_speed(fr, shot, t)
        self.draw_ui(fr, shot, t)
        self.draw_ono(fr, shot, t)
        # transitions between scenes
        sc = self.scene_at(t)
        idx = self.scenes.index(sc)
        trans = {1: "fade", 2: "page", 3: "fade", 4: "page", 5: "fade", 6: "page"}.get(idx)
        age_sc = t - sc["start"]
        line = shot["line"]
        fl = shot["v"]["flags"]
        invert = ("impact_frame" in fl or "impact_frame" in " ".join(fl)) and 0 <= t - line["start"] < 2 / self.fps
        flash = 0.0
        if "impact_big" in line["sfx"]:
            k = t - line["start"]
            flash = max(0.0, 0.7 * (1 - k / 0.18)) if 0 <= k < 0.18 else 0.0
        chroma = 0
        if line["emotion"] == "glitch" and line["start"] - 0.3 <= t <= line["end"] + 0.2:
            chroma = int(4 + 6 * abs(math.sin(t * 31)))
        elif any(s in line["sfx"] for s in ("impact", "impact_big")) and 0 <= t - line["start"] < 0.15:
            chroma = 6
        tint = None
        if "memory" in " ".join(fl):
            tint = ((120, 140, 200), 0.45)
        if "red_light" in fl:
            tint = ((255, 60, 50), 0.35)
        if line["emotion"] == "glitch" and line["scene"] == self.scenes[-1]["scene"] and "gold" not in (shot["v"]["ui"] or ""):
            tint = ((255, 50, 50), 0.4)
        if "flash_fire_memory" in line["visual"]:
            tint = ((255, 70, 40), 0.3)
        self.draw_subs(fr, t)
        out = FX.post(fr, n, chroma=chroma, invert=invert, flash=flash, tint=tint)
        if not self.scene_fades:
            return out
        # scene transitions
        nxt = self.scenes[idx + 1]["start"] if idx + 1 < len(self.scenes) else self.tl["story_end"]
        out_trans = {0: "fade", 2: "fade", 4: "fade"}.get(idx)
        if trans == "fade" and age_sc < 0.45:
            out = FX.fade(out, age_sc / 0.45)
        if out_trans == "fade" and t > nxt - 0.45:
            out = FX.fade(out, (nxt - t) / 0.45)
        if idx == len(self.scenes) - 1 and t > nxt - 0.6:
            out = FX.fade(out, (nxt - t) / 0.6)
        if trans == "page" and age_sc < 0.7:
            prev = self.prev_scene_frame(idx)
            out = FX.page_turn(prev, out, age_sc / 0.7)
        return out

    @lru_cache(maxsize=16)
    def prev_scene_frame(self, idx):
        t = self.scenes[idx]["start"] - 0.05
        return self.frame(t, 0)

    # ------------------------------------------------------------------ endscreen
    def endscreen(self, t, n):
        W, H = self.W, self.H
        far, mid, fg = BGS.layers("manor_ext", "night")
        fr = self._layer(far, 1.0 + 0.02 * t / 20, 0, 0, 0.35).convert("RGBA")
        fr.alpha_composite(self._layer(mid, 1.0 + 0.02 * t / 20, 0, 0, 0.75))
        fr = Image.fromarray((np.asarray(fr, np.float32) * 0.45).astype(np.uint8), "RGBA")
        d = ImageDraw.Draw(fr)
        a = min(1, t / 0.8)
        f_logo = font("anton", 96)
        un = d.textlength("UN", font=f_logo)
        full = d.textlength("UNWRITTEN", font=f_logo)
        x0 = W / 2 - full / 2
        d.text((x0, H * 0.13), "UN", font=f_logo, fill=FIRE + (int(255 * a),), anchor="lm", stroke_width=4, stroke_fill=INK)
        d.text((x0 + un, H * 0.13), "WRITTEN", font=f_logo, fill=WHITE + (int(255 * a),), anchor="lm",
               stroke_width=4, stroke_fill=INK)
        d.text((W / 2, H * 0.22), "THE END  ·  THANK YOU FOR READING", font=font("mono", 30), fill=GOLD + (int(230 * a),),
               anchor="mm")
        # YouTube end-screen slots: two videos + subscribe
        for j, x in enumerate((W * 0.27, W * 0.73)):
            bw, bh = 640, 360
            d.rounded_rectangle([x - bw / 2, H * 0.47 - bh / 2, x + bw / 2, H * 0.47 + bh / 2], 18,
                                outline=CYAN + (int(200 * a),), width=5, fill=(10, 20, 40, 120))
            d.text((x, H * 0.47), ["EPISODE 1", "FULL SERIES"][j], font=font("anton", 46),
                   fill=CYAN + (int(220 * a),), anchor="mm")
        r = 110
        d.ellipse([W / 2 - r, H * 0.8 - r, W / 2 + r, H * 0.8 + r], outline=FIRE + (255,), width=8, fill=(30, 10, 14, 200))
        d.text((W / 2, H * 0.8), "SUB", font=font("anton", 54), fill=WHITE + (255,), anchor="mm")
        FX.particles(fr, "dust", t)
        out = FX.post(fr, n)
        if t < 0.5:
            out = FX.fade(out, t / 0.5)
        if t > 19.0:
            out = FX.fade(out, (20 - t) / 1.0)
        return out
