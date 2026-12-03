# One-Line Christmas Ornaments — FACTS (v2, 2026-12-03)

**What changed from v1, and why.** Scott on v1: "The village looks good. Try to make the
single line ones look better." v1 is kept unchanged in `../one_line/`. v2 keeps the same six
motifs and the same rules, and redraws them as one-line drawings should look:
- **Tree:** the straight zigzag tiers become scalloped tiers with round tips, with a garland
  swag across the lowest tier and a rim on the pot.
- **Bauble:** unchanged.
- **Stocking:** drawn in smooth curves where v1 used straight runs (v1 looked wobbly), with a
  fluffy scalloped cuff.
- **Snowman:** curving twig arms with forked hands, and a scarf across the neck whose tail
  hangs down the front at an angle. v1 had a stub.
- **Bell:** sides flare out to a wider rim, and the bow loops are about twice the size.
- **Present:** bow loops about twice the size.

SliQ's "Christmas Ornaments Line Art" (MakerWorld 3354016) was the reference for the kind of
thing Scott wants. It is under a Standard Digital File License, so these are our own
drawings, nothing traced or copied.

## What it is

Six flat ornaments. Each can be drawn without lifting the pen: the line may cross itself,
double back over itself (twig arms out and back), or pass under the one solid piece each
design has (pot, cap, cuff, hat, rim or lid). That piece carries the maker's mark on its
back. The hanging loop is the hanger, not part of the drawing. `one_line_v2.scad` notes the
drawing order in each module.

| # | design | size (w × h × thick, with loop) |
|---|---|---|
| 1 | tree | 50.2 × 78.7 × 3.6 mm |
| 2 | bauble | 51.0 × 65.0 × 3.6 mm |
| 3 | stocking | 51.5 × 64.4 × 3.6 mm |
| 4 | snowman | 67.4 × 70.0 × 3.6 mm |
| 5 | bell | 39.1 × 62.0 × 3.6 mm |
| 6 | present | 41.3 × 60.0 × 3.6 mm |

## Numbers and where they come from

- **Line:** 3.0 mm wide and 3.6 tall, as in v1 (`../line_art_lib.scad`). Fragility: 0 slender
  runs on all six (`logs/fragility.txt`).
- **Openings:** every gap is 2.0 mm or more, except the rounded fill where lines meet
  (`../line_art_check.py`).
- **Hangs straight:** every loop sits within 0.6 mm of the balance point.
- **Gates:**
  - `product_gate` PASSED on all six. The bell failed the first time: its mark sat 0.5 mm
    from the rim's edge. The rim was made taller (6.5 mm) and it passes.
  - `part_mesh` OK.
- **Print fidelity:** 0 flags on each ornament and on the whole plate (`logs/fidelity*.txt`).
- **Slice:** Bambu Studio (`tools/bambu_slice.py`), P1S, 0.4 nozzle, PLA Basic, 0.20 mm
  Standard, supports off. **All six on one plate: 1 h 22 m 42 s, 22.63 g, 18 layers, 0 support
  lines** (`gcode/one_line_v2_ornaments.gcode.3mf`, `logs/slice_1-6.json`).

## Safe to say

- Six original Christmas ornaments, each drawn as one continuous line.
- Flat, 3.6 mm thick, 39–67 mm wide and 60–79 mm tall with the loop.
- Prints flat with no supports. All six fit on one P1S plate: about 1 h 23 m and 23 g of PLA
  (Bambu Studio's estimate).
- A 4.8 mm hole in each loop.

## Not safe to say (yet)

- Anything about a real print: nothing has been printed. Every image is a RENDER.

## Which image shows which version

- `one_line_v1_vs_v2_RENDER.jpg`: v1 beside v2, RENDER.
- `images/one_line_v2_ornament_colour_*.png`: v2, RENDER.
- `images/one_line_v2_ornaments_plate_as_printed_*.png`: v2, RENDER, rendered from the slice
  toolpath.
- v1's images stay in `../one_line/images/`.

## Design Standard (Claude): One-Line Christmas v2, 2026-12-03

```
1 Highest-standard finish: pass (every line a smooth curve or deliberate straight; solids finished)
2 Texture / detail (detail_probe): n/a (flat line art, plate-like)
3 Manifold mesh (mesh_gate): pass (product_gate, 1 body each)
4 Wall thickness: pass (bell rim fixed in v2 before release; lines 3.0 wide)
5 P1S printability / overhangs: pass (0 support lines in the Bambu slice)
6 Tested slice (bambu_slice): pass (gcode/one_line_v2_ornaments.gcode.3mf)
7 Tea-light fit, battery LED only: n/a
8 REAL vs RENDER labels: pass (all RENDER)
9 FACTS.md complete: pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (test print owed)
11 QA_SELF_CHECK: n/a
12 Versions not overwritten: pass (v1 kept in ../one_line/)
