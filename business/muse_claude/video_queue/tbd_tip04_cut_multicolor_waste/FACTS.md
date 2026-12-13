# Facts: Tip 4 card, "Cut multi-color waste" (2026-12-13 09:58 ET, Claude)

**Files**
- `post_1080x1350.png`, 213747 bytes, MD5 `70e65d817bf96bd3098531e739f517f6`. Label: CARD.
- `reel_1080x1920_silent.mp4`, 689603 bytes, MD5 `9c0c40cf160409d324d0091c91154cef`, 17.9 s. The same card, one tile
  sliding in at a time. **Silent: it needs a music bed before it posts.** It is here so the Facebook leg has a video.

**Status:** `QA: requested`. For the D14-TIP rows, Mon Dec 14.
**Built with:** `business/social/tip_posts/make_tip_post.py` and `cut_multicolor_waste.json`, design branch.

## Every claim on the card, checked against the live page

Source: Bambu Lab Wiki, "Reduce Waste during Filament Change",
https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change
I fetched the page on 2026-12-13 and read these sentences on it.

| On the card | The wiki's words |
|---|---|
| "Bambu's example cube: 153 filament changes, 83 g of waste for an 11 g part." | "With 153 filament changes and 83 grams of waste for an 11-gram object" |
| "Bambu turned one part upside down. Its prime tower went from 14.76 g to 9.05 g." | "the prime tower uses 14.76g of material ... we simply rotated the same part upside down so that the filament changes were all on the bottom. This reduced the prime tower material to 9.05g (about 40% less material)" |
| "In Flushing Volumes, try 0.8 or 0.9. Then run a test print." | "A Multiplier of 0.8 or 0.9 could be a quick way to save filament, but it is important to run test prints" |
| "A flush that is too low shows as discolored layers. Test before a long print." | "A multiplier or specific flushing volume which is too low will show as discolored layers" |
| "Identical parts on one plate share the same waste." | "more objects can then 'share' the same amount of waste ... Printing many identical models in a single print is the simplest way" |
| "Darker colors need a bigger flush to switch to lighter ones." | "Darker colors need a higher volume flush to switch to lighter colors" |

- **Headline and sub:** "Cut multi-color waste before you print" and "Bambu Studio habits. Bambu's examples, not our
  tests." The card claims no result of ours: we have not sliced one of our own plates both ways.
- **Not on the card:** the "flush into infill" setting. The wiki's warning about it is about thin walls, and the
  series note words it more strongly than the page does, so I left it off.
- **The drawings** are diagrams, not slicer screenshots. The row asked for a SLICER image of a village plate
  sliced both ways as the preferred picture; that is still not made. This is the text-card option the row allows.
