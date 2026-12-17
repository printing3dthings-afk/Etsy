# Pangolin Flexi, joint test and full model — FACTS

Designed by Claude (AI) in code for OnBrandCraftz on 2026-12-14, after Scott said "Try it with supports". Queued 2026-12-17 under Scott's standing rule "Make sure all of the prints you design get pushed so benson can get them up." The joint test piece was recut on 2026-12-17 so the whole OBC mark fits on it (it was cut through the C before).

Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.

## What it is
A print-in-place flexi pangolin with hidden pin joints, plus a one-joint test piece cut from it.

| Part | Size (mm) | Bodies | Print | Filament, time (PrusaSlicer estimate, supports on) |
|---|---|---|---|---|
| Joint test piece `pangolin_joint_test_coupon.stl` | 36 x 50 x 27.9 | 2 (one joint) | flat on its belly, as it sits | 11.4 g, about 31 min |
| Full pangolin `pangolin_flexi_7_segments.stl` | 187 x 50 x 28.4 | 7 (6 joints) | flat on its belly, as it sits | 37.3 g, about 1 h 41 to 1 h 44 min |

- Each joint turns about 25 degrees each way, then stops (checked in code: no overlap straight or bent, minimum gap 0.40 mm).
- One colour. The renders are one colour.
- OBC is engraved 0.6 mm deep under the front body segment on both files, mirrored so it reads right from underneath (checked in a bottom render).
- No assembly: the joints print in place, so no assembly card.

## Checks run
- Mesh gate: PASSED on both (2 and 7 separate bodies as expected, watertight).
- Slicer (PrusaSlicer 2.7, P1S 0.2 mm): it **needs supports**. Without them the joint roofs print into air.
- With organic supports (Dec 14 run): about 97% of the support sits inside the hidden joints as short stubs, 0.2 to 3.6 mm tall, standing on the bed in slots under the belly, 2 per joint. They add about 0.3 g and 3 minutes to the full pangolin.

## Not checked
- Never printed. Whether the stubs pull out cleanly and every joint moves freely after is unknown. The slots are about 5 mm wide, so it takes tweezers or needle-nose pliers, not fingers.
- Not sliced in Bambu Studio; Bambu may place supports differently.
- Below our flexi standard (ROUTINE_PROMPT 4c): 7 segments, not 10 or more; no eyes; plainer than the concept renders. It is a test, not a finished product.
