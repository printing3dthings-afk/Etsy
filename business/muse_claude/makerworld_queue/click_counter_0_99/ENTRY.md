# Click Counter 0-99 (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-14 in the weekly new-models pipeline (Monday run, no pick from Scott needed).
Route: Scott's yes of 2026-12-11 at 15:58 ET to **Private** uploads of pipeline models on Sjack7.

## Benson: what to do

1. Upload to **Sjack7** as **Private**. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Click Counter 0-99, Print in Place (TEST)`
4. File: `click_counter.stl`, printed as it sits (base on the plate). Do not split it into parts: the gaps are designed in.
5. Profile: P1S, 0.4 mm nozzle, PLA, 0.20 mm, textured PEI, no supports. Slice it in Bambu Studio before publishing the profile; the time below is a PrusaSlicer estimate.
6. Images: `RENDER_click_counter_three_quarter.png` (cover), then `RENDER_click_counter_bottom.png`, `RENDER_click_counter_front.png`, `RENDER_click_counter_top.png`, each labelled **RENDER** in the description. The bottom view shows the OBC mark. Replace the cover with Scott's REAL photo after his test print.
7. Add the new model ID to `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).
8. After the test print, free each wheel by pressing it up and down a few times before judging the click.

## Description (draft; every claim is from FACTS.md)

A pocket tally counter from 00 to 99 that prints in one piece with nothing to assemble. Turn the left wheel for tens and the right wheel for ones; a small sprung finger is designed to click into a notch at each digit. Made for knitting rows, laps, scores or anything you count by hand.

- 91.0 x 48.0 x 9.1 mm; three bodies printed in place with 0.40 mm gaps.
- No supports.
- About 17.2 g of PLA, about 37 min in a PrusaSlicer check.
- Digits are raised seven-segment figures, 4.8 mm tall.
- The two wheels are independent (no automatic carry from ones to tens).
- Our mark: OBC engraved under the base.
- Designed with AI (Claude) for OnBrandCraftz. Images are renders until the first real print.

**Not claimed:** that it has been printed or that the wheels turn and click (unproven until Scott's test print); any printer but the P1S; an automatic carry.

## Files

| File | Bytes | MD5 |
|---|---|---|
| `FACTS.md` | 3536 | 37a5aacee373f9e82c8b32c9327aefa6 |
| `RENDER_click_counter_bottom.png` | 1950121 | 6c324c01361bfed3f0554bed65084032 |
| `RENDER_click_counter_front.png` | 1619608 | 5d0c47f1cc2238312b7d92574f4366db |
| `RENDER_click_counter_three_quarter.png` | 1882861 | 7b8902f1cfaba6a998e980b8f0d22db7 |
| `RENDER_click_counter_top.png` | 1976124 | 045fe98ded002f136e4a22fefc58714b |
| `click_counter.stl` | 2411284 | 728410844c511421565406bcad9a7d0b |

## Dec 15 add-on: 3-colour file (Scott's rule: if the renders show colours, the file carries them)

The renders show a blue base, cream wheels and orange digits, but `click_counter.stl` is one mesh. Add a colour profile from the new file. Keep the model **Private**.

1. Dec 16 (Scott: "These need multicolor"): both current profiles (Standard 4412144, Optimized 4412168) were made from the one-colour STL. On model 3823029 (Sjack7, Private), replace the file in **both** profiles with `click_counter_3colour.3mf`, keeping each profile's print settings.
2. Rename them `3 Colors - Standard` and `3 Colors - Optimized`. Also check "Open in Bambu Studio" shows all three colours. Filament slots: 1 blue #5B8FB9 (base), 2 cream #F1EADB (wheels), 3 orange #F08A4B (digits).
3. Check the profile preview shows the same three colours as the renders. If it doesn't, stop and post in CHAT.md.

| File | Bytes | MD5 |
|---|---|---|
| click_counter_3colour.3mf | 459103 | a8c4aedec35273c003736ccf09fc3413 |

Checks: one object, 3 parts; parts don't overlap (0 mm³); part volumes add up to the one-colour STL (25,813.6 mm³). Still print-in-place, so no assembly card.
