# Honeycomb Lantern: thermoformed lamp shade for a battery LED tea light (weekly run, Dec 11 2026)

Category: home decor / lighting.
Type: THERMOFORM (UNIQUE).
Status: passed every automated check. NOT test-printed. Images are RENDERS of the two flat printed parts, not of a formed shade. The shaping steps are UNPROVEN until Scott's first real try.

## Differentiator
MakerWorld's thermoform results are mostly holiday candy containers and novelty boxes; thermoformed lamp shades are close to absent (the few found had 1, 7 and 38 downloads). This is a year-round lamp shade: a flat honeycomb sheet that becomes a dome over a battery LED tea light.

## What it is
Two parts:
1. `honeycomb_lantern_sheet.stl`: a 0.6 mm honeycomb mesh (7 mm cells, 1.2 mm walls) printed flat inside a 6 mm tall ring. The ring becomes the lamp's base.
2. `honeycomb_lantern_form.stl`: a dome-shaped press form (120 mm across, 42 mm tall) on a flange. It is a reusable tool, not part of the lamp.

After shaping, the dome inside is about 42 mm tall at the centre and about 39 mm tall 19 mm from the centre, sized for a standard battery LED tea light (about 38 mm across). The dome's surface is about 49% larger than the flat mesh it is stretched from.

## Safety
Battery LED tea light ONLY. Never a real flame: PLA softens with heat, and the formed shade is thin.

## Size and parts
- Sheet: 142 x 142 x 6 mm. Print flat, ring down, as the file sits.
- Form: 154 x 154 x 45 mm. Print dome-up, as the file sits.

Our mark: OBC engraved under the base. On the sheet's ring (Russo One, 3.6 mm capitals, 0.6 mm deep, mirrored, on the face that sits on the table) and under the form (8 mm capitals). RENDER_honeycomb_lantern_sheet_bottom.png and RENDER_honeycomb_lantern_form_bottom.png show them.

## Shaping steps (UNPROVEN; from sources named below, not tested)
Source: Hackaday write-ups on thermoforming printed mesh (Jan 30, Feb 11 and Feb 19, 2026), which describe a heat gun on its low setting (Zion Brock), "low and slow" heating (Uncle Jessy), and hot water at about 70 C as another way to soften PLA mesh. None of them gave a distance or a time.
1. Set the form on a heat-safe surface, dome up. Lay the sheet on top, ring down, centred.
2. Warm the mesh with a heat gun on low, moving all the time, until it sags (or dip it in water at about 70 C).
3. Press the ring straight down until it rests on the form's flange, so the mesh stretches over the dome.
4. Hold it still until it cools and stiffens, then lift it off.
Scott's first try decides the real heat, distance and time; update this file with them.

## Checks
- Mesh gate: PASSED for both parts.
- Slicer check, sheet: 0 supports, 0 overhang walls, full height, nothing dropped. 14.8 g PLA, about 39 min.
- Slicer check, form: 0 supports, 0 overhang walls, full height, nothing dropped. 108.6 g PLA, about 1 h 58 min. Total for both parts 123.4 g (PrusaSlicer estimates, with the marks).
- OBC marks: volume dropped by the expected letter area x 0.6 mm on both parts.
- Change made after review: the first version's dome was only 28 mm tall, too low for a tea light, so both parts were made larger.

## Not checked
- Whether a 0.6 mm mesh stretches about 49% without tearing. If it tears, a shallower form or a thicker mesh is the fix.
- The exact LED tea light height; measure the one you use.
- How the light looks through the mesh.

## Colours
Light, translucent colours (natural, white, pale yellow) let the most light through.

## Disclosure
Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use.
