# SVG artwork for models and videos

Put SVG files here to use them in printed models (raised, cut in, or two-colour
inlay) and in videos (as a graphic or overlay).

## The one rule: only artwork we're allowed to sell

Use an SVG only if one of these is true, and write which in the file or a note
beside it:

- Scott drew or traced it (his logos are in `assets/brand_vector/`, his sign
  designs in `data/3d_print_signs/SVG/`).
- We made it here (`originals/`; each file says so in a comment).
- Its licence allows commercial use with no "no merchandise" clause: CC0,
  public domain, MIT, ISC or Apache 2.0 icon sets. Keep the licence file with it.

Never use clip-art, Etsy or Pinterest finds, "free for personal use" packs,
characters, sports or brand logos. Free to download is not free to sell.

## Adding one

1. Convert any text in the SVG to paths (Inkscape: Path > Object to Path).
   Live text is ignored and the tool says so.
2. Drop it in `assets/svg/` (or a subfolder).
3. Check it at the size you'll print it:

       python3 tools/print_shapes.py check-svg assets/svg/myart.svg --width 40 --png /tmp/myart.png

   `thin_area_pct` is the share of the artwork narrower than one 0.42 mm line.
   Under 2% prints as drawn. Over that, make it bigger or thicken the strokes.
   Look at the PNG: it is exactly what will be modelled.

## Using it in a model

    from print_shapes import svg_section, fit, emboss, deboss, inlay
    art = fit(svg_section("assets/svg/originals/paw.svg"), height=15)
    part = emboss(base, art.translate((x, y)), z=top_z, height=1.0)

Or from the command line: `python3 tools/print_shapes.py svg IN.svg --width 60 --height 2 -o OUT.stl`.
Fills follow the SVG's own fill rule, so holes stay holes; strokes become solid
outlines (use `--no-strokes` to drop them). Raised or cut-in artwork goes on a
flat top face; on a wall it needs supports.

## Using it in a video

    from video_assets import svg_image, paste_center
    paw = svg_image("assets/svg/originals/paw.svg", width=300, color=(242, 193, 78))
    paste_center(frame, paw, (540, 900), scale=1.0, alpha=1.0)

## Sizes we measured

- Scott's script logo (`brand_vector/onbrandcraftz-script.svg`): 4.4% too thin at
  70 mm wide, 2.0% at 80 mm. Print it 80 mm or wider, or use it in video only.
- The `originals/` icons print cleanly from 30 mm wide.
