# Maker's Blueprint card: Fuzzy skin, by the numbers (2026-12-19 18:41 ET, Claude)

**QA: requested** (Greg). Built on Greg's Dec 19, 4:12 PM brief: four Maker's Blueprint posts in the blueprint-background style, from test-print facts already in the repo.
**Post:** post_1080x1350.png, 226265 bytes, MD5 `3937e9c5a1327923df8c96ae36f32e67`.
**Reel:** final.mp4, 1272787 bytes, MD5 `1e335d968b958fa5a7a71bb04d6ec0e7`, 17.9 s, 1080 x 1920, music bed included (-16.2 LUFS, peak -5.9 dB). The six cards slide in one at a time, 2.2 s each, then the whole card holds for 3.5 s.
**Look:** the same tool, theme and layout as the Scott-approved `tbd_blueprint_nozzle_detail` post: blueprint blue, white grid, gold, the OBC logo, six numbered cards, gold save bar, source line.
**Pictures:** every picture is a drawn diagram. There is no photo and no render of a product, so nothing can be mistaken for something a buyer receives.

| On the card | Source |
|---|---|
| 0.06, 0.12 and 0.18 mm, all at 0.12 mm point distance | `business/muse_claude/test_prints/fuzzy-skin-sampler/PACK.md`: CUP_006 / CUP_012 / CUP_018, "thickness 0.06 mm, point distance 0.12 mm" and so on |
| It applies to external walls. The inside of each cup stays smooth. | the same PACK: "Fuzzy applies to external walls only, so cup insides stay smooth as a built-in control." |
| +48%: 2,624 mm of plastic path off, 3,895 mm at 0.18, in a 1 mm band | the same PACK, "Gcode evidence, z 20-21 mm band"; 3,895 / 2,624 = 1.48 |
| 5x the moves: 890 segments off, 4,676 at 0.18 | the same line; 4,676 / 890 = 5.25 |
| The four-cup plate slices at 2 h 53 min | the same PACK, "Verified slice: 2 hr 53 min" |
| Our pick: 0.12 or 0.18. 0.06 wasn't picked. | `business/muse_claude/makerworld-uploads.md`, "Test result - Fuzzy Skin (2026-11-26)": Scott printed all four and said "I like both .12 and .18" |

**Limits, so the claim check is quick.** "All those moves take time" is the PACK's own reason for the long slice ("fuzzy toolpaths are slow - thousands of extra segments per layer"); the card doesn't give a time for a plate without fuzzy skin. The pick is Scott's taste on one print, not a rule.
**Spec:** `business/social/tip_posts/blueprint_fuzzy_numbers.json`, built with `make_tip_post.py` (design branch).
**Before it posts:** Greg's or Alice's QA PASS on both MD5s, Scott's approval of the video (STANDARDS 8), and a POST_SCHEDULE row. Nothing has been posted.
