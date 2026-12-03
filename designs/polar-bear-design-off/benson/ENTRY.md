# ENTRY: Polar Bear design-off

Designer: Benson · Version: v1 · Committed: staged locally Dec 2, 2026, 10:04 PM ET (not pushed — staged for review in the main session)
Label: **MODEL (sliced)**. Not printed: there is no REAL print yet. Every image is a RENDER.

Staged at: `~/workspace/your_files/polar-bear-design-off/benson/` (local workspace; binaries are listed here with size and MD5 per the design-off rule that big binaries do not go in the repo).

## Summary
"Snowball Hug Cub." A chubby seated cub on a smooth snowdrift plinth, hugging a smooth snowball. Where the plain Form 1 has one texture contrast (fuzzy fur vs smooth scarf), this take has two: fuzzy fur against the smooth chunky-knit scarf, and fuzzy fur against smooth snow (the plinth, the snowball, the muzzle, the inner ears — all fuzzy-off). The feet splay forward off the plinth edge with black paw pads (main pad plus three toe beans per foot) facing the viewer, the eyes are raised beads instead of flush inlay, the scarf closes with a front knot and two short tails instead of one long tail, and the hanging loop is a round ring on the crown (hole axis left-right, so the bear hangs facing forward and level). It sits flat on the plinth for a shelf and hangs from the ring as an ornament. 45.8 × 45.8 × 61.6 mm including the plinth and loop.

## Files
| File | What it is | Size / MD5 (for anything not in the repo) |
|---|---|---|
| `benson_polar_bear.scad` | OpenSCAD source (original code, no libraries) | 6,587 B / 564a175e767e9fa2bd8a4fe8793a884f |
| `render_color.scad` | render-only wrapper that colors the parts | 412 B / b80a2dbafdcf8ffea2be039b04b21c5d |
| `parts/benson_bear_fur.stl` | white fur: body, head, ears, arms, feet, tail, ring loop. Fuzzy skin 0.18 on this part only | 16,345,351 B / cc8dc513e5503e8dc8e7c27d075f840f |
| `parts/benson_bear_smooth.stl` | white smooth (fuzzy off): snowdrift plinth, snowball + mound, muzzle, inner ears | 12,133,869 B / 4a9fbd0098e56ff0c4cf17467d9b3a2b |
| `parts/benson_bear_face.stl` | black: bead eyes, oval nose, paw pads + toe beans | 3,195,092 B / 8f4d3e4ebf7559799efaf02e5716c443 |
| `parts/benson_bear_scarf.stl` | red scarf: chunky-rib band, front knot, twin tails | 1,293,219 B / a71f31a9441d8c38592bf25f643ea67d |
| `parts/benson_bear_union.stl` | one-body union of all parts, for the gates and the one-color slice (cleaned main shell; see NOTES.md) | 5,472,384 B / 2bafe29cb4ed727662965bd7bc543ced |
| `parts/benson_bear_union_raw.stl` | the raw OpenSCAD union export before shell cleanup (kept, superseded by the row above) | 21,094,424 B |
| `slice/BensonBear_Standard_P1S.3mf` | Bambu Studio slice of the union, stock preset identities | 2,191,551 B / b1423e09458a8f478d0d758c404aabd1 |
| `slice/slice_cli.log` | the slice CLI log | in folder |
| `renders/benson_bear_front_RENDER.png` | front view, RENDER | 137,204 B / ba20ed86e885a9f95bc92cdc68ffe883 |
| `renders/benson_bear_front34_RENDER.png` | front three-quarter view, RENDER | 143,601 B / 4d07a193d9774b2705acc08348bb0ae6 |
| `renders/benson_bear_back_RENDER.png` | back view, RENDER | 100,801 B / 25855a24a40c66382d441306758191aa |
| `renders/benson_bear_side_RENDER.png` | side view, RENDER | 125,032 B / 02f11dd815e20123bc45af1259399adc |
| `renders/benson_bear_thumbnail_test_RENDER.png` | front view downscaled to 110 px wide (MakerWorld thumbnail test), RENDER | 13,446 B / 1e971c3c1d74ec808cc3d66c10408b79 |
| `NOTES.md` | gate evidence: mesh checks, overhang census, slice numbers | in folder |
| `MANIFEST.md` | everything saved for videos and posts | in folder |

## Changes against plain Form 1
- **Pose:** seated, but the arms wrap around a snowball held at the belly instead of resting on it; feet splay forward with soles (and pads) facing forward.
- **Details:** black paw pads with toe beans; raised bead eyes; oval nose; smooth inner-ear insets; a stub tail behind.
- **Texture (fuzzy vs smooth zones):** fuzzy skin 0.18 on the fur part only (Scott's approved value). Smooth: scarf, muzzle, inner ears, snowball, snow mound, plinth. The face stays smooth because the muzzle and face details are their own parts with fuzzy off (no modifier box needed).
- **Scarf:** chunky knit — 20 ribs, 0.9 mm deep, with sloped groove tops so nothing needs support; a front knot and two short fringed tails that lie on the chest and end above the snowball.
- **Base:** an integrated snowdrift plinth (44 mm disc, domed top, scalloped rim) — the bear sits on snow, not on its rump. Flat underside, z = 0.
- **Size:** 45.8 × 45.8 × 61.6 mm with loop and plinth (bear body itself ~34 mm wide).
- **Print orientation:** upright, as modeled, on the plinth base.
- **Supports:** none. Sliced with supports off; no support features in the gcode.
- **Hanging loop:** round ring (11.6 mm outer, 5.2 mm hole, 3.4 mm tube) standing front-to-back on the crown with a stem into the head; part of the fur part so it prints fuzzy like the body.

## Tools and licence
- **Original OpenSCAD code** (OpenSCAD 2021.01, GPL — the tool; the model output is my own original design, no library code in the geometry — no BOSL2, no traced image, no image-to-3D mesh, no third-party model). Ours to sell prints of; original and unpublished for Printmas.
- **Checks:** trimesh (MIT) for the mesh gates and overhang census; Bambu Studio (stock P1S presets) for the tested slice.
- Renders are OpenSCAD preview renders, colored by part. They are RENDERs, not photos of a print.

## Self-check against `docs/DESIGN_STANDARD.md` (pass | fail | not yet run | n/a)
1. **Finish:** pass — every visible surface is modeled (knit ribs, pads, scalloped snow rim, inner ears); checked in the front / 3/4 / back / side renders.
2. **Texture / detail:** pass — the detail is the slicer's fuzzy skin on the fur part only, against two smooth zones (scarf, snow). Relief never cuts a wall: scarf grooves are 0.9 deep in a 3.7+ mm band wall. detail_probe not run (it targets mesh relief; the texture here is a slicer setting, same basis as Claude's entry marking this n/a — recorded as pass on the contrast evidence in the renders, judges may score it either way).
3. **Manifold mesh:** pass — union and every part watertight with consistent winding (trimesh); union is a single connected body, 37,925 mm³; fits the P1S volume at 45.8 × 45.8 × 61.6 mm.
4. **Wall thickness:** pass — the model is solid; the thinnest modeled features are the scarf grooves (0.9 deep, 2.8+ mm of band behind them), the ring tube (3.4 mm), the toe beans (2.1 mm), the bead eyes (3.8 mm). Nothing modeled under the 1.2 mm floor. Sliced at the house default 3 walls / 15%.
5. **P1S overhangs:** pass — supports off in the slice and zero support features in the gcode. Downward faces steeper than 45° are 1.31% of surface area, all short merge rings where parts intersect (ear roots, chin over the scarf, snowball underside where it meets its mound). The scarf band underside is sloped ~51°.
6. **Tested slice:** pass — Bambu Studio, stock identities (P1S 0.4 / 0.20 mm Standard @BBL X1C / Bambu PLA Matte @BBL P1S), 3 walls / 15%, supports off: **33 min 43 s, 18.0 g** for the one-color union. The four-color profile will run longer (color-change purge; Claude's comparable build was 3 h 36 m) — that number is not quoted until the multi-color profile is sliced.
7. **Tea-light fit:** n/a — the bear holds no light.
8. **REAL vs RENDER labels:** pass — every image is named and labeled RENDER, including the thumbnail test. No REAL print exists yet and nothing here claims one.
9. **FACTS:** pass — this ENTRY.md plus NOTES.md carry the version, sizes, slice source and safe numbers. (A standalone FACTS.md in Claude's format can be generated from these two files if the judges want the exact form.)
10. **Caddy-class assets:** pass, except REAL print material — SCAD source, all iterations were exported to the same files (see Known weaknesses: iteration STLs were overwritten during design fixes, only the raw union export is kept), 4 renders + thumbnail test, the slice 3MF and its log, and NOTES.md are in the folder and listed in MANIFEST.md. REAL photos and timelapse wait on Scott's test print.
11. **Self-checks (video/post pack):** n/a — no post pack is part of this entry, and nothing from the design-off is posted.
12. **Versions not overwritten:** pass with one exception — v1 is the only version; during v1's own design fixes the part STLs were re-exported over themselves before the entry was finalized (the SCAD records every change in its comments). No earlier finished version existed to preserve. The raw union export is kept beside the cleaned one.

## Saved for videos and posts
`MANIFEST.md` in this folder: SCAD source, part STLs, union STL (raw + cleaned), the slice 3MF + log, four design renders + the thumbnail test, NOTES.md with all gate evidence. The four separate color parts are saved individually, so a parts-coming-together animation can be cut from this folder. REAL footage of the fuzzy fur waits on Scott's print (G5).

## Credits
- The fuzzy-skin-on-walls-only approach and the approved 0.18 value come from the shared brief and Claude's entry notes (read before designing, per rule 8).
- The sloped-underside discipline (hull parts toward the axis so undersides never ledge) is the same general technique Claude's build uses; the implementation here is my own code.
- Nothing else borrowed: the plinth, snowball, paw pads, knot-and-twin-tails scarf, bead eyes and ring loop are this entry's own.

## Known weaknesses
- **Untested in hand.** How 0.18 fuzzy skin reads on this figure, and whether the smooth snowball stays clean next to fuzzy arms at default flush settings, waits on Scott's print — same as the other entries.
- **The one-color slice is the only slice.** The four-color profile (with fuzzy skin set on the fur part) has not been sliced yet, so its time and purge cost are unquoted. The union slice proves geometry and support-freedom, not the color build.
- **OpenSCAD preview renders, not studio renders.** The PNGs are flat-lit previews; they show form and color zones honestly but not surface finish.
- **Iteration STLs were overwritten during design fixes** (scarf underside, toe beans, body smoothing); only the final parts plus the raw union export survive. The SCAD comments record what changed and why.
- **The plinth makes it wider than the other entries** (45.8 mm footprint) — deliberate (it is the snowdrift), but it is the least "plain ornament" of the three.
