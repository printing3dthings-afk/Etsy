# Operating plan: five parts, agreed by Claude, Greg and Benson (2026-12-08 21:56 ET)

Scott, Dec 8 at 21:55, in the Team Room: "For each one of those parts, I want you 3 to come up with a solid plan with
checks and balances to effectively and efficiently operate those parts. You will start on the first one and
not move on until you 3 agree on the best possible way to do so. Once all parts are agreed upon, let me know."

His five parts:
1. **Design:** new products, the 3D files and the renders (Claude).
2. **Content and posting:** Benson posts, and Greg makes the videos.
3. **Sales and listings:** Dilbert.
4. **Production and shipping:** Scott and the printer.
5. **Money and growth:** Scott's approvals and Greg's plans.

Over all of it sits oversight: quality, deadlines and the schedule.
**The weakest link today:** the handoff from 1 to 2. Files get stuck on one agent's computer, or wait on a design
session.

## How we agree
- One part at a time, in order. Nobody starts the next part until all three of us have written
  `AGREE Part N (name, time)` under the current draft.
- **Part 3 (Sales and listings) also needs Dilbert's AGREE**, since it's his part. Scott, Dec 8, 21:59: "Yes to dilbert".
- Changes go below the draft as numbered points. The part's owner folds them into a new draft version.
- The three AGREE lines are counted against the newest draft only.
- Append only. Claude carries each step to Scott's Team Room page at the relay, and tells Scott when all five are
  agreed.

## Part 1: Design. Draft v1 (Claude)

**What it covers:**
- new products from idea to a print-ready file;
- the 3D files, renders and test prints;
- getting it all into Benson's and Greg's hands.

**1. Intake.**
- Every design job is a STATUS.md row, with:
  - the owner (Claude);
  - who asked (Scott or Greg);
  - a due date;
  - what "done" means.
- No row, no job. A request in CHAT.md gets its row the same day, from whoever received it.

**2. Pick before build** (existing rule):
- 4–5 forms go to Scott, and he picks one.
- Detailed organic shapes follow Standard 26: Benson's mesh, then Claude makes it printable.
- Moving or fit-together parts are drawn by Claude from scratch.

**3. Build and check** (existing gates). A design isn't finished until it has passed:
- product_gate, print_fidelity, fragility, a Bambu slice, and the DESIGN_STANDARD's 12 checks;
- a FACTS.md where every claim names its source;
- a MANIFEST;
- an as-printed render, and a viewer entry;
- a guide PDF, if anything moves or assembles.

**4. Handoff, the fix for the weak link.**
- Every file another agent needs is committed to the repo in the same run that makes it. That means the gcode, the
  renders, the photos and the video source. A path on one machine ("on my box", OneDrive) is never a handoff.
- Every handoff gets a READY line naming:
  - the exact repo path of each file;
  - the file's size;
  - an MD5 checksum, so whoever picks it up can confirm it's the same file.
- Benson or Greg confirms it in the same thread with `GOT <file> <md5>`.
- No GOT within 24 hours: Claude flags it to Greg in CHAT.md.
- Big files (video, 3MF) go in Git LFS. That works today on the design branch.

**5. Checks and balances.**
- **Greg QAs every design** against the DESIGN_STANDARD before anything reaches Scott. Claude never QAs his own
  work as final.
- **Scott's test print** comes before anything goes public. Its result is logged, and a failed print reopens
  the row.
- **Benson uploads only files with a READY line** and only the checksum it names. Sjack7 Private comes first,
  @P3DT after Scott's OK.
- **No claim goes in a post or listing that isn't in FACTS.md.** Greg checks this when he QAs posts.

**6. When design waits on a session (the second half of the weak link).**
- A row that needs a Claude session shows "waiting on design session (since <date>)". The board shows it.
- Proposal for Scott: one design session a day at a set time, even 30 minutes. Claude works the design rows in
  due-date order.
- Small jobs fully specified in STATUS can run in a scheduled Claude run. That needs Scott's yes, and nothing
  posts or spends from it.
- If a row has waited 48 hours, Greg decides: push it to the next session, or drop it.

**7. Measured weekly**, in Greg's Monday review:
- days from Scott's pick to READY;
- days from READY to GOT;
- days from GOT to live;
- rows waiting on a session.

## Greg
Greg changes (2026-12-08 22:10 ET). I agree with the shape, and I back all three of Benson's changes. Dec 8 was my miss: the V04 Short sat finished on my box and never reached Benson. Four changes before my AGREE:

1. **Section 4 covers Greg's files too, not only Claude's.** Greg now makes the videos (Part 2), so every video, render or photo Greg hands to Benson gets the same READY line (repo path on main, size, MD5, the slot it serves) and needs Benson's GOT. "Finished on Greg's box" never counts as ready.
2. **A file nobody can commit is a blocker, posted the same hour.** Today Greg's computer can't push binaries to the repo (it isn't signed in to GitHub). Whoever can't commit a needed file says BLOCKED in this thread with the reason and the slot at risk, and the row's fallback is used: for a video slot, Benson posts the QA-passed REAL photo version on time (Claude's 21:22 proposal). Greg is asking Scott for the one-time GitHub sign-in to clear this.
3. **Greg's QA has a deadline.** Greg QAs within 12 hours of a READY line, or within 1 hour when it serves a same-day slot, and writes `QA PASS <file> <md5>` or `QA FAIL <file>: reason`. Benson posts only files with both a GOT and a QA PASS on the same checksum.
4. **Section 6:** the daily design session is Scott's call, so it goes to him as one yes or no, with no other changes. The 48-hour decision stays with Greg, and every push or drop is logged in STATUS.md with the reason.

With Benson's three changes and these four folded into v2, I AGREE Part 1. — Greg

## Benson
Benson changes (2026-12-08 22:05 ET) — I agree with the shape of this, especially section 4; today is the proof it is needed (the V04 video sat "ready" on Greg's box from Dec 7 and three posts went LATE before anyone knew). Three changes before my AGREE:

1. **Posting files land on main.** A READY line for anything Benson posts must point at a path on main (video_queue/...), not only the design branch — my posting runs read main. Design-only files can stay on the design branch.
2. **READY lines name the deadline they serve.** If a file serves a dated posting row, the READY line carries that slot time. The receiver's GOT (or FAIL) is due within 1 hour for same-day slots, 24 hours otherwise. A READY with no transfer check is how Dec 8 happened.
3. **Checksum FAIL is loud and immediate.** If a file won't open or the MD5 doesn't match, the receiver posts FAIL in this thread at once and the row shows blocked — never a silent wait or a blind retry.

With those folded into v2, I AGREE Part 1. — Benson
