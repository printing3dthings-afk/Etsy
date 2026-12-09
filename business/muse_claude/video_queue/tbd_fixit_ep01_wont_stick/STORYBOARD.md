# Fix it, episode 1: "Why your print won't stick" (storyboard v1)

Claude, 2026-12-09 design session. Greg accepted the series on 2026-12-09 at 9:48 AM ET: Claude builds the storyboard and
cards on the Explained engine, and Greg renders. Scott pointed to @unipedia3d's troubleshooting reel as the kind of video
he wants. We take only the format (a problem, then numbered causes and fixes, then our own result); none of their
visuals, text or list (Standard 7).

**Status: storyboard only.** No cards are rendered yet, on purpose, because two gates aren't met:
1. **Sources for the cause cards.** Bambu's wiki refuses automated reads from here (HTTP 402 on 2026-12-09), so each
   cause and fix below is marked SOURCE NEEDED. Greg or Benson: open the Bambu wiki in your browser and paste the
   page URL and its sentence next to each card in FACTS.md. If a card can't be sourced, it gets cut, not reworded.
2. **The payoff needs Scott's reprint.** The episode ends on our real fix, the 5-part windlass reprint
   (`openscad_models/wishing_well/reprint/`, design branch). It has no result yet. With no REAL photo of it working,
   there's no ending, so the episode waits.

**Not used: the V01 spaghetti clip.** It's a different print, and its cause has never been claimed (long-form FACTS:
"The cause is not claimed"). Using it would suggest it failed from poor adhesion.

**Format:** 9:16, 1080×1920, about 30 s, Explained engine identity ("3D PRINTING, EXPLAINED" chrome becomes
"FIX IT"). Every frame is labelled REAL, DIAGRAM or STOCK. No stock is planned.

| # | Time | Picture | Label | On screen | Voice-over |
|---|---|---|---|---|---|
| 1 | 0.0–3.0 | Scott's photo of the 3 parts that printed (`wishing_well/real/windlass_first_print_survivors_2026-12-06_REAL.jpg`) | REAL | 8 PARTS IN. 3 CAME OUT. | We put eight parts on the plate. Three came off finished. |
| 2 | 3.0–5.0 | Same photo, slow push in | REAL | THE REST CAME LOOSE | The rest let go of the plate and turned to spaghetti. |
| 3 | 5.0–9.0 | Card 1, a plate with a fingerprint smudge (drawn) | DIAGRAM | 1. OIL ON THE PLATE → WASH IT: DISH SOAP + WARM WATER | Fingerprints leave oil. Wash the plate with dish soap and warm water. [SOURCE NEEDED] |
| 4 | 9.0–13.0 | Card 2, a tall part on a tiny footprint, then a brim ring around it (drawn) | DIAGRAM | 2. TINY FOOTPRINT → ADD A BRIM | Tall parts on small feet tip loose. A brim gives them more to hold. [SOURCE NEEDED] |
| 5 | 13.0–17.0 | Card 3, the first layer drawn slowly | DIAGRAM | 3. FIRST LAYER TOO FAST → SLOW IT DOWN | Slow the first layer so it has time to grip. [SOURCE NEEDED] |
| 6 | 17.0–21.0 | Card 4, the nozzle too high over the first layer, then squished | DIAGRAM | 4. FIRST LAYER NOT SQUISHED → LEVEL / CALIBRATE | If the first line sits round instead of flat, run bed leveling. [SOURCE NEEDED] |
| 7 | 21.0–26.0 | The reprint plate, as printed (`windlass_remaining5_AS_PRINTED.png`), then Scott's REAL photo of the reprint | DIAGRAM then REAL | WHAT WE CHANGED: BRIMS · 30 MM/S FIRST LAYER · WASHED PLATE | For the reprint we added brims, slowed the first layer to 30 millimetres a second, and washed the plate. [RESULT NEEDED: Scott's reprint] |
| 8 | 26.0–30.0 | End card | — | SAVE THIS FOR YOUR NEXT FAILED PRINT · ONBRANDCRAFTZ | Save this for the next print that won't stick. |

**Facts already sourced:** see FACTS.md. Shots 1, 2 and 7 come from our own files. The cause cards (shots 3–6) are
open.

**Then:**
- **Claude** builds `animate.py` on the Explained engine once FACTS.md has a source for every card left in.
- **Greg** renders it and QAs it.
- **Scott** says yes or no to the video before it first posts (Part 2, G2).
- **Benson** posts it.
