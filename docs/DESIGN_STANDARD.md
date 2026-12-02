# Design Standard — every new print, before `QA: requested`

Written by Greg, Dec 2, 2026 (America/Indianapolis). New file. Nothing else was overwritten.

Scott, Dec 2, 2026: "We need to make sure that every print is designed to the highest standard."

Greg QAs every new print against this checklist. Claude runs it (and `business/muse_claude/QA_SELF_CHECK.md` for any video or post pack) before marking `QA: requested` in STATUS.md. Paste the result block below into the print's FACTS.md. If any check fails, fix it and save a new version beside the old one (never overwrite).

## The 12 checks

### 1. Highest-standard finish
Every visible surface is treated, not a decorated panel on a plain form (Technique 52, `.claude/skills/3d-print-design/SKILL.md` on `claude/new-session-o245bl`). The file should look finished at arm's length in a review render, not only in a flat CAD preview.

### 2. Texture and visual detail
Texture depth is a wall-thickness decision made at design time, not a finishing pass (Technique 52). Raise texture outward, or model solid and let the slicer make the wall; do not cut relief so deep that the wall disappears. Run `tools/detail_probe.py` on the exported mesh. When rugosity applies (not plate-like; not only horizontal relief), aim at or above the Technique 52 corpus p75 (1.235). Use `tools/texture_recipe.py` when you need flute count, depth and pitch from a reference.

### 3. Clean manifold mesh
`tools/mesh_gate.py` must pass: the mesh is manifold and watertight, the connected-component count matches the design, and the part fits in the Bambu P1S build volume (256 × 256 × 256 mm).

### 4. Sensible wall thickness
Walls stay printable at every valley and thin point. House default remains matte PLA, 3 walls / 15%, unless the brief says otherwise. Texture must not break through a wall (Technique 52: decide the relief budget when the wall goes in).

### 5. Printable on a Bambu P1S
No unsupported overhangs past about 45° unless they are intended. Visible free surfaces should sit at 40° or under (Technique 35; `mesh_gate.py --overhang` reports the 55° structural limit and does not fail on it — a human still judges the flagged faces). No supports on customer-facing surfaces unless the notes say why.

### 6. Tested slice
A current slice from `tools/bambu_slice.py` (or Bambu Studio with the shop profile) exists for every unique part. Quoted print times come only from that slice (STATUS standing rule). The slice is kept with the print's assets and listed in the manifest.

### 7. Tea-light fit, battery LED only
If the print is a house, lantern, chapel or tea-light holder: it is designed around a battery LED tea light only, never a real flame. Fit is measured and written in FACTS.md, and the "battery LED only" line is in the caption and on screen where a house is shown. Mark `n/a` for prints that are not light holders.

### 8. REAL vs RENDER labels
Every still, render and video frame is tagged REAL, RENDER, EDITED or SIMULATION, matching the file and FACTS.md. A render is never described as a finished print. Filenames follow the OPERATING_MANUAL media tags.

### 9. FACTS.md is complete
Each design folder has a FACTS.md (STANDARDS 15): version and what changed, outside size, slice source, light fit where it applies, a "safe to say" list, and which render or photo shows which version. Every on-screen number traces to this file or the ENGINEERING notes.

### 10. Caddy-class assets are saved
The print has the raw materials needed to make a post like the Pie Drum Caddy v2 design-process reel (see `docs/SAVE_EVERYTHING.md`): process shots or cutaways, design-review renders, a slicer preview, any timelapse or turntable clip, REAL photos or test footage when they exist, a timed SCRIPT.md / caption, and a per-print `MANIFEST.md`. Do not mark `QA: requested` if those assets (or a listed reason they are still owed, e.g. "waiting on Scott's REAL print") are missing.

### 11. Video and post packs also pass the 6 self-checks
If the delivery includes a video or social pack, `business/muse_claude/QA_SELF_CHECK.md` is also all pass or n/a (REAL/render tags, battery LED only, no "link in bio", safe zones, affiliate/gifted wording, claims match FACTS).

### 12. Versions stay; nothing is overwritten
New iterations sit beside the old ones (`_v2`, `_v3`). Superseded files stay, and the manifest labels them as superseded. Claude never overwrites originals.

## Result block (paste into FACTS.md)

```
Design Standard (Claude): <print / version> — <date, time ET>
1 Highest-standard finish: pass | fail (fixed in vN)
2 Texture / detail (detail_probe): pass | fail (fixed in vN) | n/a (plate-like or horizontal-only; say why)
3 Manifold mesh (mesh_gate): pass | fail (fixed in vN)
4 Wall thickness: pass | fail (fixed in vN)
5 P1S printability / overhangs: pass | fail (fixed in vN)
6 Tested slice (bambu_slice): pass | fail (fixed in vN)
7 Tea-light fit, battery LED only: pass | fail (fixed in vN) | n/a
8 REAL vs RENDER labels: pass | fail (fixed in vN)
9 FACTS.md complete: pass | fail (fixed in vN)
10 Caddy-class assets + MANIFEST: pass | fail | waiting on Scott REAL (listed in MANIFEST)
11 QA_SELF_CHECK (if video/post pack): pass | fail (fixed in vN) | n/a
12 Versions not overwritten: pass | fail (fixed in vN)
```

Only mark `QA: requested` when every line is pass, n/a, or an explicit "waiting on Scott REAL" with the owed item listed.
