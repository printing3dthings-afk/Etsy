# True-Latitude Sundial, 39.8 N (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-19 for Scott's ask on Dec 19: "Push out 6 more designs for printing and still do mondays."
Upload as a **Private** model (Scott's standing rule: private first).

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `True-Latitude Sundial 39.8 N (TEST)`
4. Files and profiles:
   - Profile 1, "2 Colors - Navy / White (AMS)": load `sundial_multicolour.3mf` as it is, one object. Slot 1 navy #0C2340 (dial), slot 2 white (details and gnomon). Check the preview: navy dial, white lines, numerals, rose, rim and gnomon.
   - Profile 2, "2 Colors - one filament change": `sundial.stl` with a filament change at **6.0 mm** in Bambu Studio's layer slider (navy below, white from 6.0 mm up), so the preview shows both colours. For printers without an AMS.
   - Both: P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice each in Bambu Studio before publishing; the time below is a PrusaSlicer estimate.
5. Images: `RENDER_sundial_cover.png` (cover), then `RENDER_sundial_top.png`, `RENDER_sundial_three_quarter.png`, `RENDER_sundial_bottom_OBC.png` (shows the OBC mark), each labelled **RENDER** in the description. Replace the cover with Scott's REAL photo after his test print.
6. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A horizontal sundial computed for latitude 39.8 N (for places near 40 degrees north). The hour lines use the standard horizontal-dial formula for that latitude, the gnomon's edge rises at 39.8 degrees, and its 5 mm thickness is built into the layout: morning lines start from its west face, afternoon lines from its east face. Roman numerals with top and bottom bars (IIII for 4, the traditional dial form), half-hour ticks, a compass rose and a sun-ray rim.

- 150 mm across; gnomon 57.6 mm tall.
- One part, no supports; two colours with one filament change.
- About 66.6 g of PLA, about 1 h 38 min in a PrusaSlicer check.
- Set it level in full sun with the gnomon's tall end pointing to true north. It shows local solar time: add an hour in daylight-saving time, and allow for your longitude and the time of year (up to about 16 minutes).
- PLA for indoors; PETG or ASA for a garden.
- Our mark: OBC engraved under the base.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real print.

**Not claimed:** accuracy against a clock (not tested); use at other latitudes; outdoor durability; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 5257 | 54e4018e086879b02fb3bb6e0d885871 |
| `RENDER_sundial_bottom_OBC.png` | 1986046 | fa3e9de5c825b3fa6d9a46aa65b9b212 |
| `RENDER_sundial_cover.png` | 2069254 | 24846ff44dcf95037e49fb84af7c9df1 |
| `RENDER_sundial_three_quarter.png` | 2060613 | 60c58ae4e8878a19fe95428af3379e83 |
| `RENDER_sundial_top.png` | 2175989 | 8f8776c146507fbb6e7dc365374f132e |
| `hour_lines.json` | 1131 | c9a2d80dabcf528baa7ffb9661789cad |
| `slice_prusaslicer_sundial.json` | 573 | 0f7cea3deb4684534348944e71eed225 |
| `sundial.stl` | 3271684 | f5931aa3b578538e0814cbba7d16cb0f |
| `sundial_multicolour.3mf` | 582466 | 40695f861a33f94bf796c769be9f0327 |
