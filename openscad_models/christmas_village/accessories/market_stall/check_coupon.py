#!/usr/bin/env python3
"""The hinge coupon swings: panel B turned about the hinge axis from 0 to 180 degrees never
enters panel A (2026-12-02). Run from this folder after exporting parts/coupon_{a,b}.stl."""
import sys
import numpy as np
import trimesh

AXZ = 4.0
a, b = trimesh.load("parts/coupon_a.stl"), trimesh.load("parts/coupon_b.stl")
qa, worst = trimesh.proximity.ProximityQuery(a), []
for deg in range(0, 181, 10):
    t = np.radians(deg)
    # about the x axis through (y 0, z AXZ): +y swings up to +z
    R = trimesh.transformations.rotation_matrix(t, [1, 0, 0], [0, 0, AXZ])
    bb = b.copy(); bb.apply_transform(R)
    pts = np.vstack([bb.vertices, bb.sample(20000)])
    d = qa.signed_distance(pts)              # > 0 inside A
    inside = int((d > 0.02).sum())
    worst.append((deg, inside, float(-d.max())))
    print(f"{deg:4d} deg: {inside:5d} points of B inside A; closest {-d.max():.2f} mm")
bad = [w for w in worst if w[1]]
print("SWING OK: B clears A from 0 to 180" if not bad else f"SWING FAILS at {[w[0] for w in bad]}")
sys.exit(1 if bad else 0)
