#!/usr/bin/env python3
"""A long video's thumbnail, 1280 x 720, in the Maker's Blueprint look.

    python3 thumbnail.py first_five_settings      # writes out/<name>/thumbnail.jpg

The spec's THUMB says which real photo goes on the left and the words on the right. The photo is
only cropped and resized. Kept apart from longform.py so that a change here does not rebuild the
video's shots.
"""
import importlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import longform as lf  # noqa: E402

TW, TH = 1280, 720


def build(name):
    spec = importlib.import_module(name)
    t = spec.THUMB
    split = t.get("split", 560)
    im = lf.blueprint((TW, TH), box=(split, 0, TW, TH)).convert("RGB")
    ph = ImageOps.exif_transpose(Image.open(lf.ROOT / t["photo"])).convert("RGB")
    s = max(split / ph.width, TH / ph.height) * t.get("zoom", 1.0)
    ph = ph.resize((round(ph.width * s), round(ph.height * s)), Image.LANCZOS)
    fx, fy = t.get("focus", (0.5, 0.5))
    x0, y0 = round((ph.width - split) * fx), round((ph.height - TH) * fy)
    im.paste(ph.crop((x0, y0, x0 + split, y0 + TH)), (0, 0))
    d = ImageDraw.Draw(im)
    d.line([(split, 0), (split, TH)], fill=lf.GOLD, width=8)
    x, wdt = split + 50, TW - split - 90
    d.text((x, 96), t["big"], font=lf.HEAD(330), fill=lf.GOLD)
    bw = d.textlength(t["big"], font=lf.HEAD(330))
    y = 120
    for line in t["beside"]:
        f = lf.HEAD(120)
        while d.textlength(line, font=f) > wdt - bw - 30:
            f = lf.HEAD(f.size - 4)
        d.text((x + bw + 30, y), line, font=f, fill=lf.WHITE)
        y += int(f.size * 0.98)
    y = 408
    for line in t["below"]:
        f = lf.HEAD(138)
        while d.textlength(line, font=f) > wdt:
            f = lf.HEAD(f.size - 4)
        d.text((x, y), line, font=f, fill=lf.WHITE)
        y += int(f.size * 0.95)
    f = lf.LABEL(34)
    tag = t.get("tag", "MAKER'S BLUEPRINT")
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([TW - 30 - tw - 36, 26, TW - 30, 26 + 58], radius=10, fill=(16, 52, 104), outline=lf.LINE)   # top right, clear of the words
    d.text((TW - 30 - tw - 18, 26 + 29), tag, font=f, fill=lf.WHITE, anchor="lm")
    out = HERE / "out" / name / "thumbnail.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=92)
    print(out, im.size, out.stat().st_size, "bytes")


if __name__ == "__main__":
    build(sys.argv[1])
