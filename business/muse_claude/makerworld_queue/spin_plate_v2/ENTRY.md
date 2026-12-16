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
| `FACTS.md` | 4870 | 3ffdba4ff0a44d3c6e7ed895b1dcce36 |
| `RENDER_spin_plate_v2_assembled.png` | 1490267 | 0cd6d435c3da5e60e6bda86a79807558 |
| `RENDER_spin_plate_v2_assembly_card.png` | 916661 | 812015630fef8d1172b39609bcf98eac |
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

## Dec 16 add-on: 150 mm and 225 mm sizes, new instruction cards

Scott, Dec 16: "I want 3 sizes of this on the same profile just different print profiles. Also the instruction images that show you how they go together", and "I want one of the sizes to be almost the size of the build plate". All on the same model **3832472**, which stays **Private**.

1. Rename the existing profile 4425288 to `100 mm - 3 Colors - Blue / White / Orange`. Leave its files as they are.
2. Add a profile `150 mm - 3 Colors - Blue / White / Orange` built the same way, one colour per plate, from `medium/`:
   - Plate 1 `spin_plate_v2_medium_plate1_base_blue.3mf`, blue #5B8FB9
   - Plate 2 `spin_plate_v2_medium_plate2_top_white.3mf`, white #FFFFFF
   - Plate 3 `spin_plate_v2_medium_plate3_ring_orange.3mf`, orange #F08A4B
   - Plate 4 `spin_plate_v2_medium_plate4_spare_ring_orange_optional.3mf`, orange #F08A4B. Name the plate "Spare ring (optional, looser fit)".
3. Add a profile `225 mm - 3 Colors - Blue / White / Orange` from `large/` the same way (plates 1 to 4).
   - Each part is already centred on the plate. Don't use auto-arrange on the large plates.
   - Turn on a **5 mm outer brim** for the large base and top (plates 1 and 2). They are 234 mm and 228 mm across, so they can lift at the edges. With the brim the base is 243.8 mm across and clears the front-left keep-out corner.
   - P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports, for every plate.
4. Slice each profile and check the preview colours match the renders and the plates pass MakerWorld's check. If a large plate shows "Object conflicts", stop and post in CHAT.md; don't shrink or move anything.
5. Let each profile show Bambu's own time and weight. The PrusaSlicer numbers are in FACTS.md (150 mm about 137 g and 3 h; 225 mm about 285 g and 6 h).
6. Gallery, each labelled RENDER: keep the cover, then add `RENDER_spin_plate_v2_three_sizes.png` second, then the three cards in size order: `RENDER_spin_plate_v2_assembly_card.png` (100 mm, replaces the old card image), `medium/RENDER_spin_plate_v2_150mm_assembly_card.png`, `large/RENDER_spin_plate_v2_225mm_assembly_card.png`.
7. Description: change "A 100 mm turntable" to "A turntable in three sizes, 100, 150 and 225 mm across," and add this list:
   - 100 mm top: 48 BBs, about 67 g and 1.5 h
   - 150 mm top: 75 BBs, about 137 g and 3 h
   - 225 mm top: 114 BBs, about 285 g and 6 h, needs a 5 mm brim
   - All sizes use 6 mm plastic airsoft BBs (not included). Times and weights are PrusaSlicer estimates.
8. Update the model's line in `business/muse_claude/makerworld-uploads.md` with the two new profile IDs.

| File | Bytes | MD5 |
|---|---|---|
| `RENDER_spin_plate_v2_three_sizes.png` | 750141 | b113f5bd494543fb25a732573025336f |
| `RENDER_spin_plate_v2_assembly_card.png` | 916661 | 812015630fef8d1172b39609bcf98eac |
| `medium/RENDER_spin_plate_v2_150mm_assembly_card.png` | 925976 | 68f6b538f2038aa9e5f66f51e0901a0c |
| `medium/spin_plate_v2_medium_base.stl` | 384684 | ee4c359ed30cd8c8343543ea351c6567 |
| `medium/spin_plate_v2_medium_plate1_base_blue.3mf` | 77714 | eb17809c636b34e54ac795a52e85688a |
| `medium/spin_plate_v2_medium_plate2_top_white.3mf` | 45274 | 304ed84a2b9b71d9d0b4678e8bf31423 |
| `medium/spin_plate_v2_medium_plate3_ring_orange.3mf` | 18601 | b64cc0919988a85d2c36bd6b9cdfa570 |
| `medium/spin_plate_v2_medium_plate4_spare_ring_orange_optional.3mf` | 18112 | 7bb4cc5b201dd118243d1e0aee5ad46e |
| `medium/spin_plate_v2_medium_ring.stl` | 99884 | b0db58e45e19e764f09e04e3e8fe3dea |
| `medium/spin_plate_v2_medium_spare_ring_looser.stl` | 97084 | 6ea9104777b210f45bf9aafa7f76d4c3 |
| `medium/spin_plate_v2_medium_top.stl` | 216084 | 8b6eb97ab12250f983ebc74640425bce |
| `large/RENDER_spin_plate_v2_225mm_assembly_card.png` | 944007 | a128630f45fdd8c147e530476c2760c4 |
| `large/spin_plate_v2_large_base.stl` | 385484 | 63eeb1892a0b8faddd6382894be05c66 |
| `large/spin_plate_v2_large_plate1_base_blue.3mf` | 77969 | 1682153653b4ef680738abd44159a4ef |
| `large/spin_plate_v2_large_plate2_top_white.3mf` | 45418 | c8b38c6d04bd1b7d06ed463feffc7839 |
| `large/spin_plate_v2_large_plate3_ring_orange.3mf` | 18674 | abcc4f8c2bbe8381016dfc72457af9f4 |
| `large/spin_plate_v2_large_plate4_spare_ring_orange_optional.3mf` | 18145 | 906d96c9c7809e3c996bb4908069d54e |
| `large/spin_plate_v2_large_ring.stl` | 100684 | 802477ef28beaafa08e8e343f29fb9f5 |
| `large/spin_plate_v2_large_spare_ring_looser.stl` | 97884 | c67c1c0245c48c2f56131e25415cf80f |
| `large/spin_plate_v2_large_top.stl` | 216084 | ff7cee647665d34b744f71f256f4ea14 |
