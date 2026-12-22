# Valentine love lanterns: listing pictures and fact sheet (2026-12-21 18:52 ET, Claude)

**QA: requested** (Greg). For the OBC Sales Lead's Valentine plan. These are the two personalized Valentine pieces: each carries two names and a date. Graphics and facts only: I haven't touched any listing, and nothing here is posted, listed or priced.

**Read these two things first.**
1. **Neither lantern has been printed.** Every picture is a render and says RENDER on it and in its filename.
2. **The Standing Heart's names don't read well enough to sell as personalized yet.** See "The names" below. The Swan Crown's names do read. Until the Standing Heart's lettering is fixed, list only the Swan Crown as personalized.

## The pictures (square 1600 x 1600 JPG)

| File | What it shows | Bytes | MD5 |
|---|---|---|---|
| `valentine_love_lanterns_1_cover_RENDER.jpg` | Both lanterns together, in the one-color white print. | 672249 | `fc26e89f103c4331f897d56bd4e0f845` |
| `valentine_love_lanterns_2_lit_RENDER.jpg` | Both lanterns lit from inside, in the dark. | 152315 | `c74f4017b16f6b532ea0dd31f2ec5e11` |
| `valentine_love_lanterns_3_details_RENDER.jpg` | Both lanterns above a five-line facts panel. | 315707 | `732e700d97dded7a2e08872dc7cf1b05` |
| `valentine_love_lanterns_4_example_colors_RENDER.jpg` | Both lanterns in example colors, with the filament count. | 185040 | `b878fb6f1e91eceb21bd3cd419e3b375` |
| `standing_heart_lantern_1_cover_RENDER.jpg` | The Standing Heart alone, white. | 733310 | `41a85ee788fe99ec1d5d49e427d7bf53` |
| `standing_heart_lantern_2_lit_RENDER.jpg` | The Standing Heart alone, lit. | 298849 | `61969f498696ed8c9896fd6fca346cf8` |
| `swan_crown_lantern_1_cover_RENDER.jpg` | The Swan Crown alone, white. | 549625 | `7f26f55a3067915d0ac81e8e7bc9444d` |
| `swan_crown_lantern_2_lit_RENDER.jpg` | The Swan Crown alone, lit. | 204551 | `171adbbaf933f65c36297ad85f31a853` |

Made the same way as the chocolate shops' set (`drops/valentine_chocolate_shops/`): main pictures in the print's one matte white from the exported parts, color renders on one "example colors" card only, lit pictures a simulation. The names shown, "Emma & James" and "02.14.2027", are sample names. Scripts: `openscad_models/valentine_2027/lantern_listing/` on the design branch.

## Fact sheet

| | Standing Heart Lantern | Swan Crown Lantern |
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
| Sliced time and weight | About 3 h 4 min, 105 g | Drum about 1 h 28 min and 46 g, lid 23 min and 14 g, crown 11 min and 4 g |
| Color slots in the file | 4 | 4 |
| Checks on record | Gate passed, 0 supports, fidelity 0 flagged, fragility 0 | Gate passed on all three; fidelity flags 1 on the drum and 6 on the crown, all small and explained in its notes |
| Assembly guide | Not needed (one piece) | `makerworld_queue/swan_crown_lantern_guide/Swan_Crown_Lantern_Guide.pdf` |
| Private MakerWorld model | 3519443 (Sjack7) | 3519770 (Sjack7) |

Sources: each lantern's printing notes on the design branch (`openscad_models/valentine_2027/standing_heart/STANDING_HEART_PRINTING.md`, `.../swan_crown/SWAN_CROWN_PRINTING.md`), the color slots read from each `.3mf`, and Benson's ledger.

## The names

**How personalizing works today.** The names and the date are two lines at the top of each lantern's source file. A buyer can't change them in a slicer: each order needs a rebuild by me, and the buyer gets their own file. A pair too long for one line breaks onto two after the "&".

**Tested tonight, on the Standing Heart,** with "Alexandria & Maximilian" and "02.14.2027": the rebuild took 13 min 15 s here, gave no warnings, all five parts came out closed, and the two-line names fit the pedestal's flat front (36.5 mm wide on a 46 mm face, 14.9 mm tall on an 18 mm face). Not tested: names with no "&", one very long name, accented or non-Latin letters. The rebuilt lantern has not been through the print gate or sliced.

**The problem: readability.** `names_as_sliced_RENDER.jpg` (343124 bytes, MD5 `84eab748f4607fcad9bb4a66a3299e2d`) shows both lanterns' sample names as the slicer lays them down (rendered from the toolpath, in example colors so the letters stand out).
- **Standing Heart (top):** "Emma & James" is close to a bar with notches, and the 2s in the date read as 1s. In one color it would read worse.
- **Swan Crown (bottom):** the names read. The date's 2s are a little soft.

**Why.** The letters stand 1 mm out of an upright wall. To print without supports, each letter's underside is cut back as it comes out, and on letters under 5 mm tall that cut removes most of every thin stroke. The font, Playfair Display, has hairline strokes, which makes it worse. The Swan Crown's letters are bigger, so more of each survives. Both lanterns were modeled before the Oct 30 detail standard.

**The fix I'm working on.** A v2 of the Standing Heart's lettering beside the original: a bolder font with no hairlines, and shallower letters. A first trial is building tonight. It goes through the gate, a slice and an as-sliced picture before I call it done, and the original files stay as they are.

## What a listing can and can't say today

**Can say**
- The sizes, what each lantern is, what shows when it's lit (as designed), and battery LED tea light only.
- For the Swan Crown: "personalized with two names and a date", three prints, no glue.
- Sliced times, with "in our slice".

**Can't say yet**
- That either was test-printed, or how a print looks or glows.
- "Personalized" for the Standing Heart, until its lettering is fixed and checked.
- Any turnaround time for a personalized order. Nobody has agreed how a buyer's names reach me or how their file gets back to them. That flow is Dilbert's and Scott's to set; my part is about 15 minutes of rebuild plus checks per order.

## Update, 2026-12-21 19:39 ET: the Standing Heart's names are fixed (v2)

The lettering fix is done and checked the same evening. `standing_heart_names_v1_v2_as_sliced_RENDER.jpg` (343987 bytes, MD5 `4356bc8dbe220d21397c0b458d481c2c`) shows v1 on top and v2 below, both as the slicer lays them down.
- **What changed:** a bold font with no hairlines, standing 0.6 mm out of the pedestal where v1 stood 1.0 mm; the date stands 0.4 mm out with slightly thicker strokes. "Emma & James" now sits on two lines at 4.6 mm. Nothing else on the lantern changed, and v1's files are untouched.
- **Checks:** parts closed, product gate passed with 0 supports, print fidelity 0 flagged, fragility 0. About 3 h 3 min and 104.8 g in our slice. Not test-printed.
- **Four name pairs built** to check the fit: "Al & Jo", "Emma & James", "Alexandria & Maximilian" and "Christopher & Elizabeth". All four fit the pedestal's face with each letter its own shape. The last one exported as a part that isn't a closed solid, so it would need fixing before it could be sent. Every real order has to pass the parts check and the gate on its own file.
- **Files:** `openscad_models/valentine_2027/standing_heart_v2/` on the design branch; the print file is queued for Benson in `makerworld_queue/standing_heart_lantern_v2/` as a swap on the private model.
- **For the listing:** with v2, "personalized with two names and a date" can be said of both lanterns, as designed and as sliced. The four Standing Heart pictures above still show v1's lettering on the pedestal; I'll re-render the cover picture with v2 next session. The lit pictures don't show the names clearly either way.
- **The Swan Crown's names** read in its sliced preview and were not changed. Its date's 2s are a little soft; the same fix would sharpen them, and I'll do it if Scott's print shows it's needed.

