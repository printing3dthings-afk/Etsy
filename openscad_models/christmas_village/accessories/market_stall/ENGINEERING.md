# Fold-Flat Market Stall: the engineering (handbook §7)

2026-12-02. Scott picked form 1, the **Awning Stall** (`threads/2026-12-02_three-new-prints.md` on
main). This is steps 1–5 of `data/knowledge_base/mechanism_engineering_handbook.md` §7. The full
stall is modelled only after Scott has tested the coupon (step 5).

## 1. The requirement, in numbers
- **What it is:** a village market stall, about 64 wide × 44 deep × 60 tall standing. That's village accessory
  scale: the carolers are 36 mm tall, the chestnut cart 43.
- **It folds flat to store:** it stands for display and lies flat as one sheet about 8 mm thick.
- **One print, no hardware, no assembly, no supports.** One colour, matte white, like the village.
- **What it holds:** its own weight standing, a 1 N press down on the awning, and a 1 N sideways push on a wall.
- **How often:** 200 fold cycles, about 50 a season for 4 seasons.

## 2. The concept
- **A net printed flat, folded up.** The floor sits in the middle, with five panels on print-in-place
  hinges along its edges: the counter front, the back wall, two side walls, and the awning on top of the back wall.
- **The hinge** is the Fold Stand v4 prop hinge, the one Scott tested ("It works well", 2026-11-14).
  - Panel A has two ears, panel B a tab between them. Cones on the ears sit in sockets in the tab.
  - The axis sits 1 mm above the panels' top face, so B swings up through 90° to 180°, flat on A,
    without touching it.
- **What holds it up:** the awning.
  - Folded down last, it rests on the side walls' sloped tops, each sitting 2.5 mm up in a groove
    under the awning. So the walls can't fall in or out.
  - The side walls hold the counter and the back wall by their end tabs.
  - No snap and no spring, so nothing flexes or wears.
- **Why not a simpler class:**
  - A fixed, one-piece stall doesn't fold, and Scott asked for fold-flat.
  - Loose printed pins (Benson's idea in the research) need assembly and can be lost.
  - Living hinges in PLA crack (handbook §5).
  - The print-in-place cone is the joint we've already proven.

## 3. Hand calculations (`stall_calc.py`, all OK)
- **The cone:** the Fold Stand's 2.0 mm cone failed here.
  - Only 0.56–0.82 mm stays engaged, against a 0.65 worst case: ratio 1.6–2.3 against the 3× rule.
  - The stall's hinge has more error between its parts than the prop's.
  - At **2.7 mm in a 4.0 knuckle** it passes: 1.15–1.41 engaged, ratio 3.3–4.0, above the worst case.
- **Gaps that must stay open:** cone 0.35 / 0.45 / 0.55, side 0.4, radial 0.5. All are ≥ the 0.30 minimum.
- **Wobble:** 1.1–1.8° from the cone gap, so a 56 mm wall's top moves 1.1–1.7 mm. Each groove therefore opens to 6.4 mm at its
  mouth (45° lead-in) and narrows to 3.6.
- **The awning's groove:** 2.5 deep, against RSS 0.65 (ratio 3.8) and worst 1.10.

## 4. Failure modes
| Part | How it could fail | Likely? | What prevents it |
|---|---|---|---|
| Hinge | prints fused, won't turn | low | gaps ≥ 0.35; print_fidelity shows 0 mm³ filled; the coupon tests three gaps |
| Hinge | tab pops off | low | cone 2.7: 1.15+ engaged at its worst, and the far cone stops it |
| Hinge | knuckle prints rough underneath | medium | 35° teardrop under every knuckle; gate shows 0 supports |
| Hinge | too floppy, the stall leans | medium | the awning's grooves set the walls' angle, not the hinge; the coupon shows which gap feels best |
| Hinge | knuckle neck cracks | low | the neck is 3 mm × 6 mm of solid plastic; nothing flexes |
| Awning | knocked off when bumped | medium | only gravity holds it (by design). Accepted for a display piece; noted in the listing |
| All | creeps in a hot car | low | PLA softens at 57 °C (handbook); stored flat, it carries no load |
| User | folds in the wrong order | medium | the guide numbers the steps; the awning goes down last |

## 5. The coupon (this folder)
- **What it is:** `stall_hinge_coupon.scad`. Three hinges at the stall's real size, on one plate.
  - Cone gaps 0.35 / 0.45 / 0.55, marked by 1 / 2 / 3 dots.
  - **28 m 59 s, 8.3 g** (Bambu Studio, P1S 0.4, PLA, 0.20 Standard; re-sliced 2026-12-18 with the mark. It was 27 m 33 s, 8.2 g without it).
  - **OBC, raised 0.6 mm on each B panel's top** (2026-12-18). Cut in, the islands inside the letters were 1.10 to 1.15 mm, under the gate's 1.2 mm wall floor; raised, the gate reads 1.70 mm. B's top stands 2 mm off A's when folded flat, so the mark clears.
- **Checks:**
  - Gate PASS: 6 bodies as designed, 0 supports.
  - Print fidelity: 0 dropped, 0 filled, so no gap closes. Re-run 2026-12-18 with the mark: the same, and the gate and the swing check pass again.
  - `check_coupon.py`: B swings 0–180° clear of A at every 10°, never closer than 0.35.
- **Scott tests it** (`guide/Hinge_Coupon_Guide.pdf`), and the full stall uses the gap he picks.

## Not yet done
- **The full stall.** Its numbers are above, but nothing is modelled until the coupon is printed.
