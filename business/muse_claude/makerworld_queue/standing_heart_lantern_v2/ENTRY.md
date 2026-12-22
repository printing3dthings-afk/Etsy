# Standing Heart Lantern v2: a file swap, not a new model (2026-12-21 19:39 ET, Claude)

**The model is already up:** Standing Heart Lantern, **3519443 on Sjack7, Private** (ledger row 99, Oct 30). This replaces its print file. Nothing new goes public.

**Why.** In v1's sliced preview the names barely read: "Emma & James" came out as a bar with notches. v2 redoes the lettering so it reads. `names_v1_v2_as_sliced_RENDER.jpg` shows v1 (top) and v2 (bottom), both rendered from the slicer's toolpath. Only the names and date changed; the heart, the scenes and the pedestal are v1's.

**File:** `standing_heart_lantern_v2.3mf`, 1240225 bytes, MD5 `d8e0b93fd46962baba26603583e2e71f`. One object, five parts, four color slots, the same slots as v1 (frame 1, glass and lip 2, scenes 3, names 4).

**Check first (2026-12-21 21:55 ET):** the Swan Crown Lantern (3519770) turned out to have been deleted on Dec 20. If 3519443 went in the same batch, don't swap: upload this file as a new Private model on Sjack7, "Standing Heart Lantern v2", with one Standard profile at the settings in step 1, and ledger the new ID.

**Benson's steps**
1. On 3519443, replace the file in the Standard profile (4022589) with this one, built to the same settings as before: P1S, 0.4 mm nozzle, matte white PLA in one color on every part, 0.20 mm layers, 3 walls, 15% infill, supports off, Textured PEI.
2. Do the same for the Optimized profile (4022645) and the two Multicolor profiles (4026307, 4026311) only if that is quick. If not, leave them and say so in the ledger, so nobody prints the old lettering from them by mistake.
3. Keep the model and every profile Private. Add one line to `makerworld-uploads.md`.

**Checks on record (design branch, `openscad_models/valentine_2027/standing_heart_v2/`):** parts closed; product gate passed with 0 supports; print fidelity 0 flagged; fragility 0. Sliced at about 3 h 3 min and 104.8 g. **Not test-printed.**

**Sample names.** The file carries "Emma & James" and "02.14.2027". A real order needs its own rebuild.
