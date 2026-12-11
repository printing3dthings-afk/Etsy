#!/usr/bin/env python3
"""Fonts and SVG graphics for video frames (PIL), from the shop's font library.

    from video_assets import font, svg_image, paste_center
    title = font("Anton-Regular.ttf", 120)          # any file in fonts/catalog.json
    logo = svg_image("assets/svg/originals/heart.svg", width=300, color=(255, 205, 92))
    paste_center(frame, logo, (540, 900), scale=1.0, alpha=0.8)

    python3 video_assets.py fonts            # list fonts with their video flag
    python3 video_assets.py svg IN.svg --width 600 -o OUT.png [--color FFCD5C]

SVG is drawn with cairosvg at the exact pixel size asked for, so it stays sharp
at any scale (never scale the PNG up afterwards; ask for the size you need).
For an SVG in a 3D Blender shot, turn it into a mesh with print_shapes.py
(svg -> STL) and import the STL, so the video shows the same shape that prints.
"""
from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path

from PIL import Image, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FONT_DIRS = [p for p in [os.environ.get("OBC_FONTS_DIR"), str(ROOT / "fonts"), str(ROOT / "assets" / "fonts"),
                         str(ROOT), "/mnt/project-files/assets/fonts"] if p]


def font_path(name: str) -> str:
    p = Path(name)
    if p.is_file():
        return str(p)
    for d in FONT_DIRS:
        q = Path(d) / name
        if q.is_file():
            return str(q)
    raise FileNotFoundError(f"font {name!r} not found in {FONT_DIRS}")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(font_path(name), size)


def catalog() -> list[dict]:
    for d in FONT_DIRS:
        c = Path(d) / "catalog.json"
        if c.is_file():
            return json.loads(c.read_text())["fonts"]
    return []


def svg_image(svg_path: str, width: int | None = None, height: int | None = None,
              color: tuple[int, int, int] | None = None) -> Image.Image:
    """SVG -> RGBA image at the requested pixel size (keeps aspect ratio when
    only one side is given). color= repaints every visible pixel one colour,
    keeping the edges' anti-aliasing (for one-colour icons and logos)."""
    import cairosvg
    png = cairosvg.svg2png(url=str(svg_path), output_width=width, output_height=height)
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    if color is not None:
        solid = Image.new("RGBA", im.size, tuple(color) + (255,))
        solid.putalpha(im.getchannel("A"))
        im = solid
    return im


def paste_center(frame: Image.Image, im: Image.Image, center: tuple[float, float], scale: float = 1.0,
                 alpha: float = 1.0, rotate: float = 0.0) -> Image.Image:
    """Alpha-composite `im` onto an RGBA frame, centred at `center`."""
    if scale != 1.0:
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    if rotate:
        im = im.rotate(rotate, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v * max(0.0, alpha)))
        im = im.copy()
        im.putalpha(a)
    x = round(center[0] - im.width / 2)
    y = round(center[1] - im.height / 2)
    frame.alpha_composite(im, (x, y)) if 0 <= x and 0 <= y and x + im.width <= frame.width and y + im.height <= frame.height \
        else frame.paste(im, (x, y), im)
    return frame


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fonts")
    s = sub.add_parser("svg")
    s.add_argument("svg")
    s.add_argument("--width", type=int)
    s.add_argument("--height", type=int)
    s.add_argument("--color", help="hex, e.g. FFCD5C")
    s.add_argument("-o", "--out", required=True)
    a = ap.parse_args()
    if a.cmd == "fonts":
        for r in catalog():
            print(f"{'video' if r['video'] else '     '}  {r['group']:22s} {r['family']} {r['style']:12s} {r['file']}")
        return
    col = tuple(int(a.color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)) if a.color else None
    svg_image(a.svg, a.width, a.height, col).save(a.out)
    print(a.out)


if __name__ == "__main__":
    main()
