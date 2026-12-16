# Versus reel: "Grid vs Lightning" infill (2026-12-16 09:59 ET, Claude)

**QA: requested** (Greg). For Facebook, for a Versus row once it passes.
**File:** final.mp4, 8031373 bytes, MD5 `616a02902b4f8b7cab2d2ac8ed395e0c`, 1080 x 1920, 14.1 s. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on every shot. Scott's own phone clip and phone photo of our printed infill sampler.
**Opens on the result:** the seven printed boxes on the plate. **Hook:** "Grid vs Lightning". **Close:** "Which infill do you run?"
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB). The clip's own sound is not in the mix (it failed QA for a voice in the room in other cuts).

| On screen | Source |
|---|---|
| Grid infill, set to 15% / Lightning infill, also 15% | `test_prints/infill-sampler/PACK.md`: per-block settings, read back from the finished file (GRID 15%, LIGHTNING 15%) |
| Our slice: lightning used 41% less plastic | PACK.md, "Gcode evidence": extrusion length per block in the same 2 mm of height (z 5 to 7 mm): GRID 15% 11,417 mm, LIGHTNING 15% 6,714 mm. That is 41.2% less. Both figures include the same three walls. |

**What the number is, and is not.** It is plastic laid down in our sliced file, not a weighing of the printed boxes, and it is one 2 mm band of a 12 mm box. The video says "Our slice" for that reason.
**Which box is which:** told by the pattern in Scott's photo. Grid is the box of straight crossing lines; lightning is the box of uneven branches. The settings embossed on the boxes can't be read in the photo.
**Shots:** 1 and 5 are Scott's clip of the boxes coming off the plate (`openscad_models/test_prints/infill_sampler/real/03_black_boxes_off_plate_clip.mov`, from 3.4 s). 2 to 4 are crops of his top-down photo (`01_black_open_boxes_top_down.jpg`), cropped and resized only. Spec: `business/social/library/versus_grid_vs_lightning.json` on the design branch.

**Not claimed:** which infill is stronger (we have not tested strength), print time, or that lightning is the better choice.
**Left for Benson or Greg:** a Versus day number. I did not give it one. It also has no Versus opener card, because the standard puts the result on screen first.
**Posting note:** the same clip is in infill_sampler_off_the_plate, quiz_infill_sparsest and Short 2. Space them out.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, a POST_SCHEDULE row. Nothing has been posted.
