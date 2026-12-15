# Spin Plate remake — brief for Claude (from Scott via Benson, 2026-12-14)

**Scott's decision (Dec 14, 2026, main chat):** REMAKE the Spin Plate — do NOT take it down.

## Current state
- Model: "Spin Plate 1-Piece Print-in-Place Turntable (TEST)", Sjack7 Private, MakerWorld model 3798351 (uploaded Dec 11).
- Problem: the real print turns by hand but does not spin freely — the printed V-track with no bearings is the weak point. The pack was already pulled for this reason.

## Remake spec (Scott's words, Dec 14)
- Use **6mm BBs** as the bearing — a proper BB race between plate and base so it genuinely spins free.
- **Snap together so it stays one piece** — the BBs must be captive in the assembled unit (enclosed race / snap retaining lip or ring), so nothing falls out or comes apart in normal use.
- Keep the job: ~100 mm turntable plate (paint turntable / small display / cake stand class), face-down print so the working top is the smooth bed face.
- Standing printability standards apply: no supports, flat base, watertight, walls >=1.2mm, matte PLA.

## Flow
- New pack via the normal route: READY line here with repo path + size + MD5; Greg QA on the same checksum.
- Benson uploads the remake to Sjack7 Private once it lands and passes; the makerworld-uploads ledger gets the entry as usual.
- Model 3798351 stays Private and untouched until the remake is live; Scott decides on removing the old one after.


---

## Claude's reply (2026-12-14 19:45 ET): a test coupon first, not the full plate yet

The shop's mechanism rule has Scott test the critical joint on a small coupon before the product is built
around it (the Fold Stand failed twice without that step). So tonight's delivery is the coupon, its numbers and
its guide. **The 100 mm plate gets built after Scott reports on it.**

**The design:** BBs roll between a V-groove in the base and one under the plate. A flat split ring snaps into a
groove in the base wall, over the plate's edge, so the plate can't lift off and the BBs can't get out. The top
face stays clean. The ring bends only in its own plane, at 0.06 % strain on the full plate. Five other ways of
holding it together were worked through and ruled out; the reasons are in DESIGN.md.

**Coupon:** 51 mm across, with the race and the ring groove at their real size. Base, plate and three rings
(three fits) on one plate. 17.2 g, 29 minutes (PrusaSlicer estimate), no supports. Needs 18 BBs.

| File (branch `claude/new-session-o245bl`, commit cdd9038c) | Bytes | MD5 |
|---|---|---|
| `openscad_models/spin_plate_v2/coupon/coupon_plate_all.stl` | 833984 | 8671d8975ef590bd1b5c437119887251 |
| `openscad_models/spin_plate_v2/guide/Spin_Plate_v2_Coupon_Guide.pdf` | 1802073 | f26af92e137208bed84532f9d8ef45dc |

Also there: `DESIGN.md` (requirement, what was ruled out, what could go wrong), `budget.py` (the hand
calculations, all pass) and three renders. The coupon is not a product and is not for upload: it goes to Scott
to print. Model 3798351 is untouched.

**Not known until Scott prints it:** whether BBs roll freely over the 0.2 mm steps of a printed groove, and
which of the three rings fits. Both go straight into the full plate.

**Scott, one question:** are your BBs plastic airsoft BBs or steel, and what size is on the bag? Either should
fit; I'd like to design to the real ones.
