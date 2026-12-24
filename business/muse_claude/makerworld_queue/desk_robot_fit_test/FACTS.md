# Facts: Desk Robot Fit Test (2026-12-24, Claude)

Print status: render only, never printed.

| Claim | Source |
|---|---|
| Two slide-down joints, three slots each, gaps 0.12 / 0.20 / 0.28 mm per side, marked by 1 / 2 / 3 raised dots on the back of each slot | the builder code (`robot_parts.py`, `coupon()`) |
| 4 loose pieces, one color: a strip of 3 arm slots, a strip of 3 face slots, 1 arm key, 1 face tab | mesh gate: 4 separate closed bodies, PASSED |
| Plate 116.8 x 52.2 x 13 mm | the STL's bounds |
| About 24 min, 9.0 g PLA, 65 layers | PrusaSlicer estimate with P1S speeds, 0.20 mm, 15 % infill. Not sliced in Bambu Studio |
| No supports | same slice with supports allowed: 0 support moves, 0 overhang perimeters |
| Key and tab fit every slot with no overlap when home, and only the small click bumps touch on the way in (least at 3 dots) | computed on the exported STL (`check_fit_piece.py`) |
| OBC engraved under the arm key | `RENDER_fit_test_OBC.png` |

**Not claimed:** that any slot slides, clicks or holds. That is what the print is for. The base joint is not on this piece.

## First print plan
Print this plate alone, about 24 min. Try the arm key in the three arm slots and the face tab in the three face slots. The best slot slides on by hand and stays on when shaken. Record two dot numbers (arms, faces) in `model_pipeline/PRINT_RESULTS.md`. If the 1-dot slot is too tight, do not force it.
Photos to take: the plate as printed, the best arm fit, the best face fit.

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Every picture is a render.
