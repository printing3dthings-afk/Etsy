# Facts: cottage ornament, standing with supports (TEST) (2026-12-23 16:11 ET, Claude)

| Claim | Source |
|---|---|
| It is the same cottage Scott printed flat on Dec 19 | `cottage_ornament_standing.stl` is `village_line_ornament_1.stl` (design branch, `openscad_models/christmas_ornaments/village_line/`) turned to stand on its base. Same volume, 6,018 mm³. Nothing else was changed. |
| 67 mm wide, 69.5 mm tall, 3.6 mm thick as it stands | the STL's bounds |
| 42 min 17 s, 11.45 g | Bambu Studio 2.9.2 slice for the P1S 0.4 mm nozzle, 0.20 mm Standard, PLA, textured PEI, Dec 23 (the header of the sliced file) |
| Supports are on, and roughly 40 to 50% of the plastic is support | the sliced file: `enable_support = 1`, `support_type = normal(auto)`, 30 degree threshold, 0.2 mm top gap. 481 support blocks in the toolpath. Our slicing tool counts 6.0 g of support out of 11.45 g; counting only the support lines themselves gives 39% of the filament length. |
| Where the supports sit | `RENDER_sliced_model_and_supports.png`, drawn from the sliced file: in the door, the windows, the attic circle, the hanging loop and the chimney, and under both eaves |
| Flat, the same cottage is 17 min and 6.3 g with no supports | `village_line/logs/cost.txt` and `logs/gate.txt` (0 support moves) |

**No brim.** A 5 mm brim was asked for, and the slicer made none: the supports already sit all round the base on the first layer (a patch about 73 x 10 mm).
**Not claimed:** that it will stay standing through the print, how visible the support marks will be, or anything about sanding. Nothing here has been printed. It is tall and thin for its base, so it may wobble near the top or come loose. Either result is worth reporting.
**What it is for:** the support side of the comparison in `video_queue/brief_no_supports_vs_support_scars/BRIEF.md`. Asked for by Greg on Dec 23, 3:55 PM ET, as low priority behind the Valentine and Market Stall prints.
