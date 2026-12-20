#!/usr/bin/env python3
"""Print-in-place gap check by LAYER, the way the P1S actually lays plastic.

    python3 tools/pip_check.py PART.stl [--first-gap 0.5] [--gap 0.35] [--layer 0.2] [--json]

clearance_check.py measures the smallest 3D gap between bodies. That misses two
print-in-place failures the research for the Dec 20 playbook names:
  1. First-layer squish. The first layer is pressed into the plate and spreads; Bambu
     Studio's elephant-foot compensation (reported default 0.15 mm) only partly undoes
     it. A 0.35 mm design gap at the bed can close. Rule: >= --first-gap (p1s_fits.json, 0.45 mm provisional)
     between different bodies on the first two layers.
  2. Gaps that only exist between layers. Bambu Studio closes slice gaps smaller than
     its gap-closing radius (0.049 mm), and a gap that is under one line width in a
     layer's cross-section fills with gap-fill. Rule: on every layer, different bodies
     are >= --gap (0.35 mm) apart in that layer's own cross-section.
Bodies are found by shared vertices (each closed shell = one body), cross-sections
are cut at every layer mid-height, and the distance is the smallest distance between
section segments of different bodies. Pure numpy.

Exit 0 = PASSED or WARN (provisional first-layer rule), 1 = FAIL. Reports the worst layer for each rule.
"""
import argparse
import json
import re
import struct
import sys

import os

import numpy as np

_FITS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p1s_fits.json")


def fits():
    try:
        return json.load(open(_FITS))
    except Exception:
        return {}


def load_stl(path):
    raw = open(path, "rb").read()
    if raw[:5].lower() == b"solid" and b"facet" in raw[:400]:
        v = np.array(re.findall(rb"vertex\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)", raw), float)
        return v.reshape(-1, 3, 3)
    n = struct.unpack("<I", raw[80:84])[0]
    rec = np.frombuffer(raw[84:84 + 50 * n], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    return rec["v"].reshape(-1, 3, 3).astype(float)


def bodies(tris):
    """Label each triangle with its connected shell (union-find on rounded vertices)."""
    key = np.round(tris.reshape(-1, 3), 4)
    _, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1, 3)
    parent = np.arange(inv.max() + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b, c in inv:
        ra, rb, rc = find(a), find(b), find(c)
        parent[rb] = ra
        parent[rc] = ra
    roots = np.array([find(i) for i in range(len(parent))])
    lab = roots[inv[:, 0]]
    _, lab = np.unique(lab, return_inverse=True)
    return lab


def section(tris, z):
    """Line segments where the plane z cuts the triangles: (n, 2, 2)."""
    zz = tris[:, :, 2]
    m = (zz.min(1) < z) & (zz.max(1) > z)
    t = tris[m]
    segs = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        a, b = t[:, i], t[:, j]
        cross = (a[:, 2] - z) * (b[:, 2] - z) < 0
        f = np.where(cross, (z - a[:, 2]) / np.where(cross, b[:, 2] - a[:, 2], 1), np.nan)
        segs.append(a[:, :2] + f[:, None] * (b[:, :2] - a[:, :2]))
    pts = np.stack(segs, 1)  # (n,3,2) with one nan row
    out = np.array([p[~np.isnan(p[:, 0])][:2] for p in pts if np.sum(~np.isnan(p[:, 0])) >= 2])
    return out.reshape(-1, 2, 2)


def _pt_seg(p, a, b):
    ab = b - a
    t = np.clip(np.einsum("...i,...i", p - a, ab) / np.maximum(np.einsum("...i,...i", ab, ab), 1e-12), 0, 1)
    return np.linalg.norm(p - (a + t[..., None] * ab), axis=-1)


def seg_dist(s1, s2, chunk=1500):
    """Smallest distance between two sets of 2D segments (no crossings expected)."""
    best = np.inf
    for i in range(0, len(s1), chunk):
        A = s1[i:i + chunk][:, None]
        # quick reject by bbox
        for j in range(0, len(s2), chunk):
            B = s2[j:j + chunk][None]
            d = np.minimum.reduce([
                _pt_seg(A[..., 0, :], B[..., 0, :], B[..., 1, :]),
                _pt_seg(A[..., 1, :], B[..., 0, :], B[..., 1, :]),
                _pt_seg(B[..., 0, :], A[..., 0, :], A[..., 1, :]),
                _pt_seg(B[..., 1, :], A[..., 0, :], A[..., 1, :])])
            best = min(best, float(d.min()))
    return best


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mesh")
    f = fits()
    fl = f.get("first_layer_gap_mm", {})
    ap.add_argument("--first-gap", type=float, default=fl.get("value", 0.45))
    ap.add_argument("--gap", type=float, default=f.get("layer_gap_mm", {}).get("value", 0.35))
    ap.add_argument("--layer", type=float, default=0.2)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    tris = load_stl(a.mesh)
    lab = bodies(tris)
    nb = int(lab.max()) + 1
    top = tris[:, :, 2].max()
    zs = np.concatenate([[0.1], np.arange(0.3, top, a.layer)])
    worst_first, worst_any, worst_any_z = np.inf, np.inf, None
    for k, z in enumerate(zs):
        secs = [section(tris[lab == b], z) for b in range(nb)]
        secs = [(b, s) for b, s in enumerate(secs) if len(s)]
        for x in range(len(secs)):
            for y in range(x + 1, len(secs)):
                s1, s2 = secs[x][1], secs[y][1]
                lo1, hi1 = s1.reshape(-1, 2).min(0), s1.reshape(-1, 2).max(0)
                lo2, hi2 = s2.reshape(-1, 2).min(0), s2.reshape(-1, 2).max(0)
                if (lo1 > hi2 + 2).any() or (lo2 > hi1 + 2).any():
                    continue
                d = seg_dist(s1, s2)
                if k < 2:
                    worst_first = min(worst_first, d)
                if d < worst_any:
                    worst_any, worst_any_z = d, round(float(z), 2)
    ok_first = worst_first + 0.005 >= a.first_gap  # 5 um tolerance for float noise
    ok_any = worst_any + 0.005 >= a.gap
    r = {"bodies": nb, "layers_checked": len(zs),
         "first_two_layers_min_gap_mm": None if worst_first == np.inf else round(worst_first, 3),
         "any_layer_min_gap_mm": None if worst_any == np.inf else round(worst_any, 3),
         "worst_layer_z_mm": worst_any_z,
         "first_layer_rule": f">= {a.first_gap}", "layer_rule": f">= {a.gap}",
         "verdict": "PASSED"}
    provisional = fl.get("status") == "provisional"
    if nb < 2 or not ok_any:
        r["verdict"] = "FAIL"
    elif not ok_first:
        r["verdict"] = "WARN" if provisional else "FAIL"
        r["first_layer_note"] = ("first-layer gap under the rule; the rule is provisional until Scott's "
                                 "coupon print (p1s_fits.json), so this is a warning: say it in FACTS.md")
    if nb < 2:
        r["note"] = "one body: parts are fused, or this is not a print-in-place model"
    if a.json:
        print(json.dumps(r, indent=1))
    else:
        for k_, v in r.items():
            print(f"{k_}: {v}")
    sys.exit(0 if r["verdict"] in ("PASSED", "WARN") else 1)


if __name__ == "__main__":
    main()
