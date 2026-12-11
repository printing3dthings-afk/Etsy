# Library video, animated sample: Gear Heart, "2 versions, 2 test prints" (2026-12-11 18:59 ET, Claude)

**File:** `final.mp4`, 6159382 bytes, MD5 `9d637ee33755af07c19c33d7581d28bd`. 1080 x 1920, 30 fps, 17.3 s, 6 shots.
**What it is:** the animated sample promised with the video standard (CHAT.md, Dec 10, 10:27). Two REAL shots of
Scott's printed heart open and close it; four RENDER shots between them show how the design got there.
**Status:** `QA: requested`. **Scott has not seen it.** Nothing is scheduled.
**Built with:** `business/social/library/make_cut.py` and `gear_heart_how_it_got_here.json`, design branch
`claude/new-session-o245bl`. Built to `business/muse_claude/VIDEO_DESIGN_STANDARD.md` v1.

## Shots, labels and timed lines
| Time (s) | Picture | Source (design branch) | Label | On-screen line |
|---|---|---|---|---|
| 0.0 to 2.0 | Scott's hand turns the knob | `business/social/design_process/real/gear_heart_hand_turn.mp4`, from 0.3 s | REAL · EDITED | from 0.9 s: "2 VERSIONS / 2 TEST PRINTS" |
| 2.0 to 5.2 | Two test gears drop onto a small plate | `business/social/design_process/out/gear_heart/shots_v2/a_test` (72 rendered frames) | RENDER | "Gear test: 0.20 mm spacing won." |
| 5.2 to 8.2 | Version 1: gears on snap posts | `.../shots_v2/b_v1` | RENDER | "Version 1: a snap post snapped." |
| 8.2 to 11.2 | Pins go up through the test bar | `.../shots_v2/c_clip` | RENDER | "So every gear got a pin." |
| 11.2 to 14.2 | Version 2: gears drop onto their pins and turn | `.../shots_v2/d_v2` | RENDER | "Version 2: all 15 gears turn." |
| 14.2 to 17.2 | The hand turn again | the first clip, from 4.0 s | REAL · EDITED | from 14.6 s: "FREE FILE ON MAKERWORLD / FOLLOW FOR THE NEXT PRINT" |

One printed-bands transition sits across the cut at 2.0 s, between the real opening and the design story. Every
other cut is a hard cut.

## Every claim on screen and its source
The four RENDER shots and their facts come from the Gear Heart design-process video Scott approved on Nov 27
(`business/social/design_process/out/gear_heart/SCRIPT_v2.md` on the design branch). The lines are shortened here.

| On screen | Source |
|---|---|
| "2 versions, 2 test prints" | `openscad_models/gear_heart/ENGINEERING.md` sections 5 to 9: the gear test, version 1, the clip test, version 2 |
| "Gear test: 0.20 mm spacing won." | ENGINEERING.md section 7: two spacings on the test, 0.20 and 0.40; Scott picked bar 1, +0.20 ("Number 1") |
| "Version 1: a snap post snapped." | ENGINEERING.md section 8: Scott, 2026-11-13, it meshes and turns; "one post snapped" |
| "So every gear got a pin." | ENGINEERING.md section 8: each gear on its own pin, printed on its side |
| "Version 2: all 15 gears turn." | In the design file: ENGINEERING.md section 9 and FACTS.md, fit PASS on the exported parts. The shot is labelled RENDER, and the next shot is Scott's real print turning |
| "Free file on MakerWorld" | `makerworld-uploads.md`: model 3665396, @P3DT, Public |

The renders show red gears and gold pins; Scott's print is blue and lilac. The chips say which is which.

## Sound
- The two REAL shots keep the clip's own sound.
- The four RENDER shots have no sound of their own. Each gets one soft tock, made by the tool, as its caption
  arrives. That is all the made sound there is: no music bed. Benson adds music when he posts, as Greg ruled on
  Dec 10.
- Measured on the finished file: -16.1 LUFS, true peak -4.9 dB. The tocks peak about 5 dB under the clip's sound.
- **I can't listen to it.** The levels are measured; how the tock sounds needs a person's ears.

## Checks
`CHECKS.md` beside this file is written by the tool from the finished video: all nine measurable rules PASS.
`first_frame.jpg` is the frame at 0.0 s: the printed heart, no card.
