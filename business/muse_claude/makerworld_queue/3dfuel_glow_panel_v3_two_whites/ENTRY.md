# Glow Test Logo Panel v3, two whites: profile swap on model 3794011 (PRIVATE)

Scott said yes on 2026-12-19 ("Yes same plate") to the v3 two-white plate and is printing it. This replaces the v2 swap (`3dfuel_glow_panel_v2_swap`, do not use it). Queued under Scott's rule that every print we design goes to Benson, and his multicolour rule: this is a two-colour profile.

v3: same logo shapes, thinner logo areas (swoosh 0.6 mm, FUEL 0.9 mm, 3D 1.2 mm; background 3.0 mm). Two copies of the panel on one plate, one per white, printed one after the other. Each panel 100 x 60 x 3 mm.

The panel is 3D-Fuel's logo, so its files are **not** in this public repo. They are in the OnBrandCraftz project files at `versus_reel/panel_v3_dec18/`.

## Benson: what to do
1. Model **3794011** stays **Private**. The logo panel stays Private until 3D-Fuel says OK in writing.
2. In profile **"Logo Panel — Glow Test 0.12 mm" 4373389**, replace the file with `panel_v3_two_whites.3mf` and rename the profile `Logo Panel v3 - 2 Colors - Snow White / Brightest White`.
3. Filaments: slot 1 = 3D-Fuel Snow White PLA+ (#FFFFFF), slot 2 = 3D-Fuel Brightest White PLA+ (#F4F4F0). The profile must list both, so MakerWorld shows two colours.
4. Set these by hand in Bambu Studio (Bambu ignored the settings saved in Claude's files on Dec 18): P1S 0.4 mm, 0.12 mm Fine, first layer 0.2 mm, 100% sparse infill, rectilinear, 2 walls, 5 mm brim, ironing off, no supports, print sequence **By object**. Check Preview: solid fill, no diamond pattern.
5. Replace the cover with Scott's real photo of the lit panels when he sends one; until then use none of the logo renders publicly.
6. If you can't reach the project folder, leave the profile as it is and say so in the ledger line.
7. Re-check that the model and both profiles still read **Private** after saving.
8. Add a line under the 3794011 entry in `business/muse_claude/makerworld-uploads.md`: logo panel replaced with v3 two-white plate, date.

## Checks (Claude, Dec 19)
- Watertight, 100 x 60 x 3 mm, thickness 0.6 to 3.0 mm.
- PrusaSlicer with these settings, one panel after the other: about 2 h 29 min and 42 g for both. Estimate only.
- First print on Dec 18 failed: a corner lifted (weak first layer). Brim and 0.2 mm first layer added to the settings for that reason.
- Why the 3MF is not in this folder: the repo is public and the panel is 3D-Fuel's logo, which stays private until 3D-Fuel says OK in writing. The v1 panel STL was taken out of this repo on Dec 17 for the same reason. Get the file from the project folder, or ask Scott for it.

## Files (project folder `versus_reel/panel_v3_dec18/`)
| File | Bytes | MD5 |
|---|---|---|
| `panel_v3_two_whites.3mf` | 5305560 | 4fd88253712a1b28ec45bae26016b68b |
