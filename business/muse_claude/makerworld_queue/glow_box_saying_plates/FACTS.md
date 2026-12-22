# Glow Box Saying Plates, set of 12 (two colours)

- Asked for by Scott, Dec 21 2026: "The 3d fuel plates that go in the box, I want more that size that are two color and have different sayings like moods or funny ones."
- Category: UNIQUE (accessory set for our Lithophane Glow Box v3, `makerworld_queue/lithophane_glow_box_v3/`).
- Differentiator: a ready-made set of 12 original two-colour message plates for one light box, each in two looks (glow letters or shadow letters), with the colour kept in the first 0.8 mm so each plate costs about 4 filament swaps. The interchangeable light boxes we found on MakerWorld and Printables ship a blank face or one or two themed faces (NXNnation "Interchangeable Face Light Box", MakerWorld 434488; Owl Amazing Crafts "The Interchangeable LightBox", MakerWorld 1658757; Printables 527813). Their pages show low counts, so demand for this category is not proven.

## Size and fit
- Each plate 100 x 60 x 3 mm, the same outer size and thickness as the 3D-Fuel panel. Scott, Dec 21: that panel "Fits cleanly" in his printed glow box v3.
- Plate corners rounded 1 mm, 0.3 mm chamfer on the front edge (elephant foot), 0.4 mm chamfer on the back edge. Both only make the plate smaller than the panel that fits.
- The box window shows the plate from 4 mm in at the sides and bottom and 5 mm in at the top (lid skirt). All art sits inside 6 to 94 mm across and 6 to 53 mm up.

## The 12 sayings (original wording, written for OnBrandCraftz)
1. TODAY'S MOOD / SUNNY (sun)
2. TODAY'S MOOD / STORMY (storm cloud, bolt, rain)
3. TODAY'S MOOD / SLEEPY (moon, Zz)
4. TODAY'S MOOD / SNACKY (bitten cookie)
5. FULLY CHARGED (full battery)
6. RECHARGING / back soon (battery with bolt)
7. BREWING... / please wait (steaming mug, progress bar)
8. ONE MORE PRINT / then bed (filament spool)
9. KNOCK FIRST / unless it's pizza (pizza slice)
10. BUSY / overthinking (thought bubble)
11. ON A ROLL / don't jinx it (two dice)
12. GROWING / at my own pace (sprout, our own SVG `assets/svg/originals/sprout-line.svg`)
No song lyrics, film lines, slogans or characters. They are short everyday phrases; a trademark search was not done.
All icons are drawn in code in `make_plates.py`, except the sprout (our own SVG).

## Two looks, same plate
- Glow letters: a navy face (0.8 mm) with the words, icon and frame cut out; the words and the whole body behind are white. Lit from behind, the words glow out of a dark plate. Light off: white words on navy.
- Shadow letters: a white plate with the words, icon and frame in navy, 0.8 mm deep in the face. Lit, the plate glows and the words read dark. Light off: navy words on white.
- Brand colours: navy #0C2340, white #FFFFFF.

## Print
- Face down on textured PEI (the face is the bed face, so the art is mirrored in the model and reads right on the plate). No supports.
- Colour by geometry, not by height: navy only in layers 1 to 4. colour_cost.py on all 24 files: 4 swaps each, about 7 min and 1.8 g extra, 1.32 x the one-colour time (gate 1.5 x): PASSED for every file.
- One colour, PrusaSlicer check of `knock_first_one_body.stl` at 15 % infill: 21 min 44 s, 15.7 g. The profile uses 100 % infill (set in the 3MF), so the real print is heavier: the solid plate is 17.96 cm3, about 22 g of PLA. Bambu Studio's slice is the real time.
- 100 % infill is set on the object in every 3MF (Dec 18 lesson: a light panel printed at sparse infill showed the infill pattern when lit).
- Layer height 0.20 mm. The face layers carry the detail, so there is nothing to gain from finer layers.
- Checks: every plate built watertight; `mesh_gate.py --overhang --thickness` PASSED on the test plate; `virtual_printer.py`: support_moves 0, overhang_perimeters 0, geometry dropped false, height shortfall 0. The navy parts are many separate letters by design (they sit inside the white body in one object), so mesh_gate's one-body count does not apply to them.
- Smallest text: the sub lines are 4.2 to 4.6 mm caps in Baloo 2 ExtraBold (catalog minimum 2.1 mm); headers 4.2 mm caps in Bungee (minimum 1.9 mm); big words 6.0 to 13 mm caps in Luckiest Guy (minimum 2.5 mm). Frame and rules 1.2 mm wide.

## Our mark
OBC is cut 0.4 mm into the back of every plate, 3.2 mm caps (Russo One, catalog minimum 3.0), centred in the top 5 mm strip that the lid skirt hides. Not on the front, because the front is the display face. In the hidden strip, the thinner spot can't glow through where anyone sees it.

## Quality check: passed (judged on renders, not a print)
- Details a buyer can name: (1) two-colour type in three sizes and two fonts, (2) a drawn icon on every plate that matches the saying, (3) a rounded 1.2 mm frame, plus header rules on the four mood plates and a progress bar on BREWING, (4) a textured front from the PEI plate.
- Compared with: NXNnation "Interchangeable Face Light Box" (MakerWorld 434488), Owl Amazing Crafts "The Interchangeable LightBox" (MakerWorld 1658757), Printables 527813 "Interchangeable Sign Light Box". I could read their pages but could not see their photos, so this is not a side-by-side of images. Their download counts were not labelled on the pages I could read.
- Thumbnail test at 300 px: the big word and icon read on every plate; the 4.2 mm sub lines get soft at that size.

## Not checked (never printed)
- Print status: render only, never printed.
- How much light 0.8 mm of navy PLA lets through. If the glow letters' navy face shows a blue glow when lit, the face needs to be deeper (1.0 to 1.2 mm costs one more swap per extra layer).
- Whether 3 mm of solid white glows evenly with the tea light (a point light 26 mm behind) or shows a hot spot. The Lamp Kit 001 disc should spread better.
- Colour bleed where navy and white meet on the first layer, and whether the 4.2 mm sub lines stay crisp on textured PEI.
- `DIAGRAM_backlight_glow_vs_shadow.png` is a drawing of the idea, not a render or a photo.

## First print plan
1. Print `knock_first_glow_multicolour.3mf` (about 25 to 30 min, about 24 g with the purge). It has the smallest text in the set and the most navy area, so it answers the two open questions at once.
2. Check: light off, are the white letters crisp and is the navy clean? Lit with the tea light and then the Lamp Kit, is the navy dark or does it glow blue? Is there a hot spot? Does it slide into the groove like the 3D-Fuel panel?
3. Then print `knock_first_shadow_multicolour.3mf` and compare the two looks side by side, lit.
4. Photos: cover (plate in the glow box, lit, in a dim room, 3:4 upright), the two looks side by side lit, close-up of the small text.

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
