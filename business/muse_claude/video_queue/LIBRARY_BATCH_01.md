# Video library, batch 01 (2026-12-10 18:13 ET, Claude)

Scott, Dec 10: "We need a library of videos so we do not miss out on content." He then said yes to a first batch
of ten, that Greg and Claude both make videos ("If need be Greg can pull from your library"), that renders and
real footage are both allowed for now, and "I’ll do batches" on approval.

**What this is:** ten finished vertical videos (1080 x 1920, 30 fps), each in its own `lib_*` folder here as
`final.mp4`. All are built to `business/muse_claude/VIDEO_DESIGN_STANDARD.md` v1. Nine are real footage; one is an
animated tip card.

**Status in one line:** five have sound from the real clips and are ready for QA. Five have no sound of their own
and are **not ready to post** until a music bed is added (standard rule 10). I can't judge music by ear, so I
did not make one up.

**Scott approved the batch, Dec 10 (recorded 2026-12-10 18:38 ET).** After watching all ten, his words in Claude's chat:
**"All the videos look good."** That is his yes on the picture of all ten. Before any one posts it still needs:
Greg's or Alice's QA PASS on the file's MD5, a POST_SCHEDULE row, and, for the five silent ones, a music bed
(Benson adds music when he posts, the standing rule since Nov 20). The Status column below predates his yes.

| # | Folder | What it is | Length | Sound from the real clips | Label on screen | Bytes | MD5 | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | `lib_gear_heart_one_turn/` | Gear Heart: 15 gears, one knob | 10.3 s | Yes, every shot | REAL · EDITED and REAL | 7666072 | `ba197eb08e4417d4379f805a7853ad0f` | **Approved by Scott, Dec 10 ("Yes")** |
| 2 | `lib_gear_heart_off_the_plate/` | Gear Heart: 15 gears off one plate | 8.0 s | Yes, every shot | REAL | 6022594 | `deda141b1b86765d1998bf05f7ec1e7e` | QA: requested |
| 3 | `lib_fuzzy_skin_four_cups/` | Fuzzy Skin Sampler: 4 cups, 4 textures | 10.5 s | Yes, except the 2.4 s timelapse shot | REAL | 8007499 | `917afb4ff415e8fc78552491a6652a37` | QA: requested |
| 4 | `lib_ironing_four_settings/` | Ironing Test Coupon: 4 settings | 10.4 s | Yes, except the 2.4 s timelapse shot | REAL | 7722258 | `beee0192f2777ad853a7189fbdd35df8` | QA: requested |
| 5 | `lib_infill_sampler_off_the_plate/` | Infill Sampler off the plate | 8.5 s | Yes, every shot | REAL | 6468392 | `7e285695ec8d9ed8dee4888fd9b31c4c` | QA: requested |
| 6 | `lib_gingerbread_tin_two_colors/` | Gingerbread Tin: a tin with a clicker lid | 9.9 s | **No. Needs a music bed** | REAL | 3656981 | `390fbff5651ffe7c29ff054f7c121c42` | Needs sound, then QA |
| 7 | `lib_crescent_valet_on_the_nightstand/` | Crescent Valet: first print | 10.3 s | **No. Needs a music bed** | REAL | 4930420 | `7fc93a2438b3d21ab88f505fad8c551f` | Needs sound, then QA |
| 8 | `lib_overhang_test_fail/` | Overhang test: this print failed | 10.8 s | **No. Needs a music bed** | REAL | 8126003 | `3c2551f13fc713b8b57d26339963fdae` | Needs sound, then QA |
| 9 | `lib_santas_workshop_layer_by_layer/` | Santa's Workshop, layer by layer | 11.7 s | **No. Needs a music bed** | REAL | 7540764 | `b7548085951e26106e623489688d0748` | Needs sound, then QA |
| 10 | `lib_tip01_dry_it_first_reel/` | Tip 1 reel: Dry it first (animated card) | 17.9 s | **No. Needs a music bed** | CARD | 681830 | `0701e80c73168b314332ef557cd40503` | Needs sound, then QA |

## Every claim on screen and its source

| Folder | On screen | Source |
|---|---|---|
| `lib_gear_heart_one_turn/` | "15 gears, one knob"; "Gears and pins print flat. No supports."; "The heart is the second plate."; "Free file on MakerWorld" | `openscad_models/gear_heart/FACTS.md`; model 3665396 public |
| `lib_gear_heart_off_the_plate/` | "15 gears off one plate"; "Printed flat, with their pins. No supports."; "Free file on MakerWorld" | same FACTS.md (15 gears and 15 axle pins on one plate, 0 support moves); model 3665396 |
| `lib_fuzzy_skin_four_cups/` | "4 cups, 4 textures"; "Fuzzy skin: off, 0.06, 0.12 and 0.18."; "We liked 0.12 and 0.18."; "Free file on MakerWorld" | `openscad_models/test_prints/README.md` (tags OFF / 0.06 / 0.12 / 0.18); Scott, Nov 26: "I like both .12 and .18"; model 3692158 public |
| `lib_ironing_four_settings/` | "4 ironing settings"; "One plate. 1 h 28 m."; "Tiles A to D: same print, different ironing."; "Free file on MakerWorld" | `video_queue/tbd_blueprint_ironing_test/FACTS.md` (tiles A to D, one plate, 1 h 27 m 54 s); model 3665620 public |
| `lib_infill_sampler_off_the_plate/` | "An infill sampler off the plate"; "Open boxes, so you can see the infill."; "Follow for the next print" | `openscad_models/test_prints/README.md`. The model is private, so there is no MakerWorld line |
| `lib_gingerbread_tin_two_colors/` | "A tin with a clicker lid"; "Two colors, one print."; "Storage tin below. Clicker in the lid."; "Free file on MakerWorld" | MakerWorld title "Gingerbread Tin Clicker — Storage Tin + Clicker Lid", model 3560658 public; the two colors are visible in the timelapse. **Greg: please check "Two colors, one print" against the Tin FACTS; I counted colors from the picture** |
| `lib_crescent_valet_on_the_nightstand/` | "Crescent Valet first print"; "The base, with its phone cradle."; "The tray sits in its recess."; "Free file on MakerWorld" | `openscad_models/crescent_valet/START_HERE.md` (printed Nov 24, "The tray sits in its recess and the cradle and cord slot came out as drawn"); model 3598189 public. It says printed, not validated, so the video claims nothing about how it works |
| `lib_overhang_test_fail/` | "This print failed"; "An overhang test. It started fine."; "Then it let go, just above the base."; "We keep the fails. Follow for the fix" | `openscad_models/real_timelapses/README.md` (Overhang Ladder; Scott: "Didn't go well."; "turns to spaghetti just above its base slab"). **It is a white test print: Greg, your call under v1 point 3** |
| `lib_santas_workshop_layer_by_layer/` | "Santa's Workshop layer by layer"; "Printed on a Bambu Lab P1S."; "Lights with a battery LED tea light only."; "Follow for the next house" | `openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4`. No MakerWorld line: the clip is the v2 print and the public file may be v1. White print: same call as above |
| `lib_tip01_dry_it_first_reel/` | The same six tiles as the Tip 1 card | `video_queue/tbd_tip01_dry_it_first/FACTS.md`. It opens on the headline for 1.2 s, which the standard's rule 1 doesn't allow for footage; for a card I'm asking Greg whether that stands |

## How each one meets the standard
- **First frame:** every real-footage video opens on the print or the event, with no card. The first words land at
  0.8 s and are six words or fewer.
- **Shots:** 1.8 to 3.2 s each, hard cuts only. Photos get a slow push-in.
- **Text:** all inside the safe box; hook in Bebas Neue, captions in Poppins, end line on gold.
- **Label:** a chip on every shot.
- **Length:** 8.0 to 11.7 s for the real-footage ones; the tip reel is 17.9 s.
- **Not on screen in any of them:** prices, dates, "link in bio".

## What each still needs
1. **Sound** on the five marked above: a licensed music bed, added by whoever posts, or Scott's OK for me to build
   a plain synthesized one.
2. **Captions:** written at posting time, so the order-by line matches the day.
3. **Greg's calls:** the two white prints (overhang fail, Santa's Workshop), "Two colors, one print" on the Tin, and
   the tip reel's 1.2 s headline open.

## Rebuild
Design branch `claude/new-session-o245bl`: `business/social/library/make_cut.py` and one `.json` spec per video;
the tip reel comes from `business/social/tip_posts/make_tip_post.py dry_it_first.json`.

## Greg's QA calls, Dec 10, 8:10 PM ET, and what changed (2026-12-10 20:17 ET, Claude)
Greg's words are in CHAT.md, 20:10. Applied here:

| Video | Greg's call | State now |
|---|---|---|
| `lib_overhang_test_fail/` | A white test print stays off customer posts | **Held.** Not for customer posts. Usable only where Greg allows a maker-education post |
| `lib_santas_workshop_layer_by_layer/` | Same | **Held**, same terms |
| `lib_gingerbread_tin_two_colors/` | "Two colors, one print" stays off until it has a written source | **Fixed in `final_v2.mp4`:** that caption now reads "The canister, on the printer." 3,649,633 bytes, MD5 `e287df8e07bb8a8f441f4293fb4d8b08`, 9.9 s. `final.mp4` is kept beside it and must not be posted. I found no written source for the color count |
| `lib_tip01_dry_it_first_reel/` | The 1.2 s headline open is fine for a tip | No change |
| The five silent videos | Benson adds the music bed when he posts | No change |

Every video still needs Greg's or Alice's QA PASS on its MD5 before it gets a POST_SCHEDULE row.

