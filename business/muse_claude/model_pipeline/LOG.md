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

## 2026-12-14 Monday run (first run at 6 a week), batch 1 of 2
- Research: web search only; MakerWorld, Printables and Etsy pages blocked this browser, so counts are from search-result text and mostly unlabelled. 15 candidates, written up in the run's research.md (scratch). Demand evidence is weak for every pick and each FACTS.md says so.
- 2026-12-14 | click_counter (Click Counter 0-99) | hobby tools, MECHANICAL | passed all checks (3 bodies, 0.40 mm gaps, 0 supports, 17.2 g, 37m). Two wheels in V sockets, sprung detent finger per wheel (strain 0.84 to 1.26 %). Movement unproven.
- 2026-12-14 | yarn_bowl (Knit Stitch Yarn Bowl) | knitting/crochet, USEFUL | passed all checks after 3 design rounds (0 supports, 79.7 g, 2h44m). Round 1 needed 213,366 support moves.
- 2026-12-14 | contour_island (Contour Island Map Tile) | art/maps, UNIQUE | passed all checks (0 supports, 68.5 g, 1h55m). Colour by filament change at 3, 5, 9, 12 mm; unproven.
- REJECTED at research: spirograph gear set (free parametric generators already do more), bag clip (very crowded, no gap), balancing bird (toys category used this month), self-watering planter, sleepy-animal planter, animal glasses stand (no gap), brush rinse cup (can't prove it won't leak), pot-rim animal (needs a sculpted character; kept for a later run).
- Lesson: a relief stitch cut through by a slot or hole is left hanging over the opening and gets supports. Stop the relief 1.6 mm short of every opening.
- Lesson: half-round rib sections sampled on a coarse grid make steps steeper than 45 degrees. Use a cosine-edged section and keep rib travel plus wall lean under about 40 degrees.
- Lesson: a slot in a curved wall at 50 degrees from flat still drew supports once stitches crossed it; 60 degrees with a plain border sliced clean.
- Tool fix: setup.sh now upgrades manifold3d (the container had 3.5.5, which lacks CrossSection.non_zero and the quality= argument; 4.0.0 works). models_wk3.py carries its own offset helper that accepts either argument name.
- 2026-12-14 19:10 ET: click_counter_0_99, knit_stitch_yarn_bowl and contour_island_map_tile queued on main for Benson, Private on Sjack7; CHAT.md note added.

## 2026-12-14 Monday run, batch 2 of 2 (5 models this week, not 6)
- 2026-12-14 | leaf_cookie_set (Leaf Cookie Cutter and Vein Stamp Set) | kitchen/baking, FUN | passed all checks as one plate (6 bodies, 0 supports, 43.6 g, 1h21m). Oak, ginkgo and a toothed leaf; each has a cutter and a vein stamp. A monstera was drawn twice and dropped (read as a tree).
- 2026-12-14 | vine_trellis (Leafy Arch Pot Trellis) | garden, USEFUL | passed all checks (0 supports, 21.0 g, 45m). First draft (one sine-wave vine) read as a ladder; redrawn as a stem with four branch pairs and eight veined leaves.
- 2026-12-14 | flexi creature | FLEXI | NOT BUILT: held back: flexi standard, point 1. Section 4c needs a sculpted (signed-distance) body with 10+ hidden-pin segments; that could not be built and proven in this run, and a plainer flexi is not allowed. A week without a flexi is allowed.
- 2026-12-14 | moon phase wall set | UNIQUE | REJECTED at the gap test: an invented crater relief would be plainer than the free NASA-data crater tile already on MakerWorld. So the sixth slot stays empty rather than take a plainer design.
- Type mix this week: MECHANICAL 1, USEFUL 2, UNIQUE 1, FUN 1, FLEXI 0.
- Lesson: round offsets at 96 segments made a 92 MB cookie set. Simplify every outline (0.03 mm) before extruding; the set is 5.8 MB.
- Lesson: a bevel built in 0.4 mm steps leaves 0.23 mm ledges and draws supports (6,354 moves). Build bevels one print layer (0.2 mm) per step.
- Lesson: a union can leave a zero-volume sliver that fails the body count. Keep the largest body of decompose() when a part is meant to be one piece.
- 2026-12-14 19:32 ET: leaf_cookie_cutter_stamp_set and leafy_arch_pot_trellis queued on main for Benson, Private on Sjack7; CHAT.md note added.

## 2026-12-16 fixes and Spin Plate v2
- 2026-12-16 | multicolour fixes | Click Counter (3 colours) and Contour Island (4 colours, Scott: "No do 4") profiles were one-colour; new 3MFs queued for Benson to replace the files in both profiles.
- 2026-12-16 | spin_plate_v2 (Spin Plate v2, BB Bearing Turntable) | MECHANICAL | Scott printed the coupon: "Ring 2 was best" (0.05 mm ring side gap). Full size: 100 mm top, 48 x 6 mm BBs, 2-nick snug ring plus a 1-nick spare. Fit check all pass, 0 overlap assembled, mesh check passed, 0 supports, 67 g, 1h33m (PrusaSlicer). Queued Private with assembly card and 3 one-colour plates.
- Lesson: four large parts don't fit one P1S plate with a prime tower. When each part is a single colour, give each colour its own plate: no swaps, no tower, and the profile still shows every colour.
- 2026-12-16 | spin_plate_v2 sizes | Scott: 3 sizes as profiles on one model, one near plate size. 100 / 150.6 / 225 mm tops, 48 / 75 / 114 plastic BBs, same groove and ring 2 fit (not scaled). All checks pass for 6.00 and 5.95 mm BBs; 225 mm top bends 0.4 mm under 5 kg. PrusaSlicer: 137 g 3 h, 285 g 6 h. Queued for Benson with step-by-step cards.
- Lesson: a full-plate round part fails bambu_slice's bounding-box checks at corners it never reaches; check it as a circle (make_3mf.py in the pack).
- 2026-12-17 | push audit | Scott (standing): "Make sure all of the prints you design get pushed so benson can get them up." Queued now: pangolin flexi joint test + full model (new folder pangolin_flexi_joint_test; test piece recut so the whole OBC fits) and the OBC tea-light stand file swap for 3794011 (3dfuel_glow_stand_obc_swap). Rule added to ROUTINE_PROMPT section 6 with a push check. Held back: soap dish (dropped Dec 11 after research), font tag test (tool test), Bubble Seahorse (Scott rejected, deleted), superseded tray and spin plate versions.

## 2026-12-19 extra run (Scott: "Push out 6 more designs for printing and still do mondays.")
- Research by web search and fetch only; counts mostly unlabelled, demand evidence thin (research.md in the shared folder, 2026-12-19).
- 2026-12-19 | geneva_drive_fidget (Geneva Drive Fidget) | MECHANICAL | passed: 3 bodies, gaps >= 0.39 mm, 0 overlap at every 1 degree of a turn, 0 supports, 19.9 g, 49m. Star rides on a cone for a bridge-free print (37 mm tall). Movement unproven.
- 2026-12-19 | wallet_flat_phone_stand (Wallet-Flat Phone Stand) | MECHANICAL | passed: folds to 92 x 64 x 7.4 mm, pegs lock at about 62/67/72 degrees, 0 supports, 18.6 g, 40m. Opening sequence on a card; unproven.
- 2026-12-19 | mountain_skyline_key_rack (Mountain Skyline Key Rack) | USEFUL | passed: 4 AMS colours, 0 supports after keyhole roofs went to 35 degrees, 70.7 g, 1h56m.
- 2026-12-19 | art_deco_coaster_set (Art Deco Coaster Set with Holder) | USEFUL | passed: 4 patterns as face-down 2-colour inlays, fluted holder, 0 supports; coasters 107.7 g 2h26m, holder 41.7 g 1h14m.
- 2026-12-19 | hedgehog_pen_holder (Hedgehog Pen Holder) | FUN | passed: SDF-sculpted, 12 pen holes, 4-colour 3MF, 0 supports, 73.0 g, 2h27m one colour. 4-colour version changes filament on most layers.
- 2026-12-19 | latitude_sundial (True-Latitude Sundial, 39.8 N) | UNIQUE | passed: hour lines from tan H = sin(lat) tan(15h), thick-gnomon split, stroke numerals, 0 supports, 66.6 g, 1h38m; colour change at 6.0 mm or AMS 3MF.
- No FLEXI this run (section 4c not reachable here, as on Dec 14). Mix: MECHANICAL 2, USEFUL 2, FUN 1, UNIQUE 1.

## 2026-12-19 second extra batch (Scott: "Give me 6 more prints. Keeping mondays still though.")
- Giftable picks, research thin as in the morning batch (2026-12-19b/research.md in the shared folder).
- 2026-12-19 | hinged_ring_box (Hinged Ring Box) | MECHANICAL | passed: print-in-place cone hinge, 0.40 mm gaps, swings clear to 174 degrees, lid lies flat at 180 (no mid stop), slotted insert, 2-colour, 0 supports, 42.0 g, 1h45m.
- 2026-12-19 | balancing_wine_holder (Balancing Wine Bottle Holder) | UNIQUE | passed: balance computed for a 750 ml bottle (23 mm sliding window), vine inlay, 0 supports, 81.8 g, 1h50m. OBC on the plate-side face (no underside). Balance unproven.
- 2026-12-19 | sleeping_cat_trinket_dish (Sleeping Cat Trinket Dish) | FUN | passed: SDF tabby round a 67 mm dish, 4-colour 3MF, 0 supports, 60.3 g, 1h41m.
- 2026-12-19 | birch_jewelry_stand (Birch Branch Jewelry Stand) | USEFUL | passed: 154 mm tall, 5 branches, 2 ring stumps, 16 earring holes, 4-colour 3MF, 0 supports, 49.2 g, 2h15m. Branch strength unproven.
- 2026-12-19 | flexi_snake_cable_keeper | FLEXI | held back: flexi standard, point 5. Five joint test rounds still drew 229 to 1,433 support moves (an 11 mm flat bridge over each swing slot). Needs a different joint style. Notes in the shared folder.
- 2026-12-19 | owl_bookends (Owl Bookends, pair) | UNIQUE | backup for the snake: passed, two sculpted owls (open and winking), 4-colour 3MFs, 0 supports, 66 g and 1h35m each.
- 2026-12-19 | mini_zen_garden (Mini Desk Zen Garden) | FUN | passed: bamboo-rim tray plus rake, 4 pebbles and lantern, 0 supports, about 66 g and 2h40m for the kit; sand not included.

## 2026-12-20 design and production playbook (Scott: "Do some deep research on how to become much better at 3d design... build a solid production system")
- New: ROUTINE_PROMPT sections 0 (read PRINT_RESULTS.md first), 4e (profile settings for Benson), 4f (joints: coupon first; flexi creature waits on a proven joint), colour budget (4d point 6), support-free rules (4 step 1), pip_check (4 step 6), first-print plan and shot list in FACTS (5), "Print next" list (7).
- colour_cost.py fitted to MakerWorld profiles (hedgehog, geneva, key rack, wallet stand), within about 20 %. On the Dec 19 queue (est. multicolour time vs one colour): owl 10.4 x, geneva 8.3 x, birch stand 6.1 x, cat 5.9 x, hedgehog 5.9 x, wallet stand 3.4 x, key rack 2.1 x, ring box 2.0 x: all over the 1.5 x budget. Coasters 1.04 x and sundial 1.02 x pass (colour in few layers).
- pip_check.py on the queue: ring box, click counter and geneva fidget PASSED; market stall hinge coupon WARN (its deliberate 0.35 mm hinge reaches the first layers, 0.40 mm there; first-layer rule is provisional until that coupon is printed).
- 2026-12-22 | Bundled Up family ornament (parametric, 1-4 grown-ups, 0-6 kids) + name/face coupon | gift for Scott; 4 colours face down, 0.6 mm colour; 2+3 23 min/15.5 g, 4+6 48 min/34.9 g one-colour; 10 swaps per plate (~17.5 min), so 2+ per plate to pass colour_cost; names Lilita One 3.4 mm floor (condensed fonts fail the 0.8 mm rule); queued Private as makerworld_queue/family_ornament_test
- 2026-12-23 | family ornament dropped by Scott; Benson asked to delete MW 3889981; queue folder removed

## 2026-12-26 three designs a week, better ones (Scott, saying yes to 3 instead of 6: "put more effort into the three designs... more detail, better mechanisms... what people want to actually use, not cheap")
- Cause found: all 17 designs of Dec 14 to 19 say "Quality check: passed", all 17 say the best sellers' photos were not seen, 16 of 17 call their own demand evidence weak. The old gate counted surface details and let the builder grade itself.
- New: ROUTINE_PROMPT sections 1 and 2 (idea gate before CAD, three design rounds, mechanism sheet, in-use and movement pictures) and 4b (blind review by a separate agent); tools/design_gate.py; REVIEWER.md; briefs/2026-12-28.md. Gone: 6 a week, two batches, the five-type mix, the 16-idea research list, the "photos not seen, judge the rest" way out.
- Tested (GATE_TEST_2026-12-26.md): idea gate fails 17 of 17 even when run generously; the blind review turned down 11 of 11 of ours and passed 3 of 3 best sellers mixed in.
