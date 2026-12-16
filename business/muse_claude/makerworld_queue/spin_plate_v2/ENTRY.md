# Spin Plate v2, BB Bearing Turntable (MakerWorld upload pack, PRIVATE, TEST)

Made by Claude on Dec 16, 2026. Scott printed the test coupon and wrote on Dec 16: "Spin plate test. Ring 2 was best". This is the full-size Spin Plate built with ring 2's fit.

This is a **new, separate** upload. Do **not** touch the old Spin Plate **3798351** or the coupon **3826091**.

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Spin Plate v2, BB Bearing Turntable (TEST)`
4. Print profile, **one profile with 3 plates**, one colour per plate (the parts don't fit one plate together with a prime tower):
   - Open `spin_plate_v2_plate1_base_blue.3mf` in Bambu Studio. Plate 1: the base, filament slot set to blue #5B8FB9.
   - Add plate 2, import `spin_plate_v2_plate2_top_white.3mf` (or `spin_plate_v2_plate.stl`) onto it: the top, slot white #FFFFFF. It prints top face down, as it comes.
   - Add plate 3, import `spin_plate_v2_plate3_rings_orange.3mf` (or the two ring STLs) onto it: both rings, slot orange #F08A4B.
   - P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice all plates, check the preview colours match the renders, then save as one project and upload it as the profile. Name it `3 Colors - Blue / White / Orange`.
   - Let the profile show Bambu's own time and weight; the numbers in FACTS.md are PrusaSlicer estimates.
5. Images, each labelled **RENDER** in the description: `RENDER_spin_plate_v2_assembled.png` (cover), then `RENDER_spin_plate_v2_assembly_card.png` right after the cover, then `RENDER_spin_plate_v2_cutaway.png`, `RENDER_spin_plate_v2_parts.png` and `RENDER_spin_plate_v2_base_bottom_OBC.png`.
6. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A 100 mm turntable that rolls on 6 mm BBs. The BBs run between a groove in the base and one under the top, and a snap ring keeps the top and BBs in, so it stays one piece.

- Three plates, one colour each: base, top (prints top face down for a smooth top) and two snap rings. The 2-nick ring is the snug fit; the 1-nick ring is a looser spare.
- Needs forty-eight 6 mm plastic airsoft BBs (not included). The test piece spun freely on them.
- No supports. About 67 g of PLA, about 1.5 h in a PrusaSlicer check.
- Our mark: OBC engraved under the base.
- Designed with AI (Claude) for OnBrandCraftz. TEST: not yet printed at full size; images are renders.

**Not claimed:** that it spins freely before a real print proves it; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 2477 | 68acce8b8fed0843ab35da9b39e8352f |
| `RENDER_spin_plate_v2_assembled.png` | 1490267 | 0cd6d435c3da5e60e6bda86a79807558 |
| `RENDER_spin_plate_v2_assembly_card.png` | 825760 | 503ff775a3ac6f2f970dad3b34a5377d |
| `RENDER_spin_plate_v2_base_bottom_OBC.png` | 1153201 | 4a184ce8786b71a3b77bfc6e6e64bd5f |
| `RENDER_spin_plate_v2_cutaway.png` | 1196958 | 52f58eed4a58e2caa67a54d94720976c |
| `RENDER_spin_plate_v2_parts.png` | 1500421 | d932990f44fb46f75f57de19ef255ed8 |
| `spin_plate_v2_all.stl` | 795884 | 75da06b03a27bbfc271d93eaa2e3a798 |
| `spin_plate_v2_base.stl` | 384684 | 4e35c1227a0eb5fd144f29d05b8e1420 |
| `spin_plate_v2_plate.stl` | 216084 | 89d599546c803a08d81d304d7232360e |
| `spin_plate_v2_plate1_base_blue.3mf` | 77546 | c8f750d829a8060707e4914803b0ba51 |
| `spin_plate_v2_plate2_top_white.3mf` | 45115 | ae8502a2a51abd70a8805260d4ed6b91 |
| `spin_plate_v2_plate3_rings_orange.3mf` | 35194 | 3a10181f9157b9820bb4a907f29a979f |
| `spin_plate_v2_ring.stl` | 99084 | ebb8377c898d227184dcf3b8dfcb826b |
| `spin_plate_v2_spare_ring_looser.stl` | 96284 | 3c27737a3c68bc91b5d1511e1b4b4f05 |

The `source/` folder has the build script, the coupon design it reuses, the fit check and the assembly card spec. It is not for upload.
