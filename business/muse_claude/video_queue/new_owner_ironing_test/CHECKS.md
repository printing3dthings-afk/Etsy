# Checks against VIDEO_DESIGN_STANDARD.md: new_owner_ironing_test

Written by make_cut.py from the finished file. Rules 5 (fonts) and 8 (color) are fixed in the tool.
Rule 12 (claims) is in the video's FACTS.md. Rule 1's picture is for a person: first_frame.jpg.

| Rule | Result | What was measured |
|---|---|---|
| 1 first second | PASS | first words at 1.5 s, 5 words; see first_frame.jpg for the picture |
| 2 length | PASS | 11.8 s (real footage: 7 to 15 s) |
| 3 shots | PASS | no animated scene over 5 s, no real shot over 3.5 s |
| 4 transitions | PASS | 0 printed-bands transition, hard cuts elsewhere |
| 6 captions | PASS | 7 words and 2 lines at most, each up long enough to read |
| 7 safe box | PASS | all text inside x 90 to 990, y 260 to 1660 |
| 9 labels | PASS | a chip on every shot: REAL |
| 10 sound | PASS | -16.0 LUFS, true peak -6.1 dB; every shot has sound |
| 11 last 3 seconds | PASS | ends on the opening picture with the follow line |

## Read back by eye (2026-12-25 18:42 ET, Claude)
- **First second:** frames at 0.0, 0.2, 0.4, 0.6 and 0.8 s viewed. The plate is already bending in the opening frames and the tiles are loose by 0.2 s. The first three frames are the same picture (0.07 s), as in the earlier cuts this tool made.
- **Hook:** arrives at 1.5 s, after the pop, so the pop is seen clear. From 1.5 to 3.0 s the words sit over part of the loose tiles as the phone follows them to the table. The tiles sit high in Scott's frame for the whole clip, so no crop clears them. This is the one close call.
- **Photo shot:** the top right tile is whole in frame and its diagonal lines show; the caption box covers the letters of the two lower tiles, not the top row it talks about.
- **Labels:** `REAL` chip top left on all four shots. Nothing is rendered or stock.
- **End:** the last shot is the same clip as the first and carries the closing question from 9.3 s.
- **Length:** 11.9 s by ffprobe; Greg asked for 10 to 12 s.
