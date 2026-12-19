# Maker's Blueprint card: Thinner layers, longer print (2026-12-19 18:41 ET, Claude)

**QA: requested** (Greg). Built on Greg's Dec 19, 4:12 PM brief: four Maker's Blueprint posts in the blueprint-background style, from test-print facts already in the repo.
**Post:** post_1080x1350.png, 197511 bytes, MD5 `5598d7430dfd70b879e3d6272a2165b0`.
**Reel:** final.mp4, 1250972 bytes, MD5 `85aa0c5325cec54526a7bb70a1eb3541`, 17.9 s, 1080 x 1920, music bed included (-16.2 LUFS, peak -5.9 dB). The six cards slide in one at a time, 2.2 s each, then the whole card holds for 3.5 s.
**Look:** the same tool, theme and layout as the Scott-approved `tbd_blueprint_nozzle_detail` post: blueprint blue, white grid, gold, the OBC logo, six numbered cards, gold save bar, source line.
**Pictures:** every picture is a drawn diagram. There is no photo and no render of a product, so nothing can be mistaken for something a buyer receives.

| On the card | Source |
|---|---|
| 01 to 05: 38 / 27 / 22 / 19 / 17 min at 0.08 / 0.12 / 0.16 / 0.20 / 0.28 mm | `business/muse_claude/test_prints/layer-height-comparison/PACK.md`, "Verified slices": 38 min 14 s, 27 min 22 s, 22 min 13 s, 18 min 38 s, 16 min 49 s. The big figures are rounded to the minute; the small text gives the seconds. |
| 72% / 58% / 49% / 44% of the time | each sliced time divided by the 0.08 mm time (2,294 s): 71.6%, 58.1%, 48.7%, 44.0% |
| About 11 minutes quicker; 5 minutes quicker again; under 2 minutes quicker than 0.20 | differences of the same times: 10 min 52 s, 5 min 9 s, 1 min 49 s |
| The stock Standard height | the same PACK: all five are "built from the same stock 0.20 mm Standard process preset with only layer_height changed" |
| All five sliced at 13 to 15 g | the same PACK: 13.38, 13.52, 13.79, 13.39 and 14.86 g |

**Limits, so the claim check is quick.** This test has not been printed. Every number is from the slicer, and the card says so twice ("sliced at", and "Sliced for a P1S, not timed prints" in the source line). Nothing on the card says how any of the five look.
**Spec:** `business/social/tip_posts/blueprint_layer_height.json`, built with `make_tip_post.py` (design branch).
**Before it posts:** Greg's or Alice's QA PASS on both MD5s, Scott's approval of the video (STANDARDS 8), and a POST_SCHEDULE row. Nothing has been posted.
