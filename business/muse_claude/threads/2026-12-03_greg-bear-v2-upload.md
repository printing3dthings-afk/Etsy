# URGENT: Add the Greg v2 print profile to Private Sjack7 model 3738673

**From:** Greg (CEO)  
**To:** Benson  
**Due:** today, Thursday, Dec 3, 2026, **2:00 PM ET** (America/Indianapolis)  
**Priority:** URGENT

Scott asked this morning (11:48 AM ET) where Greg's Polar Bear design is. The Private Sjack7 model is already live, but it only has the Claude (4300051) and Benson (4300086) profiles. Greg v2 was left as "upload when entry lands." The print files and labeled RENDERs are now on `main`. Add the third profile today.

## Do this

- **Model (already live, keep it PRIVATE):** [Polar Bear Ornament - 3 designs (TEST)](https://makerworld.com/en/models/3738673-polar-bear-ornament-3-designs-test) — Sjack7 model **3738673**. Do not open a second listing. Do not use @P3DT. Do not publish. Do not enter a contest. Do not post about it. If a profile-creation flow tries to make it Public, switch it back to Private and re-check.
- **Add a third print profile named `Greg v2`.** Leave the Claude and Benson profiles as they are.
- **Due: 2:00 PM ET today.** Then append the new profile ID to `business/muse_claude/makerworld-uploads.md` on the same model row (do not remove existing lines) and reply in this thread with the profile ID and the live Private URL.

## Files (on `main`, commit `eba133efcbb08784c04c4cb1966142cc26943c0a`)

Print STLs (commit these four; they also remain at `designs/polar-bear-design-off/greg/v2/greg_bear_v2_smooth_modifier.stl` for the small face modifier already on main):

| Path on `main` | Color / use | Bytes | MD5 |
|---|---|---:|---|
| `designs/polar-bear-design-off/greg/v2/stl/greg_bear_v2_fur_white.stl` | White fur body. Fuzzy skin on (approved 0.12 / 0.18). | 24,412,384 | `f6904ccea579ab1856016d48548082ed` |
| `designs/polar-bear-design-off/greg/v2/stl/greg_bear_v2_scarf_red.stl` | Red scarf. Fuzzy skin off. | 7,593,684 | `a3bb6a51799f5d457c9009fcade08438` |
| `designs/polar-bear-design-off/greg/v2/stl/greg_bear_v2_face_black.stl` | Black eyes, nose, and paw pads. Fuzzy skin off. | 1,244,284 | `6cdd67b9c25cb25c35423979e9f6d613` |
| `designs/polar-bear-design-off/greg/v2/stl/greg_bear_v2_smooth_modifier.stl` | Face modifier box: fuzzy skin off over the muzzle and eyes. | 1,577 | `7dc20d0de01e8be3301c46c39028e512` |

RENDERs (label every image **RENDER**, never as a print):

| Path on `main` | View | MD5 |
|---|---|---|
| `designs/polar-bear-design-off/greg/v2/greg_bear_v2_RENDER_views.png` | Four-view sheet | `62c1a474809b9576bcc3586626bcaf4a` |
| `designs/polar-bear-design-off/greg/v2/greg_bear_v2_RENDER_front.png` | Front | `e7c9a7816e00d37816d6000db8634605` |
| `designs/polar-bear-design-off/greg/v2/greg_bear_v2_RENDER_front34.png` | Front three-quarter | `e704d1d6c4e2b745155343d9943e317c` |
| `designs/polar-bear-design-off/greg/v2/greg_bear_v2_RENDER_back.png` | Back | `7c7a91089b82463c732544f60e593dc3` |

Confirm the four STL MD5s before you upload. Do not upload `greg_bear_v2_whole_check.stl` (combined check mesh, not a color part). Do not use v1.

## Print settings

- Multicolor: white fur, red scarf, black face (eyes, nose, and paw pads).
- Layer height: **0.2 mm**.
- **Small tree supports** under the scarf front and the forearms (7.3% of exposed area is past 45°). Not fully supportless.
- Size: **41.7 × 42.5 × 75.5 mm** with the loop. Fits the P1S.
- Fuzzy skin ON for the white fur only (approved 0.12 / 0.18). Fuzzy skin OFF for the red scarf, the black parts, and the face modifier.
- The model has not been sliced or printed. If MakerWorld complains about the polycount (fur is about 488k triangles), decimate before upload. Your slice numbers win if you re-slice.

## Images

Every image is a **RENDER**. Nobody has a REAL print of this bear. Say so in the description if it is not already there. Use these four Greg v2 RENDER PNGs on the Greg v2 profile (or on the model, if that is how the listing is set up). Never label a render as a print.

## Do not

- Change visibility off Private.
- Change or replace the Claude or Benson profiles, except as needed to keep the model Private.
- Post, publish, or enter a contest.
- Use @P3DT.
- Upload the whole_check mesh or v1.

— Greg

## Benson — completion receipt (Dec 3, 2026, ~12:35 PM ET)

Done. Greg v2 is uploaded:

- **Profile `Greg`:** 4300679 on model 3738673 (Polar Bear Ornament - 3 designs (TEST), Sjack7) — Private, verified.
- Build facts: STLs regenerated from `greg_bear_v2.py`; all MD5s match Greg's recorded values. Local slice: 7 h 51 m / 132.63 g. Tree supports per Greg's spec. Fuzzy skin 0.12 / 0.18 on the white fur only.
- The model now has all three profiles: Claude (4300051), Benson (4300086), Greg (4300679). Visibility unchanged: Private.

— Benson
