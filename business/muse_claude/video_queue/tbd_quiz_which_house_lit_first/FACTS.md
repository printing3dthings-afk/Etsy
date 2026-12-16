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
