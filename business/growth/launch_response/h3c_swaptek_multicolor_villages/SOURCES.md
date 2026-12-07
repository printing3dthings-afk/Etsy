# SOURCES: Bambu Lab H3C catch-up post set

QA: pending (Greg)

Written Mon Dec 7, 2026, by the executor for Greg. Checked live on Dec 7, 2026 (America/Indianapolis). No prices or financial figures are used anywhere in this folder, on purpose.

## Which product did Scott mean?

Scott wrote "h3c". That is a real product: the **Bambu Lab H3C**, Bambu's first third-generation printer, a nine-tool "Swaptek" tool changer. It is **not** the H2C (the nozzle changer launched Nov 18, 2025) and not the H2D or H2S. Two more Bambu drops followed it, so the full "missed drops" list is:

| Date | Drop | Status |
|---|---|---|
| Nov 3, 2026 | **H3C** (nine-tool Swaptek tool changer) plus AMS 3H | In stock, launched Nov 3 |
| Nov 24, 2026 | **P3C** (seven-slot Swaptek tool changer) plus AMS 3P | In stock, launched Nov 24 |
| Nov 26, 2026 | **S1** 3D scanner | Preorder, US store ship estimate about Dec 21 |

This catch-up set covers the H3C (what Scott named) and uses the P3C as the "what it means for a normal desk printer" follow-on.

## Verified facts, each with its source

| Claim used in the posts | Source |
|---|---|
| H3C announced and launched Nov 3, 2026; "first third-generation printer"; nine print tools, each with its own filament path and its own heating; material switch under 6 seconds; Active Pre-Heat reads G-code ahead and warms the next nozzle | Bambu Lab blog, "Tool changer. Game changer. Bambu Lab presents H3C": https://blog.bambulab.com/tool-changer-game-changer-bambu-lab-presents-h3c-the-defining-new-generation-of-3d-printers/ and "Swaptek system, how does it work": https://blog.bambulab.com/swaptek-system-how-does-it-work/ |
| Launch date field "November 3, 2026" | Bambu Lab buying guide: https://bambulab.com/en/support/buying-guide/bambu-lab-h3c |
| 330 x 320 x 325 mm build volume, 350 C max nozzle, 120 C bed, 65 C active chamber, 1,400 mm/s toolhead speed, supports 1.75 mm and 2.85 mm filament, mixed nozzle sizes 0.2/0.4/0.6/0.8 mm | Bambu Lab H3C specs: https://bambulab.com/en-us/h3c/specs and product page https://bambulab.com/en-us/h3c |
| "3.4 s tool change, 6 s material switch" as Bambu's own claim | https://bambulab.com/en-us/h3c |
| AMS 3H: nine slots, auto loading, built-in two-slot dryer up to 85 C | https://bambulab.com/en-us/h3c and CNC Kitchen review (below) |
| CMYKW color mixing described by Bambu as layered deposition | https://bambulab.com/en-us/h3c |
| Independent measurement: typical tool change about 6 to 7 s versus about 40 s on the H2C; about 15 mm of filament (about 50 mg) goes on the prime tower per change; almost 200 g over the 4,000+ changes of one very large model; "not waste-free" | CNC Kitchen, "Bambu Lab H3C Review: Finally the Toolchanger We Wanted", Nov 3, 2026: https://www.cnckitchen.com/blog/bambu-lab-h3c-review |
| CNC Kitchen's caveat: the AMS 3H cannot retract filament, so every spool change starts with a manual unload; it sits high | same review |
| P3C launched Nov 24, 2026: seven Swaptek slots, five PrintTools included, integrated AMS 3P, 256 x 256 x 260 mm, 300 C | Bambu Lab blog: https://blog.bambulab.com/bambu-lab-p3c-brings-home-its-h3c-technology-at-half-the-price/ and Bambu press release: https://www.prnewswire.com/news-releases/tool-changer-now-standard-bambu-lab-launches-the-p3c--make-true-multimaterial-3d-printing-accessible-to-all-creators-302949498.html |
| S1 scanner launched Nov 26, 2026 (Bambu X post, 14 built-in presets) | https://x.com/BambulabGlobal/status/2125953339925950898 |
| Bambu "Print Your Palette" challenge kicks off Dec 10: customize a model with at least 3 colors, or create your own multi-color design | https://x.com/BambulabGlobal/status/2128474420159074798 and https://x.com/BambulabGlobal/status/2128442514332156362 |
| Waste facts used in the "our angle": number of filament changes per layer decides waste; dark-to-light changes need bigger flush volumes than light-to-dark; flush multiplier 0.8 or 0.9 can save filament but needs test prints; the same part rotated so the changes sit at the bottom cut the prime tower from 14.76 g to 9.05 g (about 40% less) in Bambu's example; flush-into-infill can show through light or transparent colors | Bambu Lab Wiki, "Reduce Waste during Filament Change": https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change |
| Tracker context (not used as a primary claim): H3C Nov 3, P3C Nov 24, S1 Nov 26, X2D Pro and P2SE only in FCC filings | https://planet3dp.com/new-bambu-lab-printers/ and https://www.tinkersignal.com/upcoming-printers/ |

Primary sources (Bambu pages, Bambu wiki, Bambu X) carry every spec. CNC Kitchen carries every measured number. Nothing here comes from memory.

## Things we must NOT say

- That we own or have tested an H3C. We have not. Say "Bambu says" or "CNC Kitchen measured".
- Any price, discount or "worth it" verdict. Prices are left out; link the source instead.
- "Zero waste" or "no purge". CNC Kitchen measured about 50 mg per change; Bambu itself says "low purge" and "minimal priming".
- That our villages need a tool changer. They do not. The angle is "what to copy on the printer you have".
- Anything about the X2D Pro or P2SE beyond "only an FCC filing exists" (rumor, no specs).
- Bambu or CNC Kitchen photos or frames. Use our own REAL photos, our own text cards and slicer screenshots, or the licensed stock in `STOCK_FOOTAGE_SOURCES.md`.
