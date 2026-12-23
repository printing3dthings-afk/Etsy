# Personalized Valentine orders: names in, checked file out

One command builds a buyer's file and runs every check on it:

    python3 personalize.py heart "Ava & Noah" 06.21.2027 --out ~/obc_orders/<order number>
    python3 personalize.py swan  "Ava & Noah" 06.21.2027 --out ~/obc_orders/<order number>

It ends on `ORDER PASS` or `ORDER FAIL`. Nothing goes to a buyer on a FAIL.

## What it does

1. **Checks the names before building.** Every character has to be in the font. The
   letters have to come out no smaller than the piece's smallest size that has been
   sliced with nothing flagged and then read (3.2 mm on the Standing Heart, 4.0 mm on
   the Swan Crown). A pair that is too long stops here with how many characters fit.
2. **Rebuilds only the lettering.** Every other part is the product's own committed
   file, copied byte for byte. On the Swan Crown that includes the lid and the crown,
   which carry no names: only the drum is gated, sliced and looked at.
3. **Runs the product's own checks on this order's files:** parts closed and not
   overlapping, the product gate on the welded body, the print file, print fidelity,
   fragility.
4. **Renders the names from the slicer's toolpath** (`names_as_sliced.png`, and a
   close-up of the names). A person reads them before the file goes out. PASS means
   "ready to be looked at", not "send it".

## Rules

- **The order folder is outside the repository.** A buyer's names are customer data
  and the repo is public. The tool refuses a folder inside it.
- **Standing Heart: one line holds 13 characters** at the smallest tested size, counting
  spaces and the "&". A pair with an "&" breaks onto two lines after it, so each name
  gets its own line: "Christopher &" is 13 and fits; "Christopher Alexander &" does not.
  So: first name up to 11 letters, second up to 13.
- **Swan Crown: one line holds 14 characters.** First name up to 12 letters, second up
  to 14. A pair of 14 characters or fewer in all stays on one line.
- Longer than that, ask the buyer for a shorter form.
- **A FAIL is not negotiable.** Fix the cause or ask for different names. Don't send a
  file that failed a check because the picture looks fine.
- **A PASS is not the end either.** The checks compare the slice with the model. They
  cannot tell whether the model's own letters read. On 2026-12-23 the Swan Crown's first
  lettering passed every check at 3.8 mm and its picture was a row of blocks. Read the
  picture.

## What is tested, and what is not

Built and checked end to end with this tool (2026-12-22): "Elizabeth & Nathaniel" at
3.8 mm and "Christopher & Elizabeth" at 3.2 mm. Both passed every check, as did the
default "Emma & James" at 4.6 mm through the product's own check script. The table is in `standing_heart_v2/STANDING_HEART_V2_PRINTING.md`.

The tool earned its keep on its first day: the first order through it failed the product
gate (a fix of mine had put spikes on the letters), and the next two failed print
fidelity (small names dropped strokes). Both were fixed in the model, not waved through.

The Swan Crown went in on 2026-12-23, and the tool changed the product again. Its first
lettering (v1) was put through four orders: one closed into blocks with nothing flagged,
one was unreadable, and one failed the product gate. It now has a v2 with the Standing
Heart's lettering. Five v2 orders passed every check and were read: "Emma & James"
(4.7 mm), "Al & Jo" (5.6 mm), "Olivia & Henry", "Christopher & Elizabeth" and
"Maximilian & Elizabeth-Anne" (all 4.0 mm). At 4.0 mm the lowercase e fills in. The table
is in `swan_crown_v2/SWAN_CROWN_V2_PRINTING.md`.

Not tested: a name with no "&"; accented letters (they are in the font, and the tool
allows them, but none has been through a build); any script other than Latin (the
font has none, and the tool refuses them); a real print of any personalized lantern.

## Pieces

| piece | product | builds | smallest letters | a line holds |
|---|---|---|---|---|
| `heart` | Standing Heart Lantern v2 (`standing_heart_v2/`) | one object | 3.2 mm | 13 characters |
| `swan` | Swan Crown Lantern v2 (`swan_crown_v2/`) | drum with the names; lid and crown as they are | 4.0 mm | 14 characters |

Both are the v2 of their lantern. The v1 files (`standing_heart/`, `swan_crown/`) are not
offered: their serif names do not read as sliced.

## Time

Measured here (4 cores, OpenSCAD 2021 CGAL). Standing Heart, 2026-12-22:

- the lettering: 3 to 4 minutes
- parts check and product gate: about 2 minutes
- print file, print fidelity, fragility: about 5 minutes
- the as-sliced picture: about 3 minutes

About 14 minutes an order. The first order on a machine also builds the fixed parts'
weld copies, once: 11 minutes. They are kept in the product's `logs/`, which is not
committed. A failed gate ends the order after the first two steps.

Swan Crown, 2026-12-23: the lettering 2.5 to 6 minutes (longer names take longer); the
checks and the picture are slower than the heart's, because the drum is a bigger slice.
Allow about 20 minutes an order; a clean timing on an idle machine is still to be taken.
Its first order on a machine builds the drum's
glass and pond for the weld, once: about 13 minutes. An order run again with the same
names and date keeps its lettering and skips that step.
