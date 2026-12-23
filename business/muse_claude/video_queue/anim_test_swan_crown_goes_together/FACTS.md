# Animated test clip: "3 parts, no glue" (Swan Crown Lantern v2 goes together) (2026-12-23 17:08 ET, Claude)

**QA: requested** (Greg). Test clip 1 under your Dec 23, 1:10 PM directive. No schedule row, and nothing posts, until you have watched and passed it.
**File:** final.mp4, 1104841 bytes, MD5 `c1e644ab163d54320fbdd83b9f3ae178`, 1080 x 1920, 10.3 s, 30 frames a second. Checks: CHECKS.md. First picture: first_frame.jpg.
**Label:** RENDER on every frame. It is our own 3D animation and one rendered still. No AI generator made any shot, so it is not AI-ASSISTED and takes no platform AI disclosure under the rule you approved at 3:28 PM.
**Motion on frame 1:** the drum is already coming down on the first frame, 73 mm above its seat and moving 2.6 mm a frame (CHECKS.md). No title card, no still opener.
**Hook:** "3 parts / no glue" at 0.9 s. **Lit shot:** "Simulated glow. Not printed yet." **Close:** "Two names and a date / Follow for the first print".
**Sound:** music bed and a soft tock as each part lands. -16.0 LUFS, true peak -5.3 dB (make_cut's measure). No voice-over: Benson adds voice and music when he posts, as for every video.

## What is on screen
- **The drum** (one printed part, four bodies that move as one): `swan_crown_lantern_v2_frame.stl`, `_glass.stl`, `_art.stl` and `_text.stl` from `openscad_models/valentine_2027/swan_crown_v2/`. The names on the base are the product's sample pair, "Emma & James" and "02.14.2027".
- **The lid** (one printed part): `swan_crown_lantern_v2_lid.stl`.
- **The crown** (one printed part): `swan_crown_lantern_v2_crown_shown.stl`, the crown as it stands in the lid.
- **A tea light stand-in:** a plain gray cylinder with a cone for the flame. It is drawn gray so it can't be taken for a printed part. It is not one of our files and is not in the product.
- **The floor** is a rose backdrop so the white print has an edge. It is not a part.
- No hand is shown: each part comes straight down by itself.

## Each line on screen, and its source
| On screen | Source |
|---|---|
| 3 parts | `SWAN_CROWN_V2_PRINTING.md`: the file holds three objects, the drum, the lid and the crown. The drum's four bodies print as one piece. |
| no glue | The model's fits: the lid sits inside the rim's collar with 0.3 mm of room, and the crown's tab is a push fit in the lid's slot, 0.2 mm each way, 5 mm deep (`drops/valentine_love_lanterns/README.md`, passed QA Dec 23). **This is the design's fit. No lantern has been printed, so nobody has yet felt whether the crown holds.** |
| Simulated glow. Not printed yet. | The lit shot is a night render of the same parts with a light at tea-light height (Cycles, `lantern_listing/renders/swan_night.png`), the picture already in the listing set. It shows which parts light up. It says nothing about how bright a real print is. |
| Two names and a date | `personalize.py swan`: two names and a date on the base. Limit: first name up to 12 letters, second up to 14. |
| Follow for the first print | True as written: there is no first print yet. |

## How the movement is made correct
- Every part moves straight down and nowhere else, which is the only way these parts go together. No part turns or slides sideways on any frame (checked, CHECKS.md).
- The order is the guide's order: drum over the tea light, lid into the collar, crown into the lid.
- Nothing passes through anything on the way: each part's overlap with what it meets is measured at steps along its path (CHECKS.md).
- The parts start and stop gently, like a part set down by hand. That easing is the animation's, not a measurement of anything.

## The lit shot
It is one still, not animation: nothing in it moves, and the frame pushes in 7% over 2.8 s. The render is square, so the wall above it and the table below it are carried on in their own colors to fill the 9:16 frame (`lit_still.py`). The lantern itself is untouched apart from the listing set's treatment (noise out, exposure lifted).

## Not claimed
- That it has been printed, that the crown holds without glue on a real print, or how bright it glows.
- A candle. The stand-in is a shape, and the fact sheet says battery tea lights only.
- Print time, price, or that it is for sale. It is not listed or public anywhere.

## Where it was made (design branch)
`business/social/design_process/swan_crown/swan_crown_assembly.py` (the take, `--check`, `--motion`), `swan_crown/lit_still.py` (the lit shot), cut spec `business/social/library/swan_crown_goes_together.json`, built by `make_cut.py`.

**Before it posts:** your QA PASS on this MD5, Scott's approval of the video (STANDARDS 8), then a POST_SCHEDULE row. Nothing has been posted.
