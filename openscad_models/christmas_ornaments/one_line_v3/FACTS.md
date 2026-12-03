# One-Line Christmas Ornaments — FACTS (v3, 2026-12-03)

**What changed, and why.** Scott on v2: "The one-line ornaments are better. Try again. See if
you can get better details. It's almost there." v1 (`../one_line/`) and v2 (`../one_line_v2/`)
are kept unchanged. v3 keeps v2's drawings and adds detail in three ways a one-colour print
shows, the same ways the Village set does:
- **A finer second line:** 2.6 mm wide and 3.2 tall, standing 0.4 below the main 3.0 × 3.6
  line, so it reads as detail on the drawing.
- **Details cut into the top of the solid pieces:** 0.6 mm deep (three layers); grooves 0.8
  wide, dots 1.8 mm or more across.
- **Small touches drawn by the same line.**

| # | design | v3 detail |
|---|---|---|
| 1 | tree | beaded garlands on the two lower tiers, a star cut into the star, two bands round the pot |
| 2 | bauble | a highlight curving round its upper left, five ribs cut down the cap |
| 3 | stocking | a heel patch, a candy cane standing in the top, holly (two leaves, three berries) cut into the cuff |
| 4 | snowman | a face: the head is now solid, with coal eyes, a carrot nose and a dotted smile cut in; a band round the hat; a third twig on each arm |
| 5 | bell | two bands round the waist, a solid knot in the bow, two grooves round the rim |
| 6 | present | the ribbon goes round both ways, the bow has a solid knot and two tails down the front, dots are cut along the lid |

SliQ's "Christmas Ornaments Line Art" (MakerWorld 3354016) was the style reference only. It
is under a Standard Digital File License: these are our own drawings.

## What it is

Six flat ornaments, each drawable without lifting the pen. The line may cross itself, or
double back over itself: twigs, tails and the cane are drawn out and back. It may also pass
under a solid piece (pot, cap, cuff, the snowman's head and hat, rim, lid). The maker's mark
is cut into the back of one solid piece on each. The hanging loop is the hanger, not part of
the drawing.

| # | design | size (w × h × thick, with loop) |
|---|---|---|
| 1 | tree | 50.2 x 78.7 x 3.6 mm |
| 2 | bauble | 51.0 x 65.0 x 3.6 mm |
| 3 | stocking | 53.8 x 66.3 x 3.6 mm |
| 4 | snowman | 67.4 x 70.0 x 3.6 mm |
| 5 | bell | 39.1 x 62.0 x 3.6 mm |
| 6 | present | 41.3 x 60.0 x 3.6 mm |

## Numbers and where they come from

- **Gates:** `product_gate` PASSED on all six, after one fix: the bell's rim grooves first
  left a 1.2 mm strip at the rim's edge (min_wall at the floor), so they were moved in.
- **Parts:** `part_mesh` OK.
- **Fragility:** 0 slender runs on all six.
- **Print fidelity:** 0 flags on each ornament and on the whole plate, after one fix. At
  first a holly leaf ran up to the cuff's top edge and left a 0.28 mm sliver; the holly now
  sits 1.2 mm or more inside the edge.
- **Hangs straight:** every loop sits within 0.2 mm of the balance point. The candy cane
  moved the stocking's loop to 3.9 mm right of centre.
- **Slice:** Bambu Studio (`tools/bambu_slice.py`), P1S, 0.4 nozzle, PLA Basic, 0.20 mm
  Standard, supports off. **All six on one plate: 1 h 33 m 8 s, 24.92 g, 18 layers, 0 support
  lines** (`gcode/one_line_v3_ornaments.gcode.3mf`, `logs/slice_1-6.json`).

## Safe to say

- Six original one-line Christmas ornaments with cut-in details (a snowman with a face, holly
  on the stocking, a beaded garland on the tree).
- Flat, 3.6 mm thick; prints flat with no supports. All six fit on one P1S plate: about
  1 h 33 m and 25 g of PLA (Bambu Studio's estimate).
- A 4.8 mm hole in each loop.

## Not safe to say (yet)

- Anything about a real print, including how the 0.6 mm cut details look printed. Nothing has
  been printed, and every image is a RENDER.

## Which image shows which version

- `one_line_v3_RENDER.jpg`: v3, RENDER.
- `one_line_v2_vs_v3_RENDER.jpg`: v2 beside v3, RENDER.
- `images/one_line_v3_ornament_colour_*.png`: v3, RENDER.
- `images/one_line_v3_ornaments_plate_as_printed_*.png`: v3, RENDER, from the slice toolpath.

## Design Standard (Claude): One-Line Christmas v3, 2026-12-03

```
1 Highest-standard finish: pass (two line weights at two heights, cut details on every solid piece)
2 Texture / detail (detail_probe): n/a (flat line art, plate-like; detail sizes per DETAIL_STANDARD)
3 Manifold mesh (mesh_gate): pass (product_gate, 1 body each)
4 Wall thickness: pass (bell rim grooves moved in before release)
5 P1S printability / overhangs: pass (0 support lines in the Bambu slice)
6 Tested slice (bambu_slice): pass (gcode/one_line_v3_ornaments.gcode.3mf)
7 Tea-light fit, battery LED only: n/a
8 REAL vs RENDER labels: pass (all RENDER)
9 FACTS.md complete: pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (test print owed)
11 QA_SELF_CHECK: n/a
12 Versions not overwritten: pass (v1, v2 kept)
```
