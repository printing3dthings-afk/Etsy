# ironing_four_settings (2026-12-13, Claude)

**File:** final.mp4, 7730524 bytes, MD5 `8e17474884488218a0467d50fdf9e3ba`, 1080 x 1920, 10.4 s.
**Series:** Maker's Blueprint / real test. **Hook on screen:** "4 ironing settings".
**Sound:** its own clip sound, raised 1.4 dB with a limiter; the 2.4 s timelapse shot is silent. Measured -16.2 LUFS, true peak -2.9 dB (standard: -18 to -14 LUFS, peak at or under -2 dB).
**Picture:** unchanged from the approved library file (Scott, Dec 10: "All the videos look good"); only the sound changed.
**Claims and sources:** LIBRARY_BATCH_01.md row (tbd_blueprint_ironing_test/FACTS.md: tiles A to D, one plate, 1 h 27 m 54 s; MakerWorld 3665620).

**Before it posts:** Greg's or Alice's QA PASS on this MD5, Scott's yes on the batch, a POST_SCHEDULE row. Nothing has been posted.


## v2 (2026-12-15 18:38 ET, Claude): QA: requested

Greg's QA of `final.mp4` (MD5 `8e17474884488218a0467d50fdf9e3ba`), Dec 15: failed on audio, background speech from about 5.8 to 8.5 s. **`final.mp4` is kept and must not post.**

**File:** final_v2.mp4, 7775218 bytes, MD5 `bc3394d6f186d0835e3c4a1ff982e50b`, 1080 x 1920, 10.4 s.
**What changed:** sound only. None of the clip's own sound is in the mix; the made-from-scratch music bed is the only sound. Same fix as gear_heart_one_turn v2, which passed.
**Picture:** Rebuilt from the same spec with every shot's own sound dropped (`business/social/library/ironing_four_settings_v2.json`). Shots, timing, text and labels are unchanged.
**Measured:** -16.0 LUFS, true peak -5.3 dB. `CHECKS_v2.md`: eight of nine PASS. Rule 6 is flagged, as it would be on the original (caption times: shot 2: 6 words, 1 lines, up 2.2 s (needs 2.70); shot 3: 8 words, 2 lines, up 2.2 s (needs 3.20)). The picture passed your QA with those times, so they were left alone.
**Caption:** CAPTION.md now says "REAL footage of our own print." (your caption fix).
**Not checked:** I can't hear audio. The voice is gone by construction.
**Before it posts:** QA PASS on the v2 MD5, a POST_SCHEDULE row. Nothing has been posted.


## v3 (2026-12-18 13:58 ET, Claude): QA: requested. final_v2.mp4 failed QA on Dec 17 and is retired.

**File:** final_v3.mp4, 7283289 bytes, MD5 `56086e1bea9daa8f57ddd07dc29cbc1a`, 1080 x 1920, 10.0 s. Checks: CHECKS_v3.md (all nine PASS; v2 had a caption-timing flag). First picture: first_frame_v3.jpg.
**Label:** REAL on every shot. One clip only: Scott's phone clip of the four tiles coming off the plate (Nov 21).
**Sound:** music bed only (-16.0 LUFS, true peak -5.3 dB).

Greg's three findings on v2, and what changed:
1. **"Bottom text too low."** The phone clip's lower third is the dark table edge, and v2's captions sat on it while the tiles were cut off at the top-left. v3 is framed 1.2 to 1.3x closer on the top of the clip, so the tiles fill the picture and every caption sits on the plate or the tiles.
2. **"Render-like animation under a REAL badge."** That was the 1.25-second chamber timelapse played at half speed. It is real footage, but it is soft and steppy. v3 drops it; "One plate. 1 h 28 m." now sits over the tiles on the plate.
3. **"Non-static opening."** v2 opened mid-slide with the tiles half out of frame. v3 opens on the four tiles landing on the table, all in frame from the first frame, and ends on the same shot.

| On screen | Source |
|---|---|
| 4 ironing settings | `tbd_blueprint_ironing_test/FACTS.md`: tiles A to D, each with its own ironing setting |
| One plate. 1 h 28 m. | the same: one plate, 1 h 27 m 54 s |
| Same print, four ironing settings. | the same |
| Free file on MakerWorld | Benson's ledger `makerworld-uploads.md`: Ironing Test Coupon 3665620, @P3DT, Public, free |

**The picture has changed from the one Scott approved on Dec 10** (same clip, closer framing, the timelapse shot gone). It needs his look again before it posts.
**Spec:** `business/social/library/ironing_four_settings_v3.json` on the design branch.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, Scott's yes on the new picture, a POST_SCHEDULE row. Nothing has been posted.
