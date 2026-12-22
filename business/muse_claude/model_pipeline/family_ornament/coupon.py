#!/usr/bin/env python3
"""Family ornament test coupon (coupon first, ROUTINE_PROMPT 4f; Scott's standing quality rule).

One small face-down plate, same 4 colours, same 0.6 mm colour depth and same faces as the ornament,
so one ~20 min print answers the two open questions before any family is printed:
  1. Smallest name that reads: navy names on white at 2.6 / 3.0 / 3.4 / 3.8 mm caps (label at left).
     The generator's floor is 3.4 mm (2-line strokes); 2.6 and 3.0 test whether it can go lower.
  2. Faces at ornament size: one grown-up (glasses, beard) and one kid, eyes with 1.0 mm highlights,
     cheeks, smile, cap with name; plus white-on-red banner text at 3.8 mm.
    python3 coupon.py OUTDIR
"""
import sys
from pathlib import Path
import family_ornament as F
from shapely.geometry import box as sbox

def build():
    cv = F.Canvas()
    # faces (right side)
    F.figure(cv, 55.0, 1.0, F.R_ADULT, {"name": "OWEN", "role": "adult", "beard": "dark", "glasses": True},
             F.NAME_FONT, 3.4, 1, "navy", F.base_cuff(F.R_ADULT), ybot=-12.0)
    F.figure(cv, 77.5, -1.0, F.R_KID, {"name": "MIA", "role": "kid", "hair": "long"},
             F.NAME_FONT, 3.4, -1, "red", F.base_cuff(F.R_KID), ybot=-12.0)
    # text ladder (left side): label at 3.8 mm, sample name at the test size
    y = 24.0
    for cap in (3.8, 3.4, 3.0, 2.6):
        lab = F.centred(F.text_geom(f"{cap}", F.NAME_FONT, 3.8), 4.0, y)
        cv.paint(lab, "navy", outline=False)
        name = F.text_geom("ELIZABETH", F.NAME_FONT, cap)
        x0, y0, x1, y1 = name.bounds
        cv.paint(F.centred(name, 12.0 + (x1 - x0) / 2, y), "navy", outline=False)
        y -= 7.5
    # banner sample: white letters in red
    ban = F.rrect(-2.0, -12.0, 32.0, -3.0, 2.0)
    cv.paint(ban, "red")
    cv.paint(F.centred(F.text_geom("THE SMITHS", F.BANNER_FONT, 3.8, 0.08), 15.0, -7.5), "white", outline=False)
    keep = sbox(-20, -13.0, 200, 200)       # trim the sweaters to a short bust
    for c in F.SLOT:
        cv.reg[c] = cv.reg[c].intersection(keep)
    for c in ("red", "skin", "navy"):
        g = cv.reg[c].buffer(-0.3, 8).buffer(0.3, 8)
        cv.reg[c] = g.intersection(cv.reg[c].buffer(0.01))
    content = cv.all()
    x0, y0, x1, y1 = content.bounds
    sil = F.rrect(x0 - 3.0, y0 - 3.0, x1 + 3.0, y1 + 3.0, 3.0)
    for c in ("red", "skin", "navy"):
        cv.reg[c] = cv.reg[c].intersection(sil.buffer(-1.5))
    return cv, sil, {"size_mm": [round(x1 - x0 + 6, 1), round(y1 - y0 + 6, 1), F.T]}

if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    F.T = 2.0   # thinner than the ornament (3.4) to keep the coupon near 30 min with colour; the face layers are the same
    cv, sil, lay = build()
    sol = F.solids(cv, sil, lay)
    files = {}
    for c, m in sol.items():
        t = F.to_trimesh(m); assert t.is_watertight, c
        files[c] = out / f"family_ornament_coupon_{c}.stl"; t.export(files[c])
    one = sol["white"]
    for c in ("red", "skin", "navy"):
        one = F._ev(one + sol[c])
    F.to_trimesh(one).export(out / "family_ornament_coupon_one_colour.stl")
    from bambu_slice import build_bambu_3mf
    build_bambu_3mf([[(files[c], F.COL[c]) for c in F.SLOT]], out / "family_ornament_coupon_multicolour.3mf")
    F.preview(cv, sil, out / "PREVIEW_family_ornament_coupon_front.png")
    print(lay, {c: round(F.to_trimesh(m).volume, 1) for c, m in sol.items()}, round(F.to_trimesh(one).volume, 1))
