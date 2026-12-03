# Village Line Art Ornaments — FACTS (v1, 2026-12-03)

Scott sent SliQ's "Christmas Ornaments Line Art" (MakerWorld 3354016): "I want ornaments like
this also." I offered five directions and he picked this one (1) and One-Line Christmas (2).
SliQ's model is under a Standard Digital File License. These drawings are our own: the
buildings of our Victorian Christmas village (`../../christmas_village/victorian/`) as line
art, nothing traced or copied from SliQ's.

## What it is

Six flat ornaments, one for each village building. Each stands in a solid snow bank with a
loop at the top, and the snow bank carries the maker's mark on its back. Every window, wreath
and clock is joined to a wall by a sill, a string course or a post, so each ornament prints
as one piece with nothing loose.

| # | building | what's drawn | size (w × h × thick) |
|---|---|---|---|
| 1 | cottage | gable, chimney, arched door, two cross-barred windows, round gable window | 67.0 × 69.5 × 3.6 mm |
| 2 | church | bell tower and spire, belfry arch, lancet windows in the aisles | 68.0 × 83.5 × 3.6 mm |
| 3 | clock tower | square tower, clock at two o'clock, pyramid roof, drum with arched windows | 70.0 × 83.5 × 3.6 mm |
| 4 | Santa's workshop | crenellated gatehouse with a wreath, sawtooth hall roofs, two turrets with cones | 74.0 × 58.5 × 3.6 mm |
| 5 | toy shop | big shop window, upper windows, round corner tower under a solid flared cone, flag | 69.5 × 81.5 × 3.6 mm |
| 6 | townhouse | door with fanlight, bow window under a bell cone, mansard, dormer, two chimneys | 56.0 × 79.5 × 3.6 mm |

Sizes include the hanging loop. The loop's hole is 4.8 mm across.

## Numbers and where they come from

- **Lines:** outlines are 3.0 mm wide and 3.6 tall; detail lines (windows, doors, sills) are
  2.6 wide and 3.2 tall, so a one-colour print still shows outline over detail. Both
  cross-sections are over the 8 mm² where `tools/fragility.py` starts counting a long run as
  a bar that snaps. `logs/fragility.txt`: 0 slender runs on all six.
- **Openings:** every gap between two lines is 2.0 mm or more, except the rounded fill where
  two lines meet at a corner (`../line_art_check.py`).
- **Hangs straight:** each loop sits within 0.9 mm of the ornament's balance point. The toy
  shop's loop is on its flagpole, 1.5 mm left of centre, because its tower is on the right.
- **Gates:** `product_gate` PASSED on all six (one body each, closed); `part_mesh` OK.
- **Print fidelity:** 0 flags on all six, and 0 on the whole plate (`logs/fidelity.txt`, `logs/fidelity_plate.txt`).
- **Slice:** Bambu Studio itself (`tools/bambu_slice.py`), P1S, 0.4 nozzle, **PLA Matte**
  (the village's white), 0.20 mm Standard, supports off. Six don't fit one plate with the
  slicer's spacing (they need 296 mm front to back), so it's two plates:
  - 1–3: **1 h 15 m 49 s, 21.34 g** (`gcode/village_line_ornaments_1-3.gcode.3mf`);
  - 4–6: **1 h 23 m 58 s, 23.53 g** (`gcode/village_line_ornaments_4-6.gcode.3mf`).
  18 layers, 0 support lines (`logs/slice_*.json`). Shown in white #F4F1EA.

## Safe to say

- Six line-art ornaments of the OnBrandCraftz Victorian Christmas village buildings.
- Flat, about 3.6 mm thick, 56–74 mm wide and 58–84 mm tall including the loop.
- Prints flat with no supports, three to a plate: about 1 h 16 m to 1 h 24 m and 21–24 g a
  plate (Bambu Studio's estimate).
- They match the village: the same six buildings.

## Not safe to say (yet)

- Anything about a real print: nothing has been printed. Every image is a RENDER.
- "Fits any printer": checked on the P1S profile only.

## Which image shows which version

All v1, all RENDER:
- `images/village_line_ornament_colour_*.png`: Blender design-review renders;
- `images/village_line_ornaments_plate_as_printed_*.png`: rendered from the fidelity slice's
  toolpath.

## Design Standard (Claude): Village Line Art v1, 2026-12-03

```
1 Highest-standard finish: pass (two line weights at two heights; every window, door and roof finished)
2 Texture / detail (detail_probe): n/a (flat line art, plate-like: the detail is the line drawing itself)
3 Manifold mesh (mesh_gate): pass (product_gate, 1 body each, watertight)
4 Wall thickness: pass (lines 2.6-3.0 wide, 6+ beads)
5 P1S printability / overhangs: pass (all walls vertical, 0 support lines in the Bambu slices)
6 Tested slice (bambu_slice): pass (two plates of three, gcode/)
7 Tea-light fit, battery LED only: n/a (not a light holder)
8 REAL vs RENDER labels: pass (all images RENDER)
9 FACTS.md complete: pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (renders, slices, viewer entry saved; real print photos owed)
11 QA_SELF_CHECK (if video/post pack): n/a
12 Versions not overwritten: pass (v1, new folder)
```
