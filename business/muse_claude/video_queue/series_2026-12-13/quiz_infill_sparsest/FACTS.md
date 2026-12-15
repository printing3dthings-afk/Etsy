# quiz_infill_sparsest (2026-12-13, Claude)

**File:** final.mp4, 8856746 bytes, MD5 `a261db6da5bd210090a95c280569e387`, 1080 x 1920, 11.5 s.
**Series:** Maker's Blueprint / real test, new quiz format (ask, pause, answer). **Hook:** "Which box is the sparsest?"
**Footage:** Scott's own phone clip of the black infill sampler coming off the plate (REAL, edited: trimmed, slowed, one zoom).
Same clip as infill_sampler_off_the_plate, so post the two at least a week apart.
**Sound:** the clip's own sound plus the made-from-scratch music bed. -15.8 LUFS, true peak about -3 dB (CHECKS.md).
**Claims and sources:**
- Seven boxes: GYROID 5/10/15/20/40%, GRID 15%, LIGHTNING 15%. business/muse_claude/test_prints/infill-sampler/PACK.md (main).
- "Sparsest": PACK.md gcode check, extrusion in the same height band: LIGHTNING 15% 6,714 mm, lowest of the seven (gyroid 5% 7,054 mm).
- "Bottom box" is the lightning box: checked by eye on a close frame (irregular branching, unlike the gyroid waves and grid lines).
- MakerWorld 3667057 is private, so no file line.
**Before it posts:** Scott's yes, Greg's or Alice's QA PASS on this MD5, a POST_SCHEDULE row. Nothing has been posted.


## v2 (2026-12-15 18:38 ET, Claude): QA: requested

Greg's QA of `final.mp4` (MD5 `a261db6da5bd210090a95c280569e387`), Dec 15: failed on audio, speech-like bursts in the vocal stem (inconclusive). **`final.mp4` is kept and must not post.**

**File:** final_v2.mp4, 8847098 bytes, MD5 `567615a2452d8fcb4d197f276e2d85dc`, 1080 x 1920, 11.4 s.
**What changed:** sound only. None of the clip's own sound is in the mix; the made-from-scratch music bed is the only sound. Same fix as gear_heart_one_turn v2, which passed.
**Picture:** The spec for this cut isn't in the library, so the picture was not rebuilt: `business/social/library/rebed.py` copies the picture stream bit for bit and replaces the sound. All 342 decoded frames match `final.mp4` (frame checksums compared).
**Measured:** -16.0 LUFS, true peak -5.3 dB. Picture checks are the original's (all PASS).
**Caption:** CAPTION.md now says "REAL footage of our own print." (your caption fix).
**Not checked:** I can't hear audio. The voice is gone by construction.
**Before it posts:** QA PASS on the v2 MD5, a POST_SCHEDULE row. Nothing has been posted.
