#!/usr/bin/env python3
"""Hand calculations for the Fold-Flat Market Stall (2026-12-02), before any model.

    python3 stall_calc.py

Handbook section 7, step 3 (data/knowledge_base/mechanism_engineering_handbook.md): every
joint's engagement against its tolerance stack, every gap against the smallest gap that stays
open, and what holds the stall up. Numbers in mm. The hinge copies the Fold Stand v4 prop hinge
Scott printed and passed ("It works well", 2026-11-14): cones 2.0 mm radius, half-angle 50,
0.45 normal gap, 0.4 side gap. Its cone grows from 2.0 to 2.7 (see CONE_R).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "tools"))
from mechanism_budget import PROCESS, engagement, stack  # noqa: E402

# The Fold Stand's 2.0 mm cone failed this check here (ratio 1.6-2.3 against the 3x rule): the
# stall's knuckles carry more error than the prop's, so the cone grows to 2.7 in a 4.0 knuckle
# (the Fold Stand's own R_HINGE). Same half-angle, so its underside still prints at 40 off vertical.
CONE_R, CONE_A = 2.7, 50.0
SIDE_GAP = 0.40                  # ear face to tab end, along the axis (Fold Stand: SLOT_W = PROP_W + 0.8)
CONE_GAPS = (0.35, 0.45, 0.55)   # the coupon's three variants; 0.45 is the tested one
RADIAL_GAP = 0.50                # a knuckle's sweep to the other panel's cut-back
KNUCKLE_R = 4.0                  # the knuckle round the axis
PANEL_W = 36.0                   # the shortest hinged edge (the side walls' foot)
WALL_H = 56.0                    # the back wall
GROOVE_D = 2.5                   # how far a side wall's top sits up in the awning's groove
GROOVE_W = 3.0 + 2 * 0.3         # 3 mm wall, 0.3 each side

ok_all = True


def line(name, ok, text):
    global ok_all
    ok_all &= ok
    print(f"{'ok  ' if ok else 'FAIL'}  {name}: {text}")


h = CONE_R / math.tan(math.radians(CONE_A))
print(f"cone: r {CONE_R}, half-angle {CONE_A}, height {h:.2f}\n")

# 1. Can a tab come off its ears? To clear one cone it must move along the axis by the cone's
# height less the gap the far side allows; the far cone stops it after the side gap.
for g in CONE_GAPS:
    axial_free = SIDE_GAP + g / math.sin(math.radians(CONE_A))   # play along the axis before the far cone bites
    needed = h                                                     # to clear the near cone entirely
    items = [("cone height, a horizontal feature", PROCESS["overhang_lip"]),
             ("socket, a horizontal hole", PROCESS["hole_horizontal"]),
             ("ear face position", PROCESS["xy_wall"]), ("tab end position", PROCESS["xy_wall"])]
    e = engagement(needed - axial_free, items)
    line(f"tab retention, cone gap {g}", e["ok"],
         f"needs {needed:.2f} along the axis to clear a cone, has {axial_free:.2f} of play: "
         f"{e['depth']:.2f} engaged vs RSS {e['rss']:.2f} (ratio {e['ratio']:.1f}), worst {e['worst_case']:.2f}")

# 2. Gaps that must stay open, so the print-in-place hinge isn't fused.
for g in CONE_GAPS:
    line(f"cone gap {g}", g >= PROCESS["gap_min"], f"vs the smallest gap that stays open, {PROCESS['gap_min']}")
line("side gap", SIDE_GAP >= PROCESS["gap_min"], f"{SIDE_GAP} vs {PROCESS['gap_min']}")
line("radial gap", RADIAL_GAP >= PROCESS["gap_min"] + PROCESS["xy_wall"],
     f"{RADIAL_GAP} vs {PROCESS['gap_min']} + a wall's error {PROCESS['xy_wall']}")

# 3. Wobble: the cones' gap lets a standing wall lean. Two hinges PANEL_W apart, each with
# radial play ~ the cone gap, tilt the wall by about 2 g / PANEL_W; its top moves that x height.
for g in CONE_GAPS:
    tilt = 2 * g / PANEL_W
    print(f"      wobble, cone gap {g}: {math.degrees(tilt):.1f} deg, {tilt * WALL_H:.2f} at the top of a {WALL_H:.0f} wall")

# 4. The awning's lock: each side wall's top sits GROOVE_D up in a groove on the awning's
# underside, so the awning stops the walls falling either way. Stack on that depth: the wall's
# height (layers), the awning's hinge play (cone gap), the groove's floor, the wall's top.
g = 0.45
items = [("wall top, layer quantised", PROCESS["z_step"]), ("groove floor, layer quantised", PROCESS["z_step"]),
         ("awning hinge play", g), ("wall hinge play", g)]
e = engagement(GROOVE_D, items)
line("awning groove depth", e["ok"],
     f"{GROOVE_D} deep vs RSS {e['rss']:.2f} (ratio {e['ratio']:.1f}), worst {e['worst_case']:.2f}; needs >= {e['min_depth']:.2f}")
mouth = 3.0 + 2 * (2 * g / PANEL_W * WALL_H + 0.3)
print(f"      groove mouth: the wobble above means the groove opens to {mouth:.1f} wide at its mouth "
      f"(a 45 deg lead-in) and narrows to {GROOVE_W:.1f}")

print("\nwhat holds it up: the awning's weight in its grooves (no spring, no snap), so a push down on the awning"
      "\nor sideways on a wall is carried by plastic in compression. A push UP on the awning lifts it out: by design,"
      "\nthat is how it folds.")
print("\nALL OK" if ok_all else "\nSOMETHING FAILS: change the design before modelling")
sys.exit(0 if ok_all else 1)
