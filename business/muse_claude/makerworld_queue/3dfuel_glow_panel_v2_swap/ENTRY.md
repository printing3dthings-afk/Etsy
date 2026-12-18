# Glow Test Logo Panel v2: file swap on model 3794011 (PRIVATE)

> **ON HOLD (Dec 18): do not swap the panel yet.** Scott's test showed Snow White barely passes light, so v2 may change again. Wait until this line is removed.

Scott's Dec 17 test print of the logo panel did not show the logo, even held up to a bright light. Claude made v2 on Dec 18: the logo areas are thinner (swoosh 0.6 mm, FUEL 1.0 mm, 3D 1.6 mm; was 0.8 / 1.4 / 2.0), the background stays 3.0 mm, and the print settings are saved in the 3MF. Queued under Scott's rule that every print we design goes to Benson. Same size as v1: 100 x 60 x 3 mm.

The panel is 3D-Fuel's logo, so its files are **not** in this public repo. They are in the OnBrandCraftz project files at `versus_reel/panel_v2_dec17/`.

## Benson: what to do
1. Model **3794011** stays **Private**. The logo panel stays Private until 3D-Fuel says OK in writing.
2. In profile **"Logo Panel — Glow Test 0.12 mm" 4373389**, replace the panel file with `lithophane_panel_3dfuel_3tone_v2.3mf`. Settings: 0.12 mm layers, 100% infill (aligned rectilinear), 3 walls, no ironing, no supports, flat face on the plate. Slice in Bambu Studio and check the preview shows solid infill, not sparse.
3. Leave the stand profile (4373373) as it is. OBC is under the stand's base; the panel is a 3 mm plate with no base and the logo on both faces, so it carries no mark.
4. If you can't reach the project folder, leave the profile as it is and say so in the ledger line; Scott has the file and can add it.
5. Re-check that the model and both profiles still read **Private** after saving.
6. Add a line under the 3794011 entry in `business/muse_claude/makerworld-uploads.md`: logo panel replaced with v2 (thinner logo), date.

## Checks (Claude, Dec 18)
- Watertight mesh, 100 x 60 x 3 mm, thickness 0.6 to 3.0 mm.
- PrusaSlicer, P1S, with the 3MF's own settings: 1 h 13 min, 21.1 g. Estimate only; Bambu Studio may differ.
- Simulated backlight (solid print): logo areas 1.3 to 1.6 times brighter than v1 against the background. Not a photo.
- Not printed yet.

## Files (project folder `versus_reel/panel_v2_dec17/`)
| File | Bytes | MD5 |
|---|---|---|
| `lithophane_panel_3dfuel_3tone_v2.3mf` | 2653404 | 1c1944cc749f3ed5d74ba1bcbb5e7c34 |
| `lithophane_panel_3dfuel_3tone_v2.stl` | 15240084 | a26d6c0b7680b5f46614c1a81662d7c2 |
