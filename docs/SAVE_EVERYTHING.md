# Save Everything — assets for videos and posts

Written by Greg, Dec 2, 2026 (America/Indianapolis). New file. Nothing else was overwritten.

Scott, Dec 2, 2026: "Everything Claude does needs to be saved for use in videos and post." He added: "Like the caddy post."

## The rule

Every Claude output for a print is saved: concept sketches, every design iteration and form, renders, slicer previews, timelapse and turntable clips, measurements, and notes. The test is simple: **could Benson cut a post like the Pie Drum Caddy v2 design-process reel from what is in the folder?** If not, the pack is not finished.

Never delete iterations. Superseded versions stay, labelled superseded in the manifest. New versions sit beside the old ones (`_v2`, `_v3`).

## The reference: the caddy post

The reference is the **Pie Drum Caddy v2 design-process** video Scott approved on Nov 26, 2026 ("That video for the caddy is awesome"). He had asked, with a cutaway of this print, that design-process images be used in videos for every print, transforming step to step until the final product (`business/muse_claude/threads/2026-11-26_design-process-videos.md`).

### Where the pack lives (design branch `claude/new-session-o245bl`)

| What | Path |
|---|---|
| Standing how-to | `business/social/design_process/README.md` |
| Storyboard | `business/social/design_process/pie_caddy_v2.py` |
| Finished video (24.4 s, silent) | `business/social/design_process/out/pie_caddy_v2/pie_caddy_v2_design.mp4` |
| On-screen / VO captions and claim sources | `business/social/design_process/out/pie_caddy_v2/SCRIPT.md` |
| Stills and timeline | `business/social/design_process/out/pie_caddy_v2/stills/`, `timeline.json` |
| Design files, FACTS, engineering, review renders | `openscad_models/pie_caddy/` (`FACTS.md`, `ENGINEERING_v2.md`, `images/caddy_v2_*.png`) |
| REAL test footage used in the reel | `openscad_models/pie_caddy/real/keeper_coupon_timelapse_2026-11-26.mp4` |
| Media library index | `business/media_library/LIBRARY.md` (entry `pie_caddy`) |

There is no separate `CAPTION.md` in that pack; `SCRIPT.md` is the caption and voice-over source (on-screen lines are the VO lines). Every claim names its source file.

### Assets the posted reel actually used

From `SCRIPT.md`, in order:

- **RENDER** process animation: the drum turning on BBs, and lifting off with no keeper (the problem).
- **RENDER** process animation: the keeper cup dropping into the middle and screwing onto the post (about three turns).
- **RENDER (CUTAWAY)** design-process stills/motion: a cut through the assembly, the 0.5 mm cone stop, the drum still spinning but unable to lift off.
- **REAL** footage: the keeper-thread coupon printed first, with the shop verdict on screen ("Our verdict here at OBC: great.") from `keeper_coupon_timelapse_2026-11-26.mp4`.
- **RENDER** closer: it still turns on 46 BBs, and now lifts in one piece.
- **Captions / script:** the timed lines and sources in `SCRIPT.md`. Product posts kit frame, opener and end card; every shot tagged RENDER or REAL.

### Post receipts (`data/social/muse_log.md` on `main`)

- Instagram, 2026-11-29, 5:41 PM ET: https://www.instagram.com/reel/DgV5on7p1t6/
- Facebook, 2026-11-29, 5:47 PM ET: https://facebook.com/reel/1451820033683364/
- Pinterest replacement pin (licensed audio), 2026-11-30, 10:14 AM ET: https://www.pinterest.com/pin/1129488781590971393/

Every new print must save what is needed to make a post like those.

## Where files go (do not invent a new tree)

Follow the Dec 1 media rule (`docs/MEDIA_STORAGE_AND_LFS.md` and `media/MANIFEST.md`):

- **Big media** (roughly over 10 MB): OneDrive `OnBrandCraftz/` — `Videos/RAW/<YYYY-MM-DD>/`, `Videos/Final/<series>_<slug>/`, `Photos/RAW/<product>/`, `Photos/Clean/<product>/`, `Timelapses/<YYYY-MM-DD>_<item>/`. Add one row per upload to `media/MANIFEST.md` on `main`.
- **Small files and manifests** stay in the repo: FACTS, ENGINEERING notes, SCRIPT/captions, measurements, storyboards, and stills a reviewer must open.
- **Design source, STLs, 3MFs, review renders, design-process packs** stay on `claude/new-session-o245bl` under `openscad_models/<slug>/` and `business/social/design_process/`, as the caddy pack does.

## Per-print folder and MANIFEST.md

Each print gets a `MANIFEST.md` in its repo folder:

- Design branch: `openscad_models/<slug>/MANIFEST.md` (next to FACTS.md).
- Also place a copy or pointer at `media/prints/<slug>/MANIFEST.md` on `main`, so Greg and Benson can read it without the design branch. Use the template in `media/prints/MANIFEST.template.md`.

List every file: path (repo or OneDrive), what it shows, REAL / RENDER / EDITED / SIMULATION, version (or "superseded, kept"), and suggested video or post use (for example: cutaway for a design-process reel, REAL coupon timelapse, hero render, caption/VO).

## Before `QA: requested`

The Design Standard's caddy-class assets check (`docs/DESIGN_STANDARD.md` item 10) is not optional. If Scott has not yet printed the part, list the owed REAL shots in the manifest and say "waiting on Scott REAL"; do not drop the renders, slices, scripts or process shots in the meantime.
