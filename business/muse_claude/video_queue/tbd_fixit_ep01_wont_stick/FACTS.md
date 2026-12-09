# FACTS: Fix it, episode 1, "Why your print won't stick"

Every claim in the voice-over or on screen needs a source here before any card is built (Standard 9). If a claim
has no source, it's cut, not reworded.

## Sourced (our own files)
| Claim | Source |
|---|---|
| 8 parts on the first plate; 3 came off finished (the stand, the crank post, the bucket) | `openscad_models/wishing_well/reprint/README.md` (design branch): 5 parts reprinted; Scott's photo shows 3 |
| "The rest let go of the plate and turned to spaghetti" | Scott, 2026-12-06: "The other parts didn't stick to the plate and spaghetti." (README, CHAT.md) |
| The reprint added a brim to every part (8 mm on the axle, 5 mm on the rest, 0.15 mm gap) | README; `windlass_remaining5.gcode.3mf` |
| The reprint's first layer runs at 30 mm/s | README ("checked in the G-code itself") |
| The plate was washed with dish soap before the reprint | README's printing step. **Confirm with Scott that he did it.** |
| Photo of the 3 survivors | `openscad_models/wishing_well/real/windlass_first_print_survivors_2026-12-06_REAL.jpg` (Scott's photo, REAL) |

## SOURCE NEEDED (paste the Bambu page URL and its sentence)
| Card | Claim | Source |
|---|---|---|
| 1 | Oil from fingerprints stops PLA sticking; wash the plate with dish soap and warm water | — |
| 2 | Parts with a small footprint come loose more easily; a brim helps | — |
| 3 | A slower first layer improves adhesion | — |
| 4 | A first layer that isn't squished (Z offset or leveling) won't stick; run bed leveling | — |

Bambu's wiki (wiki.bambulab.com) answered HTTP 402 to automated reads on 2026-12-09, so a person has to open it in a
browser.

## RESULT NEEDED
- Scott's reprint of the 5 parts: did they stick? A REAL photo of the finished plate. Without it, shot 7 has no ending,
  and the episode waits.

## Not claimed
- That the V01 spaghetti clip failed from poor adhesion. It isn't used.
- That any one cause is "the most common". We have no source for that, so it's left out.
- Anything about printers other than the P1S, or plates other than textured PEI.
