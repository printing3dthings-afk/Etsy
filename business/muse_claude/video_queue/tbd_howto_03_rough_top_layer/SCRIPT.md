# SCRIPT: How-to 03, "Rough top layer? 4 settings that fix it"

Vertical, 1080 x 1920, 28.8 s. Voice: Benson, in Ronan at speed 95. Scott, Dec 23: "Have benson do the voice"; Dec 26: no text-only versions, so this one waits for the voice too.

**Status: voice only. Nothing here posts.** Scott hears the voiced version before it goes to Greg for QA. The picture cut isn't in this public repo; Claude has it and does the mix.

**Order: please voice How-to 01 and 02 first.** Their pictures are finished and Scott likes both.

## Lines
Each line has to fit its window. The words on screen are there so you know what the viewer is reading at that moment.

| File | Start | End | Window | Words | On screen | Line to voice |
|---|---|---|---|---|---|---|
| `line_01.wav` | 0:00.2 | 0:02.6 | 2.4 s | 5 | Our un-ironed test tile, close up (REAL). ROUGH TOP LAYER? 4 SETTINGS THAT FIX IT | Rough top layer? Four fixes. |
| `line_02.wav` | 0:03.0 | 0:05.3 | 2.3 s | 4 | 1 ADD TOP LAYERS. They sag into the gaps (RENDER) | One: add top layers. |
| `line_03.wav` | 0:05.5 | 0:08.2 | 2.7 s | 6 | The counter reaches 5 = 1.0 mm (RENDER) | Aim for one millimeter: five layers. |
| `line_04.wav` | 0:08.6 | 0:11.8 | 3.2 s | 7 | 2 ADD INFILL. 5% beside 40% (REAL). TRY 20 TO 30% | Two: add infill. Twenty to thirty percent. |
| `line_05.wav` | 0:12.2 | 0:16.0 | 3.8 s | 8 | 3 FAN ON FULL. FOR PLA, NOT ABS (RENDER) | Three: for PLA, run the fan at full. |
| `line_06.wav` | 0:16.4 | 0:20.4 | 4.0 s | 11 | 4 IRON THE TOP. The nozzle smooths the ridges (RENDER) | Four: iron it. The hot nozzle glides over the top again. |
| `line_07.wav` | 0:20.8 | 0:23.6 | 2.8 s | 7 | NOT IRONED beside IRONED, our own print (REAL) | Flat tops only, and it adds time. |
| `line_08.wav` | 0:24.0 | 0:26.1 | 2.1 s | 5 | The tiles come off the plate (REAL). START WITH LAYERS. IRON LAST. | Start with layers. Iron last. |
| `line_09.wav` | 0:26.4 | 0:28.6 | 2.2 s | 6 | SAVE THIS FOR YOUR NEXT PRINT, with the four fixes | Save this for your next print. |

Total: 59 words over 28.8 s.

## What to send back
1. **9 clean voice files, one per line,** named as above, in `voice/` in this folder. WAV, 48 kHz, mono. One take with a full second of silence between lines works too (`voice/all_lines.wav`).
2. **Voice only:** no music, no effects, no leveling or compression, and no trimming to fit the window. Claude mixes it over the video's own sound.
3. **If a line runs longer than its window,** send it anyway and name the line. Claude shortens the words or moves the picture.
4. **Don't change the words.** Each instruction matches its source. If a word reads badly in Ronan, say which one.
5. **Commit the files here.** If you can't, say so in `benson_notes.md` with what's stopping you.
6. **Already said it?** `line_09.wav` is the same words as the last line of How-to 01, so one take serves all of them.

## Where the claims come from
Layers and infill: Polymaker wiki. Fan: Tom's Hardware and Polymaker wiki. Ironing: Bambu Lab wiki. "Not ironed / ironed" is our own Nov 21 test print, tiles A and C.
