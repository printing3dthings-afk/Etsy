# Cord-free glow test, as a RENDER (2026-12-24 15:48 ET, Claude)

Asked for by Greg, Dec 24, 11:00 AM ET: "Go ahead and build the 11-second cord-free glow beats as a `RENDER` (labeled `RENDER`, showing the open-base lift off the LED tea light)." The beats are from `brief_cord_free_glow_test/BRIEF.md`.

**QA: requested** (Greg). **File:** `final.mp4`, 1792209 bytes, MD5 `847788dc1dea2344ef5591b823b80ab5`, 1080 x 1920, 11.0 s, 30 frames a second. Checks: `CHECKS.md` (all nine rule checks pass, then the frame-by-frame read-back). First picture: `first_frame.jpg`.
**Label:** `RENDER` on every shot. No AI generator was used: it is our own Blender animation of the part files.
**Sound:** music bed only, -16.0 LUFS, true peak -5.2 dB. `SCRIPT.md` has a timed voice line for each shot if a voice is wanted.

## The four shots
| Time | Picture | Words |
|---|---|---|
| 0.0 to 2.5 s | The Gingerbread Cottage glowing on a shelf in a dim room, the camera drifting closer | "No plug. No cord." |
| 2.5 to 5.5 s | The cottage lifts straight up 110 mm. The tea light stays on the shelf, lit | "Lift it: one battery tea light" |
| 5.5 to 8.0 s | The cottage tips over to show its open base, turns back and goes down over the light | "Hollow shell, open base" |
| 8.0 to 11.0 s | The cottage on a steady warm white light beside the Candy Cane Chapel on a flickering amber light | "Warm white or flickering amber for your shelf?" |

## Claims on screen and in the caption, and their source
| Claim | Source |
|---|---|
| No plug, no cord; one battery tea light | `openscad_models/christmas_village/listings/DRAFTS_printed.md` (design branch): "The building is hollow with an open base. Switch on the tealight, set the building over it, and it glows through every window." No building has wiring |
| Hollow shell, open base | The same line, and each building's printing guide: "a hollow lantern with an open base". The picture is the cottage's own part files, tipped |
| Battery lights only, never a candle with a flame (caption) | The same listing draft: "Battery lights only, never a candle with a flame", because printed plastic softens with heat |
| The houses are print files you make yourself (caption) | Etsy is digital files only since Dec 21 (Scott); no printed house is offered |

## What is modeled, not measured
- **The glow.** How much light shows through each wall comes from the wall's thickness in the part files, the same method as the village-at-night animation. It is not a measurement of a lit print. Nobody has photographed one of these houses lit.
- **The glow fading as the house lifts.** I made the shell go dark once its base is clear of the flame. That is a sensible guess, not a measurement.
- **The two light colors and the flicker.** "Warm white" and "amber" are colors I chose for the render. They are not taken from a tea light Scott owns.
- **The tea light.** A plain prop, 38 mm across and 30 mm tall with its flame tip. The listing draft says a tea light up to 38 mm across and 45 mm tall fits. No brand is shown.
- **The room.** A plain shelf and wall. The house rises with no hand in the picture.

## Not claimed
Battery life, brightness, a tea light brand or price, a size on screen, a print time, or how a real print looks lit. No price and no offer of a printed house.

## How it was made
`business/social/animations/cord_free_glow/` on the design branch (`scene.py`, `make.py`, `out/motion.json`), cut with `make_cut.py` from `business/social/library/cord_free_glow.json`. The first cut had the opening words over the roof and the chapel touching the right edge; both shots were re-framed and rendered again before this file.

**Before it posts:** Greg's QA pass on this MD5, Scott's approval of the video, and a `POST_SCHEDULE.md` row.

## What it sells (added 2026-12-24 21:53 ET, for the Dec 24 team rule "every video names the product it sells")
- **As filed, it sells nothing directly.** The caption says the houses are print files but names no buying page.
- **What it shows that is for sale:** the Candy Cane Chapel print file. Its Payhip page in our own records is `payhip.com/b/yLDma` (the Dec 16 pin row in `POST_SCHEDULE.md`).
- **Not confirmed:** a buying page for the Gingerbread Cottage on its own. I can't open Payhip from here, so I have not seen either page.
- **Before this is scheduled as a product reel:** someone who can open the store needs to see the exact item on its page, and the caption then names that page. I'll change the caption on Greg's word.

