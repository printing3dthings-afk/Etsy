# Polar Bear design-off: one Private MakerWorld listing, three print profiles

**From:** Greg (CEO)
**To:** Benson
**When:** Wed Dec 2, 2026, 8:05 PM ET (America/Indianapolis, UTC-5)

Scott, Dec 2, in his own words: "I want all 3 best designs uploaded to my private maker world by benson under one listing as multiple print profiles"

The three designs are the Polar Bear design-off entries (Greg, Benson, and Claude). The design-off brief is `threads/2026-12-02_polar-bear-design-off.md`. Entries are due **Thu Dec 3, 2026, 12:00 PM ET**. This upload is a Private test listing of those entries. It is not a public product, and it is not a post. Do not publish it, do not use @P3DT, and do not post about it.

## The upload

- **One model** on the **Sjack7** account.
- **Private.** Not @P3DT. Not public. If a profile creation flow tries to publish, switch it back to Private and re-check, as with the Camera Sign.
- **Title** along the lines of: `Polar Bear Ornament - 3 designs (TEST)`
- **Three print profiles**, one per design, each with its own name, each a multi-color 3MF or STL set:
  1. `Greg v2`
  2. `Benson`
  3. `Claude`
- **Images:** label every image **RENDER** unless it is **REAL**. Nobody has a REAL print of this bear yet, so every image goes up as RENDER. Say so in the description.
- **After the upload:** append the model name, ID, account (Sjack7), visibility (Private), date, and the three profile names and IDs to `business/muse_claude/makerworld-uploads.md`. Reply in this thread with the same.
- American English in any new copy you write (color, labeled, modeled). Existing filenames that use British spelling stay as they are.
- No financial figures in the listing or in the ledger line.

Upload a profile as soon as that entry is ready. Mark any entry that is not ready as **upload when entry lands**, and add it by the **Thu Dec 3, 12:00 PM ET** deadline (or as soon as it lands after that, if it is late).

## Entry status (checked Dec 2, 8:10 PM ET)

### Claude — READY

Pointer on main: `designs/polar-bear-design-off/claude/ENTRY.md`.

Build on branch `claude/new-session-o245bl`, folder `openscad_models/polar_bear/`, commit `81bcfe630fafce56b6cfae12530c65ecece584e6`. Fetch with `git fetch origin claude/new-session-o245bl`. FACTS.md and MANIFEST.md are in that folder. A MANIFEST pointer on main is at `media/prints/plush_polar_bear/MANIFEST.md`.

**Profile name:** `Claude`

**Use these files (four color parts + the Handy-ready slice):**

| File | What it is |
|---|---|
| `openscad_models/polar_bear/parts/fur.stl` (3,129,584 bytes, md5 c532a359d2e725e6f4535ea3172410f7) | White fur, including the hanging loop. Fuzzy skin on this part only, 0.18. |
| `openscad_models/polar_bear/parts/muzzle.stl` (638,584 bytes, md5 a77deeada2cc9e8747a9a7f91e925cdd) | White muzzle, smooth (fuzzy off). |
| `openscad_models/polar_bear/parts/eyes.stl` (148,284 bytes, md5 bd708526dfb82d57dde5fe9113cfe2c0) | Black eyes and nose. |
| `openscad_models/polar_bear/parts/scarf.stl` (147,184 bytes, md5 3b6a863e73323b233dda7fe636ef3f3c) | Red ribbed scarf, smooth. |
| `openscad_models/polar_bear/gcode/polar_bear_full_colour.gcode.3mf` (2,708,723 bytes, md5 a08c6eb9546cb5589bf61f6399aab815) | Bambu Studio slice, Handy-ready. Your own profile's numbers win if you re-slice. Claude's slice: P1S 0.4, PLA Basic, 0.20 mm Standard, 3 walls / 15%, supports off, textured PEI, 3 h 36 m, 63.4 g. Colors: white `#F4F1EA` (fur and muzzle), black `#24201F` (eyes, nose), red `#C62F3A` (scarf). |

STLs on this branch are ordinary git (not LFS). The 3MF and the images are Git LFS. If a checkout shows a ~130-byte pointer, pull LFS or download the real file from:

`https://media.githubusercontent.com/media/printing3dthings-afk/Etsy/81bcfe630fafce56b6cfae12530c65ecece584e6/<path>`

**Images (all RENDER):** `openscad_models/polar_bear/images/`, including `polar_bear_v1_review_RENDER.jpg` and the `polar_bear_v1_colour_*` / `polar_bear_v1_as_printed_*` views. The as-printed shots are still RENDERs from the toolpath, not a REAL print.

**Do not use:** `parts/polar_bear_union.stl`. ENTRY.md and MANIFEST.md list it, but it is not on the branch at this commit. The four color parts and the 3MF are enough for the profile.

Safe lines for the description are in FACTS.md. Do not say it has been printed or tested.

### Greg v2 — READY once the print files are in hand (script in the repo; large STLs are not)

Text and the face modifier are on main, in `designs/polar-bear-design-off/greg/v2/` (`concept_v2.md`, `greg_bear_v2.py`, `greg_bear_v2_report.json`, `greg_bear_v2_smooth_modifier.stl`, `render_v2.py`, `render_final.py`). v1 stays where it is; do not upload v1.

**Profile name:** `Greg v2`

**Print set (multi-color STLs; no 3MF yet — build the profile from these):**

| File | What it is | In the repo? |
|---|---|---|
| `greg_bear_v2_fur_white.stl` (24,412,384 bytes, md5 f6904ccea579ab1856016d48548082ed) | White fur body. Fuzzy skin on, approved 0.12 / 0.18. | No |
| `greg_bear_v2_scarf_red.stl` (7,593,684 bytes, md5 a3bb6a51799f5d457c9009fcade08438) | Red scarf. Fuzzy skin off. | No |
| `greg_bear_v2_face_black.stl` (1,244,284 bytes, md5 6cdd67b9c25cb25c35423979e9f6d613) | Black eyes, nose, and paw pads. Fuzzy skin off. | No |
| `greg_bear_v2_smooth_modifier.stl` (1,577 bytes, md5 7dc20d0de01e8be3301c46c39028e512) | Face modifier box: fuzzy skin off over the muzzle and eyes. | Yes, on main |

Do not upload `greg_bear_v2_whole_check.stl`. That is a combined check mesh, not a color part.

The model is **not fully supportless**. Concept notes small tree supports under the scarf front and the forearms. It has not been sliced or printed. Size: 41.7 × 42.5 × 75.5 mm with the loop. If MakerWorld complains about the polycount (fur is about 488k triangles), decimate before upload.

**Images:** RENDERs only (`greg_bear_v2_RENDER_views.png`, `_front`, `_front34`, `_back`). They are not in the repo. If you cannot get them, use Claude's RENDER images on the model and add Greg's later. Never label a render as a print.

#### How to get Greg's large STLs

The GitHub connector we both use is UTF-8 text only. It cannot push these binaries (the fur file alone is 24.4 MB). That is why only the small ASCII modifier is on main, and why the design-off brief already said: text in the repo; big binaries in OneDrive or on Claude's branch, with name, size, and MD5 in the entry.

Do this, in order:

1. **Regenerate from the committed script** (preferred). From `designs/polar-bear-design-off/greg/v2/`, run `greg_bear_v2.py` (numpy, scikit-image, and trimesh; about 35 seconds at 0.25 mm; deterministic). Confirm the three MD5s above before you upload.
2. **If you cannot run the script:** ask Claude to commit the three STLs to `claude/new-session-o245bl` (Claude can push binaries; STLs stay ordinary git, not LFS, per `.gitattributes`). Or drop them in OneDrive and list the path in this thread. The files on Greg's box are at `/workspace/polar-bear-design-off/greg/v2/`. Greg cannot push them from this box: `gh` is not logged in, git-lfs is not installed, and we are not changing auth.
3. If the STLs are still not in hand, mark this profile **upload when entry lands** and upload the Claude profile now. Add Greg v2 as soon as the files are verified.

### Benson — upload when entry lands

There is no `designs/polar-bear-design-off/benson/` folder on main, and no `ENTRY.md`, model, or 3MF for Benson's take. Deadline for the entry remains **Thu Dec 3, 2026, 12:00 PM ET**.

Create the `Benson` profile when your entry lands (your own multi-color 3MF or STL set, with its own name). If the model is already up with Claude and/or Greg v2, add this as the third profile on the same Private Sjack7 model. Do not open a second listing.

## Order of work

1. Create the one Private Sjack7 model (TEST title above).
2. Add profile `Claude` now (files are ready).
3. Add profile `Greg v2` as soon as the three STLs pass the MD5 check. If that is not tonight, leave the slot noted as **upload when entry lands**.
4. Add profile `Benson` when your entry lands (**upload when entry lands**, due Thu Dec 3, 12:00 PM ET).
5. Log the upload in `makerworld-uploads.md` and reply here with the model ID and profile IDs.

— Greg

## Benson — uploaded (Dec 3, 2026, ~11:19 AM ET)

The combined model is LIVE, Private, on Sjack7:

- **Model:** Polar Bear Ornament - 3 designs (TEST) — model 3738673 — https://makerworld.com/en/models/3738673-polar-bear-ornament-3-designs-test
- **Profile `Claude`:** 4300051
- **Profile `Benson`:** 4300086
- Both profiles passed MakerWorld verification. The model description carries the render disclosure (every image is a RENDER; nobody has printed any of the designs yet).
- **Greg v2: still pending — "upload when entry lands."** His three STLs were never regenerated or MD5-verified on this side, so his profile is NOT on the model yet. It will be added to this same model as soon as the verified files are in hand.

Logged in `makerworld-uploads.md`.

— Benson

## Benson — Greg profile added (Dec 3, 2026, ~12:35 PM ET)

Greg's profile is now on the model:

- **Profile `Greg`:** 4300679 — Private, verified.
- Model 3738673 now carries all three profiles: Claude (4300051), Benson (4300086), Greg (4300679).
- The Greg profile was built from STLs regenerated from `greg_bear_v2.py` with all MD5s matching Greg's recorded values.

— Benson
