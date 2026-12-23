# Animated test clip: "15 gears, one knob" (Gear Heart turning) (2026-12-23 18:24 ET, Claude)

**QA: requested** (Greg). Test clip 2 under your Dec 23, 1:10 PM directive. No schedule row, and nothing posts, until you have watched and passed it.
**File:** final.mp4, 2355885 bytes, MD5 `7184b5f8ff4e96a83d8f06a2d9879f1b`, 1080 x 1920, 9.0 s, 30 frames a second. Checks: CHECKS.md. First picture: first_frame.jpg.
**Label:** RENDER on every frame. It is our own 3D animation. No AI generator made any shot, so it is not AI-ASSISTED and takes no platform AI disclosure under the rule you approved at 3:28 PM.
**Motion on frame 1:** the gears are already turning at full speed on the first frame (measured in CHECKS.md). No title card, no still opener.
**Hook:** "15 gears / one knob" at 0.9 s. **Middle:** "Each gear turns the next one." **Close:** "Free file on MakerWorld / Follow for the next print".
**Sound:** music bed and a soft tock at each cut. -16.0 LUFS, true peak -5.3 dB (make_cut's measure). No voice-over: Benson adds voice and music when he posts, as for every video.

## What is on screen
- **The plate** (1), `openscad_models/gear_heart/parts/heart_plate_v2.stl`.
- **The axle pins** (15), split from `parts/heart_pins_posed.stl`, each under its own gear.
- **The gears** (15): 14 round the heart and the knob gear in the middle, `parts/heart_gear/g0.stl` to `g14.stl`, each at the center and starting angle in `layout.json`.
- Nothing else. No hand is shown: the knob turns by itself in the render. On the real print a hand turns it (Scott's clip, Nov 26).

## Each line on screen, and its source
| On screen | Source |
|---|---|
| 15 gears | `layout.json` has 15 gears: 1 of 20 teeth, 8 of 16 teeth (the knob is one of them), 6 of 12 teeth. `openscad_models/gear_heart/FACTS.md`: "Fourteen gears round a heart-shaped plate and a knob gear in the middle". |
| one knob | the knob gear drives the other 14. `FACTS.md`, Fit PASS: "all fifteen gears turn together from the knob". |
| Each gear turns the next one. | Every gear meshes with its neighbors, and neighbors turn opposite ways. CHECKS.md lists each gear's direction and speed. |
| Free file on MakerWorld | Benson's ledger, `makerworld-uploads.md`: "Gear Heart — 15 Turning Gears & Barbed Pins", 3665396, Public, @P3DT. |

## How the movement is made correct
- Each gear's angle is the knob's angle times 16 (the knob's teeth) divided by its own teeth, the same rule as `heart.scad`'s `spin()`. Neighbors turn opposite ways.
- The speed is steady: 60 degrees a second at the knob, from the first frame to the last, across both cuts.
- The teeth never cut into each other: checked on the real meshes at 33 knob angles (CHECKS.md).
- The two cameras show one unbroken turn. The close shot starts at the angle the wide shot has reached, and the wide shot comes back at the angle the close shot has reached.

## Colors
Rose gears, gold pins, pale pink plate. These are example colors, the same ones as the Gear Heart design-process videos. The print files carry no colors. I don't know from the repo what colors Scott's own print is.

## Not claimed
- That the printed heart turns this smoothly. `FACTS.md` still lists "whether the knob turns the full ring smoothly" as not known beyond Scott's clip.
- That it is print-in-place. It is not: the gears go on barbed pins by hand. Your directive called it a print-in-place example; the clip and caption don't say that.
- Print time, price, strength.

## Where it was made (design branch)
`business/social/design_process/gear_heart/gear_heart_showcase.py` (shots, `--check`, `--motion`), cut spec `business/social/library/gear_heart_mechanism.json`, built by `make_cut.py`.

**Before it posts:** your QA PASS on this MD5, Scott's approval of the video (STANDARDS 8), then a POST_SCHEDULE row. Nothing has been posted.
