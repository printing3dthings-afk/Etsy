# Heart keepsake box with inlay lid (test batch, Dec 11 2026)

Category: gifts / home decor. Not seasonal, though it suits Valentine's.
Status: passed every automated check. NOT test-printed. Images are RENDERS, not photos.

## What it is
Heart-shaped trinket box with a push-on lid. The lid's top face carries a flush heart outline in a second colour (AMS inlay). One colour also works; the lid is then plain.

## Size and parts
- Base: 88.8 x 81.2 x 38.0 mm, 2.2 mm walls, 2.0 mm floor
- Lid: 88.8 x 81.2 x 8.2 mm (3.2 mm plate + 5 mm plug ring), 0.30 mm fit clearance
- Files: heart_box_base.stl, heart_box_lid.stl (one colour), heart_box_lid_body.stl + heart_box_lid_inlay.stl (two colour)
- Print the lid upside down (as the file sits); the visible face is on the bed, so it gets the plate's smooth texture.
- Our mark: OBC engraved under the base (box body only, not the lid). Russo One, 8 mm capitals, 0.6 mm deep, centred, more than 2 mm from every edge, mirrored in the file so it reads right when the box is turned over. RENDER_heart_box_bottom.png shows it.

## Checks
- Mesh gate: watertight, single body each, fits the P1S bed. PASSED.
- Slicer check (PrusaSlicer with a P1S-equivalent profile, 0.2 mm layers, 2 walls, 15% infill, supports allowed): 0 support moves, 0 overhang walls, full height.
  - Base: 33.5 g PLA, about 53 min (with the OBC mark)
  - Lid: 15.6 g PLA, about 21 min
  - Times are PrusaSlicer estimates; Bambu Studio will differ.
- Fixes made by the checks: first version needed supports under 45-degree chamfers and a debossed lid groove; chamfers made steeper and the groove became a flush inlay. A first render showed the lid on backwards; that was my assembly mistake in the render, not the model, and is fixed.

- OBC mark (added Dec 11 evening): rechecked after the change. Mesh gate PASSED, slicer 0 support moves, 0 overhang walls, no dropped geometry; the letters' ceilings print as short bridges. The closed and open renders were made before the mark; they show only the top and sides, which did not change.

## Not checked
- Lid fit (0.30 mm clearance) on a real print.
- MakerWorld saturation: heart boxes are common there; not yet compared.

## Disclosure
Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: say AI tools were used in the design.
