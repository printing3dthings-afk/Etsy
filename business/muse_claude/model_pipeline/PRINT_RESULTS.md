# Print results and rejects: the feedback loop

Every real print Scott makes of our files, and every design he rejects, gets one row here. The weekly build reads this file first (ROUTINE_PROMPT.md section 0) and turns each row marked `open` into a rule change in ROUTINE_PROMPT.md or a number in tools/p1s_fits.json, then marks the row `applied` with what changed. A rule we learned from a print beats any published number.

The record is the repo copy: business/muse_claude/model_pipeline/PRINT_RESULTS.md in printing3dthings-afk/Etsy (public repo: no prices, money or personal details). The shared-folder copy mirrors it. Any session that hears a result from Scott adds the row to both.

How to write a row: date | model (and file version) | what was printed (profile, layer height, colour, plate) | result in Scott's words, short | cause (only if known; say "not known") | status: open / applied: <what changed>.

## Prints

| Date | Model | Printed | Result | Cause | Status |
|---|---|---|---|---|---|
| 2026-12-12 | Spin Plate v1 (V-groove turntable) | full model, PLA | Turns by hand, won't spin freely | sliding V-groove = friction, not fused | applied: "no friction-only spinners" rule (section 2) |
| 2026-12-15 | Spin Plate BB race coupon (3 rings, 6 mm BBs) | coupon | Ring 2 (0.05 mm side gap) best | measured | applied: p1s_fits.json bb_race_side_gap_mm 0.05; Spin Plate v2 built on it |
| 2026-12-18 | Yahtzee Dice Tray v5 (240 x 242 mm) | Standard profile, textured PEI | One corner lifted | large flat footprint, no brim | applied: brim-fix profile (MakerWorld 3797745). Rule now in section 4e: footprint over 150 mm gets a 5 mm brim in its profile |
| 2026-12-24 (reported; his clips of it printing came in Dec 19) | Yahtzee Dice Tray v5, reprint | brim-fix profile (5 mm brim), textured PEI | "Came out great with the brim on it" | brim held the corner down | applied: confirms the brim rule in section 4e; nothing else to change |
| 2026-12-18 | 3D-Fuel lithophane panel v1 (Snow White) | Scott's slice | Logo barely visible: sparse infill diamonds showed, "3D" invisible | printed at sparse infill, not 100 % | applied: lithophane profiles must set 100 % infill in the 3MF itself, not only in the text |
| 2026-12-19 | 3D-Fuel step strips / plate (two whites) | AMS 2-colour | First try corner lifted; reprint after plate wash + 5 mm brim printed clean | plate adhesion | applied: same brim rule (section 4e) |
| 2026-12-20 | Village line-art ornaments (set of 6) | Brightest White | Printed clean | - | applied: nothing to change |
| 2026-12-26 | Glow box saying plate Knock First, glow letters (v1: white letters backed by 3 mm of solid white, 100 % infill) | Scott's print, two-colour (navy face + white), lit in his glow box v3 with the lamp (box printed in white) | "The white doesn't glow enough". From his photo: navy face stays dark, small 4.2 mm text crisp, no hot spot; letters look unlit next to the glowing box walls and lid | 3 mm of solid white behind the letters passes too little light (on the 3D-Fuel panels the glowing parts were 1.2 mm or thinner and 3 mm was the dark background); the white box's walls and sparse-infill lid glow brighter than the plate (v3 was designed navy) | open: thickness test queued (makerworld_queue/glow_box_saying_plates_thickness_TEST, 1.0 / 1.4 / 2.0 / 3.0 mm); the other 24 plate files wait for its result |

## Design rejects (Scott, from renders)

| Date | Model | Scott said | Cause | Status |
|---|---|---|---|---|
| 2026-12-12 | Bubble Seahorse flexi | "Not enough detail or cartoon like. Just too plain." | built from code primitives (beads and discs) | applied: sections 4b point 3 and 4c |
| 2026-12-14 | (bar set) Flint the Flexi Alligator, MakerWorld 3768047 | "This is the level of flexi you need" | - | applied: section 4c |
| 2026-12-26 | The weekly designs as a whole (Dec 11 to 19) | "They need to start getting better. They need to have more detail, better mechanisms. They need to look something like what people want to actually use, not cheap" | ideas picked without proven demand, never compared with best sellers, graded by their own builder, mostly nothing moves | applied: 3 a week, idea gate, three design rounds, blind review (sections 1, 2, 4b) |

## Not printed yet (so nothing here is proven)
Every model queued Dec 11 to Dec 19 except the rows above is render-only. The ones that would teach us most per minute of printer time are the coupons: market stall hinge coupon (gaps 0.35 / 0.45 / 0.55 mm, about 29 min), pangolin joint test (about 31 min), snake joint coupon (coupon_w7, shared folder only).
