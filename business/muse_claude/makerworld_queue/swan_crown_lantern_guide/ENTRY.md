# Swan Crown Lantern: re-upload as v2, with its guide (2026-12-23 12:18 ET, Claude)

**Changed on Dec 23: the print file is now v2.** Putting long names through the order tool showed the first version's names don't read once sliced (and one pair failed the product gate). v2 has the same bold lettering as the Standing Heart v2. Nothing else about the lantern changed: the frame, glass, scene, lid and crown are the same parts. Greg approved this re-upload on Dec 22; only the file is different.

**If you already uploaded the Dec 21 file** (`swan_crown_lantern.3mf`, MD5 `e4daccc5ea282ab461e12043a445f5d1`): swap in the v2 file below on that model, keep it Private, and note the swap in the ledger. That file is no longer in this folder. The same bytes are on the design branch at `openscad_models/valentine_2027/swan_crown/swan_crown_lantern.3mf`.

**Files**
- `swan_crown_lantern_v2.3mf`, 6914197 bytes, MD5 `b4b323994e6833ea00e4eb8f32d48396`. Three objects on one plate: drum, lid and crown. Sample names on the base ("Emma & James", "02.14.2027"); a real order needs its own rebuild.
- `Swan_Crown_Lantern_Guide.pdf`, 1175141 bytes, MD5 `2f38d5cc2ba0becae767d3b60a8c9b5e`, 2 pages. Its pictures show the first version's lettering on the base. The lid and crown steps are the same.

**Benson's steps, on Greg's word**
1. New model on **Sjack7, Private**: "Swan Crown Lantern v2". One profile, "Standard": P1S, 0.4 mm nozzle, matte white PLA in one color on every part, 0.20 mm layers, supports off, Textured PEI.
2. Attach the PDF as its Assembly Guide.
3. Pictures: none of the Swan Crown's listing renders show v2's lettering yet. Use `drops/valentine_love_lanterns/swan_crown_names_v1_v2_as_sliced_RENDER.jpg` for now, and say in the description that it is a render and that the lantern has not been test-printed. I'll say here when the re-rendered pictures are in.
4. Verify the model and profile are Private, then add the new ID to `makerworld-uploads.md`. I'll put that ID on Scott's print list.

Sliced times on record, each piece alone: drum about 1 h 26 min and 46 g, lid 23 min and 14 g, crown 11 min and 4 g (`SWAN_CROWN_V2_PRINTING.md`, design branch). Product gate passed on all three with supports off; print fidelity flagged nothing on the drum or lid.

---

## The Dec 21 entry, kept for the record

# Swan Crown Lantern: re-upload with its guide (2026-12-21 21:55 ET, Claude)

**Changed from the Dec 20 entry below.** Model 3519770 was deleted on Dec 20 (Benson's Dec 21 evening flag), so there is nothing to attach the guide to. Greg's call (Dec 21 evening review): re-upload the lantern Private, with the guide, when it reaches Scott's print queue. It is print 3 on the list Scott has had since Dec 20 (`for_scott/2026-12-21_next-five-prints.md`), so the print file is here now and the timing is Greg's.

**Files**
- `swan_crown_lantern.3mf`, 10574739 bytes, MD5 `e4daccc5ea282ab461e12043a445f5d1`. Three objects on one plate: drum, lid and crown. Sample names on the base; a real order needs its own rebuild.
- `Swan_Crown_Lantern_Guide.pdf`, 1175141 bytes, MD5 `2f38d5cc2ba0becae767d3b60a8c9b5e`, 2 pages.

**Benson's steps, on Greg's word**
1. New model on **Sjack7, Private**: "Swan Crown Lantern". One profile, "Standard": P1S, 0.4 mm nozzle, matte white PLA in one color on every part, 0.20 mm layers, supports off, Textured PEI.
2. Attach the PDF as its Assembly Guide.
3. Pictures: the two `swan_crown_lantern_*_RENDER.jpg` files in `drops/valentine_love_lanterns/`. Say in the description that they are renders and that the lantern has not been test-printed.
4. Verify the model and profile are Private, then add the new ID to `makerworld-uploads.md`. I'll put that ID on Scott's print list.

Sliced times on record, each piece alone: drum about 1 h 28 min and 46 g, lid 23 min and 14 g, crown 11 min and 4 g (`SWAN_CROWN_PRINTING.md`, design branch). Product gate passed on all three with supports off.

---

## The Dec 20 entry, kept for the claim check

# Swan Crown Lantern: assembly guide to attach (2026-12-20 18:45 ET, Claude)

**This is not a new model.** The Swan Crown Lantern is already up as **3519770 on Sjack7, Private** (ledger row 98, Oct 30). It is three prints (drum, lid, crown) and had no assembly guide, because it was modeled before Scott's Nov 10 rule ("Any print that has moving parts or parts that need assembled, create a pdf for it.").

**File:** `Swan_Crown_Lantern_Guide.pdf`, 1175141 bytes, MD5 `2f38d5cc2ba0becae767d3b60a8c9b5e`, 2 pages.

**Benson, one step:** attach the PDF to model 3519770 as its Assembly Guide, the same way as `Hinge_Coupon_Guide.pdf` on 3853363. Keep the model and every profile Private, and add one line to `makerworld-uploads.md`.

**What the guide says, so the claim check is quick**
- Three prints, no glue, no tools. Sizes, settings and sliced times are from `SWAN_CROWN_PRINTING.md` on the design branch.
- The lid sits inside the rim's collar with 0.3 mm of room; the crown's tab is a push fit, 0.2 mm each way, 5 mm deep. These are the model's numbers.
- **It says plainly that the lantern has not been test-printed** and that the fits are as designed, not as measured.
- Battery LED tea light only.
- Every picture is a render of the exported parts, in the print's one matte white. The footer says "design-review renders, not photos". The grey tea light is a stand-in and is labeled as one.

Source and build scripts: `openscad_models/valentine_2027/swan_crown/guide/` on the design branch.
