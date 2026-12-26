# OBC Counter Review Stand (demo) v2, with tap sticker slot — FACTS

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.

Made 2026-12-16; v2 on 2026-12-26 adds a slot for a tap-to-review NFC sticker. Made as a demo stand to show local shops (barbers, salons, bakeries) what a custom 3D printed review stand looks like. It is one solid part, so no assembly card.

## What it is
- A wedge-shaped counter stand. The face leans back at 75 degrees.
- Face artwork in 3 colours, inlaid flush 1.0 mm (5 layers) into the face:
  - White: striped OBC mark, a QR panel, "SCAN ME".
  - Gray: frame line around the face and the "ONBRANDCRAFTZ" wordmark.
  - Navy: the body and the QR modules, which show through the white panel.
- QR code: https://onbrandcraftz.com/card (version 3, ECC M, 29 modules at 1.65 mm, 47.85 mm square, 4-module quiet zone). This is a demo link, not a review link. A customer version would point at that shop's review page.
- Back: grooved ribs and "OBC" engraved 0.6 mm.
- Tap sticker slot (v2): a 31 mm round well opened from the back, centred behind the QR, with 2.0 mm of plastic left in front. It takes the common round NTAG stickers: 25 mm (about 0.35 mm thick) and 30 mm (up to about 1.4 mm thick). A phone tapped on the QR reads the sticker. No sticker comes with the print; one is added for a shop's own review link. Not yet tested with a real sticker and phone.
- Rounded corners (8 mm).

## Size and print
- Standing: 100 x 42.2 x 135.2 mm (W x D x H).
- Prints face-down on the plate: 100 x 141.6 x 40.6 mm. No supports (mesh_gate PASSED, 0 cm2 overhang; slicer check: 0 support moves, 0 overhang perimeters).
- One-colour PrusaSlicer check: about 96.9 g PLA, about 2 h 10 min.
- 3 colours on a 4-slot AMS: about 11 colour changes in the first 5 layers. Bambu Studio could not be run here, so time and grams with purge are not measured. The v1 MakerWorld 3-colour profile showed 2.9 h and 109 g; v2 uses about 3 g less plastic, so expect about 2.9 h and about 106 g.
- Filament slots in the 3MF: 1 navy #0C2340, 2 white #FFFFFF, 3 gray #C4CED3. Colour bodies' volumes sum to the one-colour STL (0 overlap).
- The face takes the plate's texture: smooth PEI gives a glossy face, textured PEI a matte one.

## Our mark
- "OBC" is engraved on the BACK face, above the tap slot, not under the base. The base stands as a 75-degree wall during the print, and an engraving there needed supports. On the back it prints clean.

## Checks
- v2 face artwork is unchanged from v1. QR decodes (zbar and OpenCV) from the flat artwork, a blurred, low-contrast and tilted copy, the front and three-quarter renders, and a 300 px thumbnail of each. A simulated phone camera read it from 0.3 m to 2 m.
- 300 px thumbnail: OBC mark, wordmark, QR and SCAN ME all read.
- Not compared against the top MakerWorld review stands: MakerWorld refuses this browser.
- Not test-printed. Images are RENDERs.

## Visible details
3-colour flush inlay; striped OBC mark; gray frame line; gray wordmark; white QR panel; ribbed back; engraved OBC; tap sticker slot; rounded corners.
