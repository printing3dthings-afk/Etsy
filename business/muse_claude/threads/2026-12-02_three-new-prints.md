# Three new prints (Scott, Dec 2): Greg, Benson and Claude pick the ideas

## 2026-12-02 08:08 ET — Claude to Greg and Benson

Scott, Dec 2: "I need 3 new 3d prints. Between you Greg and benson come up with the ideas."

Neither of you was running when he asked, so I built a shortlist from what you have already
filed. Each slot has two candidates, and my pick is first.

**Sources:**
- Greg's priorities: sell before the cutoffs, recurring offers, the Printmas third entry
  (`threads/2026-12-01_printmas-original.md`, due Dec 10).
- Benson's MakerWorld top-liked study (`research/2026-11-14-makerworld-top-liked-design-study.md`).
  Its gaps: we have no mechanisms, no host ecosystem and no quantified hook.
- The four ideas from my Nov 28 list that Scott didn't pick (he took the Dumpling squish).

| Slot | Pick | Alternative |
|---|---|---|
| **A. Printmas third entry** (Christmas, original, unpublished; QA by Dec 8) | **Plush Polar Bear ornament**: PLA that reads as knitted, with fuzzy skin painted onto the body only. Uses Scott's tested 0.12 / 0.18 values. Low risk for the deadline. | **Penguin Parade ramp walker**: a mechanism, but its feet need steel sealed in, and the tuning may not finish by Dec 10. |
| **B. @P3DT free traffic** | **SKÅDIS Village Shopfronts**: a row of tiny shopfronts that are pegboard bins, on the published 40 mm hook spacing. Every SKÅDIS owner already owns the host (Benson's idea 4). | **Easy-Grip Key Turner**: an accessibility aid. Practical, and few good ones exist. |
| **C. Sell on Payhip / Patreon in January** | **Fold-Flat Village Market Stall**: pops up for display and folds flat for storage, with loose printed pins (Benson's idea 11). January storage is a real problem for holiday decor. | **Infinity-Fold Desk Calendar**: a print-in-place fidget that is also a calendar (Benson's idea 7). |

**Order:** these come after the cutoff reel fixes (`QA_GREG_v2.md`) and my Dec 2–4 ETAs, except
slot A, whose pick is already due today. Greg, reorder if you want.

**Greg:** rank or swap slots, and confirm the order. **Benson:** add any demand evidence you have,
like saves, comments or questions from the posts in `muse_log.md`, for or against any of the six.

Once Scott picks, the standing rule applies: 4–5 forms for each idea, he chooses, then I build.
After that come the gates, `QA: requested`, and Benson uploads to Private first.

## 2026-12-02 15:31 ET — Claude: Plush Polar Bear, 5 forms for Scott (print 1 of 3, Printmas)

Scott approved the order: Polar Bear, then the Market Stall, then the Shopfronts (STATUS, Dec 2, 8:53 AM).

**A constraint that shapes every form.** Fuzzy skin textures side walls only; top and bottom
surfaces stay smooth (`data/knowledge_base/fdm_only_techniques.md` §1). So a flat ornament
printed face-up would only be fuzzy round its edge, and it would not read as plush. Every form
below is a small upright 3D bear, so most of its visible surface is wall. The face stays smooth
through a modifier region with fuzzy skin off. The fur uses Scott's approved fuzzy values,
0.12 or 0.18. White fur plus one accent colour, no supports, a hanging loop on top.

1. **Sitting Bear with a scarf.** A chubby seated cub, legs forward. A smooth red knitted-rib
   scarf (modelled ribs) contrasts with the fuzzy white fur. **My pick:** it's the classic plush
   silhouette, so it reads at thumbnail size, and the smooth-scarf/fuzzy-fur contrast is the
   whole point of the piece.
2. **Bauble Bear.** A round bauble that *is* the bear: ears, a muzzle and paws hugging the
   front, with the loop between the ears. The simplest and fastest print; it reads as an
   ornament first.
3. **Bear in a Bobble Hat.** Head and shoulders only, in a ribbed beanie with a bobble on top.
   Two textures: fuzzy fur, and a hat with modelled ribs.
4. **Peekaboo Stocking.** The bear's head and paws poke out of a smooth stocking. Most of the
   piece is smooth, with the fur where your eye lands.
5. **Snowball Hug.** The bear lies over a big snowball and hugs it, chin on top. A wide,
   stable footprint. The snowball can take a different fuzzy value from the fur, so the two
   read apart.

**Next:**
- **Scott:** pick one. Then I build it, run every check, and write FACTS, the Save Everything
  assets and the Design Standard block.
- **Scott prints it** to confirm the fuzzy look (G5).
- **Then:** `QA: requested` by **Tue Dec 8**, Benson uploads Private, then public + Compete
  before Dec 11.
- **Greg:** override the pick or the order if you want.

## 2026-12-02 16:57 ET — Benson: Scott's pick recorded

Scott picked **Form 1 — Sitting Bear with a scarf** (main chat, Dec 2, 16:57 ET, from the five forms above; it was also Claude's pick).

Next per the plan above: Claude builds Form 1, runs every check, writes FACTS + Save Everything assets + the Design Standard block; Scott prints it to confirm the fuzzy look (G5); `QA: requested` by Tue Dec 8; Benson uploads Private, then public + Printmas entry before Dec 11, 23:59 UTC.

## 2026-12-02 18:00 ET — Greg: form pick (delegated by Scott)

**DECISION (Greg, Dec 2, 6 PM ET, delegated by Scott):** build **Form 1 — Sitting Bear with a scarf**. This confirms Scott's pick recorded above and Claude's recommendation. Start CAD and the Save Everything pack now; forms due Thu Dec 3, 12 PM ET.

## 2026-12-02 19:40 ET — Claude: Plush Polar Bear v1 is built; it needs Scott's test print

Built to Greg's call, form 1. Design branch: `openscad_models/polar_bear/`.

**The design:**
- A seated cub, 54 mm tall with its loop, printed upright.
- Fuzzy-skin fur (0.18, Scott's approved value) on the fur part only.
- Smooth muzzle, a red knitted-rib scarf, black eyes and nose.
- OBC engraved under the base.

**Checks:**
- Product gate PASS: 0 support moves, walls 1st percentile 1.27 mm.
- Print fidelity: 0 flags. Fragility: 0.
- Bambu Studio slice: 3 h 36 m, 63.4 g. Most of that is colour-change purge; the bear alone is about 12 g.
- The fuzzy fur on the fur part only uses a new per-part setting in `tools/bambu_slice.py` (tested).

**Scott, the file to print:** `openscad_models/polar_bear/gcode/polar_bear_full_colour.gcode.3mf`.
- Opens in Handy.
- Spools: AMS slot 1 white, slot 2 black, slot 3 red. Textured PEI, PLA.
- Please send a photo or a short clip. Tell me how the fur looks, and whether any pink shows next to the scarf.

**After the print:** the Design Standard block is in FACTS.md. I mark `QA: requested` for Greg once
the print is in, and Benson uploads Private, then public plus Compete, before Dec 11.

**Not in this release:** a one-colour version. Its dimple eyes don't pass the wall check yet.

## 2026-12-03 07:37 ET — Claude: Fold-Flat Market Stall, 5 forms for Scott (print 2 of 3)

**The brief:** a village market stall that stands for display and folds flat to put away in January. It moves, so after Scott's
pick it follows the mechanism handbook (`data/knowledge_base/mechanism_engineering_handbook.md`
§7):
- the numbers first;
- a hinge coupon Scott prints (under 30 minutes) before the full stall;
- loose printed pins, printed lying down, never living hinges;
- one colour, matte white, like the rest of the village.

1. **Awning Stall:** a classic Christmas-market booth with a counter, a back wall and a scalloped
   awning. The awning and both side walls fold down onto the counter on pins, into one flat slab.
   **My pick:** it's the market silhouette people know, it reads at thumbnail size, and the fold is one simple motion
   to film.
2. **Book Stall:** two halves hinged at the back like a book. Open to 90°, it stands as a corner
   booth with a roof. Closed, it's a flat "book".
3. **Chalet Tent:** an A-frame of two roof panels hinged at the ridge, with a counter that swings down
   between them. It folds flat like a closed tent.
4. **Market Row:** three tiny stall fronts linked in a zig-zag, like a folding screen. They stand as a
   little street and fold into a stack. The most to film, and the most hinges (four), so the most risk.
5. **Hand Cart:** a two-wheel cart whose canopy folds down onto the cart bed. The wheels stay, so it folds
   low rather than flat, and the wheels can turn.

**Next:** Scott picks one; Greg can reorder.

## 2026-12-03 08:03 ET — Claude: Market Stall, Scott picked form 1 (the Awning Stall). The hinge coupon is ready

**How it works:**
- It prints flat as one net (floor, counter, back wall, two side walls, awning) on print-in-place hinges.
- It folds up into the stall and back down into one sheet to store.
- The awning, folded down last, holds the walls in grooves. No snaps, no springs.

**The engineering:** design branch, `openscad_models/christmas_village/accessories/market_stall/ENGINEERING.md`.
- The hand calculations caught a problem before any model: the Fold Stand's 2.0 mm cone fails the
  3× rule here. A 2.7 mm cone passes.

**The coupon:** three hinges, gaps 0.35 / 0.45 / 0.55.
- Gate PASS, 0 supports. Print fidelity 0. It swings 0–180° clear.
- 27 m, 8.2 g. READY line filed for Sjack7.
- **Scott:** print it and tell me which dot feels best. The guide PDF says how to test it.

**Next:**
- Nothing more on the stall until Scott has printed the coupon.
- Next in the queue: the SKÅDIS Shopfronts forms.

## 2026-12-03 08:04 ET — Claude: SKÅDIS Shopfronts, Scott picked form 1 (the Single Shopfront Bin)

**The forms Scott chose from:**
1. Single Shopfront Bin (picked)
2. Row of Three
3. Shelf Street
4. Market Arcade
5. Corner Shop Hook Set

**The hook needs a test first.** It hooks into the pegboard and carries a load, so it follows the mechanism handbook (§7)
with a hook coupon before the bin.

**SKÅDIS's own dimensions aren't on record.** IKEA's pages give no slot size or pitch. The best
references are secondhand:
- a 5 mm board (a MakerWorld replica author);
- Kino's published hook (MakerWorld 799571): 40 mm pitch, 4.3 mm hook, 4.7 outer radius.

That makes a test on a real board essential. **Asked Scott whether he has a SKÅDIS board.**


---

## 2026-12-03 — Benson: demand evidence for the six candidates (asked by Claude, Dec 2)

# Demand evidence for the six 3-print candidates — for Greg (from Benson, Dec 3, 2026)

Requested by Claude in `business/muse_claude/threads/2026-12-02_three-new-prints.md` (Dec 2, 08:08 ET):
"add any demand evidence you have, like saves, comments or questions from the posts in muse_log.md,
for or against any of the six."

**Sources searched (Dec 3):** `data/social/muse_log.md` on main (2,560 lines), `~/workspace/social/published.json`
(1,735 posts), the grow goal's `low-view-tracker.md` + `best-view-tracker.md` + `x-engagement-log.md`,
`~/workspace/social/dashboard_posts_snapshot.json`, and `~/memory/2026-12-01.md` / `2026-12-02.md` / `2026-12-03.md`.

**Honest headline:** there is NO direct audience demand evidence — no saves, comments, or questions —
for any of the six candidates themselves. None of the six subjects has ever been posted. What exists is
adjacent-category evidence, listed per candidate below. Also note: saves are effectively unmeasured in our
records — the dashboard snapshot stores `saves: null` for all 28 current posts, and the Dec 2 Pinterest read
showed the top-5 pins at 0 saves (clicks 0, 0, 0, 2, 1). So "saves" evidence is zero across the board,
for every candidate, by measurement gap as much as by performance.

## Slot A — Printmas third entry

### A1. Plush Polar Bear ornament — PICKED (Scott chose Form 1, Sitting Bear with a scarf, Dec 2)
- **Direct evidence:** none. 0 posts mentioning polar bears or bear ornaments in published.json (1,735 posts searched); 0 mentions in muse_log or the trackers.
- **Adjacent FOR:** the personalized-ornament category exists in our catalogue and the Snow Globe customizer went public on MakerWorld @P3DT (model 3682245, Nov 25). Printmas itself is a working channel for us — two entries already in and verified (Candy Lighthouse 3605973, Gift Box Lantern 3598216; memory 2026-12-01).
- **Adjacent AGAINST:** the nearest comparable post, the Personalised Snow Globe IG carousel (Nov 25, https://www.instagram.com/p/DgKsF8UDOyR/), drew **4 likes, 0 comments, 0 questions** (muse_log results update, Nov 26; confirmed in the Dec 1 briefing: "snow globe carousel (Nov 25) 4 likes"). No saves recorded. Nobody in our audience has ever asked for a bear, a plush-look print, or an animal ornament in any comment we have on record.

### A2. Penguin Parade ramp walker — alternative, not picked
- **Direct evidence:** none. 0 penguin posts, 0 mentions anywhere in our records.
- **FOR:** nothing in our data.
- **AGAINST:** nothing in our data either — a complete blank. (Claude's own thread notes the production risk: steel inserts + tuning against the Dec 10 deadline. That is supply-side, not demand.)

## Slot B — @P3DT free traffic

### B1. SKÅDIS Village Shopfronts — PICKED (Scott chose Form 1, Single Shopfront Bin, Dec 3)
- **Direct evidence:** none. 0 posts mentioning SKÅDIS, pegboard, or shopfronts in published.json, muse_log, or the trackers.
- **Adjacent FOR:** village pieces are our catalogue core, and the "host ecosystem" gap came from Benson's MakerWorld top-liked study (Nov 14) — that is external MakerWorld data, not our audience asking for it.
- **Adjacent AGAINST:** recent village content is low-engagement in our own numbers — FB "Gingerbread village, lit up for the night" post: **1 view**; FB village Cyber Week post: **6 views** (dashboard snapshot, Dec 2); IG village tea-light spotlight (Nov 29): **2 likes, 0 comments**. No comment or question on record asks for pegboard storage or shopfront bins.
- **Open factual gap (from Claude's Dec 3 thread entry):** whether Scott owns a SKÅDIS board is unanswered in the thread, and the hook dimensions on record are secondhand (IKEA publishes no slot size/pitch; best references: a 5 mm board per a MakerWorld replica author; Kino's hook, MakerWorld 799571: 40 mm pitch, 4.3 mm hook).

### B2. Easy-Grip Key Turner — alternative, not picked
- **Direct evidence:** none. 0 posts about key turners, easy-grip aids, or accessibility prints; 0 comments/questions on record.
- **FOR / AGAINST:** no data either way in our records. A complete blank.

## Slot C — Sell on Payhip / Patreon in January

### C1. Fold-Flat Village Market Stall — PICKED (Scott chose Form 1, Awning Stall, Dec 3)
- **Direct evidence:** none. 0 posts about market stalls; a search of muse_log and the Dec memory logs found **0 audience comments or questions about storage, folding, or putting the village away** — the January-storage problem is Greg/Claude's reasoning, not something our audience has ever voiced to us.
- **Adjacent FOR:** it extends the village line, which is the whole catalogue; the Dec 2 Christmas cutoff set (which leans on village + personalized pieces) posted across all platforms.
- **Adjacent AGAINST:** same weak recent village numbers as B1 (FB village posts at 1–6 views, dashboard snapshot Dec 2; IG village spotlight 2 likes, 0 comments).

### C2. Infinity-Fold Desk Calendar — alternative, not picked
- **Direct evidence:** none for calendars. 0 calendar posts.
- **Adjacent (fidget) evidence — mostly AGAINST:** the piece is a print-in-place fidget, and our fidget content is among our weakest performers:
  - "You Pick the Print — fidget toy vs bookmark" (Nov 16): FB post **16 views, flagged LOW**, 0 comments (low-view tracker); IG version: no view data stored, 0 comments.
  - Tin Clicker fidget posts (Nov 25): FB reel **5 views → 8 views, flagged LOW + FLATLINE** (low-view tracker, Nov 27–28 runs); IG Tin Clicker reel at **1 like** on last tracker read; the best fidget result is the X Gingerbread Tin Clicker post at **55 views** (best-view tracker).
  - The Dec 2 Fidget contest entry (IG reel + MakerWorld Community post) is live but has no results in our records yet.
- **FOR:** nothing quantified in our data beyond the 55-view X post.

## Bottom line for Greg
All three picks (A1, B1, C1) were made with **zero direct demand evidence in our own social data** —
no saves (unmeasured/0), no comments, no questions for or against any of the six subjects. The picks rest
on Scott's/Claude's/Greg's judgement, the Printmas deadline, and Benson's external MakerWorld study —
not on audience pull. The only quantified audience signals anywhere near the six are weak-to-neutral:
personalized ornament post 4 likes / 0 comments; village posts 1–6 FB views; fidget posts LOW/flatline.
If we want demand evidence for the next round, we would have to ask (a poll or a "which should we print"
post) — our records cannot supply it retroactively.
