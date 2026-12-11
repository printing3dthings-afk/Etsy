# 3D-Fuel glow stand, FACTS (2026-12-11)

- **Not printed yet.** Nothing here is a photo.
- **Not sliced with `tools/bambu_slice.py`:** Bambu Studio was not installed in the session that made it, so no print time or filament weight is quoted.

## What it is
- Base 112 x 80 x 8 mm. Slot 101 x 3.4 mm, 5 mm deep, 10 mm in from the front edge, for a 100 x 60 x 3 mm lithophane panel (5 mm of the panel sits in the slot).
- Tea-light pocket 41 mm across, 4 mm deep. Tea-light centre is about 32 mm behind the panel.
- 14 mm push-out hole under the pocket.
- Back reflector: half ring, 61.2 mm inside diameter, 2.4 mm wall, 55 mm tall above the base. Top and sides open for air.

## Tea-light fit (sources, not a test fit)
- Standard tea light: about 38 mm across, 16 mm high (Wikipedia, "Tealight").
- LED tea lights are sold at about 1.4–1.5 in across. The 41 mm pocket leaves room for both. Not yet test-fitted.
- Battery LED tea light only, never a real flame (Design Standard check 7). 3D-Fuel's own page says its PLA+ softens around 55–60 °C.

## Checks
- `tools/mesh_gate.py --overhang`: PASSED (closed, one body, 75.66 cm³, 0 cm² past 55°).
- `lithophane_panel_3dfuel_3tone.stl` passes `tools/mesh_gate.py`: 100 x 60 x 3 mm, closed, one body, 17.31 cm³.

## Logo panel
- Made from the 3D-Fuel logo file Scott uploaded Dec 11. Tagline and ® removed.
- Thickness by colour: green 0.8 mm, orange 1.4 mm, blue 2.0 mm, background 3.0 mm. Thinner glows brighter.
- It is 3D-Fuel's logo: keep it private on MakerWorld until 3D-Fuel says OK.
