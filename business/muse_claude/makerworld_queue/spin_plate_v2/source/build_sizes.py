#!/usr/bin/env python3
"""Spin Plate v2 in three sizes (Dec 16, 2026). Scott: "I want 3 sizes of this on the same profile just
different print profiles" and "I want one of the sizes to be almost the size of the build plate".

Every size keeps the bearing he tested: same race and snap-ring cross-sections as the coupon
(build_coupon.py), 6 mm plastic airsoft BBs, ring 2's 0.05 mm side gap (spare ring 0.15 mm).
Only the race radius and the BB count change. Each pitch radius is picked so the gap left round the
race stays between half a BB and two BBs for both 6.00 and 5.95 mm BBs (budget_sizes.py).

    python3 build_sizes.py [small|medium|large ...]
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[2] / "model_pipeline" / "tools"
sys.path[:0] = [str(HERE), str(TOOLS)]
import build_coupon as bc
from models import brand_mark
from manifold3d import Manifold, OpType

SIZES = {                         # name: (pitch radius, BB count)
    "small": (47.1, 48),          # 100 mm top, the size already on MakerWorld (profile 4425288)
    "medium": (72.4, 75),         # 150.6 mm top
    "large": (109.6, 114),        # 225 mm top, base 233.8 mm: near the P1S plate with room for a brim
}
RING_MAIN, RING_SPARE = 0.05, 0.15


def build(name):
    rb, n = SIZES[name]
    P = dict(bc.P, Rb=rb, n_balls=n)
    out = HERE / "out" / name
    out.mkdir(parents=True, exist_ok=True)
    bc.OUT = out
    bc.P.update(P)
    d = bc.dims(P)
    base = brand_mark(bc.base(d), cap=12.0, at=(0.0, -20.0))
    plate = bc.plate_print(d)
    ring = bc.ring(d, RING_MAIN, 2)
    spare = bc.ring(d, RING_SPARE, 1)
    pre = f"spin_plate_v2_{name}"
    bc.save(base, f"{pre}_base.stl")
    bc.save(plate, f"{pre}_top.stl")
    bc.save(ring, f"{pre}_ring.stl")
    bc.save(spare, f"{pre}_spare_ring_looser.stl")
    big = 4 * d["r_out"]
    for cut in (True, False):
        parts = bc.assembled(d, False)
        parts["base"] = base
        parts["ring"] = ring.translate((0, 0, d["z_ring"]))
        if cut:
            keep = Manifold.cube((big, big, 100)).translate((-big / 2, 0, -10))
            bkeep = Manifold.cube((big, big, 100)).translate((-big / 2, -0.6, -10))
            parts = {k: v ^ (bkeep if k == "balls" else keep) for k, v in parts.items()}
        for k, v in parts.items():
            bc.to_trimesh(v).export(out / f"_view_{'cut' if cut else 'whole'}_{k}.stl")
    # step views for the card: base + BBs; top seated; ring lifted above its groove
    parts = bc.assembled(d, False)
    for k in ("base", "balls"):
        bc.to_trimesh(base if k == "base" else parts[k]).export(out / f"_step_{k}.stl")
    bc.to_trimesh(parts["plate"]).export(out / "_step_top.stl")
    bc.to_trimesh(ring.translate((0, 0, d["z_top"] + 12))).export(out / "_step_ring_lifted.stl")
    print(name, {k: round(d[k], 2) for k in ("r_upper", "r_out", "z_wall_top", "z_ring")},
          f"top {2 * d['r_upper']:.1f} mm, base {2 * d['r_out']:.1f} mm, {n} BBs")
    return d


if __name__ == "__main__":
    for nm in (sys.argv[1:] or SIZES):
        build(nm)
