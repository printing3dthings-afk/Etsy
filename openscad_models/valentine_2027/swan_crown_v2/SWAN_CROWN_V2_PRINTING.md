# Swan Crown Love Lantern v2 — printing notes

v2 changes one thing: **the names and the date on the plinth**. Every other part is
v1's, file for file (frame, glass, art, lid and crown are copies of v1's exports, and a
test checks it). v1 is untouched in `../swan_crown/`. Read
`../swan_crown/SWAN_CROWN_PRINTING.md` for the lantern itself.

## Why v2 (2026-12-23)

Wiring the Swan Crown into the order tool (`../personalize.py`) meant putting long names
through a slice for the first time. v1's lettering did not hold up
(`images/names_v1_v2_as_sliced_RENDER.jpg`, both rows rendered from the sliced toolpath):

| v1 order | letters | result |
|---|---|---|
| "Emma & James" | 5.4 mm, one line | names read; the date's 2s do not |
| "Olivia & Benjamin" | 3.8 mm, one line | closes into blocks. Print fidelity flagged nothing: the model itself was already closed up |
| "Christopher & Elizabeth" | 4.6 mm, two lines | **failed the product gate**: the slicer wanted 1,081 support moves under the letters |
| "Bartholomew & Alexandria-Josephine" | 3.2 mm, two lines | unreadable |

Same cause as on the Standing Heart: a hairline serif, grown 0.25 mm and standing
1.0 mm out, on letters this small. v2 uses the Standing Heart v2's lettering.

One more thing came out of measuring the wrapped parts. v1's rows, with two-line names,
put the tops of the tall letters 0.9 mm above the plinth's upright face, onto the
shoulder where nothing is behind them. v2's rows keep every letter on the upright face.

## What changed

| | v1 | v2 |
|---|---|---|
| font | Playfair Display, grown 0.25 mm | Montserrat ExtraBold, not grown |
| names stand out | 1.0 mm | 0.6 mm (0.4 mm under 4.4 mm letters) |
| date stands out | 1.0 mm | 0.4 mm, its strokes grown 0.12 mm |
| one line | up to 6.0 mm, down to 3.6 mm | up to 5.6 mm, down to 4.0 mm |
| two lines | up to 4.6 mm | 4.0 mm, rows lower so the tops stay on the upright face |
| smallest letters built | 3.2 mm | 4.0 mm |
| lettering build (CGAL) | 12 to 20 minutes | 4 to 6 minutes |

## Names: what fits

- **Up to 14 characters on a line,** counting spaces, hyphens and the "&".
- A pair with an "&" of up to 14 characters in all stays on one line ("Emma & James",
  "Olivia & Henry"). Longer, it breaks after the "&" and each name gets its own line:
  the first name up to 12 letters (the " &" takes two), the second up to 14.
- Every accepted order has letters of 4.0 mm or more. The order tool refuses anything
  smaller. 3.3 mm was built ("Anne-Marie & Christopher-James", before the rows were
  redone): every check passed and the picture did not read, with e's filled in and an
  "i" reading as an "l".
- On two lines the rows are close: a tail (g, j, p, y) can touch the row below it.

## Print

Same as v1: `swan_crown_lantern_v2.3mf`, three objects on one plate (drum, lid, crown),
matte white PLA in one color on every part, 0.2 mm layers, supports off, textured PEI.
Sliced alone on the P1S motion model: drum 1 h 26 m and 46 g, lid 23 m and 14 g,
crown 11 m and 4 g (`logs/cost.txt`).

## Personalize

    python3 ../personalize.py swan "Ava & Noah" 06.21.2027 --out ~/obc_orders/<order number>

See `../PERSONALIZED_ORDERS.md`. By hand it is `NAMES=... DATE=... ./build.sh cgal`, then
`./build.sh union` and `python3 ../check_valentine.py swan_crown_v2`.

## Checks (2026-12-23)

The product's own check script on the default names ("Emma & James", 4.7 mm, one line):

- parts closed, no two overlapping, per print and as they stand together
- **product gate passed on the drum, the lid and the crown:** one body each, 0 support
  moves, 0 overhang perimeters, full height. Wall floor 0.8 mm for the 0.9 mm glass, as on
  v1. Wall thickness, 1st percentile / median: drum 0.90 / 1.61 mm.
- print fidelity: **drum 0 flagged** (v1's drum had 1, a hairline in the names), lid 0,
  crown 6. The crown is v1's file and its six are v1's, explained in v1's notes.
- fragility: 0 high, 0 watch on all three

Orders through `personalize.py` (drum only; each one: parts, gate, print file, print
fidelity, fragility, then the names read from the as-sliced picture):

| Names | Layout | Letters | Checks | As sliced |
|---|---|---|---|---|
| Emma & James | one line | 4.7 mm | pass, 0 flagged | reads clearly |
| Al & Jo | one line | 5.6 mm, the largest | pass, 0 flagged | reads clearly |
| Olivia & Henry | one line, 14 characters | 4.0 mm | pass, 0 flagged | reads; the e fills in |
| Christopher & Elizabeth | two lines | 4.0 mm | pass, 0 flagged | reads; the e's fill in |
| Maximilian & Elizabeth-Anne | two lines, 14 on the second | 4.0 mm | pass, 0 flagged | reads; the e's fill in |

Fragility was 0 high, 0 watch on all five. On every one the tallest letter ends at or
under y = 14.33 in the flat part, inside the upright face (14.4), and the widest line is
54.9 mm of the 56 mm allowed.

**At 4.0 mm the lowercase e closes up** into a solid round, as it does on the Standing
Heart's smallest names. The names still read. A listing should not promise crisp small
letters. A lighter weight of the same font for names under 4.4 mm might keep the e open;
that is not tried.

## Images and guide

`images/` holds renders of the model, not photos of a print: the color renders, the
as-printed renders of each of the three prints (from the sliced toolpath), and
`names_v1_v2_as_sliced_RENDER.jpg`.

`guide/Swan_Crown_Lantern_Guide.pdf` is v1's assembly guide rebuilt from v2's parts
(`guide/render_guide.py`, `guide/build_guide.py`), so its pictures show v2's lettering.
The steps are unchanged.

The listing set (`../lantern_listing/`) was re-rendered from v2's parts the same day.

## Not done

- **Not test-printed.** Neither v1 nor v2. Every picture here is a render.
- No night render of v2 on its own in `images/`: the lettering does not glow, and the
  listing set's lit pictures were re-rendered from v2's parts.
- A Swan Crown order has not been timed on an idle machine. One run end to end took 33
  minutes with four other heavy jobs on the same four cores.
