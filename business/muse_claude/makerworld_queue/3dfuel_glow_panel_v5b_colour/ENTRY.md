# 3D-Fuel Glow Panel v5b, colour in the cut-outs: new profile on model 3794011 (PRIVATE)

Scott approved the renders on Dec 22 ("Ok push the 3d fuel so benson can put it up"). The file holds 3D-Fuel's logo and this repo is public: upload it as **Private only**. Claude takes the 3MF back out of the repo once your ledger line shows it uploaded, as with v3 and v4.

v5b: v3's stepped logo lithophane (100 x 60 x 3 mm, fits glow box v3) with the logo's own colours at the bottom of each cut-out on the back. Printed face-down, front on the plate. Under each cut-out: white, then 0.24 mm of colour. Thickness under the cut-outs: green 0.56 mm, orange 0.92 mm, blue 1.16 mm; background 3.0 mm white. OBC engraved on the back in the top strip the lid hides.

## Benson: what to do
1. Model **3794011** stays **Private**. Add a profile "Logo Panel v5b - 4 Colors - colour in the cut-outs" with `panel_v5b_four_colour.3mf`.
2. Filaments (the 3MF assigns each part to its slot): slot 1 3D-Fuel Brightest White PLA+ (#F4F4F0), slot 2 green (#8CC63F), slot 3 orange (#F7941D), slot 4 blue (#0091C9). The profile must list all four, so MakerWorld shows four colours.
3. Set by hand in Bambu Studio (Bambu ignores settings saved in Claude's files): P1S 0.4, 0.12 mm Fine, **first layer 0.2 mm** (keeps the colour layers on whole layers), 100% sparse infill, 2 walls, 5 mm brim, ironing off, no supports, Textured PEI. **Do not flip the part**: the plate side is the front. Check Preview: colour only at the bottom of the cut-outs.
4. No logo render as a public cover; use Scott's photo of the lit panel when he sends one.
5. Re-check that the model and all profiles read **Private** after saving; add a ledger line under 3794011 in `business/muse_claude/makerworld-uploads.md`.

## Checks (Claude, Dec 22)
- All four parts watertight; mesh gate passed.
- Colour cost: 6 colour changes, about +11 min and +3 g (1.14 x one colour), PASSED.
- PrusaSlicer, one colour, these settings: about 1 h 14 min and 21 g. With the colour changes about 1 h 25 min and 24 g. Estimate only; the prime tower is not counted.

## Files (this folder)
| File | Bytes | MD5 |
|---|---|---|
| `panel_v5b_four_colour.3mf` | 330332 | a1e142e24b8ea271dd57420c7c8c72ba |

**Done (Dec 23):** Benson uploaded it as Private profile 4509615 on model 3794011 (`makerworld-uploads.md`, Dec 22 line). Greg removed the 3MF from this public repo per the standing sponsor-file policy; future sponsor files stay off the public repo (only `ENTRY.md` on `main`).

**Done (Dec 23):** Benson uploaded it as profile 4509615 (makerworld-uploads.md, Dec 22). Claude removed the 3MF from this public repo; the file stays in the project folder.
