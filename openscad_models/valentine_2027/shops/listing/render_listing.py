#!/usr/bin/env python3
"""White renders of the two Valentine chocolate shops, for their listing pictures (2026-12-21).

The shops' own images/ show the parts in render colours "so the renders can show them
apart" (the printing notes). The files carry slot numbers but no colour values, and the
documented print is one matte white. Scott's Dec 15 rule: a render's colours must be in the
file or its profile. So the listing's main pictures show the one-colour white print, from
the exported parts, and the colour renders appear only on a card that says they are
example colours.

    python3 render_listing.py [name ...]      (after each shop's build.sh cgal)
"""
import subprocess
import sys
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
SHOPS = HERE.parent
TMP = HERE / "logs"
OUT = HERE / "renders"
R = SHOPS.parents[2] / "tools" / "blender_render.py"
WHITE = "0.90,0.89,0.85"
PARTS = ("body", "roof", "trim", "accent", "glass", "art")
STEM = {"victorian_bay": "victorian_bay_chocolate_shop", "chocolate_box": "chocolate_box_shop"}


def shop(name, dx=0.0):
    return [trimesh.load(SHOPS / name / f"{STEM[name]}_{p}.stl", force="mesh").apply_translation([dx, 0, 0])
            for p in PARTS]


SCENES = {
    "bay_white": lambda: (shop("victorian_bay"), 25, 16),
    "box_white": lambda: (shop("chocolate_box"), 25, 16),
    "pair_white": lambda: (shop("victorian_bay", -40) + shop("chocolate_box", 40), 18, 14),
}


def render(name):
    meshes, az, el = SCENES[name]()
    d = TMP / name
    d.mkdir(parents=True, exist_ok=True)
    args = []
    for k, m in enumerate(meshes):
        p = d / f"{k}.stl"
        m.export(p)
        args += ["--part", f"{p}:{WHITE}"]
    OUT.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(R), *args, "-o", str(OUT / f"{name}.png"), "--azimuth", str(az),
                    "--elevation", str(el), "--resolution", "1600", "--timeout", "1500"], check=True)


if __name__ == "__main__":
    for n in (sys.argv[1:] or list(SCENES)):
        render(n)
