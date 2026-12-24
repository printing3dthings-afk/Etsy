#!/usr/bin/env python3
"""Builder for 16:9 long videos made from footage, photos and diagrams already on file.

    python3 longform.py first_five_settings        # builds out/<name>/final_silent.mp4 and its files
    python3 longform.py first_five_settings --only 3,4   # rebuild two lines' shots only, then join

Greg, 2026-12-23: "assemble the 6+ min 16:9 package ... built from our QA'd Maker's Blueprint
visuals, no filming needed from Scott." A long video here is a list of narration LINES. Each line
has the words Benson will voice and the SHOTS that play under them. The builder renders every
shot to its own small file, joins them, and writes the timed script, the captions, the chapters
and a checks file from the same list, so the words and the picture cannot drift apart.

Shots (1920 x 1080, 30 frames a second, no sound: Benson adds the voice and the music):
  split     a portrait clip or photo on the left (760 wide), a blueprint panel on the right with a
            kicker, a title and facts that come on one at a time
  full      a 16:9 clip full frame, with an optional lower-third line
  triptych  three portrait clips side by side, with an optional title across the bottom
  bars      a blueprint bar chart whose bars grow one at a time
  tiles     up to six photos in a row with a caption under each (the recap)
Every shot carries a chip: REAL, RENDER or DIAGRAM. Clips play at their own speed and are never
slowed, looped or frozen, so REAL stays true. A photo gets a slow push-in.

The look is the Maker's Blueprint posts' (tip_posts/make_tip_post.py: blueprint blue, white grid,
gold; Bebas Neue, Oswald Bold, Poppins).
"""
import hashlib
import importlib
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FONTS = [ROOT / "assets" / "fonts", ROOT / "fonts"]
W, H, FPS = 1920, 1080, 30
MEDIA_W = 840                                   # the left window of a split shot
BG, PANEL, LINE, GOLD = (26, 74, 140), (34, 86, 154), (96, 136, 192), (255, 205, 92)
INK, WHITE = (27, 27, 31), (255, 255, 255)
CODE = hashlib.md5(Path(__file__).read_bytes()).hexdigest()    # a change to the builder rebuilds every shot
WPS = 2.3                                       # words a second Benson's voice is given, plus PAD
PAD = 1.5


def font(name, size):
    for d in FONTS:
        if (d / name).exists():
            return ImageFont.truetype(str(d / name), size)
    raise SystemExit(f"font {name} not found")


HEAD = lambda s: font("BebasNeue-Regular.ttf", s)      # noqa: E731
LABEL = lambda s: font("Oswald-Bold.ttf", s)           # noqa: E731
BODY = lambda s: font("Poppins-SemiBold.ttf", s)       # noqa: E731


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg failed:\n{' '.join(map(str, cmd))[:600]}\n{r.stderr[-1500:]}")


def wrap(d, text, f, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split():
            trial = (line + " " + word).strip()
            if d.textlength(trial, font=f) <= width or not line:
                line = trial
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def blueprint(size=(W, H), box=None):
    """The blueprint ground: blue, a fine white grid. `box` limits the grid to one area."""
    im = Image.new("RGB", size, BG)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box or (0, 0, size[0], size[1])
    for x in range(x0, x1, 40):
        d.line([(x, y0), (x, y1)], fill=PANEL if (x - x0) % 200 else LINE, width=1)
    for y in range(y0, y1, 40):
        d.line([(x0, y), (x1, y)], fill=PANEL if (y - y0) % 200 else LINE, width=1)
    return im


def chip(d, label, x=36, y=36):
    f = LABEL(40)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle([x, y, x + tw + 44, y + 68], radius=12, fill=INK + (235,))
    d.text((x + 22, y + 34), label, font=f, fill=GOLD, anchor="lm")


def series_tag(d, text="MAKER'S BLUEPRINT"):
    f = LABEL(34)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([W - 36 - tw - 40, 36, W - 36, 36 + 68], radius=12, fill=(16, 52, 104, 235), outline=LINE + (255,))
    d.text((W - 36 - tw - 20, 36 + 34), text, font=f, fill=WHITE, anchor="lm")


def overlay(label):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    chip(d, label)
    series_tag(d)
    return im


def panel(kicker, title, facts, shown):
    """The right-hand panel of a split shot, with the first `shown` facts on it. The block (with
    all its facts) is centered top to bottom, so nothing moves when a fact comes on."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, wdt = MEDIA_W + 80, W - MEDIA_W - 160
    ft = HEAD(190)
    while max(d.textlength(t, font=ft) for t in title.upper().split("\n")) > wdt:
        ft = HEAD(ft.size - 6)
    fb = BODY(54)
    wrapped = [wrap(d, fact, fb, wdt - 54) for fact in facts]
    height = ((70 if kicker else 0) + int(ft.size * 0.95) * len(title.split("\n")) + 30 + 54
              + sum(72 * len(w) + 26 for w in wrapped))
    y = max(150, (H - height) // 2)
    if kicker:
        d.text((x, y), kicker.upper(), font=LABEL(46), fill=GOLD)
        y += 70
    for t in title.upper().split("\n"):
        d.text((x, y), t, font=ft, fill=WHITE)
        y += int(ft.size * 0.95)
    y += 30
    d.line([(x, y), (x + 170, y)], fill=GOLD, width=7)
    y += 54
    for lines in wrapped[:shown]:
        d.ellipse([x, y + 24, x + 22, y + 46], fill=GOLD)
        for ln in lines:
            d.text((x + 54, y), ln, font=fb, fill=WHITE)
            y += 72
        y += 26
    return im


def lower_third(text, big=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not text:
        return im
    d = ImageDraw.Draw(im)
    f = HEAD(130) if big else BODY(56)
    lines = text.upper().split("\n") if big else wrap(d, text, f, W - 400)
    lh = int(f.size * (1.0 if big else 1.3))
    tw = max(d.textlength(t, font=f) for t in lines)
    y1 = H - 90
    y0 = y1 - lh * len(lines) - 40
    d.rounded_rectangle([W / 2 - tw / 2 - 44, y0, W / 2 + tw / 2 + 44, y1], radius=20, fill=INK + (215,))
    for i, t in enumerate(lines):
        d.text((W / 2, y0 + 20 + i * lh), t, font=f, fill=WHITE, anchor="ma")
    return im


def is_video(p):
    return Path(p).suffix.lower() in (".mp4", ".mov", ".m4v")


def media_input(src, start, dur, w, h, focus=(0.5, 0.5), zoom=1.0):
    """ffmpeg input args and a filter that fills w x h from a clip (its own speed) or a photo
    (a slow 6% push-in). Returns (args, filter)."""
    p = ROOT / src
    if not p.exists():
        raise SystemExit(f"missing source: {src}")
    fx, fy = focus
    if is_video(p):
        have = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                    capture_output=True, text=True).stdout.strip())
        if start + dur > have + 0.02:       # a clip is never looped or frozen to fill a shot
            raise SystemExit(f"{src}: asked for {start:.1f} to {start + dur:.1f} s, the clip is {have:.1f} s long")
        args = ["-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", str(p)]
        zw, zh = round(w * zoom / 2) * 2, round(h * zoom / 2) * 2
        flt = (f"fps={FPS},scale={zw}:{zh}:force_original_aspect_ratio=increase,"
               f"crop={w}:{h}:(iw-{w})*{fx}:(ih-{h})*{fy},setsar=1")
        return args, flt
    tmp = TMP / (hashlib.md5(f"{src}{w}{h}{focus}{zoom}".encode()).hexdigest() + ".png")
    if not tmp.exists():                        # upright, covered and cropped at twice the size, so the push is smooth
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        s = max(2 * w / im.width, 2 * h / im.height) * zoom
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x0, y0 = round((im.width - 2 * w) * fx), round((im.height - 2 * h) * fy)
        im.crop((x0, y0, x0 + 2 * w, y0 + 2 * h)).save(tmp)
    n = round(dur * FPS)
    args = ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(tmp)]
    flt = f"zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS},setsar=1"
    return args, flt


def encode(args, graph, dur, out, extra_inputs=()):
    cmd = ["ffmpeg", "-v", "error", "-y", *args]
    for p in extra_inputs:
        cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", str(p)]
    cmd += ["-filter_complex", graph, "-map", "[v]", "-t", f"{dur:.3f}", "-r", str(FPS), "-an",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", str(out)]
    run(cmd)


def timed_overlays(base, images, n_in):
    """Chain overlay filters: images = [(png, t0, t1)], inputs numbered from n_in."""
    g, cur = "", base
    for k, (_, t0, t1) in enumerate(images):
        nxt = f"o{k}"
        g += f";[{cur}][{n_in + k}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})'[{nxt}]"
        cur = nxt
    return g, cur


def save(im, name):
    p = TMP / name
    im.save(p)
    return p


def shot_split(s, key, out):
    dur = s["dur"]
    args, flt = media_input(s["src"], s.get("start", 0), dur, MEDIA_W, H, s.get("focus", (0.5, 0.5)), s.get("zoom", 1.0))
    bg = save(blueprint(box=(MEDIA_W, 0, W, H)), "bg_split.png")
    facts = s.get("facts", [])
    times = s.get("fact_at") or [1.2 + i * max(2.2, (dur - 2.0) / max(len(facts), 1)) for i in range(len(facts))]
    images = [(save(overlay(s["label"]), f"{key}_chip.png"), 0, dur)]
    bounds = [0.0] + [min(t, dur) for t in times] + [dur]
    for k in range(len(facts) + 1):
        if bounds[k + 1] > bounds[k]:
            images.append((save(panel(s.get("kicker"), s["title"], facts, k), f"{key}_p{k}.png"), bounds[k], bounds[k + 1]))
    g = f"[1:v]format=rgb24[bg];[0:v]{flt}[m];[bg][m]overlay=0:0[b0]"
    more, last = timed_overlays("b0", images, 2)
    encode(args, g + more + f";[{last}]format=yuv420p[v]", dur, out, [bg] + [i[0] for i in images])


def shot_full(s, key, out):
    dur = s["dur"]
    args, flt = media_input(s["src"], s.get("start", 0), dur, W, H, s.get("focus", (0.5, 0.5)))
    images = [(save(overlay(s["label"]), f"{key}_chip.png"), 0, dur)]
    if s.get("text"):
        images.append((save(lower_third(s["text"], s.get("big", False)), f"{key}_lt.png"), s.get("text_at", 1.0), dur))
    g = f"[0:v]{flt}[b0]"
    more, last = timed_overlays("b0", images, 1)
    encode(args, g + more + f";[{last}]format=yuv420p[v]", dur, out, [i[0] for i in images])


def shot_triptych(s, key, out):
    dur, args, g = s["dur"], [], ""
    for k, (src, start) in enumerate(s["srcs"]):
        a, flt = media_input(src, start, dur, W // 3, H)
        args += a
        g += f"[{k}:v]{flt}[m{k}];"
    g += "[m0][m1][m2]hstack=inputs=3[b0]"
    images = [(save(overlay(s["label"]), f"{key}_chip.png"), 0, dur)]
    if s.get("text"):
        images.append((save(lower_third(s["text"], True), f"{key}_lt.png"), s.get("text_at", 1.0), dur))
    more, last = timed_overlays("b0", images, 3)
    encode(args, g + more + f";[{last}]format=yuv420p[v]", dur, out, [i[0] for i in images])


def bars_frame(s, t):
    """One frame of a bar chart at t seconds: each bar grows over 0.7 s, one every `step` s."""
    im = blueprint().convert("RGBA")
    d = ImageDraw.Draw(im)
    chip(d, s["label"])
    series_tag(d)
    d.text((130, 150), s["title"].upper(), font=HEAD(130), fill=WHITE)
    if s.get("sub"):
        d.text((132, 288), s["sub"], font=BODY(40), fill=(214, 226, 244))
    rows = s["rows"]
    top = 390
    row_h = min(150, (H - top - 110) // len(rows))
    fl = LABEL(58 if len(rows) <= 5 else 50)
    x0 = 150 + int(max(d.textlength(r[0], font=fl) for r in rows)) + 36
    widest = max(d.textlength(r[1], font=fl) for r in rows)
    full = (W - 130 - x0 - widest - 40) * s.get("span", 1.0)
    step, first = s.get("step", 2.2), s.get("first", 1.0)
    bar_h = int(row_h * 0.50)
    for i, (name, value, frac, note) in enumerate(rows):
        y = top + i * row_h
        a = min(max((t - first - i * step) / 0.7, 0.0), 1.0)
        a = 1 - (1 - a) ** 3                                   # ease out
        if a <= 0:
            continue
        gold = s.get("gold", -1) == i
        d.text((x0 - 36, y + bar_h / 2), name, font=fl, fill=WHITE, anchor="rm")
        d.rounded_rectangle([x0, y, x0 + max(full * frac * a, 10), y + bar_h], radius=10, fill=GOLD if gold else (236, 240, 248))
        if a >= 1:
            d.text((x0 + full * frac + 28, y + bar_h / 2), value, font=fl, fill=GOLD if gold else WHITE, anchor="lm")
            if note:
                d.text((x0, y + bar_h + 6), note, font=BODY(32), fill=(214, 226, 244))
    if s.get("foot"):
        d.text((132, H - 92), s["foot"], font=BODY(34), fill=(214, 226, 244))
    return im.convert("RGB")


def shot_bars(s, key, out):
    dur = s["dur"]
    n_anim = min(round((s.get("first", 1.0) + len(s["rows"]) * s.get("step", 2.2) + 1.0) * FPS), round(dur * FPS))
    fd = TMP / f"{key}_frames"
    fd.mkdir(exist_ok=True)
    for f in range(n_anim):
        bars_frame(s, f / FPS).save(fd / f"f_{f:04d}.png")
    hold = dur - n_anim / FPS
    g = f"[0:v]tpad=stop_mode=clone:stop_duration={hold + 0.2:.3f},format=yuv420p[v]"
    run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fd / "f_%04d.png"), "-filter_complex", g,
         "-map", "[v]", "-t", f"{dur:.3f}", "-r", str(FPS), "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", str(out)])


def still_of(src):
    """A photo's path, or one frame of a clip written as "clip.mp4@seconds" (a real still of it)."""
    if "@" not in src:
        return ROOT / src
    clip, at = src.rsplit("@", 1)
    f = TMP / (hashlib.md5(src.encode()).hexdigest() + ".png")
    if not f.exists():
        run(["ffmpeg", "-v", "error", "-y", "-ss", at, "-i", str(ROOT / clip), "-frames:v", "1", str(f)])
    return f


def shot_tiles(s, key, out):
    """Photos in a row, each coming on in turn, a caption under each; a headline above."""
    dur, n = s["dur"], len(s["tiles"])
    tw = (W - 120 - (n - 1) * 28) // n
    th = int(tw * 1.5)
    frames = []
    for k in range(n + 1):
        im = blueprint().convert("RGBA")
        d = ImageDraw.Draw(im)
        chip(d, s["label"])
        series_tag(d)
        d.text((W / 2, 126), s["title"].upper(), font=HEAD(120), fill=WHITE, anchor="ma")
        for i, (src, cap, focus) in enumerate(s["tiles"][:k]):
            ph = ImageOps.exif_transpose(Image.open(still_of(src))).convert("RGB")
            sc = max(tw / ph.width, th / ph.height)
            ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
            x0, y0 = round((ph.width - tw) * focus[0]), round((ph.height - th) * focus[1])
            x, y = 60 + i * (tw + 28), 280
            im.paste(ph.crop((x0, y0, x0 + tw, y0 + th)), (x, y))
            d.rectangle([x, y, x + tw, y + th], outline=WHITE, width=4)
            d.text((x + 24, y + th + 30), f"{i + 1}", font=HEAD(110), fill=GOLD)
            for j, ln in enumerate(wrap(d, cap, BODY(42), tw - 90)):
                d.text((x + 90, y + th + 52 + j * 52), ln, font=BODY(42), fill=WHITE)
        frames.append(save(im.convert("RGB"), f"{key}_t{k}.png"))
    step = s.get("step", 1.6)
    bounds = [0.0] + [min(0.8 + i * step, dur) for i in range(n)] + [dur]
    args, g, k_in = [], "", 0
    for k in range(n + 1):
        seg = bounds[k + 1] - bounds[k]
        if seg <= 0:
            continue
        args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{seg:.3f}", "-i", str(frames[k])]
        g += f"[{k_in}:v]fps={FPS},setsar=1[s{k_in}];"
        k_in += 1
    g += "".join(f"[s{i}]" for i in range(k_in)) + f"concat=n={k_in}:v=1:a=0,format=yuv420p[v]"
    encode(args, g, dur, out)


KINDS = dict(split=shot_split, full=shot_full, triptych=shot_triptych, bars=shot_bars, tiles=shot_tiles)


def clock(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def srt_time(t):
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)):03d}"


def build(name, only=None):
    global TMP
    spec = importlib.import_module(name)
    out = HERE / "out" / name
    TMP = out / "tmp"
    TMP.mkdir(parents=True, exist_ok=True)
    parts, rows, t = [], [], 0.0
    for li, line in enumerate(spec.LINES, 1):
        t0 = t
        for si, s in enumerate(line["shots"]):
            key = f"L{li:02d}_{si:02d}"
            part = out / "tmp" / f"{key}.mp4"
            sig = hashlib.md5((json.dumps(s, sort_keys=True, default=str) + CODE).encode()).hexdigest()
            stamp = part.with_suffix(".sig")
            if (only and li in only) or not (part.exists() and stamp.exists() and stamp.read_text() == sig):
                KINDS[s["kind"]](s, key, part)
                stamp.write_text(sig)
                print(f"  built {key} {s['kind']} {s['dur']:.1f} s", flush=True)
            parts.append(part)
            t += s["dur"]
        words = len(line["say"].split())
        rows.append(dict(n=li, t0=t0, t1=t, words=words, say=line["say"], chapter=line.get("chapter"),
                         need=words / WPS + PAD, shots=line["shots"]))
    lst = TMP / "concat.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    final = out / "final_silent.mp4"
    # The joined shots are encoded once more for delivery: main has no LFS and GitHub refuses a file
    # over 100 MB (the first join, copied as it was, came to 139 MB).
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-an", "-c:v", "libx264", "-preset", "slow",
         "-crf", "25", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", str(final)])
    write_files(spec, out, rows, t)
    print(f"wrote {final} ({clock(t)}, {len(rows)} lines, {len(parts)} shots, {sum(r['words'] for r in rows)} words)")
    for r in rows:
        if r["t1"] - r["t0"] + 1e-6 < r["need"]:
            print(f"  SHORT line {r['n']}: window {r['t1'] - r['t0']:.1f} s, {r['words']} words need {r['need']:.1f} s")


def write_files(spec, out, rows, total):
    md = [f"# SCRIPT: {spec.TITLE}", "",
          f"Built by `business/social/longform/longform.py {out.name}` from `{out.name}.py`. Picture: `final_silent.mp4`, "
          f"{clock(total)}, 1920 x 1080, no sound.",
          f"Voice: each line starts at its time and has its window. Windows allow {WPS} words a second plus {PAD} s.", "",
          "| # | Start | End | Window | Words | On screen | Line to voice |", "|---|---|---|---|---|---|---|"]
    srt, chapters = [], []
    for r in rows:
        labels = " / ".join(dict.fromkeys(s["label"] for s in r["shots"]))
        what = "; ".join(dict.fromkeys(s.get("what", s["kind"]) for s in r["shots"]))
        md.append(f"| {r['n']} | {clock(r['t0'])} | {clock(r['t1'])} | {r['t1'] - r['t0']:.1f} s | {r['words']} | {what} ({labels}) | {r['say']} |")
        srt.append(f"{r['n']}\n{srt_time(r['t0'] + 0.3)} --> {srt_time(r['t1'] - 0.2)}\n{r['say']}\n")
        if r["chapter"]:
            chapters.append(f"{int(r['t0'] // 60)}:{int(r['t0'] % 60):02d} {r['chapter']}")
    md += ["", f"Total: {sum(r['words'] for r in rows)} words over {clock(total)}."]
    (out / "SCRIPT.md").write_text("\n".join(md) + "\n")
    (out / "captions.srt").write_text("\n".join(srt))
    (out / "chapters.txt").write_text("\n".join(chapters) + "\n")
    labels = {}
    for r in rows:
        for s in r["shots"]:
            labels[s["label"]] = labels.get(s["label"], 0) + s["dur"]
    short = [r for r in rows if r["t1"] - r["t0"] + 1e-6 < r["need"]]
    chk = [f"# Checks: {out.name}", "", "Written by longform.py from the same list the picture was built from.", "",
           "| Check | Result | What was measured |", "|---|---|---|",
           f"| Length | {'PASS' if total >= 360 else 'FAIL'} | {clock(total)} ({total:.1f} s); the brief asks for 6 minutes or more |",
           f"| Size | PASS | {W} x {H}, {FPS} frames a second |",
           f"| Chapters | {'PASS' if chapters and chapters[0].startswith('0:00') and len(chapters) >= 3 else 'FAIL'} | {len(chapters)} chapters, the first at 0:00 |",
           f"| Voice windows | {'PASS' if not short else 'FAIL'} | "
           + ("every line's window holds its words at 2.3 words a second plus 1.5 s" if not short else "; ".join(f"line {r['n']} short by {r['need'] - (r['t1'] - r['t0']):.1f} s" for r in short)) + " |",
           "| Labels | PASS | a chip on every shot: " + ", ".join(f"{k} {v:.0f} s" for k, v in sorted(labels.items())) + " |",
           "| Clips at their own speed | PASS | the builder has no speed, loop or freeze option for a clip |"]
    (out / "CHECKS.md").write_text("\n".join(chk) + "\n")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    build(sys.argv[1], only)
