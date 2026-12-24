#!/usr/bin/env python3
"""Christmas Day still (2026-12-24): one frame of the village-at-night animation, with a greeting.

Greg, Dec 24: "make one clean Christmas Day still from an existing village render today
(clearly labeled RENDER, no unverified claims)". The picture is frame 255 of
business/social/animations/village_night/village_night.mp4 (all three tealights on).
Nothing is redrawn: the frame is cropped (and for the pin, scaled down), a shade is laid
under the words, and the words go on.

Four shapes, because Greg's QA noted the 4:5 cannot be cropped square without losing
the chip and the name:
    4:5   1080 x 1350   the first one, unchanged byte for byte in layout
    1:1   1080 x 1080
    2:3   1000 x 1500   Pinterest
    9:16  1080 x 1920   the whole frame; the animation's own line "3D animation of the
                        design files" stays where it was baked in (it is true of a still too)

    python3 christmas_day_still.py        # writes out/christmas_day_<shape>.jpg
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SRC = ROOT / "business" / "social" / "animations" / "village_night" / "village_night.mp4"
FRAME = 255
GOLD, WHITE, INK = (255, 205, 92), (246, 244, 238), (12, 13, 16)
# name: crop box in the 1080 x 1920 frame, output size, shade depth, y of the three lines
# (measured up from the bottom edge), title size, chip corner
SHAPES = {
    "1080x1350": {"box": (0, 318, 1080, 1668), "size": (1080, 1350), "shade": 430,
                  "lines": (232, 132, 58), "title": 150, "chip": (50, 50)},
    "1080x1080": {"box": (0, 520, 1080, 1600), "size": (1080, 1080), "shade": 360,
                  "lines": (196, 112, 48), "title": 132, "chip": (50, 50)},
    "1000x1500": {"box": (0, 300, 1080, 1920), "size": (1000, 1500), "shade": 520,
                  "lines": (330, 230, 150), "title": 138, "chip": (46, 46)},
    "1080x1920": {"box": (0, 0, 1080, 1920), "size": (1080, 1920), "shade": 620,
                  "lines": (470, 370, 296), "title": 150, "chip": (90, 330)},
}


def font(name, size):
    p = ROOT / "assets" / "fonts" / name
    return ImageFont.truetype(str(p if p.exists() else ROOT / "fonts" / name), size)


def still(frame, s):
    im = frame.crop(s["box"])
    if im.size != s["size"]:
        im = im.resize(s["size"], Image.LANCZOS)
    W, H = s["size"]
    shade = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(shade)
    n = s["shade"]
    for k in range(n):                  # a soft dark band under the words, on the snow
        d.line([(0, H - 1 - k), (W, H - 1 - k)], fill=round(200 * (1 - k / n) ** 0.9))
    im = Image.composite(Image.new("RGB", (W, H), INK), im, shade)
    d = ImageDraw.Draw(im)
    a, b, c = s["lines"]
    d.text((W / 2, H - a), "MERRY CHRISTMAS", font=font("BebasNeue-Regular.ttf", s["title"]), fill=WHITE, anchor="mm")
    d.text((W / 2, H - b), "From our village to yours", font=font("Poppins-SemiBold.ttf", 44), fill=GOLD, anchor="mm")
    d.text((W / 2, H - c), "ONBRANDCRAFTZ", font=font("Oswald-Bold.ttf", 30), fill=WHITE, anchor="mm")
    lab = font("Oswald-Bold.ttf", 34)
    tw = d.textlength("RENDER", font=lab)
    x, y = s["chip"]
    d.rounded_rectangle([x, y, x + tw + 36, y + 58], radius=12, fill=INK)
    d.text((x + 18, y + 29), "RENDER", font=lab, fill=GOLD, anchor="lm")
    return im


def main():
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "f.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-vf", f"select=eq(n\\,{FRAME})",
                        "-frames:v", "1", str(png)], check=True)
        frame = Image.open(png).convert("RGB")
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    for name, s in SHAPES.items():
        still(frame, s).save(out / f"christmas_day_{name}.jpg", quality=92)
        print("wrote", out / f"christmas_day_{name}.jpg")


if __name__ == "__main__":
    main()
