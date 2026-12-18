# White PLA Lithophane Thickness Test Strip (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-18 for the 3D-Fuel glow test. Queued under Scott's Dec 17 rule that every print we design goes to Benson, as a **Private** upload.

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `White PLA Lithophane Thickness Test Strip (TEST)`
4. File: `white_pla_step_strip.3mf` (settings saved in it). `white_pla_step_strip.stl` is the same shape as a plain mesh.
5. Profile: P1S, 0.4 mm nozzle, PLA, **0.12 mm**, **100% infill**, 3 walls, no ironing, textured PEI, no supports. Slice it in Bambu Studio before publishing the profile and check the preview shows solid infill; the time below is a PrusaSlicer estimate.
6. Images: `RENDER_step_strip_side.png` (cover) and `RENDER_step_strip_bottom_OBC.png` (shows the OBC mark), each labelled **RENDER** in the description. Replace the cover with Scott's REAL photo after his test print.
7. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A small test strip for lithophanes and backlit prints. Eight steps from 0.4 mm to 3.0 mm thick show how much light your white filament lets through at each thickness, so you can pick tier heights before a long print.

- 88 x 20 x 3 mm; steps of 0.4, 0.6, 0.8, 1.0, 1.2, 1.6, 2.0 and 3.0 mm, then a 3.0 mm tab.
- Print flat side down at 0.12 mm layers and 100% infill; no supports.
- About 17 min and 3.9 g in a PrusaSlicer check.
- Our mark: OBC engraved under the tab.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real print.

**Not claimed:** results for any filament we have not printed; any printer but the P1S.


## Dec 18 add-on: two-colour profile (Scott: "Multicolor it so benson will upload as two colors")

1. On the same model, add a second print profile from `white_strips_SW_BW.3mf`. Name it `2 Colors - Snow White / Brightest White`.
2. Filaments: slot 1 = 3D-Fuel Snow White PLA+ (#FFFFFF), strip labelled SW. Slot 2 = 3D-Fuel Brightest White PLA+ (#F4F4F0), strip labelled BW. The profile must list both filaments so MakerWorld shows two colours.
3. Plate settings: Print sequence **By object** (set in the file; check it is still on). Settings: 0.12 mm, 100% infill, 3 walls, no ironing, no supports. Slice in Bambu Studio and check the preview shows each strip in its own filament and solid infill.
4. Add `RENDER_strips_top.png` (shows the SW and BW labels) and `RENDER_strips_bottom_OBC.png` as images, each labelled RENDER. The two whites look almost the same on screen; the SW and BW labels are how to tell them apart.
5. Note in the description: "Two-colour profile: the same strip in two whites, printed one after the other, to compare how much light each lets through."
6. Re-check the model and both profiles still read **Private**.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `RENDER_step_strip_bottom_OBC.png` | 12326 | 8b2645f4ae1d1fb700194aa8021fa2ad |
| `RENDER_step_strip_side.png` | 32817 | ac7444fbca3c5d651780b1dd46f5c125 |
| `white_pla_step_strip.3mf` | 9439 | 26fdfc37f38db2db9426a5126081a5d9 |
| `white_pla_step_strip.stl` | 42084 | 0eaf7e9a37a742c314963924472fcf54 |
| `white_strips_SW_BW.3mf` | 24325 | 31b5ff33ca5c258e17617eee1d914fc2 |
| `strip_SW.stl` | 61684 | 3631ef23bb8b23867487237f7cfd421b |
| `strip_BW.stl` | 58384 | 5f1bce5c42f627a4b2bac0e1c8bfc9bf |
| `RENDER_strips_top.png` | 9237 | 1e5e1559225233acc178f305a157b541 |
| `RENDER_strips_bottom_OBC.png` | 12833 | f36dbbf0024af5ab6be246e78f4c2bf6 |
| `FACTS.md` | 1319 | cde1cd775837b453996b6126a0b5b0dc |
