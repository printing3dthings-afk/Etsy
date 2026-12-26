# Knock First glow letters: THICKNESS TEST plate

- Why: Scott printed Knock First in glow letters and lit it in his glow box, Dec 26: "The white doesn't glow enough". In his photo the navy face stays dark, the small text is crisp and there is no hot spot, but the letters look unlit. Those letters were backed by 3 mm of solid white at 100 % infill. On the 3D-Fuel panels the parts that glowed were 1.2 mm thick or less, and 3 mm was the dark background.
- What changed: only the white behind the artwork, thinned from the back. Same outer plate (100 x 60 x 3 mm, same slot fit), same navy face (0.8 mm, identical part: 3.768 cm3 before and after), same front.
- Total white thickness behind each part (measured on the mesh):
  - KNOCK: 1.0 mm (the 0.8 mm white letters plus a 0.2 mm white layer behind)
  - "unless it's pizza": 1.0 mm
  - FIRST: 1.4 mm
  - Pizza icon: 2.0 mm
  - Frame: 3.0 mm, unchanged, the same as the plate he printed (the reference)
- Key on the back, cut 0.4 mm: "KNOCK 1.0  FIRST 1.4  TEXT 1.0" in the bottom strip, "PIZZA 2.0" and "FRAME 3.0" in the top strip beside OBC. All of it sits behind the navy face, so it can't glow through.
- Pockets: each part's outline with the gaps between letters and the small counters filled (closed by 1.2 mm), so no thin white ribs stand inside a pocket. Every pocket keeps at least 0.2 mm of white behind the navy, so navy islands (letter counters, pepperoni) stay held. Outside the pockets and around the edges the plate is the full 3 mm.
- Light path: the pockets open to the back, toward the lamp, with nothing in front of them.
- Strength: thinnest spots are 1.0 mm (0.8 mm navy + 0.2 mm white) inside the KNOCK and small-text pockets. The rest of the plate stays 3 mm and holds it stiff; handle it by the edges.
- Print: face down on textured PEI, no supports, 0.20 mm, 100 % infill set on the object in the 3MF. Pockets face up while printing, so nothing hangs over air.
- Checks: watertight; mesh_gate --overhang --thickness PASSED; virtual_printer: support_moves 0, overhang_perimeters 0, nothing dropped, full height. PrusaSlicer, one colour at 15 % infill: 29 min 24 s, 15.5 g. At 100 % infill the plate is 16.0 cm3, about 20 g of PLA. colour_cost: 4 swaps, about 7 min and 1.8 g extra, 1.24 x: PASSED. So about 35 to 40 min. Bambu Studio's slice is the real time.
- Our mark: OBC cut 0.4 mm into the back, top strip.

## What to look for when it's lit (same lamp, same room)
1. Which word glows brightest: KNOCK (1.0) or FIRST (1.4)? Is the pizza icon (2.0) clearly dimmer, and the frame (3.0) as dim as the first print?
2. Does the navy around KNOCK and the small text stay dark? There the navy has only 0.2 mm of white behind it.
3. Do the letter edges stay sharp at 1.0, or does the light blur them?
4. Is the 1.0 mm small text still crisp and in one piece?

Not checked (never printed): how bright each thickness looks, light leak through the thinner navy areas, how strong the 1.0 mm spots feel.
Print status: render only, never printed.

Also seen in his photo: the box is white, and its walls and sparse-infill lid glow brighter than the plate. Glow box v3 was designed with a navy box and lid so only the plate lights up.

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
