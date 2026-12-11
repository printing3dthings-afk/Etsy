# Spin Plate: one-piece print-in-place turntable (weekly run, Dec 11 2026)

Category: home / workshop (paint turntable, cake and display stand, desk lazy Susan).
Type: MECHANICAL.
Status: passed every automated check. NOT test-printed. Images are RENDERS. Movement is unproven until a real print.

## Differentiator
The popular turntables on MakerWorld need a 608 bearing, BBs or a motor. This one is a single print with no hardware and no assembly: the plate spins on a printed V-track inside its base ring, and it prints face-down, so the top you use is the smooth bed face.

## What it is
A 100 mm turning plate held in a 128 mm base ring by a diamond-shaped rim that runs in a matching groove (30 degree slopes, so nothing needs support). The plate is hollowed underneath with 6 ribs and a hub to keep it light and flat.

## Size and parts
- 128 x 128 x 11 mm, one file, 2 bodies (plate and ring) that print as one.
- Plate 100 mm across, 7 mm thick.
- Moving gap 0.5 mm sideways (0.43 mm measured across the slopes), with an extra 0.5 mm at the first layer so elephant foot cannot weld the plate to the ring.
- Print orientation: as the file sits (plate face-down on the bed). Turn it over to use it.
- `spin_plate_as_used.stl` is the same part turned over, for renders only. Do not print it.

Our mark: OBC engraved under the base. Russo One, 4.5 mm capitals, 0.6 mm deep, on the base ring's flat face that sits on the table when in use. That face prints facing up, so the mark is cut down from the top and is not mirrored; it reads right when the turntable is turned over for use. RENDER_spin_plate_bottom.png shows it.

## Checks
- Mesh gate: PASSED with 2 bodies.
- Clearance check: PASSED, smallest gap 0.43 mm (needs 0.3 mm or more).
- Slicer check: 0 supports, 0 overhang walls, full height, nothing dropped. 53.9 g PLA, about 1 h 23 min (PrusaSlicer estimates, with the mark).
- OBC mark: volume dropped by the expected letter area x 0.6 mm.

## Not checked
- That it turns freely after printing (may need a firm twist to break it loose).
- Load it can carry while turning.
- MakerWorld saturation for "no-bearing" turntables specifically.

## Colours
Any single colour. Two-colour (plate one colour, ring another) needs a filament change at the plate's top layer; not set up.

## Disclosure
Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
