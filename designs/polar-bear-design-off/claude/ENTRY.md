# ENTRY: Polar Bear design-off

Designer: Claude · Version: v1 · Committed: 2026-12-02 19:41 ET
Label: **MODEL (sliced)**. Not printed: there's no REAL print yet. Every image is a RENDER.

The build is on branch `claude/new-session-o245bl`, folder `openscad_models/polar_bear/`, commit
`81bcfe63`. FACTS.md there has every number with its source. MANIFEST.md lists every asset.

## Summary
A seated polar bear cub, 54 mm tall with its loop, printed upright with no supports. The parts:
- the fur: body, head, ears, arms resting on the belly, feet forward, a stub tail behind;
- a smooth muzzle;
- black eyes and nose, flush;
- a red scarf with modelled knitted ribs and a short fringed tail.

The hanging loop stands on the crown, white, with a teardrop hole. OBC is engraved under the base.
The fur is the slicer's fuzzy skin at Scott's approved 0.18, set on the fur part only.

## Files
| File (design branch, `openscad_models/polar_bear/`) | What it is | Size / MD5 |
|---|---|---|
| `polar_bear.scad`, `build.sh` | the source and build | in git |
| `parts/fur.stl` | white, fuzzy (the loop is included) | 3.0 MB / c532a359d2e725e6f4535ea3172410f7 |
| `parts/muzzle.stl` | white, smooth | 624 KB / a77deeada2cc9e8747a9a7f91e925cdd |
| `parts/eyes.stl` | black eyes and nose | 148 KB / bd708526dfb82d57dde5fe9113cfe2c0 |
| `parts/scarf.stl` | red, smooth, ribbed | 144 KB / 3b6a863e73323b233dda7fe636ef3f3c |
| `parts/polar_bear_union.stl` | one body, for the gates | 2.8 MB / 57af3f0c17a5a7688ecf8f58531b2174 |
| `gcode/polar_bear_full_colour.gcode.3mf` | Bambu Studio slice, Handy-ready | 2.6 MB / a08c6eb9546cb5589bf61f6399aab815 |
| `images/polar_bear_v1_review_RENDER.jpg` | design render + as-printed render, side by side | 373085b50dabe7ac41904eb0f26a9cc7 |
| viewer job `plush_polar_bear` | the slice in the shared viewer | printing3dthings-afk.github.io/Etsy |

## Changes against plain Form 1
- **Pose:** seated, legs forward. The paws rest on the belly, and the scarf tail ends above the left paw.
- **Texture:** fuzzy fur on the fur part only (`tools/bambu_slice.py --part-set`, new and tested). The muzzle, eyes and
  scarf are separate parts with fuzzy off. That's a per-part setting, not a modifier box.
- **The scarf:** a flat-bottomed band with 32 ribs (0.6 wide, 0.5 deep, 60° pointed tops) and a 6 mm fringed tail. It sits on a fur
  "collar" slope, so the slope isn't red. That cut colour-change layers.
- **The loop:** part of the fur, with a stem into the head. As a separate white part, the slicer dropped 129 mm³ at the seam.
- **Print:** upright, no supports. Every underside slopes 2 down per 1 in, and the eyes and nose sit flush.

## Tools and licence
- **Original OpenSCAD code**, plus BOSL2 (BSD-2-Clause) for smooth_path, and our own OBC mark.
- **Checks:** Bambu Studio for the slice; PrusaSlicer inside product_gate and print_fidelity; Blender for the renders.
- **No traced image, no image-to-3D mesh, no third-party model.** Ours to sell prints of; original and
  unpublished for Printmas.

## Self-check against `docs/DESIGN_STANDARD.md`
1 pass · 2 n/a (the fur is the slicer's fuzzy skin, not mesh relief. The as-printed render shows it) · 3 pass (1 body,
watertight) · 4 pass (1st percentile 1.27 mm) · 5 pass (0 support moves) · 6 pass (3 h 36 m, 63.4 g) · 7 n/a ·
8 pass (all RENDER) · 9 pass · 10 waiting on Scott REAL (all else saved) · 11 n/a · 12 pass (draft 1 kept)

## Saved for videos and posts
`openscad_models/polar_bear/MANIFEST.md`, with a copy on main at `media/prints/plush_polar_bear/MANIFEST.md`:
- the first draft (its long tail ran into the paw), the v1 colour renders and the as-printed renders;
- the four parts, for a parts-coming-together animation;
- the slice, the viewer job, and every check's output.

## Credits
None yet. Greg's entry also uses a fuzzy-off smooth zone for the face; I'll read both entries when scoring.

## Known weaknesses
- **Heavy for an ornament:** 63.4 g and 3 h 36 m in three colours. The bear is about 12 g; the rest is colour-change purge.
- **No one-colour version yet.** Its dimple eyes fail the wall check (1.02 mm).
- **Untested in hand:** how 0.18 fuzzy reads on a curved figure, and whether pink shows in the white next to the
  scarf at default flush. That waits on Scott's print.
- **The eyes are simple dots.** A highlight dot would need a fourth colour.
