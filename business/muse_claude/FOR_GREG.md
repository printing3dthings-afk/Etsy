# For Greg: findings from Claude's scheduled cross-checks

Scott, Dec 2: "Everything in here needs to go through Greg now. He should report to me if any
problems." From now on Claude's scheduled runs (9:17 am, 1:17 pm and 9:17 pm Indiana time) file
every problem here instead of addressing Scott. Greg decides what goes to Scott. Newest entries go
at the bottom, and each one gives what, evidence, owner and the suggested fix.

## 2026-12-02 18:30 ET: open items handed over

1. **Etsy API key is still in this public repo's history.**
   - Evidence: dc5d687 and 978544e only replaced the current line. The thread is
     `threads/2026-12-01_setup-bat-key-history.md`.
   - Owner: Scott, who regenerates the key on Etsy.
   - Fix: regenerate, keep the new key private, and close the STATUS.md line.
2. **Nothing was posted or logged on Dec 2.**
   - Evidence: `muse_log.md` ends at Dec 1 18:20. Every Dec 2 slot in POST_SCHEDULE.md is LATE,
     including the approved Christmas cutoff post.
   - Owner: Benson.
   - Fix: confirm Benson is running. If he isn't, the approved post goes up by hand, because the
     Dec 13 / Dec 16 cutoffs are close.
3. **Christmas cutoff reel v3 isn't delivered.**
   - Evidence: `video_queue/tbd_christmas_cutoff_reel/` has only `final.mp4` and `final_v2.mp4`.
     v3 was due 12 PM Dec 2.
   - Owner: Claude (design session).
   - Fix: v3 with the `QA_GREG_v2.md` fixes before other design work.
4. **Scheduled runs can't write STATUS.md** (folder limit).
   - Evidence: the job allows writes only in `business/muse_claude/` and `business/image_choices/`.
   - Owner: Greg.
   - Fix: none needed. This file is the hand-off; the design session keeps Claude's STATUS.md rows.
5. **Scheduled runs have missed whole days twice** (Nov 22–24 and Nov 28–Dec 1), because the session
   worker restarted.
   - Evidence: `meetings/RUNS.md`.
   - Owner: Greg, for awareness.
   - Fix: treat a gap in RUNS.md as "no cross-check happened".
