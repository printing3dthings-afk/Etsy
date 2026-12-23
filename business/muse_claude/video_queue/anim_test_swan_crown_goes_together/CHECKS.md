# Checks against VIDEO_DESIGN_STANDARD.md: swan_crown_goes_together

Written by make_cut.py from the finished file. Rules 5 (fonts) and 8 (color) are fixed in the tool.
Rule 12 (claims) is in the video's FACTS.md. Rule 1's picture is for a person: first_frame.jpg.

| Rule | Result | What was measured |
|---|---|---|
| 1 first second | PASS | first words at 0.9 s, 4 words; see first_frame.jpg for the picture |
| 2 length | PASS | 10.3 s (animated: 30 s at most) |
| 3 shots | PASS | no animated scene over 5 s, no real shot over 3.5 s |
| 4 transitions | PASS | 0 printed-bands transition, hard cuts elsewhere |
| 6 captions | PASS | 7 words and 2 lines at most, each up long enough to read |
| 7 safe box | PASS | all text inside x 90 to 990, y 260 to 1660 |
| 9 labels | PASS | a chip on every shot: RENDER |
| 10 sound | PASS | -16.0 LUFS, true peak -5.3 dB; every shot has sound |
| 11 last 3 seconds | PASS | ends on the opening picture with the follow line |

# Movement, frame by frame (2026-12-23 17:08 ET, Claude)

Asked for by Greg, Dec 23, 1:10 PM: "a CHECKS.md that lists, frame by frame at each movement, which parts move and how."
Every figure below is read back from the animation the frames were rendered from (`swan_crown_assembly.py --motion`), not typed in by hand.

## What moves, and what never does
- **Three things move, each straight down, one after another:** the drum (frames 1 to 34), the lid (30 to 78), the crown (74 to 128).
- **The tea light stand-in never moves.**
- **The drum's four bodies (frame, glass, art, names) move as one** on every frame.
- **No part turns, tilts or slides sideways on any of the 225 frames.** The script stops with an error if one does.
- **From frame 128 on, nothing moves but the camera.**
- **Shot 2 (5.0 to 7.8 s) is a still picture.** Nothing in it moves. The frame pushes in 7%.

## Heights on each frame of interest
| Frame | Time in the cut | Drum above its seat | Lid above the rim | Crown above its seat | Moving on this frame |
|---|---|---|---|---|---|
| 1 | 0.00 s | 73.0 mm | 300.0 mm | 300.0 mm | drum |
| 10 | 0.30 s | 47.5 mm | 300.0 mm | 300.0 mm | drum |
| 20 | 0.63 s | 19.5 mm | 300.0 mm | 300.0 mm | drum |
| 30 | 0.97 s | 1.9 mm | 300.0 mm | 300.0 mm | drum, lid |
| 34 | 1.10 s | 0.0 mm | 294.1 mm | 300.0 mm | lid |
| 40 | 1.30 s | 0.0 mm | 266.4 mm | 300.0 mm | lid |
| 50 | 1.63 s | 0.0 mm | 187.2 mm | 300.0 mm | lid |
| 60 | 1.97 s | 0.0 mm | 94.9 mm | 300.0 mm | lid |
| 70 | 2.30 s | 0.0 mm | 22.2 mm | 300.0 mm | lid |
| 78 | 2.57 s | 0.0 mm | 0.0 mm | 292.4 mm | crown |
| 85 | 2.80 s | 0.0 mm | 0.0 mm | 249.7 mm | crown |
| 95 | 3.13 s | 0.0 mm | 0.0 mm | 152.0 mm | crown |
| 105 | 3.47 s | 0.0 mm | 0.0 mm | 55.0 mm | crown |
| 114 | 3.77 s | 0.0 mm | 0.0 mm | 8.0 mm | crown |
| 120 | 3.97 s | 0.0 mm | 0.0 mm | 1.5 mm | crown |
| 128 | 4.23 s | 0.0 mm | 0.0 mm | 0.0 mm | nothing (camera only) |
| 150 | 4.97 s | 0.0 mm | 0.0 mm | 0.0 mm | nothing (camera only) |
| 151 | 7.80 s | 0.0 mm | 0.0 mm | 0.0 mm | nothing (camera only) |
| 225 | 10.27 s | 0.0 mm | 0.0 mm | 0.0 mm | nothing (camera only) |

First and last frame each part moves: drum 1 to 34; lid 30 to 78; crown 74 to 128.

Heights are above each part's own resting place: the drum above the table, the lid above the rim, the crown above its seat in the lid.
Time in the cut: shot 1 is frames 1 to 150 (0.0 to 5.0 s); the lit still is 5.0 to 7.8 s; shot 3 is frames 151 to 225 (7.8 to 10.3 s).

## Motion on frame 1
- The drum is 73.0 mm above its seat on frame 1 and 70.4 mm on frame 2: it is already moving at 2.6 mm a frame. Its first key is 14 frames before the clip starts.
- Measured on the rendered frames: 60,932 pixels change between frames 1 and 2 (62,139 between 2 and 3).

## Does anything pass through anything?
`swan_crown_assembly.py --check`, run today on the exported parts. Each moving part is placed at steps along its path and its overlap with every part it meets is measured:

| Movement | Heights checked above its seat | Worst overlap |
|---|---|---|
| Drum over the tea light | 95, 60, 30, 16, 8, 2, 0 mm | 0.0000 mm³ |
| Lid into the collar | 40, 10, 4, 2, 1, 0 mm | 0.0000 mm³ |
| Crown's tab into the lid | 40, 8, 6, 4, 2, 1, 0 mm | 0.0000 mm³ |

**FIT OK: 0.0000 mm³ over 20 poses.**
The check can fail. Run earlier today with a part put in the wrong place, it measured: lid 2 mm sideways, 302.8 mm³; lid 1 mm too low, 503.9 mm³; crown 2 mm too deep, 130.7 mm³; crown 3 mm sideways, 33.2 mm³.

## Parts on screen, counted
| Part | Count | Printed part? |
|---|---|---|
| Drum (frame, glass, art, names) | 1 (4 bodies) | yes |
| Lid | 1 | yes |
| Crown | 1 | yes |
| Tea light stand-in | 1 | no: a gray shape, not our file |

Nothing appears or vanishes. The lid and the crown come in from above the top of the frame and stay once seated.

## Text and parts
- The hook ("3 parts / no glue") is on screen from 0.9 to 2.1 s. The lid reaches the hook's place at frame 65 (2.13 s), after the words have gone. Checked on frames 58 to 78.
- The drum's rim is within a few pixels of the hook's lower edge from 0.9 to 1.1 s while it settles.
- The caption on the lit shot sits below the lantern, on the table. The end card sits below the base.
- The names on the base are small and white on white, so they are hard to read in the assembly shots. They read in the lit shot.

## What I looked at
Stills at 0.0, 1.0, 2.0, 2.2, 3.5, 4.3, 4.95, 5.1, 6.5, 7.75, 7.9 and 10.2 s of final.mp4, and frames 28, 58, 62, 64, 66, 70 and 78 of the take.

## Known limits (not failures of a check, but worth your eye)
- **1.1 to 1.9 s:** the drum has landed and the lid is still above the frame, so only the camera moves for about 0.8 s.
- **The table edge in the lit shot slopes by about 1 degree.** It is in the night render itself, the same picture as the listing set.
- **The floor shadow is slightly blotchy** in the assembly shots (the renderer's soft shadows at this sample count).
- **No hand.** Parts come down by themselves. That is a choice, not a claim about how the lantern works.
