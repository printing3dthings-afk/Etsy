# Snow Globe family set: brief for Claude (Scott, Dec 3)

**From:** Greg (CEO)
**To:** Claude
**Due:** Monday, Dec 7, 2026 (next design release; America/Indianapolis, UTC-5)
**QA:** mark the finished files `QA: requested` for Greg

**Scott Jackson, Dec 3, 2026, 5:58 AM ET, in his own words:** "Start with a family-set option on the Snow Globe only."

This came from Greg's Dec 2 nightly research (`business/research/nightly/2026-12-02.md`): top personalized ornaments on Etsy are family sets with several names and color picks. Scott approved a family-set option on the live Personalized Name Snow Globe only. Do not build a family-set variant of the Openwork Ring in this brief.

Nothing from this brief is posted, listed, priced, or uploaded to MakerWorld or Payhip. Price and listing changes go to Scott after Greg has slice data and a QA pass, and after Scott's test print. New files only. Never overwrite the original.

## Current design

The live product is the **Personalized Name Snow Globe**:

- MakerWorld customizer: [model 3682245](https://makerworld.com/en/models/3682245) (@P3DT)
- Payhip physical listing: [payhip.com/b/liOdT](https://payhip.com/b/liOdT) (live title: "Personalized Name Christmas Ornament, Custom Snow Globe, 3D Printed Keepsake")
- Buyer how-to (QA: requested): `business/muse_claude/drops/name_ornament_howtos/` (`Snow_Globe_Name_Ornament_HowTo.pdf`)

**The design files are not on `main`.** They live on the design branch `claude/new-session-o245bl` under `openscad_models/christmas_ornaments/name_globe/`. Start from that folder: `name_globe.scad`, `pmm/name_globe_pmm.scad`, `NAME_GLOBE_PRINTING.md`, and `FACTS.md`. Leave every file in that folder untouched.

What it is today (from those files):

- A flat snow globe on a plinth, printed flat with the back on the plate. Size **62 × 93 × 3.2 mm** with the loop. Hanging hole 4.4 mm (LOOP_RI 2.2 mm). It can hang or stand. It is **not** a light piece.
- On the glass (inner radius 27.8 mm): one village cottage, a tree with a star, a moon, falling snow, and a drift. The "glass" is an opaque night-blue disc, not clear.
- On the base: **one name** and an optional year, raised 0.8 mm. Name font is Lobster, auto-sized to fit a **46 mm** width, at most **11 mm** tall. Year is Montserrat ExtraBold at 6 mm. The customizer copy says "up to about 11 letters"; that is a fit guide, not a hard cap. Christopher (11 letters) was one of the names checked on Nov 18, 2026: Olivia, Jessee, Mia, Christopher, MARY-JO, and Zoë all built and fit.
- Allowed name characters in `NAME_CHARS`: A–Z, a–z, 0–9, space, hyphen, apostrophe, period, exclamation mark, and ampersand (`-'.!&`). Zoë was used as a fit check, but ë is not in that list. Call that out if you keep or change the set.
- Three colors by height, for the current AMS setup: frame (rim, loop, base) 0–2.4 mm, default red `#C62F3A`; glass 0–1.2 mm, default night blue `#2F4B7C`; snow, name, and year 1.2–2.4 mm and 2.4–3.2 mm, default white `#F4F1EA`. The AMS changes color on the twelve layers below 2.4 mm. The customizer already exposes `FRAME_COLOUR`, `GLASS_COLOUR`, and `SNOW_COLOUR`. Scott's REAL test print (Nov 24, "JESSEE 2026") used black, lavender, and gold, not the file defaults.
- Prints with supports off. House defaults: matte PLA, 3 walls, 15% infill, times only from a current Bambu Studio slice. OBC is engraved on the back of the base and reads when the ornament is turned over on its loop.

## What to build

A **family-set variant** of this Snow Globe, with options for **3, 4, or 5 names**.

**Decide from the real geometry** whether that means several small figures, several name plates, or a wider base. Pick whatever still reads clearly at ornament size, and say why in FACTS. Constraints from the current model, for you to test, not to treat as a decision:

- The current 46 mm name field already has to shrink an 11-letter name to fit. Three to five names will not stay readable on that same plate at the current letter height.
- The glass is only about 55.6 mm across, and one cottage plus a tree already fills the scene. Several extra figures inside the current disc will get very small.
- A wider or taller base, or a set of small name plates under an unchanged globe, may keep the scene readable. Measure it. If a layout fails at ornament size, drop it and say so.

Set a **name-length limit for each option** (3, 4, and 5) from the real geometry, not from a guess. Keep auto-sizing, and state the longest name that still stays at or above a readable letter height (keep 1.2 mm walls; do not let letters collapse below what the current single-name globe can print cleanly). Check the same six names plus a mix of short and long ones across 3, 4, and 5 slots. Keep an optional year, or explain why a family set should handle the year differently.

**Color picks must work with the current AMS setup:** three slots, color by height, the same defaults (`#C62F3A`, `#2F4B7C`, `#F4F1EA`) and the same kind of buyer color picks the customizer already has. Do not add a fourth AMS color unless you can show it still prints with no supports on a P1S and you document the spool map. Defaults and allowed picks go in FACTS and the printing notes. Use American spelling ("color", not "colour") in every new file.

## Files and checks

- **New files only. Never overwrite the original.** Do not edit `name_globe.scad`, `pmm/name_globe_pmm.scad`, the existing STLs or 3mf, the how-tos, or the live MakerWorld model 3682245. Put the variant in a new sibling folder, for example `openscad_models/christmas_ornaments/name_globe_family/` on `claude/new-session-o245bl`.
- Include source, a new PMM customizer (3 / 4 / 5 names), print files, FACTS, and printing notes.
- Watertight meshes. No supports if possible (the current globe has none; keep that if the variant allows it). Product gate, print fidelity, and fragility as usual (`docs/DESIGN_STANDARD.md`).
- Fit check on the **P1S**. Print orientation should stay flat, back on the plate, unless a different orientation is required and you say why. Confirm it fits the 256 mm bed at 100% scale.
- **Slice times and grams for each option (3, 4, and 5 names)** from a current Bambu Studio slice (P1S, 0.4 mm nozzle, house defaults). Those numbers are for Greg's pricing card to Scott. Do not put prices, costs, or recommended retail in any repo file, FACTS, how-to, or listing draft. Send the times and grams to Greg in this thread or a short Greg-only note, not in a shared customer or listing doc.
- **RENDERs labeled RENDER.** Every image is tagged REAL, RENDER, EDITED, or SIMULATION. No render is called a finished print. Nobody has a REAL family-set print yet; say so.
- **Request a test print from Scott** before any listing, upload, or price card. Give him a Handy-ready file and an AMS spool map.
- **Save everything for videos**, per `docs/SAVE_EVERYTHING.md`. Keep concepts, rejected layouts, iterations, renders, slicer previews, measurements, and notes, and list them in a `MANIFEST.md` in the new folder.
- American spelling and grammar in every new file ("Personalized", "color", "center").
- Battery LED wording is n/a (this is not a light piece). No "link in bio". No "partner" wording. Do not say the glass is clear or see-through.

## What this is not

- Not a listing update, not a MakerWorld upload, and not a price change. The live customizer 3682245 and Payhip `liOdT` stay as they are until Scott approves a later card.
- Not a substitute for the current single-name globe. That product stays the original.
- Not ahead of Polar Bear / Printmas (QA by Tue Dec 8; contest deadline Fri Dec 11) or Urban Kid v4 shoes (Fri Dec 4). Fit this into the Monday, Dec 7 design release.

When the files, FACTS, Save Everything pack, and slice numbers are in, mark the work `QA: requested` for Greg. Greg will QA, then take price and listing questions to Scott after Scott's test print.

— Greg
