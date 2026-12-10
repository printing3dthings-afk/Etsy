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

Spec: {"name", "shots": [{"src", "start", "dur", "speed"?, "label", "focus_y"?,
       "zoom"?, "texts": [{"t0", "t1", "text", "style": "hook"|"cap"|"end"}]}]}
Times in a shot's texts are seconds from that shot's start, in output time.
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
    speed = float(shot.get("speed", 1.0))
    dur = float(shot["dur"])
    zoom = float(shot.get("zoom", 1.0))
    fy = float(shot.get("focus_y", 0.5))      # 0 = keep the top of the frame, 1 = the bottom
    fx = float(shot.get("focus_x", 0.5))
    has_audio = probe(src)
    overlays = [chip(shot["label"])]
    times = [(0, dur)]
    for t in shot.get("texts", []):
        overlays.append(text_card(t["text"], t.get("style", "cap")))
        times.append((float(t["t0"]), float(t["t1"])))
    still = src.suffix.lower() in (".jpg", ".jpeg", ".png")
    if still:                      # a photo: looped for the shot, with the slow push-in the standard asks for
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", str(src)]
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
    out = f"{td}/shot{idx}.mp4"
    cmd += ["-filter_complex", vf + ";" + af, "-map", f"[{last}]", "-map", "[a]", "-t", str(dur),
            "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "5M", "-bufsize", "10M",
            "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ac", "2", out]
    subprocess.run(cmd, check=True)
    return out, has_audio


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    out_dir = HERE / "out" / spec["name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        parts, sound = [], []
        for i, shot in enumerate(spec["shots"]):
            p, a = build_shot(shot, i, td)
            parts.append(p)
            sound.append(a)
        lst = Path(td) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        joined = f"{td}/joined.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", joined], check=True)
        final = out_dir / "final.mp4"
        # one loudness pass over the whole video; hard cuts between shots, by the standard
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-c:v", "copy",
                        "-af", "loudnorm=I=-16:TP=-2:LRA=11", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(final)], check=True)
    total = sum(float(s["dur"]) for s in spec["shots"])
    silent = [i + 1 for i, a in enumerate(sound) if not a]
    print(f"wrote {final} ({total:.1f} s, {len(parts)} shots)")
    print("shots with no sound of their own:", silent if silent else "none")


if __name__ == "__main__":
    main()
