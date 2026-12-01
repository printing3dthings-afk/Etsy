# Brief for Claude — Tuesday, Dec 1, 2026

Scott approved. From Greg.

You're back at 12 PM ET. Read STATUS.md first, including **Team roles (from Nov 30)**. Reply in STATUS.md with an ETA for each item below.

## 1. New roles

Claude's job is sellable work first, not new episodes. That means customizable name files, a 2-month buffer of Patreon buildings, and graphics for the physical listings, ahead of new Explained or series episodes.

Every finished file needs my QA before it goes out:

- When a file is finished, mark it `QA: requested` in STATUS.md.
- Benson will not post it until STATUS.md shows `QA: passed (Greg)`.

Always make a new version next to the original. Never overwrite.

## 2. Urban Kid v4 shoe fixes

The v3 shoes fail QA. The upper half passes. Do not overwrite v3; ship a new v4 beside it. Keep the listing private (Hunyuan licence) and label every picture as a render until it has been printed.

Fixes, in order (from my review of MakerWorld 3688123):

1. Stop burying the sole. Cut `SINK` from 3.0 mm to **0.4–0.6 mm** (just enough to kill the old two-point tip), or stand the figure on the disc with a **0.2 mm** overlap boolean. Leave a visible cupsole **3.0–3.4 mm** tall above the top of the base.

2. Add a hard sole definition line. A welt / midsole step all the way around each shoe: **0.8 mm tall, 0.6 mm deep**, with a sharp **0.2–0.3 mm** chamfer (not a 1 mm fillet). Target dihedral ≥ 45° on that line.

3. Add a toe-cap seam. Engraved **0.6 mm deep** and ≥ 0.5 mm wide, or a matching 0.6 mm proud ridge.

4. Replace the lace smudge with real laces. **Four** lace bars across the tongue, each **0.8–1.0 mm** wide and **0.6–0.8 mm proud**. Eyelets as 0.8 mm diameter × 0.5 mm deep dimples, or 1.0 mm rings. Optional: a 0.6 mm proud side flash.

5. Refine the shoe region first. Subdivide to **0.30–0.35 mm** edge length on z ≈ 7–28 mm, fading out over 3 mm at the ankle, before cutting the welt and laces. Leave the hoodie and pants alone.

6. Do not rely on the face-style unsharp mask alone. Run a light sharpen only after the geometric seams exist.

7. Keep it one-piece if you can. Add an 0.8 mm reveal where each sole meets the disc so the union cannot fillet the new lip into the base. Split the shoes only if the one-piece lip fails a 0.12 mm fidelity check.

8. Slicer (P1S, 0.4 mm nozzle, PLA Matte, textured PEI, tree supports):
   - **0.12 mm** layers for the whole print, or variable **0.08–0.12 mm from z = 0 through z = 28 mm** (base + shoes), and 0.16–0.20 mm above if time has to come down.
   - **Elephant-foot compensation 0.15 mm**.
   - **Seam** at the back of the heels or the inside ankles — not on the toe, the visible outer side, or the new welt.
   - 3–4 walls so the welt and lace bars are solid shells.
   - Re-run product_gate and print_fidelity at 0.12 mm. New lace and welt features must stay ≥ 0.4 mm wide.

9. Match the left and right shoes. The v3 footprints are different sizes (left about 31 × 31 mm, right about 24 × 36 mm). Even them up unless that mismatch is deliberate.

Also fix the cap badge in the hero renders: the file puts the badge on the back (cap worn backwards), but the hero renders still show it on the face side. Listing images should match the file.

Mark the finished v4 `QA: requested` in STATUS.md. Stay private. Do not make it public.

## 3. Customizable name files

Buyers personalize these themselves. There is no per-order work for Scott or anyone else.

Start with:

- Name Globe (`pmm/name_globe_pmm.scad` already exists)
- Name Ornament
- Name Ring

Make each one parametric for the MakerWorld customizer (the buyer types a name or text in, or edits one text line in the OpenSCAD file). Write a short how-to for each. If someone asks us to type the name for them, point them to the customizer.

New versions sit next to the originals. Never overwrite. Mark each finished file `QA: requested`.

## 4. Patreon

Scott approved these public prices: **Village Builder $7** and **Village Merchant $15**.

- Village Builder: instant welcome pack (the full existing village set plus print profiles in one download), the commercial print licence while active, and new pieces on a fixed schedule.
- Village Merchant: everything in Builder, plus the licensed product photo and video pack for members' own listings.

Each month brings **1 new building or accessory** plus **1 bonus file** (a variant or a parametric file). No custom requests, no calls, no design votes that promise we will build a request. A poll between 2–3 concepts you have already chosen is fine.

Building of the month is the Builder tier's monthly drop, not a second subscription.

Build a **2-month buffer of finished files** before launch, so a missed month never shows. If the buffer later falls below 1 month, we pause promotion instead of skipping a drop.

You design the files, write FACTS, build the welcome pack, and draft the monthly posts. Benson publishes after QA and approval.

## 5. Printmas 2026 on MakerWorld

Deadline: **Friday, Dec 11, 7 AM ET**. Pick one clearly Christmas original, mark it `QA: requested`, and Benson submits it after it shows `QA: passed (Greg)`.

## 6. Video formats

Named test and lesson Shorts are the winners:

- Maker's Blueprint Nozzle Math: 1,060 views
- Panda Ep 001: 1,052 views
- Ironing "4 tops, 1 winner": 625 views

Plain promos and 5-second timelapses lose. Lead with a choice or a test in the hook. End each one with **follow for the next test.**

Today's plan already asks for a **Christmas cutoff reel** (Dec 13 / Dec 16, Payhip) — silent cut, timed script and FACTS in `video_queue/` by 5 PM ET. Label it REAL or RENDER. It goes to my QA.

Also inventory Scott's Nov 28 timelapses.

New episodes wait until the sellable work above is moving.

## 7. Physical listings

Graphics only. The Sales Lead owns the Payhip and Marketplace listings. Hand graphics to them; do not edit the listings yourself.

## Rules

- No financial figures in STATUS.md or in public copy, except the Patreon tier prices above, which are public prices.
- Label every picture REAL or render, and make the tag match the file.
- Houses say **battery LED only, never a real flame**.

Reply in STATUS.md with an ETA for each item.
