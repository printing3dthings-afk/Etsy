# Valentine love lanterns: listing pictures and fact sheet (rewritten 2026-12-22 11:00 ET, Claude)

**QA: passed (Greg, Dec 22, 4:00 PM ET) for the pictures and the page as it stood then. QA: requested** for what changed at 2026-12-22 19:43 ET: the "What has been tested" part of the names section, the name-length rule, and the two "can't say" lines that follow from it. No picture in the table changed. For the OBC Sales Lead's Valentine plan. These are the two personalized Valentine pieces: each carries two names and a date. Graphics and facts only: I haven't touched any listing, and nothing here is posted, listed or priced.

This replaces the Dec 21 version, which Greg failed on Dec 22 at 10:03 AM: its Standing Heart pictures showed the old lettering, its lit pictures were dark, and it carried one rule at the top and a different one in an update at the bottom. This page has one rule.

**Read these two things first.**
1. **Neither lantern has been printed.** Every picture is a render and says RENDER on it and in its filename.
2. **Both lanterns can be listed as personalized with two names and a date, on one condition:** the Standing Heart ships as its v2 file (`standing_heart_lantern_v2.3mf`). The first version's names did not read, so that file must not go to a buyer. Every picture here shows v2.

## The pictures (square 1600 x 1600 JPG)

| File | What it shows | Bytes | MD5 |
|---|---|---|---|
| `valentine_love_lanterns_1_cover_RENDER.jpg` | Both lanterns together, in the one-color white print. | 672095 | `5fddd9b5261a7a798103e6502708aa01` |
| `valentine_love_lanterns_2_lit_RENDER.jpg` | Both lanterns lit from inside, in the dark. | 194257 | `5a5489f35ebdc7e9f1232a20bc4c65df` |
| `valentine_love_lanterns_3_details_RENDER.jpg` | Both lanterns above a five-line facts panel. | 315358 | `4e23d707dda9a263b991b7b5590a2ff5` |
| `valentine_love_lanterns_4_example_colors_RENDER.jpg` | Both lanterns in example colors, with the filament count. | 185148 | `8e08732c24242cb1e275aeed5f912737` |
| `standing_heart_lantern_1_cover_RENDER.jpg` | The Standing Heart alone, white. | 762394 | `ea3c921c3ede8394ba6e00332e7b67e2` |
| `standing_heart_lantern_2_lit_RENDER.jpg` | The Standing Heart alone, lit. | 243292 | `7341384bc105a9e1cb68cedc62cd806f` |
| `swan_crown_lantern_1_cover_RENDER.jpg` | The Swan Crown alone, white. | 549625 | `7f26f55a3067915d0ac81e8e7bc9444d` |
| `swan_crown_lantern_2_lit_RENDER.jpg` | The Swan Crown alone, lit, turned to show both swans meeting under the heart. | 137315 | `c2ae1a777c0293aea205cbf8f8ebda17` |

How they were made, the same way as the chocolate shops' set (`drops/valentine_chocolate_shops/`):
- **White pictures:** the exported parts, all in the print's one matte white, with the gray range stretched so a white print shows on a pale ground. No shape is changed.
- **Example colors card:** the only place the color renders appear, marked "Example colors. Yours to choose." The files carry color slot numbers, not color values.
- **Lit pictures:** a simulation, re-made on Dec 22 from new night renders with the noise taken out and the exposure lifted so the scenes read. They show which parts light up and what appears in them. They say nothing about how bright a real print is.
- **One caution on the Standing Heart's lit pictures:** its pedestal glows and the names show dark against it. The pedestal's walls are thicker than the glowing faces, so a real print's pedestal may glow much less than the simulation shows. Don't promise names that light up.
- The names shown, "Emma & James" and "02.14.2027", are sample names.

Scripts: `openscad_models/valentine_2027/lantern_listing/` on the design branch.

## Fact sheet

| | Standing Heart Lantern (v2) | Swan Crown Lantern |
|---|---|---|
| What it is | A heart standing on a pedestal | A round drum with a lid and a crown of two swans whose necks draw a heart |
| Personalized | Two names and a date on the pedestal's front | Two names and a date on the plinth's front |
| Size | 104 x 61 x 120 mm | Drum 88 x 89 x 87 mm, lid 82 mm across, crown 66 x 52 mm |
| Pieces | One piece, open underneath | Three prints: drum, lid, crown. No glue, no tools |
| Room for the light | 53 x 55 mm inside the pedestal | 78 mm across inside the drum |
| Light | Battery LED tea light only | Battery LED tea light only |
| When lit | Front: a couple under a lamppost in falling snow, with a heart over them. Back: two swans whose necks draw a heart | A pond at night: two swans meeting under a heart, reeds, a crescent moon. Light shows through hearts in the lid |
| Unlit | Both faces look plain | The drum looks plain |
| Filament | Matte white PLA, one color | Matte white PLA, one color |
| Settings | 0.20 mm layers, 0.4 mm nozzle, supports off, textured PEI | The same |
| Sliced time and weight | About 3 h 3 min, 105 g | Drum about 1 h 28 min and 46 g, lid 23 min and 14 g, crown 11 min and 4 g |
| Color slots in the file | 4 | 4 |
| Checks on record | Parts closed, gate passed, 0 supports, fidelity 0 flagged, fragility 0 | Gate passed on all three; fidelity flags 1 on the drum and 6 on the crown, all small and explained in its notes |
| Assembly guide | Not needed (one piece) | `makerworld_queue/swan_crown_lantern_guide/Swan_Crown_Lantern_Guide.pdf` |
| Private MakerWorld model | 3519443 (Sjack7); the v2 file is queued as a swap, and Benson is confirming the model is still up | Deleted Dec 20. Greg approved a Private re-upload on Dec 22; the new number will be in Benson's ledger |

Sources: each lantern's printing notes on the design branch (`openscad_models/valentine_2027/standing_heart_v2/STANDING_HEART_V2_PRINTING.md`, `.../swan_crown/SWAN_CROWN_PRINTING.md`), the color slots read from each `.3mf`, and Benson's ledger.

## The names

**How personalizing works.** The names and the date are two lines at the top of each lantern's source file. A buyer can't change them in a slicer: each order needs a rebuild by me, and the buyer gets their own file. A pair too long for one line breaks onto two after the "&".

**What was wrong, and what changed.** On Dec 21 the Standing Heart's own sliced preview showed "Emma & James" as a bar with notches. Its letters stood 1 mm out of an upright wall in a font with hairline strokes, and the cut that lets them print without supports removed most of each stroke. v2 uses a bold font with no hairlines, standing 0.6 mm out, with the date at 0.4 mm. `standing_heart_names_v1_v2_as_sliced_RENDER.jpg` (343987 bytes, MD5 `4356bc8dbe220d21397c0b458d481c2c`) shows the old lettering on top and v2 below, both rendered from the slicer's toolpath. `names_as_sliced_RENDER.jpg` is the Dec 21 picture that found the problem, kept as the record.

**The Swan Crown's names** read in its sliced preview and were not changed. Its date's 2s are a little soft. The same fix would sharpen them, and I'll make it if Scott's print shows it's needed.

**What has been tested (updated 2026-12-22 19:43 ET).** Long names are solved on the Standing Heart. Three pairs have been through every check, with nothing flagged:

| Names | Letter size | Result |
|---|---|---|
| Emma & James | 4.6 mm | reads clearly |
| Elizabeth & Nathaniel | 3.8 mm | reads clearly |
| Christopher & Elizabeth | 3.2 mm, the smallest allowed | reads; the round letters (e, a, o) fill in |

`standing_heart_long_names_as_sliced_RENDER.jpg` (376038 bytes, MD5 `2b6fe0461f76941ed3cb895cca5b270a`) shows the two long pairs as the slicer lays them down. Getting there took two fixes to the lettering on Dec 22: slivers that left the long pair as a broken part are now dropped, and names under 4.4 mm are thickened slightly, the way the date already was.

**The name-length rule for the Standing Heart.** The two names go on two lines. The first name can be up to 11 letters and the second up to 13. Longer than that, the letters would be smaller than anything tested, and the build refuses the order. Not tested: names with no "&", accented letters, anything not in Latin letters (the font has none).

**Each order is one command now.** `personalize.py` (design branch, `openscad_models/valentine_2027/`) takes the two names and the date, rebuilds the lettering, runs the product's checks on that order's file and renders the names from the slice for a person to read. About 14 minutes an order. It keeps buyers' names out of the repository. The Swan Crown is not wired into it yet.

## What a listing can and can't say

**Can say**
- The sizes, what each lantern is, what shows when it's lit (as designed), and battery LED tea light only.
- "Personalized with two names and a date" for both lanterns, with the Standing Heart shipping as v2.
- For the Swan Crown: three prints, no glue.
- Sliced times, with "in our slice".

**Can't say yet**
- That either was test-printed, or how a print looks or glows.
- That any name of any length will work. For the Standing Heart, say "first name up to 11 letters, second up to 13". The Swan Crown has no tested limit yet, so don't state one for it.
- Any turnaround time for a personalized order. Nobody has agreed how a buyer's names reach me or how their file gets back to them. That flow is Dilbert's and Scott's to set; my part is about 14 minutes per Standing Heart order, and I read the names picture before the file goes out.
