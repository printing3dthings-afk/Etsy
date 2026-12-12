#!/usr/bin/env python3
"""Print-in-place gate: smallest gap between the separate bodies of one STL.

A print-in-place joint (hinge, flexi link, ratchet) only moves if every body
is separate AND the gap between bodies is wide enough not to fuse. On a P1S
with a 0.4 mm nozzle, gaps under ~0.30 mm usually fuse. Approximate: dense
surface sampling + KD-tree, so the reported gap is accurate to ~0.05 mm.

  python3 clearance_check.py model.stl --min-gap 0.3 [--samples 200000]
Exit code 0 = pass, 1 = fail.
"""
import argparse, itertools, sys
import numpy as np, trimesh
from scipy.spatial import cKDTree

ap = argparse.ArgumentParser()
ap.add_argument("mesh"); ap.add_argument("--min-gap", type=float, default=0.30)
ap.add_argument("--samples", type=int, default=200000)
a = ap.parse_args()
m = trimesh.load(a.mesh, force="mesh")
bodies = m.split(only_watertight=False)
print(f"{len(bodies)} separate bodies")
if len(bodies) < 2:
    print("FAIL: print-in-place needs 2+ separate bodies (parts are fused)"); sys.exit(1)
tot = sum(b.area for b in bodies)
pts = [trimesh.sample.sample_surface_even(b, max(2000, int(a.samples * b.area / tot)))[0] for b in bodies]
trees = [cKDTree(p) for p in pts]
worst = np.inf
for i, j in itertools.combinations(range(len(bodies)), 2):
    if not (bodies[i].bounds[0] <= bodies[j].bounds[1] + 2).all() or not (bodies[j].bounds[0] <= bodies[i].bounds[1] + 2).all():
        continue  # far apart, cannot fuse
    d, _ = trees[j].query(pts[i]); g = float(d.min())
    print(f"  bodies {i}-{j}: min gap {g:.2f} mm")
    worst = min(worst, g)
ok = worst >= a.min_gap
print(("PASSED" if ok else "FAIL") + f": smallest gap {worst:.2f} mm (need >= {a.min_gap} mm)")
sys.exit(0 if ok else 1)
