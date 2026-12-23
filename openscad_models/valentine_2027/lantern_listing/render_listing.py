#!/usr/bin/env python3
"""White renders of the two Valentine lanterns, for their listing pictures (2026-12-21).

Same reason as shops/listing: the documented print is one matte white and the files carry
slot numbers, not colour values, so the main pictures show the white print from the
exported parts. The Swan Crown alone is already rendered that way for its guide
(swan_crown_v2/guide/images/done.png); this adds the Standing Heart and the pair.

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
    # v2 since 2026-12-22: only the lettering differs from v1, and v1's names don't read as sliced
    return [trimesh.load(VAL / "standing_heart_v2" / f"standing_heart_lantern_v2_{p}.stl", force="mesh")
            .apply_translation([dx, 0, 0]) for p in ("frame", "glass", "art", "lip", "text")]


def swan(dx=0.0):
    # v2 since 2026-12-23: the names redone so they read; every other part is v1's file
    s = VAL / "swan_crown_v2"
    out = [trimesh.load(s / f"swan_crown_lantern_v2_{p}.stl", force="mesh") for p in ("frame", "glass", "art", "text")]
    out.append(trimesh.load(s / "swan_crown_lantern_v2_lid.stl", force="mesh").apply_translation([0, 0, ZT]))
    out.append(trimesh.load(s / "swan_crown_lantern_v2_crown_shown.stl", force="mesh"))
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


NIGHT = VAL.parent / "christmas_lanterns" / "concepts" / "night_render.py"
# name: (parts, light height, azimuth). Greg's QA, 2026-12-22: the Swan Crown's lit picture showed
# one swan and put the heart at the edge, so it is turned to face the pair meeting under the heart;
# and both get more room light (--fill), so the unlit lid, crown and base still show.
NIGHTS = {"heart_night": (heart, 22, -12), "swan_night": (swan, 24, -8)}


def render_night(name):
    """A lantern lit from inside, as assembled. 512 samples at 1400 px: the pieces' own night
    renders (160 samples) were grainy once lifted to a readable exposure."""
    make, light_z, az = NIGHTS[name]
    d = TMP / name
    d.mkdir(parents=True, exist_ok=True)
    parts = []
    for k, m in enumerate(make()):
        m.export(d / f"{k}.stl")
        parts.append(str(d / f"{k}.stl"))
    OUT.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(NIGHT), str(OUT / f"{name}.png"), *parts, "--light-z", str(light_z),
                    "--az", str(az), "--samples", "512", "--res", "1400", "--fill", "1.4"], check=True)


if __name__ == "__main__":
    for n in (sys.argv[1:] or list(SCENES) + list(NIGHTS)):
        render_night(n) if n in NIGHTS else render(n)
