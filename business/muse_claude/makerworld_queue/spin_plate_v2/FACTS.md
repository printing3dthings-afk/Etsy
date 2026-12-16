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
