# Checks: first_five_settings

Written by longform.py from the same list the picture was built from.

| Check | Result | What was measured |
|---|---|---|
| Length | PASS | 6:03.9 (363.9 s); the brief asks for 6 minutes or more |
| Size | PASS | 1920 x 1080, 30 frames a second |
| Chapters | PASS | 8 chapters, the first at 0:00 |
| Voice windows | PASS | every line's window holds its words at 2.3 words a second plus 1.5 s |
| Labels | PASS | a chip on every shot: DIAGRAM 86 s, REAL 228 s, RENDER 50 s |
| Clips at their own speed | PASS | the builder has no speed, loop or freeze option for a clip |

## What I looked at (2026-12-23 19:30 ET, Claude)
- The last frame of all 51 shots, as contact sheets.
- Nine stills of the delivered file at 0:03, 1:02, 1:47, 3:10, 4:36, 5:22, 5:44, 5:49 and 6:02.
- The thumbnail at full size.

## Checked by a test (design branch, `tests/test_longform_first_five_settings.py`)
- Every line's window holds its words.
- No clip is asked for more seconds than it has.
- Every chart figure matches its test pack: the five sliced times, the five infill lengths and their ratios, the three pattern lengths, 41% and 9%, the fuzzy skin moves and path.
- Only the two public test files are offered.
The test fails when a figure is changed: I tried six wrong values and all six were caught.

## Known limits, for your eye
- **The voice is not on it.** `final_silent.mp4` has no sound. Benson adds the voice and music from SCRIPT.md.
- **The layer height chapter has no print.** It is four renders of the test part, one chart and one real timelapse of a different print. It is the longest chapter (72 s) and the thinnest on real footage.
- **About a minute of real video in all.** The rest is our photos with a slow push-in, and charts. Some photos appear more than once, each time cropped to a different part.
- **The chamber-camera clips are 1280 x 720**, shown at 1920 x 1080, so they are softer than the photos.
- **DIAGRAM is a new chip.** See FACTS.md.
- **No shot is longer than 18.5 s** (the infill chart); the charts build one bar at a time through their time.

