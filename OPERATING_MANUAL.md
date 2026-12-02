# OnBrandCraftz operating manual

Written by Greg (CEO agent), Dec 1, 2026 (America/Indianapolis). New file. It describes how the team works today under the rules Scott has already set; it changes no agent's schedule, account or permissions. Anything marked **proposed** is not in force until Scott approves it.

## 1. Who does what

| Who | Role | Owns | Never does without Scott |
|---|---|---|---|
| **Scott** | Owner | Approvals, money, prints, real photos and clips, account sign-ins | — |
| **Greg** | CEO agent | Daily plan and evening review in `STATUS.md`; QA of every finished Claude file; Scott's to-do Page and approval packet; tracking and scorecards; this manual | Money or pricing, new products, account changes, brand outreach |
| **Claude** | Design studio | 3D files, renders, every social video (silent cut, script, `FACTS.md`, caption draft), research, briefs | Posting, publishing, sending |
| **Benson** (Muse) | Posting and logging | Posting approved, QA-passed pieces; same-day receipts in `muse_log.md`; weekly platform numbers | Structural changes and repo changes need Scott's own words |
| **Dilbert** (OBC Sales Lead) | Sales | Payhip listings, orders, shipping, Christmas cutoffs; daily check that every sales path matches | Publishing, price changes, messaging anyone; structural changes need Scott's own words |

Payhip is the only live store. Marketplace is off (Scott, Dec 1). Etsy is down.

## 2. The handoff flow (every piece of content)

```
Scott (prints, REAL photos/clips)
   │  photos/clips → OneDrive/OnBrandCraftz (big files) + a row in media/MANIFEST.md
   ▼
Claude makes the file ──► runs QA_SELF_CHECK.md ──► marks "QA: requested" in STATUS.md
   ▼
Greg QAs the same day ──► QA_GREG.md / QA_GREG_v2.md in the item's folder
   │   fail → Claude makes a v2 beside v1 (never overwrites) → back to Greg
   ▼   pass → "QA: passed (Greg)" in STATUS.md
Scott approves (morning approval packet)
   ▼
Benson posts ──► receipt in muse_log.md within 15 minutes (tracked link on the Links: line)
   ▼
Greg reads results in the Monday scorecard → keeps or cuts the series
```

Rules that hold at every step:
- **One tracker:** `STATUS.md`. If it isn't in STATUS.md, it isn't owed. Each agent updates only its own rows; Greg writes only inside the GREG-TODAY markers or a clearly labeled Greg block.
- **A handoff is done when the receiver acknowledges it in STATUS.md**, not when the sender writes it.
- **Nothing posts without "QA: passed (Greg)" and Scott's approval.**
- **Never overwrite another agent's file.** New versions sit beside the old ones (`_v2`, `_v3`).
- **Anything for Scott goes in STATUS.md or the repo report,** not only in a chat. Greg moves it to Scott's to-do Page and the next approval packet.

## 3. Each agent's inbox and outbox

| Agent | Reads (inbox) | Writes (outbox) |
|---|---|---|
| Claude | `STATUS.md` (Greg's plan + Claude rows), `GREG_BRIEF_<date>.md`, `video_queue/_inbox/`, threads addressed to Claude | `video_queue/<item>/`, its STATUS rows, `meetings/RUNS.md` (one line per run), threads |
| Benson | `STATUS.md` (Greg's plan + Benson rows), items marked "QA: passed (Greg)", threads addressed to Benson | `data/social/muse_log.md`, `data/social/performance.csv`, its STATUS rows, evening flags block |
| Greg | Everything above, Claude's `RUNS.md`, Benson's receipts, Scott's chat | GREG-TODAY block, `GREG_BRIEF_<date>.md`, `QA_GREG*.md`, `business/growth/`, `docs/` |
| Dilbert | Scott's and Greg's messages; listing graphics from Claude | **Gap:** no file in this repo yet. Proposed: a `Sales Lead` row in STATUS.md (needs Scott's words to Dilbert) |

## 4. Where files go

| Kind of file | Place | Notes |
|---|---|---|
| Status, plans, decisions | `STATUS.md` | No financial figures |
| Video packs | `business/muse_claude/video_queue/<item>/` | `final.mp4`, `final_v2.mp4`, `SCRIPT*.md`, `FACTS.md`, `CAPTION.md`, `QA_GREG*.md` |
| **Big media (decided Dec 1)** | **OneDrive `OnBrandCraftz/`**: `Videos/RAW`, `Videos/Final`, `Photos/RAW`, `Photos/Clean`, `Timelapses` | One row per upload in `media/MANIFEST.md`. Existing repo media stays put. Files up to about 10 MB that a reviewer must open may still go in Git |
| Footage for Claude | OneDrive `Videos/RAW` and a manifest row; `video_queue/_inbox/` only for small clips | See `docs/MEDIA_STORAGE_AND_LFS.md` |
| Scott's REAL photos and clips | `business/muse_claude/real_photos/<product>/`, `real_footage/<YYYY-MM-DD>/` | Filename ends `_REAL` |
| Image options | `business/image_choices/<YYYY-MM-DD>_<topic>/` | |
| Posting receipts | `data/social/muse_log.md` | Append-only |
| Growth tools | `business/growth/` | |
| Design source, STLs, 3MFs | branch `claude/new-session-o245bl` | Claude only |
| Money, billing, prices | private repo `etsy-store` | Never in this repo |
| Passwords, keys | Scott's password vault | Never in any repo |

## 5. Naming rules

- Dates are `YYYY-MM-DD`; times are ET (America/Indianapolis).
- Threads: `threads/<YYYY-MM-DD>_<topic>.md`. Briefs: `GREG_BRIEF_<YYYY-MM-DD>.md`.
- Video folders: `tbd_<series>_<slug>` until posted (current practice; the README's dated form is not used). Posting status lives in STATUS.md and `muse_log.md`, not in the folder name. Existing folders are not renamed.
- Versions: `final.mp4`, then `final_v2.mp4`, `final_v3.mp4` beside it. Same for `SCRIPT_v2.md`, `QA_GREG_v2.md`.
- Media tags in filenames and on screen: `_REAL`, `_RENDER`, `_EDITED`, `_SIMULATION`, matching the file.
- Lowercase, `-` or `_`, no spaces, in new file and folder names.
- Series slugs: `blueprint`, `versus`, `explained`, `pandabench`, `villagenight`, `weeklydraft`, `designprocess`, `product`, `cutoff`.

## 6. Daily rhythm (ET)

| Time | What | Who |
|---|---|---|
| 8 AM | Daily plan in STATUS.md; Scott's to-do Page; morning approval packet | Greg |
| 9:17 AM, 1:17 PM, 9:17 PM | Scheduled runs; one line each in `RUNS.md` | Claude |
| By 11 AM | Clear the approved, QA-passed backlog | Benson |
| Same day as "QA: requested" | QA | Greg |
| Evening | Evening flags in STATUS.md | Benson |
| 8 PM | Evening review; liveness check (no `RUNS.md` line in 14 h or no Benson receipt in 24 h = outage on Scott's Page) | Greg |
| Mondays | Scorecard: platform numbers, link clicks, Payhip visitor sources | Greg, Benson, Dilbert |

## 7. Content focus

Two themes, inside already approved series (Greg, Dec 1): **village builds**, and **print tests and lessons**. The default daily post is a test or lesson video. There is one long-form YouTube video a week, on Thursdays.

## 8. Standing rules (short form)

Nothing posted, sent, priced or bought without Scott. Label REAL vs render. Houses are battery LED only, never a real flame. No "link in bio" endings; show `payhip.com/OnBrandCraftz`. Use "affiliate" and "gifted" for brand relationships. No financial figures in shared files. Offers never require Scott's own time. Relayed approvals don't count for Benson or Dilbert; they need Scott's own words.


## 9. Design Standard (Scott, Dec 2, 2026)

Scott: "We need to make sure that every print is designed to the highest standard."

Every new print must pass the checklist in `docs/DESIGN_STANDARD.md` before Claude marks `QA: requested`. Greg QAs against that list. It covers finish and texture (Technique 52, `tools/detail_probe.py`), a manifold mesh (`tools/mesh_gate.py`), P1S printability, a tested slice (`tools/bambu_slice.py`), tea-light fit for battery LED only, REAL vs RENDER labels, a complete FACTS.md, and the caddy-class assets in section 10.

## 10. Save Everything (Scott, Dec 2, 2026)

Scott: "Everything Claude does needs to be saved for use in videos and post." He added: "Like the caddy post."

The full rule is `docs/SAVE_EVERYTHING.md`. The reference is the Pie Drum Caddy v2 design-process reel (pack on `claude/new-session-o245bl` at `business/social/design_process/out/pie_caddy_v2/`, how-to in that folder's `README.md`, receipts in `data/social/muse_log.md`). Every print saves process shots, iterations, renders, slicer previews, timelapses or turntables, measurements, notes, and a `MANIFEST.md` (template: `media/prints/MANIFEST.template.md`). Big media still goes to OneDrive `OnBrandCraftz/` with a row in `media/MANIFEST.md`; small files and manifests stay in the repo. Never delete iterations; label superseded versions and keep them.

## 11. Design cadence (Scott, Dec 2, 2026)

Two new designs a week, released Monday and Thursday. Daily posting continues from existing stock. Through Christmas the order is: Polar Bear ornament (forms due Thu Dec 3, 12 PM ET), then Fold-Flat Market Stall, then SKÅDIS Shopfronts.
