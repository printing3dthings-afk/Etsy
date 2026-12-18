#!/usr/bin/env python3
"""Library cuts (2026-12-10): short vertical videos built to VIDEO_DESIGN_STANDARD.md.

Scott, Dec 10: "We need a library of videos so we do not miss out on content."
One JSON spec makes one 1080 x 1920, 30 fps video from real clips or rendered
ones. What the standard asks for is built in, so a spec cannot skip it:

- the first shot starts on its picture, never on a card;
- every shot carries its label chip (REAL, REAL · EDITED, RENDER, STOCK);
- all text sits inside the 900 x 1400 safe box;
- clips keep their own sound; a clip with no audio gets silence for that
  shot, and the build reports it so the video is never called "with sound"
  by mistake;
- loudness is normalised once at the end.

    python3 make_cut.py gear_heart_one_turn.json      # writes out/<name>/final.mp4
    python3 make_cut.py spec.json /some/scratch/dir   # a trial build that leaves out/<name>/ alone

Spec: {"name", "bed"?, "shots": [{"src", "start", "dur", "speed"?, "label", "focus_y"?,
       "zoom"?, "transition"?, "sfx"?, "texts": [{"t0", "t1", "text", "style": "hook"|"cap"|"end"|"series"}]}]}
Times in a shot's texts are seconds from that shot's start, in output time.

Added 2026-12-11, so animated videos are built by the same tool as real footage:
- "src" may be a folder of rendered frames (f_0001.png ...), read at "src_fps" (default 30);
- "transition": "bands" on a shot prints bands over the cut into it (the standard allows one a video);
- "mute": true on a shot drops that clip's own sound (a voice in the room, a TV);
- "sfx": [seconds, ...] puts a soft tock at those times in the shot, for animation, which has no
  sound of its own; "bed" at the top of the spec is a music file mixed under the whole video;
- every build writes CHECKS.md beside final.mp4: the standard's rules that can be measured, each
  PASS or FLAG, plus first_frame.jpg for the one a person has to look at.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FONTS = ROOT / "assets" / "fonts"
W, H, FPS = 1080, 1920, 30
SAFE = (90, 260, 990, 1660)          # x0, y0, x1, y1: the box every platform's buttons leave clear
GOLD, WHITE, INK = (255, 205, 92), (246, 244, 238), (12, 13, 16)
BLUEPRINT = (26, 74, 140)             # the Maker's Blueprint blue, from series_motion/kit.py


def font(name, size):
    p = FONTS / name if (FONTS / name).exists() else ROOT / "fonts" / name   # the two font folders in this repo
    return ImageFont.truetype(str(p), size)


def fit(d, text, name, size, width):
    """Largest size at or under `size` whose longest line fits `width`."""
    while size > 28:
        f = font(name, size)
        if max(d.textlength(line, font=f) for line in text.split("\n")) <= width:
            return f
        size -= 4
    return font(name, size)


def chip(label):
    """The label chip, top-left of the safe box, on every frame of its shot."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font("Oswald-Bold.ttf", 38)
    tw = d.textlength(label, font=f)
    x, y = SAFE[0], SAFE[1]
    d.rounded_rectangle([x, y, x + tw + 36, y + 62], radius=12, fill=INK + (215,))
    d.text((x + 18, y + 31), label, font=f, fill=GOLD, anchor="lm")
    return im


def text_card(text, style):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    width = SAFE[2] - SAFE[0]
    if style == "series":          # the series tag, top-right of the safe box on the label chip's row
        # 2026-12-18 (Greg, on Scott's "Ring it back"): a Maker's Blueprint video opens on real footage and shows
        # the series name after the opening, so the name is a tag over the picture, not a title card before it.
        f = font("Oswald-Bold.ttf", 38)
        tw = d.textlength(text.upper(), font=f)
        x1, y = SAFE[2] - 2, SAFE[1]         # 2 px in: the rounded edge antialiases one pixel past its box
        d.rounded_rectangle([x1 - tw - 36, y, x1, y + 62], radius=12, fill=BLUEPRINT + (235,))
        d.text((x1 - tw - 18, y + 31), text.upper(), font=f, fill=WHITE, anchor="lm")
        return im
    if style == "hook":            # big caps, upper third, arrives after the picture
        f = fit(d, text.upper(), "BebasNeue-Regular.ttf", 150, width)
        lines, y, lead, fill = text.upper().split("\n"), SAFE[1] + 130, 1.0, WHITE
    elif style == "end":           # the follow line, low in the safe box
        f = fit(d, text.upper(), "BebasNeue-Regular.ttf", 96, width - 60)
        lines, y, lead, fill = text.upper().split("\n"), SAFE[3] - 250, 1.05, INK
    else:                          # a caption in a dark box, lower third
        f = fit(d, text, "Poppins-SemiBold.ttf", 58, width - 60)
        lines, y, lead, fill = text.split("\n"), SAFE[3] - 330, 1.25, WHITE
    asc = f.size
    heights = [int(asc * lead)] * len(lines)
    tw = max(d.textlength(line, font=f) for line in lines)
    if style in ("cap", "end"):
        pad = 30
        box = [W / 2 - tw / 2 - pad, y - pad * 0.6, W / 2 + tw / 2 + pad, y + sum(heights) + pad * 0.4]
        d.rounded_rectangle(box, radius=22, fill=(GOLD + (255,)) if style == "end" else INK + (205,))
    for i, line in enumerate(lines):
        yy = y + sum(heights[:i])
        if style == "hook":        # a stroke keeps white caps readable over any footage
            d.text((W / 2, yy), line, font=f, fill=fill, anchor="ma", stroke_width=8, stroke_fill=INK)
        else:
            d.text((W / 2, yy), line, font=f, fill=fill, anchor="ma")
    return im


def probe(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(src)],
                         capture_output=True, text=True).stdout
    return "audio" in out


def build_shot(shot, idx, td):
    src = ROOT / shot["src"]
    frames = src.is_dir()                     # a folder of rendered frames, f_0001.png upward
    speed = float(shot.get("speed", 1.0))
    dur = float(shot["dur"])
    zoom = float(shot.get("zoom", 1.0))
    fy = float(shot.get("focus_y", 0.5))      # 0 = keep the top of the frame, 1 = the bottom
    fx = float(shot.get("focus_x", 0.5))
    # "mute": true drops a clip's own sound (2026-12-13: a voice could be heard in a plate-pop clip). Give the
    # video a "bed" when you do, or the shot is silent and the check says so.
    has_audio = False if frames or shot.get("mute") else probe(src)
    overlays = [chip(shot["label"])]
    times = [(0, dur)]
    for t in shot.get("texts", []):
        overlays.append(text_card(t["text"], t.get("style", "cap")))
        times.append((float(t["t0"]), float(t["t1"])))
    still = src.suffix.lower() in (".jpg", ".jpeg", ".png")
    if still:                      # a photo: looped for the shot, with the slow push-in the standard asks for
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", str(src)]
    elif frames:
        sfps = float(shot.get("src_fps", 30))
        cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(sfps),
               "-start_number", str(1 + int(float(shot.get("start", 0)) * sfps)), "-t", str(dur * speed),
               "-i", str(src / "f_%04d.png")]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(shot["start"]), "-t", str(dur * speed), "-i", str(src)]
    for k, im in enumerate(overlays):
        p = f"{td}/s{idx}_o{k}.png"
        im.save(p)
        cmd += ["-loop", "1", "-t", str(dur), "-i", p]
    # fill 9:16 from any source shape, then crop around the focus point
    vf = (f"[0:v]setpts=PTS/{speed},fps={FPS},scale={int(W * zoom)}:{int(H * zoom)}:force_original_aspect_ratio=increase,"
          f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},setsar=1[v0]")
    if still:
        n = int(dur * FPS)
        vf = (f"[0:v]scale={int(W * zoom * 1.5)}:{int(H * zoom * 1.5)}:force_original_aspect_ratio=increase,"
              f"crop={int(W * 1.5)}:{int(H * 1.5)}:(iw-{int(W * 1.5)})*{fx}:(ih-{int(H * 1.5)})*{fy},"
              f"zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1[v0]")
    last = "v0"
    for k, (a, b) in enumerate(times):
        vf += f";[{last}][{k + 1}:v]overlay=0:0:enable='between(t,{a},{b})'[v{k + 1}]"
        last = f"v{k + 1}"
    if has_audio:
        tempo = f"atempo={speed}," if speed != 1.0 and 0.5 <= speed <= 2.0 else ""
        af = f"[0:a]{tempo}aresample=48000,apad,atrim=0:{dur}[a]"
        if speed != 1.0 and not tempo:     # outside atempo's range: this shot runs silent
            af = f"anullsrc=r=48000:cl=stereo,atrim=0:{dur}[a]"
            has_audio = False
    else:
        af = f"anullsrc=r=48000:cl=stereo,atrim=0:{dur}[a]"
    made = [float(t) for t in shot.get("sfx", [])]
    if made:                       # sound made for a shot that has none: a soft two-tone tock at each time
        tock = "+".join(f"gte(t,{t})*exp(-22*(t-{t}))*(0.04*sin(2*PI*392*(t-{t}))+0.016*sin(2*PI*784*(t-{t})))"
                        for t in made)
        af = (af[:-3] + "[a0];" + f"aevalsrc='{tock}':s=48000:d={dur},aformat=channel_layouts=stereo[a1];"
              "[a0][a1]amix=inputs=2:normalize=0:duration=first[a]")
    out = f"{td}/shot{idx}.mp4"
    cmd += ["-filter_complex", vf + ";" + af, "-map", f"[{last}]", "-map", "[a]", "-t", str(dur),
            "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "5M", "-bufsize", "10M",
            "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ac", "2", out]
    subprocess.run(cmd, check=True)
    return out, has_audio, [(a, b, im) for (a, b), im in zip(times[1:], overlays[1:])]


BANDS, BAND_S = 8, 0.9               # the kit's printed-bands transition: bands print over the screen, then clear


def bands_frames(td):
    """Transparent frames of the transition. The screen is covered at the midpoint, where the cut sits."""
    n = int(BAND_S * FPS)
    bh = H // BANDS
    for k in range(n):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = k / (n - 1)
        for b in range(BANDS):
            lag = 0.16 * b / (BANDS - 1)                    # each band starts a little after the one above
            lead = min(1.0, max(0.0, (u - lag) / 0.34))      # 0..1: the band's front edge crossing the screen
            tail = min(1.0, max(0.0, (u - 0.5 - lag) / 0.34))  # 0..1: its back edge following, after the cut
            x0, x1 = int(W * tail), int(W * lead)
            if x1 > x0:
                d.rectangle([x0, b * bh, x1, (b + 1) * bh], fill=INK + (255,))
                if lead < 1.0:                               # the gold line is the nozzle laying the band down
                    d.rectangle([x1 - 14, b * bh, x1, (b + 1) * bh], fill=GOLD + (255,))
        im.save(f"{td}/band_{k:03d}.png")
    return n


def loudness(path):
    """Integrated loudness (LUFS) and true peak (dBTP) of the finished file, as ffmpeg measures them."""
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind("Summary:"):]
    val = lambda key: float(tail.split(key)[1].split()[0]) if key in tail else None
    return val("I:"), val("Peak:")


LABELS = ("REAL", "REAL · EDITED", "RENDER", "STOCK")


def checks(spec, final, sound, cards, out_dir):
    """The standard's measurable rules, each PASS or FLAG. A FLAG is for a person to read, not a failed build."""
    shots = spec["shots"]
    total = sum(float(s["dur"]) for s in shots)
    animated = any(s["label"] == "RENDER" for s in shots)
    rows = []

    def row(rule, ok, note):
        rows.append((rule, "PASS" if ok else "FLAG", note))

    first = shots[0].get("texts", [])
    hook = first[0] if first else None
    row("1 first second", bool(hook) and 0.8 <= float(hook["t0"]) <= 1.5 and len(hook["text"].split()) <= 6,
        f"first words at {hook['t0']} s, {len(hook['text'].split())} words; see first_frame.jpg for the picture"
        if hook else "no words on the first shot; see first_frame.jpg")
    row("2 length", total <= 30 if animated else 7 <= total <= 15,
        f"{total:.1f} s ({'animated: 30 s at most' if animated else 'real footage: 7 to 15 s'})")
    long_ = [f"shot {i + 1}: {float(s['dur']):.1f} s" for i, s in enumerate(shots)
             if float(s["dur"]) > (5.0 if s["label"] == "RENDER" else 3.5)]
    row("3 shots", not long_, "; ".join(long_) if long_ else "no animated scene over 5 s, no real shot over 3.5 s")
    n_tr = sum(1 for s in shots if s.get("transition"))
    row("4 transitions", n_tr <= 1, f"{n_tr} printed-bands transition, hard cuts elsewhere")
    bad = []
    for i, s in enumerate(shots):
        for t in s.get("texts", []):
            if t.get("style", "cap") != "cap":
                continue
            words, lines, up = len(t["text"].split()), t["text"].count("\n") + 1, float(t["t1"]) - float(t["t0"])
            if words > 7 or lines > 2 or up + 1e-6 < 1.2 + 0.25 * words:
                bad.append(f"shot {i + 1}: {words} words, {lines} lines, up {up:.1f} s (needs {1.2 + 0.25 * words:.2f})")
    row("6 captions", not bad, "; ".join(bad) if bad else "7 words and 2 lines at most, each up long enough to read")
    out = []
    for i, shot_cards in enumerate(cards):
        for _, _, im in shot_cards:
            box = im.getchannel("A").getbbox()
            if box and (box[0] < SAFE[0] or box[1] < SAFE[1] or box[2] > SAFE[2] or box[3] > SAFE[3]):
                out.append(f"shot {i + 1}: text box {box}")
    row("7 safe box", not out, "; ".join(out) if out else f"all text inside x {SAFE[0]} to {SAFE[2]}, y {SAFE[1]} to {SAFE[3]}")
    wrong = [f"shot {i + 1}: {s['label']!r}" for i, s in enumerate(shots) if s["label"] not in LABELS]
    row("9 labels", not wrong, "; ".join(wrong) if wrong else "a chip on every shot: " + ", ".join(dict.fromkeys(s["label"] for s in shots)))
    lufs, peak = loudness(final)
    quiet = [i + 1 for i, (a, s) in enumerate(zip(sound, shots)) if not a and not s.get("sfx")]
    if spec.get("bed"):
        quiet = []
    row("10 sound", lufs is not None and -18 <= lufs <= -14 and peak is not None and peak <= -2.0 and not quiet,
        f"{lufs} LUFS, true peak {peak} dB; "
        + (f"shots with no sound at all: {quiet}" if quiet else "every shot has sound")
        + ("" if spec.get("bed") else "; no music bed"))
    last = shots[-1]
    row("11 last 3 seconds", last["src"] == shots[0]["src"] and any(t.get("style") == "end" for t in last.get("texts", [])),
        "ends on the opening picture with the follow line" if last["src"] == shots[0]["src"]
        else "the last shot is not the opening picture")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-frames:v", "1", "-q:v", "3",
                    str(out_dir / "first_frame.jpg")], check=True)
    lines = [f"# Checks against VIDEO_DESIGN_STANDARD.md: {spec['name']}", "",
             "Written by make_cut.py from the finished file. Rules 5 (fonts) and 8 (colour) are fixed in the tool.",
             "Rule 12 (claims) is in the video's FACTS.md. Rule 1's picture is for a person: first_frame.jpg.", "",
             "| Rule | Result | What was measured |", "|---|---|---|"]
    lines += [f"| {r} | {v} | {n} |" for r, v, n in rows]
    (out_dir / "CHECKS.md").write_text("\n".join(lines) + "\n")
    return rows


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    # A second argument sends the build somewhere else. Use it to try a spec whose out/ folder holds an
    # approved file: on 2026-12-11 a test run here overwrote one (restored from git, MD5 confirmed).
    out_dir = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else HERE / "out" / spec["name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        parts, sound, cards = [], [], []
        for i, shot in enumerate(spec["shots"]):
            p, a, c = build_shot(shot, i, td)
            parts.append(p)
            sound.append(a)
            cards.append(c)
        lst = Path(td) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        joined = f"{td}/joined.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", joined], check=True)
        final = out_dir / "final.mp4"
        cuts = [sum(float(s["dur"]) for s in spec["shots"][:i]) for i, s in enumerate(spec["shots"])
                if s.get("transition") == "bands" and i > 0]
        if len(cuts) > 1:
            sys.exit("the standard allows one printed-bands transition a video; this spec asks for "
                     f"{len(cuts)}")
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", joined]
        vmap, fc = ["-map", "0:v", "-c:v", "copy"], []
        if cuts:                   # the bands sit across the cut: covered at the cut itself
            bands_frames(td)
            t0 = cuts[0] - BAND_S / 2
            cmd += ["-framerate", str(FPS), "-i", f"{td}/band_%03d.png"]
            fc.append(f"[1:v]setpts=PTS+{t0}/TB[b];[0:v][b]overlay=0:0:eof_action=pass[v]")
            vmap = ["-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "5M",
                    "-bufsize", "10M", "-pix_fmt", "yuv420p"]
        # Loudness (changed 2026-12-11). The mix is measured, then ONE gain takes it to -16 LUFS and a
        # limiter holds the peaks at -5 dB, which leaves the true peak under -2 dB after AAC. The loudnorm filter this replaces was measured on the finished batch 01
        # files: on clips this short it landed between -18.5 and -21.4 LUFS with true peaks up to -1.2 dB,
        # and it rode the gain up in quiet stretches, lifting made tocks above the real sound beside them.
        mix = str(Path(td) / "mix.wav")
        mcmd = ["ffmpeg", "-v", "error", "-y", "-i", joined]
        if spec.get("bed"):
            mcmd += ["-stream_loop", "-1", "-i", str(ROOT / spec["bed"]), "-filter_complex",
                     "[1:a]volume=0.25[m];[0:a][m]amix=inputs=2:normalize=0:duration=first[a]", "-map", "[a]"]
        subprocess.run(mcmd + ["-vn", "-ar", "48000", "-ac", "2", mix], check=True)
        lufs, _ = loudness(mix)
        k = 2 if cuts else 1
        if lufs is None or lufs < -60:          # nothing to hear: leave it silent, and the check says so
            cmd += ["-i", mix]
        else:
            # Clips that are all sharp clacks lose loudness to the limiter, so the gain is tried, measured and
            # raised (2026-12-13), up to 8 dB over the first figure. The limiter then shaves the clack peaks.
            done, gain = str(Path(td) / "done.wav"), -16.0 - lufs
            for _ in range(4):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-af",
                                f"volume={gain:.2f}dB,alimiter=limit=0.56:attack=3:release=60:level=false", done],
                               check=True)
                got, _ = loudness(done)
                if got is None or abs(-16.0 - got) <= 0.6 or gain + (-16.0 - got) > (-16.0 - lufs) + 8.0:
                    break
                gain += -16.0 - got
            cmd += ["-i", done]
        fc.append(f"[{k}:a]anull[a]")
        cmd += ["-filter_complex", ";".join(fc)] + vmap + ["-map", "[a]", "-c:a", "aac", "-b:a", "192k",
                                                           "-ar", "48000", "-movflags", "+faststart", str(final)]
        subprocess.run(cmd, check=True)
        rows = checks(spec, final, sound, cards, out_dir)
    total = sum(float(s["dur"]) for s in spec["shots"])
    silent = [i + 1 for i, a in enumerate(sound) if not a]
    print(f"wrote {final} ({total:.1f} s, {len(parts)} shots)")
    print("shots with no sound of their own:", silent if silent else "none")
    for r, v, n in rows:
        print(f"  {v:4}  rule {r}: {n}")


if __name__ == "__main__":
    main()
