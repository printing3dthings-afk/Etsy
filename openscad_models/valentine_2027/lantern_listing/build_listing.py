#!/usr/bin/env python3
"""Listing pictures for the two Valentine lanterns, as a pair and alone (2026-12-21).

The personalised Valentine pieces: two names and a date on each. Same picture set, sizes and
labels as the chocolate shops (shops/listing/build_listing.py, whose helpers this reuses).
Neither lantern has been printed, so every picture is a render and says RENDER on it.

    python3 render_listing.py && python3 build_listing.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
VAL = HERE.parent
sys.path.insert(0, str(VAL / "shops" / "listing"))
import build_listing as b  # noqa: E402

OUT = HERE / "out"
S = b.S
# the Standing Heart is v2 since 2026-12-22 (Greg's QA): v1's names don't read as sliced
STEM = {"heart": ("standing_heart_v2", "standing_heart_lantern_v2"), "swan": ("swan_crown_v2", "swan_crown_lantern_v2")}


def image(key, kind):
    folder, stem = STEM[key]
    return Image.open(VAL / folder / "images" / f"{stem}_{kind}.png").convert("RGB")


# crops of renders/<key>_night.png (1400 px), set by hand on the renders
LIT_SQUARE = {"heart": (142, 70, 1302, 1230), "swan": (135, 90, 1265, 1220)}     # one lantern, full frame
LIT_HALF = {"heart": (255, 90, 1190, 1210), "swan": (390, 120, 1010, 1200)}      # the pair, side by side
# The two renders are framed to their own size (heart 8.8 px/mm, swan 6.6), so the tiles' widths
# are set to bring both to one scale: the pair picture keeps the lanterns' real proportion.
LIT_WIDTH = {"heart": 800, "swan": 707}


def lit_single(key):
    """One lantern lit, full frame: the shops' treatment (b.lit_tile) of this folder's night render."""
    night = b.lit_tile(key, LIT_SQUARE[key], folder=HERE / "renders").resize((S, S), Image.LANCZOS)
    return b.chip(night, "RENDER  ·  lit from inside", dark=True)


def build():
    OUT.mkdir(exist_ok=True)
    pics = {}
    pair = b.toned("pair_white", HERE / "renders", crop=False)
    pics["valentine_love_lanterns_1_cover"] = b.chip(pair.copy())
    lit = all((HERE / "renders" / f"{k}_night.png").exists() for k in ("heart", "swan"))
    if lit:
        pics["valentine_love_lanterns_2_lit"] = b.chip(b.lit_pair(("heart", "swan"), LIT_HALF, HERE / "renders", LIT_WIDTH,
                                                                 enclosed=True, on_floor=True),
                                                       "RENDER  ·  lit from inside", dark=True)
    pics["valentine_love_lanterns_3_details"] = b.chip(b.details(pair, "Two Valentine Love Lanterns", [
        "Two names and a date on the base of each",
        "Heart lantern 104 × 61 × 120 mm, one piece",
        "Swan lantern 88 × 89 × 87 mm: drum, lid and crown",
        "About 3 hours and about 2 hours in our slice, no supports",
        "For a battery LED tea light only"]))
    hc, sc = b.lifted(image("heart", "colour_three_quarter")), b.lifted(image("swan", "colour_three_quarter"))
    colours = b.side_by_side(b.content(hc, pad=0.25), b.content(sc, pad=0.25), hc.getpixel((10, 10)),
                             height=S - 330, top=110)
    colours = b.band(colours, S - 330, 330, b.ROSE, [
        ("Example colors. Yours to choose.", b.HEAD, 84),
        ("The parts are split for color printing: 4 filaments for each lantern.", b.BODY, 40),
        ("Or print each lantern in one color.", b.BODY, 40)])
    pics["valentine_love_lanterns_4_example_colors"] = b.chip(colours)
    pics["standing_heart_lantern_1_cover"] = b.chip(b.toned("heart_white", HERE / "renders", crop=False))
    if lit:
        pics["standing_heart_lantern_2_lit"] = lit_single("heart")
    pics["swan_crown_lantern_1_cover"] = b.chip(b.toned("done", VAL / "swan_crown_v2" / "guide" / "images"))
    if lit:
        pics["swan_crown_lantern_2_lit"] = lit_single("swan")
    for name, im in pics.items():
        path = OUT / f"{name}_RENDER.jpg"
        im.save(path, quality=90)
        print(path.relative_to(b.ROOT), path.stat().st_size)


if __name__ == "__main__":
    build()
