#!/usr/bin/env python3
"""Put several finished ornaments (and/or the coupon) on ONE print plate.
The AMS swaps colour once per colour per layer for the whole plate, so 3 ornaments on one plate
cost the same ~10 swaps (~17 min, ~4.5 g) as one ornament. Use this for gift batches.
    python3 make_plate.py OUT_multicolour.3mf DIR/SLUG [DIR/SLUG ...]
DIR/SLUG is what family_ornament.py wrote (DIR/SLUG_white.stl etc.). Also writes OUT_one_colour.stl
laid out the same way for the time check."""
import sys
from pathlib import Path
import trimesh
sys.path.insert(0, "/mnt/project-files/model_pipeline/tools")
from bambu_slice import build_bambu_3mf
COL = {"white": "#FFFFFF", "red": "#C8102E", "skin": "#E8B996", "navy": "#0C2340"}
out = Path(sys.argv[1])
groups = [[(Path(f"{s}_{c}.stl"), COL[c]) for c in COL] for s in sys.argv[2:]]
build_bambu_3mf(groups, out)
# one-colour copy side by side (for virtual_printer timing), 6 mm apart
x, ms = 0.0, []
for s in sys.argv[2:]:
    m = trimesh.load(f"{s}_one_colour.stl", force="mesh", process=False)
    b = m.bounds
    m.apply_translation((x - b[0][0], -b[0][1], 0)); x += (b[1][0] - b[0][0]) + 6.0
    ms.append(m)
one = out.with_name(out.name.replace("_multicolour.3mf", "_one_colour.stl"))
trimesh.util.concatenate(ms).export(one)
print(out, one, f"row length {x - 6:.1f} mm")
