#!/usr/bin/env python3
"""9:16 stills for the Maker's Blueprint video on layer height (2026-12-18).

The Layer Height Comparison token has not been printed, so these are RENDERS of its model
(business/muse_claude/test_prints/layer-height-comparison/src/layer_height_token.py on main,
built to an STL and rendered with tools/blender_render.py, 1400 px, 48 samples). The blue is a
render color so the part shows against the backdrop; the test's profiles are matte white PLA.

Each square render is set on a 1080 x 1920 frame whose top and bottom continue the render's
own backdrop, so the whole part is in the picture.

    python3 make_stills.py <folder with token_front.png, token_three_quarter.png, token_top.png, token_high.png>
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
W, H = 1080, 1920

if __name__ == "__main__":
    src = Path(sys.argv[1])
    for view in ("front", "three_quarter", "top", "high"):
        im = Image.open(src / f"token_{view}.png").convert("RGB").resize((W, W), Image.LANCZOS)
        top = im.crop((0, 0, W, 4)).resize((W, 1)).resize((W, H))        # the backdrop's top edge, stretched up
        bot = im.crop((0, W - 4, W, W)).resize((W, 1)).resize((W, H))    # and its bottom edge, stretched down
        y = 430
        out = Image.new("RGB", (W, H))
        out.paste(top.crop((0, 0, W, y)), (0, 0))
        out.paste(im, (0, y))
        out.paste(bot.crop((0, 0, W, H - y - W)), (0, y + W))
        out.save(HERE / f"token_{view}_RENDER.jpg", quality=93)
        print(view, out.size)
