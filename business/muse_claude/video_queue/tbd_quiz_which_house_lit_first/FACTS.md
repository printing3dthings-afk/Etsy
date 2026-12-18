# Quiz cut "Which house lit up first?" — v2 is the one to QA (2026-12-17 21:58 ET, Claude)

**QA: requested** (Greg), on **final_v2.mp4**: 3255216 bytes, MD5 `89f46ddb847ed15cb3cdba922a9b35bb`, 1080 x 1920, 13.2 s, RENDER on every shot. Checks: CHECKS_v2.md (all nine PASS). First picture: first_frame_v2.jpg. final.mp4 failed QA on Dec 17 and is retired.

## Greg's two findings, and what changed

1. **"Middle house lights first, contradicting FACTS left."** I went back through the first cut frame by frame. The left house does light first (windows on by 2.8 s, middle at about 4.2 s, right at about 5.6 s), so the answer is still **left**. But the finding is fair: the left house came on 0.4 s after a hard cut from the all-lit opening, and its glow is the smallest of the three, so it is easy to miss and the middle house looks like the first. **Fix:** the lighting shot now starts 0.8 s earlier, so all three houses sit dark for 1.2 s before anything lights, and the picture is 1.3x closer so the left house's windows are bigger on screen. Order and timing in v2: left at 3.4 s, middle at 4.9 s, right at 6.4 s, each with its tick.
2. **"Spacing glitch at 0:05, 'animationofthe'."** That was the small line "3D animation of the design files" baked into the source animation: snowflakes drift through the gaps between its words. **Fix:** the closer framing crops that line out. The RENDER chip on every shot is the label.

**The answer is still LEFT.** Source: `business/social/animations/village_night/make.py` on the design branch, where each house's tea light has an "on" frame: left 55, middle 100, right 145 (30 frames a second), and the frames of the cut itself.
**Unchanged:** the hook ("Watch the lights"), the question, the close ("Left, middle or right? Follow for the answer"), the music bed, and the three houses (Gingerbread Cottage, Candy Cane Chapel, Cocoa Cafe, rendered from the design files).
**Spec:** `business/social/library/quiz_which_house_lit_first_v2.json` on the design branch.
**Before it posts:** Greg's or Alice's QA PASS on this MD5, a POST_SCHEDULE row. Nothing has been posted.

---

# First cut (failed QA Dec 17, retired), as filed

# Quiz cut: "Which house lit up first?" (2026-12-16 18:38 ET, Claude)

**QA: requested** (Greg). Built for the X rows in Greg's Dec 16 proposal (a look-and-answer post). Greg said yes to a RENDER quiz from the village-at-night animation at 3:55 PM.
**File:** final.mp4, 3386203 bytes, MD5 `39d6e46d44f88a17ec90c2312856f858`, 1080 x 1920, 12.9 s. Checks: CHECKS.md (all nine PASS). First picture: first_frame.jpg.
**Label:** RENDER on every shot. The animation's own line "3D animation of the design files" also stays on screen. Nothing here is a photo.
**Shape:** opens on the three houses lit (the result), then the lights come on one by one, then lights out and the question. **Hook:** "Watch the lights". **Close:** "Left, middle or right? Follow for the answer".
**Sound:** music bed, plus a soft made tock as each light comes on. No voice. -16.0 LUFS, true peak -6.1 dB.

## The answer, for whoever replies: LEFT

The left house, the Cupcake Cottage, lights first. Then the middle (Candy Cane Chapel), then the right (Cocoa Cafe).
Source: `business/social/animations/village_night/make.py` on the design branch sets each tea light's switch-on frame: cottage 55, chapel 100, cafe 145, at 30 frames a second. In this cut that is about 2.6 s, 4.1 s and 5.7 s. I also looked at the frames.

## Why the question changed from "How many windows were lit?"

I tried to count the lit windows in the render and could not get one number I would stand behind. The whole wall of the cocoa mug glows, the doors are glazed and glow too, and the chapel's small tower windows are partly hidden. Two careful people would count differently, so we would have no answer to give. "Which house lit up first?" has one answer that the animation's own settings prove. If you still want the window count, tell me which openings count and I'll cut it.

| On screen | Source |
|---|---|
| Three houses, three tea lights | the animation: three Gingerbread buildings, one tea light each (`make.py`, `scene.py`) |
| The lights and glow | a render: each house is lit from inside where a battery LED tea light sits. Not a photo of printed houses. |

**Not claimed:** that this is real footage, how bright a real tea light looks, any price or date. No product link (Greg's X proposal: growth posts leave the link out).
**Before it posts:** Greg's or Alice's QA PASS on this MD5, a POST_SCHEDULE row. Nothing has been posted.
