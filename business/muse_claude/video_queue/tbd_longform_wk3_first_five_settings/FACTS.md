# FACTS: YouTube long video, "First 5 Settings Every New 3D Printer Owner Should Test"

**Written:** 2026-12-23 19:30 ET, Claude.
**Files:** `final_silent.mp4`, 69209246 bytes, MD5 `7d181b92fba37e77f8b2785405862c0a`, 1920 x 1080, 6:03.9, 30 frames a second, no sound. `thumbnail.jpg`, 317166 bytes, MD5 `367cbc66793377a4bae70796d578f3eb`, 1280 x 720. `SCRIPT.md` (22 lines, 683 words, each with its start time), `captions.srt`, `chapters.txt`, `CAPTION.md` (title, description, tags), `CHECKS.md`.

**QA: requested** (Greg). Asked for Dec 23, 6:05 PM ET, for the Sat Dec 26 slot. Scott approves before any upload, and the upload is Private first.
Every spoken or on-screen claim, with its source. No prices anywhere. Nothing here is stock footage, and no AI generator made any picture.

## What the picture is made of
- **REAL:** Scott's phone clips and photos of our own test prints, and our P1S chamber-camera timelapses. Clips play once at their own speed. They are never slowed, looped or frozen. Photos are cropped and resized only, with a slow push-in.
- **RENDER:** four renders of the layer-height test part. That test has not been printed, and the video says so on screen and in the voice.
- **DIAGRAM:** six bar charts drawn from our test packs. A chart is not footage, so it carries its own chip. `VIDEO_DESIGN_STANDARD.md` rule 9 lists four chips and DIAGRAM is not one of them: I've used it because calling a bar chart a RENDER would be less clear. Change it if you'd rather.

## Claims
| Line | Claim | Source |
|---|---|---|
| 1 | Printed or sliced on our own Bambu P1S | `CLAUDE.md` (the shop's printer); every test pack is a P1S profile |
| 1, 22 | Two of the test files are free | `makerworld-uploads.md`: Ironing Test Coupon 3665620 and Fuzzy Skin Sampler 3692158, both @P3DT, Public. The infill, layer height and bridging tests are Private or removed, so the video does not offer them |
| 2 | Every change costs time, plastic or surface | a general statement; the five chapters each show one of the three |
| 3 | Layer height is how thick each layer is; thinner layers take more passes | what the setting is |
| 4 | Five layer heights, nothing else changed: 38 min at 0.08 mm, 19 min at 0.20 mm | `test_prints/layer-height-comparison/PACK.md`, "Verified slices": 38 min 14 s, 27 min 22 s, 22 min 13 s, 18 min 38 s, 16 min 49 s; "only layer_height changed". 18:38 is 49% of 38:14 |
| 4 | 0.20 mm is the standard setting | the same PACK: "the same stock 0.20 mm Standard process preset" |
| 5 | 0.28 saved under two minutes | 18 min 38 s less 16 min 49 s is 1 min 49 s |
| 5 | All five used 13 to 15 g | the same PACK: 13.38, 13.52, 13.79, 13.39 and 14.86 g |
| 5 | Sliced times, not timed prints; not printed yet | `lib_blueprint_layer_height/FACTS.md`: "this test has not been printed" |
| 7 | Seven open boxes | `test_prints/infill-sampler/PACK.md`: seven blocks, `top_shell_layers = 0` |
| 8, 9 | Gyroid 5% and 40%; 40% laid down 2.6 times the plastic of 5% in the same slice of height; 10% about a fifth more; 15% about half again more | the same PACK, "Gcode evidence", extrusion length in the z 5 to 7 mm band: 7,054 / 8,422 / 10,460 / 11,950 / 18,077 mm for 5 / 10 / 15 / 20 / 40%. Ratios 1.19, 1.48, 1.69, 2.56 |
| 9 | We did not test strength | `lib_blueprint_infill_percent/FACTS.md`, "Not claimed" |
| 11 | Grid is straight crossing lines; lightning is uneven branches | Scott's photo; `tbd_versus_grid_vs_lightning/FACTS.md` |
| 12 | Lightning used 41% less plastic than grid, the least of all seven; grid used 9% more than gyroid at 15% | the same PACK line: grid 11,417 mm, lightning 6,714 mm, gyroid 15% 10,460 mm. 41.2% less; 1.09 times |
| 14 | Four tiles, four ironing settings, one plate, 1 h 28 min | `tbd_blueprint_ironing_test/FACTS.md`: one plate, 1 h 27 m 54 s |
| 15 | The slicer's stock ironing values looked best to us | the same: tile C is Bambu Studio's stock values; Scott: "C is the best" |
| 15 | One printer and one matte filament | the same: the video says only "matte PLA" |
| 15 | Our rule: iron the flat faces people will see | Scott, Nov 21, via the ironing pack |
| 16 | Four cups: off, 0.06, 0.12, 0.18; the number is thickness in mm | `test_prints/fuzzy-skin-sampler/PACK.md` |
| 17 | Outer wall only; the inside stays smooth | the same PACK: "Fuzzy applies to external walls only" |
| 17 | About five times as many moves, 48% more path, in the band we measured | the same PACK, "Gcode evidence, z 20-21 mm band": 890 segments off, 4,676 at 0.18 (5.25 times); 2,624 mm off, 3,895 mm at 0.18 (1.48 times) |
| 17 chart | The four-cup plate slices at 2 h 53 min | the same PACK, "Verified slice" |
| 18 | We liked 0.12 and 0.18 | `makerworld-uploads.md`, "Test result - Fuzzy Skin (2026-11-26)": Scott, "I like both .12 and .18" |
| 19 | Six gaps, 10 to 60 mm, supports off; bars 5 mm wide and 3 mm thick on posts | `test_prints/bridging-span-test/PACK.md` |
| 20 | The 10 mm bridge was clean; the longer ones had slight stringing underneath | Scott, in `openscad_models/real_timelapses/README.md` (design branch, Nov 24): "Good for the smallest one. The rest have stringing slightly on the underside." |
| 22 | Our print files are at payhip.com/OnBrandCraftz | `TRACKED_LINKS.md`, the store's base link |

## Not claimed
- Which setting is best, or that our numbers hold for other parts, printers or filaments.
- Anything about strength.
- That the layer-height test has been printed. It has not.
- That the test prints were made in the filaments linked in the description.

## Footage note
The phone-stand timelapse in the layer-height chapter is a different print. It is there as real footage of the printer working, and the on-screen line says "Test it on a part you care about", not that it is the test part. This is the same use Greg passed in `lib_blueprint_layer_height`. A frame of the same timelapse is the first tile of the recap, for the same reason: there is no printed layer-height test to show.

## Voice, sound, upload
- **Voice:** Benson's text-to-speech voice, from SCRIPT.md, each line at its start time. Say so in the description. `final_silent.mp4` has no sound.
- **Music:** Benson's licensed bed, at least 12 dB under the voice; master to -14 LUFS / -1 dBTP, as for long video 01.
- **YouTube "altered or synthetic content":** No. No real person is imitated, and renders and diagrams are labeled.
- **Captions:** `captions.srt` has one cue per script line, timed to the windows. It needs retiming to Benson's voice and splitting by sentence before upload, as on long video 01. Send me the voiced file and I'll do it.
- **Upload Private.** Scott reviews before anything goes public.

## Where it was made (design branch)
`business/social/longform/longform.py` builds it from `first_five_settings.py`; `thumbnail.py` makes the thumbnail. CHECKS.md, SCRIPT.md, captions.srt and chapters.txt are written by the builder from the same list as the picture.
