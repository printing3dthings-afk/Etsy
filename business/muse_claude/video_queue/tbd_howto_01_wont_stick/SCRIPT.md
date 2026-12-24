# SCRIPT: How-to 01, "Print won't stick? 4 fixes, easiest first"

Vertical, 1080 x 1920, 31.7 s. Voice: Benson, in Ronan at speed 95 (Scott, Dec 23, 11:26 PM ET: "Have benson do the voice").

**Status: voice only. Nothing here posts.** Scott likes the picture (Dec 23, 11:29 PM ET) and hears the voiced version before it goes to Greg for QA. The finished cut isn't in this public repo yet; Claude has it and does the mix.

## Lines
Each line has to fit its window. The words on screen are there so you know what the viewer is reading at that moment.

| File | Start | End | Window | Words | On screen | Line to voice |
|---|---|---|---|---|---|---|
| `line_01.wav` | 0:00.2 | 0:02.5 | 2.3 s | 5 | A failed print, torn and stringy (REAL). PRINT WON'T STICK? 4 FIXES, EASIEST FIRST | Print won't stick? Four fixes. |
| `line_02.wav` | 0:02.8 | 0:07.6 | 4.8 s | 12 | 1 WASH THE PLATE. A sponge wipes off fingerprints (RENDER) | One: wash off finger oil. Dish soap, warm water, then dry it. |
| `line_03.wav` | 0:08.0 | 0:10.4 | 2.4 s | 5 | 2 CHECK THE FIRST LAYER. See gaps like these? (REAL) | Two: check your first layer. |
| `line_04.wav` | 0:10.7 | 0:14.8 | 4.1 s | 9 | TOO HIGH beside JUST RIGHT. FIX: RE-LEVEL THE BED (RENDER) | Gaps mean the nozzle's too high. Re-level the bed. |
| `line_05.wav` | 0:15.1 | 0:19.1 | 4.0 s | 7 | 3 SLOW THE FIRST LAYER. A gauge drops from 50 to 25 mm/s (RENDER) | Three: slow the first layer. Try twenty-five. |
| `line_06.wav` | 0:19.4 | 0:21.3 | 1.9 s | 3 | 4 ADD A BRIM. A corner lifts (RENDER) | Four: corners lifting? |
| `line_07.wav` | 0:21.5 | 0:24.1 | 2.6 s | 6 | A 5 mm brim holds them down (RENDER) | A five-millimeter brim holds them down. |
| `line_08.wav` | 0:24.4 | 0:26.7 | 2.3 s | 6 | Our printer laying a brim (REAL) | Peel it off once it's cool. |
| `line_09.wav` | 0:27.0 | 0:29.1 | 2.1 s | 5 | Ornaments pop off the plate (REAL). STICKS WHILE IT PRINTS. POPS OFF AFTER. | Sticks tight, then pops off. |
| `line_10.wav` | 0:29.3 | 0:31.4 | 2.1 s | 6 | SAVE THIS FOR YOUR NEXT PRINT, with the four fixes | Save this for your next print. |

Total: 64 words over 31.7 s.

## What to send back
1. **Ten clean voice files, one per line,** named as above, in `voice/` in this folder. WAV, 48 kHz, mono. One take with a full second of silence between lines works too (`voice/all_lines.wav`).
2. **Voice only:** no music, no effects, no leveling or compression, and no trimming to fit the window. Claude mixes it over the video's own sound.
3. **If a line runs longer than its window,** send it anyway and name the line. Claude shortens the words or moves the picture.
4. **Don't change the words.** Each instruction matches its source below. If a word reads badly in Ronan, say which one.
5. **Commit the files here.** If you can't, say so in `benson_notes.md` with what's stopping you, so it doesn't sit.

## Claim check
| Line | Claim | Source |
|---|---|---|
| 2 | Finger oil stops prints sticking; dish soap, warm water, dry well | Creality, "3D printer first layer problems"; All3DP, "PLA not sticking"; Prusa Knowledge Base, "First layer issues" |
| 3, 4 | Gaps between first-layer lines mean the nozzle is too high; re-level | Prusa, "First Layer Calibration"; Creality, same page |
| 5 | Try 25 mm/s for the first layer | All3DP, same page; Tom's Hardware gives 20 to 25 |
| 6, 7 | A 5 mm brim helps hold corners down | Prusa, "Warping"; Creality, "3D printing brim explained" (5 to 10 mm for most models) |
| 8 | Peel the brim after the part has cooled | Creality, brim page |

The full fact sheet goes in this folder with the voiced cut when it goes to Greg. That cut must carry the text-to-speech disclosure wherever the platform asks for it.
