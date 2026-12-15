#!/usr/bin/env python3
"""Yahtzee Dice Tray with Parking Lane, v4 (2026-12-15).

v3 (250 x 252 mm, a rounded square) was rejected by MakerWorld's verification: its
front-left corner sits in the P1S's keep-out corner (bed_exclude_area, 18 x 28 mm,
front left). Scott, Dec 15: resize the tray.

What stock Bambu Studio checks (tested here with thin proxy plates, `--zone-test`):
the part's CONVEX outline against that 18 x 28 mm corner, with no extra margin.
A notch does not help; a corner cut at an angle does. So v4 keeps the full
250 x 250 body and the whole rolling area, and cuts the two FRONT corners (the
parking-lane end) at 45 degrees. Centered on the plate, the cut clears the
keep-out corner by 4.2 mm.

v3's builder was never committed; every other dimension below was measured from
v3's STL so the tray is otherwise the same.

    python3 models_yahtzee_tray.py OUTDIR              # writes yahtzee_dice_tray_v4.stl
    python3 models_yahtzee_tray.py OUTDIR --zone-test  # the proxy-plate test in Bambu Studio
    python3 models_yahtzee_tray.py OUTDIR --studio     # slices the tray, centered, in stock Bambu Studio
"""
import math
import sys
from pathlib import Path

from manifold3d import CrossSection, Manifold, OpType

import models
from models import brand_mark, off, profiled_extrude, save
from print_shapes import fit, text_section

P = dict(
    side=250.0,        # body, square before the front corners are cut
    r_back=40.0,       # back corner radius (v3 had 40 on all four)
    cut=46.0,          # each front corner is cut 46 mm back along both walls
    r_cut=12.0,        # radius that blends each end of a cut into its wall
    h=34.0, wall=3.2, floor=2.4,
    fillet=14.0,       # rounded floor edge: dice roll up the wall
    rim_round=1.5, foot_chamfer=0.8,
    div_y=-28.46,      # divider centerline (front inner wall is at -121.8)
    div_w=2.4, div_top=12.4,
    text="ONBRANDCRAFTZ", text_len=140.0, text_z=12.55, relief=1.0,
    mark_cap=14.4,
)
BED = 256.0
KEEP_OUT = (18.0, 28.0)


def rounded_poly(points, radii, seg=24):
    """A convex polygon (counter-clockwise) with each corner rounded to its own radius."""
    out = []
    n = len(points)
    for i, (p, r) in enumerate(zip(points, radii)):
        a, b = points[i - 1], points[(i + 1) % n]
        ua = ((a[0] - p[0]), (a[1] - p[1]))
        ub = ((b[0] - p[0]), (b[1] - p[1]))
        la, lb = math.hypot(*ua), math.hypot(*ub)
        ua, ub = (ua[0] / la, ua[1] / la), (ub[0] / lb, ub[1] / lb)
        ang = math.acos(max(-1.0, min(1.0, ua[0] * ub[0] + ua[1] * ub[1])))   # interior angle
        t = r / math.tan(ang / 2)                                             # corner to tangent point
        bis = (ua[0] + ub[0], ua[1] + ub[1])
        lbis = math.hypot(*bis)
        c = (p[0] + bis[0] / lbis * r / math.sin(ang / 2), p[1] + bis[1] / lbis * r / math.sin(ang / 2))
        s = (p[0] + ua[0] * t, p[1] + ua[1] * t)
        e = (p[0] + ub[0] * t, p[1] + ub[1] * t)
        a0 = math.atan2(s[1] - c[1], s[0] - c[0])
        a1 = math.atan2(e[1] - c[1], e[0] - c[0])
        while a1 < a0:
            a1 += 2 * math.pi
        k = max(2, int(seg * (a1 - a0) / (math.pi / 2)))
        out += [(c[0] + r * math.cos(a0 + (a1 - a0) * j / k), c[1] + r * math.sin(a0 + (a1 - a0) * j / k))
                for j in range(k + 1)]
    return out


def outline(p=P):
    """Front is -y (the parking lane). Counter-clockwise from the front-left cut."""
    s, c = p["side"] / 2, p["cut"]
    pts = [(-s + c, -s), (s - c, -s), (s, -s + c), (s, s), (-s, s), (-s, -s + c)]
    rad = [p["r_cut"], p["r_cut"], p["r_cut"], p["r_back"], p["r_back"], p["r_cut"]]
    return CrossSection([rounded_poly(pts, rad)])


def wall_text(p=P):
    """ONBRANDCRAFTZ raised on a wall, built in 0.1 mm slabs. Each slab sits 0.22 mm higher
    than the one behind it, so the letters lean upward as they come out of the wall and every
    underside is about 24 degrees from vertical: no support. Measured from v3, which did this.
    (Lifting only the undersides and keeping the tops, tried first, drew 3,930 support moves.)"""
    word = fit(text_section(p["text"], models.MARK_FONT, cap=13.3), width=p["text_len"])
    b = word.bounds()
    word = word.translate((-(b[0] + b[2]) / 2, -b[1]))            # centered across, baseline at 0
    slabs = [Manifold.extrude(word, 0.4).translate((0, 0, -0.4))]  # root, inside the wall
    d, step = 0.0, 0.1
    while d < p["relief"] - 1e-6:
        slabs.append(Manifold.extrude(word.translate((0, 2.2 * d)), step).translate((0, 0, d)))
        d += step
    front = Manifold.batch_boolean(slabs, OpType.Add).rotate((90, 0, 0)).translate((0, -p["side"] / 2, p["text_z"]))
    return front + front.rotate((0, 0, 180))


def tray(p=P):
    outer = outline(p)
    body = profiled_extrude(outer, p["h"], bottom_chamfer=p["foot_chamfer"], top_round=p["rim_round"])
    inner = off(outer, -p["wall"])
    f = p["fillet"]
    slices, z = [], p["floor"]
    while z < p["floor"] + f - 1e-6:
        u = z + 0.1 - p["floor"]
        inset = f - math.sqrt(max(f * f - (f - u) ** 2, 0))
        slices.append(Manifold.extrude(off(inner, -inset) if inset > 1e-4 else inner, 0.2).translate((0, 0, z)))
        z += 0.2
    slices.append(Manifold.extrude(inner, p["h"] + 1 - z).translate((0, 0, z)))
    body = body - Manifold.batch_boolean(slices, OpType.Add)
    div_cs = CrossSection.square((p["side"], p["div_w"]), center=True).translate((0, p["div_y"])) ^ off(inner, 0.5)
    body = body + profiled_extrude(div_cs, p["div_top"], top_round=p["div_w"] / 2 - 0.05)
    body = body + wall_text(p)
    body = brand_mark(body, p["mark_cap"])
    parts = body.decompose()
    return max(parts, key=lambda m: m.volume())


def keep_out_clearance(p=P):
    """Distance from the keep-out corner to the front-left cut, tray centered on the plate."""
    x0 = (BED - p["side"]) / 2
    return (x0 + x0 + p["cut"] - KEEP_OUT[0] - KEEP_OUT[1]) / math.sqrt(2)


def _studio(stl: Path, out: Path, at):
    """Slice in stock Bambu Studio with the part's front-left bounding corner at `at`.
    bambu_slice's own --at check works on the bounding box, which is the thing under test
    here, so the placement is passed straight through."""
    import trimesh
    import bambu_slice as bs
    lo = trimesh.load(stl, force="mesh").bounds[0]
    bs.place_at = lambda groups, _at: [(at[0] - lo[0], at[1] - lo[1], -lo[2])]
    return bs.slice_parts([[(stl, "#2B5FA8")]], out, at=at, log=print)


def zone_test(outdir: Path):
    import trimesh
    from shapely.geometry import Polygon, box
    cases = {
        "box_250x252_centered": (box(0, 0, 250, 252), (3, 2)),
        "box_with_notch_centered": (box(0, 0, 250, 252).difference(box(-1, -1, 20, 31)), (3, 2)),
        "box_236x252_half_mm_clear": (box(0, 0, 236, 252), (18.5, 2)),
        "corners_cut_42_centered": (Polygon([(42, 0), (208, 0), (250, 42), (250, 210), (208, 252), (42, 252),
                                             (0, 210), (0, 42)]), (3, 2)),
    }
    for name, (poly, at) in cases.items():
        stl = outdir / f"proxy_{name}.stl"
        trimesh.creation.extrude_polygon(poly, 1.0).export(stl)
        try:
            _studio(stl, outdir / f"proxy_{name}.gcode.3mf", at)
            print(f"{name}: SLICED")
        except Exception as e:
            line = [l for l in str(e).splitlines() if "exclusion" in l] or str(e).splitlines()[-1:]
            print(f"{name}: REFUSED ({line[0].split('] ')[-1]})")


if __name__ == "__main__":
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)
    if "--zone-test" in sys.argv:
        zone_test(outdir)
        sys.exit(0)
    stl = outdir / "yahtzee_dice_tray_v4.stl"
    if "--studio" in sys.argv:
        s = _studio(stl, outdir / "yahtzee_dice_tray_v4_stock_studio.gcode.3mf", ((BED - 250) / 2, (BED - 252) / 2))
        print({k: s.get(k) for k in ("layers", "support_lines", "print_time", "filament_g", "process", "filament")})
        sys.exit(0)
    t = save(tray(), stl)
    print(stl.name, "size", [round(float(x), 2) for x in t.extents], "volume cm3", round(t.volume / 1000, 1),
          "keep-out clearance mm", round(keep_out_clearance(), 2))
