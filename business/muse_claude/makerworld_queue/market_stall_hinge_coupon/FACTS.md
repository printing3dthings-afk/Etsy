# Facts: Market Stall hinge coupon (2026-12-18 18:44 ET, Claude)

| Claim | Source |
|---|---|
| Three print-in-place hinges on one plate, cone gaps 0.35 / 0.45 / 0.55 mm, marked by 1 / 2 / 3 dots | `stall_hinge_coupon.scad` (design branch, `openscad_models/christmas_village/accessories/market_stall/`) |
| 88 x 32 x 8 mm | the exported STL's bounds |
| 28 min 59 s, 8.3 g, 40 layers, 0 support lines | Bambu Studio 2.9.2 slice for the P1S 0.4 nozzle, 0.20 Standard, PLA, Dec 18 (`checks/slice_coupon.txt`) |
| No supports needed | product gate: 0 support moves, 0 overhang perimeters (`checks/gate_coupon.txt`, PASSED Dec 18) |
| Nothing fuses and nothing is lost in the slice | print fidelity: 0 dropped, 0 filled, 0 flagged (`checks/fidelity_coupon.txt`, Dec 18) |
| Each hinge folds 0 to 180 degrees without the panels touching | `check_coupon.py`: B clears A at every 10 degrees, closest 0.35 mm (Dec 18) |
| OBC raised 0.6 mm on each plain panel | the scad's `mark()`; the shop's own vector at 20 mm wide |
| It is the Fold Stand v4 hinge with a larger cone (2.7 mm) | `ENGINEERING.md`, sections 2 and 3 |

**Not claimed:** that any of the three gaps turns freely or holds. That is what the print is for. Nothing here has been printed; every picture is a render.
**History:** built Dec 2 to 3 for Scott's Dec 2 pick (Fold-Flat Market Stall, form 1, the Awning Stall). Marked READY on Dec 3 in `threads/2026-11-18_ready-for-makerworld.md`, but it never got a queue folder and is not in the upload ledger, so Scott has not been able to print it. Queued properly on Dec 18, with the OBC mark added and every check re-run.
