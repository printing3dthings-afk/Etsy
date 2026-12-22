# Bundled Up Family Ornament (parametric, 4 colours)

- Asked for by Scott, Dec 22 2026: "We need to have customizable family ornaments made ... customizable by choosing how many adults and kids plus names." Later the same morning: "This is for me to give as gifts." Target: printed by Dec 24.
- Category: UNIQUE (personalised gift). Original OnBrandCraftz design drawn in code: a family in red stocking caps with each name on the cap cuff, grown-ups at the back, kids in front, a snowbank with a ribbon banner (family name and year) and a star hanger. Scott's three reference photos set the idea only; no layout, character or artwork was copied from them.
- One-line differentiator: one script turns any family (1 to 4 grown-ups, 0 to 6 kids) into a print-ready 4-colour face-down file in under a minute, with name sizes checked for print.

## How to make one
`python3 family_ornament.py SPEC.json OUTDIR SLUG` (see `example_2_adults_3_kids.json`). Per person: name, role (adult or kid), optional hair (long), hair_colour (dark or white), beard (dark or white), glasses. Optional family name and year.
Several ornaments on one plate: `python3 make_plate.py OUT_multicolour.3mf DIR/SLUG DIR/SLUG ...` (the plate shares the colour swaps).
Real family names stay in the shared folder only, never in the public repo or Benson's queue.

## Size and print
- Thickness 3.4 mm (the village ornaments at 3.6 mm printed clean, Dec 20). 2 grown-ups + 3 kids: 77 x 101 mm. 4 + 6: 125 x 122 mm. Widest allowed 125 mm.
- Face down on textured PEI (the front is the bed face, so the model is mirrored). No supports. Colour only in the first 0.6 mm (3 layers). Hanger hole 4 mm through the star.
- Slots: 1 white #FFFFFF (body, cuffs, pompoms, snow, banner letters), 2 red #C8102E (caps, sweaters, banner, cheeks), 3 skin #E8B996 (faces; render colour, Scott picks the real filament), 4 navy #0C2340 (outlines, eyes, names, dark hair and beards).
- PrusaSlicer, one colour, 0.20 mm, 15 %: 2+3 family 23 min / 15.5 g; 4+6 family 48 min / 34.9 g; coupon 15 min / 10.4 g.
- Colour swaps (colour_cost.py): 10 per plate whatever is on it, about 17.5 min and 4.5 g. 4+6 alone: 1.37 x, PASSED. 2+3 alone: 1.75 x, FAIL. First plate (coupon + 2+3): 1.45 x, PASSED. So put two or more ornaments on a plate; three 2+3 families on one plate come to about 70 + 17.5 min.
- Checks: every body watertight, colour volumes add up to the one-colour volume; mesh_gate --overhang --thickness PASSED (2+3, 4+6, coupon); virtual_printer support_moves 0, overhang_perimeters 0, geometry dropped false, height shortfall 0 on all three and the first plate. The only overhang note is the 0.4 mm elephant-foot chamfer on the first two layers (same as the glow plates).
- `first_plate_one_colour_TIMING_ONLY.stl` is only for the time check (8 zero-area faces from joining two meshes); never print or upload it.

## Names and text
- Font Lilita One (OFL, commercial use OK). Measured Dec 22: at 3.4 mm caps 3 % of its strokes are under 0.8 mm (2 lines), at 3.0 mm 15 %. So names are 3.4 to 3.8 mm caps; 3.4 is the floor until the coupon print.
- Condensed fonts were tried and dropped: Bebas Neue and Anton lose 60 to 98 % of their strokes under 0.8 mm at 3 to 4 mm caps.
- A long name widens only its own cap cuff (up to 7 mm). At 3.4 mm that fits about 9 letters for a grown-up (Elizabeth, Sebastian) and 7 for a kid (William, Juliana). Longer names are refused with a message to use a nickname; at most 10 characters in any case. Letters A-Z, space, hyphen, apostrophe, full stop.
- Banner: family name 3.8 to 5.0 mm caps, year 3.8 mm, white letters in red.

## Our mark
OBC cut 0.4 mm into the back, 3.4 mm caps (Russo One), low on the snowbank, reading right from behind. Not under the base: the bed face is the front of the ornament.

## Quality check: passed (judged on renders, not a print)
- Details a buyer can name: (1) cartoon faces with eyes, 1 mm highlights, smile and rosy cheeks; (2) options per person: long hair, beard, glasses, dark or white hair; (3) names on the cap cuffs plus a ribbon banner with family name and year; (4) knit-sweater zigzag, pompoms, snowbank and star hanger; (5) navy outline round every shape, like a sticker.
- Compared with Scott's three reference photos (a printed-acrylic village family, a resin family in tangled lights, a resin wreath family). Those are painted resin and full-colour acrylic; ours is a 4-colour flat print, so it is simpler in shading and has no sculpted relief. Download counts were not checked (gift, not a listing).
- Thumbnail test at 300 px: faces, names and banner read.

## Not checked (never printed)
- Print status: render only, never printed.
- Whether 3.4 mm names stay crisp on textured PEI, and whether 2.6 or 3.0 mm would (the coupon answers both).
- Whether the 1.0 mm eye highlights and 0.8 mm outlines print clean or bleed.
- Whether 0.6 mm of red or skin over white looks solid.
- Skin tone: one filament for every face on a plate (4 AMS slots). A family with mixed skin tones would need a fifth colour.

## First print plan
1. Print `first_plate_multicolour.3mf`: the coupon and the 2+3 example on one plate, about 39 min plus about 17 min of colour swaps, about 30 g. Layer by layer (not by object), so the two share the swaps.
2. Check on the coupon: which ELIZABETH size is the smallest that reads cleanly; are the eyes, highlights, glasses and smile crisp; do the outlines bleed into the faces; is the red solid.
3. If 3.4 reads well, print the gift families straight away, two or three to a plate. If 3.0 also reads well, the floor can drop to 3.0 and longer names fit.
4. Photos: the ornament hanging on the tree (front light), a close-up of one face and name, and the coupon flat.

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use. Images named RENDER_ are renders, not photos; PREVIEW_ images are flat colour drawings.
