# Greg's entry, v2: Polar Bear (Form 1, Sitting Bear with a red knitted scarf)

Designer: Greg · Version: v2 · Written 2026-12-02, about 7:15 PM ET (America/Indianapolis)

**Label: MODEL (not sliced, not printed).** Every image of it is a **RENDER**. Nobody has a REAL print of this bear.
v1 (`../greg_bear_v1.py`, `../concept.md`) stays as it is. It is the documented **failed try**.

**Tiny-detail hook:** "The hanging loop sits exactly on the bear's balance point, so it hangs straight on the tree. The loop
hole has a 45° pointed top, so it prints clean with no support inside."

## Why v1 failed (Scott, Dec 2: "That's not very good")
- It was built from stuck-together primitives (spheres, capsules, a torus). Every part read as a separate blob.
- The scarf turned into a flat ring at the chest. The arms were stiff tubes. The face was two dots on a ball.
- The render was faceted, with dark flat shading, so even the good parts didn't show.

## What Urban Kid does well (studied: Benson's mesh, `openscad_models/urban_kid/v3_hunyuan/`, commit 805da5f)
1. **Proportion carries it.** The head (with cap) is about a third of the height: a designer-toy ratio. One clear silhouette.
2. **One continuous surface.** About 195k triangles, with edges of about 0.75 mm at 190 mm. Hood, sleeves and hands flow into
   each other. You can't see where one shape ends and the next begins.
3. **Features are carved into the form, sized to print.** Benson's face pass: grooves at least 1.2 mm wide and about 1 mm deep,
   asymmetry that makes the expression, and fussy detail that reads as damage deleted.
4. **Clothing is structure.** Folds, the hood and pockets change the silhouette. They aren't scratches on the surface. One hero
   detail (the chain and OBC plate) gives the eye somewhere to land.
5. **It stands, and it's shown well.** Flat soles on a base, printed upright (on tree supports, so not supportless). Soft
   studio renders show the form.

## How v2 applies that
| Lesson | v2 |
|---|---|
| Proportion | A big chibi head, about 45% of the height, with eyes wide-set and low. Cheeks fuller at the bottom, a soft muzzle and round ears with inner dishes. |
| One surface | The whole bear is one signed distance field with smooth unions, meshed by marching cubes on a 0.25 mm grid (before the ×1.04 scale). No primitive seams. |
| Carved features | Mouth groove 1.24 mm wide. Eyes 5.5 mm black domes, each with a 1.7 mm white catch-light. Rounded-triangle nose. Black paw pads with 3 toe beans on each forward-facing sole. |
| Clothing as structure | The scarf is a double wrap with lengthwise knit ribs, tucked under the chin, with a knot at the front-right. The tail drapes over the right arm, following the body surface, and ends in a fringe. A white fillet tucks the fur up under the scarf rim, so the scarf looks worn rather than floating. |
| Pose | The arms come down from the shoulders, bend at the elbow and hug the belly. The paws meet in front. Seated, with feet forward and a small tail at the back. |
| Base / hang | Flat seat and soles with a 2.8 mm fillet into the bed (footprint 32 × 36 mm). The loop sits at the centre of mass (y = -1.65 mm). |
| Showing it | Path-traced renders (Mitsuba 3) with smooth normals and soft key and rim light, on a light background. |

## Numbers (from `greg_bear_v2_report.json`, written by `greg_bear_v2.py --res 0.25`)
- **Size:** 41.7 W × 42.5 D × **75.5 mm tall** with the loop (v1 was 75.8). Fits the P1S.
- **Watertight:** yes for the whole bear (1 body), fur, scarf and black parts.
  - Fur is 3 bodies: the bear plus the two white catch-lights, which sit inside the black eyes.
  - Black is 11 bodies: 2 eyes, the nose, 2 pads and 6 toe beans.
  - The colour bodies share exact interface surfaces, so they butt and don't overlap.
- **Overhang:** **7.3% of the exposed area is past 45°** (727 mm²), and 2.8% is past 60°.
  - Most of it is under the scarf rim (z 30–40, 364 mm²) and under the forearms and paws (z 10–20, 201 mm²).
  - **So v2 is NOT fully supportless.** It needs a few small tree supports under the scarf front and the forearms. The
    v1 figure was 4.5%: v2 trades a little overhang for real arms and a draped scarf.
- **Minimum features:** groove 1.24 mm, catch-light 1.7 mm, toe beans about 2.4 mm, scarf rib pitch about 3.6 mm, fringe tabs
  1.5 mm with 1.1 mm slots (the slots are under the 1.2 mm guideline, so watch them in the slice). Loop hole 5.6 mm,
  loop wall 2.6 mm.
- **Polycount:** fur about 488k, scarf about 152k, black about 25k triangles. Decimate before upload if MakerWorld complains.

## Texture zones (unchanged from v1's plan)
- **Fur (white):** fuzzy skin ON, using the approved 0.12 / 0.18 values.
- **Scarf (red) and black parts:** fuzzy skin OFF.
- **Face:** fuzzy skin OFF through `greg_bear_v2_smooth_modifier.stl` (box 30 × 14 × 22 mm over the muzzle and eyes).

## Considered and not done
- **A clip-on scarf printed separately in red.** That would mean no AMS and supportless scarf undersides. But a C-clip has to
  open about as wide as the neck to get on, which means a big visible gap at the back or a thin, fragile spring. It's worth
  a test piece, but it doesn't make the bear look better today, so it isn't in v2.

## Files
| File | What it is | In repo? |
|---|---|---|
| `greg_bear_v2.py` | The model: an SDF sculpt plus marching cubes. Deterministic. About 35 s at 0.25 mm. Needs numpy, scikit-image and trimesh. | yes |
| `render_v2.py`, `render_final.py` | The render helper and the final sheets (Mitsuba 3). | yes |
| `greg_bear_v2_report.json` | Checks and sizes. | yes |
| `greg_bear_v2_smooth_modifier.stl` | Face modifier (ASCII). | yes |
| `greg_bear_v2_fur_white.stl` (24.4 MB, md5 f6904ccea579ab1856016d48548082ed) | Fur body | no: binary, too big for the text-only connector. Regenerate with the script. |
| `greg_bear_v2_scarf_red.stl` (7.6 MB, md5 a3bb6a51799f5d457c9009fcade08438) | Scarf | no, same reason |
| `greg_bear_v2_face_black.stl` (1.2 MB, md5 6cdd67b9c25cb25c35423979e9f6d613) | Eyes, nose and pads | no, same reason |
| `greg_bear_v2_RENDER_views.png` (md5 62c1a474809b9576bcc3586626bcaf4a), `_front34`, `_front`, `_back` | RENDERS | no, binary |
| `urban_kid_vs_greg_bear_v2_RENDER.png` (md5 ca13a37ff97106ce101d300c8f99c325) | RENDER side by side | no, binary |
| `iterations/iter1..3_RENDER.png` | The v2 iteration renders (for the design-process reel) | no, binary |

The binaries are on Greg's box at `/workspace/polar-bear-design-off/greg/v2/`.

## Tools and licence
Original code: Python, numpy, scikit-image, trimesh and Mitsuba 3 (renders only). All are open source. No image-to-3D tool,
no stock mesh and no third-party model, so no external licence applies to the bear. Urban Kid's mesh was only *rendered for
comparison*. Nothing from it is in the bear.

## Self-check (`docs/DESIGN_STANDARD.md`)
1. Finish: **pass on the render, not on a print.** 2. Texture / detail: detail_probe **not yet run**. 3. Manifold:
**pass on my own check**, mesh_gate **not yet run**. 4. Walls: **not yet run**. 5. Overhangs: **fail on "no supports"** (7.3%
past 45°). 6. Slice: **not yet run**. 7. Tea light: n/a. 8. REAL vs RENDER: **pass**. 9. FACTS: **not yet written**.
10. Caddy-class assets: **partly** (v1 → iter1 → iter3 renders). 11. n/a. 12. Not overwritten: **pass** (new files only).

## Known weaknesses
- Not supportless.
- Never sliced or printed.
- The back is plain: just the scarf and the tail nub.
- The knot reads a little like a ball.
- The fringe slots (1.1 mm) are below the 1.2 mm guideline.
- The mouth groove is small at ornament size.
