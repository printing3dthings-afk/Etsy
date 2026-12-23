#!/usr/bin/env python3
"""Renders for the Swan Crown Lantern v2's assembly guide (2026-12-23; v1's guide, with v2's parts).

Scott, 2026-11-10: "Any print that has moving parts or parts that need
assembled, create a pdf for it." The lantern is three prints (drum, lid,
crown), modeled before that rule, so it had no guide.

Every picture is the real exported parts. The drum is frame + glass + art +
text as exported. The lid goes to the rim's top (ZT in the .scad) and the
crown to where crown_shown puts it. The print is one colour, matte white, so
everything is rendered in that one white. The tea light is a plain stand-in
cylinder, drawn grey so it can't be taken for a printed part.

    python3 render_guide.py [name ...]      (after ../build.sh cgal)

Writes guide/images/<name>.png, one Blender render at a time.
"""
import subprocess
import sys
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
LAMP = HERE.parent
TMP = LAMP / "logs" / "guide"
OUT = HERE / "images"
R = LAMP.parents[2] / "tools" / "blender_render.py"
WHITE, GREY = "0.90,0.89,0.85", "0.42,0.42,0.45"
ZT = 17 + 64 + 4                 # the rim's top, where the lid sits (ZP + H + RH in the .scad)


def load(name):
    return trimesh.load(LAMP / f"swan_crown_lantern_v2_{name}.stl", force="mesh")


def drum(dz=0.0):
    return [load(n).apply_translation([0, 0, dz]) for n in ("frame", "glass", "art", "text")]


def lid(dz=0.0, dx=0.0):
    return load("lid").apply_translation([dx, 0, dz])


def crown_up(dz=0.0):
    return load("crown_shown").apply_translation([0, 0, dz])


def tealight():
    body = trimesh.creation.cylinder(radius=19, height=16, sections=64).apply_translation([0, 0, 8])
    flame = trimesh.creation.cone(radius=4, height=14, sections=32).apply_translation([0, 0, 16])
    return trimesh.util.concatenate([body, flame])


SCENES = {
    # the three prints as they come off the plate: drum upright, lid flat, crown flat on its face
    "parts": lambda: ([(m, WHITE) for m in drum()] + [(lid(dx=98), WHITE),
                      (load("crown").apply_translation([-112, -20, 0]), WHITE)], 20, 32),
    "step1": lambda: ([(m, WHITE) for m in drum(dz=46)] + [(tealight(), GREY)], 25, 14),
    "step2": lambda: ([(m, WHITE) for m in drum()] + [(lid(dz=ZT + 26), WHITE)], 25, 24),
    "step3": lambda: ([(m, WHITE) for m in drum()] + [(lid(dz=ZT), WHITE), (crown_up(dz=24), WHITE)], 25, 18),
    "done": lambda: ([(m, WHITE) for m in drum()] + [(lid(dz=ZT), WHITE), (crown_up(), WHITE)], 25, 16),
}


def render(name):
    parts, az, el = SCENES[name]()
    d = TMP / name
    d.mkdir(parents=True, exist_ok=True)
    args = []
    for k, (m, rgb) in enumerate(parts):
        p = d / f"{k}.stl"
        m.export(p)
        args += ["--part", f"{p}:{rgb}"]
    OUT.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(R), *args, "-o", str(OUT / f"{name}.png"), "--azimuth", str(az),
                    "--elevation", str(el), "--resolution", "1200", "--timeout", "1200"], check=True)


if __name__ == "__main__":
    for n in (sys.argv[1:] or list(SCENES)):
        render(n)
