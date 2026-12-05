# Urban Kid v4: the shoes rebuilt (2026-12-04)

**Not accepted.** Scott, 2026-12-05: "The urban kids shoes do not look right. Have benson retry to fix
them." Kept as it is, not built on. Benson is redoing the shoes from his source; brief:
`business/muse_claude/threads/2026-12-05_urban-kid-shoes-to-benson.md` on main.

v3 (`../v3_hunyuan/`) is kept as it was. v4 changes only the shoes and the base's thickness.
Everything above the ankles is v3's: the face, the OBC nameplate and chain, and the OBC badge on
the back of the cap. All of it is built by v3's own `build.py`, unchanged.

**Status: not printed.** Every image is a RENDER (design review, not a photo). **Licence:**
Benson's Hunyuan3D mesh. Scott, 2026-11-26: "Use it as is. Put it on my private for now." So v4,
like v3, is for Sjack7 PRIVATE only: not public, not listed, not in posts. See
`../v3_hunyuan/README.md` for the licence reading.

## Why
Greg's QA of v3 (`business/muse_claude/GREG_BRIEF_2026-12-01.md`, section 2, on main): "The v3
shoes fail QA. The upper half passes." His nine fixes, and what v4 does about each:

| # | Greg's fix | v4 |
|---|---|---|
| 1 | Stop burying the sole (3.0 mm sink) | The figure stays in v3's frame. The base is 7.5 mm, not 10, so the feet go 0.5 mm into it. The cupsole stands **3.25 mm** above the base. |
| 2 | A hard sole line: step 0.8 tall, 0.6 deep, 0.2–0.3 chamfer | The upper sits **0.6 mm** inside the sole's outline: a ledge all the way round, its edge cut by a **0.25 mm** chamfer at 45°. The side wall stands 2.2 mm above the 0.8 mm reveal. No fillet. |
| 3 | Toe-cap seam, 0.6 deep or 0.6 proud | A ridge **1.0 wide, 0.6 proud** across the toe box. |
| 4 | Four lace bars 0.8–1.0 wide, 0.6–0.8 proud; eyelets 0.8 × 0.5 | **Four** bars, **0.9 wide, 0.7 proud**, following the tongue's curve. An eyelet dimple **0.8 across, 0.5 deep** at each end. |
| 5 | Refine the shoe region to 0.30–0.35 mm | v3's face stage already splits the whole figure to 0.35 mm. The new sole, toe box and laces are clean solids, so nothing coarse is left. |
| 6 | No unsharp mask alone | None on the shoes. The seams are real geometry. |
| 7 | One piece, with an 0.8 mm reveal at the disc | One piece. The sole's bottom 0.8 mm steps in at 45°, so the union can't round the sole into the disc. |
| 8 | Slicer: 0.12, elephant foot 0.15, seam at the back, 3–4 walls | In the slice: **0.12 mm** Fine, elephant-foot compensation **0.15**, seam **back**, **4 walls**, PLA Matte, textured PEI, tree supports (read back from the file). |
| 9 | Match left and right (v3: about 38 × 18 and 29 × 17 mm) | Both feet stand on **the same sole and toe box**: 38.5 × 19.6 mm, toe box 16.5 mm tall at the instep. Each is laid along its own foot's direction, heel where v3's heel was. |

## How the shoes are built (`build_v4.py`)
Each foot gets a frame along the direction its toe points (measured on v3's footprints). In it:
- **Sole:** the hull of a heel circle (7.6 mm) and a toe circle (9.8 mm).
- **Toe box and tongue:** a hull of half-ellipse cross-sections from the instep to the toe.
- **Laces, seam, eyelets:** built on that surface.

In front of each ankle, v3's boot is cut away by a plane leaning back 20°, so the new toe box is
the surface. Two earlier tries are recorded in the code:
- **A hull a few mm outside the toe box:** its cut ran almost along the boot's surface and left
  flaps 0.25 mm thick. print_fidelity flagged five of them.
- **A rolled collar along the join:** with the planar cut it ran up the cut's sides as stray
  rods, so it is off (`COLLAR = False`).

Run `python3 build_v4.py`: about 30 s; it writes `out/urban_kid_v4_one_piece.stl` (not in git,
65 MB+, see `.gitignore`).

## Checks
- **product_gate** (`checks/gate_onepiece.txt`): passes everything except
  `no_unsupported_overhang`, which fails by design because the figure prints on tree supports,
  as v3 did.
  - One body, closed.
  - min_wall: 1st percentile 2.29 mm.
  - Flat base: 63.6 cm² of contact.
  - Centre of mass over the base.
- **print_fidelity at 0.12 mm** on the changed region, the bottom 40 mm
  (`checks/fidelity_lower.txt`): **0 flagged**. Dropped 0.03 mm³ in all, nothing over 0.12 mm
  wide. The upper half is v3's, which passed at 0.12 with nothing flagged.
- **fragility** (bottom 40 mm, `checks/fragility_lower.txt`): 0 slender runs.

## Slice
`gcode/urban_kid_v4_one_piece_fine.gcode.3mf` (Bambu Studio, P1S 0.4, settings as fix 8):
**8 h 50 m 56 s, 168.9 g, of which 94.3 g is support**, 1583 layers (`checks/slice_fine.txt`).
v3 was 8 h 14 m and 157.0 g.

## Images (all RENDER)
- `urban_kid_v4_review_RENDER.jpg`: three-quarter, shoe close-up, back with the cap badge.
- `images/v4_one_piece_RENDER_*.png`: front, three-quarter, top.
- `images/v4_one_piece_back_RENDER.png`: the back, with the OBC badge on the cap.
- `images/v4_shoes_closeup_az*_RENDER.png`: the shoes from three sides.

## Known look, for Greg's QA
Above each new toe box, v3's trouser hem and boot shaft remain, cut flat by the plane. On the
left foot (the one turned out) more of the old boot shows behind the laces than on the right.
The first lace bar on each foot sits right at the cut.

## Design Standard (Claude): Urban Kid v4, 2026-12-04

```
1 Highest-standard finish: pass (sole, welt ledge, toe seam, laces, eyelets on both shoes)
2 Texture / detail (detail_probe): pass (product_gate rugosity 1.04, light relief, at or above corpus p25)
3 Manifold mesh (mesh_gate): pass (1 body, closed, winding consistent)
4 Wall thickness: pass (min_wall 1st pct 2.29 mm)
5 P1S printability / overhangs: pass with tree supports (the overhang check fails by design, as v3)
6 Tested slice (bambu_slice): pass (gcode/urban_kid_v4_one_piece_fine.gcode.3mf)
7 Tea-light fit, battery LED only: n/a
8 REAL vs RENDER labels: pass (all RENDER)
9 FACTS (this README): pass
10 Caddy-class assets + MANIFEST: waiting on Scott REAL (test print owed)
11 QA_SELF_CHECK: n/a
12 Versions not overwritten: pass (v3 kept)
```
