#!/usr/bin/env python3
"""Pinterest pin images (2026-12-10): 1000 x 1500, one photo, a plain searchable title.

Growth plan v1 asks for five pin images a night. Scott, Dec 10: pins post without
his image pick and need not be his real photos, so each pin says what it is with
a REAL or RENDER chip. No dates go on the image: a pin outlives the season, so
order-by dates belong in the description.

    python3 make_pin.py pins_2026-12-10.json      # writes out_pins/<date>/<name>.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W, H = 1000, 1500
GOLD, WHITE, INK = (255, 205, 92), (246, 244, 238), (12, 13, 16)


def font(name, size):
    p = ROOT / "assets" / "fonts" / name
    return ImageFont.truetype(str(p if p.exists() else ROOT / "fonts" / name), size)


def cover(im, fx, fy, zoom):
    """Fill the pin from any photo shape, keeping the focus point in frame."""
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((im.width - W) * fx)
    y = round((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))


def pin(spec):
    # phone photos carry their rotation in EXIF; apply it, or a portrait shot lands sideways
    src = ImageOps.exif_transpose(Image.open(ROOT / spec["photo"])).convert("RGB")
    if spec.get("headroom"):      # a render that fills its frame: add plain sky above it, so the title has room
        pad = int(src.height * float(spec["headroom"]))
        top = src.crop((0, 0, src.width, 6)).resize((1, 1), Image.BOX).getpixel((0, 0))
        tall = Image.new("RGB", (src.width, src.height + pad), top)
        tall.paste(src, (0, pad))
        src = tall
    if spec.get("sidepad"):       # and wider, by repeating its edge columns, so the model sits smaller in the pin
        pad = int(src.width * float(spec["sidepad"]))
        wide = Image.new("RGB", (src.width + 2 * pad, src.height))
        wide.paste(src.crop((0, 0, 1, src.height)).resize((pad, src.height)), (0, 0))
        wide.paste(src, (pad, 0))
        wide.paste(src.crop((src.width - 1, 0, src.width, src.height)).resize((pad, src.height)), (pad + src.width, 0))
        src = wide
    im = cover(src, spec.get("focus_x", 0.5),
               spec.get("focus_y", 0.5),
               spec.get("zoom", 1.0))
    top = spec.get("title_at") == "top"      # for photos whose subject sits low in the frame
    # a dark band behind the title so it reads on any photo
    shade = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(shade)
    for k in range(520):
        y = k if top else H - 1 - k
        d.line([(0, y), (W, y)], fill=round(235 * (1 - k / 520) ** 0.8))
    im = Image.composite(Image.new("RGB", (W, H), INK), im, shade)
    d = ImageDraw.Draw(im)
    size = 118
    lines = spec["title"].upper().split("\n")
    while size > 60 and max(d.textlength(t, font=font("BebasNeue-Regular.ttf", size)) for t in lines) > W - 120:
        size -= 4
    f = font("BebasNeue-Regular.ttf", size)
    y = 140 if top else H - 150 - len(lines) * size
    for t in lines:
        d.text((60, y), t, font=f, fill=WHITE)
        y += size
    d.text((60, y + 14), spec["sub"], font=font("Poppins-SemiBold.ttf", 40), fill=GOLD)
    # the mark is white unless the photo is pale where it sits (snow, a white floor)
    d.text((W - 60, H - 46), "ONBRANDCRAFTZ", font=font("Oswald-Bold.ttf", 30),
           fill=INK if spec.get("mark") == "dark" else WHITE, anchor="rm")
    lab = font("Oswald-Bold.ttf", 34)
    tw = d.textlength(spec["label"], font=lab)
    d.rounded_rectangle([50, 50, 50 + tw + 36, 108], radius=12, fill=INK)
    d.text((68, 79), spec["label"], font=lab, fill=GOLD, anchor="lm")
    return im


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    out = HERE / "out_pins" / spec["date"]
    out.mkdir(parents=True, exist_ok=True)
    for p in spec["pins"]:
        pin(p).save(out / f"{p['name']}.jpg", quality=90)
        print("wrote", out / f"{p['name']}.jpg")


if __name__ == "__main__":
    main()
