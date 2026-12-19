# Hinged Ring Box (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-19 for Scott's ask on Dec 19: "Give me 6 more prints. Keeping mondays still though."
Upload as a **Private** model (Scott's standing rule: private first).

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Hinged Ring Box (TEST)`
4. Files and profiles:
   - Profile 1, "2 Colors - Navy / Light Gray": load `hinged_ring_box_2colour.3mf` as it is: two objects (the box, which is the base and lid joined by the hinge, and the ring insert). Slot 1 navy #0C2340 (base, lid), slot 2 light gray #C4CED3 (gem inlay on the lid, insert). Check the preview matches the renders (gray gem and border on the lid, gray insert).
   - Profile 2, "1 Color": `hinged_ring_box.stl` and `ring_insert.stl` on one plate. Load `hinged_ring_box.stl` as **one object and do not split it**: its two bodies are the hinged base and lid and must stay exactly where they are.
   - Print the box as the file sits: open flat, lid behind the base, both cavities facing up. The insert prints upright.
   - Both: P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice each in Bambu Studio before publishing; the time below is a PrusaSlicer estimate for one colour.
5. Images: `RENDER_ring_box_closed.png` (cover), then `RENDER_ring_box_assembly_card.png` (caption "How to put it together (render)"), `RENDER_ring_box_open.png`, `RENDER_ring_box_back_hinge.png`, `RENDER_ring_box_as_printed.png`, `RENDER_ring_box_bottom_OBC.png` (shows the OBC mark), each labelled **RENDER** in the description. Replace the cover with Scott's REAL photo after his test print.
6. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)

A gift box for a ring, printed in one go with its hinge already in place. The lid carries an inlaid gem outline and border, fluted walls run unbroken across both halves, and a faceted gem with sun rays is raised inside the lid. A cushion insert with a ring slot drops into the base, and the lid skirt closes over a lip with a light catch at the front.

- Closed 50 x 50 x 38 mm, plus a 6.8 mm hinge spine at the back.
- Print-in-place cone hinge; no supports, no assembly beyond dropping in the insert.
- Fully open, the lid lies flat behind the box.
- About 42.0 g of PLA for the box and insert, about 1 h 45 min in a PrusaSlicer check (one colour).
- Two colours: navy box, light gray gem inlay and insert.
- Our mark: OBC engraved under the base.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real print. Ring not included.

**Not claimed:** that the hinge turns freely or the catch holds (unproven until a print); fit for every ring size; the 2-colour print time; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 5247 | 01864af55b92249bcf0758ce17a1f21c |
| `RENDER_ring_box_as_printed.png` | 2064216 | 813a95191e6ad3e4a06368872eb9851c |
| `RENDER_ring_box_assembly_card.png` | 668753 | a7e2df6a74343c6ea0a357f12ce348b3 |
| `RENDER_ring_box_back_hinge.png` | 2234466 | d5649667f62b15d481a087c0b317002b |
| `RENDER_ring_box_bottom_OBC.png` | 2062491 | 53625afdc8289bf922170ef1dcd7eb5e |
| `RENDER_ring_box_closed.png` | 2236306 | 11ba08a9f92c40c4d08f152e917c357c |
| `RENDER_ring_box_open.png` | 2163568 | 802aed71b3a0797769eeaf83f8ae0eb1 |
| `hinged_ring_box.stl` | 6639684 | af30b8e8839453c72345e0f74d5d6c35 |
| `hinged_ring_box_2colour.3mf` | 1204175 | 4d017c136a3101613daf5e131a8c8863 |
| `ring_insert.stl` | 424084 | 310f4142c6a5ae46ed2f4bfa26313c0b |
| `slicer_ring_box_plate.json` | 574 | 72fceaced9bd5b474024f04033b5d0c4 |
| `source_build_ring_box.py` | 11759 | 1e6bd194bbea1d48ebae05e892e4d56e |
| `swing_check.json` | 1702 | 7a536322d268c28db0261838bb3be60c |
