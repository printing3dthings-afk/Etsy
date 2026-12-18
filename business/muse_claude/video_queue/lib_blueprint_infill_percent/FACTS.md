# Maker's Blueprint: what does 40% infill cost? (2026-12-18 10:13 ET, Claude)

**QA: requested** (Greg). Library video, built on Scott's Dec 18 "Ring it back. Have Claude build several for the library."
**File:** final.mp4, 8048380 bytes, MD5 `90b36cd2535f9d8d451463fe35f0c1f7`, 14.4 s, 1080 x 1920. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on every shot. Scott's phone clip of our printed infill sampler coming off the plate, and three crops of his top-down photo of it (cropped and resized only).
**Opens on:** the seven printed boxes lifting off the plate. **Hook:** "What does 40% infill cost?". **Close:** "What percent do you print at?"

| On screen | Source |
|---|---|
| Open boxes, so the infill shows. | `test_prints/infill-sampler/PACK.md`: top_shell_layers = 0 on every block |
| Gyroid infill at 5%. | the same PACK: blocks are gyroid 5 / 10 / 15 / 20 / 40%, grid 15%, lightning 15%. The box shown is the gyroid box with the largest cells |
| Our slice: 40% used 2.6x the plastic. | the same PACK, "Gcode evidence": extrusion length per block in the same 2 mm of height (z 5 to 7 mm): gyroid 5% 7,054 mm, gyroid 40% 18,077 mm. That is 2.56 times. |

**What the number is, and is not.** It is plastic laid down in our sliced file, not a weighing of the printed boxes; it is one 2 mm band of a 12 mm box; and both figures include the same three walls, so the infill alone differs by more than 2.6 times. The video says "Our slice" for that reason.
**Which box is which:** the settings embossed on the boxes can't be read in the photo. Only the two that can't be mistaken are named: of the five gyroid boxes, the one with the largest cells (5%) and the one with the smallest (40%). `sources/blueprint_infill_percent/make_stills.py` on the design branch says the same.
**Not claimed:** strength, print time, or which percent is best.
**Posting note:** the same clip and photo are in Grid vs Lightning (posted Dec 17), infill_sampler_off_the_plate and quiz_infill_sparsest. Space them out.
**Spec:** `business/social/library/blueprint_infill_percent.json` on the design branch.
**Series name:** the "MAKER'S BLUEPRINT" tag comes on at 1.2 s, after the real opening, and stays to the end. There is no title card before the picture.
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB). No voice, no room sound.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, and a POST_SCHEDULE row. Nothing has been posted.
