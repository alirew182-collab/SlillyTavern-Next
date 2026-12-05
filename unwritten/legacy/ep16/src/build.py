#!/usr/bin/env python3
"""Long-video build orchestrator.

    python src/build.py audio      # voices + timeline + mix (src/audio_mix.py)
    python src/build.py style      # 4 style frames -> output/style_frames/
    python src/build.py preview    # first 60 s with sound -> output/preview_60s.mp4
    python src/build.py render     # all scenes -> build/scenes/scene_XX.mp4 (skips finished)
    python src/build.py finish     # concat + mux + srt + contact sheet + QA
    python src/build.py all
"""
import json
import math
import os
import re
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import AUDIO, OUT, SCENES_DIR, SPEAKER_NAME  # noqa: E402

FPS = 24
W, H = 1920, 1080
CHUNK = 720            # frames per render job (30 s) for load balancing
# ep16 is an hour long: cap the intermediate scenes at 6 Mbit/s so they fit on the disk
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "6M", "-bufsize", "12M",
       "-pix_fmt", "yuv420p"]


def timeline():
    return json.loads((AUDIO / "timeline.json").read_text())


_R = {}


def _renderer():
    if "r" not in _R:
        from renderer import Renderer
        _R["r"] = Renderer(timeline(), W, H, FPS, subs=True)
    return _R["r"]


def segments(tl):
    """Scene segments [(name, t0, t1)] covering 0..total, endscreen last."""
    segs = []
    sc = tl["scenes"]
    for i, s in enumerate(sc):
        t0 = 0.0 if i == 0 else s["start"]
        t1 = sc[i + 1]["start"] if i + 1 < len(sc) else tl["story_end"]
        segs.append((f"scene_{i + 1:02d}", t0, t1))
    segs.append(("scene_99_endscreen", tl["story_end"], tl["total"]))
    return segs


def render_range(args):
    path, n0, n1, end_t0 = args
    if Path(path).exists() and Path(path).stat().st_size > 1000:
        return path, 0.0
    R = _renderer()
    tmp = str(path) + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, tmp],
                         stdin=subprocess.PIPE)
    t_start = time.time()
    for n in range(n0, n1):
        t = n / FPS
        im = R.endscreen(t - end_t0, n) if end_t0 is not None else R.frame(t, n)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.replace(tmp, path)
    return path, time.time() - t_start


def cmd_render(only_until=None):
    tl = timeline()
    jobs, per_scene = [], {}
    for name, t0, t1 in segments(tl):
        if only_until is not None and t0 >= only_until:
            break
        t1c = min(t1, only_until) if only_until else t1
        n0, n1 = round(t0 * FPS), round(t1c * FPS)
        final = SCENES_DIR / f"{name}.mp4"
        if final.exists() and only_until is None:
            print(f"  skip {name} (done)")
            continue
        parts = []
        for k, a in enumerate(range(n0, n1, CHUNK)):
            b = min(n1, a + CHUNK)
            part = SCENES_DIR / f"{name}_p{k:02d}{'_prev' if only_until else ''}.mp4"
            parts.append(part)
            jobs.append((part, a, b, tl["story_end"] if "endscreen" in name else None))
        per_scene[name] = (final, parts)
    total = sum(j[2] - j[1] for j in jobs)
    print(f"render: {len(jobs)} jobs, {total} frames")
    done = 0
    t0 = time.time()
    with Pool(int(os.environ.get("RENDER_WORKERS", "2")), maxtasksperchild=2) as pool:
        for path, dt in pool.imap_unordered(render_range, jobs):
            done += 1
            print(f"  [{done}/{len(jobs)}] {Path(path).name}  {dt:.0f}s  elapsed {time.time() - t0:.0f}s",
                  flush=True)
    outs = []
    for name, (final, parts) in per_scene.items():
        target = final if only_until is None else SCENES_DIR / f"{name}_prev.mp4"
        lst = SCENES_DIR / f"{name}_list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-c", "copy", str(target)], check=True)
        for p in parts:
            p.unlink()
        outs.append(target)
    return outs


def mux(video_list, audio, out, t_limit=None):
    lst = SCENES_DIR / "all_list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in video_list))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(audio)]
    if t_limit:
        cmd += ["-t", str(t_limit)]
    # final encode: H.264 veryfast CRF 18 with an 8 Mbit/s cap (grain otherwise bloats the file to ~5 GB)
    cmd += ["-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-maxrate", "2500k", "-bufsize", "5M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-ac", "2", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)


def cmd_preview():
    outs = cmd_render(only_until=60.0)
    mux(outs, AUDIO / "mix_master.wav", OUT / "preview_60s.mp4", 60.0)
    for p in outs:
        p.unlink()
    print("->", OUT / "preview_60s.mp4")


def cmd_style():
    from PIL import Image
    tl = timeline()
    R = _renderer()
    d = OUT / "style_frames"
    d.mkdir(exist_ok=True)
    picks = [("01_bus", "night_bus | cassius:smirk closeup"), ("02_ink", "ink_storm | lucien:calm closeup flags3 | red_light"),
             ("03_blank", "archive_blank | king:smirk closeup | gold_light"), ("04_soup", "soup_shop | kai:warm closeup flags0 | gold_light"),
             ("05_page", "book_page | head:CHAPTER_410 | text:Lucien does not go alone."),
             ("06_lake", "lake | finn:smile closeup | gold_light"), ("07_coronation", "coronation | lucien:smile closeup | gold_light"),
             ("08_note", "letter | text:BUTLER #2 / dies ch. 3. nobody notices."), ("09_flat", "kai_flat | kai:shock closeup flags0 | gold_light"),
             ("10_spring", "manor_spring | seren:smile closeup | gold_light"), ("11_dawn", "author_dawn | cassius:calm closeup"),
             ("12_end", "page_turn | title:THE END")]
    for name, vis in picks:
        ln = next(l for l in tl["lines"] if l["visual"].startswith(vis))
        t = ln["start"] + min(1.5, ln["dur"] * 0.7)
        R.frame(t, 0).convert("RGB").save(d / f"{name}.png")
    print("style frames ->", d)


def srt_time(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def cmd_srt():
    tl = timeline()
    out = []
    for i, ln in enumerate([l for l in tl["lines"] if l["speaker"] != "none"], 1):
        who = SPEAKER_NAME.get(ln["speaker"], ln["speaker"]).replace(" (thinking)", "")
        txt = ln["text"] if ln["speaker"] in ("Kai_inner",) else f"{who}: {ln['text']}"
        if ln["speaker"] == "Kai_inner":
            txt = ln["text"]
        # max 2 lines of ~42 chars
        words, lines, cur = txt.split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 42 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        out.append(f"{i}\n{srt_time(ln['start'])} --> {srt_time(ln['end'] + 0.2)}\n" + "\n".join(lines[:2]) + "\n")
    (OUT / "subtitles.srt").write_text("\n".join(out))
    print("->", OUT / "subtitles.srt")


def contact_sheet(video, out, every, cols=5, tw=384):
    from PIL import Image, ImageDraw
    from io import BytesIO
    from common import font
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(video)], capture_output=True, text=True).stdout)
    times = [k * every for k in range(int(dur / every) + 1)]
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip().split(",")
    vw, vh = int(probe[0]), int(probe[1])
    th = int(tw * vh / vw)
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + 28)), (15, 15, 20))
    d = ImageDraw.Draw(sheet)
    for i, t in enumerate(times):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{min(t, dur - 0.1):.2f}", "-i", str(video),
                              "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        im = Image.open(BytesIO(png)).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 28)
        sheet.paste(im, (x, y + 28))
        d.text((x + 6, y + 4), f"{int(t // 60)}:{t % 60:04.1f}", font=font("mono", 18), fill=(255, 220, 90))
    sheet.save(out, quality=85)
    return out


def qa(video, out_txt, min_len=None):
    rep = []
    pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                         "stream=codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate:format=duration",
                         "-of", "compact", str(video)], capture_output=True, text=True).stdout
    rep.append(pr.strip())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    summ = r[r.rfind("Summary:"):]
    rep.append(re.sub(r"\n\s*\n", "\n", summ.strip()))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "blackdetect=d=0.5:pix_th=0.06",
                        "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", r)
    rep.append(f"black segments (>0.5s): {blacks}")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "silencedetect=n=-50dB:d=1.0",
                        "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    sil = re.findall(r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", r)
    rep.append(f"silences (>1s, < -50 dB): {sil}")
    Path(out_txt).write_text("\n\n".join(rep) + "\n")
    print("\n".join(rep))


def cmd_finish():
    tl = timeline()
    vids = [SCENES_DIR / f"{n}.mp4" for n, _, _ in segments(tl)]
    missing = [v for v in vids if not v.exists()]
    if missing:
        sys.exit(f"missing scenes: {missing}")
    out = OUT / "long_video.mp4"
    mux(vids, AUDIO / "mix_master.wav", out)
    cmd_srt()
    contact_sheet(out, OUT / "contact_sheet_long.jpg", 20)
    qa(out, OUT / "qa_long.txt")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("audio", "all"):
        subprocess.run([sys.executable, str(Path(__file__).parent / "audio_mix.py")], check=True)
    if cmd in ("style", "all"):
        cmd_style()
    if cmd in ("preview", "all"):
        cmd_preview()
    if cmd in ("render", "all"):
        cmd_render()
    if cmd in ("finish", "all"):
        cmd_finish()
    if cmd == "srt":
        cmd_srt()
