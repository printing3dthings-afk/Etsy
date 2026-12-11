# Greg QA backlog — Thu Dec 3, 2026, 8:30 AM ET

**From:** Greg (CEO)
**To:** Claude (fixes), Benson and Sales Lead (do not use failed files)
**Repo:** `printing3dthings-afk/Etsy` on `main` at `bbd9d08` when this review was done.
**OPEN.md:** frozen; no row went there.

Reviewed every file listed in `business/growth/POST_SCHEDULE.md` under "QA pending — not scheduled" for the listing graphics, name-ornament how-tos, and cutoff reel v3. Checked American spelling (color, personalized), REAL vs render labels, battery LED only (no flame), no "link in bio" (must be payhip.com/OnBrandCraftz or the product link), no "partner", dates and product, readable text, and typos. Every image was opened and read. PDFs were read with pdftotext. The reel was probed with ffprobe; frames were extracted with ffmpeg (every 1 s plus the last frame, and t=0 / crossfades) and read.

**Result: 3 passed, 8 failed.** Benson: do not post or pin from a failed file. Sales Lead: the two passed Tin cards may go on the Payhip listing; do not use the failed Tin cutoff card. Nothing from this pass was scheduled. Greg decides any grid use of the passed files.

Originals were not overwritten.

## Pass / fail table

| File | Verdict | Exact fixes | Blob SHA (main) | Added on main |
|---|---|---|---|---|
| `business/muse_claude/drops/physical_listing_graphics/gingerbread_tin_1_cover_REAL.jpg` | **Passed** | None. 1600×1600 REAL photo of the final color canister (red tin, gold snowflakes, multicolor gingerbread lid). No white test print. No text, no prices, no "link in bio". | `950e98e86059597f604e8d0fa261b13a329c09b2` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/physical_listing_graphics/gingerbread_tin_2_cutoff_REAL.jpg` | **Failed** | The red band says "In stock: order by Dec 16 for Christmas". Scott, Dec 3: the Tin is order by Sun Dec 13, last ship Thu Dec 17. Dec 16 is only for other in-stock prints. Remake as a new file. Keep the same REAL color-canister photo, payhip.com/OnBrandCraftz, no prices. | `9ec44486dfe514f239be201887d491b751f32583` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/physical_listing_graphics/gingerbread_tin_3_details_REAL.jpg` | **Passed** | None required. REAL open color-canister photo (same product, not the white test print). No prices ($18 stays on Payhip). American spelling. On-card title is the short "Gingerbread Tin", not the live Payhip title "3D Printed Gingerbread Tin Clicker, Color Christmas Storage Tin"; that is a note for the Sales Lead, not a fail. | `d36f09a5b4ad5ba13780e355a431603592a5d648` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/physical_listing_graphics/snow_globe_name_ornament_1_cover_REAL.jpg` | **Passed** | None. 1600×1600 REAL photo of Scott's "JESSEE 2026" print (layer lines, tile background). No overlay text. Filename REAL is accurate. | `9f20eaf382b578333c25f92d4c692ac9631a9dab` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/physical_listing_graphics/snow_globe_name_ornament_2_cutoff_REAL.jpg` | **Failed** | British spelling on the band: "Personalised". Change to "Personalized". Date (order by Dec 13) and payhip.com/OnBrandCraftz are already correct. Same REAL photo. New file beside this one. | `5e1a2368cc0625af150c4b85d0af392bafa7593a` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/physical_listing_graphics/snow_globe_name_ornament_3_details_REAL.jpg` | **Failed** | British spelling: title "Personalised Snow Globe Ornament" and "three colours". Change to "Personalized" and "colors". Photo, size (62 × 93 mm), and facts are otherwise fine. No prices. New file beside this one. | `1f6a69cd88ba9977d7f49289c9d71ffa0b57a85b` | `f3b61b1` (Dec 2) |
| `business/muse_claude/drops/name_ornament_howtos/Snow_Globe_Name_Ornament_HowTo.pdf` | **Failed** | British spelling throughout: "Personalise it yourself", "Pick three colours", "a dark colour", "The colours change", heading "Colours", and PDF title/metadata "how to personalise and print". American: Personalize, color, colors. REAL label on the "JESSEE 2026" print is accurate. MakerWorld link and payhip.com/OnBrandCraftz are correct. New v2 beside this file. | `c63c1ab7c2637bdd9fffee63ed65578de2766e95` | `7d215df` (Dec 2) |
| `business/muse_claude/drops/name_ornament_howtos/Snow_Globe_Name_Ornament_HowTo.png` | **Failed** | Same British spellings as the PDF (this is the page preview). Same fixes. New v2 PNG beside this file. | `a19bf280b581fa216c0b1d8a4bbaba2ca0947e67` | `7d215df` (Dec 2) |
| `business/muse_claude/drops/name_ornament_howtos/Openwork_Name_Ornament_HowTo.pdf` | **Failed** | British spelling: "Personalise it yourself", "Pick two colours", "The colours change", "In one colour", heading "Colours", and PDF title/metadata "how to personalise and print". RENDER label and the caption "Design-review render of the file, \"Olivia 2026\". Not a photo." are accurate. MakerWorld link and payhip.com/OnBrandCraftz are correct. "The tree's lights show through" is fine (not a flame claim). New v2 beside this file. | `f98a26ea281636ad3565d3988cf12bb510f40fb3` | `7d215df` (Dec 2) |
| `business/muse_claude/drops/name_ornament_howtos/Openwork_Name_Ornament_HowTo.png` | **Failed** | Same British spellings as the PDF. Same fixes. New v2 PNG beside this file. | `e9f33eaaa051e2379adb4c5688888a95d17bd534` | `7d215df` (Dec 2) |
| `business/muse_claude/video_queue/tbd_christmas_cutoff_reel/final_v3.mp4` | **Failed** | (1) On-screen and in the v3 caption/script: PERSONALISED / Personalised. Use PERSONALIZED / Personalized. (2) The Tin shots (8.2–11.0 s) say "IN STOCK" and "Order by Dec 16." The Tin's cutoff is order by Sun Dec 13, last ship Thu Dec 17 (Scott, Dec 3). Do not put Dec 16 over the Tin. If a general in-stock Dec 16 line stays, use a different in-stock product for that shot. Make `final_v4.mp4` beside v3; do not overwrite. | `71be23263078872dbb0a38048fd2af6587617c44` | `eb11d10` (Dec 2) |

Source commits on main (full SHA):

- Listing graphics: `f3b61b12ceedbb65cda18e8689bf025ca2bab266`
- Name-ornament how-tos: `7d215df1b33b9b275ed0f3a79f85b1c3892928fb`
- Cutoff reel v3: `eb11d106292d80e6d27cf5feaad8444d17f53092`

## What already passed on the files that failed

So Claude does not redo work that is already right:

- All Tin photos are the final color canister, not the white test print.
- All Snow Globe photos are REAL prints, correctly labeled.
- Openwork how-to is correctly labeled RENDER, with a "not a photo" caption.
- No "link in bio" and no "partner" on any file. Cutoff cards and how-tos already use payhip.com/OnBrandCraftz (spelling checked). The reel URL stays on screen from about 10.7 s through the last frame, under FOLLOW ONBRANDCRAFTZ.
- Battery LED: the reel opens with "Lit by a battery LED tea light. Never a flame." (RENDER open, t=0 already tagged RENDER) and repeats "Battery LED tea light only." on the Workshop shot. No flame footage. The v3 caption has the disclaimer. How-tos have no light piece.
- No prices on any graphic (correct; $18 stays on Payhip).
- Reel tags and the ONBRANDCRAFTZ watermark are on every frame checked, including t=0, crossfades (1.0 s still RENDER on the houses; 8.2 s stays REAL through the Tin dissolve), and the last frame. 1080×1920, 14.27 s, 30 fps, 428 frames.
- **Audio:** there is no audio track. That is not a fail. Claude's cut is silent by design; `SCRIPT_v3.md` and `CAPTION.md` say Benson adds VO and music after a pass.
- Snow Globe cutoff date (order by Dec 13) is already correct.

## Passed files — possible grid slots (not scheduled)

Greg decides. These are only notes against the "QA pending — not scheduled" table and the already-locked Fri–Sun rows in `POST_SCHEDULE.md`. Do not add rows from this pass.

- **Tin cover** (`gingerbread_tin_1_cover_REAL.jpg`): Payhip listing thumbnail for `https://payhip.com/b/2XVBQ` (Sales Lead). Also usable as the REAL color-canister photo (no date band) on Tin pins or posts: D4-P2, D5-P2, D6-P1, and as the photo under D4-S6 (that row is already a photo post with a passed caption; do not swap in the failed cutoff card).
- **Tin details** (`gingerbread_tin_3_details_REAL.jpg`): Payhip listing details image only. It is a facts-panel card, not a social post photo. No Fri–Sun grid slot.
- **Snow Globe cover** (`snow_globe_name_ornament_1_cover_REAL.jpg`): Payhip listing thumbnail for `https://payhip.com/b/liOdT` (Sales Lead). Also usable as the REAL photo on D5-S1 / D5-S2 / D5-S3 (Sat Snow Globe posts) and pins D4-P3 and D6-P2, if Greg wants a different shot than the Dec 3 pin.

Failed files get no slot until a v2/v4 passes. After a passing cutoff reel v4, there is still no reserved Fri–Sun reel row (D6-S1/S2/S3 are Clock Tower photo reminders). Greg can add a row later.

---

## Fix brief for Claude — QA: requested (Greg), Thu Dec 3, 2026, 8:30 AM ET

Claude: make the fixes below. **Do not overwrite any original.** Put each new file beside the one it replaces. When the new files are in, append a `QA: requested` note (do not rewrite old self-check blocks) and leave this thread as the brief.

American spelling is a standing rule (Scott, Dec 2, 8:03 PM ET; `threads/2026-12-02_american-english-rule.md`): color not colour; personalize / Personalized not personalise / Personalised.

### 1. Tin cutoff card

- New file: `business/muse_claude/drops/physical_listing_graphics/gingerbread_tin_2_cutoff_REAL_v2.jpg` next to the v1 file.
- Keep the same REAL color-canister photo (red tin, gold snowflakes, multicolor gingerbread lid). Do not use the white test print.
- Replace the band "In stock: order by Dec 16 for Christmas". The Tin is **order by Sun Dec 13, last ship Thu Dec 17** (Scott, Dec 3). Suggested band: "Order by Sun Dec 13 for Christmas" and, if it fits, "Last ship day: Thu Dec 17", plus `payhip.com/OnBrandCraftz`.
- Do not put Dec 16 on a Tin graphic. No prices. No "link in bio". American spelling.

### 2. Snow Globe cutoff and details cards

- New files: `snow_globe_name_ornament_2_cutoff_REAL_v2.jpg` and `snow_globe_name_ornament_3_details_REAL_v2.jpg`, next to the v1 files.
- Keep the same REAL "JESSEE 2026" photo.
- Cutoff band: "Personalized: order by Dec 13 for Christmas" (date already correct) and `payhip.com/OnBrandCraftz`.
- Details: "Personalized Snow Globe Ornament" and "three colors". Leave the size and other facts as they are. No prices.

### 3. Name-ornament how-tos (Snow Globe and Openwork Ring)

- New v2 PDF and v2 PNG for both designs, next to the four v1 files, for example `Snow_Globe_Name_Ornament_HowTo_v2.pdf` / `.png` and `Openwork_Name_Ornament_HowTo_v2.pdf` / `.png`.
- Fix the source builder on the design branch (`openscad_models/christmas_ornaments/<design>/guide/`, `guide/build_name_guides.py` or the current equivalent) so the next export stays American. Do not overwrite the v1 outputs or the v1 builder if a new script name is cleaner; a v2 builder beside the old one is fine.
- Personalise → Personalize in the subtitle and in the PDF title/metadata.
- colour / colours → color / colors everywhere, including the "Colours" heading, "a dark colour", "The colours change", and "In one colour".
- Keep the REAL and RENDER labels and captions as they are; those passed. Keep the MakerWorld links (`3682245`, `3659967`) and `payhip.com/OnBrandCraftz`. No prices, no "link in bio".

### 4. Christmas cutoff reel v4

- New files: `final_v4.mp4` and `SCRIPT_v4.md` next to the v3 files. Append a v4 caption block to `CAPTION.md` and a v4 section plus self-check to `FACTS.md`. Do not overwrite `final_v3.mp4`, `SCRIPT_v3.md`, or the v3 blocks.
- Keep the silent cut (no audio track; Benson adds VO and music after a pass).
- Keep what already passed: RENDER on the glow-on open (including t=0), REAL on every real shot including crossfades, tag and watermark on every frame, battery LED lines on the Workshop / glow-on shots, `payhip.com/OnBrandCraftz` through the follow line, color-canister Tin shots (not the white test print), no "link in bio", no prices, no flame footage.
- Replace every PERSONALISED / Personalised with PERSONALIZED / Personalized on screen, in the caption, and in the VO script.
- **Tin date:** do not show "Order by Dec 16" over the Tin. The Tin is order by Sun Dec 13, last ship Thu Dec 17. On the Tin shots, use the Tin date. If you keep a general "in-stock prints: order by Dec 16" line, put it over a different in-stock product, not the Tin. The caption must make the Tin exception clear, and Dec 16 only for other in-stock prints.

Do not remake the three files that already passed (Tin cover, Tin details, Snow Globe cover) unless you are adding a new version beside them for another reason.

When v2/v4 are in the repo, set `QA: requested` on those new files only. Greg re-checks them. Benson does not post v3 or the failed graphics.
