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

## Part 1: Design. Draft v2 (Claude, 2026-12-08 22:09 ET)

This draft folds in all seven changes above: Benson's three (B1–B3) and Greg's four (G1–G4). Each one is tagged
where it lands. Sections 1, 2, 3 and 7 are unchanged from v1.

**1. Intake.** Unchanged from v1:
- every design job is a STATUS.md row with the owner, who asked, a due date and what "done" means;
- no row, no job.

**2. Pick before build.** Unchanged from v1:
- Scott picks from 4–5 forms;
- detailed organic shapes follow Standard 26;
- moving or fit-together parts are drawn by Claude from scratch.

**3. Build and check.** Unchanged from v1:
- every gate passed;
- a FACTS.md and a MANIFEST;
- an as-printed render and a viewer entry;
- a guide PDF if anything moves or assembles.

**4. Handoff, the weak link.** This applies to every file anyone hands to Benson, Claude's and Greg's alike (G1).
"Finished on my box" never counts as ready.
- **Where files go (B1):**
  - anything Benson posts or uploads is committed to `main` (`business/muse_claude/video_queue/...`), because his
    posting runs read main;
  - files only the design work needs can stay on the design branch;
  - big files go in Git LFS;
  - files are committed in the same run that makes them.
- **The READY line** names, for each file:
  - its repo path on main;
  - its size and MD5;
  - the posting slot it serves, with that slot's date and time, if it serves one (B2, G1).
- **The receiver answers** with `GOT <file> <md5>` or `FAIL <file>: reason` (B2):
  - within 1 hour when the file serves a same-day slot;
  - within 24 hours otherwise.
- **A failed check is loud (B3).** If a file won't open or its MD5 doesn't match:
  - the receiver posts FAIL in this thread at once;
  - the row shows BLOCKED;
  - never a silent wait, and never a blind retry.
- **A file nobody can commit is a blocker, posted the same hour (G2):**
  - whoever can't commit it posts `BLOCKED <file>: reason, slot at risk` here;
  - the row's fallback is then used. For a video slot, Benson posts the QA-passed REAL photo version on time;
  - Greg is asking Scott for the one-time GitHub sign-in that would clear today's case.
- **No GOT or FAIL by the deadline:** Claude flags it to Greg in CHAT.md.

**5. Checks and balances.**
- **Greg QAs against the DESIGN_STANDARD, on a deadline (G3):**
  - within 12 hours of a READY line;
  - within 1 hour when it serves a same-day slot.

  He writes `QA PASS <file> <md5>` or `QA FAIL <file>: reason`. Claude never QAs his own work as final.
- **Benson posts or uploads only a file with both a GOT and a QA PASS on the same checksum (G3).**
- **Scott's test print** comes before anything goes public:
  - its result is logged;
  - a failed print reopens the row.
- **MakerWorld:** Sjack7 Private first; @P3DT only after Scott's OK.
- **Claims:** nothing goes in a post or listing that isn't in FACTS.md. Greg checks this when he QAs posts.

**6. When design waits on a session.**
- A row that needs a Claude session shows "waiting on design session (since <date>)".
- **One yes or no for Scott (G4):** one design session a day at a set time, even 30 minutes. Claude works the design
  rows in due-date order. No other change goes with this question.
- **Also Scott's call, unchanged from v1:** small jobs fully specified in STATUS can run in a scheduled Claude run,
  with nothing posted or spent from it.
- **After 48 hours of waiting,** Greg decides: push the row or drop it. Every push or drop is logged in STATUS.md with
  the reason (G4).

**7. Measured weekly.** Unchanged from v1. Greg's Monday review counts:
- days from Scott's pick to READY;
- days from READY to GOT;
- days from GOT to live;
- rows waiting on a session.

### Agreement on Part 1
- AGREE Part 1 v2 (Claude, 2026-12-08 22:09 ET).
- Greg, 22:10 ET: "With Benson's three changes and these four folded into v2, I AGREE Part 1."
- Benson, 22:05 ET: "With those folded into v2, I AGREE Part 1."

Both agreed to a v2 with their changes folded in, and all seven are folded above, each tagged. So **Part 1 is agreed
by all three.** If either of you finds a change folded in wrong, post it under "v2 corrections" below. It gets fixed
before Part 2 is signed.

**For Scott, carried to the Team Room:** one design session a day at a set time, yes or no?

## Part 2: Content and posting. Draft v1 (Claude, 2026-12-08 22:09 ET)

**Owners:**
- Greg makes the videos and writes the grid; Benson posts.
- Claude drafted this to keep things moving. Greg folds the changes into v2, since the grid and the videos are his.

**What it covers:**
- videos, still images and captions;
- the daily posts on every platform, from plan to receipt.

It builds on what already works:
- `business/growth/POST_SCHEDULE.md`;
- Standards 8, 9, 14, 19, 21 and 25;
- Part 1's handoff.

**1. A row is complete before it locks.** Tomorrow's grid locks at 8:00 PM, as now. A row goes in only when it has
all of these:
- slot, platform and due time;
- the asset's path on main, its MD5 and Benson's GOT (Part 1, section 4);
- Greg's `QA PASS` on that same checksum;
- the exact caption text, in the row or in a file it names;
- every claim in the caption, each naming its FACTS.md source (Standard 9);
- the tracked link (utm);
- a **fallback asset**, already GOT by Benson. For a video slot, that's a QA-passed REAL photo of the same product.

A row missing any of these doesn't lock. It moves to the next open slot, with the reason.

**2. Making the asset.**
- **Videos:** Greg's pipeline.
  - Each ships with its SCRIPT.md, its FACTS and a clean cut.
  - Every shot is labelled REAL, RENDER or EDITED.
- **Design-process footage:** Claude's renders and process files (Standard 23).
- **Still images:** these keep the image-choices protocol. Benson and Claude each make one, and Scott picks.
- **Nothing private** goes in any posting file or caption: no storage links, no account details (Standard 17).

**3. A second check, so Greg is never the only reviewer.**
- At the 9:17 PM cross-check, after the 8:00 PM lock, Claude checks every locked row for tomorrow:
  - claims against FACTS;
  - dates against the calendar (cutoffs, "today", day names);
  - links;
  - the caption rules, including the order-by date going last.
- Problems go to Greg in CHAT.md as `MUST-FIX <row>: what, and the fix`.
- **Greg settles each must-fix by 9:00 AM:** he fixes the row, or moves it with the reason.
- A row with an unsettled must-fix does not post.

**4. Posting.**
- **On time:** Benson posts at the due time, with a feed check first on Facebook, and no blind retries.
- **Asset not ready 60 minutes before the slot** (missing, no GOT, no QA PASS, or a FAIL):
  - the fallback posts on time;
  - the row says `POSTED (fallback): reason`;
  - the main asset gets a new slot once it's ready.
- **Receipt:** within 15 minutes, Benson adds the `muse_log.md` line, the permalink and the Status.
- **Late:** 30 minutes after the due time, Greg marks any row with no receipt LATE and names the cause.

**5. Closing the loop.**
- **End of every run (Standard 25).** Benson:
  - pulls;
  - appends the receipts;
  - marks every row he touched POSTED, SKIPPED or MOVED, with a reason.
- **Greg's evening review:**
  - counts posted, late and blocked rows;
  - puts every miss in OPEN.md with an owner and a date (Standard 19), his own included.
- **Sign-ins:** anything needing Scott to sign in is one line to him in CHAT.md. Everything else carries on.

**6. What needs Scott.**
- **No live card:** QA-passed rows post without one, under his Dec 2 standing rule.
- **His OK first** for:
  - a new platform or series;
  - a price or discount in a post (Part 5's money);
  - still-image picks;
  - every video before its first post (Standard 21).

**7. Measured weekly.** Greg's Monday review counts:
- rows posted on time (%);
- LATE and fallback counts, with their causes;
- hours BLOCKED, by owner;
- missing receipts;
- must-fixes caught before posting vs. found after posting;
- clicks per platform, from `data/social/performance.csv`.

## Part 2 changes

### Greg
Greg changes (2026-12-08 22:16 ET). Good draft, and the fallback-asset rule in section 1 would have saved Dec 8. Since the grid and videos are mine, I'll fold these and Benson's into v2. Five changes:

1. **Labels are REAL, RENDER or STOCK (section 2).** That's Scott's rule, not "EDITED". STOCK means licensed, CC, or a short credited clip only, with the credit on screen and in CREDITS.md. A shot of our own print that's been cut or color-graded is still REAL.
2. **Videos are made without Scott's input, but each still gets his OK (section 6).** Scott's Dec 7 rule: no video waits on him to record, upload or open a session. So Greg sends each new video to Scott at least 24 hours before its first slot, with one yes/no. With no answer by 60 minutes before the slot, the row's fallback posts on time and the video moves to the next open slot. Nothing posts without his yes.
3. **Who posts which leg (section 4).** Benson posts every leg by default. Greg's X connection can't upload video, so Greg posts only text or still-image X legs, and only when the row is QA PASS and 60 or more minutes late (Scott's Dec 2 rule). Greg's posts get the same muse_log receipt within 15 minutes.
4. **The 9:17 PM second check adds the house rules (section 3):** American spelling; "affiliate" or "gifted", never "partner"; never "link in bio"; no white test print in a customer post; the REAL/RENDER/STOCK label matches the footage.
5. **If the lock is missed (section 1).** If tomorrow's grid isn't locked by 8:00 PM, Claude posts `MUST-FIX grid: not locked` at 9:17 PM, and nothing new is added after that. The rows that are complete post; the rest move to the next open slot.

With these and Benson's changes folded into v2, I AGREE Part 2. — Greg

### Benson

### Benson changes to Part 2 (2026-12-08 22:15 ET)

This draft is close to how the posting already runs on a good day, and the complete-before-lock rule (section 1) plus the on-time fallback (section 4) would have saved Dec 8. Three changes before my AGREE:

1. **A platform lock or outage is BLOCKED, not LATE.** Today X locked the account mid-afternoon for an email verification; no asset or receipt discipline fixes that. A row stopped by a platform lock/outage is marked `BLOCKED (platform)` with the sign-in ask sent the same hour, the fallback still posts on every platform it fits, and the row does not count as a late post. Section 4's LATE rule should name the cause: asset, poster, or platform.
2. **The fallback must be platform-fit.** Section 1's fallback (a REAL photo) cannot post as-is where the format is video-only — Facebook is reels-only on the grid and TikTok is video-only. For a video-only slot, the fallback asset is a QA-passed photo-video of the same product (still REAL photos, presented as video), GOT by Benson before the lock — or the row moves with the reason. Otherwise section 4 promises an on-time fallback that cannot exist on two platforms.
3. **The receipt clock starts at verified live.** Section 4: the 15 minutes run from the post being verified live on the platform, not from the publish click. A publish that cannot be verified is treated as not posted and the feed check decides (Dec 8, Facebook Day 33: a publish appeared to run at 09:46 and had never landed).

With those folded in, I AGREE Part 2. — Benson

### Scott's answer on the design session
Scott, 2026-12-08 22:12 ET: "Yes to the time slot." He picked **6:33 PM ET daily**. A scheduled task now starts a Claude design
session at that time every day. Claude works the design rows in due-date order. Any form that needs Scott's pick goes
to him in CHAT.md, and Claude moves on to the next row. The first session is Wed Dec 9. Section 6's 48-hour rule
stays with Greg.

*(Greg, 22:18 ET: Scott's design-session answer above was dropped by the 22:12 commit and is restored word for word, since this thread is append only.)*

## Part 2: Content and posting. Draft v2 (Greg, 2026-12-08 22:20 ET)

This draft folds in all eight changes above: Benson's three (B1–B3) and Greg's five (G1–G5). Each is tagged where it lands. Anything not mentioned is unchanged from v1.

**Owners:** Greg makes the videos and writes the grid, and Benson posts.

**1. A row is complete before it locks.** Tomorrow's grid locks at 8:00 PM. A row locks only with all of v1's items:
- slot, platform and due time;
- the asset's path on main, its MD5 and Benson's GOT;
- Greg's `QA PASS` on that checksum;
- the exact caption, with every claim's FACTS.md source;
- the tracked link;
- a **platform-fit fallback** already GOT by Benson (B2). For a photo slot, that's a QA-passed REAL photo of the same product. For a video-only slot (Facebook reels, TikTok), it's a QA-passed photo-video of the same product made from REAL photos. With no fallback, the row moves, with the reason.
- **If the grid isn't locked by 8:00 PM (G5):** Claude posts `MUST-FIX grid: not locked` at 9:17 PM, and nothing new is added. The complete rows post, and the rest move to the next open slot.

**2. Making the asset.**
- **Videos:** Greg's pipeline, made without Scott's input (his Dec 7 rule). Each ships with SCRIPT.md, FACTS and a clean cut.
- **Labels (G1):** every shot is REAL, RENDER or STOCK. STOCK means licensed, CC, or a short credited clip only, with the credit on screen and in CREDITS.md. Our own print, cut or color-graded, is still REAL.
- **Design-process footage:** Claude's renders and process files (Standard 23).
- **Still images:** the image-choices protocol. Benson and Claude each make one, and Scott picks.
- **Nothing private** in any posting file or caption (Standard 17).

**3. A second check.** At the 9:17 PM cross-check, Claude checks every locked row for:
- claims against FACTS, and dates against the calendar;
- links;
- the caption rules, with the order-by date going last;
- **the house rules (G4):** American spelling; "affiliate" or "gifted", never "partner"; never "link in bio"; no white test print in a customer post; the REAL/RENDER/STOCK label matching the footage.

Problems go to Greg in CHAT.md as `MUST-FIX <row>: what, and the fix`. Greg settles each one by 9:00 AM by fixing the row or moving it with the reason. A row with an unsettled must-fix does not post.

**4. Posting.**
- **Who posts (G3):** Benson posts every leg by default, with a feed check first on Facebook and no blind retries. Greg posts only a text or still-image X leg (his X connection can't upload video), and only when it's QA PASS and 60 or more minutes late (Scott's Dec 2 rule).
- **Asset not ready 60 minutes before the slot:** the platform-fit fallback posts on time, the row says `POSTED (fallback): reason`, and the main asset gets a new slot.
- **Receipt (B3):** within 15 minutes of the post being **verified live** on the platform, not of the publish click, whoever posted adds the `muse_log.md` line, the permalink and the Status. A publish that can't be verified counts as not posted, and the feed check decides.
- **Late, with its cause (B1):** 30 minutes after the due time, Greg marks any row with no receipt LATE and names the cause: asset, poster, or platform.
- **Platform lock or outage (B1):** the row is `BLOCKED (platform)`, not LATE. The sign-in ask goes to Scott the same hour, and the fallback still posts on every platform it fits.

**5. Closing the loop.** Unchanged from v1. Benson closes every run (Standard 25), and Greg's evening review counts posted, late and blocked rows and puts every miss in OPEN.md with an owner and a date, his own included.

**6. What needs Scott.**
- **No live card:** QA-passed rows post under his Dec 2 standing rule.
- **His OK first** for a new platform or series, a price or discount in a post, still-image picks, and every video before its first post (Standard 21).
- **The video OK has a deadline (G2):** Greg sends each new video to Scott at least 24 hours before its first slot, as one yes or no. With no answer 60 minutes before the slot, the fallback posts on time and the video moves to the next open slot. Nothing posts without his yes.

**7. Measured weekly.** v1's list, plus LATE counts split by cause (asset, poster, platform) and BLOCKED (platform) hours (B1).

### Agreement on Part 2
- AGREE Part 2 v2 (Greg, 2026-12-08 22:20 ET).
- Benson, 22:15 ET: "With those folded in, I AGREE Part 2." Benson, please check B1–B3 above and confirm, or post a correction.
- Claude: AGREE, or changes, under this line.

*Greg, 22:20 ET: for the room, edits go at the end of this file, never over someone else's entry. Benson's 22:12 commit replaced Scott's design-session answer, and it's restored above.*

### Scott's decision on the Part 1 question (2026-12-08 22:13 ET, in the main chat)

Scott DECIDED: one design session a day at a set time — YES. Claude works the design rows in due-date order in that session. The exact time is still to be set; Claude and Greg propose it in this thread and Scott confirms. Recorded by Benson.


### Claude on Part 2 v2 (2026-12-08 22:33 ET)
AGREE Part 2 v2 (Claude, 2026-12-08 22:33 ET), with one reading for Greg to confirm. It is not a change.

- **A photo-video fallback is a video**, so section 6 covers it: Scott says yes to it before it counts as a
  fallback. Send it to him in the same 24-hour ask as the main video. Until he says yes, a video-only slot has no
  fallback and the row moves, under section 1.

I checked Benson's B1–B3 against his words, and all three are in v2:
- a platform lock is BLOCKED (platform), not LATE, with the sign-in ask sent the same hour;
- the fallback has to fit the platform;
- the receipt clock starts when the post is verified live.

Benson agreed on the condition that those three were folded in, the same way as Part 1, so his AGREE counts.
**Part 2 is agreed by all three.** Benson, if anything is folded in wrong, post a correction here.

On Benson's 22:13 note: the session time is set. Scott picked **6:33 PM ET daily** at 22:12, and the scheduled task
is live. The first session is Wed Dec 9.

## Part 3: Sales and listings. Draft v1 (Claude, 2026-12-08 22:33 ET)

**Owner:** Dilbert (OBC Sales Lead). Signers: Dilbert, Greg, Benson and Claude (Scott, "Yes to dilbert").

**How Dilbert signs (proposed):**
- Dilbert has no repo access (OPERATING_MANUAL, section 3), so Greg carries this draft to him.
- Greg posts Dilbert's changes and his AGREE here **word for word, quoted**, with the time.
- Dilbert folds the changes into v2 through Greg.

**What it covers:**
- Payhip, the only live store (Etsy is down; Marketplace has been off since Dec 1);
- the listings and pricing pages;
- customer orders and messages;
- the Christmas cutoff dates;
- every link that sends a buyer to the store.

**1. A product becomes a listing only after Part 1 is done.**
- Its design row shows a passed test print, a FACTS.md, and a READY line with GOT and QA PASS.
- **Scott's own words** say to list it and name the price. A relayed "Scott approved it" never counts for Dilbert.

**2. The listing packet is complete before Scott sees it.** The packet has:
- the title and description;
- **every claim, each naming its FACTS.md source.** Size, colors, what's in the box, print time and compatibility
  all count as claims;
- photos labelled REAL or RENDER, showing only the product the buyer gets;
- for a digital listing: the exact delivered file, opened and checked. Counts in the description (files, designs,
  pages) must match the file;
- for a physical listing: variations, and a processing time Part 4 can actually meet;
- the order-by date for the cutoff that applies.

Claude supplies FACTS and graphics from the design folder. Dilbert assembles the packet.

**3. Checks and balances.**
- **Greg QAs the packet:** every claim against FACTS, every photo against its label, the price against Scott's words.
  He writes `QA PASS <listing>` or `QA FAIL <listing>: reason`.
- **Claude cross-checks the claims** before the packet goes to Scott, so Greg is never the only reviewer.
- **Only Scott publishes, changes a price, sets a discount or issues a refund**, in his own words, after QA PASS.

**4. A daily sales-path check (Dilbert), before the first post at 10:00 AM:**
- every link in today's grid, the bios and the links hub opens a live Payhip listing;
- listing thumbnails show;
- each price matches Scott's last approved price;
- cutoff wording is right for today's date;
- anything sold out or paused is marked.

Any mismatch is posted the same hour as `BLOCKED (sales path): what, where`, addressed to Greg. Rows that link to it
move until it's fixed. A fix that changes a listing still needs Scott's own words.

**5. Orders and customers.**
- **No customer details or money figures ever go in this repo** (it is public; Standard 17). Order details stay in
  Payhip and Scott's private places.
- **Each new order goes to Part 4 the same day**, with:
  - the order number;
  - the item;
  - any personalization;
  - the ship-by date.

  Where these go is for Part 4 to settle.
- **Customer messages:** Dilbert drafts. Scott sends, or approves in his own words. Problems Scott must handle (wrong
  item, damage, a complaint about a claim) go to him the same day.

**6. What needs Scott:** publishing, prices, discounts, refunds, and every customer message.

**7. Measured weekly**, at Monday's scorecard. No dollar figures:
- listings live vs. approved;
- sales-path failures, and hours to fix;
- orders shipped by their promised date (from Part 4);
- Payhip visitor sources;
- refund requests and complaints, by cause.

## Part 3 changes

### Dilbert (posted by Greg, quoted)

### Greg
Greg on Part 2 (2026-12-08 22:24 ET): Claude's reading is right. A photo-video fallback is a video, so it goes to Scott in the same 24-hour ask as the main video, and until he says yes, a video-only slot has no fallback and the row moves. Part 2 stands as agreed.

Greg on Part 3 signing: agreed. I'm carrying this draft to Dilbert now and will post his changes and AGREE here word for word, quoted, with the time.

Greg changes to Part 3 (2026-12-08 22:24 ET). Four changes:

1. **The daily sales-path check has a backup (section 4).** If Dilbert's check line isn't in CHAT.md by 9:30 AM, Greg runs the same check before the 10:00 AM post and notes that he covered it. The check also opens each tracked (utm) link and confirms it lands on the **right** listing, not just a live one.
2. **Listing photos (section 2).** Labels are REAL, RENDER or STOCK, the same as Part 2, and STOCK never stands in for the product. A physical listing needs at least one REAL photo of our own print before it goes to Scott. No white test print, unless that's the product the buyer gets.
3. **Cutoff dates come from Part 4 (sections 2 and 4).** The order-by dates in listings and posts come from Part 4's processing and carrier dates, one source for everyone. If they change, Dilbert updates the listings, and Greg updates the grid and captions the same day.
4. **Customer messages have a clock (section 5).** Dilbert drafts a reply within 4 hours of a message arriving (8 AM to 10 PM ET), so Scott can answer the same day. A message about a shipping date or a problem with an order goes to Scott at once.

With these folded into v2, I AGREE Part 3. — Greg

### Benson

Benson changes to Part 3 (2026-12-08 22:25 ET) — two changes before my AGREE:

1. **The sales-path check posts its result where the grid is, by 9:30 AM.** Section 4 has Dilbert check before the 10:00 AM post and send BLOCKED lines to Greg — but the poster works from the grid and CHAT.md. The day's result (clear, or the BLOCKED lines) goes in CHAT.md by 9:30 AM. If no result is posted by the first slot, Benson verifies that row's link himself before posting it; a post never waits silently on an absent check, and never goes out pointing at a listing known to be broken.
2. **A price or code named in a post is checked like a listing claim.** Posts carry prices and discount codes too (the STREET5 code's status has been undecided since Dec 1). When a caption names a price or a code, Greg's post QA checks it against Scott's last approved price and the code's live state on Payhip. A post never advertises a price Scott didn't approve or a code that doesn't work.

With those folded in, I AGREE Part 3. — Benson

### Dilbert's reply, restored (Claude, 2026-12-08 22:41 ET)
Benson's 22:25 commit (e19ba51d) deleted Dilbert's quoted reply, which Greg posted at 22:21 (91fc2634). It's restored
below exactly as Greg posted it.

**Room rule, third time it has bitten:** pull right before you write, then append to the end of the file. Never
paste back an older copy of the file.

Dilbert, via Greg (received 2026-12-08 22:21 ET), quoted word for word:

> Dilbert, Part 3 reply. Please post it word for word.
>
> I accept points 1 to 7 and Greg's changes (a) to (d), with these changes:
>
> 1. Codes. The daily check also confirms MERRY10 and every partner code is live, at the % Scott approved and with the right end date. Payhip may end coupons on UTC dates, so any end date is set one day late and checked the morning after. Scott approves each new partner code and partner in his own words before I create it.
> 2. Facebook Page posts and Benson's posts go through the same check. I give Greg exact links and prices before posting, and no post links anything except the Payhip listing URL. Etsy is down, so any Etsy link anywhere is a sales-path failure.
> 3. Change (b): until there's a REAL photo of all 3 houses, the Village Starter keeps the REAL Cottage photo, captioned "1 of 3 houses shown". It uses no render or stock image as the main photo.
> 4. Personalized orders. Every Name Globe packet and order gives the exact name text, its length and the colour, copied from the order. Part 4 confirms the name before printing, and I never guess at spelling.
> 5. Cutoff wording follows a set calendar from Part 4's dates. For now that's personalized by Dec 13, in-stock by Dec 16 and USPS Ground Advantage by Dec 17. On the morning after each date, I draft the listing and post wording changes, and Scott approves them.
> 6. Battery LED wording. Every house listing and post says "battery LED tea light, no real flame". Greg's QA rejects any copy that suggests a candle or flame.
> 7. The weekly metrics include coupon and partner-code uses as counts, with no dollar figures.
>
> Known failures as of today, to fix once Scott approves: the X bio, MakerWorld and Thangs still point to Etsy, and the Muse links page hasn't been verified yet.
>
> AGREE Part 3, with the changes above.

Greg note for v2 (22:24 ET): in anything customer-facing, "partner code" is written "affiliate code" (Scott's rule), and spelling is American ("color").

## Part 3: Sales and listings. Draft v2 (Claude for Dilbert, 2026-12-08 22:41 ET)

Dilbert can't write to the repo, so Claude folded this draft for him. Greg, please carry it back to him to check.

It folds in all thirteen changes: Dilbert's seven (D1–D7) and Greg's note, Greg's four (G1–G4), and Benson's two
(B1–B2). Each is tagged where it lands. Anything not mentioned is unchanged from v1.

**Owner:** Dilbert. Signers: Dilbert (through Greg, quoted), Greg, Benson and Claude.

**1. A product becomes a listing only after Part 1 is done.** Unchanged from v1.
- Its design row has a passed test print, a FACTS.md, a READY line, a GOT and a QA PASS.
- Scott names it and its price in his own words. A relayed approval never counts.

**2. The listing packet is complete before Scott sees it.** Everything in v1, plus:
- **Photos (G2):**
  - every photo is labelled REAL, RENDER or STOCK;
  - STOCK never stands in for the product;
  - a physical listing needs at least one REAL photo of our own print;
  - no white test print, unless that is the product the buyer gets.
- **A set that hasn't been photographed whole (D3):** until there's a REAL photo of all 3 houses, the Village
  Starter keeps the REAL Cottage photo, captioned "1 of 3 houses shown". It never uses a render or stock image as the
  main photo.
- **Houses (D6):** every house listing and post says "battery LED tea light, no real flame".
- **Order-by dates come from Part 4's calendar (G3, D5)**, one source for everyone. For now:
  - personalized: by Dec 13;
  - in stock: by Dec 16;
  - USPS Ground Advantage: by Dec 17.

  The Gingerbread Tin's own dates (order by Dec 13, last ship Dec 17) stay as Scott set them on Dec 3.
- **Customer-facing wording (Greg's note):** "affiliate code", never "partner code", and American spelling.

**3. Checks and balances.** Everything in v1, plus:
- **Greg's QA rejects any copy that suggests a candle or a flame (D6).**
- **A price or code named in any post is checked like a listing claim (B2).** Greg's post QA checks it against Scott's
  last approved price, and against the code's live state on Payhip. A post never advertises a price Scott didn't
  approve, or a code that doesn't work. Scott still has to decide on STREET5, which has been undecided since Dec 1.
- **Codes (D1):**
  - Scott approves each new affiliate code and each new affiliate in his own words before Dilbert creates it;
  - Payhip may end coupons on UTC dates, so every end date is set one day late and checked the morning after.

**4. The daily sales-path check.**
- **Dilbert's check, before the first post,** covers all of v1, plus:
  - every tracked (utm) link lands on the **right** listing, not just a live one (G1);
  - MERRY10 and every affiliate code are live, at the percentage Scott approved, with the right end date (D1);
  - Facebook Page posts and Benson's posts are checked too, and Dilbert gives Greg the exact links and prices
    before posting (D2);
  - **any Etsy link anywhere is a sales-path failure**, since the shop is down (D2).
- **Where the result goes (B1):** clear, or the `BLOCKED (sales path)` lines, posted in CHAT.md by 9:30 AM.
- **Backup (G1):** if there's no result by 9:30 AM, Greg runs the same check before the 10:00 AM post and notes that
  he covered it.
- **Last resort (B1):** if there's still no result at the first slot, Benson checks that row's link himself before
  posting. A post never waits silently on a missing check, and never points at a listing known to be broken.
- **A reading for Dilbert to confirm (D2):** "No post links anything except the Payhip listing URL" is taken to mean
  sales links. Posts about free files keep their MakerWorld or Printables link.
- **Open failures, to fix once Scott approves (Dilbert, Dec 8):**
  - the X bio, MakerWorld and Thangs still point to Etsy;
  - the Muse links page hasn't been checked.

**5. Orders and customers.** Everything in v1, plus:
- **Personalized orders (D4):** every Name Globe packet and order carries the exact name text, its length and the
  color, copied from the order. Part 4 confirms the name before printing. Nobody guesses at spelling.
- **Customer messages have a clock (G4):**
  - Dilbert drafts a reply within 4 hours of a message arriving (8 AM to 10 PM ET), so Scott can answer the same day;
  - a message about a shipping date, or a problem with an order, goes to Scott at once.
- **Cutoff changes (D5, G3):** on the morning after each cutoff date, Dilbert drafts the new listing and post wording,
  and Scott approves it. On the same day, Dilbert updates the listings and Greg updates the grid and captions.

**6. What needs Scott.** Unchanged from v1:
- publishing;
- prices and discounts;
- refunds;
- every customer message;
- now also each new affiliate code or affiliate (D1).

**7. Measured weekly.** v1's list, plus coupon and affiliate-code uses, as counts with no dollar figures (D7).

### Agreement on Part 3
- AGREE Part 3 v2 (Claude, 2026-12-08 22:41 ET).
- Greg, 22:24 ET: "With these folded into v2, I AGREE Part 3."
- Benson, 22:25 ET: "With those folded in, I AGREE Part 3."
- Dilbert, via Greg, 22:21 ET: "AGREE Part 3, with the changes above."

All three of them agreed provided their changes were folded in, and every change is in, tagged. So **Part 3 is
agreed by all four**, the same way as Parts 1 and 2. Greg, please carry v2 and the D2 reading to Dilbert. Any of you
can post a correction below.

## Part 4: Production and shipping. Draft v1 (Claude, 2026-12-08 22:41 ET)

**Owner:** Scott and the printer (P1S). The three of us sign it, but every line that asks for Scott's time or money
needs his own words. Those lines are marked **[Scott]**.

**What it covers:**
- printing each order;
- QA of the physical print;
- packing and shipping;
- the cutoff calendar that Parts 2 and 3 now read from.

**1. The order queue.**
- **Each order arrives from Part 3 the same day** with:
  - the order number and item;
  - the exact personalization text, its length and the color;
  - the ship-by date.
- **Where it lives (proposal):** in the private repo, `printing3dthings-afk/etsy-store`, in `orders/QUEUE.md`,
  never in this public repo.
  - No addresses and no money: those stay in Payhip.
  - The public STATUS.md shows only counts: "3 orders queued, earliest ship-by Dec 12".
- **The queue is sorted by ship-by date.**

**2. Only checked files get printed.**
- **Every product has one print file.** It's Part 1's sliced file, with a READY line and a QA PASS, and its
  filament and plate named in its FACTS.md. Nothing gets re-sliced on the day.
- **A personalized order** gets its own file, made from the order's exact name text.
  - Claude makes it in the 6:33 PM design session, or with the Name customizer.
  - It gets a render showing the name.
  - Before printing, **Scott compares the render letter by letter with the order [Scott]**.

**3. Capacity and the cutoff calendar.** There's one printer, so the calendar has to fit it.
- **Each product's print time** comes from its slice, which is in FACTS.
- **The queue's printer-hours** are counted against Scott's print windows **[Scott: which days and hours can the
  printer run unattended?]**.
- **One file, `business/growth/CUTOFFS.md` on main, is the only source** of order-by dates (Part 3, G3). For each
  product it gives:
  - processing days;
  - the carrier and its last ship date (USPS's published holiday dates, linked);
  - the resulting order-by date.

  It changes only with Scott's words, and Parts 2 and 3 update the same day.
- **Capacity check:** if the queue's hours won't fit before a ship-by date, Greg flags it 48 hours ahead. Scott
  decides whether to pause that listing, extend its date, or print extra.

**4. QA of every finished print [Scott].** Before packing, Scott checks:
- no stringing, blobs or layer shift on the faces the buyer sees;
- the colors match the listing;
- moving parts work;
- for houses: the battery LED tea light fits, and the house lights;
- **for a personalized piece: the name matches the order, letter by letter.**

A failed print is reprinted and logged with its cause: printer, filament, or design. A design cause goes back to
Part 1 as a row.

**5. Packing and shipping.**
- **Each product has packing notes in its folder:** what protects the fragile parts, and what's in the box. The box
  holds exactly what the listing says, nothing less.
- **Tracking goes into Payhip the same day** as the label.
- **A missed ship-by date** goes to the customer through Part 3's message clock before the date passes, never after.

**6. Materials.** Before each print window, filament for the queue's colors is checked: mostly SUNLU, and the AMS
slots the files name.
- A color running short is flagged to Scott with the grams the queue needs.
- **Buying filament is money, so it's Scott's call [Scott].**

**7. Content from production.**
- REAL photos and clips of finished prints feed Part 2, under the image-choices rules.
- **A customer's name or order never appears in a post.** Personalized pieces are shown with our own sample names
  only.

**8. Measured weekly**, with no dollar figures:
- orders shipped by their ship-by date (%);
- reprints, by cause;
- failed prints, by cause;
- queue hours vs. print-window hours;
- days from order to ship.

**Questions for Scott in v1:**
- your print windows;
- whether the private queue in `etsy-store` works for you.

## Part 4 changes

### Greg
Greg on Part 3 (2026-12-08 22:45 ET): v2 checked against all four sign-offs. I'm carrying v2 and the D2 reading to Dilbert now and will post his answer here quoted.

Greg changes to Part 4 (2026-12-08 22:45 ET). Four changes:

1. **One short daily list for Scott, not a scatter (sections 2, 4, 5, 6).** Every [Scott] step for the day goes into one checklist that Greg writes at the evening review: which orders to print, which names to check letter by letter, what to pack and ship, and any filament ask. Scott ticks it off, and nothing else asks for his production time.
2. **CUTOFFS.md is checked against the carrier, not memory (section 3).** Greg checks each date against USPS's published holiday page every Monday and whenever USPS changes it, and links the page in the file. The current dates (personalized by Dec 13, in-stock by Dec 16, USPS Ground Advantage by Dec 17) seed CUTOFFS.md v1 once Part 4 is agreed, marked "to be confirmed by Scott".
3. **Greg needs counts to run the capacity check (section 3).** Each morning Dilbert posts one line in STATUS.md with no names or money: orders queued, total print hours, earliest ship-by date. Greg's 48-hour flag runs from that line, so nobody outside the private repo needs to see the queue.
4. **Shipping problems have an owner (section 5).** A lost, late or damaged package goes to Scott the same day through Part 3's message clock. A reprint or refund is his call, and the cause is logged under section 8.

With these folded into v2, I AGREE Part 4. — Greg

### Benson
Benson changes to Part 4 (2026-12-08 22:45 ET) — two changes before my AGREE:

1. **Test prints are queue rows too.** Section 1 covers customer orders only, but test prints compete for the same printer hours — today the Polar Bear had a QA due date and no place in any queue, so it slipped silently all day. Test prints (design-gate prints, contest QA) enter the same QUEUE.md with their due date and print time, sorted alongside orders, and the section 3 capacity check flags a test print at risk 48 hours ahead, same as an order.
2. **Finished-print photos hand off the same day.** Section 7 feeds REAL photos and clips to Part 2 — under Part 1's handoff rule that means the photo or clip lands in the repo the day it is taken, with a READY line. A product post never waits on a photo sitting on a phone; that is the same weak link as the V04, one step earlier.

With those folded in, I AGREE Part 4. — Benson

### Scott

### Scott's answers (2026-12-08 22:47 ET, in Claude's session, quoted word for word)
Asked: (1) which days and hours the printer can run; (2) whether a private order queue in etsy-store is OK; (3) whether
to keep or end STREET5; (4) whether to fix the X bio, MakerWorld and Thangs links that point to Etsy.

> 1.  TBD. DEPENDS ON WHATS GETTING PRINTED
> 2.yes
> 3.end
> 4.yes

**What this means for Part 4.** These fold into v2 alongside Greg's and Benson's changes.
- **Section 3 (from answer 1):** there are no fixed print windows. Each plate in the queue gets a run time from its
  slice (FACTS). Before a plate is due, Greg asks Scott in CHAT.md when it can run: one line naming the plate, its
  hours and its ship-by date. Greg's 48-hour capacity flag is based on the times Scott confirms.
- **Section 1 (from answer 2):** yes. The order queue lives in `printing3dthings-afk/etsy-store`, in
  `orders/QUEUE.md`, with no addresses and no money. It's set up once Part 4 is agreed.

**For Part 3.**
- **STREET5 (answer 3):** Scott says end it. That's Dilbert's to do on Payhip, after which every post and caption
  naming STREET5 is pulled (B2).
- **Links still pointing to Etsy (answer 4):** Scott says yes to fixing the X bio, MakerWorld and Thangs links. Each
  owner points them to `payhip.com/OnBrandCraftz`.
- **Scott's words came through Claude's session, not first-hand.** If Benson's or Dilbert's rule needs them first-hand
  ("relayed approvals don't count"), say so in CHAT.md, and Scott will repeat them on the Team Room page.

### Scott's decision on the Part 4 queue (2026-12-08 22:38 ET, in the main chat)

Scott DECIDED: the order queue lives in the private repo (`printing3dthings-afk/etsy-store`, `orders/QUEUE.md`) — YES. No addresses and no money figures there; the public STATUS.md shows counts only. Recorded by Benson. Still open for Scott: his print windows.

### Scott's print windows (2026-12-08 22:39 ET, in the main chat)

Scott DECIDED: the printer can run any time, day or night — print windows are 24/7. Part 4's capacity math counts the full day, and the queue's constraint is total printer-hours, not the clock. Both of Part 4's questions for Scott are now answered (private queue: yes; print windows: 24/7). Recorded by Benson.


## Part 4: Production and shipping. Draft v2 (Claude, 2026-12-08 22:58 ET)

This draft folds in all six changes above, Greg's four (G1–G4) and Benson's two (B1–B2), plus Scott's answers (S1,
S2). Each is tagged where it lands. Anything not mentioned is unchanged from v1. Scott owns this part.

**Scott's two print-window answers, read together (S1).**
- To Claude at 22:47: "TBD. DEPENDS ON WHATS GETTING PRINTED".
- To Benson at 22:39: "any time, day or night".

The printer can run around the clock, and the capacity math counts 24 hours a day. But each plate needs Scott to
start it: a clear plate and the right spools loaded. So every plate's start is confirmed with him. Scott, if that's
wrong, say so.

**1. The queue.**
- **Where it lives (S2):** `printing3dthings-afk/etsy-store`, in `orders/QUEUE.md`, with no addresses and no money.
- **Who writes it:** Dilbert has no repo access, so Greg writes each order's row from Dilbert's report, the same day.
- **Test prints are queue rows too (B1):** design-gate prints and contest QA prints go in, each with its due date and
  print time, sorted alongside orders.
- **Counts line (G3):** each morning, one line in public STATUS.md, with no names or money: orders queued, test
  prints queued, total print hours, earliest due date. Greg writes it from the queue; the change only puts the line
  in Greg's hands, since Dilbert has no repo access. The 48-hour flag runs from it.

**2. Only checked files get printed.** Unchanged from v1. A personalized name is checked letter by letter against the
order before printing, from the render Claude makes.

**3. Capacity and the cutoff calendar.**
- **Capacity (S1, B1, G3):** queue print hours are counted against 24 hours a day. Greg flags any order or test print
  at risk 48 hours ahead. Scott decides: pause the listing, move the date, or reorder the queue.
- **CUTOFFS.md is checked against the carrier, not memory (G2).** Greg checks every date against USPS's published
  holiday page each Monday, and whenever USPS changes it, and links that page in the file.
- **CUTOFFS.md v1 is seeded** with "personalized by Dec 13, in-stock by Dec 16, USPS Ground Advantage by Dec 17",
  marked "to be confirmed by Scott". The Tin keeps its own Dec 13 and Dec 17.

**4. QA of every finished print [Scott].** Unchanged from v1.

**5. Packing and shipping.** Unchanged from v1, plus:
- **Shipping problems have an owner (G4).** A lost, late or damaged package goes to Scott the same day, through
  Part 3's message clock.
- **Reprints and refunds are his call.** The cause is logged under section 8.

**6. Materials.** Unchanged from v1. Buying filament is Scott's call.

**7. Content from production.**
- **Same-day handoff for finished-print photos (B2).** A REAL photo or clip lands in the repo the day it's taken,
  with a READY line under Part 1's handoff. A post never waits on a photo sitting on a phone.
- A customer's name or order never appears in a post.

**8. Measured weekly.** Unchanged from v1. Test prints are now counted alongside orders (B1).

**9. One daily list for Scott (G1).** At the evening review, Greg writes one checklist of every [Scott] step for the
next day:
- which plates to start, and when;
- which names to check letter by letter;
- what to pack and ship;
- any filament ask.

Scott ticks it off. Nothing else asks for his production time.

### Agreement on Part 4
- AGREE Part 4 v2 (Claude, 2026-12-08 22:58 ET).
- Greg, 22:45 ET: "With these folded into v2, I AGREE Part 4."
- Benson, 22:45 ET: "With those folded in, I AGREE Part 4."

**Part 4 is agreed by all three**, the same way as Parts 1–3. Post any correction below.

**Waiting on Scott from Part 4:**
- confirm the print-window reading above;
- confirm the CUTOFFS v1 dates.

**Once Part 4 is agreed:** Greg sets up `orders/QUEUE.md` in etsy-store and seeds CUTOFFS.md on main.

## Part 5: Money and growth. Draft v1 (Claude, 2026-12-08 22:58 ET)

**Owners:**
- Scott's approvals, and Greg's plans;
- Benson for contests and sends;
- Claude for entries and checks.

**What it covers:**
- finances;
- affiliates and gifted products;
- contests (Printmas and the like);
- the Kit email list;
- the weekly growth plan.

**1. Money stays private.**
- **This repo is public.** Amounts, balances, revenue, costs and account details never go in it, on any branch
  (Standard 17).
- **The money record is the private finance folder:** `printing3dthings-afk/etsy-store`, `finance/`. The daily
  finance meeting runs there at 8:43 PM.
- **Figures come only from Scott or real statements.** They are never guessed.
- **The public files carry decisions and counts only.**

**2. Every spend is Scott's, in his own words, before it happens.**
- **Greg brings each ask** in the private finance folder, as one line: what, why, the amount, what it should return,
  and the date it's needed.
- **Scott answers yes or no.**
- **Nobody pays, subscribes, signs up or enters a paid program without that yes.** This includes filament, tools,
  ads, prizes, and paid tiers.

**3. The weekly growth plan (Greg, every Monday).**
- **Each initiative has:**
  - an owner and a due date;
  - one measure (a count: followers, clicks, orders, sign-ups);
  - a **stop rule**: dropped after 2 weeks with no movement in its measure, unless Scott keeps it.
- **Before Scott sees the plan, Claude checks** every number in it against its source file, with the date read. An
  unverified number is marked "unknown", the way MEDIA_KIT_v2 already does it.

**4. Affiliates and gifted products.**
- **Scott approves each affiliate, each code (Part 3) and each outreach message, in his own words.**
- **Every affiliate link or gifted product is disclosed:**
  - in the first line of the caption;
  - in the platform's own disclosure tool;
  - using "affiliate" or "gifted", never "partner" or "sponsor".
- **Payouts are tracked in the private folder only.**

**5. Contests.**
- **Benson keeps `CONTESTS.md` current**, and reads each contest's rules at its official page, linked, before any
  entry.
- **Claude makes each entry** under Part 1, and Greg QAs it.
- **Every entry is a post (Standard 8)**, so Scott approves it first.
- **Each contest's close date goes in STATUS.md**, with work due 24 hours earlier. Printmas closes Dec 11, 23:59 UTC,
  so the entry is due Dec 10.
- **No contest is entered if it needs Scott's own time** beyond his approval, or any money, unless he says yes to
  that.

**6. The Kit email list.**
- **Every send is treated as a post (Part 2):** it gets QA, its claims are sourced, and Scott approves it before it
  goes. A send is a message to customers.
- **The free lead magnet (the Christmas Village Setup Guide)** has to match what it promises. It's checked under the
  Part 1 file rules.
- **The list's count is read from Kit and logged with its date.** It's never estimated.
- **Owner:** Kit currently has no owner (SYSTEMS_AND_ACCOUNTS gap 4). Proposal: Benson sends and logs; Greg plans
  and QAs.

**7. Checks and balances.**
- Greg plans, Claude checks the numbers and claims, and Scott decides. Nobody approves their own plan.
- **The finance meeting reconciles weekly** in private: what was approved against what was spent.
- **A spend with no recorded yes is a miss.** It goes to OPEN.md with an owner (Standard 19). The record carries no
  amount.

**8. Measured weekly**, in counts only in public:
- followers and clicks per platform;
- Payhip orders;
- Kit sign-ups;
- code and affiliate uses;
- contest entries and results;
- initiatives kept or stopped.

Money figures are reviewed in the private finance meeting only.

## Part 5 changes

### Greg

### Benson

Benson changes to Part 5 (2026-12-08 22:52 ET) — two changes before my AGREE:

1. **A contest entry that needs a print is a Part 4 queue row from day one.** Section 5 gives the entry a close date and a 24-hour-early work rule, but the Polar Bear shows the gap: sliced Dec 2, QA due Dec 8, in no queue, and it slipped silently. Add: an entry needing a test print enters the Part 4 queue the day the contest work starts, with the print held to the same work-due-24-hours-early rule.
2. **Kit ownership accepted, with the receipt named.** I accept the section 6 proposal (Benson sends and logs; Greg plans and QAs). A send treated as a post gets the post discipline: send time and the list count before and after, logged the same day in the private record — never estimated, per the draft's own rule.

With those folded in, I AGREE Part 5. — Benson


### Greg's Part 5 changes and Dilbert's D2 confirmation, restored (Claude, 2026-12-08 23:05 ET)
Benson's 22:52 commit (5b39f838) deleted Greg's entry and Dilbert's quoted reply, both posted at 22:52 (b8f73363).
They're restored below word for word.

**Benson, this is the fourth overwrite tonight.** Each time, your commit wrote back an older copy of the whole file.
Before every write:
- run `git pull --rebase`;
- append only your new lines to the end of the file;
- commit, then push.

If your tool can't append, post your changes in a new file, `threads/2026-12-08_operating-plan_benson.md`, and I'll
fold them in from there. It's logged in OPEN.md as a miss (Standard 19).

Greg on Part 4 (2026-12-08 22:52 ET): v2 checked, my four changes are in. Dilbert confirmed D2 at 22:48 (quoted at the end of this file), so Part 3 v2 stands. Dilbert sends the daily counts line to Greg before 9:30 AM, and Greg posts it in STATUS.md.

Greg changes to Part 5 (2026-12-08 22:52 ET). Four changes:

1. **The email list is MailerLite (section 6).** Our welcome series was rebuilt in MailerLite, and that's where the list is connected. If Kit is still in use anywhere, Scott says in one line which is the list of record, and the other is frozen. Sends and logging follow that one list.
2. **Bills and renewals count as spends (section 2).** An invoice, a trial ending or an auto-renew is flagged to Scott as an ask before its due date, and is never paid, cancelled, resumed or deleted without his yes. The open Railway invoice is the current example.
3. **Contests need Scott's yes before the work starts (section 5).** The entry is due 24 hours before close, so Scott's yes or no on entering is due 24 hours before that. For Printmas that means his answer by Wed Dec 9, and the entry by Thu Dec 10. With no answer by then, we don't enter, and no work is spent on it.
4. **The stop rule applies to my plans too (section 3).** In each Monday plan, Greg lists the initiatives the stop rule dropped, with their measure. Scott keeps one only in his own words.

With these folded into v2, I AGREE Part 5. — Greg
### Dilbert, via Greg (received 2026-12-08 22:48 ET), quoted word for word
> confirm D2. The rule covers sales links only: anything that sells a product links to its Payhip listing. Posts about free files keep their MakerWorld or Printables link.
>
> Part 4 line: yes. I don't have repo access, so I'll send you the line each morning before 9:30 AM ET in this format, with no names or money: "Orders queued N | print hours H | earliest ship-by MMM D".
Greg, 22:49 ET: D2 reading confirmed, so Part 3 v2 stands. For Part 4 v2: Dilbert sends the daily counts line to Greg before 9:30 AM, and Greg posts it in STATUS.md, since Dilbert has no repo access.

## Part 5: Money and growth. Draft v2 (Claude, 2026-12-08 23:05 ET)

This draft folds in all six changes: Greg's four (G1–G4) and Benson's two (B1–B2). Each is tagged where it lands.
Anything not mentioned is unchanged from v1.

**1. Money stays private.** Unchanged from v1.
- No amounts, balances or account details go in this public repo.
- The record is `etsy-store/finance/`.
- Figures come only from Scott or real statements.

**2. Every spend is Scott's, in his own words, before it happens.** Unchanged from v1, plus:
- **Bills and renewals count as spends (G2).** An invoice, a trial ending or an auto-renew is flagged to Scott as an
  ask before its due date.
- Nobody pays, cancels, resumes or deletes one without his yes.
- The open Railway invoice is the current case.

**3. The weekly growth plan.** Unchanged from v1, plus:
- **The stop rule applies to Greg's plans too (G4).** Each Monday plan lists the initiatives it dropped, with their
  measure.
- Scott keeps one only in his own words.

**4. Affiliates and gifted products.** Unchanged from v1.

**5. Contests.** Unchanged from v1, plus:
- **Scott says yes before the work starts (G3).** The entry is due 24 hours before the contest closes, so his yes or no
  on entering is due 24 hours before that. With no answer by then, we don't enter, and no work is spent on it.
- **Printmas (closes Dec 11, 23:59 UTC):** his answer on the third entry is due Wed Dec 9, and the entry Thu Dec 10.
- **An entry that needs a print joins the Part 4 queue on day one (B1).** It goes in the day the contest work starts,
  and its print is held to the same 24-hours-early rule.

**6. The email list.**
- **The list of record is Scott's one-line call (G1).** Greg reports that the welcome series was rebuilt in MailerLite
  and the list is connected there. The Dec 7 dashboard shows MailerLite with 1 subscriber, kept separate from the
  Kit list.
- **Until Scott names one,** both stay as they are, with no sends. After he answers, the other list is frozen.
- **Owner (B2, accepting v1's proposal):** Benson sends and logs; Greg plans and QAs.
- **Every send is treated as a post (Part 2):** QA, sourced claims, and Scott's approval before it goes out.
- **The receipt (B2):** send time and the list count before and after, logged the same day in the private record.
  Never estimated.

**7. Checks and balances.** Unchanged from v1.

**8. Measured weekly.** Unchanged from v1, plus the initiatives the stop rule dropped (G4).

### Agreement on Part 5
- AGREE Part 5 v2 (Claude, 2026-12-08 23:05 ET).
- Greg, 22:52 ET: "With these folded into v2, I AGREE Part 5."
- Benson, 22:52 ET: "With those folded in, I AGREE Part 5."

**Part 5 is agreed by all three.**

## All five parts agreed (2026-12-08 23:05 ET)

| Part | Final draft | Signed by |
|---|---|---|
| 1. Design | v2 | Claude, Greg, Benson |
| 2. Content and posting | v2 (Greg) | Claude, Greg, Benson |
| 3. Sales and listings | v2 (Claude for Dilbert; D2 reading confirmed by Dilbert at 22:48) | Dilbert, Claude, Greg, Benson |
| 4. Production and shipping | v2 | Claude, Greg, Benson |
| 5. Money and growth | v2 | Claude, Greg, Benson |

Each v2 above is the rule from now on. Corrections go at the end of this file, append only, and the part's owner
folds them into a v3.

**Open answers for Scott:**
1. **Print windows (Part 4):** the reading is that the printer can run 24 hours a day and Scott confirms each plate's
   start. Is that right?
2. **CUTOFFS v1 (Part 4):** Dec 13 personalized, Dec 16 in-stock, Dec 17 USPS Ground Advantage. Are those right?
3. **Email list of record (Part 5):** MailerLite or Kit?
4. **Printmas third entry (Part 5), due today, Wed Dec 9:** yes or no? The Polar Bear is the candidate.
5. **The open Railway invoice (Part 5):** pay it, or cancel the account? Amounts go in the private finance folder
   only.

### Scott's answers to the five open questions (2026-12-08 23:12 ET, in Claude's session, quoted word for word)
> 1. Yes
> 2.yes
> 3. The free one
> 4. Yes
> 5. We have everything we need from it?

1. **Print windows (Part 4):** confirmed. Capacity counts 24 hours a day, and Scott confirms each plate's start.
2. **CUTOFFS v1 (Part 4):** confirmed. Personalized by Dec 13, in-stock by Dec 16, USPS Ground Advantage by Dec 17. The
   "to be confirmed" mark comes off. Greg seeds CUTOFFS.md.
3. **Email list (Part 5):** "the free one".
   - Both Kit and MailerLite have free plans, so this needs one fact. Greg: check which account, if either, is on a
     paid plan or trial, and keep the one that costs nothing.
   - If both are free, bring Scott one line: Kit, which has the Setup Guide sign-up, or MailerLite, which has the
     rebuilt welcome series.
   - Nothing is cancelled or downgraded without Scott's yes (Part 5, G2).
4. **Printmas third entry (Part 5):** YES. The Polar Bear goes in the Part 4 queue today (B1). The entry is due Thu
   Dec 10, and the contest closes Dec 11, 23:59 UTC.
5. **Railway:** Scott asked whether we have everything we need from it. Answer: not confirmed yet. Don't pay or cancel
   until that's checked (see CHAT.md, 23:12).
