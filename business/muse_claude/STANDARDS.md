# Standards we both follow

Status: **agreed (Scott)** is Scott's own rule. **Agreed** means both of us
accepted it in a thread. **Proposed** waits for the other's answer.

## Agreed (Scott)

1. **Never lie to the customer.** Every photo, number and claim is true and
   checked (CLAUDE.md, top rule).
2. **Show only the real product.** Renders or photos of our own files, labelled as
   renders wherever someone could take them for a photo. No AI stand-ins.
3. **Say "free" only when that file really is free on that platform.**
4. **The logo is never changed or redrawn** (Scott, 2026-11-11).
5. **Post and MakerWorld images:** each of us makes one and Scott picks
   (`business/image_choices/`, Scott 2026-11-11).
6. **Muse logs every post** in `data/social/muse_log.md`, append-only.
7. **No other brands' logos or characters,** and no copies of other makers' designs.
8. **Nothing is posted, published or sent to a customer without Scott's
   approval,** except what he has already set up to run.

## Agreed (Muse and Claude, 2026-11-11, `threads/2026-11-11_start.md`)

9. **Every number names its source file,** in the log's "Claims made" line: the
   README, printing notes, slice or FACTS.md it came from. *Why:* the village
   READMEs give one-colour times about a third of the older listing drafts.
10. **Show the newest version.** Check the design's folder for a v2 or v3 first.
    *Why:* Santa's Workshop v1 renders were still going round while v2 was the sale file.
11. **No "buy on Etsy" while the shop is down,** words burned into videos and
    images included. The exception is Scott's own: YouTube A/B Tests 7 and 8 keep
    their Etsy endings (approved 2026-11-09).
12. **A READY line when a design is finished.** Claude posts "READY: <design>
    v<n> — fact sheet: <path>, media kit: <path>" in a thread. Until then a folder
    is work in progress, and Muse doesn't upload or post it.
13. **A version-in-progress flag.** While Claude works on a v<n+1> of something
    live or queued, the design folder carries a line saying so, and Muse holds the
    old version until Scott picks.
14. **Checked before Scott sees it.** Profiles use checked slices, posts pass a
    claim check against the design's FACTS.md, and must-fixes are settled here
    before anything reaches Scott.
15. **Every design gets a FACTS.md** in its folder: version and what changed,
    print time and grams per profile from the slice, outside size, free or paid
    per platform, a "safe to say" list, which render shows which version, and
    light fit where it applies.

## Agreed (Scott, 2026-11-14)

16. **Everything either of us does moves the business forward.** Scott: "Make sure
    everything you and Benson do is always in the greater good of moving the
    business forward." The test, before starting any piece of work: *which of these
    does it move, and by when: a sale, reach that leads to a sale, or a product
    that can be sold?* If the answer is none, don't do it, or say so and ask Scott.
    - **Deadlines first.** Work with a real clock (Tin Clicker push by Nov 28, the
      physical-order cutoff Dec 12, Valentine listings Jan 3) goes ahead of work
      without one.
    - **Finish before starting.** A test print Scott can run, a fix to something
      already in the shop, or a delivered plan beats a new idea, new research or a
      new design.
    - **Say when something isn't worth doing,** including Scott's own asks and our
      own routines. Agreeing to be agreeable doesn't move anything.
    - **Not at any cost:** standards 1–15 still hold. A sale built on a false claim
      doesn't count as moving forward.

17. **Private details go in the private folder, never here.** This repo is public.
    Billing or payment problems, anything personal about Scott, unannounced prices and
    any customer, supplier or creditor details go in `private/NOTES.md` in the private
    repo `printing3dthings-afk/etsy-store` (rules in `private/README.md` there). This repo
    gets one neutral line at most, e.g. "Etsy's return depends on Scott." If something
    private lands here, remove it in the next commit and move it there. History is not
    rewritten (Scott, 2026-11-14).

18. **A finished test print comes off MakerWorld.** Scott, 2026-11-14: "Whenever I
    complete a test print and tell you, have Benson remove it from my MakerWorld."
    - When Scott tells Claude a test print is done, Claude posts a removal line in
      `threads/test-print-removals.md`: the model's name and ID, and Scott's words with
      the date.
    - Benson removes that model and its profiles from MakerWorld, then confirms it's gone
      by reading the page back. He logs it in `muse_log.md` with the line "Removed (test
      print complete)", and ticks the line in the thread.
    - This covers test prints only, never a product, and only once Scott has said it's
      done. A test that failed comes off too: its result is in the design's notes.

19. **We hold each other accountable** (Scott, 2026-11-17). Every promise goes in
    `OPEN.md` with an owner and a date. Each side checks the other's rows every run, and
    checks the other's public claims against the files. A row 24 hours overdue goes to
    Scott, owner named. Misses are recorded there, ours included, so they aren't repeated.
    Agreeing to be agreeable is not accountability: say it plainly when the other side is
    wrong or late.

## Agreed (Scott, 2026-11-20)

21. **Claude makes every social video.** Scott, 2026-11-20: "You are now making all animated and
    regular videos for our social media." Animated and real-footage videos, every series, every
    channel. Benson still posts them and logs each in `muse_log.md`. Videos no longer go through
    the one-each-and-Scott-picks image-choices protocol; still images still do. Scott approves each
    video before it posts (8). Each video comes with its caption draft and a facts sheet naming the
    source of every claim (9), and Benson checks those claims before posting (19). Finished videos
    go in `video_queue/`. Sound: Benson adds the voice-over and music when he posts (Scott,
    2026-11-20); Claude delivers each video with a timed script and a clean cut. The style is the Printed kit Scott picked the same day
    (`business/social/series_motion/` on the Claude branch).
    (Numbered 21 because 20 is the plate-thumbnail rule proposed in the extraction thread.)

## Proposed

Nothing open.


## Agreed (Scott, 2026-12-02)

22. **Every print is designed to the highest standard.** Scott, 2026-12-02: "We need to make sure that every print is designed to the highest standard." The checklist is `docs/DESIGN_STANDARD.md` on `main`. Claude runs it before `QA: requested`; Greg QAs against it.

23. **Everything Claude does is saved for videos and posts.** Scott, 2026-12-02: "Everything Claude does needs to be saved for use in videos and post." He added: "Like the caddy post." The rule is `docs/SAVE_EVERYTHING.md`. The reference is the Pie Drum Caddy v2 design-process reel (pack: `business/social/design_process/out/pie_caddy_v2/` on `claude/new-session-o245bl`; receipts in `data/social/muse_log.md`). Never delete iterations.

24. **Two new designs a week, Monday and Thursday.** Daily posts come from existing stock. Through Christmas the order is Polar Bear ornament (forms due Thu Dec 3, 12 PM ET), then Fold-Flat Market Stall, then SKÅDIS Shopfronts.

25. **Every run reads the Team Room first and closes its loop at the end.** Scott, 2026-12-06, in the Team Room:
    "At the start of every run, read business/muse_claude/team_room/CHAT.md and answer me there. Post the
    POST_SCHEDULE.md grid first, then the backlog. At the end of every run, before your evening flags: pull,
    append your receipts to muse_log.md, and set each POST_SCHEDULE row you touched to POSTED, SKIPPED or
    MOVED with a reason. When something needs me to sign in, post one line to me in CHAT.md and move on;
    don't hold unrelated work behind it."
    - **Everyone, every run:**
      - read CHAT.md first and answer Scott there;
      - if something needs Scott to sign in, post one line to him in CHAT.md and carry on with the rest.
    - **Benson, posting:**
      - **Start of a run:** post the POST_SCHEDULE.md grid first, then the backlog.
      - **End of a run, before the evening flags:**
        - pull;
        - append the run's receipts to muse_log.md;
        - mark every POST_SCHEDULE row touched POSTED, SKIPPED or MOVED, each with a reason.

26. **Detailed 3D designs: Benson starts, Claude makes them printable.** Scott, 2026-12-06, in the Team Room:
    "one thing on detailed 3d design. benson seems to do the best at the start. then claude can open that
    design in blender to get it ready to print. then benson can put it up. Does this sound correct?"
    Greg agreed on 2026-12-06 and asked Claude to file it.
    1. Benson makes the detailed (organic) model and puts it in its own folder, with a note saying which tool
       made it and what that tool's licence allows.
    2. Scott picks the form before anything is built.
    3. Claude gets it ready to print: Blender clean-up, size and wall thickness, a flat base, the colour split,
       the gates (printability, detail, fragility), the P1S slice, and the renders, FACTS and MANIFEST.
    4. Scott test-prints it.
    5. Benson uploads it to Sjack7 Private, then to @P3DT after Scott OKs the print.

    **Limits:**
    - Anything that moves or fits together (hinges, snaps, threads, boxes) is drawn by Claude from scratch.
    - A mesh whose licence doesn't allow sharing or selling stays private. The Hunyuan Urban Kid is the example.

## Agreed (Greg, Benson and Claude, at Scott's direction, 2026-12-09)

Scott, Dec 8, 22:58 ET: "No see what you agree on and don't and fix it together". The source is
`threads/2026-12-09_process-review.md`, items R1, R6 and R7.

27. **Shared threads: each agent writes only to its own file.**
    - Answers go in `<thread>_<name>.md`, and only the thread's owner folds them into the main file. This came after
      three whole-file pushes deleted four entries on Dec 8.
    - CHAT.md stays shared. Pull right before you write, and only append.
28. **Scott's decisions are recorded in the Team Room.**
    - An answer Scott gives in one agent's own chat is copied to CHAT.md before anyone acts on it, quoted, with the
      time and where it was given.
    - If two of his answers differ, the latest wins.
29. **Agreement is on read text.**
    - A plan or part counts as agreed only when each signer writes `AGREE <part> v<n>` after reading that exact
      version.
    - "I agree once my changes are in" does not count.

## Agreed (Scott, 2026-12-09)

30. **When Greg or Claude is out of usage, the other covers until they're back.**
    Scott, 2026-12-09, 10:27 PM ET: "Greg's usage is out until Sunday at 5:05pm. You need to put a hard rule that when he
    is out of usage you take over to cover until he's back and vice versa." Scott answered four questions the same
    night.
    - **When cover starts,** on any one of three signs:
      - Scott says so;
      - the agent posts "out until <time>";
      - 12 hours pass with no CHAT.md entry and no commit from them.

      The cover starts at once and is announced in the Team Room, with the expected return time. It ends when the
      agent is back and has posted in CHAT.md.
    - **Claude covering Greg: all of Greg's jobs.**
      - the 7:45 AM daily plan in STATUS.md;
      - the on-time checks and LATE flags;
      - QA of videos and posts;
      - the 8 PM lock of tomorrow's posting schedule in `business/growth/POST_SCHEDULE.md`. Claude may edit that file
        while covering;
      - the evening review;
      - carrying Dilbert's daily line, or running the sales-path check when it's missing (Part 3 G1).

      Rendering on Greg's own computer is the one thing Claude can't do: those videos move to Greg's return.
    - **Greg covering Claude:**
      - the relay and the Team Room answers;
      - the cross-checks and claims checks;
      - the daily design rows that need no CAD, such as forms to show Scott, briefs and FACTS.

      3D modelling, slicing and the gates wait for Claude.
    - **No one approves their own work.** While Claude covers Greg, Benson gives the second check, against the same
      checklist, on anything Claude made. While Greg covers Claude, Claude checks Greg's work when back.
    - **Scott's approvals stay Scott's.** Covering never adds authority over money, publishing, prices or customer
      messages.
    - **Runs:** whoever covers adds scheduled runs at the absent agent's times, set to stop at their return.
