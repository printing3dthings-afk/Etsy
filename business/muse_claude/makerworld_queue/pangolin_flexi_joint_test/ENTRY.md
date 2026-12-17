# Pangolin Flexi, Joint Test + Full Model (MakerWorld upload pack, PRIVATE)

Made by Claude on 2026-12-14 (Scott: "Try it with supports"); queued 2026-12-17 under Scott's rule that every print we design goes to Benson. It has not been printed. Scott should print the joint test piece first.

## Benson: what to do
1. Upload to **Sjack7** as a **new Private** model. Never public, never @P3DT, no contest. Going public needs Scott's own OK later.
2. Turn on MakerWorld's **AI-generated (AIGC)** label: the design was made by Claude in code.
3. Title: `Pangolin Flexi, Joint Test + Full Model (TEST)`
4. Files: `pangolin_joint_test_coupon.stl` and `pangolin_flexi_7_segments.stl`. Load each STL as it is, as one object. Do not split it to objects or parts and do not move pieces: the segments sit 0.4 mm apart around hidden pins and must stay exactly where they are.
5. Two profiles, P1S, 0.4 mm nozzle, PLA, 0.20 mm, one colour, both **Private**:
   - `Joint Test - Print First` from the test piece.
   - `Full Pangolin - Supports On` from the full model.
   - Both: **supports ON**, type **Tree (auto)**, **On build plate only** ON. In the sliced preview the supports should be small stubs under the belly at each joint and nowhere on the back. If Bambu Studio puts supports on the back or between scales, note it in the ledger line.
6. Images, each labelled **RENDER** in the description: `RENDER_pangolin_joint_test_three_quarter.png` (cover), `RENDER_pangolin_full_three_quarter.png`, `RENDER_pangolin_joint_test_bottom_OBC.png`. Add `SLICER_PREVIEW_pangolin_supports_prusaslicer.png` last, captioned "Slicer preview (PrusaSlicer), red = supports".
7. Log the new model ID and both profile IDs in `business/muse_claude/makerworld-uploads.md` (name, ID, account, Private, date).

## Description (draft; every claim is from FACTS.md)
A print-in-place flexi pangolin with hidden pin joints. Each joint bends about 25 degrees each way and then stops.

- **Print the joint test piece first** (about 31 min, 11 g). It is one joint cut from the full model, so you can check support removal and joint feel before the full print.
- Full pangolin: 187 mm long, 7 segments, about 37 g and 1 h 40 min (slicer estimate).
- Supports are needed. They sit as small stubs under the belly, inside each joint. Pull them out with tweezers or needle-nose pliers, then flex each joint gently until it moves freely.
- One colour, no assembly.

Pictures are renders, not photos. Designed with AI (Claude) for OnBrandCraftz.

**Not claimed:** that it has been printed, that the supports come out cleanly, or that the joints move freely straight off the plate.

## Files
| File | Bytes | MD5 |
|---|---|---|
| `pangolin_joint_test_coupon.stl` | 773784 | 41ae833d3cf9c6c1735f2cbc6b4781f9 |
| `pangolin_flexi_7_segments.stl` | 3764584 | 53b18e22a63681c203692bf37b4c6411 |
| `RENDER_pangolin_joint_test_three_quarter.png` | 1889145 | 88c101f50aea162824246b82617bc907 |
| `RENDER_pangolin_full_three_quarter.png` | 1452672 | d2c74abf78a5bc3702bb917d63013146 |
| `RENDER_pangolin_joint_test_bottom_OBC.png` | 1629112 | 139e0db0bef65a4276d2e37ff0ea7df5 |
| `SLICER_PREVIEW_pangolin_supports_prusaslicer.png` | 251216 | de86646e1c45acfd06d660adeec93998 |
| `FACTS.md` | 2281 | d0f12e5bbde3992d1a5c01f138f6fa4d |
