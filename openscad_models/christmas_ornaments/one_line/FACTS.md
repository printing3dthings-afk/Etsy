# One-Line Christmas Ornaments — FACTS (v1, 2026-12-03)

Scott sent SliQ's "Christmas Ornaments Line Art" (MakerWorld 3354016): "I want ornaments like
this also." I offered five directions and he picked this one (2) and Village Line Art (1).
SliQ's model is under a Standard Digital File License. These are our own drawings of our own
motifs, nothing traced or copied from it.

## What it is

Six flat ornaments, each drawn as **one continuous line** that never lifts. In the file each
design is one ordered list of points (`one_line.scad`). The line may cross itself, go out
and back over itself (the snowman's twig arms and scarf tail), or pass under the one solid
piece each design has. That solid piece carries the maker's mark on its back.

| # | design | solid piece | size (w × h × thick) |
|---|---|---|---|
| 1 | tree: three tiers, star on top, in a pot | pot (and the star) | 51.0 × 77.0 × 3.6 mm |
| 2 | bauble with a peppermint swirl inside | cap | 51.0 × 65.0 × 3.6 mm |
| 3 | elf stocking, toe curled in a spiral | cuff | 52.0 × 62.5 × 3.6 mm |
| 4 | snowman: twig arms, scarf, top hat | hat | 63.0 × 70.0 × 3.6 mm |
| 5 | bell with a bow, clapper under the rim | rim (and clapper) | 35.0 × 59.5 × 3.6 mm |
| 6 | present: box, ribbon, bow on the lid | lid | 38.0 × 59.0 × 3.6 mm |

Sizes include the hanging loop. The loop's hole is 4.8 mm across, for a hook or ribbon.

## Numbers and where they come from

- **Line:** 3.0 mm wide, 3.6 mm tall (18 layers at 0.2). The cross-section is 10.8 mm², over
  the 8 mm² below which `tools/fragility.py` counts a long run as a bar that snaps.
  `logs/fragility.txt`: 0 slender runs on all six.
- **Openings:** every gap between two lines is 2.0 mm or more, except the rounded fill where
  two lines meet at a corner. `../line_art_check.py` lists each corner.
- **Hangs straight:** each loop sits within 0.6 mm of the ornament's balance point, measured
  from the shape (`line_art_check.py`). The stocking's loop is 5.9 mm right of centre for
  that reason.
- **Gates:** `product_gate` PASSED on all six (one body each, closed); `part_mesh` OK
  (`logs/gate.txt`, `logs/parts.txt`).
- **Print fidelity:** 0 flags on all six, and 0 on the whole plate (`logs/fidelity.txt`, `logs/fidelity_plate.txt`).
- **Slice:** Bambu Studio itself (`tools/bambu_slice.py`), P1S, 0.4 nozzle, PLA Basic,
  0.20 mm Standard, supports off. **All six on one plate: 1 h 16 m 31 s, 21.14 g, 18 layers, 0
  support lines** (`gcode/one_line_ornaments.gcode.3mf`, `logs/slice_1-6.json`). Shown in red
  #C62F3A. Any one colour prints it.
- **Supports:** none. Every wall is vertical; the only ceiling is the 0.8 mm-deep mark on the
  back, a bridge a few mm long.

## Safe to say

- Six original line-art Christmas ornaments, each drawn as one continuous line.
- Flat, about 3.6 mm thick, 35–63 mm wide and 59–77 mm tall including the loop.
- Prints flat with no supports. The whole set of six fits on one P1S plate: about 1 h 17 m and
  21 g of PLA (Bambu Studio's estimate for this file).
- A 4.8 mm hole in each loop for a hook or ribbon.

## Not safe to say (yet)

- Anything about a real print: nothing has been printed. Every image is a RENDER.
- "Fits any printer": checked on the P1S profile only.
- Weight or strength of a printed ornament beyond the slicer's grams.

## Which image shows which version

All v1, all RENDER:
- `images/one_line_ornament_colour_*.png`: Blender design-review renders of the six;
- `images/one_line_ornaments_plate_as_printed_*.png`: rendered from the toolpath of the
  fidelity slice.

## Design Standard (Claude): One-Line Christmas v1, 2026-12-03

```
1 Highest-standard finish: pass (line art; every line, loop and solid piece is finished geometry, no plain panel)
2 Texture / detail (detail_probe): n/a (flat line art, plate-like: the detail is the line drawing itself)
3 Manifold mesh (mesh_gate): pass (product_gate, 1 body each, watertight)
4 Wall thickness: pass (every line 3.0 wide, 7+ beads; solids wider)
5 P1S printability / overhangs: pass (all walls vertical, 0 support lines in the Bambu slice)
6 Tested slice (bambu_slice): pass (gcode/one_line_ornaments.gcode.3mf)
7 Tea-light fit, battery LED only: n/a (not a light holder)
8 REAL vs RENDER labels: pass (all images RENDER, said in the filenames' folder notes and here)
9 FACTS.md complete: pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (renders, slice, viewer entry saved; real print photos owed)
11 QA_SELF_CHECK (if video/post pack): n/a
12 Versions not overwritten: pass (v1, new folder)
```
