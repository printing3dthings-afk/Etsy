#!/usr/bin/env python3
"""Square graphics for the Payhip physical listings, for the OBC Sales Lead (2026-12-02).

    python3 build_physical.py     # writes out/<product>_{1_cover,2_cutoff,3_details}_REAL.jpg

Greg's brief (Dec 1, item 7): graphics only; the Sales Lead owns the listings, nothing is edited
here. Two products only: the two Scott confirmed orderable for Christmas on Dec 1 (personalised
Snow Globe, in-stock Gingerbread Tin; POST_SCHEDULE.md). The store has 4 physical listings
(docs/SYSTEMS_AND_ACCOUNTS.md) but the repo doesn't name the other two.

Every picture is Scott's own photo of the print (REAL, in the filename). Every word is from the
design's FACTS.md / real/README.md or the approved cutoff dates. No prices (they live on Payhip),
and no claim the files can't back: the Tin cards give no size and no lid mechanism, because
which Tin the listing ships (canister or clicker) isn't recorded.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "out"
S = 1600
RED, CREAM, INK, GOLD = (168, 35, 47), (247, 242, 236), (36, 30, 34), (214, 170, 72)
HEAD = str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")
BODY = str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")
BODYB = str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")

PRODUCTS = {
    "snow_globe_name_ornament": dict(
        name="Personalised Snow Globe Ornament",
        cover=ROOT / "openscad_models/christmas_ornaments/name_globe/real/photos/01_front_jesse_2026.jpg",
        detail=ROOT / "openscad_models/christmas_ornaments/name_globe/real/photos/01_front_jesse_2026.jpg",
        cutoff="Personalised: order by Dec 13 for Christmas",
        lines=["Your name and year on the base",
               "A snowy village scene on the glass",
               "62 × 93 mm with the hanging loop",
               "3D printed by us, three colours"]),
    "gingerbread_tin": dict(
        name="Gingerbread Tin",
        cover=ROOT / "openscad_models/clickers/gingerbread_tin/real/photos/08-photo-canister-4.jpg",
        detail=ROOT / "openscad_models/clickers/gingerbread_tin/real/photos/05-photo-canister-1.jpg",
        cutoff="In stock: order by Dec 16 for Christmas",
        lines=["Red tin with gold snowflakes",
               "A gingerbread cookie on the lid",
               "3D printed by us"]),
}


def _font(path, size):
    return ImageFont.truetype(path, size)


def _square(photo):
    im = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    return ImageOps.fit(im, (S, S), method=Image.LANCZOS, centering=(0.5, 0.5))


def _band(im, y, h, colour, alpha=235):
    over = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(over).rectangle([0, y, S, y + h], fill=(*colour, alpha))
    return Image.alpha_composite(im.convert("RGBA"), over).convert("RGB")


def _centred(d, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((S - w) / 2, y), text, font=font, fill=fill)


def _fit(d, text, path, size, width):
    while d.textlength(text, font=_font(path, size)) > width and size > 30:
        size -= 2
    return _font(path, size)


def cover(p):
    return _square(p["cover"])


def cutoff(p):
    # at the top: on the Globe, a band at the bottom covered the buyer's name (the point of it)
    im = _band(_square(p["cover"]), 0, 250, RED)
    d = ImageDraw.Draw(im)
    f = _fit(d, p["cutoff"], HEAD, 74, S - 160)
    _centred(d, 45, p["cutoff"], f, CREAM)
    _centred(d, 150, "payhip.com/OnBrandCraftz", _font(BODY, 50), CREAM)
    return im


def details(p):
    # the whole photo above the panel, never under it (it hid the Globe's name)
    panel_h = 210 + 92 * len(p["lines"])
    im = Image.new("RGB", (S, S), CREAM)
    ph = ImageOps.exif_transpose(Image.open(p["detail"])).convert("RGB")
    ph = ImageOps.contain(ph, (S, S - panel_h - 30), method=Image.LANCZOS)
    im.paste(ph, ((S - ph.width) // 2, 20))
    d = ImageDraw.Draw(im)
    y = S - panel_h + 60
    f = _fit(d, p["name"], HEAD, 78, S - 180)
    d.text((90, y), p["name"], font=f, fill=INK)
    y += 120
    for line in p["lines"]:
        d.ellipse([92, y + 22, 116, y + 46], fill=RED)
        d.text((140, y), line, font=_font(BODY, 52), fill=INK)
        y += 92
    return im


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for key, p in PRODUCTS.items():
        for n, fn in (("1_cover", cover), ("2_cutoff", cutoff), ("3_details", details)):
            path = OUT / f"{key}_{n}_REAL.jpg"
            fn(p).save(path, quality=90)
            print(path.relative_to(ROOT))
