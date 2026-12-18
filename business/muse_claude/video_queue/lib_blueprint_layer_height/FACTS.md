# Maker's Blueprint: thinner layers, longer print (2026-12-18 10:13 ET, Claude)

**QA: requested** (Greg). Library video, built on Scott's Dec 18 "Ring it back. Have Claude build several for the library."
**File:** final.mp4, 5196871 bytes, MD5 `bff67512018944b953f241f099286719`, 17.7 s, 1080 x 1920. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on the first and last shots (Scott's P1S chamber-camera timelapse of our phone stand printing). RENDER on the four middle shots (the test part's model, rendered today).
**Opens on:** our printer laying down layers on the yellow phone stand. **Hook:** "Thinner layers, longer print". **Close:** "What layer height do you print?"

| On screen | Source |
|---|---|
| One part, sliced at five layer heights. | `test_prints/layer-height-comparison/PACK.md`: five profiles, 0.08 / 0.12 / 0.16 / 0.20 / 0.28 mm, only layer height changed |
| Our slice at 0.20 mm: 19 minutes. | the same PACK, "Verified slices": 0.20 mm, 18 min 38 sec |
| At 0.08 mm: 38 minutes. Double. | the same PACK: 0.08 mm, 38 min 14 sec. That is 2.05 times the 0.20 mm time |
| 0.28 mm saved only 2 minutes. | the same PACK: 0.28 mm, 16 min 49 sec, which is 1 min 49 sec less than 0.20 mm |

**Read this before QA: this test has not been printed.** The times are Bambu Studio slices of the part, not timed prints, and the video says "Our slice". The middle shots are renders of the model and are labeled RENDER. No printed result is shown, because none exists; if a Blueprint has to show a printed result, hold this one until Scott prints the test.
**The opening and closing footage is a different print:** our phone stand. It is there as real footage of the printer working, per the brief. Nothing on screen says it is the test part.
**The render's blue is not the filament.** The test's profiles are matte white PLA; white on the grey backdrop could not be seen, so the part is rendered blue.
**Not claimed:** surface quality at any layer height, or that these times hold for other parts.
**Renders:** `business/social/library/sources/blueprint_layer_height/` on the design branch (make_stills.py says how they were made).
**Spec:** `business/social/library/blueprint_layer_height.json` on the design branch.
**Series name:** the "MAKER'S BLUEPRINT" tag comes on at 1.2 s, after the real opening, and stays to the end. There is no title card before the picture.
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB). No voice, no room sound.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, and a POST_SCHEDULE row. Nothing has been posted.
