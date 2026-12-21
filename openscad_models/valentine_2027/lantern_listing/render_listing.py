#!/usr/bin/env python3
"""White renders of the two Valentine lanterns, for their listing pictures (2026-12-21).

Same reason as shops/listing: the documented print is one matte white and the files carry
slot numbers, not colour values, so the main pictures show the white print from the
exported parts. The Swan Crown alone is already rendered that way for its guide
(swan_crown/guide/images/done.png); this adds the Standing Heart and the pair.

    python3 render_listing.py [name ...]
"""
import subprocess
import sys
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
VAL = HERE.parent
TMP = HERE / "logs"
OUT = HERE / "renders"
R = VAL.parents[1] / "tools" / "blender_render.py"
WHITE = "0.90,0.89,0.85"
ZT = 17 + 64 + 4          # swan_crown_lantern.scad: the rim's top, where the lid sits


def heart(dx=0.0):
    return [trimesh.load(VAL / "standing_heart" / f"standing_heart_lantern_{p}.stl", force="mesh")
            .apply_translation([dx, 0, 0]) for p in ("frame", "glass", "art", "lip", "text")]


def swan(dx=0.0):
    s = VAL / "swan_crown"
    out = [trimesh.load(s / f"swan_crown_lantern_{p}.stl", force="mesh") for p in ("frame", "glass", "art", "text")]
    out.append(trimesh.load(s / "swan_crown_lantern_lid.stl", force="mesh").apply_translation([0, 0, ZT]))
    out.append(trimesh.load(s / "swan_crown_lantern_crown_shown.stl", force="mesh"))
    return [m.apply_translation([dx, 0, 0]) for m in out]


SCENES = {
    "heart_white": lambda: (heart(), 20, 12),
    "pair_white": lambda: (heart(-58) + swan(54), 16, 12),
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
