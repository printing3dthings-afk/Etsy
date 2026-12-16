#!/usr/bin/env python3
"""One-colour 3MF per plate for the medium and large Spin Plate v2 (Dec 16, 2026).
Each part is round, so it is centred on the P1S plate and checked as a circle (plus a 5 mm brim)
against the bed edge and the front-left keep-out area; bambu_slice's own checks use the
bounding box, which a 234 mm circle fails at the corners it never reaches."""
import math, sys
from pathlib import Path
import trimesh
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "model_pipeline" / "tools"))
import bambu_slice as bs

HERE = Path(__file__).resolve().parent
BRIM = 5.0
PLATES = [("plate1_base_blue", "base", "#5B8FB9"), ("plate2_top_white", "top", "#FFFFFF"),
          ("plate3_ring_orange", "ring", "#F08A4B"), ("plate4_spare_ring_orange_optional", "spare_ring_looser", "#F08A4B")]


def centred(groups, at=None):
    (path, _), = groups[0]
    lo, hi = trimesh.load(path, force="mesh").bounds
    r = max(hi[0] - lo[0], hi[1] - lo[1]) / 2 + BRIM
    c = bs.BED / 2
    assert c - r >= 2.0, f"{path.name}: {2 * r:.1f} mm with brim does not fit the plate"
    kx, ky = bs.EXCLUDE
    assert math.hypot(c - kx, c - ky) > r + 2.0, f"{path.name}: reaches the keep-out corner"
    print(f"  {path.name}: {2 * r - 2 * BRIM:.1f} mm, {2 * r:.1f} mm with brim, {c - r:.1f} mm to the bed edge")
    return [(c - (lo[0] + hi[0]) / 2, c - (lo[1] + hi[1]) / 2, -lo[2])]


bs.place_at = centred
for size in sys.argv[1:] or ("medium", "large"):
    d = HERE / "out" / size
    for tag, part, col in PLATES:
        out = d / f"spin_plate_v2_{size}_{tag}.3mf"
        bs.build_bambu_3mf([[(d / f"spin_plate_v2_{size}_{part}.stl", col)]], out, at=(0, 0))
        print(out.name, out.stat().st_size)
