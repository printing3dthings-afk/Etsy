#!/usr/bin/env python3
"""Stills for the Short "Print your own Christmas village" (2026-12-15).

The two "coming soon" reels have their own words baked in, so this short is cut from
the clean building renders those reels were made from
(openscad_models/christmas_village/videos/renders/, transparent sky). Each render is
set on a night sky, with its own snow ground carried down to the bottom of a 9:16 frame.
Nothing is drawn on the buildings. Every shot made from these is labeled RENDER.

    python3 make_stills.py     # writes the four JPGs beside this file
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SRC = ROOT / "openscad_models" / "christmas_village" / "videos" / "renders"
W, H = 1620, 2880                      # 1.5 x the video frame: make_cut pushes in on stills


def sky(seed):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    top, low = (9, 14, 38), (38, 52, 96)
    for y in range(H):
        u = min(1.0, y / (H * 0.62))
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * u) for a, b in zip(top, low)))
    rng = random.Random(seed)
    for _ in range(170):               # still snow in the air, as in the reels
        x, y, r = rng.randrange(W), rng.randrange(int(H * 0.72)), rng.choice((2, 2, 3, 3, 4, 6))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(236, 240, 250))
    return im.filter(ImageFilter.GaussianBlur(0.8))


def still(name, width, top, seed):
    """Place render `name`, scaled to `width` px wide, with its top edge at `top`; smear its ground down."""
    art = Image.open(SRC / name).convert("RGBA")
    art = art.resize((width, round(art.height * width / art.width)), Image.LANCZOS)
    x0 = (W - width) // 2
    canvas = sky(seed).convert("RGBA")
    row = art.crop((0, art.height - 2, width, art.height - 1)).resize((W, 1))   # the render's bottom row of snow
    ground_top = top + art.height - 1
    canvas.paste(row.resize((W, H - ground_top)), (0, ground_top))
    side = art.crop((0, 0, 1, art.height)), art.crop((width - 1, 0, width, art.height))
    if x0 > 0:                         # a narrower render: carry its edge columns out to the frame edges
        canvas.alpha_composite(side[0].resize((x0, art.height)), (0, top))
        canvas.alpha_composite(side[1].resize((W - x0 - width, art.height)), (x0 + width, top))
    canvas.alpha_composite(art, (x0, top))
    out = HERE / (Path(name).stem + "_night.jpg")
    canvas.convert("RGB").save(out, quality=92)
    print(out.name, canvas.size)


if __name__ == "__main__":
    still("lineup_victorian.png", 1620, 620, 1)
    still("victorian_toy_shop.png", 1500, 330, 2)
    still("lineup_gingerbread.png", 1620, 620, 3)
    still("gingerbread_sweet_shop.png", 1500, 330, 4)
