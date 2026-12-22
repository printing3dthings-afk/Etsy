# 3D-Fuel Glow Panel v4, two-colour mask: new profile on model 3794011 (PRIVATE)

Scott said "Build it" on Dec 22 to a sharper 3D-Fuel panel for the glow box. Scott said "Push it for Benson" on Dec 22, knowing this repo is public. The file holds 3D-Fuel's logo: upload it as **Private only**. Claude takes the 3MF back out of the repo after Benson's ledger line shows it uploaded, as with v3 (commit 1cdd437).

v4: 100 x 60 x 3 mm, fits the glow box v3 slot like v3. Printed face-down. Dark layer 1.16 mm (slot 1, black) with the logo cut through, white diffuser on top (slot 2, 3D-Fuel Brightest White or Snow White), 1.0 mm thick behind the logo. One colour change at 1.16 mm. OBC engraved on the back.

## Benson: what to do
1. Model 3794011 stays Private. Add a profile "Logo Panel v4 - 2 Colors - Black mask / 3D-Fuel white" with `panel_v4_two_colour.3mf`.
2. Slot 1 black PLA, slot 2 3D-Fuel Brightest White PLA+.
3. Set by hand in Bambu Studio: P1S 0.4, 0.12 mm Fine, first layer 0.2 mm (keeps the colour change at 1.16 mm), 100% sparse infill rectilinear, 2 walls, 5 mm brim, ironing off, no supports. Do not flip the part: the plate side is the front.
4. Re-check Private after saving; add a ledger line under 3794011.
5. Use no logo render as a public cover. Replace the cover with Scott's real photo of the lit panel when he sends one.

## Checks (Claude, Dec 22)
- Both parts watertight; mesh gate passed (dark part is 3 bodies on purpose: the plate plus two small islands inside the logo, held by the white layer above).
- Colour cost: 1 colour change, about +2 min.
- PrusaSlicer, one colour, these settings: about 1 h 15 min and 21 g (about 8 g black, 13 g white). Estimate only; Bambu Studio's own slice is the real number.

## Files (this folder)
| File | Bytes | MD5 |
|---|---|---|
| `panel_v4_two_colour.3mf` | 316616 | 9e4c0f21319d648b6ee538dc1dfa946f |

**Done (Dec 22):** Benson uploaded it as profile 4497181 (makerworld-uploads.md, Dec 21 line, MD5 matches). Claude removed the 3MF from this public repo; the file stays in the project folder.
