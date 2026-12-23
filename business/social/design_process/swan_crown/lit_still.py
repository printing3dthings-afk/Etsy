#!/usr/bin/env python3
"""The Swan Crown clip's lit shot: a portrait still from the listing set's night render.

    python3 lit_still.py        # writes ../out/swan_crown/lit_portrait2.png

The night render (openscad_models/valentine_2027/lantern_listing/renders/swan_night.png) is the
v2 lantern's own parts lit from inside by a light at tea-light height, in Cycles, 512 samples.
This gives it the listing set's treatment (noise out, exposure lifted, the flat back wall set to
the night color) and stands it in a 1080 x 1920 frame, the wall and the table carried on above
and below the render. It is a simulation: it shows which parts light up, and says nothing about
how bright a real print is. make_cut.py gives a still its slow push-in.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VAL = ROOT / "openscad_models" / "valentine_2027"
LIST = VAL / "lantern_listing"
sys.path.insert(0, str(VAL / "shops" / "listing"))      # lit_tile lives with the shops' set
import build_listing as b  # noqa: E402

OUT = HERE.parent / "out" / "swan_crown" / "lit_portrait2.png"
W, H = 1080, 1920
# The lantern stands at rows 150 to 1180 of the 1400 px square. In the frame it goes from 19.5% to
# 66.5% of the height: where the assembled lantern stands in the take before it, and above the
# caption box (which starts at 68%), so "Simulated glow. Not printed yet." covers none of it.
TOP, BOTTOM, L0, L1 = 0.195, 0.665, 150, 1180


def portrait():
    from PIL import Image, ImageFilter
    import numpy as np
    sq = b.lit_tile("swan", (0, 0, 1400, 1400), folder=LIST / "renders").convert("RGB")
    s = (BOTTOM - TOP) * H / (L1 - L0)
    side = round(1400 * s)
    sq = sq.resize((side, side), Image.LANCZOS)
    y0 = round(TOP * H - L0 * s)
    a = np.asarray(sq, dtype=np.float32)
    # the square is shorter than the frame: the wall above and the table below are carried on in
    # their own color (the mean of the square's first and last rows), with the seam blurred
    canvas = np.zeros((H, W, 3), dtype=np.float32)
    canvas[:max(y0, 0)] = a[:6].mean(axis=(0, 1))
    canvas[y0 + side:] = a[-6:].mean(axis=(0, 1))
    x0 = (side - W) // 2
    canvas[y0:y0 + side] = a[:, x0:x0 + W]
    im = Image.fromarray(canvas.clip(0, 255).astype("uint8"))
    for y in (y0, y0 + side):                 # soften each seam over 40 rows
        band = im.crop((0, y - 20, W, y + 20)).filter(ImageFilter.GaussianBlur(8))
        im.paste(band, (0, y - 20))
    return im, y0, side


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    im, y0, side = portrait()
    im.save(OUT)
    print(OUT, im.size, "square placed at row", y0, "side", side)
