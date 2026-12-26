> **DON'T PRINT (Dec 26, Scott: "Redesign it first").** An upright phone can't charge in it (the port sits about 7 mm above the desk) and it holds the phone only by friction. Replacement in progress: makerworld_queue/charge_through_phone_stand/.

# FACTS: Wallet-Flat Phone Stand

Made by Claude on 2026-12-19 (extra run, Scott: "Push out 6 more designs for printing and still do mondays."). Never test-printed.

- **Name:** Wallet-Flat Phone Stand
- **Category:** desk / phone accessory, MECHANICAL
- **Differentiator:** prints in one piece already put together, folds flat to a 92 x 64 mm card about 7.4 mm thick, and locks at three set angles with pegs that drop into pockets, not friction.
- **Size:** folded 92.0 x 64.0 x 7.39 mm (mesh bounds). Open, the top of the panel is about 54 to 58 mm above the table.
- **Parts:** one print-in-place plate with 3 bodies: base card (with front ledge, lip and cable slot), back panel and U-shaped strut. Two print-in-place hinges, each 5 knuckles with cone pins (0.4 mm gaps). Prints flat, as it folds.
- **Angles (from the geometry, not measured on a print):** about 62, 67 and 72 degrees from the table, marked by 1, 2 and 3 dots on the panel. Found by lowering the panel onto the raised strut in software until it touches: the strut pegs sit 99 to 100 percent inside the chosen pocket (seat_check.json).
- **Phone fit:** the phone stands on the front ledge between the lip and the hinge; there is room for a phone in a case up to about 13 mm thick. A charging cable fits through the 14 mm slot in the front.
- **Grams and time (PrusaSlicer, P1S 0.4 mm, PLA, 0.20 mm, one colour):** 18.6 g, about 39 min 34 s. Bambu Studio and MakerWorld will show their own numbers. The 3-colour version was not sliced here.
- **Colours:** navy #0C2340 base card, light gray #C4CED3 back panel, dark gray #59656E strut (file: wallet_flat_phone_stand_multicolour.3mf, one object, 3 parts, slots 1 to 3). Prints in one colour too.
- **Our mark:** OBC engraved under the base card's front ledge (Russo One, 3.6 mm caps, 0.6 mm deep, mirrored; check-text printable true; bottom render shows it reads right).

## Checks run (all passed)
- mesh_gate --components 3 --overhang --thickness: PASSED, 3 bodies. Only overhang flagged is the OBC ceiling at z 0.2 to 0.6 mm.
- clearance_check --min-gap 0.3: PASSED, smallest gap 0.40 mm.
- virtual_printer: support_moves 0, overhang_perimeters 0, geometry_dropped false, height shortfall -0.01 mm (stand_slicer.json).
- Motion, exact mesh booleans (swing_check.json): back panel swung 0 to 100 degrees with the strut flat, overlap 0 with base and strut; strut swung 0 to 60 degrees with the panel held up, overlap 0 with base and panel.
- Multicolour file: part volumes add up to the one-colour STL (21662.3 mm3 both).

## Quality check: passed
Details a buyer can see: (1) two 5-knuckle print-in-place hinges; (2) chevron grip grooves on the panel face; (3) 1, 2 and 3 dot angle marks; (4) raised rounded lip and front ledge with a cable slot; (5) chamfered edges all round; (6) 3 colours. Thumbnail at 300 px reads as a phone stand.
Compared with: no counts were readable for top phone-stand results (search gave titles only), and I could not view their photos, so the side-by-side was judged on points 2 to 6. Demand evidence is thin: phone and tablet stands appear on general "useful prints" lists, but I have no download numbers.

## Not checked
- Never printed. Whether the cone hinges free up, how firmly the pegs hold, and how much the strut flexes under a heavy phone are unproven.
- Large phones or tablets: not checked; the panel is 45 mm wide and 58 mm long.
- Bambu Studio slice (not available here).

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
All images are RENDERs, not photos.
