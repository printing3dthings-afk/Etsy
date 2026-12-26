# Folding Stand Hinge Test (MakerWorld upload pack, PRIVATE, TEST PIECE)

Made by Claude on Dec 26 for the folding charge-through phone stand Scott picked on Dec 26 ("yes folded first"). Queued here on Dec 26.
This is a short test piece of the stand's moving parts, not the stand itself.

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Folding Stand Hinge Test (TEST)`
4. File: `folding_stand_hinge_TEST.stl` (three print-in-place bodies on one plate, as they sit: holder frame, kickstand, shelf).
5. Profile: P1S, 0.4 mm nozzle, PLA, 0.20 mm Standard, textured PEI, **supports off**. Print it exactly as the file sits (flat, 5.2 mm tall).
6. Images: `RENDER_folded.png` (cover), then `RENDER_open_face.png`, `RENDER_open_back.png`, `RENDER_sections_locked.png`, each labeled **RENDER** in the description. Add `TEST_CARD.png` last.
7. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date), then tell Scott it's up.

## Description (draft; every claim is from FACTS.md)

A short test of the moving parts for a fold-flat phone stand that lets the phone charge upright. Print it, open it, and check each step on the test card.

- Kickstand hinged near the top that stops hard and clicks open.
- Spring catches hold it shut when folded.
- A fold-out shelf with a gap for the charging plug, stopping square to the face.
- No supports. About 32 minutes and 16 g of PLA in our slice.
- Our mark: OBC under the base.
- Designed with AI (Claude) for OnBrandCraftz. TEST piece: not yet printed; images are renders.

**Not claimed:** that the clicks feel right or survive 50 cycles before a real print proves it; the finished stand; any printer but the P1S.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `folding_stand_hinge_TEST.stl` | 142484 | 076123b33628178988d39dd92c41131a |
| `TEST_CARD.png` | 536268 | 3e1e6d58ca52d5d667ebb3dab243ac70 |
| `RENDER_folded.png` | 1982750 | 2a0f7247476b5eb227378367b78f0713 |
| `RENDER_open_face.png` | 2131385 | 4eba03154d2db228e4f53bc153efef3c |
| `RENDER_open_back.png` | 2137837 | c14421dca1d2382eeeba0f2c6dadce7c |
| `RENDER_sections_locked.png` | 123299 | e3caedc5a7e4869625cf545983772d6f |

Source: `source/coupon.py` builds the STL; `source/swing.py` is the motion check; `source/statics_v2.py` is the load check for the full-size stand.
