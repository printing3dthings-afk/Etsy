# FACTS: Geneva Drive Fidget

Made by Claude on 2026-12-19 (extra run, Scott: "Push out 6 more designs for printing and still do mondays."). Never test-printed.

- **Name:** Geneva Drive Fidget
- **Category:** desk toy / fidget, MECHANICAL
- **Differentiator:** a working Geneva drive (the intermittent "stop and go" movement used in film projectors and watches), printed in place in one go; the common print-in-place fidgets are gear sets that turn smoothly.
- **Size:** 69.3 x 49.0 x 37.0 mm (mesh bounds).
- **Parts:** one print-in-place plate with 3 separate bodies: base, driver (disc, locking drum, crank pin with knob) and 6-slot star wheel. Prints as it sits, base flat on the plate. Nothing to assemble.
- **How it moves:** turn the knob. Each full turn of the driver moves the star exactly one sixth of a turn (60 degrees), then the locking drum holds the star still until the next turn. Six turns of the knob turn the star once.
- **How it is held together:** the driver disc and the star stem each sit in a round V-shaped socket in the base (30 degree flanks, 0.45 mm radial gap, about 0.39 mm at right angles to the flank), so neither can lift out. The star's wide top is carried on a cone that rises at 40 degrees from vertical over the driver, so nothing prints over air.
- **Grams and time (PrusaSlicer, P1S 0.4 mm, PLA, 0.20 mm, one colour):** 19.9 g, about 49 min 13 s. Bambu Studio and MakerWorld will show their own numbers. The 3-colour version was not sliced here; filament changes will add time and a purge tower.
- **Colours:** navy #0C2340 base, dark gray #59656E driver, light gray #C4CED3 star (file: geneva_drive_fidget_multicolour.3mf, one object, 3 parts, slots 1 to 3). Prints in one colour too.
- **Our mark:** OBC engraved under the base (Russo One, 4.0 mm caps, 0.6 mm deep, mirrored; check-text printable true; bottom render shows it reads right).

## Checks run (all passed)
- mesh_gate --components 3 --overhang --thickness: PASSED, 3 bodies. Only overhang flagged is the OBC ceiling at z 0.2 to 0.6 mm.
- clearance_check --min-gap 0.3: PASSED, smallest gap 0.39 mm.
- virtual_printer: support_moves 0, overhang_perimeters 0, geometry_dropped false, height shortfall -0.03 mm (geneva_slicer.json).
- Motion: 2D sweep of the driver and star profiles over a full turn in 0.25 degree steps, smallest gap 0.42 mm; 3D sweep of the real meshes over a full turn in 1 degree steps with the star moved by the Geneva law, overlap volume 0 at every step; star moves 60 degrees per driver turn (motion_check.json). The base needs no sweep: both sockets are round, so their gaps do not change as the parts turn.
- Multicolour file: part volumes add up to the one-colour STL (31680.6 mm3 both).

## Quality check: passed
Details a buyer can see: (1) the Geneva mechanism itself, star wheel with 6 slots and 6 locking arcs; (2) reeded (fluted) locking drum with an engraved crescent line on top; (3) fluted crank knob with a domed top; (4) three clock-wheel windows cut through the driver disc; (5) dial ticks round the driver and arrow marks round the star engraved in the base; (6) index ring and 6 dots on the star; (7) 3 colours. Thumbnail at 300 px reads as a star wheel on a base with a knob.
Compared with: "Nautilus Gear Fidget Toy (Print in Place)", MakerWorld 2747133 (page shows two unlabelled figures, 6.6k and 6.7k); Printables 508388 "Print in place planetary gear fidget toy" (no count seen). I could not view the photos of the top results (MakerWorld pages blocked here), so the side-by-side was judged on points 2 to 6.
Demand evidence is thin: search results gave titles, not reliable counts.

## Not checked
- Never printed. Movement, the feel of the stop-and-go, and the 0.4 mm gaps are unproven until a real print. If a gap fuses, the knob will not turn.
- How long the 7.6 mm star neck lasts under rough use.
- Bambu Studio slice (not available here).

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
All images are RENDERs, not photos.
