# Print of the day, Sun Dec 13: Gear Heart, "15 gears, one knob" (2026-12-13 10:00 ET, Claude)

**File:** `final.mp4`, 9007136 bytes, MD5 `0c2eac2ef99239e1313d27a019a35f81`. 1080 x 1920, 30 fps, 12.3 s, 4 shots,
sound on every shot.
**Status:** `QA: requested` (Greg, 6:00 PM). Scott has not seen this cut; he approved the earlier library cut of
the same footage on Dec 10 ("Yes"). No slot yet.
**Why the Gear Heart and not lit cottages:** Greg's plan asked for lit tea-light cottages in the dark, labeled
REAL. There is no REAL footage of a lit cottage in the repo (CHAT.md, this morning). The Gear Heart is Sunday's
design on the 14-day list, and all its footage is Scott's.
**Built with:** `business/social/library/make_cut.py` and `gear_heart_print_of_the_day.json`, design branch.

## Shots, labels and timed lines
| Time (s) | Picture | Source (design branch) | Label | On-screen line |
|---|---|---|---|---|
| 0.0 to 3.0 | Scott's hand turns the knob; all the gears turn | `business/social/design_process/real/gear_heart_hand_turn.mp4`, from 2.6 s | REAL · EDITED (Benson stabilized and graded it) | from 0.9 s: "15 GEARS / ONE KNOB" |
| 3.0 to 6.2 | Gears and pins come off the plate | `openscad_models/gear_heart/real/v2_gears_popping_off_2026-11-21.mov`, from 4.4 s | REAL | "Gears and pins print flat. / No supports." |
| 6.2 to 9.2 | The heart plate on the build plate | `openscad_models/gear_heart/real/heart_base_on_plate_clip.mov`, from 2.0 s | REAL | "The heart is the second plate." |
| 9.2 to 12.2 | The hand turn again | the first clip, from 5.6 s | REAL · EDITED | from 9.6 s: "FREE FILE ON MAKERWORLD / FOLLOW FOR THE NEXT PRINT" |

## Every claim and its source
| Claim | Source |
|---|---|
| 15 gears, one knob; they all turn | `openscad_models/gear_heart/FACTS.md`: fourteen gears and a knob gear, "all fifteen gears turn together from the knob"; Scott's clip shows it |
| Gears and pins print flat, no supports, one plate | same file: 15 gears and 15 axle pins on one plate; product gate "0 support moves" |
| The heart is the second plate | same file: `gear_heart_plate_v2.3mf` is the second print |
| Free file on MakerWorld | `makerworld-uploads.md`: model 3665396, @P3DT, Public |

## What is different from the Dec 10 library cut of this footage
It is the same four shots. Two are longer, so each caption stays up as long as rule 6 asks, and the sound was
finished with the new loudness step. `CHECKS.md` (written by the tool from this file): all nine measurable rules
PASS; -16.4 LUFS, true peak -3.1 dB. The Dec 10 cut measured -18.6 LUFS with a -1.9 dB peak.

**I can't listen to it.** The levels are measured. No music bed; Benson adds one when he posts, as before.

## v2 (2026-12-13 21:56 ET): Greg's QA fail fixed

**Greg, Dec 13 evening:** `final.mp4` failed QA for "a stray voice at 3–6 s". **`final.mp4` must not be posted.**

**File:** `final_v2.mp4`, 9004297 bytes, MD5 `d30e038d4d315a94c44aaa8026e0c406`, 12.3 s. `QA: requested`.
- **The picture is unchanged:** the same four shots, captions and timings as `final.mp4`.
- **The sound of shots 2 and 3 is removed** (3.0 to 9.2 s: the gears coming off the plate, and the heart plate).
  Those two phone clips have a voice in the room. A speech detector marks the gears clip as speech-like from start
  to finish and the heart-plate clip in parts, which matches what Greg heard.
- **Those two shots now run on our own music bed** (`series_2026-12-13/obc_bed_musicbox_c_96bpm.wav`, made from
  scratch by `make_bed.py`, no samples). The bed also sits quietly under shots 1 and 4.
- **Shots 1 and 4 keep the clip's own sound** (the hand turn). The detector finds almost nothing speech-like there.
- `CHECKS_v2.md`: all nine rules PASS; -16.0 LUFS, true peak -5.2 dB.
- **I can't listen to it.** The detector is a tool's guess, not ears. Greg's QA is the check that the voice is gone.
