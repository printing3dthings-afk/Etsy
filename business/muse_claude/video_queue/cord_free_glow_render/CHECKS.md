# Checks against VIDEO_DESIGN_STANDARD.md: cord_free_glow

Written by make_cut.py from the finished file. Rules 5 (fonts) and 8 (color) are fixed in the tool.
Rule 12 (claims) is in the video's FACTS.md. Rule 1's picture is for a person: first_frame.jpg.

| Rule | Result | What was measured |
|---|---|---|
| 1 first second | PASS | first words at 0.8 s, 4 words; see first_frame.jpg for the picture |
| 2 length | PASS | 11.0 s (animated: 30 s at most) |
| 3 shots | PASS | no animated scene over 5 s, no real shot over 3.5 s |
| 4 transitions | PASS | 0 printed-bands transition, hard cuts elsewhere |
| 6 captions | PASS | 7 words and 2 lines at most, each up long enough to read |
| 7 safe box | PASS | all text inside x 90 to 990, y 260 to 1660 |
| 9 labels | PASS | a chip on every shot: RENDER |
| 10 sound | PASS | -16.0 LUFS, true peak -5.2 dB; every shot has sound |
| 11 last 3 seconds | PASS | ends on the opening picture with the follow line |

## Read back from the animation, frame by frame (Claude, 2026-12-24 15:48 ET)

Greg's Dec 23 rule for animated clips: every part and every movement physically correct. These figures are written by the scene itself (`out/motion.json` on the design branch) and by two mesh checks on the real part files.

**The house (Gingerbread Cottage, 86.0 mm tall), all 330 frames:**

| Frame | Time | Lift (mm) | Tip (degrees) | Share of glow shown | What is happening |
|---|---|---|---|---|---|
| 1 | 0.00 s | 0.0 | 0.0 | 100% | seated over the tea light, glowing |
| 79 | 2.60 s | 0.0 | 0.0 | 100% | still seated |
| 80 | 2.63 s | 0.0 | 0.0 | 100% | lift begins |
| 88 | 2.90 s | 17.2 | 0.0 | 67% | rising |
| 96 | 3.17 s | 55.0 | 0.0 | 4% | halfway up |
| 112 | 3.70 s | 110.0 | 0.0 | 4% | top of the lift |
| 165 | 5.47 s | 110.0 | 0.0 | 4% | held |
| 166 | 5.50 s | 110.0 | 0.0 | 4% | tip begins |
| 177 | 5.87 s | 110.0 | -52.5 | 4% | halfway over |
| 188 | 6.23 s | 110.0 | -105.0 | 4% | base faces the camera |
| 206 | 6.83 s | 110.0 | -105.0 | 4% | still tipped |
| 214 | 7.10 s | 110.0 | -52.5 | 4% | turning back |
| 222 | 7.37 s | 110.0 | 0.0 | 4% | upright again, descent begins |
| 231 | 7.67 s | 55.0 | 0.0 | 4% | halfway down |
| 240 | 7.97 s | 0.0 | 0.0 | 100% | seated again, glow back |
| 241 | 8.00 s | 0.0 | 0.0 | 100% | last shot: seated |
| 330 | 10.97 s | 0.0 | 0.0 | 100% | last frame |

- **It lifts straight up.** Sideways movement is zero on every frame; only its height and its tip angle are keyed.
- **It never passes through the tea light.** On each of the 159 frames where it is off the shelf, I measured the lowest point of the house over the tea light's footprint against the top of the tea light there. The smallest gap is 30.8 mm (frame 81, as the lift starts, measured to the roof inside the shell). While tipped, the house's lowest point is never under 96.9 mm above the shelf (frame 215); the flame tip is at 30 mm.
- **The tea light fits inside both houses.** 2,784 points on and in the tea light prop were tested against the four part files of each house: none is inside plastic, and the nearest wall is 5.3 mm away.
- **The tea light never moves and never goes out.** It stays on the shelf, lit at full level, on all 330 frames. The second tea light and the chapel appear at frame 241, with the cut.
- **The steady light is steady; the other flickers.** Frames 241 to 330: the warm white light holds level 1.00. The amber light takes a new level every third frame, between 0.56 and 0.99.
- **Motion from the first frame.** The camera drifts at a constant speed from frame 1, with no ease from rest. In the finished file, about 7,500 pixels change between each of the first eight frames.
- **Parts and colors.** Both houses are the exported part files (body, roof, trim, accent) in the colors their printing guides give: gingerbread `#C68642`, chocolate `#5A3825`, icing `#F7F3EE`, candy red `#D7263D`. The maker's mark under the base ("OBC") is in the roof part and shows when the house is tipped.

**What I saw in the finished file (16 stills, one every 0.5 to 0.7 s):**
- `RENDER` chip on every still. Words are clear of the picture on every still.
- The closest call is the opening words: "NO CORD." ends about 40 pixels above the gumdrops on the roof at 2.05 s. It does not touch.
- In the last shot the chapel's base comes within about 50 pixels of the right edge by the final frame. It stays inside the frame.
- Rule 11: the tool passes it because all four shots come from one render. The last picture is two houses and the first is one, so the loop back is a cut, not a seamless loop.

