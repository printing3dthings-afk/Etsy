# Standing Heart Love Lantern v2 — printing notes

v2 changes one thing: **the names and the date**. Every other part is v1's, file for
file (frame, glass, art and lip are copies of v1's exports). v1 is untouched in
`../standing_heart/`. Read `../standing_heart/STANDING_HEART_PRINTING.md` for the
lantern itself.

## Why v2 (2026-12-21)

Testing the personalising before a listing called the lantern "personalized", the
as-printed render of v1 showed "Emma & James" as a bar with notches, and the 2s in
the date read as 1s. `images/names_v1_v2_as_sliced_RENDER.jpg` sets v1 (top) against
v2 (bottom), both rendered from the sliced toolpath.

The cause is how raised letters print on an upright wall. To need no supports, each
letter's underside is cut back as it comes out of the wall, 1.6 mm for every 1 mm it
stands out (`glow_out`). v1's letters stood 1.0 mm out, were 3.6 to 4.6 mm tall, and
were Playfair Display, a serif with hairlines. The cut took most of every thin stroke.

## What changed

| | v1 | v2 |
|---|---|---|
| font | Playfair Display, grown 0.25 mm | Montserrat ExtraBold, not grown |
| names stand out | 1.0 mm | 0.6 mm |
| date stands out | 1.0 mm | 0.4 mm, its strokes grown 0.12 mm |
| "Emma & James" | one line at 4.0 mm | two lines at 4.6 mm |
| a letter, measured | about 0.87 of its size wide | about 0.98 (1.0 used) |

The wider font means a pair goes to two lines sooner: any pair with an "&" whose
single line would need letters under 3.6 mm. A short pair ("Al & Jo") stays on one
line at 6.0 mm.

## Print

The same as v1: `standing_heart_lantern_v2.3mf` (one object, five parts, four colour
slots), matte white PLA in one colour, 0.2 mm layers, 0.4 nozzle, supports off,
textured PEI. About 3 h 3 m and 104.8 g (P1S motion model, 2026-12-21).

## Personalise

    NAMES="Ava & Noah" DATE="06.21.2025" ./build.sh cgal
    NAMES="Ava & Noah" DATE="06.21.2025" ./build.sh union

Only the text part depends on the names. On its own it builds in about a minute and a
half (`openscad -D 'part="text"' ...`), where v1's took thirteen.

Four pairs were built and measured against the pedestal's flat front (46 x 18 mm).
These were measured before the date was thickened and set back, which changes the
date's line only:

| names | lines | lettering fits in | each letter its own shape |
|---|---|---|---|
| Al & Jo | one | 34.1 x 12.1 mm | yes |
| Emma & James | two | 29.3 x 14.1 mm | yes |
| Alexandria & Maximilian | two | 34.4 x 13.4 mm | yes |
| Christopher & Elizabeth | two | 34.2 x 13.1 mm | yes, but the part exported open (see below) |

**Not solved:** "Christopher & Elizabeth" built as a part that isn't a closed solid.
It was not sliced, so whether it prints is not known. Every personalised order needs
the parts check and the gate run on its own file before it is sent. Also not tried:
names with no "&", one very long name, accented or non-Latin letters.

## Checks (2026-12-21, default names)

- parts closed, no two overlapping (`logs/parts.txt`)
- **product gate passed** (`logs/gate.txt`): watertight, one body, 0 support moves,
  0 overhang perimeters, full height, flat base, stable. Wall floor 0.8 mm, as v1
  (the 0.9 mm panes are the point); 1st percentile 0.90 mm, median 3.97 mm.
- **print fidelity: 0 flagged** (`logs/fidelity.txt`). The first build of v2 had 10
  flags, all in the date: slivers 0.4 to 0.53 mm wide dropped from its digits. Growing
  the date's strokes 0.12 mm cleared them, and standing it 0.4 mm out instead of 0.6
  sharpened the digits' bottoms in the as-printed render.
- fragility: 0 high, 0 watch (`logs/fragility.txt`)

**Not test-printed.** The as-printed render is from the slicer's toolpath, the closest
thing to a print there is without one. The first print is the real check.

## Images

`images/standing_heart_lantern_v2_as_printed_front.png` is rendered from the sliced
toolpath, in example colours so the letters stand out. It shows the slicer's seam as
a thin dark line up the pedestal's left. `images/names_v1_v2_as_sliced_RENDER.jpg` is
the before and after. Both are renders, not photos of a print.

## Rebuild

`./build.sh cgal` writes the parts (or copy v1's frame, glass, art and lip, which are
the same). `./build.sh union` welds the one-body copy. Then run `../check_valentine.py`
on the piece `standing_heart_v2`, with the steps parts, gate, cost, 3mf, fidelity,
fragility and as_printed.
