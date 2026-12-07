# LAUNCH PLAYBOOK: what we post within 24 hours of a drop

QA: pending (Greg)

Written Mon Dec 7, 2026 by the executor for Greg. Why this exists: Scott, Dec 7: "We missed out on having something ready for the Bambu h3c drop. We can't miss out on things like that." The H3C launched Nov 3; we had nothing ready. Rule from now on: **a qualifying drop gets a QA-passed post inside 24 hours, and we pre-bake the next likely ones before they land.**

This playbook does not change the posting grid, add products or approve any outreach. Nothing posts without `QA: passed (Greg)`.

## 1. What counts as a qualifying drop

Post-worthy (angle for a multi-color, lit-village printer is obvious):
- New printer or tool changer from Bambu Lab, Prusa, Creality, Elegoo, Anycubic, Snapmaker, Qidi, Sovol (especially anything multi-color or multi-material).
- New filament that matters to us (flexible, PETG, silk, matte PLA lines) from Polymaker, eSUN, Sunlu or Bambu.
- A slicer release that changes multi-color, seams, supports or flushing (Bambu Studio, OrcaSlicer, PrusaSlicer).
- A MakerWorld or Printables contest in our lane (holiday, lanterns, lights, multi-color).

Skip or note only: metal, laser, resin, scanners (unless the angle is "scan a real object for a personalized print"), anything that is only an FCC filing.

## 2. Who does what (clock starts at T+0 = first official source)

| Step | Who | When | What |
|---|---|---|---|
| Detect | Greg's daily launch watch (the routine Greg is setting up) plus Benson's morning scan | T+0, within 24 h of the drop at the latest | Sources: @BambulabGlobal and the Bambu blog and forum, planet3dp tracker, tinkersignal Launch Signal, Prusa blog, Creality and Elegoo newsrooms, FCC filings for rumors. Log the drop in `LAUNCH_CALENDAR.md` and in STATUS.md. |
| Decide | Greg | T+1 h | Go or no-go and which angle from section 4. If it is a rumor, no post. Tell Scott only if it needs his approval (a contest entry, a new product idea). |
| Make | Claude | T+1 to T+4 h | Text card or 20 to 28 s Short from the template below, new files in `video_queue/`, marked `QA: requested`. |
| QA | Greg | T+4 to T+6 h | Every number checked against the primary source, labels checked, `QA: passed (Greg)` or fail with reason. |
| Post | Benson | T+6 to T+24 h | X first, then Instagram and Facebook, Short next. Receipts in `data/social/muse_log.md` within 15 minutes. If Benson is late, the on-time rules in STATUS.md apply. |
| Review | Greg | Next morning brief | Saves, replies, clicks (utm_content=launch-<name>) in the dashboard. |

If Greg is unavailable, Benson may post the **text-only X version** of the template only after Greg's QA mark; he never improvises specs.

## 3. Templates

### X post (280 characters or fewer, result first, no link, no price)

> [Product] ([drop date]) [one concrete verified claim, with "[Brand] says" or "[Creator] measured"].
>
> [Our lit-village angle in one sentence: what it changes for multi-color or lit builds].
>
> [One question to the reader].
>
> [Cutoff-date line from the slate rule].

Thread: 1/ what launched (brand source), 2/ what a reviewer measured (credited), 3/ why it matters for a lit village (REAL photo), 4/ what to copy on the printer you have (wiki or creator tip), 5/ sources and the one tagged link.

### Short script (28 s, vertical, silent cut plus VO)

| Time | Picture | Text |
|---|---|---|
| 0:00 to 0:03 | REAL photo of our lit village (battery LED) | The question that links the drop to our prints |
| 0:03 to 0:08 | CARD: the verified headline claim | "[Brand] says ...", source named |
| 0:08 to 0:14 | CARD: independent number | "[Creator] measured ...", creator named |
| 0:14 to 0:20 | SLICER screenshot or CARD: the "copy this" tip | Source named |
| 0:20 to 0:25 | CARD: three-line takeaway | Source named |
| 0:25 to 0:28 | REAL photo again plus question and cutoff line | |

Worked example: `business/growth/launch_response/h3c_swaptek_multicolor_villages/` (POST_SET.md, SHORT_SCRIPT.md, SOURCES.md).

### Caption pack

Instagram and Facebook captions follow the X post, plus the source links as plain text, "Photo: REAL, our own print", "Battery LED tea light only" and the question then the dates as the last two lines.

## 4. The "how it helps a village printer" angle bank

| Drop type | Angle (always: what to copy on the printer you already have) |
|---|---|
| Tool changer or fast multi-color (H3C, P3C, K3, INDX, Q3D) | Villages are color changes. Waste and time come from changes per layer. Habits that work anywhere: color order (dark to light needs bigger flushes), flush multiplier 0.8 to 0.9 with a test, color changes low in the part, identical parts on one plate (Bambu Lab Wiki). |
| Flexible or tough filament (G-Flex PETG, 2.85 mm TPU) | Why bigger filament or a tougher blend jams less; where soft parts could help (concept only, never a product claim; new products need Scott). |
| Fast or high-flow filament | Print time matters in the December rush; what to test (max volumetric flow) before trusting a speed claim (Teaching Tech). |
| Slicer release | One setting that changes our prints (seams, ironing, flush), shown on a SLICER screenshot of our own plate. |
| Contest in our lane (lanterns, holiday decorations, Print Your Palette) | We talk about it and show our builds. **Entering is a post and needs Scott's approval first** (STANDARDS 8). Printables entries are free models, so that is Scott's call. |
| Scanner (S1) | "Scan a real object" angle for personalized prints. Only with Scott's approval for any new personalized product. |

## 5. Pre-bake list (so we are never caught flat again)

Keep one draft per row in `business/growth/launch_response/<slug>/`, `QA: pending (Greg)`, ready to date-stamp:

1. **Bambu X2D Pro or P2SE drop** (FCC filings only; likely window late Jan to early Feb, see the calendar's inference): a generic "Bambu announced a new printer: here is what we check first (build volume, nozzle sizes, AMS, color-change speed)" post with blanks for verified specs.
2. **Prusa INDX shipping** (CORE One L+ after Jan 18, CORE One+ after Feb): "head swapping vs nozzle swapping vs tool changer in one card".
3. **Creality K3 US availability** (early Jan, CES Jan 6 to 9): same card family.
4. **eSUN 2.85 mm TPU** when it lands.
5. **Print Your Palette (Dec 10)** follow-up (already in `POST_SET.md`).

## 6. Do-not rules

- No specs from rumors, forums or Reddit. Only brand pages, brand blogs, press releases, and measured numbers credited to the creator.
- No prices, no "worth it" verdicts, no "zero waste" or similar absolutes.
- No claim that we own or tested the product. Say "Bambu says" or "[Creator] measured".
- No copied images or video frames. Our own REAL photos, text cards and slicer screenshots, or licensed stock listed in `STOCK_FOOTAGE_SOURCES.md`.
- Battery LED tea lights only wherever a house appears. American spelling. Never "link in bio". "Affiliate" or "gifted", never "partner". REAL vs render labeled on every image.
- Nothing posts without `QA: passed (Greg)`.

## 7. Handling a drop we find late

If we find a drop more than 24 hours old, still post it if the angle is useful; use "launched Nov 3" style dating and lead with what changed for readers now. A late, useful, sourced post beats silence.
