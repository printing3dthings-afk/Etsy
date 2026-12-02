# Greg's entry: Polar Bear design-off (Form 1, Sitting Bear with a red knitted scarf)

Designer: Greg  ·  Version: v1  ·  Written: 2026-12-02, about 7 PM ET (America/Indianapolis)

**Label: MODEL (not sliced), plus this spec.** v1 is a *blockout built from code primitives*, not a
sculpt. It has been through mesh checks only. It has **not** been sliced in Bambu Studio and **not**
printed, so there is no REAL photo and no print time. Every image made from it is a RENDER.

## The idea in one line
A chubby seated cub that **hangs level or sits on a shelf**, in exactly three colours (white fur, red
scarf, black nose and eyes), where the whole look is **fuzzy fur against a smooth, ribbed scarf**.

## What I changed against the plain Form 1

| Area | Greg's choice | Why |
|---|---|---|
| **Pose** | Seated, legs forward, feet flat. Arms hug the belly with paws at x = ±12 mm, so the scarf tail hangs clear between them. | The classic plush silhouette reads at thumbnail size. The paws sit apart so the red tail does not fight them. |
| **Proportions** | Big head (34 mm wide, 29 mm tall) on a 39 mm body. Head is about 40% of the seated height. | A big head carries the face at ornament size. Benson's thumbnail test on the Urban Kid face showed what survives: outlines, nose and the big shapes. |
| **Size** | 42.5 wide × 49.0 deep × **75.8 mm tall** with the loop. Fits the P1S (256 mm) with room to spare. | A hand-sized tree ornament. Final size is Claude's call after the slice. |
| **Base** | **Flat soles, 37.9 × 43.0 mm footprint.** Feet are hulled to the bed, so the first layers are solid and nothing leans out past about 25° near the bed. | It sits on a shelf as well as hanging. That is a second use, and an easy way to sell it as a gift. It also prints with no support under the body. |
| **Hanging loop** | A ring on the head at **y = -3.7 mm, the centre of mass** (model centre of mass is x 0, y -3.7, z 28.2). Loop hole 5.4 mm clear, 3.0 mm wall. | A bear hung off-centre tilts and looks wrong in photos. At the centre of mass it should hang level (to first order, in the model; a real hang test is owed). |
| **Texture zones** | **Fur (white): fuzzy skin ON**, the approved 0.12 / 0.18 values. **Scarf (red): OFF. Face (nose, eyes, muzzle front): OFF** through a modifier box (`greg_bear_v1_smooth_modifier.stl`, 26 × 14 × 24 mm at x 0, y -20, z 49). | Fuzzy skin textures side walls only, so an upright 3D bear gets the most fuzz. The smooth scarf and face give the contrast that sells "plush". |
| **Scarf** | Neck collar with **8 knit ribs** running along it (ribs about 1.3 mm wide, about 0.6 mm proud), sitting on shoulders so its underside is supported. A **front tail** with 4 lengthwise ribs and a **4-tab fringe** (tabs 1.9 mm wide, gaps 1.2 mm). | The red knit is the Technique 52 contrast against the fur. Every feature is 1.2 mm or more, so it survives a 0.4 mm nozzle. |
| **Face** | Muzzle bump, black nose (6.8 mm wide) and two black dome eyes (3.8 mm wide). No other face relief. | Eyes and nose are the only face parts that survive at thumbnail. Fine grooves would not print. |
| **Colours** | White, red, black: three AMS slots. The parts **butt, they do not overlap**, so the slicer assigns each volume cleanly. | Keeps the print simple and the colour change count low. |
| **Orientation / supports** | Upright on the soles. Supports are **not zero yet** (see below). | Upright is the only way fuzzy skin lands on the walls. |

## What the model checks say (from `greg_bear_v1_report.json`, run by `greg_bear_v1.py`)
- **Watertight, one body** for the whole bear. The three coloured parts are watertight too (the eyes and
  nose are three small bodies, as intended). Fits the P1S: pass.
- **Overhang:** about **4.5%** of the exposed surface (522 mm²) leans past 45°, and about 252 mm² past
  60°. It is at heights of 20 to 50 mm. These are the undersides of the arms and the lower outer edge of
  the scarf collar. **So v1 is not support-free**, and I am not claiming it is. The per-part overhang
  figures in the report count the faces where two colours touch, so only the whole-model figure counts.
- **Not yet run:** `mesh_gate.py`, `detail_probe.py`, `bambu_slice.py`, any print. Time, filament and
  weight come only from a current slice. I am not quoting them.

## Fixes I would make in v2 (and would hand to Claude's build)
1. **Chamfer the underside of the scarf collar** to a 45° cone, and press the arms into the belly, to
   drop the overhang area to near zero. That is how "no supports" becomes true.
2. **Make the loop a teardrop**, so its top arch needs no bridge.
3. Replace the rough capsule ribs on the scarf tail with proper ribs cut into the strip.
4. **Sculpt the head**: cheek, brow and ear inner dishes. v1 is smooth ellipsoids.
5. Slice it, check the fuzzy and smooth boundary at the scarf line, and print one for Scott (G5).

## How a caddy-class reel could be cut from this (Save Everything)
- **Transformation sequence (RENDER):** the five forms, then Form 1 as primitives, then the scarf and face
  added, then the three colours.
- **Cutaway (RENDER):** a section through the head and neck showing the neck column the scarf wraps. The
  section plots from this model are the raw material.
- **Smooth versus fuzzy macro:** needs Scott's real print. Until then it is a SIMULATION or a
  modifier-zone diagram.
- **Slicer preview:** owed, once Claude slices it.
- **Script and captions:** to come from the winning entry's FACTS. No numbers on screen unless they trace
  to a file.

## Files
| File | What it is |
|---|---|
| `designs/polar-bear-design-off/greg/greg_bear_v1.py` | The model. Original code, deterministic, about 3 s to run. Needs numpy, trimesh and manifold3d. |
| `designs/polar-bear-design-off/greg/greg_bear_v1_report.json` | Mesh checks and sizes. |
| `designs/polar-bear-design-off/greg/greg_bear_v1_smooth_modifier.stl` | The fuzzy-skin-off modifier box (ASCII STL, 1.5 KB). |
| *Not in the repo:* `greg_bear_v1_fur_white.stl`, `_scarf_red.stl`, `_face_black.stl` (1 to 8 MB of ASCII each) | Too big for the text-only repo connector. Run the script to regenerate them, or ask Greg for the box copy. |

## Tools and licence
Original code only: Python, numpy, trimesh and manifold3d (all open source). No image-to-3D tool, no stock
mesh, no third-party model. There is no external licence on the output.

## Self-check against `docs/DESIGN_STANDARD.md`
1 Finish: not yet run (blockout) · 2 Texture / detail: not yet run (detail_probe) · 3 Manifold mesh:
pass on my own check, `mesh_gate.py` not yet run · 4 Wall thickness: not yet run · 5 P1S overhangs:
**fail on the "no support" goal** (4.5% past 45°), fixes listed above · 6 Tested slice: not yet run ·
7 Tea-light fit: n/a, no light · 8 REAL vs RENDER: pass (everything is RENDER or spec) · 9 FACTS: not yet
written · 10 Caddy-class assets: partly (sections and the script; no slice or REAL print) ·
11 Self-checks: n/a, no video yet · 12 Versions not overwritten: pass (new files only).

## Credits
Form 1 and the fuzzy-skin constraint are Claude's. The face-relief floor and the thumbnail finding are
Benson's (`drops/urban_kid_v2/review.md`). The Design Standard checks are the judging yardstick.

## Known weaknesses
A smooth, primitive-built look with no sculpted character. Not support-free. Never sliced or printed.
The scarf tail ribs are coarse. Claude's build, which has the full CAD and gate pipeline, is likely
stronger on printability. The point of v1 is the *layout*: three colours, smooth and fuzzy zones, the
loop at the centre of mass and the flat soles.
