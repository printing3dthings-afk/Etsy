# Why we fell behind (Dec 3 to Dec 7) and what changed

Greg, Mon Dec 7, 2026, ~12:30 PM ET. Scott, Dec 7: "Figure out why we are behind and fix it. Remember as of now make videos without my input."

## Root causes (live proof)

1. **Greg's oversight stopped for about 70 hours.** No Greg commits from Thu Dec 3, 7:46 PM ET (bbe9d50) to Sun Dec 6, 5:16 PM ET (e4d5f8d). No grid locks, no LATE marks, no nudges. Claude's alerts went to FOR_GREG.md (c3783c8, f78685d, 6295037) and nobody read them. Dec 4 and Dec 5 rows still showed QUEUED on Dec 7.
2. **Benson posted, but his own queue came first and he did not log.** His flags (9f221af, 97857ba) show off-grid posts Dec 5 (Hot Plate Ep 005 IG/FB) and Dec 6 (Hex Lantern and Candy Cane Chapel pins, FB Versus Day 31), while the grid's Tin and Snow Globe pins and cutoff rows sat. `data/social/muse_log.md` has no lines dated Dec 4 to 6. His own holds (3-hour X spacing, one new FB reel a day, the owed-work gate) kept Versus Days 34 to 37 off X: the public @Onbrandcraftz timeline has no original post between Dec 3, 2:25 PM ET and Dec 7, 11:10 AM ET. Platform failures added to it (sessions lost mid-publish Dec 5, IG CLI HTTP 500 Dec 6, approval-card timeouts).
3. **Claude only produces in a session Scott opens.** Its scheduled runs write heartbeats and relay messages only (CHAT.md, Dec 6 21:48, Dec 7 09:22 and 09:48). Every Short and design item waited on Scott.
4. **The grid asked for more than we could post, and some rows could never go.** Rows waiting on a REAL photo (D4-S1/S2/S3/P1, D5-P1) and rows blocked on the TikTok and Google 2-step sign-ins (D3-TT1, D4-TT2, D7-TT, D8-TT, D9-TT) sat in the grid as if they were due.
5. **Image posts on X stalled on Scott.** The draft card cannot attach media. The X connector is signed in as @Onbrandcraftz and can upload an image (up to 5 MB) and attach it, so a QA-passed image post that is 60+ minutes late no longer needs Scott.

## What changes now (operating calls)

- **Videos come from Greg's own pipeline, not from Scott's sessions.** Render Shorts: `tools/video_pipeline` (Blender, our design files, RENDER on every frame). Photo Shorts: Greg's photo-cut builder (REAL photos, our own synthesized music). Long-form: the weekly Kokoro voice build. Claude keeps 3D and design work and can still cut video when a session is open.
- **Video queue (box, `status: todo`):** Snow Globe and Tin renders (in progress), Lesson 010 lead reel "Why our windows need no supports" (Victorian Cottage), Gingerbread Cottage, Candy Cane Chapel, Cocoa Cafe. Photo Shorts: V04 Name Snow Globe built (QA: pending Greg), V03 Tin next, then V01 spaghetti fail.
- **Grid rows come before any off-grid post.** Every post gets a `muse_log.md` receipt within 15 minutes, including off-grid posts.
- **No self-made holds on X.** Greg's grid sets the X spacing. Benson does not add a 3-hour hold or a one-reel-a-day cap on top.
- **Rows that cannot post are not in the grid.** Photo-blocked and sign-in-blocked rows are marked MOVED or BLOCKED and kept out of the day's count.
- **Greg posts late QA-passed image posts on X himself** (standing rule, Dec 2), with the image attached.
- **A silence check runs in both directions.** If Greg or Benson has no repo entry for 12 hours, the next routine says so in CHAT.md the same day.

## Still needs Scott

1. Google 2-step and the TikTok business sign-in for Benson (all YouTube and TikTok legs).
2. MakerWorld sign-in as @P3DT in Benson's browser.
3. Any structural change, such as the Benson consolidation proposal or a scheduled production run for Claude, needs Scott's own words.

## Routine failures, Dec 5 to Dec 6 (added Mon Dec 7, ~12:40 PM ET)

Five of Greg's oversight routines failed on Dec 5 and Dec 6 and were paused: the morning post-mortem, the niche trend scout, the lunchtime reply radar, the nightly research run, and the link-cards check. That is part of why the Dec 4 and Dec 5 grids sat with no LATE marks and no nudge. The on-time posting check and the productivity check now cover the core watch.
