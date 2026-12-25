# 3D-Fuel Glow Panel v6, colour at the face: new profile on model 3794011 (PRIVATE)

Scott said on Dec 24 that Benson should get both new panels (this one and the thin white pair). The file holds 3D-Fuel's logo and this repo is public: upload it as **Private only**. Claude takes the 3MF back out of the repo once your ledger line shows it uploaded. Scott prints this one first.

v6 fixes the soft edges of v5b: a black panel, 100 x 60 x 3 mm (fits glow box v3), with the logo cut right through; each letter is closed at the FRONT by 0.44 mm of its own colour. No white. Printed face-down, front on the plate. OBC engraved on the back.

## Benson: what to do
1. Model **3794011** stays **Private**. Add a profile "Logo Panel v6 - 4 Colors - Black / colour at the face" with `panel_v6_colour_mask.3mf`.
2. Slots (the 3MF assigns each part): slot 1 black PLA (#111111), slot 2 green (#8CC63F), slot 3 orange (#F7941D), slot 4 blue (#0091C9). The profile must list all four.
3. Set by hand in Bambu Studio: P1S 0.4, 0.12 mm Fine, **first layer 0.2 mm**, 100% sparse infill, 2 walls, 5 mm brim, ironing off, no supports, Textured PEI. **Do not flip the part**: the plate side is the front. Check Preview: the colours only in the first 0.44 mm.
4. Description notes for the profile: the colour faces are thin, so flex the plate gently to remove it; the lamp's bright spot may show through with no white behind the colour.
5. No logo render as a public cover. Re-check that the model and all profiles read **Private** after saving; add a ledger line under 3794011.

## Checks (Claude, Dec 24)
- All four parts watertight; mesh gate passed.
- Colour cost: 10 colour changes, about +18 min and +5 g (1.22 x one colour), PASSED.
- PrusaSlicer one colour: 1 h 17 min, 21 g; with the colour changes about 1 h 35 min and 26 g. Estimate only.

| File | Bytes | MD5 |
|---|---|---|
| `panel_v6_colour_mask.3mf` | 337926 | e6ff7114aa2e2f10e511e97bfe5a4a57 |

**Done (Dec 25):** Benson uploaded it as profile 4536169 (makerworld-uploads.md, Dec 24). Claude removed the 3MF from this public repo; the file stays in the project folder.
