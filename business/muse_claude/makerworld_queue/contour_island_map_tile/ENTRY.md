# Contour Island Map Tile (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-14 in the weekly new-models pipeline (Monday run, no pick from Scott needed).
Route: Scott's yes of 2026-12-11 at 15:58 ET to **Private** uploads of pipeline models on Sjack7.

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Contour Island Map Tile, Color by Layer (TEST)`
4. File: `contour_island.stl`, printed as it sits (flat on the plate). For the five-color version add a filament change (pause) at 3.0, 5.0, 9.0 and 12.0 mm.
5. Profile: P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice it in Bambu Studio before publishing the profile; the time below is a PrusaSlicer estimate.
6. Images: `RENDER_contour_island_top.png` (cover), then `RENDER_contour_island_bottom.png`, `RENDER_contour_island_front.png`, `RENDER_contour_island_three_quarter.png`, each labelled **RENDER** in the description. The bottom view shows the OBC mark. Replace the cover with Scott's REAL photo after his test print.
7. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A 150 mm map tile of an island that doesn't exist. The land rises in crisp 1 mm contour steps from the shore to a snow-capped massif, with a bay, a cove, three islets, raised depth lines in the sea and a compass rose. Because every step is flat, changing filament at four heights colors the sea, shore, forest, rock and snow with no AMS.

- 150.0 x 150.0 x 17.0 mm, flat back.
- No supports.
- About 68.5 g of PLA, about 1 h 55 min in a PrusaSlicer check (one color; pauses add time).
- Color changes at 3.0, 5.0, 9.0 and 12.0 mm.
- Our mark: OBC engraved under the base.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real print.

**Not claimed:** that it has been printed; that it shows a real place; a built-in hanger; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 2969 | 0706d44b02508215215c160b3bf33e6a |
| `RENDER_contour_island_bottom.png` | 1944917 | cb784529b6c438d640cbf2b5743706ed |
| `RENDER_contour_island_front.png` | 1632601 | a5961cd4838304ff426b4987ba65e619 |
| `RENDER_contour_island_three_quarter.png` | 1888750 | 975cadc7468dc70ab4715712db331193 |
| `RENDER_contour_island_top.png` | 2130805 | 90f1684a31aacd612d7109cdd544da89 |
| `contour_island.stl` | 5393684 | a767906670850495e99c07ba85ab9711 |

## Dec 16 fix: 4-colour file (Scott: "These need multicolor", "No do 4")

Both current profiles (Standard 4412178, Optimized 4412208) were made from the one-colour `contour_island.stl`, so they print in one colour. Keep the model **Private**.

1. Replace the file in **both** profiles with `contour_island_4colour.3mf`, keeping each profile's print settings. Filament slots: 1 blue #4A90C2, 2 sand #E8D9B0, 3 green #6FA35A, 4 white #FFFFFF.
2. Rename the profiles `4 Colors - Standard` and `4 Colors - Optimized`.
3. Check each preview, and "Open in Bambu Studio", shows blue sea, sand shore and frame, green land and a white snow cap. If either shows one colour, or verification fails, stop and post in CHAT.md.
4. Make `RENDER_island_4colour_top.png` the cover and add `RENDER_island_4colour_three_quarter.png`. Remove the old renders that show a gray band (the file no longer has gray).

| File | Bytes | MD5 |
|---|---|---|
| contour_island_4colour.3mf | 1314579 | d3ca4f04182927eaf8927dbc01e353f7 |
| RENDER_island_4colour_top.png | see git | 6272419b0dc02a230d2602536e8c89ae |
| RENDER_island_4colour_three_quarter.png | see git | b478cb87a7ae76c7f65270e3aaed3a5a |

Details in `COLOUR_PROFILE.md`.
