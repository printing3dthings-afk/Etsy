# SCRIPT: How-to 05, "Hairy prints? 4 fixes for stringing"

Vertical, 1080 x 1920, 24.0 s. Voice: Benson, in Ronan at speed 95. Scott, Dec 23: "Have benson do the voice"; Dec 26: no text-only versions, so this one waits for the voice too.

**Status: voice only. Nothing here posts.** Scott hears the voiced version before it goes to Greg for QA. The picture cut isn't in this public repo; Claude has it and does the mix.

**Order: please voice How-to 01 and 02 first.** Their pictures are finished and Scott likes both.

## Lines
Each line has to fit its window. The words on screen are there so you know what the viewer is reading at that moment.

| File | Start | End | Window | Words | On screen | Line to voice |
|---|---|---|---|---|---|---|
| `line_01.wav` | 0:00.2 | 0:02.6 | 2.4 s | 4 | Real strings inside our infill test box (REAL). HAIRY PRINTS? 4 FIXES FOR STRINGING | Hairy prints? Four fixes. |
| `line_02.wav` | 0:03.0 | 0:04.8 | 1.8 s | 4 | 1 DRY THE FILAMENT. A spool turns in a dryer (RENDER) | One: dry the filament. |
| `line_03.wav` | 0:05.0 | 0:06.8 | 1.8 s | 5 | PLA: 50°C. PETG: 60 to 65°C. The counter reaches 8 hours (RENDER) | PLA, fifty degrees, eight hours. |
| `line_04.wav` | 0:07.2 | 0:10.6 | 3.4 s | 9 | 2 COOL THE NOZZLE. The drip stops as 220 drops to 210 (RENDER) | Two: cool the nozzle, five degrees at a time. |
| `line_05.wav` | 0:11.0 | 0:15.0 | 4.0 s | 9 | 3 CHECK RETRACTION. Strings on top, clean below. START WITH YOUR PRINTER'S PROFILE (RENDER) | Three: check retraction. Start with your printer's own profile. |
| `line_06.wav` | 0:15.4 | 0:17.2 | 1.8 s | 5 | 4 CLEAN UP WITH HEAT. Warm air shrivels the hairs (RENDER) | Four: quick heat gun pass. |
| `line_07.wav` | 0:17.4 | 0:19.0 | 1.6 s | 4 | Two seconds at most, or the print softens (RENDER) | Two seconds, no more. |
| `line_08.wav` | 0:19.4 | 0:21.2 | 1.8 s | 5 | The Gear Heart turning by hand (REAL). DRY IT FIRST. THEN TUNE. | Dry it first. Then tune. |
| `line_09.wav` | 0:21.6 | 0:23.8 | 2.2 s | 6 | SAVE THIS FOR YOUR NEXT PRINT, with the four fixes | Save this for your next print. |

Total: 51 words over 24.0 s.

## What to send back
1. **9 clean voice files, one per line,** named as above, in `voice/` in this folder. WAV, 48 kHz, mono. One take with a full second of silence between lines works too (`voice/all_lines.wav`).
2. **Voice only:** no music, no effects, no leveling or compression, and no trimming to fit the window. Claude mixes it over the video's own sound.
3. **If a line runs longer than its window,** send it anyway and name the line. Claude shortens the words or moves the picture.
4. **Don't change the words.** Each instruction matches its source. If a word reads badly in Ronan, say which one.
5. **Commit the files here.** If you can't, say so in `benson_notes.md` with what's stopping you.
6. **Already said it?** `line_09.wav` is the same words as the last line of How-to 01, so one take serves all of them.

## Where the claims come from
Drying figures: Bambu Lab, the same as our Tip 1 card. Nozzle: Prusa and QIDI. Retraction: Prusa. Heat gun: Prusa.
