#!/usr/bin/env python3
"""Spin Plate v2, full size (Dec 16, 2026). Same race and snap-ring cross-sections as the coupon
(build_coupon.py, Dec 14); pitch radius 47.1 mm so the working top is 100 mm across like v1;
48 x 6 mm BBs. Snap ring side clearance 0.05 mm = ring 2 (B, snug): Scott's pick after printing
the coupon, Dec 16 ("Ring 2 was best"). A spare ring at 0.15 mm (ring 1, A) is included.
OBC engraved under the base."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "model_pipeline" / "tools")]
import build_coupon as bc
from models import brand_mark
from manifold3d import Manifold, OpType

P = dict(bc.P, Rb=47.1, n_balls=48)
RING_MAIN = 0.05     # ring 2 / B snug
RING_SPARE = 0.15    # ring 1 / A nominal
OUT = HERE / "out"

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    bc.OUT = OUT
    d = bc.dims(P)
    base = brand_mark(bc.base(d), cap=12.0, at=(0.0, -20.0))
    plate = bc.plate_print(d)
    ring = bc.ring(d, RING_MAIN, 2)
    spare = bc.ring(d, RING_SPARE, 1)
    bc.save(base, "spin_plate_v2_base.stl")
    bc.save(plate, "spin_plate_v2_plate.stl")
    bc.save(ring, "spin_plate_v2_ring.stl")
    bc.save(spare, "spin_plate_v2_spare_ring_looser.stl")
    # one-colour single file, 2 x 2 on the plate, for the slicer check
    s = 2 * d["r_out"] + 6
    whole = Manifold.batch_boolean([base.translate((-s / 2, s / 2, 0)), plate.translate((s / 2, s / 2, 0)),
                                    ring.translate((-s / 2, -s / 2, 0)), spare.translate((s / 2, -s / 2, 0))], OpType.Add)
    bc.save(whole, "spin_plate_v2_all.stl")
    # the assembled views for renders and the card (not print files)
    P2 = dict(P); bc.P.update(P2)
    for cut in (True, False):
        parts = bc.assembled(d, cut)
        parts["base"] = brand_mark(parts["base"], cap=12.0, at=(0.0, -20.0)) if not cut else parts["base"]
        r2 = bc.ring(d, RING_MAIN, 2).translate((0, 0, d["z_ring"]))
        if cut:
            r2 = r2 ^ Manifold.cube((200, 100, 100)).translate((-100, 0, -10))
        parts["ring"] = r2
        for k, v in parts.items():
            bc.to_trimesh(v).export(OUT / f"_view_{'cut' if cut else 'whole'}_{k}.stl")
