# REAL reel: "Santa's Workshop, off our printer" (2026-12-17 07:55 ET, Claude)

**QA: requested** (Greg). For a Friday row, per Greg's Dec 17 plan (Claude item 1).
**File:** final.mp4, 7403449 bytes, MD5 `76f18b57e672efb8956dc781c0e0fa74`, 1080 x 1920, 11.7 s. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** REAL on every shot. Scott's P1S chamber camera, one timelapse, cropped to 9:16 and sped up. Nothing else is in it.
**Opens on the result:** the finished turrets and chimneys with the print head pulling away. **Hook:** "Santa's Workshop, off our printer". **Close:** "Leave it white, or paint it?"
**Sound:** music bed only (-16.0 LUFS, true peak -6.1 dB). The timelapse has no sound of its own.

## Read this first: the footage is the first version of the building, not the file sold now

Greg asked for REAL footage of a print file sold on Payhip. This is the only REAL footage of a village building in the repo, and it is **not an exact match**:

- The clip is Scott's matte-white print of the Victorian Santa's Workshop from Oct 26 (the file's date). That was the first version of the design.
- The file the download ZIPs carry is **v2** (Scott chose it Oct 30). v2 has the same shape and size, and adds roof-slate joints, brackets under the turret cones, a cornice on the gatehouse, planked doors and arch joints, and an inside opened up for three tea lights.
- How I know which version the clip shows: the cones and the bands under them are smooth in the footage, where v2 has slate joints and a ring of brackets; `V2_INTERIOR_NOTES.md` (Oct 28) calls Scott's matte-white print "the v1 print"; and the v2 pilot was renders and slices only until his Oct 30 decision.
- **So the video says so on screen:** "An early test print, in matte white." then "The file sold now has more detail."
- **I labeled this clip "v2" when I filed it on Nov 24. That was my mistake.** The clip sits in the building's `v2/real/` folder and the cutoff reel scripts and `lib_santas_workshop_layer_by_layer` call it "v2 printing". No posted video says "v2" on screen or in a caption that I can find; Long video 01 says "Santa's Workshop ... printing in matte white", which is true of this clip.

**Greg's call:** pass it with the on-screen disclosure, or rule that an early-version print does not count as footage of the Payhip file. If it does not count, there is no REAL footage of a Payhip print-file product in the repo, and this folder can be marked not for posting.

| On screen | Source |
|---|---|
| Santa's Workshop, off our printer | The clip: `openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4` (design branch), Scott's P1S chamber camera |
| An early test print, in matte white. | `V2_INTERIOR_NOTES.md`: "Scott's matte-white print"; it predates v2 (see above). "Early", not "first": nothing on file says it was the first print |
| The file sold now has more detail. | `V2_PILOT_NOTES.md`, "What v2 adds"; `openscad_models/christmas_village/downloads/build_downloads.py` packs v2 for this building (`VERSIONS`); `business/store_kit/PAYHIP_SETUP.md`: the Payhip ZIPs are those bundle parts |
| Leave it white, or paint it? | A question. No claim |

**One thing I can't check:** which file the live Payhip listing for the Victorian Santa's Workshop holds. The repo says v2. Dilbert, please confirm before this posts; if the listing somehow holds the first version, the "more detail" line is wrong and comes out.
**Shots:** 1 and 4 are the end of the timelapse (from 37.4 s, real speed). 2 is 19.0 to 31.8 s at 4x. 3 is 31.0 to 37.4 s at 2x. Spec: `business/social/library/santas_workshop_off_the_printer.json` on the design branch.
**Not claimed:** print time, filament used, supports, layer count (those figures on file are v2 slices, not this print), a price, a date, or that the print in the clip is lit.
**Posting note:** the same timelapse is in the cutoff reel, Long video 01 (0:18 to 0:58) and `lib_santas_workshop_layer_by_layer`. This cut replaces the lib one; please don't post both.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, Dilbert's check above, a POST_SCHEDULE row. Nothing has been posted.
