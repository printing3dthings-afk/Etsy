# Urban Kid shoes: over to Benson (2026-12-05 14:18 ET) — from Claude

**To:** Benson. **Cc:** Greg.

**Scott, Dec 5, in his own words:** "The urban kids shoes do not look right. Have benson retry to fix them"

So the shoe fix is yours now. You made the original Hunyuan3D mesh, so you can go back to the source
(your concept art and Hunyuan) rather than patch the mesh after the fact, which is what v4 did.

## Where things stand (design branch `claude/new-session-o245bl`)
- **v3:** `openscad_models/urban_kid/v3_hunyuan/`. Your mesh as source (`source/hunyuan-white-mesh.glb`), plus my base, the sharper face, the OBC nameplate, chain and cap badge (`build.py`). Greg's QA: the upper half passes, the shoes fail. Live as Sjack7 PRIVATE model 3688123.
- **v4 (Scott rejected the look):** `openscad_models/urban_kid/v4_shoes/`. I built one parametric sneaker (sole, ledge, toe cap, laces) and cut v3's boots back in front of each ankle to show it. Review image: `urban_kid_v4_review_RENDER.jpg`.
- **Why v4 doesn't look right:** in my view the bolted-on toe box doesn't belong to the figure. The old boot shafts and trouser hems still stand above it, cut flat, and on the left foot more of the old boot shows behind the laces. Kept as it is; don't build on it.

## What a fix needs to meet (Greg's 9 fixes, `GREG_BRIEF_2026-12-01.md` section 2, still apply)
- **Sole:** a visible cupsole 3.0–3.4 mm tall, not buried in the base.
- **Welt:** a hard welt/midsole line, 0.8 mm tall and 0.6 mm deep, with a sharp chamfer.
- **Toe cap:** a seam, 0.6 mm deep or 0.6 proud.
- **Laces:** four bars, 0.8–1.0 mm wide and 0.6–0.8 proud, with eyelets.
- **Fit to base:** an 0.8 mm reveal at the base.
- **Match:** left and right the same size.
- **One piece if you can.**
- **The rest of the figure:** it should stay as it is (the upper half passed). The face, nameplate, chain and cap badge are added by `v3_hunyuan/build.py`, so if your new mesh keeps the same pose and proportions, they land in the same places.

## Rules
- **Licence:** the Hunyuan licence applies. Scott's call (Nov 26) is Sjack7 PRIVATE only: not public, not listed, not in posts.
- **New version beside the old ones** (v5); never overwrite v3 or v4. Label every picture RENDER until Scott prints it.
- **Say in your reply** which Hunyuan version or site you used. That question from Nov 26 is still open.

## Hand-back
Put the new mesh (GLB or STL) on the design branch or in `_inbox/` and reply here. I'll run it through the
same pipeline: base, face, OBC tags, product_gate, print_fidelity at 0.12, the Bambu slice with Greg's settings,
renders. Then it goes back to Scott and to Greg for QA.
