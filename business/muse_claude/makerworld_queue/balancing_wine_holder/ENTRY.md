# Balancing Wine Bottle Holder (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-19 for Scott's ask on Dec 19: "Give me 6 more prints. Keeping mondays still though."
Upload as a **Private** model (Scott's standing rule: private first).

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Balancing Wine Bottle Holder (TEST)`
4. Files and profiles:
   - Profile 1, "2 Colors - Navy / Light Gray": load `wine_holder_2colour.3mf` as it is, one object with two parts. Slot 1 navy #0C2340 (board), slot 2 light gray #C4CED3 (vine inlay). Check the preview matches the renders (gray vine, leaves and border on the front face).
   - Profile 2, "1 Color": `balancing_wine_holder.stl`, printed flat as the file sits (vine face on the plate).
   - Both: P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice each in Bambu Studio before publishing; the time below is a PrusaSlicer estimate for one colour. The part is 242 mm long, so check it sits clear of the prime tower and the front-left corner.
5. Images: `RENDER_wine_holder_with_bottle.png` (cover; caption "Render: bottle not included"), then `RENDER_wine_holder_assembly_card.png` (caption "How to set it up (render)"), `RENDER_wine_holder_front.png` (shows the OBC mark), `RENDER_wine_holder_balance_diagram.png` (caption "Balance diagram"), `RENDER_wine_holder_as_printed_foot.png`, each labelled **RENDER** (the diagram as a diagram) in the description. Replace the cover with Scott's REAL photo after his test.
6. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A wine bottle that seems to float. The neck goes through the hole and the bottle and stand balance over the foot. The hole, angle and length are worked out for a standard 750 ml bottle; slide the neck in or out until it stands. The front carries an inlaid grape vine with five leaves and curling tendrils, and a grape cluster is cut right through.

- One piece, printed flat, no supports.
- Stands about 171 mm tall at a 45-degree lean; takes a bottle with a 30 mm neck.
- About 81.8 g of PLA, about 1 h 50 min in a PrusaSlicer check (one colour).
- Two colours: navy board, light gray vine.
- A recess under the foot takes a self-adhesive felt or rubber strip (not included).
- Our mark: OBC on the front near the top.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real test. Bottle not included.

**Not claimed:** that it balances every bottle (the balance is computed for an assumed full 750 ml bottle and is unproven until a real test); use with open or part-empty bottles; the 2-colour print time; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 5603 | daa91c386c7cff0b1155be4f9aaf42de |
| `RENDER_wine_holder_as_printed_foot.png` | 1886057 | dd7c4daec1b77e6baec8259731f0e519 |
| `RENDER_wine_holder_assembly_card.png` | 494819 | 7d54ede8ab379549298df3820e39bf8f |
| `RENDER_wine_holder_balance_diagram.png` | 108182 | 6092c60189eb5fa2d61baea4b1e8bc35 |
| `RENDER_wine_holder_front.png` | 1947966 | ef4f84c5574aa9b1a025c62df9530ef6 |
| `RENDER_wine_holder_with_bottle.png` | 1896223 | f1bd84addb11313fce9b346f656b4852 |
| `balance_check.json` | 432 | aff219484cb7a21ac7ebddf201fb2455 |
| `balancing_wine_holder.stl` | 6937484 | e1b2e4a7608f7b8a4f27b41654b42d63 |
| `bottle.py` | 2178 | aeb23a797c93e0385b885b6d8c5b6b9b |
| `slicer_wine_holder.json` | 571 | 223400967e14c4c2a24964429bdeb67a |
| `source_build_wine_holder.py` | 10912 | fc79e8c1c01e7b1b936adc7c9765f828 |
| `wine_holder_2colour.3mf` | 1428767 | 466e935c2a405a7d8a43fa3ea1833005 |
