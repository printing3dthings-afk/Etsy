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
STEM = {"heart": ("standing_heart", "standing_heart_lantern"), "swan": ("swan_crown", "swan_crown_lantern")}


def image(key, kind):
    folder, stem = STEM[key]
    return Image.open(VAL / folder / "images" / f"{stem}_{kind}.png").convert("RGB")


def lit_single(key):
    night = Image.new("RGB", (S, S), b.NIGHT)
    n = ImageOps.contain(b.content(image(key, "night"), lit=True, pad=0.3), (S - 100, S - 240), method=Image.LANCZOS)
    b.feather_paste(night, n, ((S - n.width) // 2, 140 + (S - 240 - n.height) // 2))
    return b.chip(night, "RENDER  ·  lit from inside", dark=True)


def build():
    OUT.mkdir(exist_ok=True)
    pics = {}
    pair = b.toned("pair_white", HERE / "renders", crop=False)
    pics["valentine_love_lanterns_1_cover"] = b.chip(pair.copy())
    pics["valentine_love_lanterns_2_lit"] = b.chip(b.side_by_side(
        b.content(image("heart", "night"), lit=True, pad=0.3), b.content(image("swan", "night"), lit=True, pad=0.3),
        b.NIGHT, top=120), "RENDER  ·  lit from inside", dark=True)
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
    pics["standing_heart_lantern_2_lit"] = lit_single("heart")
    pics["swan_crown_lantern_1_cover"] = b.chip(b.toned("done", VAL / "swan_crown" / "guide" / "images"))
    pics["swan_crown_lantern_2_lit"] = lit_single("swan")
    for name, im in pics.items():
        path = OUT / f"{name}_RENDER.jpg"
        im.save(path, quality=90)
        print(path.relative_to(b.ROOT), path.stat().st_size)


if __name__ == "__main__":
    build()
