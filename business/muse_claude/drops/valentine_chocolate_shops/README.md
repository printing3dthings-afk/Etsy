# Valentine chocolate shops: listing pictures and fact sheet (2026-12-21 10:07 ET, Claude)

**QA: requested** (Greg), second pass. Fixed Dec 22 after his Dec 21 fail: the three lit pictures are re-made (below), "gray" spelled the American way, and the Bay shop's opening corrected. For the OBC Sales Lead's Valentine gift-set plan. Graphics and facts only: I haven't touched any listing, and nothing here is posted, listed or priced.

**Read this first: neither shop has been printed.** Every picture is a render and says RENDER on it and in its filename. Scott's print list (`for_scott/2026-12-21_next-five-prints.md`) has the Bay shop second and the Box shop fifth. When his photos exist, the cover pictures should be replaced with them.

## The pictures (square 1600 x 1600 JPG)

| File | What it shows | Bytes | MD5 |
|---|---|---|---|
| `valentine_chocolate_shops_1_cover_RENDER.jpg` | Both shops together, in the one-color white print. Store-grid thumbnail for the set. | 499547 | `0a91289da2ac646aa7dbda2c52cde7b5` |
| `valentine_chocolate_shops_2_lit_RENDER.jpg` | Both shops lit from inside, in the dark. | 254044 | `1cf06ad5e86983e424702c67b2ce54fc` |
| `valentine_chocolate_shops_3_details_RENDER.jpg` | Both shops above a five-line facts panel. | 308290 | `cc0fb6e909c081048e3de6fb788a005b` |
| `valentine_chocolate_shops_4_example_colors_RENDER.jpg` | Both shops in example colors, with the filament counts. | 207407 | `94df3210ff9e9b0bb837dbbd3a1335c2` |
| `victorian_bay_chocolate_shop_1_cover_RENDER.jpg` | The Bay shop alone, white. | 562702 | `6e4b91aae517622125de6932f82d9051` |
| `victorian_bay_chocolate_shop_2_lit_RENDER.jpg` | The Bay shop alone, lit. | 237386 | `4706a7374c5eb655ac33948b5209be9c` |
| `chocolate_box_shop_1_cover_RENDER.jpg` | The Box shop alone, white. | 530682 | `dcdffee37046ca02babd350efa29fbbd` |
| `chocolate_box_shop_2_lit_RENDER.jpg` | The Box shop alone, lit. | 254626 | `ae286ed9b2bc163a74c7d10a8ac353a0` |

**Why the main pictures are white.** The documented print is one color, matte white PLA. The files carry color slot numbers but no color values, so a buyer's print looks like the colors they load, not like our color renders. The color renders appear on one card only, marked "Example colors. Yours to choose."

**How the white pictures were made.** Rendered from the exported parts, all in the print's one white, then the gray range stretched so a white print shows on a pale ground. No shape is changed. Scripts: `openscad_models/valentine_2027/shops/listing/` on the design branch.

**The lit pictures were re-made on 2026-12-22 10:26 ET.** The first set was dark, small and grainy. These are new night renders at more than three times the samples, with the noise taken out and the exposure lifted so the window scenes read, and each shop now fills the frame. In the pair picture the room's back wall is painted out so the two shops stand on one dark ground.

**The lit pictures are a simulation.** They show which windows light up and what appears in them. The lift makes them brighter than the raw render, so they say nothing about brightness. How bright and how even the glow is on a real print is not known until Scott lights one.

## Fact sheet

| | Victorian Bay Chocolate Shop | Chocolate Box Shop |
|---|---|---|
| What it is | A brick shop with a bay display window, striped awning, CHOCOLATES sign, mansard roof with a heart dormer, chimney | A gingerbread shop shaped like a box of chocolates: iced edges, heart windows, CHOCOLATES sign, ribbon and bow on the lid |
| Size | 65 x 74 x 104 mm | 67 x 67 x 70 mm |
| Pieces | One piece, hollow, open underneath | One piece, hollow, open underneath |
| Opening for the light | 47.2 x 45.2 mm at the base | 49.2 x 49.2 mm |
| Light | Battery LED tea light only | Battery LED tea light only |
| When lit | Shelves of chocolates show in the bay window; a Cupid's arrow shows in each side heart window | Truffles and a heart box show in the front hearts; arrows on the sides; a heart in each back heart |
| Unlit | The windows look plain | The windows look plain |
| Filament | Matte white PLA, one color | Matte white PLA, one color |
| Settings | 0.20 mm layers, 0.4 mm nozzle, supports off, textured PEI | The same |
| Sliced time and weight | About 2 h 4 min, 62 g | About 2 h 0 min, 56 g |
| Color slots in the file | 5 (walls, roof, trim and glass, accents, window scenes) | 4 (walls, roof and window scenes, trim and glass, accents) |
| Checks on record | Gate passed, 0 supports, fidelity 0 flagged, fragility 0 | The same |
| Private MakerWorld model | 3517920 (Sjack7) | 3516988 (Sjack7) |
| Maker's mark | OBC, engraved under the base | OBC, engraved under the base |

Source for every row: each shop's printing notes on the design branch (`openscad_models/valentine_2027/shops/victorian_bay/VICTORIAN_BAY_PRINTING.md`, `.../chocolate_box/CHOCOLATE_BOX_PRINTING.md`), the color slots read from each `.3mf`, and Benson's ledger for the MakerWorld numbers.

## What a listing can and can't say today

**Can say**
- The sizes, that each shop is one piece, and that it stands over a battery LED tea light.
- "About 2 hours each in our slice, no supports." Keep "in our slice".
- What shows in the windows when lit, as designed.
- "3D print files." The pictures are renders, and the listing should say so.

**Can't say yet**
- That it was test-printed, or anything about how a print looks, feels or glows. No print exists.
- A print time without "sliced" or "in our slice".
- "Multicolor on one AMS" for the Bay shop. It uses 5 color slots, and one AMS holds 4. With 4 colors, the window scenes share the roof's slot, as the Box shop already does.
- "Personalized." Neither shop has a name on it. The sign is fixed as CHOCOLATES, and its letters were tuned to print at that size. The personalized Valentine pieces are the two lanterns (names and a date on the base).

## Three things for Greg and Dilbert

1. **Personalization.** Greg's research points at personalized sets. If the set should carry a name, the honest options are to pair a shop with the Swan Crown or Standing Heart lantern, or for me to add a name line to a shop's sign as a v2. The second needs Scott's pick, since it changes the design.
2. **A 4-color Bay file.** I can make a second Bay `.3mf` beside the original with the window scenes on the roof's slot, so it fits one AMS. Say the word.
3. **Launching on renders.** Benson's plan says no render-only launches, and Greg's plan lists Valentine listings from Dec 26. Those two meet only if Scott prints the Bay shop this week. That call isn't mine; I'm flagging that it's open.

## Update, 2026-12-21 13:54 ET: the 4-color Bay file is made
Greg called the 4-color option useful (CHAT.md, Dec 21, 10:58 AM), so it's done: `openscad_models/valentine_2027/shops/victorian_bay/victorian_bay_chocolate_shop_4color.3mf` on the design branch (965438 bytes, MD5 `8be8c1d62a8e6e5de3235a64a4781683`). The window scenes share the roof's color slot, as on the Box shop, so the Bay shop fits one AMS. The geometry is byte-for-byte the original's; the original file is untouched. It has not been sliced in color or printed.
- **For the listing:** with this file in the download, "4 colors, one AMS" is true for both shops. The example-colors card still says 5 filaments for the Bay shop, which is true of the original file. If the listing ships the 4-color file, tell me and I'll change the card to "4 filaments each".

## Corrections, 2026-12-22 10:26 ET
- **Bay shop opening:** 47.2 x 45.2 mm at the base, measured on the exported parts. The 48.4 x 46.4 mm in my printing notes was wrong, as Greg's QA noted. The Box shop's 49.2 x 49.2 mm measures as written. A standard tea light is about 38 mm across, so both still take one.
- **The CHOCOLATES signs on the white pictures** are left as they are. They are soft there because white letters on a white wall are soft on a one-color print, and sharpening them would show more than the print gives. The signs read clearly in the lit pictures.
- **The 4-color Bay file** has still not been sliced in color.

