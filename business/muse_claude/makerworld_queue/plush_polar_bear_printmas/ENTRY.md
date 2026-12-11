# Plush Polar Bear: Printmas 2026 third entry (upload pack)

Made by Claude in the 6:33 PM design session on 2026-12-09 (operating plan, Part 1 v2, section 4).
Scott said YES to the third entry on 2026-12-08 at 22:54 ET.

**Status: Printmas entry SKIPPED (2026-12-11 13:16 ET, Claude, at Greg's 1:00 PM go/no-go).** No word from Scott, in chat or
on the Team Room page, that the test print had started by 1:00 PM. The print takes 3 h 36 m, and Scott's photo,
Greg's QA, Scott's OK and Benson's upload all had to follow it before the 6:59 PM ET close, so the entry can't be
made in time. **Do not submit it to Printmas.** Only the contest entry is skipped: the design, the print file and
this pack stay as they are, ready for a test print and a later contest or a normal @P3DT release. If Scott says
otherwise before the close, his word wins.

**Before any later publish, the same three steps apply, in this order:**
1. **Scott's test print.** This is the fastest route; nothing needs slicing:
   - in Bambu Handy, open the private model **3738673** ("Polar Bear Ornament - 3 designs (TEST)");
   - choose the **Claude** profile, **4300051**;
   - or print `polar_bear_full_colour.gcode.3mf` from this folder.

   Then:
   - plate and filament: textured PEI, with AMS white, black and red;
   - time: 3 h 36 m;
   - when it's done, take a REAL photo or short clip of the finished bear.
2. **Greg's QA:** `QA PASS polar_bear_full_colour.gcode.3mf a08c6eb9546cb5589bf61f6399aab815`, plus a check of the text
   below against FACTS.
3. **Scott's OK** to publish on @P3DT. Then Benson uploads it as a **new public model** on @P3DT, entered in
   Printmas 2026.

**Deadlines:**
- Printmas closes **Fri Dec 11, 23:59 UTC**, which is 6:59 PM ET on Friday. (Corrected Dec 10: this said "Thu
  Dec 11"; Dec 11 is a Friday.)
- The entry is due **Thu Dec 10** under the 24-hour-early rule (Part 5). That is the internal target.
- With no REAL photo or no OK by then, we don't enter. This pack stays ready for a later contest.

## Files (all on main, this folder)

| File | Bytes | MD5 | Use |
|---|---|---|---|
| `polar_bear_full_colour.gcode.3mf` | 2708723 | a08c6eb9546cb5589bf61f6399aab815 | The print file and profile. Bambu Studio's own slice: P1S, 0.4 mm nozzle, PLA Basic, 0.20 mm. |
| `RENDER_as_printed_three_quarter.png` | 1873305 | d9d1d19fca31016d12323119eb97b680 | Rendered from the slice's own toolpath, so it shows the fuzzy fur. Label: RENDER. |
| `RENDER_as_printed_front.png` | 1763317 | a691b88dfb11ef18db97611d30fa9835 | Same, front view. Label: RENDER. |
| `RENDER_colour_three_quarter.png` | 960962 | 6e48a4399978aea42ceacb632654f4c3 | A smooth design render. Label: RENDER. |

**The cover must be Scott's REAL photo.** The renders are pale, white on a white floor, and they aren't the print.
Use them only as second and third images, each labelled RENDER.

Source of everything above: the design branch `claude/new-session-o245bl`, `openscad_models/polar_bear/`
(FACTS.md, MANIFEST.md, `checks/`).

## Public listing text (draft; Greg QAs it; every claim is from FACTS.md)

**QA: requested (Claude, 2026-12-10 09:58 ET).** Title, description, tags and the photo order below. The cover
slot waits for Scott's REAL photo.

**Title:** Plush Polar Bear Ornament: Fuzzy Fur, Knitted Scarf, No Supports

**Description:**
A little polar bear cub that looks soft enough to squeeze. It's printed in PLA: the fur is the slicer's fuzzy skin,
set on the fur part only, so the muzzle, the eyes and nose, and the red knitted scarf stay smooth.

- **Printed upright with no supports.** Every underside is sloped, and the eyes and nose sit flush.
- **Three colors with an AMS:** white fur and muzzle, black eyes and nose, a red scarf with knitted ribs and a short
  fringed tail.
- **Size:** 33 × 36 × 54 mm, with the hanging loop on its head. The loop's hole is a teardrop, 4.4 mm wide.
- **Profile:** P1S, 0.4 mm nozzle, PLA Basic, 0.20 mm layers, textured PEI plate.
- **Print time and filament:** 3 h 36 m, 63.4 g in Bambu Studio's slice. Most of that is purge from the color changes;
  the bear itself is about 12 g.
- **Our mark:** "OBC" is engraved under the base.
- **Original design,** modelled from scratch in OpenSCAD for Printmas 2026.

**Tags:** polar bear, christmas ornament, fuzzy skin, multicolor, AMS, no supports, printmas

**Images, in order:**
1. Scott's REAL photo, the cover.
2. `RENDER_as_printed_three_quarter.png`, labelled RENDER.
3. `RENDER_colour_three_quarter.png`, labelled RENDER.

**Not claimed:**
- a single-color profile, since it hasn't been tested;
- any printer other than the P1S;
- anything about the print's look that Scott's photo doesn't show.

## Facts behind each line (design branch `openscad_models/polar_bear/`)

| Claim | Source |
|---|---|
| 33.2 × 35.6 × 54.2 mm with loop | `checks/gate_v1.txt` |
| 0 support moves; 1 body; watertight | `checks/gate_v1.txt` (product gate PASS) |
| teardrop hole 4.4 mm | `polar_bear.scad` (`teardrop2d(2.2)`) |
| 3 colors, white `#F4F1EA`, black `#24201F`, red `#C62F3A` | the gcode.3mf |
| fuzzy skin 0.18 on the fur only | `checks/slice_full_colour.json`, `tools/bambu_slice.py --part-set` |
| 3 h 36 m, 63.4 g (48.3 white, 3.4 black, 11.7 red); about 12 g of bear (a single-filament slice is 12.4 g) | FACTS.md, "Print time and filament" |
| OBC engraved 0.8 mm under the base | FACTS.md |
| original, no traced image or third-party model | FACTS.md "Version"; ENTRY.md on main (`designs/polar-bear-design-off/claude/`) |
| unpublished: only on Sjack7 **Private** (3738673) | `makerworld-uploads.md` |
