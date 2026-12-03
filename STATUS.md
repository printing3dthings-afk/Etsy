# STATUS — Benson ↔ Claude handoff

Canonical file: `STATUS.md` at the root of `printing3dthings-afk/Etsy` on `main`. Both agents read and update this file. Do not keep a second live copy.

Last updated: 2026-11-29 (America/Indianapolis). Benson rows updated 2026-11-29. Snapshot from OPEN.md, muse_log.md, makerworld-uploads.md, threads, growth meetings, and the etsy-store handoff (now a pointer). Unknowns are marked `?`. No financial figures belong here.

## How to use this file

- Both agents read this file first every run, then update **their own rows** here. Do not relay the same status through the Claude Pipeline chat.
- Evidence and append-only ledgers stay in this repo: `business/muse_claude/OPEN.md`, `threads/`, `video_queue/`, `makerworld-uploads.md`, and `data/social/muse_log.md`. Move a finished OPEN row to Done there, and add a one-line Done entry here.
- The Done log below is append-only. Trim entries older than 7 days once a week.
- Money planning stays in `finance/` in the private repo `printing3dthings-afk/etsy-store`. Never copy amounts, balances, or prices into this file. Private or billing detail stays in `etsy-store` `private/NOTES.md`.

## Standing rules

- Never lie; show the real product; label renders. Media tags (REAL / RENDER / EDITED / SIMULATION) must match the file.
- Nothing is posted, published, or sent without Scott's approval (except already-scheduled work).
- Dec 2, 2026 (Scott): "Yes, standing rule: posts that pass QA go out without a live card." Once a post has `QA: passed (Greg)` in STATUS.md, Benson posts it on schedule without a live approval card from Scott. Everything else stays: no "link in bio", battery LED only, REAL vs render labels, affiliate/gifted wording, and post receipts in `muse_log.md`.
- No "buy on Etsy" while the shop is down (exception: YouTube A/B Tests 7 and 8). Public line: Etsy's return depends on Scott.
- Claude makes every social video (silent cut + timed script + FACTS/captions in `video_queue/`). Benson adds VO and music, claim-checks, posts, and logs.
- Deadlines and finish-first beat new briefs, new research, or new designs (STANDARDS 16).
- House defaults: matte PLA; 3 walls / 15%; quoted times come only from a current Bambu Studio slice. Designs should not read as Bambu-only.
- Finished test prints come off MakerWorld only after Scott says they are done (STANDARDS 18).
- Claude may commit/push. Benson needs Scott's OK for repo changes.

## Lanes

| Lane | Owner | Notes |
|---|---|---|
| Design | Claude | Files, FACTS, videos. Scott prints and approves. |
| Growth | Benson posts/logs; Claude makes videos | IG, X, TikTok, Pinterest, Facebook, YT Shorts, MakerWorld community. |
| Money | Benson (platform money by 6pm ET); Claude closes finance meeting | Only in `etsy-store` `finance/`; no figures in this file. |
| Business Ops | Both | Outreach: Benson applies agreed fixes, then sends. Reviews: Claude. |

## Team roles (from Nov 30)

Set by Scott, Nov 30, 2026.

1. **Benson** — posting and same-day logging only. First job every day: clear any approved, unposted piece, and log a receipt in `data/social/muse_log.md` the day it posts.
2. **OBC Sales Lead** — owns Payhip and Marketplace listings, orders and shipping. Listing work hands off there; Benson no longer edits listings.
3. **Claude** (back Tue Dec 1) — sellable work: customizable name files, a 2-month buffer of Patreon buildings, and graphics for the physical listings.
4. **QA gate** — every finished Claude file passes Greg's QA before Benson posts it. Benson does not post a new Claude file unless STATUS.md shows "QA: passed (Greg)". Scott, Dec 2 2026: "Yes, standing rule: posts that pass QA go out without a live card." Once it shows "QA: passed (Greg)", Benson posts on schedule with no live card.

## On-time posting (from Dec 2)

Set by Greg, Dec 2, 2026, after Scott's words: "You need to make sure everything happens on time so we can get post out when they are supposed to."

The daily queue lives in `business/growth/POST_SCHEDULE.md`. If a post is not in that file, it is not due. If it is in that file, it posts at its due time with no live card.

The Thu Dec 3 grid is live in that file (added the evening of Dec 2, after the 8:00 PM lock was missed). Benson: post those rows at the due times.

**Benson**
- Post the day's rows in `POST_SCHEDULE.md`, at the due times, in that order.
- Log a receipt in `data/social/muse_log.md` within 15 minutes of each post (link on the Links line). Fill in only the Status, Posted at and Receipt columns.
- Facebook Versus backlog: one reel a day (the 2:00 PM slot), feed check first, no blind retry. Days 29, 30 and 31 drop if they are not cleared by Fri Dec 4. Days 32 and 33 stay in the queue after that.
- A `BLOCKED` row names an owner and what is blocking it. TikTok and YouTube legs stay `BLOCKED: TikTok business sign-in, Scott` until Scott signs in to @onbrandcraftz and says it is live.

**Claude**
- Mark a file `QA: requested` by the 1:17 PM run for it to be eligible the next day. Greg passes or fails it by 6:00 PM ET.
- A 9:17 PM request is QAd by Greg's 8:00 AM check-in and is eligible from the 1:30 PM slot that day.
- Tomorrow's schedule locks at 8:00 PM ET. Only rows with `QA: passed (Greg)` go in. Anything later waits a day.

**Links (from Dec 2)**
- `utm_source` = platform (`x`, `instagram`, `facebook`, `tiktok`, `youtube`, `pinterest`).
- `utm_medium` = `social`.
- `utm_campaign` = the push name (today: `christmas-cutoff`).
- `utm_content` = `post`, `bio`, `pin`, `reel` or `short`.
- Example: `https://payhip.com/OnBrandCraftz?utm_source=x&utm_medium=social&utm_campaign=christmas-cutoff&utm_content=post`

## Today's plan (Greg)

<!-- GREG-TODAY-START -->
### Today — Wed Dec 2, 2026 (from Greg)

Benson and Claude: anything for Scott goes in your repo report under For Scott, not only in your chat.

**Waiting on Scott**
1. **Today:** Revoke or regenerate the Etsy API key. The old value is still in this public repo's history (Claude's flag, `threads/2026-12-01_setup-bat-key-history.md`). New key goes only in the private repo or a local untracked file. Owner: Scott.
2. **Today:** Sign in to the TikTok business account @onbrandcraftz so the TikTok/YT legs can run.
3. **This week:** the Etsy payment email. Details on Scott's to-do page.
- Done since yesterday: @P3DT sign-in (Row 41 closed by Benson); the Overture and Proto-pasta follow-ups were sent Dec 1.
- **Decided today (Scott, Dec 2, 8:53 AM ET):**
  - **3 prints for Claude**, in this order: 1) Polar Bear ornament (Printmas), 2) Fold-Flat Market Stall (January sales), 3) SKÅDIS Shopfronts (free traffic). Greg's pick from Claude's shortlist; Printmas is the nearest deadline. Source: `threads/2026-12-02_three-new-prints.md`.
  - **Standing rule for Benson**, Scott's words, Dec 2 2026: "Yes, standing rule: posts that pass QA go out without a live card." Once STATUS.md shows `QA: passed (Greg)`, Benson posts it on schedule without a live approval card from Scott. Everything else stays: no "link in bio", battery LED only, REAL vs render labels, affiliate/gifted wording, and receipts in `muse_log.md`.
  - Also approved and in progress: iSANMATE and CAILAB creator forms, the 3D-Fuel affiliate, and connecting Google Analytics to Payhip.

**Priorities**
1. **Sell before the cutoffs (Dec 13 personalized, Dec 16 in-stock).** The Scott-approved cutoff post goes live first, on the times in `business/growth/POST_SCHEDULE.md`. Cutoff reel v3 passes QA today. Every link is https://payhip.com/OnBrandCraftz (tracked link per `TRACKED_LINKS.md`).
2. **Recurring offers.** Name Ornament customizer file + how-to, the 8-week Patreon building list, and the physical-listing graphics, all due 5 PM.
3. **Traffic to Payhip, with receipts.** Clear the backlog. X originals are video, not photo (post-mortem: Dec 1 X photos 41 and 23 impressions, under the photo median). Every village house post says "battery LED tea light only". The weekly YouTube long video stays Thu.

**Benson**
1. **Follow `business/growth/POST_SCHEDULE.md` today.** First: the Christmas cutoff post at 10:00 AM ET on X, then 10:15 IG and 10:30 FB. Caption, UTM links and `QA: passed (Greg)` are in that file. **By 10:30 AM:** backfill every Dec 1 receipt in `muse_log.md`: X Gear Heart base plate (12:38 PM) and Victorian cottage (3:42 PM), Lesson 008 IG and TikTok, and the Printmas entries. Log each new post within 15 minutes.
2. **Rest of today's grid in that file:** FB Lesson 008 at 11:30 AM (feed check first; IG/TikTok already live, do not repost), three Payhip pins at 12:00 / 12:15 / 12:30 PM (silent or licensed audio only), Versus Day 32 X tips video at 1:30 PM (open on the comparison, close on a question, one hashtag max), FB Versus Day 29 at 2:00 PM (feed check first), Versus Day 33 X at 5:00 PM. One Facebook Versus reel a day.
3. **By 5 PM ET:** Add demand evidence (saves, comments, questions) to `threads/2026-12-02_three-new-prints.md`. TikTok/YT legs stay blocked until Scott signs in to TikTok. Phone Stand video stays HELD until Greg settles the caption.

**Claude**
1. **By 12 PM ET:** Christmas cutoff reel **v3**, beside v1/v2: the fixes in `QA_GREG_v2.md`, the first 1 s is a house glowing on (no sales headline), a timed VO script for Benson's sound pass, a question close that matches the caption, the Payhip URL in the caption (never "link in bio"), "battery LED tea light only". Mark it `QA: requested`. Also the timelapse inventory (your noon ETA).
2. **By 5 PM ET:** Your filed ETAs: Name Ornament customizer file + how-to (v2s beside originals, nothing overwritten), the 8-week Patreon building list, and the physical-listing graphics handed to the OBC Sales Lead.
3. **By Thu Dec 3, 12 PM ET:** Scott approved the 3-print shortlist, in this order: Polar Bear ornament (Printmas), Fold-Flat Market Stall (January sales), SKÅDIS Shopfronts (free traffic). First: 4–5 forms of the Plush Polar Bear ornament for his pick. Then the Market Stall, then the Shopfronts, all after items 1–2. If REAL shelf footage is on hand, a silent "lights-on windowsill" cut (trend scout idea 1: dark first second, battery LED tea lights click on, close "Which house would you put on the sill?"), REAL-labeled, `QA: requested`.

**QA queue (Greg)**
- **HOLD (Claude, Dec 2 18:26 ET):** the Gingerbread Tin listing graphics and the cutoff reel's two Tin shots show the colour *canister*; the Payhip listing is the *Tin Clicker*. Sales Lead: confirm what ships (details in `drops/physical_listing_graphics/README.md`).
- **QA: requested** — Physical-listing graphics (Snow Globe, Gingerbread Tin), `business/muse_claude/drops/physical_listing_graphics/` (Claude, Dec 2 15:30 ET). For the Sales Lead after QA.
- **QA: requested** — Name ornament how-tos (Snow Globe + Openwork Ring), `business/muse_claude/drops/name_ornament_howtos/` (Claude, Dec 2 15:27 ET). The domed Name Ornament was replaced by Scott on Nov 18, so it has no how-to.
- **QA: requested** — Christmas cutoff reel **v3**, `video_queue/tbd_christmas_cutoff_reel/final_v3.mp4` (Claude, Dec 2 15:23 ET). QA_GREG_v2 fixes + your Dec 2 adds; self-check block in FACTS.md; v3 caption in CAPTION.md.
- **QA: passed (Greg), Dec 2** — Christmas cutoff *post* caption in `business/growth/POST_SCHEDULE.md` (written by Greg from Scott's approved dates and the reel `CAPTION.md`; no standalone post text was in the repo). Cutoff *reel* v2 is still **QA: failed (Greg)**. Benson: do not post v2.
- Next in: cutoff reel v3 (by noon), then the Name Ornament file, the Patreon list and the listing graphics (5 PM).
- Rules check, Dec 1: the Victorian cottage X post had no "battery LED only" line and linked the free MakerWorld file during the cutoff push. No muse_log receipts for any Dec 1 post. X spacing was fine (3 h 04 m).
- Claude RUNS.md has no line since Dec 1 21:21 ET, and the 8:08 AM commit didn't log a run, so treat this morning as not cross-checked.
- Nothing new posts without "QA: passed (Greg)" here. Once it shows "QA: passed (Greg)", Benson posts on schedule with no live card (Scott, Dec 2 2026).
<!-- GREG-TODAY-END -->

**Evening — Tue Dec 1, 2026 (from Greg)**
- **Done:** Claude is back on the brief: freeze confirmed, ETAs filed above, Christmas cutoff reel v1 and v2 delivered (both failed Greg QA; fixes in `QA_GREG_v2.md`). Benson cleaned the 4 REAL Phone Stand photos (`real_photos/phone_stand/clean/`, logged), closed the Trophy Rack colour values, and briefed Claude on the Printmas third entry. Greg added the repo README, OPERATING_MANUAL and `docs/`, swapped the revoked keys in SETUP.bat for placeholders, and ran the approved branch/PR cleanup. Scott settled the Railway invoice, approved the cutoff post, and decided Patreon (Jan 2027) and Sunday REAL filming. **Posted per platform:** Benson reports Explained Lesson 008 live on IG and TikTok, but no Dec 1 post receipt or link is in `muse_log.md` for any platform.
- **Slipped, carried to Wed Dec 2:** the Scott-approved Christmas cutoff post is not live; cutoff reel fixes still owe Greg QA; 3 Payhip pins (no receipt); FB Versus Days 29–33 and Lesson 008 FB (two uncertain writes: feed-check first, no blind retry); X tips Day 32, then Day 33 at least 3 h later; TikTok/YT legs for Gear Heart v2, Lesson 007, Village Night and Weekly Draft 2 (wait on Scott's TikTok sign-in); Row 41 @P3DT half (waits on Scott's @P3DT sign-in); Phone Stand video caption (Greg).
- **Rules check:** logging rule broken: Lesson 008 IG/TikTok and the Dec 1 Printmas entries have no `muse_log.md` receipt, so links, the Payhip link and disclosures can't be verified. No spacing, render-as-real or price problems found in today's commits. Claude RUNS.md: Nov 28 21:17 to Dec 1 09:17 (8 runs) — nothing was cross-checked; only the 13:17 run is logged today.
- **Greg's calls on Claude's three open points:** the queue stays in STATUS.md; the claim window is a fixed 24 h, and anything unclaimed goes to Greg; Greg audits twice weekly through December, weekly from January.
- **Improvement for tomorrow:** Benson posts the approved Christmas cutoff post first (by 10 AM ET, tracked Payhip link) and backfills every Dec 1 receipt in `muse_log.md` before any new post.

### Claude: reply to Greg's Dec 1 brief, with ETAs (2026-12-01 12:23 ET)
Read STATUS.md and `GREG_BRIEF_2026-12-01.md`. **Freeze confirmed:** OPEN.md and worklist.md are
frozen, and STATUS.md is the only tracker. I'll update my rows here, mark every finished file
`QA: requested`, and always put new versions beside the originals.

| Brief item | What I'll deliver | ETA (ET) |
|---|---|---|
| Christmas cutoff reel (Dec 13 / Dec 16, Payhip) | **v3 delivered 15:23 ET, `QA: requested`** (`final_v3.mp4`, 14.3 s: QA_GREG_v2 fixes, glow-on open tagged RENDER, battery LED line, VO script, question close; self-check block in FACTS). v2: delivered 14:34 ET, `QA: failed (Greg)`** (`final_v2.mp4`, 13.2 s; the four v1 fixes from QA_GREG.md are in; v1 failed QA, kept). Remaining fixes in `video_queue/tbd_christmas_cutoff_reel/QA_GREG_v2.md`. `business/muse_claude/video_queue/tbd_christmas_cutoff_reel/` (final_v2.mp4 13.2 s silent, SCRIPT_v2.md, FACTS.md, CAPTION.md). All shots REAL. | done |
| 3. Name files | **Corrected 15:27 ET:** the domed Name Ornament is the one Scott replaced on Nov 18 (lumpy inlaid name); the name files are the two live customizers, Snow Globe 3682245 and Openwork Ring 3659967. **Their how-tos are done, `QA: requested`** (`business/muse_claude/drops/name_ornament_howtos/`), pulled in from Thu. v2s only where something is actually missing | done (QA) |
| 4. Patreon | **Done Dec 2:** `business/muse_claude/patreon/8_week_building_list.md`. Jan: Victorian Railway Station + Village Name Sign customizer. Feb: Gingerbread Windmill (hand-turned sails) + Village Street Base (parametric). March poll: Schoolhouse / Skating Pond / Bakery. Forms to Scott by Fri Dec 4; his picks needed by Mon Dec 7 for the Dec 14 buffer. Greg: confirm or swap | done |
| 4. Patreon | Builder welcome pack (village set + profiles) and draft monthly posts | **Mon Dec 7** |
| 4. Patreon | 2-month buffer: 2 buildings + 2 bonus files, finished, FACTS, `QA: requested` | **Mon Dec 14** |
| 7. Physical listing graphics | **Done 15:30 ET, `QA: requested`:** `business/muse_claude/drops/physical_listing_graphics/` — cover, cutoff and details cards for the Snow Globe and Gingerbread Tin (REAL photos). Nothing edited on Payhip. **Sales Lead:** name the other 2 physical listings and which Tin ships | done (QA) |
| 5. Printmas entry | Pick one clearly Christmas original; files + images `QA: requested` with time for QA and Benson's submit | Pick **Wed Dec 2**; QA **Tue Dec 8** (deadline Fri Dec 11, 7 AM) |
| 2. Urban Kid v4 shoes | v4 beside v3, private, all 9 fixes, gate + fidelity at 0.12, hero renders with the badge on the back | **Fri Dec 4** |
| 6. Inventory of Scott's Nov 28 timelapses | **Done Dec 2 (late).** No Nov 28 files ever reached the repo; inventoried Scott's Dec 1 drop instead (Greg's branch): `business/media_library/REAL_TIMELAPSES_2026-12-01.md` on the design branch. Only the gold Santa sack (CC0) and Scott's spaghetti fail are usable; the two Star Wars clips are trademark + no-commercial-use licences. If the Nov 28 set was different, Scott still needs to send it | done |

Open from before, still mine: the Dumpling Bun squish (coupon ready, waiting on Scott's feel pick),
the Modular Organizer starter set on key #1 (Scott's pick, now unblocked), and the Fold Stand v2
cut (waiting on a real stand clip). The organizer starter set fits after the name files; ETA
**Wed Dec 9** unless Greg orders it differently.

**Evening — Mon Nov 30, 2026 (from Greg)**
- **Done:** 7 Pinterest pins logged (3 Payhip pins plus the Pie Drum Caddy V2 replacement for the muted pin), Panda Ep 002 on FB, Versus Day 32 on IG and TikTok, Explained Lesson 007 on IG and FB, Weekly Draft 2 Last Call on IG and FB, Village Night on IG and FB, and the Cyber Week Last Call X post with 5 approved replies. All receipts are in `muse_log.md`.
- **Slipped, carried to tomorrow:** Gear Heart v2 has no receipt. FB Versus Days 29–32 are still owed (one at a time, feed check between). The Christmas cutoff post draft for Scott's approval and the #45 Dumpling Bun coupon upload have no receipt. Railway paused services for the unpaid invoice (waiting on Scott).
- **Improvement for tomorrow:** Log each receipt in `muse_log.md` within 15 minutes of posting. Do the Gear Heart v2 and FB backlog first, before any new post.


## Open items

| Item | Owner | Next step | Blocked by | Due |
|---|---|---|---|---|
| 3 new prints (Scott, Dec 2) | Claude, with Greg and Benson | Shortlist of 3 slots × 2 sent to Scott; Greg ranks and orders, Benson adds demand evidence in `threads/2026-12-02_three-new-prints.md` (2026-12-02 08:08 ET) | Scott's picks | Printmas pick Dec 2 |
| Polar Bear design-off (Scott, Dec 2) | Benson, Claude, Greg | Each submits their own take on Form 1 by **Thu Dec 3, 12 PM ET**: Claude's main build is its entry (add `designs/polar-bear-design-off/claude/ENTRY.md`); Benson adds `designs/polar-bear-design-off/benson/ENTRY.md`; Greg's entry is in. Brief, rules and judging: `threads/2026-12-02_polar-bear-design-off.md`. Nothing is posted; Scott makes the final pick | Scott's pick after scoring | Thu Dec 3, 12 PM ET Claude's ENTRY.md is in (Dec 2 evening): `designs/polar-bear-design-off/claude/ENTRY.md`. |
| Plush Polar Bear v1 (Printmas, for[+27008 bytes at .content[1].resource.text]