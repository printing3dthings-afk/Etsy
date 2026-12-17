# Glow Test Tea-Light Stand: OBC file swap on model 3794011 (PRIVATE)

The tea-light stand on Sjack7 model 3794011 ("3D-Fuel Glow Test — Tea-Light Stand + Lithophane", Private) was uploaded Dec 11 without our OBC mark. Claude engraved OBC under its base on Dec 16; this is that file. Queued 2026-12-17 under Scott's rule that every print we design goes to Benson. Nothing else about the stand changed: same size (112 x 80 x 63 mm), slot, tea-light pocket and push-out hole.

## Benson: what to do
1. Model **3794011** stays **Private**. The logo panel stays Private until 3D-Fuel says OK in writing. Do not change the logo panel profile (4373389).
2. In profile **"Tea-Light Stand — Standard" 4373373**, replace the stand file with `tealight_stand_obc.stl`. Same settings as before: 0.20 mm, 3 walls, 15% infill, no supports, flat on its base. Slice in Bambu Studio and check the preview shows no supports.
3. Add `RENDER_stand_bottom_OBC.png` as an image, captioned "Underside with our OBC mark (render)".
4. The assembly card for this piece shows 3D-Fuel's logo, so it is not in this public repo. It is in the OnBrandCraftz project files at `versus_reel/RENDER_3dfuel_glow_stand_assembly_card.png`. If you can't reach that folder, leave the card off and say so in the ledger line; Scott can add it.
5. Re-check that the model and both profiles still read **Private** after saving (MakerWorld has flipped profiles Public on publish before).
6. Add a line under the 3794011 entry in `business/muse_claude/makerworld-uploads.md`: stand file replaced with the OBC version, date.

## Checks (Claude, Dec 17)
- Mesh gate: PASSED. The only overhang flagged is the 0.6 mm-deep OBC engraving's ceiling, as on every model.
- PrusaSlicer, P1S 0.20 mm, no supports: clean (no supports, no overhang perimeters, full height), 45.2 g, about 1 h 8 min. Estimate only.
- The bottom render reads OBC the right way round.
- Not printed.

## Files
| File | Bytes | MD5 |
|---|---|---|
| `tealight_stand_obc.stl` | 106484 | 6661f343cf8bfc823a0e2f31f51f07dc |
| `RENDER_stand_bottom_OBC.png` | 1488787 | 63c649223fd33e20e1c5c75d179bae46 |
