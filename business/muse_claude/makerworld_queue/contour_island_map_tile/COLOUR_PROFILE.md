# Contour Island: 4-colour file (Dec 16, replaces the Dec 15 5-colour plan)

Scott, Dec 16: "No do 4". The file is `contour_island_4colour.3mf`: the same island cut by height into 4 parts, each on its own filament slot, so it prints in colour on one 4-slot AMS with no layer-slider edits and no hand swaps.

| Slot | Colour | Part | Height |
|---|---|---|---|
| 1 | blue #4A90C2 | sea, base | 0 to 3.05 mm |
| 2 | sand #E8D9B0 | shore, frame top, compass rose | 3.05 to 5.05 mm |
| 3 | green #6FA35A | forest (now runs up to the snow) | 5.05 to 12.05 mm |
| 4 | white #FFFFFF | snow cap | 12.05 to 17 mm |

The gray rock band is gone (it was the 5th colour); green now runs to 12 mm. Cuts sit 0.05 mm above the 1 mm terraces so no cut lies on a terrace face; at 0.2 mm layers the colour still changes at 3.0, 5.0 and 12.0 mm.

Checks: 4 watertight parts, 0 mm³ overlap between any two, part volumes add up to the one-colour STL (88,218 mm³). Built by `model_pipeline/tools/split_island_4colour.py`. Not test printed.
