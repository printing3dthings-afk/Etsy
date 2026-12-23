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

## Changed again on 2026-12-22: slivers, and small names

Two things came out of putting long names through a full order (`../personalize.py`).

- **Slivers.** "Christopher & Elizabeth" exported a lettering part that was not a closed
  solid. On each "h" the cut-back left a triangle about 0.1 mm across, joined to the letter
  at one point. Every step of the lettering is now opened by 0.08 mm (`OPEN`, `glow_out`'s
  `op`), which drops anything under 0.16 mm wide. The offsets are chamfered: the first try
  used mitred ones, and they shot a spike out of the tips of every "C", which the slicer
  propped (1012 support moves; the gate caught it).
- **Small names.** Names under 4.4 mm now get the date's treatment: strokes grown 0.06 mm
  a side, standing 0.4 mm out, spaced 1.12. Before it, the slice dropped strokes 0.47 to
  0.54 mm wide: 3 flags at 3.8 mm, 15 at 3.2 mm. After it, 0 at both.

The default names are 4.6 mm, so only the sliver change touches the shipped file.

## Print

The same as v1: `standing_heart_lantern_v2.3mf` (one object, five parts, four colour
slots), matte white PLA in one colour, 0.2 mm layers, 0.4 nozzle, supports off,
textured PEI. About 3 h 2 m and 104.8 g (P1S motion model, 2026-12-22).

The file was rebuilt on 2026-12-22 with the sliver change: 1374600 bytes, MD5
`0ff5bb5c0b89a47f8f443fb5082c805b`. The Dec 21 file (1240225 bytes, MD5
`d8e0b93fd46962baba26603583e2e71f`) differs only by slivers under 0.16 mm in the lettering.

## Personalise

    python3 ../personalize.py heart "Ava & Noah" 06.21.2027 --out ~/obc_orders/<order>

One command: it checks the names, rebuilds only the lettering, runs this product's checks
on the order's own files and renders the names from the slice. See
`../PERSONALIZED_ORDERS.md`. The order folder has to be outside the repository, because a
buyer's names are customer data.

**How long a name can be.** A pair with an "&" goes on two lines, the first ending in the
"&". A line holds 13 characters at the smallest size, 3.2 mm, so the first name can be up
to 11 letters and the second up to 13. The tool refuses longer.

Checked on 2026-12-22: the default through `../check_valentine.py`, the two long pairs through the order tool, end to end.

| names | letters | parts | gate | fidelity flags | fragility | as sliced |
|---|---|---|---|---|---|---|
| Emma & James (the default) | 4.6 mm | closed | passed | 0 | 0 | reads clearly (Dec 21 picture) |
| Elizabeth & Nathaniel | 3.8 mm | closed | passed | 0 | 0 | reads clearly |
| Christopher & Elizabeth | 3.2 mm | closed | passed | 0 | 0 | reads; the round letters (e, a, o) fill in |

`images/long_names_as_sliced_RENDER.jpg` shows the two long pairs. At 3.2 mm the names can
be read but they are at the limit of a 0.4 mm nozzle: the bowls of e, a and o close up.
That is why the tool ends on "now look at the picture" and not on "send it".

Earlier, on 2026-12-21, four pairs were built and measured against the pedestal's flat
front (46 x 18 mm), before any of the changes above: "Al & Jo" (one line, 34.1 x 12.1 mm),
"Emma & James" (29.3 x 14.1), "Alexandria & Maximilian" (34.4 x 13.4) and "Christopher &
Elizabeth" (34.2 x 13.1). All fit.

Not tried: a name with no "&"; accented letters (in the font, allowed by the tool, never
built); a one-line pair between 3.6 and 4.4 mm.

## Checks (2026-12-22, default names, after the sliver change)

- parts closed, no two overlapping (`logs/parts.txt`)
- **product gate passed** (`logs/gate.txt`): watertight, one body, 0 support moves,
  0 overhang perimeters, full height, flat base, stable. Wall floor 0.8 mm, as v1
  (the 0.9 mm panes are the point); 1st percentile 0.90 mm, median 3.97 mm.
- **print fidelity: 0 flagged** (`logs/fidelity.txt`); dropped 5.36 mm3, filled 4.41 mm3,
  all of it under the review threshold.
- fragility: 0 high, 0 watch (`logs/fragility.txt`)

**Not test-printed.** The as-sliced renders are from the slicer's toolpath, the closest
thing to a print there is without one. The first print is the real check.

## Images

`images/standing_heart_lantern_v2_as_printed_front.png` is rendered from the sliced
toolpath, in example colours so the letters stand out. It shows the slicer's seam as
a thin dark line up the pedestal's left. It was made on Dec 21, before the sliver change,
which removes nothing that can be seen at that scale. `images/names_v1_v2_as_sliced_RENDER.jpg`
is v1 against v2. `images/long_names_as_sliced_RENDER.jpg` is the two long pairs. The
`_colour_` images are the design in example colours. All are renders, not photos of a print.

## Rebuild

`./build.sh cgal` writes the parts (or copy v1's frame, glass, art and lip, which are
the same). `./build.sh union` welds the one-body copy. Then run `../check_valentine.py`
on the piece `standing_heart_v2`, with the steps parts, gate, cost, 3mf, fidelity,
fragility and as_printed.
