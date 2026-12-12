# OnBrandCraftz business card (Dec 11 2026)

Status: FINAL (Dec 11 2026, ET). QR opens https://onbrandcraftz.com/card (checked live Dec 12).
Not test-printed. Images are RENDERS.

## What it is
- One piece, two colours (black + gold), printed face down. No gluing needed: the front logo is a flush
  colour inlay in the first 3 layers, the back panel is a flush inlay in the last 3 layers.
- Size 89 x 51 x 1.6 mm, 3 mm round corners.
- Front (on the bed): gold striped "OBC" mark on black, small gold "ONBRANDCRAFTZ" under it. The mark is a
  redraw of the Instagram profile logo in Montserrat Bold (OFL, commercial use OK), widened and thickened,
  with black stripes cut through it. Not a trace of the original image. Mirrored in the file so it reads
  right once the card is flipped.
- Back (top face): gold panel with a 2 mm black border, black QR code on the left, "SCAN TO / SHOP /
  ALL OUR LINKS" on the right. The @handle was dropped: at the width available it is too thin to print.
- "OBC" mark: the logo itself is OBC, so no extra engraving.

## Layers (0.2 mm)
0.0-0.6 front inlay (gold logo in black) | 0.6-1.0 black core | 1.0-1.6 back inlay (black QR/text in gold).
Gold is 0.6 mm (3 layers) thick on both faces so the black core does not show through.

## Files
- card_black.stl + card_gold.stl: geometry only, no colour is stored in them. Select BOTH and drag into
  Bambu Studio together, answer Yes to loading them as one object with multiple parts, then pick the
  filament for each part in the slicer: card_black = filament 1 (black), card_gold = filament 2 (gold).
- The colours are a slicer choice, so the same files print in any two colours. OnBrandCraftz may move
  to navy and white brand colours; if so, give card_black the navy and card_gold the white.
  Keep card_black the darker colour: it forms the QR modules, and a dark-on-light QR is the safe
  choice for phone scanning. White is untested here; check the QR scans after the first print.
- RENDER_*.png: Blender renders, not photos.
- The builder script and QR checker are kept in the project folder, not in this repo.

## Checks (final, onbrandcraftz.com/card)
- Mesh gate: both parts watertight, PASSED. Black is one body; gold is many islands (letters, stripes, panel), expected.
- Slicer (PrusaSlicer, P1S-equivalent profile, 0.2 mm): the two parts together print with 0 supports,
  0 overhang walls, full height (8 layers). Each part alone shows bridges or supports only because the
  other colour is missing; together they are a solid slab.
- Thin-feature check (0.42 mm line): front gold 0.9% too thin, back black 1.8%, back gold 0.2%. All under 2%.
- QR: version 3, ECC M, 29 modules at 1.24 mm, 4.5-module gold quiet zone. Decodes to exactly
  https://onbrandcraftz.com/card (zbar and OpenCV) from the flat artwork and from the Blender renders, including blurred, low-contrast, tilted and
  small-image versions.
- Address length matters: a ~25-35 character address gives 1.2-1.4 mm modules. The current Instagram
  link (96 characters) would need version 6 with 0.88 mm modules, which fails the thin check. Keep the
  address short.

## Estimates (not measured)
- Filament per card: about 6.3 g black + 2.7 g gold = 9 g, plus colour-change waste.
- Colour changes: about 6 per plate whatever the card count (2 colours in layers 1-3 and 6-8). Purge waste
  roughly 4-8 g per plate. Print 8 per plate (2 x 4) to spread it.
- Time: PrusaSlicer says about 12 min per card in one colour. Add roughly 10-15 min per plate for colour
  changes on the P1S. Bambu Studio's own estimate will differ.

## Finish
- Textured PEI gives the front a matte textured finish. A smooth PEI plate gives a glossy front.
- Use plain or matte gold PLA, not silk: silk gold can glare under a phone light and make the QR harder to scan.

## Disclosure
Designed by Claude (AI) in code for OnBrandCraftz.
