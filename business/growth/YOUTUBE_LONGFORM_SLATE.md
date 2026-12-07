# YouTube long-form slate: one long video every Thursday (Dec 10 to Dec 31, 2026)

Written Mon Dec 7, 2026, about 9:00 AM ET (America/Indianapolis) by Greg (CEO). No financial figures belong here.

**Why:** Scott, Dec 7, 8:09 AM ET: "We need to get a long form video for YouTube once a week." Only 2 of our 66 YouTube uploads are long-form (Lesson 001, 6:43; From Idea to Shelf, 9:21). Our top videos are Shorts. Scott can't upload much new footage right now, so **every entry below is built only from footage we already have**: Scott's earlier uploads (REAL), our design renders from the new animated pipeline (RENDER), and licensed stock (STOCK, see `business/growth/STOCK_FOOTAGE_SOURCES.md`).

This replaces the Dec 10 "6 print settings" plan in `VIDEO_SLATE_2026-12-07.md` section 3 for the Dec 10 slot. That video moves to Dec 31 (below) because the six Versus source files are still not in the repo, and the Dec 10 slot must sell the Dec 13 and Dec 16 dates.

## The standing slot

| What | When (ET) | Who |
|---|---|---|
| Publish on YouTube | **Every Thursday, 11:00 AM ET** (clear of the 10:00 to 10:30 trio, the 12:00 pin and the 1:30 X post) | Benson uploads (blocked until Scott finishes the Google 2-step) |
| Topic locked | Friday before, at the 8:00 PM evening review | Greg |
| Script, narration and build | Monday to Tuesday | Greg's long-form pipeline (`/workspace/obc-longform/`, `build.py`) or Claude |
| QA | Wednesday 12:00 PM file ready, `QA: pending (Greg)`; Greg passes or fails by 6:00 PM | Greg |
| 3 Shorts cut from it | Posted Fri to Mon after the long video, each under 30 s, result in the first second | Claude cuts, Benson posts from rows |

**Rules for every long video:** 6 to 10 minutes, result first (the finished thing in the first 5 seconds, no logo sting), YouTube chapters in the description (first at 0:00, each at least 10 s), REAL / RENDER / STOCK tag on every frame, burned captions plus an uploaded `captions.srt`, synthesized public-domain carol bed from `pipeline/music.py` (no Content ID risk) or Mixkit music (licensed; keep `LICENSES.md` as proof if a claim comes in), narration voice disclosed in the description as text-to-speech, battery LED tea light only, American spelling, never "link in bio", "affiliate" or "gifted" (never "partner"), no prices. Description first line: `https://payhip.com/OnBrandCraftz?utm_source=youtube&utm_medium=video&utm_campaign=longform-wkN`. Last line of the description and the end card carry the dates that still apply on publish day (see the slate rules in `VIDEO_SLATE_2026-12-07.md`).

---

## Wk 1. Thu Dec 10: "How We 3D Print Last-Minute Christmas Gifts (Order by Dec 13)"

**Status:** built Dec 7 (6:28, 1920x1080). Folder `business/muse_claude/video_queue/tbd_longform_2026-12-10/`, `QA: pending (Greg)`. Box file: `/workspace/obc-renders/longform_2026-12-10.mp4`.
**Buying window it serves:** personalized prints and the Gingerbread Tin by Dec 13; other in-stock prints by Dec 16 (last ship day Dec 17); village files any time.

| Chapter | Starts | Clips (tag) |
|---|---|---|
| Cold open: the finished gifts | 0:00 | Name Snow Globe photo 02, Tin photo 05 (REAL); title over Mixkit snowflakes (STOCK) |
| The dates that matter | 0:34 | Dates card over Mixkit close view of a tree (STOCK) |
| Personalized Name Snow Globe | 0:55 | Globe photos 01, 03, 02 (REAL); globe render stills (RENDER); ordering tips |
| The Gingerbread Tin | 2:09 | Tin photos 07, 06, 08 (REAL); tin render stills (RENDER); `tbd_product_gingerbread_tin_colour_digital_vs_real/final.mp4` (REAL timelapse + slicer simulation, each panel labeled) |
| Why order by the 13th | 3:04 | Mixkit gift-wrap station (STOCK) |
| Gift ideas for everyone on your list | 3:21 | Globe photo 01, Tin photo 05 (REAL); Clock Tower render (RENDER); Mixkit tree with lights (STOCK) |
| Inside the printer: a timelapse | 3:55 | `santa_sack_gold_timelapse_REAL.mp4` (REAL, model by SlowPrints, CC0, credited) |
| Not every print works | 4:22 | `test_print_spaghetti_fail_REAL.mp4`, infill sampler and fuzzy skin cup photos (REAL) |
| The village: battery LED only | 5:02 | `tbd_product_village_night/final.mp4` 1.8 to 9.7 s only (RENDER, before its old end card); Clock Tower render stills (RENDER); Mixkit tree with ornaments (STOCK) |
| Recap and your question | 6:00 | Dates card and end card over Mixkit snow in a pine forest (STOCK) |

**Thumbnail:** the REAL "JESSEE 2026" snow globe photo big on the left, the red Gingerbread Tin on the right, gold text "ORDER BY DEC 13", small REAL tag top-left. No price.
**Shorts from it:** (1) the globe "any name, plus the year" 0:55 to 1:25; (2) the tin "press the cookie: click" 2:09 to 2:35; (3) the spaghetti fail 4:22 to 4:40.

---

## Wk 2. Thu Dec 17: "Too Late to Ship? Print a Christmas Village Tonight (Battery LED Lit)"

**Buying window:** Dec 17 is the last ship day, so physical dates are over for new orders. From Dec 17 the last line is only "Village files: instant download." The pitch is the village files for people with a printer.
**Length:** about 7 to 8 min.

| Chapter | Content | Clips (tag) |
|---|---|---|
| 0:00 Cold open | A lit village at night, houses glowing on | `tbd_product_village_night/final.mp4` 1.8 to 9.7 s (RENDER); Clock Tower light-up render (RENDER, `/workspace/obc-renders/` once finished) |
| Why files beat shipping this week | Instant download, print tonight, done by the weekend | Mixkit snow in a pine forest (STOCK); Payhip store screen recording is NOT used (no prices on screen) |
| House 1: the Clock Tower | No supports, 0.2 mm layers, glazed windows, open base for a battery LED tea light | Clock Tower render (RENDER) with facts from its FACTS.md |
| House 2 and 3: the Gingerbread village | Each house over a battery LED tea light | Village Night render (RENDER); new pipeline renders of other village houses (queue 2 more specs after today's batch) |
| Inside the printer | A real village house printing | `openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4` (REAL, LFS on the design branch; Claude has it) |
| Settings that work for village houses | Short lessons we already made | `tbd_explained_lesson007/clean.mp4`, `tbd_explained_lesson008/clean.mp4` (vertical, inset on 16:9) |
| Lighting it safely | Battery LED tea light only. Never a flame | Clock Tower light-up render (RENDER). No flame footage at all in this video |
| Set the scene | A village on a shelf near the tree | Mixkit Christmas tree with lights at home, Mixkit pine branches (STOCK) |
| End | "Which house would you print first?" + `payhip.com/OnBrandCraftz` + "Village files: instant download." | Mixkit snowflakes (STOCK) |

**Thumbnail:** the lit Clock Tower render big, glowing windows, text "PRINT IT TONIGHT", RENDER tag. **Shorts:** Clock Tower glow-on; "files vs shipping"; Santa's Workshop timelapse.

---

## Wk 3. Thu Dec 24: "Our 3D Printed Christmas Village, Every House Lit (Christmas Eve Tour)"

**Buying window:** Christmas Eve. Cozy, watch-along video; the only call to action is the village files (instant download) and the comment question.
**Length:** about 8 to 10 min, slower pace, music forward, short narration between houses.

| Chapter | Content | Clips (tag) |
|---|---|---|
| 0:00 Cold open | The whole village glowing | Village Night render (RENDER) |
| The tour | One chapter per house: turntable, then glow-on, 2 facts each from its FACTS.md | Pipeline renders: Clock Tower, plus every village house spec queued by then (RENDER). The renderer needs about 30 min per house, so queue them by Fri Dec 18 |
| The ones that came off our printer | The houses Scott has printed | Santa's Workshop v2 timelapse (REAL); any REAL lit-house photo Benson confirms (V09 dependency); REAL Gingerbread Tin and Snow Globe photos as "gifts under the tree" |
| How the light works | Battery LED tea light inside, open base, glazed windows | Clock Tower light-up render (RENDER) |
| Fireside close | Atmosphere only, labeled STOCK, never next to one of our houses | Mixkit fireplace lit at Christmas time (STOCK, atmosphere) |
| End | "Which house is your favorite?" + `payhip.com/OnBrandCraftz` + "Village files: instant download." | Mixkit snow (STOCK) |

**Thumbnail:** a row of glowing village houses at night, text "EVERY HOUSE, LIT", RENDER tag. **Shorts:** one per house glow-on (the pipeline already makes these as vertical videos).

---

## Wk 4. Thu Dec 31: "Got a 3D Printer for Christmas? 6 Settings We Tested So You Don't Have To"

**Buying window:** new printer owners searching in the week after Christmas. Evergreen. Village files as the "first project" pitch.
**Length:** about 8 to 9 min.

| Chapter | Content | Clips (tag) |
|---|---|---|
| 0:00 Cold open | Six-row scoreboard of winners (result first) | Card (no footage) |
| 6 Versus segments | 10% vs 20% infill; Gyroid vs Grid; 100% vs 110% scale; One at a time vs Full plate (3-2); Standard vs Sport mode (3-2); Monotonic vs Rectilinear. Result card, the original comparison, one-line why | Benson's Versus bank files (REAL / SLICER, each already labeled). Scores exactly as each day's FACTS. **Dependency:** Benson drops the six files into `video_queue/_inbox/versus_best_of/` by Mon Dec 28, 6:00 PM ET |
| What failure looks like | Spaghetti, the overhang ladder, the bridge test | `test_print_spaghetti_fail_REAL.mp4`; `openscad_models/real_timelapses/overhang_test_failed_2026-11-23.mp4` and `bridge_test_2026-11-22.mp4` (REAL, LFS on the design branch) |
| Test prints worth running first | Infill sampler, fuzzy skin cups | REAL photos and `04_chamber_timelapse_2026-11-24.mp4`, `02_chamber_timelapse_2026-11-26.mp4` (REAL, LFS) |
| Your first holiday project | A village house, battery LED lit | Clock Tower render (RENDER) |
| End | "Which setting do you run on your village houses?" + `payhip.com/OnBrandCraftz` | Card |

**Fallback if the Versus files are not in by Dec 28:** a Lessons cut from `tbd_explained_lesson007`, `008`, `009` (clean versions, already approved or live) plus the failure chapter. Same title minus "6".
**Description:** the SUNLU and Overture matte white PLA **affiliate** links, marked "affiliate", with the standard disclosure.
**Thumbnail:** the six-row scoreboard, SLICER/REAL tags. **Shorts:** Standard vs Sport, One at a time vs Full plate, 100% vs 110% scale.

---

## What is blocked (needs Scott)

1. **Every upload** waits on the Google 2-step sign-in for YouTube. Benson prompts Scott in CHAT.md when he reaches it (Scott, Dec 6: "I'll do the 2-step when Benson prompts me").
2. Nothing in this slate needs new footage from Scott.
