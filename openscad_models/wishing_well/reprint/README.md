# Windlass test: the remaining 5 parts (2026-12-06)

Scott printed `../windlass_test.gcode.3mf` on Dec 6. Three parts came through: the stand, the crank post (the
one with the arm and pin) and the bucket. His words: "The other parts didn't stick to the plate and
spaghetti." This plate prints only what's left, and does more to keep it stuck down.

**File:** `windlass_remaining5.gcode.3mf`. It's Bambu Studio's own slice for the P1S: PLA Matte, 0.2 mm layers,
Textured PEI plate, supports off.

**Time and filament:** 32 min 58 s, 9.5 g.

**On the plate:**
- the axle;
- the crank wheel (24 teeth);
- the pawl;
- far post 1 (0.40 notch);
- far post 3 (0.70 notch).

The parts are the same files as the first test, which passed the gates on Nov 15. Nothing in the model
changed; only the plate and how it sticks did.

**Changes from the first plate:**
- **A brim on every part.** It's 8 mm round the axle, which stands 37 mm tall on a foot about 6 mm across,
  and 5 mm round the rest. The first plate used Bambu's automatic brim.
- **The brim sits 0.15 mm off each part**, so it peels away cleanly. Peel it off the wheel's teeth and the
  posts' notches before testing: those edges are what the test measures.
- **The first layer prints at 30 mm/s**, down from Bambu's default.
- **Checked in the G-code itself:**
  - the first layer's footprint is about 20.5 mm across at the axle;
  - the P1S printer profile is the one used;
  - the bed is 55 °C. That's Bambu's PLA Matte default: the slicer tool can't change the filament's bed
    temperature.

**Before printing:** wash the plate with dish soap and warm water, then rinse and dry. Don't touch the print
area. Finger oil is the most common reason PLA lets go of a textured plate, and here even the wheel and
posts came loose, though they have plenty of contact.

**Scott's photo of what came through:** `../real/windlass_first_print_survivors_2026-12-06_REAL.jpg`.

**Viewer:** job `wishing_well_windlass_remaining5`, still `data/plate_stills/wishing_well_windlass_remaining5.jpg`.
