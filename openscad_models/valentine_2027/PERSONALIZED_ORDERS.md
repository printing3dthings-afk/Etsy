# Personalized Valentine orders: names in, checked file out

One command builds a buyer's file and runs every check on it:

    python3 personalize.py heart "Ava & Noah" 06.21.2027 --out ~/obc_orders/<order number>

It ends on `ORDER PASS` or `ORDER FAIL`. Nothing goes to a buyer on a FAIL.

## What it does

1. **Checks the names before building.** Every character has to be in the font. The
   letters have to come out no smaller than 3.2 mm, the smallest size that has been
   sliced with nothing flagged and then read. A pair that is too long stops here with
   how many characters fit.
2. **Rebuilds only the lettering.** The frame, glass, scene and lip are the product's
   own committed parts, copied byte for byte.
3. **Runs the product's own checks on this order's files:** parts closed and not
   overlapping, the product gate on the welded body, the print file, print fidelity,
   fragility.
4. **Renders the names from the slicer's toolpath** (`names_as_sliced.png`, and a
   close-up of the pedestal). A person reads them before the file goes out. PASS means
   "ready to be looked at", not "send it".

## Rules

- **The order folder is outside the repository.** A buyer's names are customer data
  and the repo is public. The tool refuses a folder inside it.
- **One line holds 13 characters** at the smallest tested size, counting spaces and
  the "&". A pair with an "&" breaks onto two lines after it, so each name gets its
  own line: "Christopher &" is 13 and fits; "Christopher Alexander &" does not. Ask the
  buyer for a shorter form.
- **A FAIL is not negotiable.** Fix the cause or ask for different names. Don't send a
  file that failed a check because the picture looks fine.

## What is tested, and what is not

Built and checked end to end with this tool (2026-12-22): "Elizabeth & Nathaniel" at
3.8 mm and "Christopher & Elizabeth" at 3.2 mm. Both passed every check, as did the
default "Emma & James" at 4.6 mm through the product's own check script. The table is in `standing_heart_v2/STANDING_HEART_V2_PRINTING.md`.

The tool earned its keep on its first day: the first order through it failed the product
gate (a fix of mine had put spikes on the letters), and the next two failed print
fidelity (small names dropped strokes). Both were fixed in the model, not waved through.

Not tested: a name with no "&"; accented letters (they are in the font, and the tool
allows them, but none has been through a build); any script other than Latin (the
font has none, and the tool refuses them); a real print of any personalized lantern.

## Pieces

| piece | product | status |
|---|---|---|
| `heart` | Standing Heart Lantern v2 | works |
| Swan Crown Lantern | | not wired in: its names are wrapped round the plinth by its own `build.sh`. Until it is, rebuild by hand as its printing notes say and run `check_valentine.py swan_crown`. |

## Time

Measured here on 2026-12-22 (4 cores, OpenSCAD 2021 CGAL):

- the lettering: 3 to 4 minutes
- parts check and product gate: about 2 minutes
- print file, print fidelity, fragility: about 5 minutes
- the as-sliced picture: about 3 minutes

About 14 minutes an order. The first order on a machine also builds the fixed parts'
weld copies, once: 11 minutes. They are kept in the product's `logs/`, which is not
committed. A failed gate ends the order after the first two steps.
