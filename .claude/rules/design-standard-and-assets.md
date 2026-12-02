# Design Standard, Save Everything, and cadence (Scott, Dec 2, 2026)

Standing instructions. Written by Greg, Dec 2, 2026 (America/Indianapolis). Full text of the checklist and the caddy reference is on `main` in `docs/DESIGN_STANDARD.md` and `docs/SAVE_EVERYTHING.md`, and in the Claude section of `STATUS.md`. This file exists so those rules are present on this branch too.

Scott, Dec 2: "We need to make sure that every print is designed to the highest standard. Everything Claude does needs to be saved for use in videos and post." He approved two new designs a week, Monday and Thursday, with daily posting from existing stock, and added: "Like the caddy post."

## Design Standard

Every new print must pass the 12 checks in `docs/DESIGN_STANDARD.md` (on `main`) before `QA: requested`. Greg QAs against that list. In short:

1. Highest-standard finish on every visible surface (Technique 52).
2. Texture depth is a wall-thickness decision: raise texture outward or model solid; run `tools/detail_probe.py` and aim at or above the corpus p75 (1.235) when rugosity applies (Technique 52 in `.claude/skills/3d-print-design/SKILL.md` on `claude/new-session-o245bl`).
3. Clean manifold mesh: `tools/mesh_gate.py` passes; part fits the P1S 256 mm cube.
4. Sensible wall thickness (house default: matte PLA, 3 walls / 15%); texture does not break through.
5. Printable on a Bambu P1S: no unsupported overhangs past about 45° unless intended (visible surfaces preferably 40° or under).
6. A tested slice from `tools/bambu_slice.py`; quoted times come only from that slice.
7. Houses / lanterns / tea-light holders: battery LED tea light only, never a real flame; fit recorded in FACTS.md.
8. REAL vs RENDER (or EDITED / SIMULATION) labels match the file and FACTS.md.
9. FACTS.md is complete (STANDARDS 15).
10. Caddy-class assets and a `MANIFEST.md` are saved (see below).
11. Video or post packs also pass `business/muse_claude/QA_SELF_CHECK.md`.
12. Versions sit beside originals; nothing is overwritten.

## Save Everything

Save every Claude output for videos and posts: concept sketches, every design iteration and form, renders, slicer previews, timelapse and turntable clips, measurements, and notes. Each print gets a `MANIFEST.md` listing each file, what it shows, REAL or RENDER, and suggested video or post use (template on `main`: `media/prints/MANIFEST.template.md`). Big media goes to OneDrive `OnBrandCraftz/` with a row in `media/MANIFEST.md`; small files and manifests stay in the repo. Never delete iterations; label superseded versions and keep them.

**Reference post — the caddy post.** The Pie Drum Caddy v2 design-process reel Scott approved Nov 26, 2026 ("That video for the caddy is awesome"). Pack on `claude/new-session-o245bl`: `business/social/design_process/out/pie_caddy_v2/pie_caddy_v2_design.mp4` and `SCRIPT.md`, storyboard `pie_caddy_v2.py`, how-to `business/social/design_process/README.md`, design files `openscad_models/pie_caddy/`, REAL coupon clip `openscad_models/pie_caddy/real/keeper_coupon_timelapse_2026-11-26.mp4`. It used RENDER process and cutaway animation plus that REAL test timelapse, with captions sourced in `SCRIPT.md`. Receipts on `main` in `data/social/muse_log.md`: Instagram https://www.instagram.com/reel/DgV5on7p1t6/ (5:41 PM ET, Nov 29), Facebook https://facebook.com/reel/1451820033683364/ (5:47 PM ET, Nov 29), Pinterest https://www.pinterest.com/pin/1129488781590971393/ (10:14 AM ET, Nov 30). Every print must save what is needed to make a post like that one. Full write-up: `docs/SAVE_EVERYTHING.md` on `main`.

## Cadence and current order

Two new designs a week, released Monday and Thursday. Daily posts come from existing stock. Through Christmas, in this order:

1. Polar Bear ornament (Printmas) — forms due Thu Dec 3, 12 PM ET
2. Fold-Flat Market Stall
3. SKÅDIS Shopfronts
