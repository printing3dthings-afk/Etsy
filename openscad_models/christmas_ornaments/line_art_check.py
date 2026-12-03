#!/usr/bin/env python3
"""Line-art ornament checks the shared gates don't make (2026-12-03):

    python3 line_art_check.py a.stl b.stl ...

For each ornament: one body (a window or wreath left floating would print as a loose
piece); its size; the narrowest openings (a gap under 2.0 mm between two lines closes over
or strings, so each is listed with where it is); and whether it hangs straight: the loop's
hole is the highest opening, and the ornament's balance point (the centroid of its outline,
a flat part of even thickness) should sit under it, within 1.5 mm, or it hangs tilted.
"""
import sys

import numpy as np
import shapely
import trimesh
from shapely.geometry import Polygon
from shapely.ops import unary_union

MIN_GAP = 2.0
ok_all = True


def section(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p2, _ = s.to_2D(to_2D=np.eye(4))   # plane already z: keep x, y
    return unary_union([p for p in p2.polygons_full])


for f in sys.argv[1:]:
    m = trimesh.load(f)
    bodies = len(m.split(only_watertight=False))
    lo, hi = m.bounds
    sec = section(m, 1.6)   # through every line, above the mark
    # openings under MIN_GAP: what closing (grow then shrink by half the gap) fills in
    closed = sec.buffer(MIN_GAP / 2, join_style=1).buffer(-MIN_GAP / 2, join_style=1)
    narrow = closed.difference(sec)
    bits = [g for g in getattr(narrow, "geoms", [narrow]) if g.area > 1.0]   # under 1 mm2: a corner's fillet
    # the hanging hole: the interior ring with the highest centroid
    holes = [Polygon(r) for p in getattr(sec, "geoms", [sec]) for r in p.interiors]
    top = max(holes, key=lambda h: h.centroid.y)
    cx = sec.centroid.x
    tilt = cx - top.centroid.x
    slots = [g for g in bits if g.area >= 2.5]   # a slot between two lines, not a corner
    ok = bodies == 1 and not slots and abs(tilt) <= 1.5
    ok_all &= ok
    print(f"{'ok  ' if ok else 'FAIL'}  {f}: {bodies} body, {hi[0]-lo[0]:.1f} x {hi[1]-lo[1]:.1f} x {hi[2]-lo[2]:.1f} mm, "
          f"{m.volume/1000:.2f} cm3; balance {cx:+.1f} vs loop {top.centroid.x:+.1f} ({tilt:+.1f})")
    for g in sorted(bits, key=lambda g: -g.area)[:12]:
        c = g.centroid
        print(f"        {'SLOT' if g.area >= 2.5 else 'corner'} {g.area:.2f} mm2 under {MIN_GAP} across, at ({c.x:.1f}, {c.y:.1f})")
print("ALL OK" if ok_all else "SOMETHING FAILS")
sys.exit(0 if ok_all else 1)
