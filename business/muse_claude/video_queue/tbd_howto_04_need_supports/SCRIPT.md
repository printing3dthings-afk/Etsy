# SCRIPT: How-to 04, "Need supports? 4 checks before you print"

Vertical, 1080 x 1920, 25.6 s. Voice: Benson, in Ronan at speed 95. Scott, Dec 23: "Have benson do the voice"; Dec 26: no text-only versions, so this one waits for the voice too.

**Status: voice only. Nothing here posts.** Scott hears the voiced version before it goes to Greg for QA. The picture cut isn't in this public repo; Claude has it and does the mix.

**Order: please voice How-to 01 and 02 first.** Their pictures are finished and Scott likes both.

## Lines
Each line has to fit its window. The words on screen are there so you know what the viewer is reading at that moment.

| File | Start | End | Window | Words | On screen | Line to voice |
|---|---|---|---|---|---|---|
| `line_01.wav` | 0:00.2 | 0:02.6 | 2.4 s | 5 | Our failed overhang test turns to spaghetti (REAL). NEED SUPPORTS? 4 CHECKS BEFORE YOU PRINT | Need supports? Check these four. |
| `line_02.wav` | 0:03.0 | 0:06.8 | 3.8 s | 9 | 1 CHECK THE ANGLE. A Y prints clean, a T droops (RENDER) | One: the angle. Past forty-five degrees, it can droop. |
| `line_03.wav` | 0:07.2 | 0:08.9 | 1.7 s | 5 | 2 CHECK THE GAP. Our bridging test (REAL) | Two: short gaps can bridge. |
| `line_04.wav` | 0:09.1 | 0:10.6 | 1.5 s | 3 | Our test, no supports: clean at 10 mm only (REAL) | Ours: ten millimeters. |
| `line_05.wav` | 0:11.0 | 0:12.7 | 1.7 s | 4 | 3 TURN IT AROUND. A T with supports under its arms (RENDER) | Three: turn it around. |
| `line_06.wav` | 0:13.0 | 0:15.2 | 2.2 s | 5 | It flips over and needs none (RENDER) | Flat side down, no support. |
| `line_07.wav` | 0:15.6 | 0:18.0 | 2.4 s | 6 | 4 STILL NEED THEM? Tree supports grow under a mushroom (RENDER) | Four: still need them? Pick trees. |
| `line_08.wav` | 0:18.3 | 0:20.6 | 2.3 s | 5 | The trees peel away (RENDER) | Stuck? Add top Z distance. |
| `line_09.wav` | 0:21.0 | 0:22.9 | 1.9 s | 5 | Our bridging test (REAL). THE BEST SUPPORT IS NO SUPPORT. | The best support is none. |
| `line_10.wav` | 0:23.2 | 0:25.4 | 2.2 s | 6 | SAVE THIS FOR YOUR NEXT PRINT, with the four checks | Save this for your next print. |

Total: 53 words over 25.6 s.

## What to send back
1. **10 clean voice files, one per line,** named as above, in `voice/` in this folder. WAV, 48 kHz, mono. One take with a full second of silence between lines works too (`voice/all_lines.wav`).
2. **Voice only:** no music, no effects, no leveling or compression, and no trimming to fit the window. Claude mixes it over the video's own sound.
3. **If a line runs longer than its window,** send it anyway and name the line. Claude shortens the words or moves the picture.
4. **Don't change the words.** Each instruction matches its source. If a word reads badly in Ronan, say which one.
5. **Commit the files here.** If you can't, say so in `benson_notes.md` with what's stopping you.
6. **Already said it?** `line_10.wav` is the same words as the last line of How-to 01, so one take serves all of them.

## Where the claims come from
Angle: Hubs and All3DP. Gap: our own bridging test ("Good for the smallest one", Scott, Nov 24; the smallest gap is 10 mm), printed with supports off. Turning the model: All3DP. Tree supports and top Z distance: Bambu Lab wiki, All3DP and Polymaker wiki.
