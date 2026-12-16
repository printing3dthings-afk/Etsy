# Spin Plate v2, BB Bearing Turntable: facts (Claude, Dec 16, 2026)

The full-size remake of the Spin Plate. The old Spin Plate (MakerWorld 3798351) was a sliding V-track that turned by hand but did not spin freely. v2 rolls on 6 mm BBs between two grooves, held in by a snap ring, so it stays one piece.

- Source: `source/build_full.py`, built on the coupon design (`source/build_coupon.py`, Dec 14, and `source/DESIGN.md`). Fit numbers: `source/budget_full_output.txt`.
- Ring fit: Scott printed the test coupon and picked ring 2 on Dec 16 ("Ring 2 was best"). Ring 2 is the snug ring, 0.05 mm side gap in the wall groove. The main ring here (2 nicks) uses that gap. A spare ring with 1 nick (0.15 mm gap, 0.1 mm looser) is included in case the snug fit is too tight at this larger size.
- Race: same cross-section as the coupon (two 90 degree V-grooves, 2.4 mm deep), now 47.1 mm pitch radius with 48 BBs (7.7 mm spare room round the race).
- Sizes: top 100 mm across (same as v1), base 108.8 mm across and 14.1 mm tall, top plate 7.5 mm thick and prints top face down for a smooth bed-face top.
- Fit check (`budget_full_output.txt`): all checks pass. Ring sits 0.95 mm into the wall groove, 0.80 mm over the top's lip; running gaps 0.70 mm; ring only needs a 1.05 mm squeeze to fit in.
- Interference check with the parts put together in the model: base, top, ring and BBs touch nowhere (0 overlap).
- OBC engraved under the base, reads the right way when you turn the base over.
- Colours in the renders and the 3MF files: base blue #5B8FB9, top white #FFFFFF, both rings orange #F08A4B. One plate per colour, so no filament swaps and no prime tower.
- Print checks Dec 16: mesh check PASSED (4 bodies); PrusaSlicer P1S 0.20 mm PLA: 0 support moves, 0 overhang perimeters, full height. All parts about 67 g, about 1 h 33 min (PrusaSlicer estimate).
- Needs 48 BBs, 6 mm (not printed). Plastic airsoft BBs: Scott's coupon used plastic BBs and its top spun freely (Scott, Dec 16: "Yes spins freely. Plastic"). The fit check also passes with BBs at 5.95 mm, the size airsoft BBs are usually sold as (`source/budget_full_output.txt`, second run).
- Images are RENDERS. Not printed yet at full size.

Not known until it is printed: whether the 0.05 mm ring fit holds at about twice the coupon's diameter, and how freely it spins under a load. Not claimed: how much weight it carries (2 kg is only 0.41 N per BB, but wear on plastic BBs is unproven); any printer but the P1S.

## Three sizes (Dec 16, 2026)

Scott, Dec 16: "I want 3 sizes of this on the same profile just different print profiles. Also the instruction images that show you how they go together" and "I want one of the sizes to be almost the size of the build plate".

Every size keeps the bearing Scott tested: the same groove and snap-ring cross-sections, 6 mm plastic airsoft BBs and ring 2's 0.05 mm fit. Only the race radius and the BB count change (`source/build_sizes.py`). Not scaled.

| Size | Top | Base | BBs | PrusaSlicer, all 4 plates |
|---|---|---|---|---|
| Small (the profile already up) | 100 mm | 108.8 mm | 48 | about 67 g, 1 h 33 min |
| Medium | 150.6 mm | 159.4 mm | 75 | about 137 g, 3 h 0 min |
| Large | 225 mm | 233.8 mm | 114 | about 285 g, 6 h 0 min |

- Large per plate (PrusaSlicer): base 137 g, 2 h 57 min; top 142.5 g, 2 h 49 min; ring 2.8 g, 6 min; spare ring 2.7 g, 6 min. Medium: base 67.8 g, 1 h 32 min; top 65.6 g, 1 h 21 min; rings 1.9 g, 4 min each.
- Large base with a 5 mm brim is 243.8 mm across, 6.1 mm from each bed edge, clear of the P1S front-left keep-out area.
- Fit check (`source/budget_sizes_output.txt`), run for 6.00 and 5.95 mm BBs: all pass for all three sizes. Room left round the race: medium 4.8 to 8.5 mm, large 4.6 to 10.3 mm (wanted 3 to 12).
- Top stiffness: the top rests on the BBs only round its rim. Counting only its solid top and bottom skins, 5 kg on the centre of the 225 mm top bends it about 0.4 mm, against a 3.19 mm gap to the base. No ribs or extra thickness needed.
- Plastic BBs at large size: 2 kg spread over 114 BBs is 0.17 N each, less than the 100 mm size (0.41 N). Wear over time is unproven.
- Parts put together in the model touch nowhere (0 overlap) at both new sizes. Mesh check PASSED for every part. PrusaSlicer: 0 support moves, 0 overhang perimeters, full height for every part.
- Each size prints as 4 one-colour plates: blue base, white top, orange 2-nick ring, and an optional orange 1-nick spare ring. At 150 mm and up the two rings don't fit side by side on one plate.
- Warping is the main risk at 225 mm: the base and top are 228 to 234 mm solid PLA discs. Print them in PLA with a 5 mm brim on a clean plate. Not proven in print yet.
- Instruction images: one card per size with three step pictures (base and BBs, top on, ring going in), plus a picture of all three sizes side by side. All are RENDERS.
