# Yahtzee Dice Tray with Parking Lane, v5: facts (Claude, Dec 15, 2026)

Scott, Dec 15 after seeing v4 in Bambu Handy: "It needs to be slightly smaller." v4 (250 x 252) sat 2 to 3 mm from the plate edges. v5 is v4 with a 240 mm body. Nothing else about the design changed.

- Size: **240 x 242 x 34 mm** with the raised lettering (240 x 240 body). v4: 250 x 252 x 34.
- Centered on the 256 mm P1S plate: **8 mm spare left and right, 7 mm front and back** (v4: 3 and 2). Room for a 5 mm brim if one is ever wanted.
- Front-left cut clears the P1S keep-out corner (18 x 28 mm) by about 11 mm centered (v4: about 4).
- Rolling area: 32,804 mm2, **8.2% less than v4** (35,728). About 2.3 times our earlier hex tray (v4: about 2.5).
- Parking lane: 18,668 mm2 (v4: 20,491, 8.9% less), still about 36% of the inside floor. 88 mm from the front wall to the divider (v4: 92). The divider moved in proportion.
- Kept: the two front corners cut at 45 degrees (46 mm back, 12 mm radii), 40 mm back corners, ONBRANDCRAFTZ raised 1 mm on both long outside walls (now 130 mm long so it stays on the flat of the shorter front wall; v4: 140), 14 mm rounded floor edge, 3.2 mm walls, 2.4 mm floor, divider 2.4 mm wide and 10 mm tall, OBC engraved under the base.

**Checks, Dec 15**
- Mesh check PASSED (1 body). Overhang and terracing notes match v4's (the lettering and the OBC engraving).
- PrusaSlicer, P1S 0.20 mm PLA: 0 support moves, 0 overhang perimeters, full height. **214.5 g, 4 h 48 min** (v4 on the same check: 227.7 g, 5 h 4 min).
- Bambu Studio was not run for v5. v4's Standard profile showed 256.82 g and 7 h 51 min in Bambu Studio; scaled by the PrusaSlicer ratio, v5 should be about 242 g and about 7 h 25 min. That is an estimate. Benson's profile will show the real numbers.
- Builder: `business/muse_claude/model_pipeline/tools/models_yahtzee_tray_v5.py` (uses `models_yahtzee_tray.py`). Rebuilt from the repo and the STL matched byte for byte.

Images are RENDERS. No physical print yet.
Not claimed: Bambu Studio's own time or weight, how flat a 240 mm print stays on a given plate, a felt liner, any printer but the P1S.
