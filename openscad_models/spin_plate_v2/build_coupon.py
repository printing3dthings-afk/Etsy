#!/usr/bin/env python3
"""Spin Plate v2 test coupon: the ball race and the snap ring at their real cross-sections,
on a 51 mm base so it prints quickly (2026-12-14).

Parts: base (race groove, wall with the ring groove), plate (prints top-face down), and three
snap rings that differ only in how snugly they sit in the groove. Dimensions and the reasons
for them are in DESIGN.md; the checks are in budget.py.

    python3 build_coupon.py            # writes coupon/*.stl
"""
import math
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType

HERE = Path(__file__).resolve().parent
OUT = HERE / "coupon"

P = dict(Rb=18.0, n_balls=18, ball=6.0,
         floor=4.0, groove_depth=2.4, groove_flat=0.5,
         gap=3.19,                      # base top to plate underside, set by the balls (budget.py)
         flange_t=2.0, upper_t=5.5, wall_clear=0.7, ring_clear_in=0.7, flange_over=0.8,
         ring_t=1.2, groove_h=1.6, groove_d=1.0, lip_h=0.6, lift_play=0.73,
         wall_min=1.2, roof_deg=42.0, split=8.0)
RING_VARIANTS = {"A_nominal": 0.15, "B_snug": 0.05, "C_loose": 0.30}      # side clearance in the groove


def dims(p=P):
    d = dict(p)
    hw = p["groove_depth"] + p["groove_flat"] / 2                 # groove half-width at the surface
    d["hw"] = hw
    d["r_flange"] = p["Rb"] + hw + 1.75                           # 22.4 on the coupon
    d["r_upper"] = d["r_flange"] - 1.5
    d["r_ring_in"] = d["r_upper"] + p["ring_clear_in"]
    d["r_wall_in"] = d["r_flange"] + p["wall_clear"]
    d["r_groove"] = d["r_wall_in"] + p["groove_d"]
    d["r_out"] = d["r_groove"] + p["wall_min"]
    d["z_under"] = p["floor"] + p["gap"]                          # plate underside, in use
    d["plate_t"] = p["flange_t"] + p["upper_t"]
    d["z_top"] = d["z_under"] + d["plate_t"]
    k = math.tan(math.radians(p["roof_deg"]))                     # radial run per mm of height
    d["cone_h"] = (d["r_flange"] - d["r_upper"]) / k
    # the ring's inner edge meets the plate's cone here when the plate is lifted
    z_touch = d["z_under"] + p["flange_t"] + (d["r_flange"] - d["r_ring_in"]) / k
    d["z_ring"] = round(z_touch + p["lift_play"], 2)
    d["z_groove_top"] = d["z_ring"] + p["groove_h"]
    d["z_roof_top"] = d["z_groove_top"] + p["groove_d"] / k
    d["z_wall_top"] = d["z_roof_top"] + p["lip_h"]
    return d


def poly(pts):
    return CrossSection([list(map(tuple, pts))])


def revolve(pts, segs=240):
    return Manifold.revolve(poly(pts), segs)


def groove_pts(d, z_surface, inward=True):
    """The race groove as profile points, cut down from z_surface, listed from outside in."""
    Rb, hw, f, dep = d["Rb"], d["hw"], d["groove_flat"] / 2, d["groove_depth"]
    return [(Rb + hw, z_surface), (Rb + f, z_surface - dep), (Rb - f, z_surface - dep), (Rb - hw, z_surface)]


def base(d):
    pts = [(0, 0), (d["r_out"] - 0.5, 0), (d["r_out"], 0.5), (d["r_out"], d["z_wall_top"]),
           (d["r_wall_in"] + 0.4, d["z_wall_top"]), (d["r_wall_in"], d["z_wall_top"] - 0.4),     # lead-in for the ring
           (d["r_wall_in"], d["z_roof_top"]), (d["r_groove"], d["z_groove_top"]),               # roof, 42 deg from vertical
           (d["r_groove"], d["z_ring"]), (d["r_wall_in"], d["z_ring"]), (d["r_wall_in"], d["floor"])]
    pts += groove_pts(d, d["floor"]) + [(0, d["floor"])]
    body = revolve(pts)
    # a 5 mm gap in the lip so a pick can reach the end of the ring to take it out again
    notch = Manifold.cube((d["r_groove"] - d["r_upper"], 5.0, d["z_wall_top"] - d["z_ring"] + 1.0)) \
        .translate((d["r_upper"], -2.5, d["z_ring"]))
    return body - notch


def plate_print(d):
    """As printed: the working top face is on the bed (z = 0), the race groove faces up."""
    t = d["plate_t"]
    z_c = d["upper_t"] - d["cone_h"]
    pts = [(0, 0), (d["r_upper"] - 0.5, 0), (d["r_upper"], 0.5), (d["r_upper"], z_c),
           (d["r_flange"], d["upper_t"]), (d["r_flange"], t)]
    pts += groove_pts(d, t) + [(0, t)]
    return revolve(pts)


def ring(d, side_clear, marks):
    r_out = d["r_groove"] - side_clear
    cs = CrossSection.circle(r_out, 240) - CrossSection.circle(d["r_ring_in"], 240)
    half = math.degrees(math.asin(d["split"] / 2 / d["r_ring_in"]))
    wedge = poly([(0, 0)] + [((r_out + 2) * math.cos(math.radians(a)), (r_out + 2) * math.sin(math.radians(a)))
                             for a in np.linspace(-half, half, 12)])
    cs = cs - wedge
    for i in range(marks):                                        # 1, 2 or 3 nicks opposite the split tell the rings apart
        a = math.radians(180 + (i - (marks - 1) / 2) * 12)
        cs = cs - CrossSection.circle(0.7, 24).translate((r_out * math.cos(a), r_out * math.sin(a)))
    return Manifold.extrude(cs, d["ring_t"])


def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts), process=True)


def save(m, name):
    t = to_trimesh(m)
    assert t.is_watertight, name
    t.export(OUT / name)
    print(f"{name}: {np.round(t.extents, 2).tolist()} mm, {t.volume / 1000:.2f} cm3, bodies={len(t.split(only_watertight=False))}")
    return t


def assembled(d, cut=True):
    """The parts as used, with the balls in, for the guide's pictures. Not a print file."""
    b = base(d)
    pl = plate_print(d).rotate((180, 0, 0)).translate((0, 0, d["z_top"]))
    rg = ring(d, RING_VARIANTS["A_nominal"], 1).translate((0, 0, d["z_ring"]))
    zc = d["floor"] + d["gap"] / 2
    bb = Manifold.batch_boolean([Manifold.sphere(d["ball"] / 2, 48).translate(
        (d["Rb"] * math.cos(2 * math.pi * i / d["n_balls"]), d["Rb"] * math.sin(2 * math.pi * i / d["n_balls"]), zc))
        for i in range(d["n_balls"])], OpType.Add)
    parts = {"base": b, "plate": pl, "ring": rg, "balls": bb}
    if cut:
        keep = Manifold.cube((200, 100, 100)).translate((-100, 0, -10))       # the back half
        ball_keep = Manifold.cube((200, 100.6, 100)).translate((-100, -0.6, -10))
        parts = {k: (v ^ (ball_keep if k == "balls" else keep)) for k, v in parts.items()}
    return parts


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    d = dims()
    print({k: round(v, 3) for k, v in d.items() if k.startswith(("r_", "z_")) or k in ("plate_t", "cone_h")})
    save(base(d), "coupon_base.stl")
    save(plate_print(d), "coupon_plate.stl")
    plate_parts = [base(d), plate_print(d).translate((2 * d["r_out"] + 4, 0, 0))]
    for i, (name, clr) in enumerate(RING_VARIANTS.items()):
        r_ = ring(d, clr, i + 1)
        save(r_, f"coupon_ring_{name}.stl")
        plate_parts.append(r_.translate(((i - 0.5) * (2 * d["r_out"] + 3) if i < 2 else (2 * d["r_out"] + 4) / 2,
                                         -(2 * d["r_out"] + 3) if i < 2 else -2 * (2 * d["r_out"]) - 4, 0)))
    whole = Manifold.batch_boolean(plate_parts, OpType.Add)
    bb = whole.bounding_box()
    save(whole.translate((-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, 0)), "coupon_plate_all.stl")
    for cut in (True, False):
        for k, v in assembled(d, cut).items():
            to_trimesh(v).export(OUT / f"_view_{'cut' if cut else 'whole'}_{k}.stl")
