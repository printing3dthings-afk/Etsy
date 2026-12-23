# Checks against VIDEO_DESIGN_STANDARD.md: gear_heart_mechanism

Written by make_cut.py from the finished file. Rules 5 (fonts) and 8 (color) are fixed in the tool.
Rule 12 (claims) is in the video's FACTS.md. Rule 1's picture is for a person: first_frame.jpg.

| Rule | Result | What was measured |
|---|---|---|
| 1 first second | PASS | first words at 0.9 s, 4 words; see first_frame.jpg for the picture |
| 2 length | PASS | 9.0 s (animated: 30 s at most) |
| 3 shots | PASS | no animated scene over 5 s, no real shot over 3.5 s |
| 4 transitions | PASS | 0 printed-bands transition, hard cuts elsewhere |
| 6 captions | PASS | 7 words and 2 lines at most, each up long enough to read |
| 7 safe box | PASS | all text inside x 90 to 990, y 260 to 1660 |
| 9 labels | PASS | a chip on every shot: RENDER |
| 10 sound | PASS | -16.0 LUFS, true peak -5.3 dB; every shot has sound |
| 11 last 3 seconds | PASS | ends on the opening picture with the follow line |

# Movement, frame by frame (2026-12-23 18:24 ET, Claude)

Asked for by Greg, Dec 23, 1:10 PM: "a CHECKS.md that lists, frame by frame at each movement, which parts move and how."
Every figure below is read back from the animation the frames were rendered from (`gear_heart_showcase.py --motion`), not typed in by hand.

## What moves, and what never does
- **The 15 gears turn, each about its own pin, on every frame from the first to the last.** Nothing else moves.
- **The plate and the 15 pins never move.** The script stops with an error if one does, or if a gear leaves its pin.
- **The speed never changes:** the knob turns 2 degrees a frame (60 degrees a second) for all 270 frames of the cut.
- **Neighbors turn opposite ways.** A gear with fewer teeth turns faster, in proportion.

## Each gear
| Gear | Teeth | Turns | Degrees a second | Turns in the 9 s clip |
|---|---|---|---|---|
| top | 20 | against the knob | 48 | 1.20 |
| right1 | 16 | with the knob | 60 | 1.50 |
| right2 | 12 | against the knob | 80 | 2.00 |
| right3 | 16 | with the knob | 60 | 1.50 |
| right4 | 12 | against the knob | 80 | 2.00 |
| right5 | 16 | with the knob | 60 | 1.50 |
| right6 | 12 | against the knob | 80 | 2.00 |
| bottom | 16 | with the knob | 60 | 1.50 |
| left6 | 12 | against the knob | 80 | 2.00 |
| left5 | 16 | with the knob | 60 | 1.50 |
| left4 | 12 | against the knob | 80 | 2.00 |
| left3 | 16 | with the knob | 60 | 1.50 |
| left2 | 12 | against the knob | 80 | 2.00 |
| left1 | 16 | with the knob | 60 | 1.50 |
| knob | 16 | the knob itself | 60 | 1.50 |

| Time in the cut | Shot and frame | Knob | 16-tooth gears | 12-tooth gears | 20-tooth gear |
|---|---|---|---|---|---|
| 0.00 s | h_wide2 1 | 0.0 deg | 0.0 deg | 0.0 deg | 0.0 deg |
| 1.00 s | h_wide2 31 | 60.0 deg | 60.0 deg | 80.0 deg | 48.0 deg |
| 2.00 s | h_wide2 61 | 120.0 deg | 120.0 deg | 160.0 deg | 96.0 deg |
| 3.00 s | h_close2 1 | 180.0 deg | 180.0 deg | 240.0 deg | 144.0 deg |
| 4.00 s | h_close2 31 | 240.0 deg | 240.0 deg | 320.0 deg | 192.0 deg |
| 5.00 s | h_close2 61 | 300.0 deg | 300.0 deg | 400.0 deg | 240.0 deg |
| 6.00 s | h_close2 91 | 360.0 deg | 360.0 deg | 480.0 deg | 288.0 deg |
| 6.50 s | h_wide2 196 | 390.0 deg | 390.0 deg | 520.0 deg | 312.0 deg |
| 7.00 s | h_wide2 211 | 420.0 deg | 420.0 deg | 560.0 deg | 336.0 deg |
| 8.00 s | h_wide2 241 | 480.0 deg | 480.0 deg | 640.0 deg | 384.0 deg |
| 8.97 s | h_wide2 270 | 538.0 deg | 538.0 deg | 717.3 deg | 430.4 deg |

Every gear on every frame of both shots (270 + 105 frames): the angle in the animation differs from knob angle x 16 / its teeth by 0.0003 deg at most. Nothing but the 15 gears moves: the plate and the 15 pins stay still.

Angles in the second table are how far each gear has turned since the first frame. The cut is one unbroken turn seen from two cameras: wide (0.0 to 3.0 s), close (3.0 to 6.5 s), wide again (6.5 to 9.0 s).

## Motion on frame 1, and at the cuts
Measured on final.mp4 itself, as the average change in brightness from one frame to the next:

| Stretch | Change per frame |
|---|---|
| Frame 1 to frame 2 | 0.715 |
| Wide shot, first 25 frames | 0.710 to 0.727 |
| Last two frames before cut 1, first three after | 0.76, 0.76, then 2.05, 2.08, 2.08 |
| Close shot | 2.04 to 2.26 |
| Last two frames before cut 2, first three after | 2.03, 2.01, then 0.78, 0.78, 0.79 |
| Wide shot again | 0.766 to 0.790 |

- **The gears are at full speed on the first frame.** The first frame-to-frame change is the same size as every later one in that shot.
- **No slowing into a cut and no speeding up out of one.** The close shot changes more per frame only because the gears are bigger on screen.
- The video has 270 frames and no repeated frame.

**The first take failed this.** Its gears eased in from rest: the first frame moved about a sixth as far as the later ones, and each shot started and stopped. I threw it out and rendered again with the easing off.

## Do the teeth cut into each other?
`gear_heart_showcase.py --check`, run today on the exported gears. Every gear is posed at the angle the clip gives it and each of the 15 meshing pairs is measured for overlap, at knob angles from 0 to 96 degrees in 3 degree steps. That is just over four teeth of travel, and the pattern repeats every tooth.

**MESHING OK: 0.0000 mm³ of overlap at 33 poses, 15 pairs.**
The check can fail. Run earlier today with the gears set wrong, it measured: one gear half a tooth out of phase, 42.1 mm³; one gear turning the wrong way, 30.0 mm³; one gear at the wrong ratio, 30.0 mm³.

## Parts on screen, counted
| Part | Count | Moves? |
|---|---|---|
| Heart plate | 1 | no |
| Axle pins | 15 | no |
| Gears (14 round the heart, 1 knob gear) | 15 | yes: each turns about its own pin |

Nothing appears or vanishes. The close shot shows part of the heart, so fewer than 15 gears are in frame from 3.0 to 6.5 s.

## Text and parts
- The hook ("15 gears / one knob") sits above the heart and touches no gear. The first take's hook covered two gears; the wide shot was re-framed.
- The end card sits below the heart.
- The caption in the close shot covers part of the bottom gear and the plate's edge from 3.3 to 6.5 s. The knob and the gears meshing with it are clear.

## What I looked at
Stills at 0.0, 1.5, 2.95, 3.02, 4.5, 6.45, 6.52 and 8.9 s of final.mp4; frames 1, 90, 196 and 270 of the wide shot against the hook and end-card lines; the frame-to-frame measure above over all 270 frames.

## Known limits (not failures of a check, but worth your eye)
- **No hand.** The knob turns by itself. On the real print a hand turns it.
- **Example colors.** The print files carry no colors.
- **The heart is small in the wide shot** (about 70% of the frame's width), because it has to stay clear of the hook above and the end card below.
- **It is not print-in-place.** The clip does not say it is.
