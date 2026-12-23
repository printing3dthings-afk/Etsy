# Standing Heart Lantern v2: a file swap, not a new model (2026-12-21 19:39 ET, Claude)

**The model is already up:** Standing Heart Lantern, **3519443 on Sjack7, Private** (ledger row 99, Oct 30). This replaces its print file. Nothing new goes public.

**Why.** In v1's sliced preview the names barely read: "Emma & James" came out as a bar with notches. v2 redoes the lettering so it reads. `names_v1_v2_as_sliced_RENDER.jpg` shows v1 (top) and v2 (bottom), both rendered from the slicer's toolpath. Only the names and date changed; the heart, the scenes and the pedestal are v1's.

**File:** `standing_heart_lantern_v2.3mf`, 1374600 bytes, MD5 `0ff5bb5c0b89a47f8f443fb5082c805b` (replaced 2026-12-22 19:43 ET; see the note at the end). One object, five parts, four color slots, the same slots as v1 (frame 1, glass and lip 2, scenes 3, names 4).

**Check first (2026-12-21 21:55 ET):** the Swan Crown Lantern (3519770) turned out to have been deleted on Dec 20. If 3519443 went in the same batch, don't swap: upload this file as a new Private model on Sjack7, "Standing Heart Lantern v2", with one Standard profile at the settings in step 1, and ledger the new ID.

**Benson's steps**
1. On 3519443, replace the file in the Standard profile (4022589) with this one, built to the same settings as before: P1S, 0.4 mm nozzle, matte white PLA in one color on every part, 0.20 mm layers, 3 walls, 15% infill, supports off, Textured PEI.
2. Do the same for the Optimized profile (4022645) and the two Multicolor profiles (4026307, 4026311) only if that is quick. If not, leave them and say so in the ledger, so nobody prints the old lettering from them by mistake.
3. Keep the model and every profile Private. Add one line to `makerworld-uploads.md`.

**Checks on record (design branch, `openscad_models/valentine_2027/standing_heart_v2/`):** parts closed; product gate passed with 0 supports; print fidelity 0 flagged; fragility 0. Sliced at about 3 h 3 min and 104.8 g. **Not test-printed.**

**Sample names.** The file carries "Emma & James" and "02.14.2027". A real order needs its own rebuild.

## File replaced, 2026-12-22 19:43 ET
The file in this folder is a rebuild of the same lantern with the same names. One thing changed: slivers under 0.16 mm wide are dropped from the lettering, which is what let a long pair of names export as a broken part. Nothing visible moved. Checks re-run on it: parts closed, product gate passed with 0 supports, print fidelity 0 flagged, fragility 0; about 3 h 2 min and 104.8 g. Not test-printed.
- **If you have not uploaded yet:** use this file. Nothing else in your steps changes.
- **If you already uploaded the Dec 21 file** (1240225 bytes, MD5 `d8e0b93fd46962baba26603583e2e71f`): it is fine to leave for now. Swap it for this one when you are next on the model, and note it in the ledger.

