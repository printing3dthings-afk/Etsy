# SCRIPT: How-to 06, "Your first 3D print, start to finish"

Vertical, 1080 x 1920, 30.4 s. Voice: Benson, in Ronan at speed 95. Scott, Dec 23: "Have benson do the voice"; Dec 26: no text-only versions, so this one waits for the voice too.

**Status: voice only. Nothing here posts.** Scott hears the voiced version before it goes to Greg for QA. The picture cut isn't in this public repo; Claude has it and does the mix.

**Order: please voice How-to 01 and 02 first.** Their pictures are finished and Scott likes both.

## Lines
Each line has to fit its window. The words on screen are there so you know what the viewer is reading at that moment.

| File | Start | End | Window | Words | On screen | Line to voice |
|---|---|---|---|---|---|---|
| `line_01.wav` | 0:00.2 | 0:02.6 | 2.4 s | 7 | Santa's Workshop growing on our printer (REAL). YOUR FIRST 3D PRINT. START TO FINISH, 6 STEPS | Your first 3D print, start to finish. |
| `line_02.wav` | 0:03.0 | 0:05.8 | 2.8 s | 5 | 1 PICK A SMALL MODEL. A heart turns in a drawn slicer window (DIAGRAM) | One: pick a small model. |
| `line_03.wav` | 0:06.2 | 0:09.8 | 3.6 s | 7 | 2 MATCH THESE THREE: printer, plate, filament (DIAGRAM) | Two: match your printer, plate and filament. |
| `line_04.wav` | 0:10.2 | 0:14.2 | 4.0 s | 8 | 3 SLICE, THEN LOOK. The layers build up (DIAGRAM) | Three: slice it, then scroll through every layer. |
| `line_05.wav` | 0:14.6 | 0:17.0 | 2.4 s | 6 | 4 CLEAN PLATE, PRINT (RENDER) | Four: clean the plate, then print. |
| `line_06.wav` | 0:17.4 | 0:20.8 | 3.4 s | 7 | 5 WATCH LAYER ONE (RENDER) | Five: watch layer one. Don't walk away. |
| `line_07.wav` | 0:21.2 | 0:23.2 | 2.0 s | 4 | The gold Santa sack grows on our printer (REAL) | Then let it work. |
| `line_08.wav` | 0:23.6 | 0:25.8 | 2.2 s | 5 | 6 COOL, THEN FLEX. The heart pops off (RENDER) | Six: cool it, then flex. |
| `line_09.wav` | 0:27.8 | 0:30.2 | 2.4 s | 6 | SAVE THIS FOR YOUR FIRST PRINT, with the six steps | Save this for your first print. |

Total: 55 words over 30.4 s.

## What to send back
1. **9 clean voice files, one per line,** named as above, in `voice/` in this folder. WAV, 48 kHz, mono. One take with a full second of silence between lines works too (`voice/all_lines.wav`).
2. **Voice only:** no music, no effects, no leveling or compression, and no trimming to fit the window. Claude mixes it over the video's own sound.
3. **If a line runs longer than its window,** send it anyway and name the line. Claude shortens the words or moves the picture.
4. **Don't change the words.** Each instruction matches its source. If a word reads badly in Ronan, say which one.
5. **Commit the files here.** If you can't, say so in `benson_notes.md` with what's stopping you.

## Where the claims come from
Small model, matching the profile, watching the first layer and cooling: Creality. Printer setting: a P1S workshop guide. Slice and preview: All3DP. First layer: Snapmaker. Washing and flexing: the sources of How-to 01 and 02.
