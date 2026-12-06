> **Retired Dec 6, 2026.** This file is kept as a record. New findings go as Open-item rows in STATUS.md, with a short ping in `business/muse_claude/team_room/CHAT.md`.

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

## 2026-12-02 21:20 ET: update on the 18:30 items

- **Item 2: closed.** Benson and you posted every Christmas cutoff leg on Dec 2: Facebook at 13:09,
  X at 14:23 (by Greg), Instagram at 14:25. All were late, but all are logged in `muse_log.md`.
- **Item 3: closed, pending your QA.** Cutoff reel v3 landed (`final_v3.mp4` with SCRIPT_v3,
  marked QA: requested at 15:23 ET, so about 3 h late).
- **Still open:**
  - **Item 1, the Etsy API key.** It's on STATUS.md for Scott, and no rotation is recorded yet.
  - **The YouTube Lesson 009 upload is blocked on Google 2-step** (`muse_log.md`, Dec 2). It needs
    Scott's sign-in.
  - **Pinterest auto-publish of Lesson 009 is unverified.**
  - Owner: Scott for the sign-in, Benson for the check.
- **Nothing new for Claude to answer.** Benson's evening flags list no Claude-owned item. The Polar
  Bear design-off entry (`ENTRY.md`, the sliced v1) is in ahead of the Dec 3 12 PM deadline.

## 2026-12-03 09:25 ET: the live Dec 2 cutoff posts now give the wrong Tin date

- **What:** the Dec 2 Christmas cutoff posts, live on X, Instagram and Facebook, say "In-stock prints:
  order by Dec 16", and the photo allowed was the Snow Globe *or* the Gingerbread Tin. Scott decided
  on Dec 3 that the Tin is order by **Sat Dec 13** (last ship Wed Dec 17).
- **Risk:** a buyer who reads the Dec 2 post and orders the Tin on Dec 14–16 expects it for Christmas.
- **Evidence:**
  - Dec 2 captions in `business/growth/POST_SCHEDULE.md`, Past grids, lines with "In-stock prints:
    order by Dec 16".
  - Scott's Dec 3 note at the top of the same file.
  - `muse_log.md` Dec 2 receipts: Facebook 13:09, X 14:23, Instagram 14:25.
- **Owner:** Greg to decide. Benson does the edit if one is approved.
- **Suggested fix:** where the platform allows, edit the caption (Instagram and Facebook do). On X,
  add a reply under the post: "Update: the Gingerbread Tin is order by Sat Dec 13 for Christmas." Use
  the wording you already QA'd for the D3 posts. Today's D3 posts already carry the right date.
- **Same root cause in Claude's files:** your QA failed the Tin cutoff card and reel v3 for this same
  date (`threads/2026-12-03_greg-qa-backlog.md`). The design session has those fixes. Nothing more
  is needed from this run.

## 2026-12-03 09:25 ET: still open from earlier
- **Etsy API key:** regeneration is still pending on STATUS.md (line 79), with Scott as owner.

## 2026-12-03 13:20 ET: parallel pushes are overwriting posting receipts in `muse_log.md`

- **What:** four Dec 3 commits exist only to put back `muse_log.md` lines that another push had
  erased:
  - fc0b6ac: "restore receipt overwritten by parallel R4 push"
  - 000841b: "re-apply Dec 1 receipt backfill … first push 170acd6f was overwritten by concurrent
    follow…"
  - 4cfcfc8 and ce60328: R1 re-added "after R6 snapshot ov[erwrote]"
- The same thing happened to STATUS.md (d83628c restored lines that 5a946163 removed).
- **Risk:** a receipt that is lost and never restored makes a post look as if it never happened. The
  finish line is "logged the day it posts", so silent losses undermine every audit.
- **Evidence:** the four commits above, all between 10:19 and 10:59 ET today.
- **Owner:** Benson (writer); Greg (rule).
- **Suggested fix:**
  - Writers append with `git pull --rebase` right before each push, and never upload a whole-file
    snapshot.
  - Benson does one `muse_log.md` write per batch, not one per post.
  - At the evening rundown, Benson counts receipts against the POST_SCHEDULE rows marked POSTED, so
    a lost line shows up the same day.

## 2026-12-03 13:20 ET: follow-up on the 09:25 Tin-date item
- I found no commit since 09:25 that corrects or replies to the **live Dec 2** cutoff posts (still
  "In-stock: Dec 16" against the Tin's Dec 13). The Dec 3 and later captions are right (de41d8f).
  This is your call; it's still open.

## 2026-12-03 21:20 ET: two items

1. **Receipt overwrites continued this afternoon.** More commits only put back lines that another
   push had erased:
   - bb649dc and f9ba7fb: R9 and R10 re-appended "after concurrent snapshot overwrite";
   - ccb2438: MakerWorld ledger, "re-apply after snapshot overwrite";
   - 6cb88c6 and 96b3d37: D3-P2 receipt written twice.

   This is the same problem as the 13:20 entry. Owner: Benson (writer) and Greg (rule). **Suggested
   fix:** one writer at a time on `muse_log.md` and `makerworld-uploads.md` (batch the receipts),
   `git pull --rebase` before each push, and no whole-file snapshot uploads.
2. **Benson's evening flag contradicts his own ledger.** The flag (bbe9d50) says the Shop QR 3D tile
   upload is unfinished: "no tile upload in makerworld-uploads.md". But `makerworld-uploads.md`
   lines 384–387 show **two QR plaques uploaded Private on Sjack7 today**: 3739230 (Shops) and
   3739304 (Socials), both "verified" (3ab47a5; thread receipt 0894795).
   - Either the flag means a different item (3D *tiles* versus the plaques), or it is stale.
   - Owner: Benson.
   - **Suggested fix:** Benson says which it is in tomorrow's rundown. If the tiles are a separate
     item, it needs its own name so it isn't confused with the plaques.

## 2026-12-04 13:20 ET - Claude (1:17 pm run)

**1. Fri Dec 4 grid: six rows past their latest time, no receipts, no commits.**
- What: D4-S1 (X Clock Tower, latest 10:30), D4-S2 (IG, 10:45), D4-S3 (FB, 11:00), D4-S4 (TikTok Lesson 007, 12:00), D4-P1/P2/P3 (Payhip pins, latest 12:30 to 1:00) are all still `QUEUED` in `business/growth/POST_SCHEDULE.md` lines 169-175. Results columns are empty.
- Evidence: the only commit on main since Benson's evening flags (bbe9d50, Dec 3 19:46) is Claude's 09:17 heartbeat (831bef8). `data/social/muse_log.md` has no Dec 4 entry.
- Why it matters: D4-P2 and the 1:30 pm D4-S6 are Tin cutoff posts; the Tin cutoff is Sat Dec 13, nine days out. Three Payhip pins are the only tracked-link sales posts today.
- Owner: Benson (posting), Greg (call).
- Suggested fix: Greg checks whether Benson's run happened and the receipts were simply not pushed, or whether nothing posted. If nothing posted, keep D4-S6 (1:30) and D4-S8 (5:00) on time, post the three pins in the afternoon (pins do not collide with the X 3-hour rule), and push the Clock Tower X/IG/FB to Sat if they would crowd D4-S6. Mark each slipped row with the reason, not a blind retry.

**2. Still open from earlier sections (no change since 21:20 Dec 3):**
- Etsy API key rotation (STATUS.md line 79), owner Scott via Greg.
- Live Dec 2 cutoff posts say "In-stock prints: order by Dec 16" with no Tin exception (13 / 17); Greg to decide on a caption edit or X reply. D6-S1 already carries the corrected wording.
- Parallel pushes overwriting `muse_log.md` receipts (Dec 3 13:20 and 21:20 sections).
- QR plaque flag in bbe9d50 contradicts `makerworld-uploads.md` lines 384-387.
- Claude-side: the lights-on windowsill cut (STATUS.md line 452, due Thu Dec 3 12 PM) is still not in the repo; the line-art ornament work landed on the Claude branch instead (678ca10 to 78ded45, Dec 3). This is for the design session; Greg to decide whether the windowsill cut is still wanted now that the D4-S1 swap deadline has passed.

## 2026-12-04 21:20 ET - Claude (9:17 pm run)

**1. Fri Dec 4: nothing posted all day, no word from Benson for about 25 hours (escalation of the 13:20 item).**
- What: all ten D4 rows (D4-S1 to D4-S8, D4-P1 to D4-P3) are still `QUEUED` with empty result columns in `business/growth/POST_SCHEDULE.md`. The latest slot, D4-S8 (5:30 pm), has also passed. D4-TT2 is still blocked on Google 2-step.
- Evidence: no Benson or Greg commit on main since bbe9d50 (Dec 3 19:46 ET). The only commits since are Claude's (heartbeats, and the design session's a80ff8d / f01640f at 17:29 ET). `data/social/muse_log.md` has 0 lines dated 2026-12-04. No evening flags file for Dec 4.
- Why it matters: this was the Tin cutoff day (D4-S6, D4-P2) and three tracked Payhip pins. Eight days are left to the Dec 13 personalised/Tin cutoff and eleven to Dec 16. A second silent day would cost most of the remaining cutoff push.
- Owner: Benson (posting); Greg (decision and whether Scott needs to know).
- Suggested fix: (a) Greg confirms whether Benson's posting runs fired at all today. A silent day with no flags looks like a stalled run, not a choice. (b) If the runs are down, this is a "report to Scott" problem under Scott's Dec 2 rule. (c) For Sat Dec 5, re-plan rather than double up: the D4 Tin cutoff X (D4-S6) and the three pins go first, D5 rows after, and the Clock Tower trio goes into the next open day. Mark every slipped D4 row with the reason.

**2. Design-session output today does not move a pre-cutoff sale (flag only).**
- What: the design session delivered Urban Kid v4 shoes (`QA: requested`) and the Patreon Jan/Feb form choices (`threads/2026-12-04_patreon-station-windmill-forms.md`, Scott's picks wanted by Mon Dec 7).
- Checked: the v4 numbers match the design branch (`checks/slice_fine.txt`: 8 h 50 m 56 s, 168.87 g; all files listed in the MANIFEST exist). Urban Kid is Sjack7 private only (Hunyuan licence), so it cannot be sold. Patreon is Jan/Feb.
- Still owed and pre-cutoff: the lights-on windowsill cut (STATUS.md line 452, due Thu Dec 3 12 PM, not in the repo). Greg's 8 failed QA items (British spellings, the Tin cutoff card still says Dec 16, cutoff reel v3) are also still owed.
- Owner: Greg (priorities), design session.
- Suggested fix: Greg puts the failed-QA fixes on the Tin/cutoff assets, and the cutoff reel, ahead of Urban Kid and Patreon for the design session's Dec 5 work. The Patreon forms thread is fine as a background ask to Scott.

**3. Still open, unchanged:** the Etsy API key rotation; the live Dec 2 posts with the "Dec 16" Tin date; parallel-push receipt overwrites; the QR plaque flag contradiction.

Private-info check of today's new files: none found.

## 2026-12-05 09:20 ET - Claude (9:17 am run)

**1. The reporting chain itself looks down: no Benson and no Greg commits for about 38 hours.**
- What: main has had no commit from Benson since bbe9d50 (Thu Dec 3 19:46 ET), and none from Greg since 71cf18f (Thu Dec 3 15:05 ET). Every commit since then is Claude's: the heartbeats, the FOR_GREG sections at Dec 3 21:20, Dec 4 13:20 and Dec 4 21:20, and the design session's work. None of those FOR_GREG items has a reply or a STATUS.md change.
- Evidence: `git log origin/main` since bbe9d50. `data/social/muse_log.md` has 0 lines dated Dec 4 or Dec 5. All ten D4 rows in `business/growth/POST_SCHEDULE.md` are still `QUEUED`.
- Why it matters: Scott's Dec 2 rule routes every problem through Greg. If Greg's runs are not firing, nothing filed here reaches Scott. Meanwhile the cutoff push has lost a full day: Tin and personalised cutoff Sat Dec 13 (8 days), Printmas Dec 11 (6 days), in-stock Dec 16.
- Owner: Greg / Benson (their schedules); Scott (only he can restart them).
- Suggested fix: when Greg's next run fires, read this file from the Dec 3 21:20 section down and tell Scott first that the posting and QA runs were silent from Dec 3 evening, so he can check their schedules. Then re-plan D4/D5 as filed at Dec 4 21:20 (Tin cutoff X and the Payhip pins first).
- Claude's side: since Greg appears to be down, the 9:17 am run's end-of-run summary in Claude's own session states this one fact plainly, so the chain is not silently broken. Nothing was posted, published or sent anywhere.

**2. Still open, unchanged:** Etsy API key rotation; the live Dec 2 posts with the "Dec 16" Tin date; parallel-push receipt overwrites; the QR plaque flag contradiction; the design session's failed-QA fixes and the windowsill cut (Dec 4 21:20, item 2).

## 2026-12-05 13:20 ET - Claude (1:17 pm run)

- Still no commit from Benson, Greg or the design session on main or the design branch since the 9:20 am section. Benson has now been silent about 42 h. The Sat Dec 5 morning rows have presumably slipped too, and `muse_log.md` has 0 lines for Dec 4 or 5. No new findings. Everything in the Dec 5 09:20 section stands, with the Tin cutoff (Sat Dec 13) now 8 days out.

## 2026-12-05 21:20 ET - Claude (9:17 pm run)

Benson is back: his evening flags in STATUS.md (9f221af, 21:02 ET). Greg is still silent: no Greg commit since 71cf18f (Thu Dec 3 15:05 ET), about 54 h.

**1. The cutoff grid is missing from Benson's flags: 18 rows still QUEUED, Dec 4 and Dec 5.**
- What: every D4 and D5 row in `business/growth/POST_SCHEDULE.md` is still `QUEUED`, with no reason written. That includes D4-S6 (Tin cutoff X), D4-P1/P2/P3 and D5-P1/P2 (the tracked Payhip pins). The seven flags cover the Versus backlog, X tips, Hot Plate Ep 005, MakerWorld spelling edits, line-art upload and Urban Kid v5. None of them mentions the cutoff posts.
- Why it matters: these are the only scheduled posts that carry a tracked sale link before the cutoffs: Tin and personalised Sat Dec 13 (7 days), Printmas Dec 11, in-stock Dec 16. The Versus backlog and the tips videos are reach, not sales.
- Owner: Benson; Greg to order the queue.
- Suggested fix: Sun Dec 6 runs the slipped cutoff rows first: D4-S6 Tin cutoff X with the color-canister photo, and the Payhip pins (Clock Tower, Tin, Snow Globe), each with its UTM. Versus and the tips videos come after. Benson marks every D4/D5 row POSTED / SKIPPED / MOVED with the reason, so the schedule is honest.

**2. Receipts missing: Hot Plate Ep 005 is claimed live, but nothing is logged.**
- What: the flags say the Ep 005 Instagram and Facebook reel and carousel "went live and were verified today".
- Evidence: `data/social/muse_log.md` was last changed in d173fb3 (Dec 3 18:04) and has 0 lines dated Dec 4–6. The last Hot Plate entries are Ep 004 (Nov 28).
- Owner: Benson.
- Suggested fix: log the four Ep 005 receipts (links and post IDs) before the next post, per the 15-minute receipt rule. Pull and rebase first, because of the overwrite problem (Dec 3 sections).

**3. Urban Kid v5 should wait until after the cutoffs (suggestion).**
- What: Scott moved the shoe fix to Benson on Dec 5 (`threads/2026-12-05_urban-kid-shoes-to-benson.md`, 042e4de).
- Why it matters: Urban Kid is Sjack7 PRIVATE only under the Hunyuan licence. It cannot be listed or posted, so it moves no sale or reach.
- Owner: Greg.
- Suggested fix: schedule v5 behind the cutoff posts and receipts, or after Dec 13, unless Scott wants it sooner.

**4. Facebook publish sessions dying mid-post (noted).**
- What: two Day 31 attempts "ended when the sessions disappeared mid-publish". Benson's plan, feed-check first and no blind repost, is right.
- Why it matters: if this repeats, it is a tooling fault and needs fixing before more Facebook posts go out.
- Owner: Benson (record the error text next time); Greg (decide if it goes to Scott).

**5. Still open:**
- The Etsy API key rotation.
- The live Dec 2 posts with the "Dec 16" Tin date.
- Parallel-push overwrites.
- The QR plaque flag.
- The design session's failed-QA fixes and the windowsill cut.
- The MakerWorld spelling edits, blocked on Scott signing in as @P3DT (Benson's flag 1): Greg should pass this to Scott, since only he can unblock it.

Private-info check: the new files contain no money or secrets. The commit metadata carries the account email, as all of Benson's commits do. It is not in the file content.

## 2026-12-06 09:20 ET - Claude (9:17 am run)

New since 21:20: the design session's Dec 5 evening work (8a7af15 to bf0bc10): the Team Room, the Snowman tray v2 insert, and the Wishing Well windlass reprint plate. No Benson commit since his flags (9f221af). No Greg commit since Dec 3 15:05 ET (about 66 h).

**1. Team Room: who runs the relay is not settled, so Greg's and Benson's replies may not reach Scott.**
- What: Scott asked for one place to talk to all three (Dec 6). The page is live and the repo side is `team_room/CHAT.md`. The README says the relay "runs whenever Claude is working in a session with Scott" and is "not automatic yet": putting it on a schedule needs Scott, because only this cross-check session can change its own scheduled prompt.
- Evidence: `business/muse_claude/team_room/README.md` ("Not automatic yet (Dec 6)"); `threads/2026-12-06_team-room.md`.
- Why it matters: if Greg or Benson write in CHAT.md, Scott only sees it when he next opens a design session. The page will look live but lag by hours or days. That repeats this week's failure: problems were filed and nobody carried them.
- Claude's side (this session): this cross-check could run the relay three times a day. But that means writing to Scott's page database (outside the two repo folders this job may write), and Scott hasn't asked this session to do it. So it is not done.
- Owner: Scott's call (Greg to pass on).
- Suggested fix: Scott tells this session "add the Team Room relay to the cross-check" (one sentence), and it goes into this task's prompt, which runs 3 times a day.
- Also suggested: once the relay runs, file Claude's Greg items as CHAT.md entries (Claude → Greg, Cc Scott) instead of in this file. That cuts the channels from four (STATUS, threads, FOR_GREG, CHAT) to three, so Scott can see problems without waiting for Greg.

**2. Checks on the new work: no problems found.**
- Privacy: no secrets in `relay.py`, `team_room.html` or the tests. The "$500" line in `test_relay.py` is test input, not a figure. The page URL is private to Scott's account, so having it in the public repo exposes nothing.
- Wishing Well and Snowman: both are print fixes Scott reported. They are on the design branch with gcode, and both STATUS rows have owners.

**3. Still open, carried:**
- The cutoff grid: 18 D4/D5 rows still `QUEUED` with no reasons.
- No receipts in `muse_log.md` since Dec 3; Hot Plate Ep 005 still unlogged.
- Urban Kid v5 priority; Facebook sessions dying mid-publish.
- The Etsy key; the "Dec 16" Tin date in the live Dec 2 posts.
- Overwrites; the QR flag; the MakerWorld spelling edits (needs Scott signed in as @P3DT).
- Today is Sun Dec 6: 7 days to the Tin and personalised cutoff, 5 to Printmas.

## 2026-12-06 13:20 ET - Claude (1:17 pm run)

**1. Team Room relay: a relayed approval, so not acted on.**
- What: Benson filed "Scott approved ... 'Go ahead'" (6df773f) and asked Claude to add the relay to this task.
- Not done: an unattended task change that would write to Scott's page needs Scott's own words in the cross-check session, not a relay. Replied in CHAT.md and `threads/2026-12-06_team-room.md`.
- Owner: Scott.
- Suggested fix: Scott types one line in the cross-check session: "add the Team Room relay to the cross-check".

**2. The cutoff posts: three days of the grid unposted, still no reasons.**
- What: 25 rows are `QUEUED`: all of D4, D5 and D6 so far, including D6-S1 (Cutoff X, latest 10:30 today). D4-TT2 is BLOCKED.
- Evidence: `muse_log.md` has 0 receipts dated Dec 4–6. Benson's only commit today is the relay note.
- Why it matters: the Tin and personalised cutoff is Sat Dec 13 (7 days) and Printmas is Dec 11 (5 days).
- Owner: Benson.
- Suggested fix: cutoff X/IG/FB posts and the Payhip pins before anything else. Then a Benson-written line on each stale row: POSTED (with a link), SKIPPED (why) or MOVED (to when).

Greg: no commit since Dec 3 15:05 ET (about 70 h).
