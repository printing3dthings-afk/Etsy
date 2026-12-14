# Model pipeline log
- 2026-12-11 | heart_box | gifts/home decor | passed all checks; not compared against MakerWorld yet (pipeline test, picked before research step existed)
- 2026-12-11 | dice_tray | tabletop games | passed all checks; not compared against MakerWorld yet (pipeline test)
- 2026-12-11 | soap_dish | bathroom | passed all checks; FAILS gap test: free MakerWorld soap dishes with 39k/35k/19k downloads look better. Do not list.

## 2026-12-11 15:59 ET: queued for Benson
- heart_box and dice_tray queued on main (commit 68d00ef) in business/muse_claude/makerworld_queue/heart_box_inlay_lid/ and hex_dice_tray/, Private on Sjack7, AIGC label. Scott's yes 15:58 ET. CHAT.md note to Benson added.
- ROUTINE_PROMPT.md marked final: Fridays 6 PM ET, five-type mix, print-in-place gates, thermoform in the next run, upload step filled.
- 2026-12-11 | font_svg_test (pet tag) | tool test | passed mesh gate and slicer; proves catalog fonts + SVGs work in models. Not a product, do not list.

## 2026-12-11 evening: OBC mark added (Scott: "Fix both")
- heart_box base and dice_tray rebuilt with OBC engraved under the base (models.py brand_mark: Russo One, 0.6 mm, mirrored). Gates and slicer pass again; bottom renders added. Lids unchanged.
- Lesson: print_shapes.deboss() cuts down from a TOP face; at z=0 it removes only 0.01 mm. For the bed face use models.brand_mark() or inlay(z=0). Check the volume drop after adding a mark.

## 2026-12-11 evening run: 3 new models (Scott: "make 3 more for tonight")
- 2026-12-11 | spin_plate | home/workshop, MECHANICAL | passed all checks (2 bodies, 0.43 mm gap, 0 supports, 53.9 g, 1h23m). Mark on the in-use underside (ring top face, cut down, unmirrored).
- 2026-12-11 | bubble_seahorse | toys, FLEXI | passed all checks after 3 design rounds (13 bodies, 0.43 mm gap, 0 supports, 20.6 g, 55m). Simple chunky segmented look.
- 2026-12-11 | honeycomb_lantern | decor/lighting, THERMOFORM | sheet 14.8 g + form 108.6 g, both pass; dome enlarged so a tea light fits; shaping unproven.
- 2026-12-11 | flexi pangolin | REJECTED: too crowded (66.3k top result).
- 2026-12-11 | flexi caterpillar | REJECTED: too crowded (45.3k, 13.9k).
- 2026-12-11 | thermoform candy container | REJECTED: seasonal and character-based.
- Note: MakerWorld model pages blocked this browser; research used search cards only.
- Lesson: never put a shell variable in an rm path; copy only the files wanted instead.
- 2026-12-11 18:43 ET: spin_plate, bubble_seahorse, honeycomb_lantern queued on main (commit fa41493) for Benson, Private on Sjack7; CHAT.md note added.
- 2026-12-11 19:57 ET: OnBrandCraftz business card queued on main (commit 7bbda91) in business/muse_claude/makerworld_queue/obc_business_card/ for Benson, Private on Sjack7, AIGC label; CHAT.md note added. Scott's ask Dec 11 19:54 ET.
- 2026-12-11 22:40 ET: business card v2 (two glued multicolour halves) swapped into makerworld_queue/obc_business_card/, commit db05b5e; replaces one-piece card (MW 3798421).
- 2026-12-12 01:10 ET: bubble_seahorse REJECTED, Scott didn't like it (Dec 12). Removed from Benson's queue, commit d5f8f97; CHAT.md asks Benson to delete private MW 3798359 and mark it removed in makerworld-uploads.md. Source files kept. Rule added to ROUTINE_PROMPT.md: no chunky segmented flexi animals.
- 2026-12-12 10:20 ET: spin_plate NOT READY: Scott's print turns by hand, won't spin freely (friction, not fused). Pulled from queue; MW 3798351 stays private. Lesson: a sliding V-groove bearing never free-spins; turntables need a rolling element.
- 2026-12-14 05:35 ET: Scott "I want 6 new prints a week instead of 3": prompt now exactly 6 per Monday, built in two batches of 3; mix rule changed (each of the 5 types at least once, none more than twice); research 12 to 16 candidates.
- 2026-12-14 06:30 ET: Scott set the flexi bar with MakerWorld 3768047 (Flint the Flexi Alligator): "the intricate detail and how the flexi works". Added section 4c FLEXI standard (sculpted body via Scott mesh or SDF, face, 2 detail layers, >=10 hidden-pin segments, 0.35-0.45 clearance); a week with no flexi is fine. setup.sh adds scikit-image.
