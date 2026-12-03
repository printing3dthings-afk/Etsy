# FACTS: Plush Polar Bear ornament, v1

Every number comes from this folder (STANDARDS 15). The source is on each line.

## Version
- **v1**, 2026-12-02 19:39 ET. Printmas 2026, third entry. It's form 1 of 5, "Sitting Bear with a scarf",
  chosen by Greg for Scott on 2026-12-02 at 6 PM (STATUS.md on main).
- **Not printed yet.** Every image here is a render, labelled RENDER. Scott's test print is
  the next step (G5).
- **Original design:** a seated polar bear cub, drawn in OpenSCAD from primitives. No traced
  image, no third-party model.

## What it is
- **A seated polar bear cub ornament,** printed upright with a hanging loop on its head.
- **Fur:** the slicer's fuzzy skin on the body, head, ears, arms, feet and loop.
- **Smooth:** the muzzle, a red knitted-rib scarf with a short fringed tail, and black eyes
  and nose.
- **Why upright:** fuzzy skin only textures side walls (`data/knowledge_base/fdm_only_techniques.md`
  §1). Printed flat, face up, only its edge would be fuzzy.
- **Our mark:** OBC, engraved 0.8 mm into the base.

## Numbers
| what | value | source |
|---|---|---|
| Size | 33.2 × 35.6 × 54.2 mm (W × D × H, loop included) | `checks/gate_v1.txt` |
| Hanging hole | teardrop, 4.4 mm wide, point up | `polar_bear.scad` (`teardrop2d(2.2)`) |
| Parts | fur (with the loop), muzzle, eyes and nose, scarf | `build.sh`, `parts/` |
| Colours | 3: white `#F4F1EA` (fur and muzzle), black `#24201F` (eyes, nose), red `#C62F3A` (scarf) | `gcode/polar_bear_full_colour.gcode.3mf` |
| Fur | fuzzy skin on outer walls, 0.18 mm thick, points 0.3 apart (Scott's approved 0.18, 2026-11-26) | `checks/slice_full_colour.json` command, `tools/bambu_slice.py --part-set` |

## Print time and filament (Bambu Studio's own slice)
- **Settings:** P1S 0.4, PLA Basic, 0.20 mm Standard, the shop's retail settings, supports off,
  textured PEI.
- **`gcode/polar_bear_full_colour.gcode.3mf`: 3 h 36 m, 63.4 g** (48.3 white, 3.4 black,
  11.7 red), with support at 0 g. It opens in Bambu Handy.
- **Most of that weight is purge,** not bear. The bear itself is about 12 g: the same model
  in one filament slices to 36 m and 12.4 g. Colour changes run on about 100 layers (the scarf,
  then the eyes and nose).
- I cut the first slice (5 h 24 m, 93 g) three ways:
  - the hanging loop went from red to white;
  - the fur, not the scarf, fills the slope under the scarf;
  - the nose went flush and the scarf tail got shorter.

## Checks (`checks/`)
- **Product gate: PASS.** 0 support moves, 1 body, watertight, walls 1st percentile 1.27 mm,
  stable, 55.7 % flat base (`gate_v1.txt`).
- **Print fidelity:** 0 flagged, 1.06 mm³ dropped in all (`fidelity_v1.txt`).
- **Fragility:** 0 high, 0 watch (`fragility_v1.txt`).
- **As printed:** `images/polar_bear_v1_as_printed_*`, rendered from Bambu's own toolpath.
  - The fur shows fuzzy; the muzzle, scarf ribs and eyes show smooth.
  - The dark rings on flat tops are the renderer's known fault on Bambu tops, not the print.

## What we don't know until Scott prints it
- How the 0.18 fuzzy fur looks and feels on a curved figure. It was approved on 46 mm cups.
- Whether any pink shows in the white next to the scarf, from colour changes at Bambu's default flush.
- Whether the knitted ribs (0.6 wide, 0.5 deep) read at arm's length.

## Safe to say, word for word
- "A plush-look polar bear ornament: fuzzy fur, a smooth face and a knitted red scarf."
- "The fur texture comes from the slicer's fuzzy skin. The file is set up for it."
- "Printed upright, no supports."
- "About 54 mm tall."

## Don't say
- That it's printed or tested: not yet.
- A print time without its settings and colours. 3 h 36 m is the three-colour AMS slice above.
- That it's soft. It's PLA that looks plush.

## One-colour version: not ready
- `part="union_mono"` makes the eyes and nose hooded dimples. It has 0 supports, but the
  dimple rims read 1.02 mm on the wall check, so it fails.
- It's not in this release. A follow-up, if Scott wants a single-spool version.

## Media
| file | shows | tag |
|---|---|---|
| `images/polar_bear_v1_colour_{front,three_quarter,top}.png` | v1, design-review render in its colours | RENDER |
| `images/polar_bear_v1_as_printed_{front,three_quarter,top}.png` | v1, rendered from the Bambu toolpath, fuzzy fur included | RENDER |
| `images/polar_bear_draft1_long_tail_colour_*.png` | first draft: the long scarf tail ran into the paw (superseded, kept) | RENDER |
| `data/plate_stills/plush_polar_bear.jpg` + viewer job `plush_polar_bear` | the slice in the shared viewer | RENDER |

## Light fit
- n/a: not a light holder.

```
Design Standard (Claude): Plush Polar Bear v1 — 2026-12-02 19:39 ET
1 Highest-standard finish: pass (fuzzy fur, a smooth face and a ribbed scarf: three surface treatments, no plain panel)
2 Texture / detail (detail_probe): n/a (the fur is made by the slicer's fuzzy skin, not the mesh; mesh rugosity 1.022, gate note. As-printed render shows it)
3 Manifold mesh (mesh_gate): pass (1 body, watertight, gate_v1.txt)
4 Wall thickness: pass (1st percentile 1.27 mm)
5 P1S printability / overhangs: pass (0 support moves; every underside 2 down per 1 in)
6 Tested slice (bambu_slice): pass (gcode/polar_bear_full_colour.gcode.3mf, 3 h 36 m, 63.4 g)
7 Tea-light fit, battery LED only: n/a (not a light holder)
8 REAL vs RENDER labels: pass (all media RENDER; no REAL yet)
9 FACTS.md complete: pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (renders, draft, slice, as-printed and viewer saved; REAL print and timelapse owed, listed in MANIFEST.md)
11 QA_SELF_CHECK (if video/post pack): n/a (no video yet)
12 Versions not overwritten: pass (draft 1 kept beside v1)
```
