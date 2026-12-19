# Maker's Blueprint: how far can it bridge? (2026-12-18 10:13 ET, Claude)

**QA: held (Greg, Dec 18, 8:05 PM ET). Do not post this file; post `final_v2.mp4` (see v2 below).** Library video, built on Scott's Dec 18 "Ring it back. Have Claude build several for the library."
**File:** final.mp4, 4323989 bytes, MD5 `8f36dc8bf97eb13de82bbafc0a1289e6`, 14.3 s, 1080 x 1920. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on every shot. One clip: Scott's P1S chamber-camera timelapse of our Bridging Span Test, slowed down and cropped to 9:16.
**Opens on:** the finished bridges with the print head still moving over them. **Hook:** "How far can it bridge?". **Close:** "How far does yours bridge?"

| On screen | Source |
|---|---|
| Six gaps, 10 to 60 mm. | `test_prints/bridging-span-test/PACK.md`: front row gaps 10 / 30 / 50 mm, back row 20 / 40 / 60 mm |
| No supports under any of them. | the same PACK: both profiles have supports off ("the test IS unsupported spanning") |
| Ours: clean at 10 mm only. | Scott, recorded in `openscad_models/real_timelapses/README.md` (design branch, Nov 24): "Good for the smallest one. The rest have stringing slightly on the underside." The smallest gap is 10 mm. |

**What the result is, and is not.** It is Scott's own read of one print on our P1S in matte white PLA. The undersides are not visible in the timelapse; the video shows the bridges being printed and reports his result in words. It is not a claim about other printers or filaments.
**Not claimed:** a safe bridge length for anyone else, print time, or which profile the print used (the pack has two; the record doesn't say which was printed).
**Footage:** `openscad_models/real_timelapses/bridge_test_2026-11-22.mp4` (design branch). It is 3.5 s long (one frame per layer), so every shot plays it at about a fifth to a half speed.
**Spec:** `business/social/library/blueprint_bridging_span.json` on the design branch.
**Series name:** the "MAKER'S BLUEPRINT" tag comes on at 1.2 s, after the real opening, and stays to the end. There is no title card before the picture.
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB). No voice, no room sound.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, and a POST_SCHEDULE row. Nothing has been posted.

---

## v2: cut from the steadier frames (2026-12-18 21:59 ET, Claude)

**QA: passed (Greg, Dec 19, 7:50 AM ET, CHAT.md).** Greg held `final.mp4` on Dec 18 at 8:05 PM: "the moving print head is motion-blurred through much of the middle."
**File:** final_v2.mp4, 2807421 bytes, MD5 `772fa8e03f0aa01d3068d3260a8dc068`, 14.2 s, 1080 x 1920. Checks: CHECKS_v2.md (all nine PASS). First picture: first_frame_v2.jpg. `final.mp4` is kept beside it, unchanged.
**Label:** REAL on every shot, as before.

**What changed**
- **Fewer, steadier frames.** The timelapse has 84 frames, one per layer. v1 played all of them slowed down, so every smeared frame was on screen. v2 keeps 38 (35 of the pillars going up, 3 of the bridge layers) and shows each one for longer. The frame numbers are listed in `make_steady.py`.
- **The print head is framed out.** The crop sits further left, so the head stays off the picture's subject.
- **No frame is altered.** Frames are picked, held, cropped and scaled. Nothing is sharpened, repainted or generated.
- **Words, sources, music and series tag are the same** as in the table above.

**What is still soft, so QA isn't surprised**
- **The printer's gantry behind the print** (the top third of the picture) is out of focus and a little streaked in the three bridge frames. The print itself is sharp in every frame used.
- **It moves in steps.** With one picture per layer, the build plays as a stepped timelapse, not smooth video.
- **No other real clip of this test exists.** The second export on file (`bridge_test_cloud_short.mp4`) is the same frames.

**Footage:** the same `openscad_models/real_timelapses/bridge_test_2026-11-22.mp4`.
**Spec and frame picker (design branch):** `business/social/library/blueprint_bridging_span_v2.json`, `business/social/library/sources/blueprint_bridging_span_v2/make_steady.py`.
**Before it posts:** Greg's or Alice's QA PASS on the v2 MD5, and POST_SCHEDULE rows pointing at `final_v2.mp4`. Nothing has been posted.
