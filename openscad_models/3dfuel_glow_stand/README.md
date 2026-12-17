# 3D-Fuel glow test: tea-light stand (and logo lithophane panel)

Made Dec 11, 2026 for the 3D-Fuel Versus Reel (Snow White vs Brightest White PLA+).

## Files
| File | What it is |
|---|---|
| `tealight_stand.stl` | Stand: 112 x 80 x 63 mm. Slot for a 100 x 60 x 3 mm panel, pocket for a 38 mm LED tea light, push-out hole, curved back reflector. |
| `lithophane_panel_3dfuel_3tone.stl` (kept in the OnBrandCraftz project files, `versus_reel/`, not in this public repo) | 3D-Fuel logo lithophane, 100 x 60 x 3 mm. Each logo colour is its own thickness. Already mirrored: print it front face down. |
| `src/lithophane_kit.py`, `src/tiered_panel.py` | Python that builds the stand and the panels (trimesh + manifold3d). |

The `.3mf` copy and the preview render are in the OnBrandCraftz project files (`versus_reel/`), because they could not be uploaded to this repo's large-file storage from the session that made them. The STL is all MakerWorld needs.

## Our mark
OBC is engraved under the stand's base (Russo One, 9 mm caps, 0.6 mm deep, mirrored to read right from underneath), added Dec 16 with `src/add_obc_to_stand.py`. The panel carries no mark: on a two-part item the mark goes on the larger part, and the panel's bed face is the face that lights up.

## Print settings
**Stand:** any opaque filament that is not from 3D-Fuel (so it can't change the test). 0.2 mm layers, 3 walls, 15% infill, no supports. Prints flat on its base.

**Logo panel:** print it twice, once in Snow White and once in Brightest White, with exactly the same profile:
- flat, front face down on a smooth plate
- 0.12 mm layers, 100% infill, 240 °C (3D-Fuel's starting point), no ironing
- same plate position for both
- thicknesses: green parts 0.8 mm (brightest), orange 1.4 mm, blue 2.0 mm, background 3.0 mm

**Estimated times (PrusaSlicer with P1S speeds, Dec 16; Bambu Studio's own number will differ):** panel about 40 min and 21 g each; stand about 1 h 6 min and 49 g each. Two stands on one plate is about 2 h 10 min.

**Light:** battery LED tea light only, never a real flame. 3D-Fuel says its PLA+ softens around 55–60 °C. Use the same LED tea light in both stands.

## MakerWorld
Upload as **private** first (house rule).
- Stand: fine to make public when Scott says.
- Logo panel: it is 3D-Fuel's logo. Keep it private until 3D-Fuel says OK in writing.
