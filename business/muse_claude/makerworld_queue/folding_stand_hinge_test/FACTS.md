# Facts: Folding stand hinge test (2026-12-26, Claude)

| Claim | Source |
|---|---|
| Three print-in-place bodies (frame, kickstand, shelf), 72 x 63.8 x 5.2 mm | the exported STL's bounds; `source/coupon.py` |
| About 32 min, 16.1 g, 0 support moves | `virtual_printer.py` slice for the P1S, Dec 26 |
| Gaps between bodies at least 0.39 mm; 0.45 mm on the first two layers | `clearance_check.py` PASSED; `pip_check.py` PASSED, Dec 26 |
| Kickstand swings 0 to 34.5 degrees without hitting the frame except at the catches, then stops hard (1 degree past the stop overlaps the frame) | `source/swing.py`, `source/swing.json` |
| Shelf swings 0 to 90 degrees freely, then stops hard on two teeth | `source/swing.py`, `source/swing.json` |
| When open, nothing rises above the phone face | `source/swing.py` check: open kickstand max height 5.200 mm = face |
| Spring bars bend at most about 0.6% (shut catch 0.52%, shelf catch 0.63%, open click 0.48%); PLA yields near 3% | beam formula in the build notes: strain = 3 x bend x thickness / (2 x length squared) |
| Full-size stand (160 x 72 x 5.2 mm folded): the phone's weight pushes the kickstand into its stop in every tested case (small, large, large in a case; upright and on its side; with a 1 N tap) | `source/statics_v2.py`, `source/statics_v2.json` |
| Full-size stand: a push of at least 1.0 N at the phone's centre is needed to tip it (smallest case: small phone upright, 1.03 N) | `source/statics_v2.json` |
| The first concept (kickstand also forming the shelf) folded under the phone's own weight in every case, 28 to 105 N·mm with no tap | `source/statics2.py` |

**Not claimed:** that any catch clicks, holds or lasts 50 cycles. That is what the print is for. Nothing here has been printed; every picture is a render.
**Stop rule:** if the test print fails the same way twice, this design stops.
