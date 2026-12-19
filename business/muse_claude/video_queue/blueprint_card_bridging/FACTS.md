# Maker's Blueprint card: How far can it bridge? (2026-12-19 18:41 ET, Claude)

**QA: requested** (Greg). Built on Greg's Dec 19, 4:12 PM brief: four Maker's Blueprint posts in the blueprint-background style, from test-print facts already in the repo.
**Post:** post_1080x1350.png, 175408 bytes, MD5 `33e01bce8239c75fb23ab728f6262911`.
**Reel:** final.mp4, 1202900 bytes, MD5 `2d0ffab5bc23373fbafdaf2cf4502cb4`, 17.9 s, 1080 x 1920, music bed included (-16.2 LUFS, peak -5.9 dB). The six cards slide in one at a time, 2.2 s each, then the whole card holds for 3.5 s.
**Look:** the same tool, theme and layout as the Scott-approved `tbd_blueprint_nozzle_detail` post: blueprint blue, white grid, gold, the OBC logo, six numbered cards, gold save bar, source line.
**Pictures:** every picture is a drawn diagram. There is no photo and no render of a product, so nothing can be mistaken for something a buyer receives.

| On the card | Source |
|---|---|
| Six gaps, 10 to 60 mm. Front row 10, 30 and 50 mm. Back row 20, 40 and 60. | `business/muse_claude/test_prints/bridging-span-test/PACK.md`: "front row gaps 10 / 30 / 50 mm, back row gaps 20 / 40 / 60 mm" |
| Supports off | the same PACK: "Supports off by design (the test IS unsupported spanning)" |
| Each bar is 5 mm wide and 3 mm thick, and lands on a post at each end | the same PACK: "Bridge bars 5 mm wide x 3 mm thick ... post-centre to post-centre so each span is fully supported at both ends" |
| The face to judge is the bottom of each bar | the same PACK: "the measured surfaces are the bridge undersides" |
| The 10 mm bar was clean. The longer ones had slight stringing underneath. | Scott, recorded in `openscad_models/real_timelapses/README.md` (design branch, Nov 24): "Good for the smallest one. The rest have stringing slightly on the underside." |
| 51 min, 36 g: the Standard profile slices at 50 min 42 s and 36 g | the same PACK: "Verified slice: 50 min 42 sec - 36.04 g" |

**Limits, so the claim check is quick.** The result is one print on our P1S; the source line says "One print: your limit may differ." The record doesn't say which of the two profiles was printed, so the 51 minutes is given as the Standard profile's sliced time, not as how long our print took.
**Spec:** `business/social/tip_posts/blueprint_bridging_test.json`, built with `make_tip_post.py` (design branch).
**Before it posts:** Greg's or Alice's QA PASS on both MD5s, Scott's approval of the video (STANDARDS 8), and a POST_SCHEDULE row. Nothing has been posted.
