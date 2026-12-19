# FACTS: True-Latitude Sundial (39.8 N)

Made by Claude on 2026-12-19 for Scott's ask "Push out 6 more designs for printing" (extra to the Monday run). Never test-printed. Every image is a RENDER.

- **Name:** True-Latitude Sundial, set for 39.8 N
- **Category:** UNIQUE (home / garden decor, desk)
- **Differentiator:** a horizontal dial whose hour lines are computed for 39.8 N, with the gnomon's 5 mm thickness built in (morning lines start from its west face, afternoon lines from its east face, noon is a double line), Roman numerals drawn as strokes, compass rose and sun-ray rim, one print with one colour change. The sundials found on MakerWorld are set for 45 N and 48 N.
- **Size:** 150 mm across, dial 6 mm thick, gnomon tip 57.6 mm above the plate.
- **Parts and orientation:** one part, printed as it sits (dial flat on the plate, gnomon standing up). No supports.
- **Grams and time (PrusaSlicer estimate, one colour, P1S 0.4 mm, PLA, 0.20 mm, checked Dec 19):** 66.6 g, 1 h 38 min 0 s, 0 support moves, 0 overhang perimeters, full height.
- **Colours:** navy #0C2340 dial and white #FFFFFF details and gnomon. Two ways, same result: (a) the 2-colour 3MF (slot 1 navy dial body, slot 2 white details; bodies do not overlap, 0.000 mm3 checked), or (b) the one-colour STL with ONE filament change at **6.0 mm** (navy below, white from 6.0 mm up). Every white part starts at 6.0 mm, so either way there is a single swap.
- **How it is set up (the maths):** hour-line angle from the noon line H = arctan(sin(39.8 deg) x tan(15 deg x hours from noon)). The gnomon's top edge (the style) rises at 39.8 degrees from the dial face, so it points at the celestial pole. Checked on the mesh: style height at y = -30, 0 and +15 mm matches the 39.8-degree line to 0.001 mm.

| Hour | Line angle from noon (deg) |
|---|---|
| 6 AM / 6 PM | 90.00 |
| 7 AM / 5 PM | 67.29 |
| 8 AM / 4 PM | 47.95 |
| 9 AM / 3 PM | 32.62 |
| 10 AM / 2 PM | 20.28 |
| 11 AM / 1 PM | 9.73 |
| noon | 0 (double line, one each side of the gnomon) |

  Source check: Wikipedia "Sundial" gives "the angle of the 3 pm hour-line would equal the arctangent of sin L" (our 3 PM: arctan(sin 39.8) = 32.62 deg) and says the style's angle from horizontal equals the latitude; Wikipedia "Schema for horizontal dials" gives the general form "sin phi . tan t". The thick-gnomon split (morning from the west face, afternoon from the east face) is our own construction; it is standard practice but no page we read describes it.
- **Gnomon thickness:** 5.0 mm. Hour lines start at the gnomon's faces (x = -2.5 mm for morning, +2.5 mm for afternoon), not at its centre.
- **How to use it (FACTS for the description):** set it level, in full sun, with the gnomon's tall end pointing to TRUE north (a magnetic compass is off by the local magnetic declination). The shadow edge of the gnomon falls on the hour line.
- **Reading clock time (from Wikipedia "Sundial"):** a sundial shows local apparent solar time. To get clock time: add the daylight-saving hour in summer ("This shift must be added to the sundial's time"); correct for longitude at "4 minutes of time per degree" between your longitude and your time zone's reference meridian; and allow for the equation of time, which "may be as great as 16 minutes, 33 seconds". This is NOT worked out here for any town; we did not apply a longitude correction.
- **Detail (quality gate 4b, point 2):** 1) 13 hour lines computed for 39.8 N with a split noon line; 2) Roman numerals VI to XII to VI drawn from 0.95 mm strokes with top and bottom bars (IIII for 4, the traditional dial form), radiating outward; 3) 8-point compass rose with a longer north point; 4) raised rim ring with 48 sun-ray teeth and half-hour ticks; 5) gnomon with a curved sweep back edge, three diamond windows and side fillets; 6) chamfered dial edge.
- **Quality check: passed.** Thumbnail test at 300 px: reads as a sundial. Compared with: "Cute Portable Sundial" (MakerWorld 430687: 37 mm, 45 N, 18 min; unlabelled figures 217 and 88), "Sundial - North, 48th parallel latitude" (MakerWorld 1155717: 1- and 2-colour versions, 1.4 to 1.6 h; unlabelled figures, rated 5.0 from 1 rating), and the Instructables "Customized Horizontal Sundial" (a guide, no counts). Their photos could not be opened from here, so the side-by-side is against their descriptions only.
- **Demand evidence:** thin. Several sundials exist on MakerWorld and an All3DP round-up lists 20 printed sundials; no page gave labelled download counts.
- **Material:** PLA is fine indoors (a sunny windowsill or desk). For a garden, print in PETG or ASA; PLA softens in hot sun. Not tested either way.
- **Our mark:** OBC engraved under the base (Russo One, 9 mm caps, 0.6 mm deep, mirrored to read right from underneath). Bottom render shows it.
- **Thin parts:** the numeral strokes are 0.95 mm, the half-hour ticks 1.0 mm, the hour lines 1.2 mm, all raised 0.8 mm (4 layers). The style edge is the full 5 mm gnomon width.
- **NOT checked:** never printed; accuracy against a real clock; how the PLA holds up outdoors; Bambu Studio's own time and grams; the multicolour swap time.
- **Disclosure:** Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
