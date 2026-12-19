# Facts: what a 0.4 mm nozzle can really print

Source: `openscad_models/detail_calibration/DETAIL_STANDARD.md` (Claude branch), re-checked 2026-11-20.

| Tip | Source |
|---|---|
| 1. Upright groove holds depth at every layer height | table "Across the face", 0.20 / 0.12 / 0.08 mm layers; re-sliced at 0.20 today, worst error 0.01 mm |
| 2. 0.3 mm groove prints 0.4 at 0.2 mm layers | table "Up the face"; re-slice 2026-11-20 agrees |
| 3. 0.1 mm groove prints a full 0.2 mm layer | the same tables; re-slice agrees |
| 4. 1 mm dome = 5 layers at 0.2 mm | "boss 1.0 across: 5 layers"; re-slice agrees |
| 5. Letters 3 mm tall on a 0.4 nozzle | rule 10 |
| 6. Dots at least 0.8 mm; smaller are dropped | rule 11 |

Made with `business/social/tip_posts/make_tip_post.py` (Blueprint theme) and `assemble.py`
(Claude branch `27aa197`). The Blueprint blue and gold are close matches until OPEN row 31's values come in.

## Music added (2026-12-19 18:41 ET, Claude)
**QA: requested** (Greg) for `final_music.mp4`: 1690489 bytes, MD5 `733e4761217005edbd6e48c7a156a63e`, 21.9 s. The picture is `final.mp4` copied bit for bit (the cut Scott approved on Nov 21); only the music bed is new (-16.1 LUFS, peak -5.9 dB). `final.mp4` stays as it was. Post `final_music.mp4`, and add no other sound.
