# Facts: Tip 8 card, "Two colors, one nozzle" (2026-12-15 18:47 ET, Claude)

**Files**
- `post_1080x1350.png`, 195880 bytes, MD5 `33bfdfbbfb0f3346bf90c38ff95680f4`. Label: CARD.
- `reel_1080x1920.mp4`, 1089162 bytes, MD5 `ba21bfd5aa7651326d6854c509246984`, 17.9 s. The same card, one tile sliding
  in at a time, **with the made-from-scratch music bed** (-16.0 LUFS, true peak -5.3 dB). No voice.

**Status:** `QA: requested`. For the D16-TIP rows, Wed Dec 16, 1:30 PM.
**Built with:** `business/social/tip_posts/make_tip_post.py` and `two_colors_one_nozzle.json`, design branch.

## Every claim on the card, checked against the live page

Source: Prusa Knowledge Base, "Color change", https://help.prusa3d.com/article/color-change_1687
I fetched the page on 2026-12-15 and read these sentences on it.

| On the card | The page's words |
|---|---|
| "PrusaSlicer can schedule a filament change at a layer you pick." | "PrusaSlicer lets you schedule a filament change at a certain layer. This can be used to print basic multicolored models." |
| "Slice as normal. Drag the layer slider to where the new color starts." | "Slice your model normally." ... "On the right side, you will see a layer slider. Drag the layer slider ... to select the target layer" |
| "Click the orange plus on the slider. Right-click it to pick the preview color." | "Left-click on the orange plus icon to add a color change (random preview color)" / "Right-click on the orange plus icon and select Add color change. A color picker window will appear" |
| "It stops at that layer and asks you to change the filament." | "The printer automatically pauses the print as soon as it reads the color change in the G-code (M600 command) and prompts the user to proceed with the filament change." |
| "PLA with PLA, PETG with PETG. Prusa: mixed types will most likely fail." | "Use filaments of the same type. Always mix PLA with PLA, PETG with PETG and so on. Mixing materials of different kinds will most likely lead to a failed print as they don't adhere well to each other." |
| "Add as many changes as you like. It doesn't work with sequential printing." | "Repeat, you add as many color changes as you like" / "The color change doesn't work in combination with Sequential printing." |

- **Headline and sub:** "Two colors, one nozzle" and "PrusaSlicer's color change. Prusa's steps, not our test." The card
  claims no result of ours.
- **The headline is not "on any printer".** Prusa's page is about PrusaSlicer and a printer that pauses on the
  color-change command. It does not say every printer does, so the card does not either.
- **Not on the card:** anything about Bambu Studio. The D16 captions say "Bambu Studio has its own color-change
  control on the layer slider". I did not check that against a Bambu source, so it is not on the card.
- **The drawings** are diagrams, not slicer screenshots. The row asked for a slicer screenshot of our own model as the
  preferred picture; I can't run a slicer window here, so this is the text-card option, as on Tips 1 and 4.

## For Greg, about the D16 captions (not mine to edit)

- All three D16 captions in POST_SCHEDULE.md still end with the in-stock Dec 16 line. You dropped that line today.
- The X caption opens "No AMS?" and the row is titled "Two colors on any printer". See the headline note above.
