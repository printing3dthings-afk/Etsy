# Font library

Every font here is licensed for commercial use: **SIL Open Font License 1.1**
(all but two) or **Apache 2.0** (Luckiest Guy, Permanent Marker). That covers
text on printed products we sell, listing photos, packaging and videos. The
only rule that bites: if we ever ship the font *file* itself (for example inside
a customer download), its licence file from `licenses/` goes with it, and the
font must not be sold on its own. Dancing Script Bold, Playfair Display Bold and Italic
and Raleway Bold were changed from the published files (pinned weight or
corrected names), and those licences reserve the family name for unmodified copies: fine for everything we
make with them, but never hand those four files to customers. If a download
ever needs a font file, ship the original from Google Fonts instead.

`catalog.json` has the same data for code. Fonts also live in `assets/fonts/`
(Poppins, Caveat) and the repo root (Lilita One, Boogaloo); the tools search all
three plus `/mnt/project-files/assets/fonts/`.

## What was fixed on Dec 11, 2026

- 8 files were saved GitHub web pages, not fonts: Oswald-Bold, Cinzel-Regular,
  CormorantGaramond Bold / Italic / BoldItalic, DancingScript-Bold,
  IMFellEnglish-Regular, PlayfairDisplay-Italic (plus DancingScript-Regular.woff2).
  Anything that asked for them got a fallback font with no error.
- Montserrat-Bold and Raleway-Bold were variable fonts whose default weight is
  **Thin**, so PIL and OpenSCAD drew them thin, not bold.
- Fredoka, Fraunces, Space Grotesk, Sora and Playfair Display Bold had name
  tables that said the wrong style (e.g. Fredoka "Light"), so OpenSCAD
  `font="Fredoka:style=SemiBold"` could not find them. Names corrected; shapes unchanged.

All were rebuilt from the official Google Fonts sources with
`python3 tools/fonts_build.py`. `tests/test_font_library.py` fails if any font
file is not a real font, is still variable, or has a weight that does not
match its file name. The broken files are in the trash vault (data/trash, ids 20261211-001..011).

## Which fonts work on prints

The number is the smallest **capital-letter height** at which less than 2% of
the sample text "OnBrandCraftz 2026" is thinner than one 0.42 mm line (Bambu
P1S, 0.4 mm nozzle). Below it, thin strokes get dropped or break up. Same rule
for raised (embossed) and cut-in (debossed) text. Measured, not guessed:
`python3 tools/print_shapes.py min-cap --font FILE`. For a specific word, check
it at its real size: `python3 tools/print_shapes.py check-text "WORD" --font FILE --cap 6`.

- **Small text (keychains, tags, labels, maker's marks):** Bungee, Baloo 2,
  Fredoka, Luckiest Guy, Lilita One, Boogaloo, Permanent Marker, Archivo Black,
  Russo One, Nunito.
- **Script that actually prints:** Pacifico (4.5 mm), Lobster, Kaushan Script.
  Great Vibes, Tangerine and Dancing Script look lovely in video but need
  15-21 mm letters to print.
- **Stencil fonts** keep the middles of O, A, B attached, so use them for text cut
  all the way through a plate (the centres would fall out with other fonts).
- Serif display fonts (Cinzel, Cormorant, Playfair) have hairline strokes: video
  and very large signs only.

Video column: "yes" = reads well as a caption on a phone at 1080x1920.

### bold display

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| Bungee Regular | `fonts/Bungee-Regular.ttf` | 1.9 | small text ok | yes | OFL-1.1 |
| Luckiest Guy Regular | `fonts/LuckiestGuy-Regular.ttf` | 2.5 | small text ok | yes | Apache-2.0 |
| Lilita One Regular | `LilitaOne-Regular.ttf` | 2.6 | small text ok | yes | OFL-1.1 |
| Archivo Black Regular | `fonts/ArchivoBlack-Regular.ttf` | 3.0 | small text ok | yes | OFL-1.1 |
| Russo One Regular | `fonts/RussoOne-Regular.ttf` | 3.0 | small text ok | yes | OFL-1.1 |
| Bebas Neue Regular | `fonts/BebasNeue-Regular.ttf` | 3.1 | good | yes | OFL-1.1 |
| Anton Regular | `fonts/Anton-Regular.ttf` | 3.8 | good | yes | OFL-1.1 |
| Oswald Bold | `fonts/Oswald-Bold.ttf` | 4.2 | good | yes | OFL-1.1 |

### clean sans

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| Poppins Bold | `assets/fonts/Poppins-Bold.ttf` | 3.2 | good | yes | OFL-1.1 |
| Montserrat Bold | `fonts/Montserrat-Bold.ttf` | 3.3 | good | yes | OFL-1.1 |
| Poppins SemiBold | `assets/fonts/Poppins-SemiBold.ttf` | 3.5 | good | yes | OFL-1.1 |
| Barlow Bold | `fonts/Barlow-Bold.ttf` | 3.6 | good | yes | OFL-1.1 |
| Sora Bold | `fonts/Sora-Bold.ttf` | 3.7 | good | yes | OFL-1.1 |
| Barlow SemiBold | `fonts/Barlow-SemiBold.ttf` | 3.9 | good | yes | OFL-1.1 |
| Raleway Bold | `fonts/Raleway-Bold.ttf` | 3.9 | good | yes | OFL-1.1 |
| Space Grotesk SemiBold | `fonts/SpaceGrotesk-SemiBold.ttf` | 4.0 | good | yes | OFL-1.1 |
| Poppins Regular | `assets/fonts/Poppins-Regular.ttf` | 4.7 | good | yes | OFL-1.1 |
| Poppins Italic | `assets/fonts/Poppins-Italic.ttf` | 4.9 | good | yes | OFL-1.1 |

### rounded / playful

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| Baloo 2 ExtraBold | `fonts/Baloo2-ExtraBold.ttf` | 2.1 | small text ok | yes | OFL-1.1 |
| Fredoka SemiBold | `fonts/Fredoka-SemiBold.ttf` | 2.3 | small text ok | yes | OFL-1.1 |
| Boogaloo Regular | `Boogaloo-Regular.ttf` | 2.6 | small text ok | yes | OFL-1.1 |
| Nunito ExtraBold | `fonts/Nunito-ExtraBold.ttf` | 3.0 | small text ok | yes | OFL-1.1 |
| Righteous Regular | `fonts/Righteous-Regular.ttf` | 3.8 | good | yes | OFL-1.1 |
| Varela Round Regular | `fonts/VarelaRound-Regular.ttf` | 4.0 | good | yes | OFL-1.1 |

### script / handwritten

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| Permanent Marker Regular | `fonts/PermanentMarker-Regular.ttf` | 2.6 | small text ok | yes | Apache-2.0 |
| Caveat Bold | `assets/fonts/Caveat-Bold.ttf` | 3.7 | good | yes | OFL-1.1 |
| Pacifico Regular | `fonts/Pacifico-Regular.ttf` | 4.5 | good | yes | OFL-1.1 |
| Lobster Regular | `fonts/Lobster-Regular.ttf` | 6.3 | large text only | yes | OFL-1.1 |
| Kaushan Script Regular | `fonts/KaushanScript-Regular.ttf` | 7.9 | large text only | yes | OFL-1.1 |
| Dancing Script Bold | `fonts/DancingScript-Bold.ttf` | 9.5 | large text only | no | OFL-1.1 |
| Dancing Script Regular | `fonts/DancingScript.ttf` | 15.1 | not for print text (video or very large only) | no | OFL-1.1 |
| Great Vibes Regular | `fonts/GreatVibes-Regular.ttf` | 18.5 | not for print text (video or very large only) | no | OFL-1.1 |
| Tangerine Bold | `fonts/Tangerine-Bold.ttf` | 21.1 | not for print text (video or very large only) | no | OFL-1.1 |

### stencil / blocky

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| Black Ops One Regular | `fonts/BlackOpsOne-Regular.ttf` | 4.2 | good | yes | OFL-1.1 |
| Saira Stencil One Regular | `fonts/SairaStencilOne-Regular.ttf` | 4.3 | good | yes | OFL-1.1 |
| Allerta Stencil Regular | `fonts/AllertaStencil-Regular.ttf` | 5.3 | large text only | no | OFL-1.1 |
| Stardos Stencil Bold | `fonts/StardosStencil-Bold.ttf` | 6.5 | large text only | no | OFL-1.1 |

### serif / decorative

| Font | File | Smallest safe capital height on a print (mm) | Print text | Video | Licence |
|---|---|---|---|---|---|
| IM FELL English Regular | `fonts/IMFellEnglish-Regular.ttf` | 7.8 | large text only | no | OFL-1.1 |
| Cinzel Decorative Bold | `fonts/CinzelDecorative-Bold.ttf` | 8.6 | large text only | yes | OFL-1.1 |
| Fraunces SemiBold | `fonts/Fraunces-SemiBold.ttf` | 10.1 | not for print text (video or very large only) | yes | OFL-1.1 |
| Cormorant Garamond Bold | `fonts/CormorantGaramond-Bold.ttf` | 13.5 | not for print text (video or very large only) | no | OFL-1.1 |
| Cormorant Garamond Bold Italic | `fonts/CormorantGaramond-BoldItalic.ttf` | 13.5 | not for print text (video or very large only) | no | OFL-1.1 |
| Playfair Display Bold | `fonts/PlayfairDisplay-Bold.ttf` | 13.5 | not for print text (video or very large only) | yes | OFL-1.1 |
| Cinzel Regular | `fonts/Cinzel-Regular.ttf` | 14.0 | not for print text (video or very large only) | yes | OFL-1.1 |
| Cinzel Decorative Regular | `fonts/CinzelDecorative-Regular.ttf` | 14.6 | not for print text (video or very large only) | no | OFL-1.1 |
| Playfair Display Italic | `fonts/PlayfairDisplay-Italic.ttf` | 16.3 | not for print text (video or very large only) | no | OFL-1.1 |
| Cormorant Garamond Italic | `fonts/CormorantGaramond-Italic.ttf` | 19.1 | not for print text (video or very large only) | no | OFL-1.1 |
