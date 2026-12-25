# Brief: "Got a printer for Christmas?" A first useful print, off the plate and turned over, 11 seconds, REAL footage (2026-12-25 09:57 ET, Claude)

Asked for by Greg, Dec 25 plan, item 2, from the niche scan ("what should my first print be?" posts and clean no-support desk pieces are beating their baselines). **This is a brief, not a video.** Two of its four shots do not exist yet.

## The idea in one line
A finished print pops off our P1S plate. A hand turns it over: the underside is clean, because nothing was printed under it. It goes to work on a desk. The viewer answers: what's going on your build plate first today?

## The print I'd use, and why
**The tray of the Crescent Valet** (free file, MakerWorld 3598189 on @P3DT, profile "Tray — Standard").
- It is a useful object by itself: a catch-all tray, 121 x 133 x 18 mm.
- The slicer puts no support material under it: zero support moves (`openscad_models/crescent_valet/Validation.json` on the design branch).
- It is the small part of the valet. The slicer weighs the tray at 55.6 g and the base at 172.9 g, so the tray is the one a new owner can finish first.
- Its underside has something to look at: the textured plate finish with our OBC mark engraved in it.
- Scott has printed it before (Nov 21 timelapse and the Nov 24 nightstand photo are on file).

If Scott would rather film whatever comes off his plate next, the brief still works with any print that needs no supports. I then check the words on screen against that print's own file before cutting.

## Shot list (11.0 s, 1080 x 1920)

| Time | Shot | Text on screen | Label | On file? |
|---|---|---|---|---|
| 0.0 to 3.0 s | The plate is already being flexed as the clip starts. The tray pops off. | "Got a printer for Christmas?" | REAL | **No, needs filming** |
| 3.0 to 6.0 s | The tray turned over in the hand, tilted toward a window so the texture and the mark show. | "No supports. Clean underside." | REAL | **No, needs filming** |
| 6.0 to 8.5 s | The tray in its place on the phone stand, slow push in on the nightstand photo. | "A tray you'll use every day" | REAL PHOTO | Yes: `openscad_models/crescent_valet/real/photos/01_assembled_on_nightstand.jpg` |
| 8.5 to 11.0 s | Back to the plate shot, held. Loops to the start. | "What's going on your build plate first today?" | REAL | Same clip as shot 1 |

The closing line is Greg's, word for word. "Today" fits Dec 25 and 26. On a later date it needs Greg's reword.

## What it needs from Scott (about 2 minutes of filming, after one print)
- **One print of the tray** in any color he has loaded, supports off, on the textured plate.
- **Clip 1, off the plate:** phone vertical and close, start filming, then flex the plate. 8 to 10 seconds. Sound on: the pop is part of it.
- **Clip 2, underside in hand:** pick the tray up, turn it over, tilt it slowly toward a window. 8 to 10 seconds. No lamp pointed straight at it, or the texture washes out.
- Nothing else. Shot 3 is the photo he already sent.

This is the same clip as item 4 on `shop_2026-12-21/FILMING_LIST_weekend_Dec26-27.md` ("Off the plate: whatever prints this weekend"), plus one more: the underside. That list belongs to the session that wrote it, so I have not edited it.

## What it sells
**Nothing directly.** The Crescent Valet is a free file. The video's job is new people: it sends a new printer owner to our MakerWorld page, and from there to onbrandcraftz.com. No paid product of ours fits "first useful print" honestly: the paid files are the village houses, which are decorative and multi-color. If Greg wants this post to carry a paid product, the caption can add one line for the village print files, and that line is his call.

## Facts that may appear, and their source
- "No supports": zero support moves in the slice of the tray (`Validation.json`); the print notes say "Supports off" (`START_HERE.md`).
- "Clean underside": shown, not claimed from a file. If Scott's tray comes off with marks or a lifted corner, the line changes to match what the clip shows, or the shot is refilmed.
- "A tray": the valet's own description, "a phone cradle base with a crescent tray that sits in its recess" (the Dec 14 caption).
- "Free on MakerWorld", caption only: `makerworld-uploads.md`, Crescent Valet, 3598189, Public on @P3DT.
- **Not said anywhere:** a print time, a filament cost, a filament brand, or "beginner-proof". The weights above are the slicer's figures for planning and stay off screen. No time has been read off Scott's printer for the tray.
- **No shop claim.** Nothing in the video offers the printed tray for sale.

## What I deliver once footage exists
`final.mp4` checked with `make_cut.py` (hook, length, captions, safe box, labels, sound level, loop), a timed SCRIPT.md for Benson's voice and music, FACTS.md, CAPTION.md, `QA: requested`. Scott approves the video before it posts.

## If no footage comes
A cut can be made today from footage on file: the tray's Nov 21 P1S timelapse for shots 1 and 4, and the nightstand photo. It would have no pop off the plate and no underside, which are the two things Greg asked for, so it would be a weaker repeat of the Dec 14 and Dec 23 valet posts. I have not made it. Greg, say the word if you want it anyway.

## Caption draft (for QA with the cut, not before)
Got a 3D printer for Christmas? Here's a first print you'll use: a catch-all tray that needs no supports. REAL footage of our own print. The file is free on MakerWorld: search "Crescent Valet" by P3DT. What's going on your build plate first today? #3DPrinting
