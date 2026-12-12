# OnBrandCraftz business card v2: two glued halves, multicolour (Dec 11 2026, ET)

Status: FINAL v2. Replaces the one-piece card after Scott's test print (small words mushy, back face rough).
Not test-printed yet. Images are RENDERS. QR opens https://onbrandcraftz.com/card.

## What it is
- Two halves, each 89 x 51 x 0.8 mm, glued back to back into one 1.6 mm card. 3 mm round corners.
- Each half prints FACE DOWN on the plate, so both faces get the smooth plate finish.
- Front: white striped OBC mark on navy, ONBRANDCRAFTZ in gray under it.
- Back: white panel inside a 2 mm navy border, navy QR on the left, navy "SCAN TO / SHOP / ALL OUR / LINKS" on the right.
- Multicolour: each colour is its own body. The face artwork is a flush inlay 0.6 mm (3 layers) deep, with one
  white backing layer (0.2 mm) behind it. White is never printed thin over navy, so no navy shows through.
- Alignment: 3 pins (2.4 mm wide, 0.4 mm tall) on the back half's glue side drop into 3 holes (2.9 mm, 0.4 mm
  deep) in the front half's glue side. Uneven layout, so the halves fit only the right way round. Both are on
  the top surface, so no supports. Checked: with the pins in the holes, the halves do not overlap anywhere.
- The edge: navy, with a thin white line around the middle where the white backing layers meet.

## Text (fix for the mushy small words)
- Small words: 3.6 mm capital height (was about 2.4 mm for ALL OUR LINKS), in Archivo Black (OFL), a heavy
  font. Its upright strokes are about 1.16 mm wide (old: about 0.74 mm). No letter piece is thinner than 0.8 mm.
- "ALL OUR LINKS" is split over two lines so it can be that big.
- SHOP: 7 mm capitals. ONBRANDCRAFTZ: 3.6 mm capitals.
- Logo stripes widened from 0.7 to 0.8 mm.

## Colours and slots
Slot 1 navy, slot 2 white, slot 3 gray. The STLs and 3MFs store which slot each body uses, not the colour itself.
- Front: front_navy (slot 1), front_white (slot 2), front_gray (slot 3).
- Back: back_navy (slot 1), back_white (slot 2). The back uses no gray.

## Files
- front_8up_P1S.3mf / back_8up_P1S.3mf: a full plate of 8 halves (2 x 4), parts split and on slots 1-3, placed
  clear of the P1S's front-left keep-out corner and the prime tower corner.
- front_1card_P1S.3mf / back_1card_P1S.3mf: one card each, for a test.
- front_navy.stl, front_white.stl, front_gray.stl, back_navy.stl, back_white.stl: one STL per colour body.
  To use the STLs: select all of one half's STLs, drag into Bambu Studio together, answer Yes to one object
  with multiple parts, set each part's filament.
- build_card_halves.py rebuilds everything: python3 build_card_halves.py --url https://onbrandcraftz.com/card --out DIR

## Checks
- QR: version 3, ECC M, 29 modules at 1.24 mm, 4.5-module white quiet zone. Decodes to exactly
  https://onbrandcraftz.com/card (zbar and OpenCV) from the flat artwork and the Blender render, including
  blurred, low-contrast, tilted and small-image copies.
- Mesh gate: every colour body is watertight and PASSED. Each half as one object PASSED with 0 overhang.
- Slicer (PrusaSlicer, P1S-equivalent, 0.2 mm): both halves print clean, no supports, full height.
- Bambu Studio could not be run here, so the 3MFs were built by our own tool (the same one used to send jobs
  to Bambu Studio before) and have not been opened in Bambu Studio for this card.

## Grams and time (estimates)
| | Front half | Back half |
|---|---|---|
| Filament per card | 4.5 g (navy 3.0, white 1.4, gray 0.1) | 4.5 g (navy 1.1, white 3.4) |
| Plate of 8, filament | 36.1 g (navy 23.9, white 11.3, gray 0.7) | 36.2 g (navy 8.7, white 27.3) |
| Filament swaps per plate | about 7 | about 3 |
| Purge + prime tower per plate | about 4-6 g | about 2-3 g |
| Print time, plate of 8 | about 2 to 2.5 h | about 1 h 45 min to 2 h |
- Filament is PrusaSlicer. PrusaSlicer's one-colour time is 1 h 7 min (8 fronts) and 1 h 5 min (8 backs),
  but on the old one-piece card Bambu Studio's estimate (Benson's MakerWorld profile: 6 cards, 2.4 h, 61 g)
  was about twice PrusaSlicer's, because of the swaps, the prime tower and the shop's slower outer walls.
  The times above use that ratio. Bambu Studio will show the real number when the plate is sliced.
- Purge is worked out from Bambu's flush volumes on an earlier 3-colour job of ours (dark to white about
  550 mm3 per swap), and matches the old card (about 7 g over plain filament for 6 cards).
- Swaps don't grow with the number of cards: a plate of 8 costs the same swaps as 1 card.
- Gray costs 4 of the front's 7 swaps and about 2 g of purge per plate, for 0.7 g of gray text.

## Gluing
- Thin, even layer of CA gel or 2-part epoxy, kept a few mm in from the edges so nothing squeezes out onto the edge.
- Pins into holes, press flat under something heavy until set.

## Finish
- Textured PEI gives a matte textured face; a smooth plate gives a glossy face.
- Plain or matte PLA, not silk: silk can glare under a phone light and make the QR harder to scan.

## Disclosure
Designed by Claude (AI) in code for OnBrandCraftz.
