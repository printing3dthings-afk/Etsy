#!/usr/bin/env python3
"""Spin Plate v2: the hand calculations the mechanism handbook asks for (section 7, step 3).

    python3 budget.py

Scott, Dec 14 2026 (via Benson's brief): remake the Spin Plate with 6 mm BBs as the bearing, snapped
together so it stays one piece with the BBs captive. v1 was a sliding V-track and would not spin.
"""
import math
import sys
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
from mechanism_budget import PROCESS, engagement, stack  # noqa: E402

BALL = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
V_HALF_ANGLE = 45.0             # race flanks, degrees from vertical
D = dict(groove_depth=2.4, ring_t=1.2, ring_w=2.35, groove_h=1.6, groove_d=1.0, ring_side_clear=0.05,
         flange_over=0.8, wall_clear=0.7, lift_play=0.7)
fails = 0
SIZES = (("small 100 mm", 47.1, 48), ("medium 150 mm", 72.4, 75), ("large 225 mm", 109.6, 114))
print(f"BB size checked: {BALL} mm\n")


def line(ok, text):
    global fails
    fails += 0 if ok else 1
    print(("PASS  " if ok else "FAIL  ") + text)


def balls(pitch_r, n):
    step = 2 * math.asin(BALL / 2 / pitch_r)
    slack = (2 * math.pi - n * step) * pitch_r
    return slack


print("1. Balls round the race (full complement, no cage)")
for name, rb, n in SIZES:
    s = balls(rb, n)
    line(0.5 * BALL <= s <= 2.0 * BALL, f"{name}: pitch radius {rb} mm, {n} balls, {s:.1f} mm of slack in total "
         f"(wanted: between half a ball and two balls)")

print("\n2. Ball seat in a 90-degree V (flanks 45 degrees)")
r = BALL / 2
centre_above_apex = r / math.sin(math.radians(V_HALF_ANGLE))
contact_below_centre = r * math.cos(math.radians(V_HALF_ANGLE))
half_w = D["groove_depth"] + 0.25                  # groove half-width at the surface (0.5 mm flat bottom)
centre_above_surface = centre_above_apex - half_w  # virtual apex is half_w below the surface
contact_below_surface = contact_below_centre - centre_above_surface
line(0.4 <= contact_below_surface <= D["groove_depth"] - 0.4,
     f"ball touches each flank {contact_below_surface:.2f} mm below the surface (groove is {D['groove_depth']} deep): "
     f"on the flank, clear of both its edges")
gap = 2 * centre_above_surface
print(f"      base top to plate underside: {gap:.2f} mm; ball centre {centre_above_surface:.2f} mm above each surface")
line(D["lift_play"] < D["groove_depth"] - 0.5, f"plate can lift {D['lift_play']} mm before the snap ring stops it; a ball needs "
     f"about {2 * D['groove_depth']:.1f} mm of extra room to leave both grooves: BBs stay captive")

print("\n3. Snap ring (flat split ring, printed flat, bends in its own plane)")
for name, rb, n in SIZES:
    rm = round((rb + 3.6 + (rb + 6.1 - 0.05)) / 2, 2)   # ring inner radius Rb+3.6, groove radius Rb+6.1 (build_coupon.dims)
    squeeze = D["groove_d"] - D["ring_side_clear"] + 0.1        # radial squeeze to pass the lip
    eps = (D["ring_w"] / 2) * abs(1 / (rm - squeeze) - 1 / rm)
    gap_needed = 2 * math.pi * squeeze
    line(eps <= 0.008, f"{name}: mean radius {rm} mm squeezed {squeeze:.2f} mm: strain {100 * eps:.2f} % "
         f"(repeated-use limit for PLA 0.8 %); the split must be at least {gap_needed:.1f} mm wide (designed 8.0)")

print("\n4. Engagements (rule: at least 3 x RSS and deeper than the worst case)")
seat = ("plate position on the balls (two grooves)", math.hypot(PROCESS["xy_wall"], PROCESS["xy_wall"]))
e1 = engagement(D["groove_d"] - D["ring_side_clear"],
                [("ring outer radius", PROCESS["xy_wall"]), ("groove radius, cut in an upright wall", PROCESS["overhang_lip"])])
line(e1["ok"], f"ring in its groove: {e1['depth']:.2f} mm overlap vs 3 x RSS {3 * e1['rss']:.2f} and worst case {e1['worst_case']:.2f}")
e2 = engagement(D["flange_over"], [("ring inner radius", PROCESS["xy_wall"]), ("flange outer radius", PROCESS["xy_wall"]), seat])
line(e2["ok"], f"ring over the plate's flange: {e2['depth']:.2f} mm overlap vs 3 x RSS {3 * e2['rss']:.2f} and worst case {e2['worst_case']:.2f}")

print("\n5. Running clearances (rule: 0.3 mm open gap plus the worst case of what could close it)")
for name, gap_, items in (
        ("flange to base wall", D["wall_clear"], [("flange radius", PROCESS["xy_wall"]), ("wall radius", PROCESS["xy_wall"]), seat]),
        ("ring to the plate's upper edge", 0.7, [("ring inner radius", PROCESS["xy_wall"]), ("plate radius", PROCESS["xy_wall"]), seat]),
        ("ring above the flange (lift play)", D["lift_play"], [("ring thickness", PROCESS["z_step"]), ("groove floor height", PROCESS["z_step"]),
                                                               ("flange height", PROCESS["z_step"])])):
    s = stack(items)
    need = PROCESS["gap_min"] + s["worst_case"]
    line(gap_ >= need - 1e-9, f"{name}: {gap_:.2f} mm vs {need:.2f} needed (0.30 + worst case {s['worst_case']:.2f})")

print("\n6. Load")
for name, rb, n in SIZES:
    print(f"      {name}: 2 kg on the plate is {2 * 9.81 / n:.2f} N per ball (rolling contact on PLA flanks; wear is unproven)")

print("\n7. Top plate bending (the top rests on the BBs only round its rim)")
# simply supported circular plate, point load at the centre (Roark): w = P a^2 (3+v) / (16 pi D (1+v)).
# Printed top counted as two 0.8 mm solid skins 7.5 mm apart, infill ignored (conservative); PLA E 3500 MPa, v 0.35.
E_PLA, NU, T, SKIN = 3500.0, 0.35, 7.5, 0.8
I_skins = 2 * (SKIN ** 3 / 12 + SKIN * ((T - SKIN) / 2) ** 2)
Dflex = E_PLA * I_skins / (1 - NU ** 2)
for name, rb, n in SIZES:
    for kg in (2, 5):
        w = kg * 9.81 * rb ** 2 * (3 + NU) / (16 * math.pi * Dflex * (1 + NU))
        line(w < 3.19 - 1.0, f"{name}: {kg} kg on the centre bends the top {w:.2f} mm (gap to the base is 3.19 mm)")

print("\nNot calculated: how long it spins. Ring side clearance 0.05 mm = ring 2 (B, snug), Scott's pick from the coupon print, Dec 16.")
print(f"\n{'ALL PASS' if not fails else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
