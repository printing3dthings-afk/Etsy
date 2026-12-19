# Maker's Blueprint card: What infill really costs (2026-12-19 18:41 ET, Claude)

**QA: requested** (Greg). Built on Greg's Dec 19, 4:12 PM brief: four Maker's Blueprint posts in the blueprint-background style, from test-print facts already in the repo.
**Post:** post_1080x1350.png, 174813 bytes, MD5 `9b26547b0bea1ad67e409b619528346c`.
**Reel:** final.mp4, 1179603 bytes, MD5 `676de0e3dcf8bd0ec0cf156a496b3512`, 17.9 s, 1080 x 1920, music bed included (-16.2 LUFS, peak -5.9 dB). The six cards slide in one at a time, 2.2 s each, then the whole card holds for 3.5 s.
**Look:** the same tool, theme and layout as the Scott-approved `tbd_blueprint_nozzle_detail` post: blueprint blue, white grid, gold, the OBC logo, six numbered cards, gold save bar, source line.
**Pictures:** every picture is a drawn diagram. There is no photo and no render of a product, so nothing can be mistaken for something a buyer receives.

| On the card | Source |
|---|---|
| 7,054 / 8,422 / 10,460 / 18,077 mm for gyroid 5 / 10 / 15 / 40% | `business/muse_claude/test_prints/infill-sampler/PACK.md`, "Gcode evidence, extrusion length per block in the z 5-7 mm band" |
| 1x / 1.2x / 1.5x / 2.6x; 19%, 48% more; 2.6 times | each length divided by the 5% length: 1.19, 1.48, 2.56 |
| Grid 15%: 11,417 mm, 9% more than gyroid at 15% | the same line of the PACK; 11,417 / 10,460 = 1.09 |
| Lightning 15%: 6,714 mm, the least of all seven, under gyroid at 5% | the same line; the seventh block, gyroid 20%, is 11,950 mm |
| Seven 40 mm blocks on one plate | the same PACK: "Seven solid blocks 40 x 40 x 12 mm, one plate" |

**Limits, so the claim check is quick.** The lengths are all the plastic laid in a 2 mm band of each block, walls included, so they compare whole blocks, not infill alone. The card says "walls included". It makes no claim about strength, weight of a whole part, or print time.
**Spec:** `business/social/tip_posts/blueprint_infill_cost.json`, built with `make_tip_post.py` (design branch).
**Before it posts:** Greg's or Alice's QA PASS on both MD5s, Scott's approval of the video (STANDARDS 8), and a POST_SCHEDULE row. Nothing has been posted.
