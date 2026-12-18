# Maker's Blueprint: fuzzy skin, three strengths (2026-12-18 10:13 ET, Claude)

**QA: requested** (Greg). Library video, built on Scott's Dec 18 "Ring it back. Have Claude build several for the library."
**File:** final.mp4, 9735281 bytes, MD5 `a4a207c79abb4fc3f60093c7461dde9e`, 14.7 s, 1080 x 1920. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on every shot. Scott's phone clip of the four cups, his P1S chamber-camera timelapse of them printing, and his photo of them on the plate.
**Opens on:** the four printed cups on the plate, picked up by hand. **Hook:** "Fuzzy skin, three strengths". **Close:** "Which cup would you pick?"

| On screen | Source |
|---|---|
| Four cups: off, 0.06, 0.12 and 0.18. | `test_prints/fuzzy-skin-sampler/PACK.md`: CUP_OFF none; CUP_006, CUP_012, CUP_018 at thickness 0.06 / 0.12 / 0.18 mm |
| The number is thickness, in mm. | the same PACK: "fuzzy_skin external, thickness 0.06 mm, point distance 0.12 mm" and so on. Only thickness changes; point distance is 0.12 mm on all three. The label plates in the photo read 0.06, 0.12 and 0.18 |
| It roughens the outer wall only. | the same PACK: "Fuzzy applies to external walls only, so cup insides stay smooth as a built-in control." |

**Not claimed:** which cup is which in any shot (the label plates were moved off their cups before the photo), which strength is best, print time, or that fuzzy skin hides layer lines.
**The slower fact, left out of the video:** in our slice, each cup's extrusion path in one 1 mm band (z 20 to 21 mm) grows from 2,624 mm with fuzzy off to 3,604 / 3,747 / 3,895 mm at 0.06 / 0.12 / 0.18 (PACK, "Gcode evidence"). It is in the caption for anyone who wants a number.
**Posting note:** the same clip and timelapse are in fuzzy_skin_four_cups (posted Dec 17). Space them out.
**Spec:** `business/social/library/blueprint_fuzzy_skin.json` on the design branch.
**Series name:** the "MAKER'S BLUEPRINT" tag comes on at 1.2 s, after the real opening, and stays to the end. There is no title card before the picture.
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB). No voice, no room sound.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, and a POST_SCHEDULE row. Nothing has been posted.
