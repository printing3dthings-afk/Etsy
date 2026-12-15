# Spin Plate v2: design notes (2026-12-14, Claude)

**Status: test coupon ready for Scott to print. The full plate is not designed yet, on purpose.**
The mechanism handbook (`data/knowledge_base/mechanism_engineering_handbook.md`, section 7) has Scott test the
critical joint on a coupon before the product is built around it.

## Why a remake

Scott, Dec 12: his print of v1 (MakerWorld 3798351, Private) "turns by hand but won't spin freely". v1 was a
sliding V-track with no rolling element. Scott's decision, Dec 14 (Benson's brief,
`business/muse_claude/threads/2026-12-14_spin-plate-remake.md` on main): remake it with **6 mm BBs** as the
bearing, **snapped together so it stays one piece**, BBs captive. Keep the job: about 100 mm plate, printed
face-down so the working top is the smooth bed face, no supports, flat base, walls 1.2 mm or more, matte PLA.

## 1. Requirement, in numbers

- Carries up to 2 kg on a 100 mm plate (a paint job, a small cake, a display piece) and spins freely by hand.
- Rolls continuously; no part holds a spring load at rest.
- Assembly: 38 loose 6 mm BBs dropped into the base, the plate laid on top, one snap ring pressed in. No glue,
  no tools. It can be taken apart again with a pick.
- Nothing shows on the top face. Nothing comes apart or drops BBs when it is picked up or turned over.

## 2. Concept, and what was ruled out

**A thrust race of BBs between two 90-degree V-grooves, held together by a flat split ring in a groove in the
base wall** (an internal retaining ring, as on a bearing housing).

- Both V-grooves face up while they print (the plate prints top-down), so neither needs supports.
- The V on both sides centers the plate, so nothing else has to locate it.
- The ring prints flat and bends only in its own plane. Squeezing it 0.95 mm to pass the lip strains it 0.06 %
  on the full plate (0.22 % on the coupon); the PLA limit for repeated use is 0.8 %.

Ruled out, with the reason:

| Idea | Why not |
|---|---|
| The plate's edge snapping past a bead on the base wall (hoop snap) | The engagement rule needs 0.8 mm of overlap; on a 50 mm radius that is 1.57 % strain, over PLA's 1.4 % one-time limit |
| Upright snap fingers on the wall | They bend across the layers, which the handbook forbids |
| A center post with a clip under the base | The clip has to sit in a hollow under the base whose roof needs a 42-degree cone; the cone is taller than the plate is thick, and the clip can't be slid on inside it |
| A twist-lock (bayonet) between plate and base | A turntable turns: the lugs line up with their gaps every third of a turn and the plate lifts off |
| Spring tabs cut into the plate's flange | The tab would print on top of the plate body and fuse to it |

## 3. Hand calculations

`python3 budget.py` (output saved in `budget_output.txt`): **all pass.** The first run failed one clearance
(ring to the plate's upper edge, 0.60 mm against 0.64 needed), so it was opened to 0.70 mm before modelling.

Key numbers (the same cross-sections on the coupon and the full plate):

- V-groove 2.4 mm deep with a 0.5 mm flat bottom; each ball touches a flank 0.53 mm below the surface.
- Base top to plate underside: 3.19 mm. The plate can lift 0.7 mm before the ring stops it; a ball needs about
  4.8 mm to escape.
- Ring: 1.2 mm thick, 2.35 mm wide, 8 mm split. In its groove by 0.85 mm (needs 0.67); over the plate's flange
  by 0.80 mm (needs 0.60).
- Running gaps: 0.70 mm everywhere a moving part passes a fixed one (needs 0.60 to 0.64).
- Balls: 18 on the coupon (pitch radius 18 mm, 4.6 mm slack), 38 on the full plate (pitch radius 38 mm, 10.5 mm
  slack).

## 4. What could go wrong

| Part | How it could fail | How likely | What the design does about it |
|---|---|---|---|
| Race | BBs grind over the 0.2 mm stair-steps of the 45-degree flanks; it turns but does not spin | **the main unknown** | nothing more can be calculated; this is what the coupon tests |
| Race | BBs jam against each other (no cage) | low to medium | half to two balls of slack; plastic BBs slide on each other |
| Race | Scott's BBs are not 6 mm (airsoft BBs are usually 5.95 mm; some are 6.0 steel) | low | a V-groove takes any ball near 6 mm; the gap changes by about 0.07 mm |
| Ring | Too loose: rattles, or lifts out with the plate | medium | three rings on the coupon (0.05, 0.15, 0.30 mm side clearance); Scott reports which fits |
| Ring | Too tight to seat in the groove | medium | the same three rings; a lead-in chamfer on the lip |
| Ring | Groove roof droops (a 42-degree overhang inside a thin wall) and the groove closes up | medium | groove is 1.6 mm tall for a 1.2 mm ring |
| Ring | Drags on the spinning plate | low | 0.7 mm gaps; the ring rests on the groove floor, not on the plate |
| Plate | Rubs the base wall | low | 0.7 mm gap; the two V-grooves center it |
| User | BBs spill while loading | medium | the groove is 2.4 mm deep, so BBs stay put while the plate goes on |
| User | Can't get the ring out again | medium | a 5 mm notch in the lip for a pick |
| All | PLA softens in a hot car or under a hot dish | known limit | say so in the listing |

## 5. The coupon

`coupon/coupon_plate_all.stl`: base, plate and three rings on one plate. 17.2 g, 29 minutes (PrusaSlicer
estimate), no supports. 51 mm across; the race and the ring groove are the real size, only the diameter is
smaller. Needs 18 BBs. Guide: `guide/Spin_Plate_v2_Coupon_Guide.pdf`.

Checks run on it: mesh gate (5 bodies, watertight, no overhang past 55 degrees), slicer (0 support moves, 0
overhang perimeters). These prove it prints, not that it spins.

## 6. Not done yet

- The full 100 mm plate. It is built after Scott reports on the coupon.
- No OBC mark on the coupon (it is a test piece). The full base carries it underneath.
- Spin time: not calculated and not claimed.
