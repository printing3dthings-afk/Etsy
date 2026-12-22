#!/usr/bin/env python3
"""Listing pictures for the two Valentine chocolate shops, as a pair and alone (2026-12-21).

Greg, Dec 21: "prepare the Valentine's pair picture sets (RENDER labeled) and fact sheets for
the gift-set plan." Graphics only: the Sales Lead owns the listings and nothing is listed here.
Same size and naming as business/social/listing_graphics (square 1600, REAL or RENDER in the name).

Neither shop has been printed, so every picture is a render and says RENDER on it:
  white   the exported parts in the print's one matte white (render_listing.py), toned so a
          white print shows on a pale ground, as the Swan Crown guide does
  lit     renders/<shop>_night.png (render_listing.py), denoised and lifted: see lit_tile()
  colour  each shop's own colour render, used only on the "example colors" card

    python3 render_listing.py && python3 build_listing.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
SHOPS = HERE.parent
ROOT = SHOPS.parents[2]
OUT = HERE / "out"
S = 1600
ROSE, CREAM, INK, NIGHT = (184, 50, 63), (251, 243, 240), (36, 30, 34), (10, 12, 22)
HEAD = str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")
BODY = str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")
BODYB = str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")
STEM = {"bay": ("victorian_bay", "victorian_bay_chocolate_shop"), "box": ("chocolate_box", "chocolate_box_shop")}
NAME = {"bay": "Victorian Bay Chocolate Shop", "box": "Chocolate Box Shop"}


def font(path, size):
    return ImageFont.truetype(path, size)


def toned(name, folder=None, crop=True):
    """A white render made readable: greyscale, its narrow range stretched, blacks lifted so the
    shadows stay the greys of a white print. Cropped square round the parts. `folder` is where
    the render is, for the lanterns' set, which reuses this file."""
    im = Image.open((folder or HERE / "renders") / f"{name}.png").convert("L").filter(ImageFilter.GaussianBlur(1.0))
    a = np.asarray(im).astype(float)
    lo, hi = np.percentile(a, 0.3), np.percentile(a, 99.9)
    b = 0.22 + 0.78 * np.clip((a - lo) / (hi - lo), 0, 1) ** 1.15
    if not crop:      # where the floor's own shading trips the test below, use the whole frame
        return Image.fromarray((b * 255).astype("uint8")).convert("RGB").resize((S, S), Image.LANCZOS)
    ys, xs = np.nonzero(b < 0.70)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    half = max(xs.max() - xs.min(), ys.max() - ys.min()) * 0.60
    half = min(half, cx, cy, b.shape[1] - cx, b.shape[0] - cy)
    box = tuple(int(v) for v in (cx - half, cy - half, cx + half, cy + half))
    return Image.fromarray((b * 255).astype("uint8")).crop(box).convert("RGB").resize((S, S), Image.LANCZOS)


def shop_image(key, kind):
    folder, stem = STEM[key]
    return Image.open(SHOPS / folder / "images" / f"{stem}_{kind}.png").convert("RGB")


def lit_tile(key, box, wall=True, folder=None, enclosed=False, ground=None):
    """A shop's night render for the listing (2026-12-22, after Greg's QA: the first lit
    pictures were dark, small and grainy). renders/<key>_night.png is night_render.py at 512
    samples and 1400 px from the front quarter. Here its noise is taken out, the exposure is
    lifted with a soft shoulder so highlights roll off and nothing clips, and it is cropped to
    `box`. The boxes are set by hand on the render: finding the building from its lit pixels
    cut the Box shop's unlit lid off."""
    import cv2
    bgr = cv2.imread(str((folder or HERE / "renders") / f"{key}_night.png"))
    bgr = cv2.fastNlMeansDenoisingColored(bgr, None, 6, 10, 7, 21)
    a = bgr[:, :, ::-1].astype(float) / 255
    out = ((1 - np.exp(-a * 3.4)) * 255).astype("uint8")
    if not wall:
        # the back wall is one flat colour in the render; where it reaches the top of the frame,
        # paint it out, so two shops can stand side by side with no seam between their backdrops
        flat = (np.abs(bgr.astype(int) - bgr[8, 8].astype(int)).max(axis=2) <= 3).astype("uint8")
        n, lab, stats, _ = cv2.connectedComponentsWithStats(flat)
        ids = set(np.unique(lab[0][flat[0] > 0]).tolist())
        if enclosed:      # wall seen through an opening in the piece (the swans' heart): no path to the top
            ids |= {i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= 1500}
        keep = np.isin(lab, sorted(ids)).astype("float32")
        keep = cv2.GaussianBlur(cv2.dilate(keep, np.ones((5, 5), np.uint8)), (0, 0), 1.5)[:, :, None]
        out = (out * (1 - keep) + np.array(ground or NIGHT) * keep).astype("uint8")
    return Image.fromarray(out).crop(box)


LIT_SQUARE = {"bay": (110, 50, 1290, 1230), "box": (80, 0, 1400, 1320)}     # one shop, full frame
LIT_HALF = {"bay": (300, 40, 1100, 1260), "box": (190, 110, 1330, 1330)}       # the pair, side by side


def floor_colour(key, folder=None):
    """The night render's floor, lifted as lit_tile lifts it: the ground a pair can stand on."""
    import cv2
    px = cv2.imread(str((folder or HERE / "renders") / f"{key}_night.png"))[-8, 8, ::-1].astype(float) / 255
    return tuple(int(v) for v in (1 - np.exp(-px * 3.4)) * 255)


def lit_pair(keys=("bay", "box"), boxes=None, folder=None, widths=None, enclosed=False, on_floor=False):
    """Two pieces lit, standing on one line, with the renders' back walls painted out so the
    two backdrops don't meet in a seam. The shops keep their real proportion at half the
    picture each; `widths` sets each tile's width where that would not (the lanterns' set)."""
    # on_floor: the ground is the render's own floor colour, not NIGHT. With more room light
    # (the lanterns) the floor is lighter than NIGHT and its edge would show.
    ground = floor_colour(keys[0], folder) if on_floor else None
    im = Image.new("RGB", (S, S), ground or NIGHT)
    for k, key in enumerate(keys):
        t = lit_tile(key, (boxes or LIT_HALF)[key], wall=False, folder=folder, enclosed=enclosed, ground=ground)
        w = (widths or {}).get(key, S // 2)
        t = t.resize((w, round(t.height * w / t.width)), Image.LANCZOS)
        feather_paste(im, t, (k * (S // 2) + (S // 2 - w) // 2, 1540 - t.height), f=24)
    return im


def content(im, lit=False, pad=0.10):
    """A render cropped to the shop: for a night render, the pixels that glow or catch light;
    otherwise the pixels that differ from the backdrop in the corners."""
    a = np.asarray(im).astype(int)
    if lit:
        mask = a.max(axis=2) > 46
    else:
        corner = np.median(np.concatenate([a[:30, :30].reshape(-1, 3), a[:30, -30:].reshape(-1, 3)]), axis=0)
        mask = np.abs(a - corner).sum(axis=2) > 60
    ys, xs = np.nonzero(mask)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    px, py = int(pad * (x1 - x0)), int(pad * (y1 - y0))
    return im.crop((max(0, x0 - px), max(0, y0 - py), min(im.width, x1 + px), min(im.height, y1 + py)))


def chip(im, text="RENDER", dark=False):
    d = ImageDraw.Draw(im)
    f = font(BODYB, 40)
    w = d.textlength(text, font=f)
    d.rounded_rectangle([48, 48, 48 + w + 48, 48 + 74], radius=16, fill=(245, 240, 232) if dark else INK)
    d.text((72, 58), text, font=f, fill=INK if dark else CREAM)
    return im


def side_by_side(a, b, bg, height=S, top=0):
    """Two pictures side by side on bg, each fitted into its half of the top `height` rows."""
    im = Image.new("RGB", (S, S), bg)
    for k, src in enumerate((a, b)):
        t = ImageOps.contain(src, (S // 2 - 40, height - top - 40), method=Image.LANCZOS)
        feather_paste(im, t, (k * (S // 2) + (S // 2 - t.width) // 2, top + (height - top - t.height) // 2))
    return im


def feather_paste(im, tile, pos, f=70):
    """Pastes a render with its edges faded into the ground, so its own backdrop leaves no box."""
    mask = Image.new("L", tile.size, 0)
    ImageDraw.Draw(mask).rectangle([f, f, tile.width - f, tile.height - f], fill=255)
    im.paste(tile, pos, mask.filter(ImageFilter.GaussianBlur(f / 2)))


def lifted(im):
    """The studio renders come out pale. A half-strength, tone-preserving stretch (the fold
    stand guide's), so the colours keep their hue."""
    return Image.blend(im, ImageOps.autocontrast(im, cutoff=0.3, preserve_tone=True), 0.5)


def band(im, y, h, colour, lines):
    """A solid band with centred lines: [(text, font path, size), ...]."""
    d = ImageDraw.Draw(im)
    d.rectangle([0, y, S, y + h], fill=colour)
    yy = y + 34
    for text, path, size in lines:
        f = font(path, size)
        while d.textlength(text, font=f) > S - 140:
            size -= 2
            f = font(path, size)
        d.text(((S - d.textlength(text, font=f)) / 2, yy), text, font=f, fill=CREAM)
        yy += size + 22
    return im


def details(picture, name, lines):
    panel_h = 210 + 88 * len(lines)
    im = Image.new("RGB", (S, S), CREAM)
    ph = ImageOps.contain(picture, (S, S - panel_h - 20), method=Image.LANCZOS)
    im.paste(ph, ((S - ph.width) // 2, 10))
    d = ImageDraw.Draw(im)
    y = S - panel_h + 50
    d.text((90, y), name, font=font(HEAD, 76), fill=INK)
    y += 118
    for line in lines:
        d.ellipse([92, y + 20, 116, y + 44], fill=ROSE)
        d.text((140, y), line, font=font(BODY, 48), fill=INK)
        y += 88
    return im


def build():
    OUT.mkdir(exist_ok=True)
    pics = {}
    pair = toned("pair_white")
    pics["valentine_chocolate_shops_1_cover"] = chip(pair.copy())
    pics["valentine_chocolate_shops_2_lit"] = chip(lit_pair(), "RENDER  ·  lit from inside", dark=True)
    pics["valentine_chocolate_shops_3_details"] = chip(details(pair, "Two Valentine Chocolate Shops", [
        "Two tea-light shops, each printed in one piece",
        "Bay shop 65 × 74 × 104 mm, Box shop 67 × 67 × 70 mm",
        "About 2 hours each in our slice, no supports",
        "Chocolates and arrows show in the windows when lit",
        "For a battery LED tea light only"]))
    # the colour renders as they are (no contrast stretch: it would shift the colours)
    bay_c, box_c = shop_image("bay", "colour_three_quarter"), shop_image("box", "colour_three_quarter")
    bay_c, box_c = lifted(bay_c), lifted(box_c)
    colours = side_by_side(content(bay_c, pad=0.25), content(box_c, pad=0.25), bay_c.getpixel((10, 10)),
                           height=S - 330, top=110)
    colours = band(colours, S - 330, 330, ROSE, [
        ("Example colors. Yours to choose.", HEAD, 84),
        ("The parts are split for color printing: 5 filaments for the Bay shop, 4 for the Box.", BODY, 40),
        ("Or print each shop in one color.", BODY, 40)])
    pics["valentine_chocolate_shops_4_example_colors"] = chip(colours)
    for key in ("bay", "box"):
        stem = STEM[key][1]
        pics[f"{stem}_1_cover"] = chip(toned(f"{key}_white"))
        night = lit_tile(key, LIT_SQUARE[key]).resize((S, S), Image.LANCZOS)
        pics[f"{stem}_2_lit"] = chip(night, "RENDER  ·  lit from inside", dark=True)
    for name, im in pics.items():
        path = OUT / f"{name}_RENDER.jpg"
        im.save(path, quality=90)
        print(path.relative_to(ROOT), path.stat().st_size)


if __name__ == "__main__":
    build()
