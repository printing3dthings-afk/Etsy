#!/usr/bin/env python3
"""Christmas Day still (2026-12-24): one frame of the village-at-night animation, with a greeting.

Greg, Dec 24: "make one clean Christmas Day still from an existing village render today
(clearly labeled RENDER, no unverified claims)". The picture is frame 255 of
business/social/animations/village_night/village_night.mp4 (all three tealights on),
cropped to 1080 x 1350 below that animation's own baked-in label line. Nothing is
redrawn: the frame is cropped, a shade is laid under the words, and the words go on.

    python3 christmas_day_still.py        # writes out/christmas_day_1080x1350.jpg
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SRC = ROOT / "business" / "social" / "animations" / "village_night" / "village_night.mp4"
FRAME, TOP = 255, 318                  # the frame used; the crop starts below the label at y 260-300
W, H = 1080, 1350
GOLD, WHITE, INK = (255, 205, 92), (246, 244, 238), (12, 13, 16)


def font(name, size):
    p = ROOT / "assets" / "fonts" / name
    return ImageFont.truetype(str(p if p.exists() else ROOT / "fonts" / name), size)


def main():
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "f.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-vf", f"select=eq(n\\,{FRAME})",
                        "-frames:v", "1", str(png)], check=True)
        im = Image.open(png).convert("RGB").crop((0, TOP, W, TOP + H))
    shade = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(shade)
    for k in range(430):                # a soft dark band under the words, on the snow
        d.line([(0, H - 1 - k), (W, H - 1 - k)], fill=round(200 * (1 - k / 430) ** 0.9))
    im = Image.composite(Image.new("RGB", (W, H), INK), im, shade)
    d = ImageDraw.Draw(im)
    d.text((W / 2, H - 232), "MERRY CHRISTMAS", font=font("BebasNeue-Regular.ttf", 150), fill=WHITE, anchor="mm")
    d.text((W / 2, H - 132), "From our village to yours", font=font("Poppins-SemiBold.ttf", 44), fill=GOLD, anchor="mm")
    d.text((W / 2, H - 58), "ONBRANDCRAFTZ", font=font("Oswald-Bold.ttf", 30), fill=WHITE, anchor="mm")
    lab = font("Oswald-Bold.ttf", 34)
    tw = d.textlength("RENDER", font=lab)
    d.rounded_rectangle([50, 50, 50 + tw + 36, 108], radius=12, fill=INK)
    d.text((68, 79), "RENDER", font=lab, fill=GOLD, anchor="lm")
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    im.save(out / "christmas_day_1080x1350.jpg", quality=92)
    print("wrote", out / "christmas_day_1080x1350.jpg")


if __name__ == "__main__":
    main()
