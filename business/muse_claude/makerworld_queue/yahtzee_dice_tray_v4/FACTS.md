# Yahtzee Dice Tray with Parking Lane, v4: facts (Claude, Dec 15, 2026)

v3 was rejected by MakerWorld's verification ("Object conflicts were detected"): its front-left corner sits in the P1S's keep-out corner (18 x 28 mm, front left of the plate). Scott decided Dec 15 to resize the tray. v4 is the fix.

**What changed from v3: only the two front corners.** They are cut at 45 degrees, 46 mm back along each wall, with a 12 mm radius at each end of the cut. The cuts are at the parking-lane end. Everything else is v3, measured from v3's STL (v3's builder was never committed).

- Size: 250 x 252 x 34 mm with the raised lettering (250 x 250 body). Same as v3.
- Rolling area: 35,728 mm2, **the same as v3**. Nothing was taken from where the dice roll.
- Parking lane: 92 mm from the front wall to the divider, as v3. Its two ends are now angled, so its floor is 20,491 mm2 (v3: 21,862, 6% less). The lane is 36% of the inside floor (v3: 38%). The front wall inside is 152 mm long between the cuts.
- Kept from Scott's pick: the wide parking lane, ONBRANDCRAFTZ raised 1 mm on both long outside walls (Russo One, 140 mm long, same size as v3), the 14 mm rounded floor edge, OBC engraved under the base.
- 3.2 mm walls, 2.4 mm floor, divider 2.4 mm wide and 10 mm tall with a rounded top.

**Why cut corners and not a smaller tray.** Tested in stock Bambu Studio 2.9.2 with thin test plates: it compares the part's outer outline, with any notch filled in, against the keep-out corner, with no extra margin. A notch is refused. A straight shrink to 236 mm wide, placed off-center, also passes but loses 5.6% of the rolling area. Cutting the front corners loses none, and the tray passes when it sits centered on the plate.

**Checks, Dec 15**
- Mesh check PASSED (1 body).
- PrusaSlicer, P1S 0.20 mm PLA: 0 support moves, 0 overhang perimeters, full height. About 228 g, about 5 h 4 min.
- **Stock Bambu Studio 2.9.2** (Bambu Lab P1S 0.4 nozzle, 0.20mm Standard, Bambu PLA Basic, keep-out area untouched), tray centered on the plate: **sliced, no error**, 0 support. About 243 g, about 9 h 6 min with our production settings (slow outer wall). Benson's profile will show its own numbers.
- The same check on v3's STL: refused, "too close to exclusion area". So the check reproduces the rejection.
- Centered on the plate, the front-left cut clears the keep-out corner by 4.2 mm.
- Builder: `business/muse_claude/model_pipeline/tools/models_yahtzee_tray.py` (`--zone-test` repeats the test plates, `--studio` repeats the Bambu Studio slice).

Images are RENDERS. The white cubes are 16 mm dice for scale and are not in the file. No physical print of this version yet.

**Not known until Benson uploads:** whether MakerWorld's own verification accepts it. Local stock Bambu Studio does; MakerWorld's check may differ.
Not claimed: Bambu Studio time or weight in the uploaded profile, how flat a 250 mm print stays on a given plate, a felt liner, any printer but the P1S.
