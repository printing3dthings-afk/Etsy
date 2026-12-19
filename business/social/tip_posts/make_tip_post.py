#!/usr/bin/env python3
"""OnBrandCraftz tip posts (2026-11-11): Scott's examples were AD3D's numbered tip
carousels: black, one accent colour, heavy condensed type, a numbered grid with a
picture per tip, a source line, and a "save this" call to action. This is our
version, in the logo's black and gold, with our own measured facts.

One spec (a .json beside this file) makes:
  <name>_post.png   1080 x 1350 (4:5), the Instagram/Facebook carousel slide
  <name>_reel.mp4   1080 x 1920 (9:16), the same tips building in one by one

The pictures are drawn diagrams, not product photos, so nothing on them can be
mistaken for something a buyer receives.

    python3 make_tip_post.py nozzle_detail.json
"""
import functools
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
F = ROOT / "assets" / "fonts"
F2 = ROOT / "fonts"
BG, PANEL, LINE = (12, 13, 16), (22, 24, 29), (52, 55, 62)
GOLD, GOLD2, WHITE, SOFT = (222, 172, 58), (255, 205, 92), (246, 244, 238), (170, 174, 184)
LOGO = ROOT / "openscad_models" / "brand" / "icons" / "obc_logo_master_1600.png"
LAYER, SLOT, GLOW, GRID = (60, 63, 70), (20, 21, 25), (52, 40, 14), None

# A spec's "theme" puts a tip post into one of the locked series looks (Scott's series identity
# rule, 2026-10-25). "blueprint" is Maker's Blueprint: blueprint blue, white grid, gold. Its blue
# and gold are close matches to the description until Benson posts his template values (OPEN 31).
THEMES = {
    "blueprint": dict(BG=(26, 74, 140), PANEL=(34, 86, 154), LINE=(96, 136, 192), GOLD=(214, 170, 64),
                      GOLD2=(236, 196, 96), WHITE=(245, 247, 250), SOFT=(200, 214, 234),
                      LAYER=(70, 112, 172), SLOT=(20, 58, 112), GLOW=(44, 92, 160), GRID=(58, 102, 166)),
}


def apply_theme(name):
    if name:
        globals().update(THEMES[name])


def font(name, size):
    p = F / name if (F / name).exists() else F2 / name
    return ImageFont.truetype(str(p), size)


HEAD = lambda s: font("BebasNeue-Regular.ttf", s)   # noqa: E731
TITLE = lambda s: font("Oswald-Bold.ttf", s)        # noqa: E731
BODY = lambda s: font("Poppins-Regular.ttf", s)     # noqa: E731
BOLD = lambda s: font("Poppins-SemiBold.ttf", s)    # noqa: E731


@functools.lru_cache(maxsize=None)
def logo(height):
    """Scott's OBC logo as it is: the gold letters cropped from the master image."""
    im = Image.open(LOGO).convert("RGB").crop((90, 520, 1490, 1080))
    # lift the gold letters (and their dark stripes) off the logo's own textured
    # ground, by warmth: the ground is neutral, the letters warm. Nothing redrawn.
    r, g, b = [c.point(lambda v: v) for c in im.split()]
    warm = Image.eval(Image.merge("RGB", (r, g, b)).convert("L"), lambda v: 0)
    px, wp = im.load(), warm.load()
    for yy in range(im.height):
        for xx in range(im.width):
            rr, gg, bb = px[xx, yy]
            wp[xx, yy] = 255 if (rr - bb > 9 and rr > 30) else 0
    from PIL import ImageFilter as _F
    warm = warm.filter(_F.MaxFilter(3)).filter(_F.GaussianBlur(1))
    im = im.convert("RGBA")
    im.putalpha(warm)
    return im.resize((int(im.width * height / im.height), height), Image.LANCZOS)


def wrap(d, text, f, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            line = t
        else:
            out.append(line)
            line = w
    return out + [line]


# ---------- the diagrams: gold lines on the dark, one per kind of tip ----------

def diagram(kind, w, h):
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    W, H = w * 2, h * 2
    lw = 5

    def layers(x0, x1, y0, n, step, fill=None):
        for i in range(n):
            y = y0 - i * step
            d.rectangle([x0, y - step + 3, x1, y], fill=fill or LAYER + (255,))

    if kind == "groove_up":       # a wall face with layer lines and one crisp upright groove
        x0, x1, y1 = W * 0.18, W * 0.82, H * 0.88
        for i in range(10):
            y = y1 - i * H * 0.075
            d.rectangle([x0, y - H * 0.07, x1, y], fill=LAYER + (255,))
        gx = W * 0.5
        d.rectangle([gx - 14, H * 0.13, gx + 14, y1], fill=SLOT + (255,))
        d.line([gx - 14, H * 0.13, gx - 14, y1], fill=GOLD2, width=lw)
        d.line([gx + 14, H * 0.13, gx + 14, y1], fill=GOLD2, width=lw)
        for y in (H * 0.07, H * 0.94):
            d.polygon([(gx - 30, y), (gx + 30, y), (gx, y + (24 if y < H / 2 else -24))], fill=GOLD)
    elif kind == "snap":          # drawn 0.3 (a layer and a half) vs printed 0.4 (two whole layers)
        base, step = H * 0.72, H * 0.2
        for k, (x0, x1, hgt, col, lab, dash) in enumerate((
                (W * 0.08, W * 0.46, 1.5, WHITE, "drawn 0.3", True),
                (W * 0.54, W * 0.92, 2.0, GOLD2, "printed 0.4", False))):
            for li in range(3):
                d.line([x0, base - li * step, x1, base - li * step], fill=(70, 73, 80), width=3)
            top = base - hgt * step
            if dash:
                for x in range(int(x0), int(x1), 26):
                    d.line([x, top, min(x + 14, x1), top], fill=col, width=5)
                d.line([x0, top, x0, base], fill=col, width=3)
                d.line([x1, top, x1, base], fill=col, width=3)
            else:
                d.rectangle([x0, top, x1, base], outline=col, width=lw)
            d.text(((x0 + x1) / 2, base + 22), lab, font=BOLD(36), fill=col, anchor="mt")
    elif kind == "grow":          # a hairline groove becomes a whole layer
        fs = int(min(40, H * 0.16))   # labels scale with the tile, so a short reel tile keeps them inside
        x0, x1, base = W * 0.12, W * 0.88, H * 0.92
        step = (base - fs * 1.3) / 4
        layers(x0, x1, base, 3, step)
        y = base - 2 * step
        d.rectangle([W * 0.2, y - step * 0.5, W * 0.45, y], outline=WHITE, width=3)
        d.rectangle([W * 0.55, y - step, W * 0.8, y], outline=GOLD2, width=lw)
        d.text((W * 0.325, y - step * 0.5 - fs * 0.25), "0.1", font=BOLD(fs), fill=WHITE, anchor="mb")
        d.text((W * 0.675, y - step - fs * 0.25), "0.2", font=BOLD(fs), fill=GOLD2, anchor="mb")
    elif kind == "stairs":        # a dome drawn smooth, printed as five stacked rings
        cx, base, r = W * 0.5, H * 0.86, H * 0.62
        d.arc([cx - r, base - r, cx + r, base + r], 180, 360, fill=WHITE, width=4)
        n = 5
        for i in range(n):
            y0 = base - (i + 1) * r / n
            hw = math.sqrt(max(r * r - ((i + 0.5) * r / n) ** 2, 0))  # each ring as wide as the dome at its middle
            d.rectangle([cx - hw, y0, cx + hw, y0 + r / n - 4], outline=GOLD2, width=lw)
    elif kind == "letters":       # a 3 mm letter beside a too-small blob
        fs = int(min(36, H * 0.15))
        rule = H - fs * 1.4
        d.text((W * 0.33, rule / 2), "A", font=HEAD(int(rule * 0.8)), fill=GOLD2, anchor="mm")
        d.text((W * 0.72, rule * 0.62), "a", font=HEAD(int(rule * 0.3)), fill=(110, 112, 118), anchor="mm")
        d.line([W * 0.6, rule * 0.2, W * 0.86, rule * 0.92], fill=(200, 70, 60), width=8)
        d.line([W * 0.08, rule, W * 0.58, rule], fill=WHITE, width=4)
        d.text((W * 0.33, rule + fs * 0.25), "3 mm", font=BOLD(fs), fill=WHITE, anchor="mt")
    elif kind == "dots":          # a row of dots: big ones stay, tiny ones vanish
        sizes = [0.30, 0.22, 0.15, 0.08]
        x = W * 0.12
        for i, s in enumerate(sizes):
            r = H * s / 2
            cx, cy = x + r, H * 0.5
            if i < 2:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD2)
            else:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(110, 112, 118), width=4)
            x += 2 * r + W * 0.07
        d.text((W * 0.3, H * 0.92), "kept", font=BODY(34), fill=GOLD2, anchor="mm")
        d.text((W * 0.74, H * 0.92), "dropped", font=BODY(34), fill=SOFT, anchor="mm")
    elif kind == "strings":       # two printed posts with wet-filament strings and blobs between them
        base, top = H * 0.9, H * 0.14
        for cx in (W * 0.24, W * 0.76):
            d.rectangle([cx - W * 0.07, top, cx + W * 0.07, base], fill=LAYER + (255,))
        d.line([W * 0.1, base, W * 0.9, base], fill=WHITE, width=4)
        for i, (ya, yb) in enumerate(((0.22, 0.3), (0.36, 0.33), (0.5, 0.58), (0.66, 0.62), (0.78, 0.84))):
            d.line([W * 0.31, H * ya, W * 0.69, H * yb], fill=GOLD2, width=3)
            bx = W * (0.38 + 0.06 * i)
            by = H * (ya + (yb - ya) * (bx / W - 0.31) / 0.38)
            d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=GOLD2)
    elif kind == "spool":         # a spool seen face on, with water drops on it
        cx, cy, r = W * 0.42, H * 0.5, H * 0.4
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=lw)
        d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72], fill=LAYER + (255,))
        d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=SLOT + (255,), outline=WHITE, width=4)
        for dx, dy, s in ((0.78, 0.26, 1.0), (0.9, 0.56, 0.75), (0.7, 0.74, 0.6)):
            x, y, k = W * dx, H * dy, H * 0.09 * s
            d.polygon([(x, y - k * 1.5), (x - k * 0.78, y + k * 0.15), (x + k * 0.78, y + k * 0.15)], fill=GOLD2)
            d.ellipse([x - k * 0.8, y - k * 0.55, x + k * 0.8, y + k], fill=GOLD2)
    elif kind.startswith("temp:"):   # "temp:50 °C:0.5" = a big figure, "8 h" under it, and a bar filled to 0.5
        _, label, level = kind.split(":")
        bx0, bx1, by0, by1 = W * 0.1, W * 0.2, H * 0.1, H * 0.9
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=18, outline=WHITE, width=4)
        fill_top = by1 - (by1 - by0) * float(level)
        d.rounded_rectangle([bx0 + 8, fill_top, bx1 - 8, by1 - 8], radius=12, fill=GOLD2)
        fs = int(H * 0.36)
        while fs > 20 and d.textlength(label, font=HEAD(fs)) > W * 0.64:
            fs -= 4
        d.text((W * 0.6, H * 0.36), label, font=HEAD(fs), fill=GOLD2, anchor="mm")
        d.text((W * 0.6, H * 0.74), "for 8 hours", font=BOLD(int(H * 0.13)), fill=WHITE, anchor="mm")
    elif kind == "apart":         # two spools that must not share one oven run
        r = H * 0.27
        for cx, lab, col in ((W * 0.24, "PLA", WHITE), (W * 0.76, "PETG", GOLD2)):
            d.ellipse([cx - r, H * 0.42 - r, cx + r, H * 0.42 + r], outline=col, width=lw)
            d.ellipse([cx - r * 0.3, H * 0.42 - r * 0.3, cx + r * 0.3, H * 0.42 + r * 0.3], outline=col, width=4)
            d.text((cx, H * 0.88), lab, font=BOLD(int(H * 0.14)), fill=col, anchor="mm")
        d.line([W * 0.5, H * 0.1, W * 0.5, H * 0.74], fill=(200, 70, 60), width=8)
    elif kind == "sealed":        # a spool inside a closed bag with a desiccant pack
        d.rounded_rectangle([W * 0.14, H * 0.2, W * 0.86, H * 0.92], radius=26, outline=WHITE, width=lw)
        d.line([W * 0.14, H * 0.3, W * 0.86, H * 0.3], fill=GOLD2, width=8)
        cx, cy, r = W * 0.4, H * 0.62, H * 0.22
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LAYER + (255,), outline=WHITE, width=4)
        d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=SLOT + (255,))
        d.rounded_rectangle([W * 0.62, H * 0.5, W * 0.78, H * 0.78], radius=10, outline=GOLD2, width=4)
        for k in range(3):
            d.ellipse([W * 0.685, H * (0.56 + 0.07 * k), W * 0.715, H * (0.56 + 0.07 * k) + W * 0.03], fill=GOLD2)
    elif kind.startswith("fig:"):    # "fig:83 g:of waste" = one big figure with a short line under it
        _, label, under = kind.split(":")
        fs = int(H * 0.44)
        while fs > 20 and d.textlength(label, font=HEAD(fs)) > W * 0.86:
            fs -= 4
        d.text((W * 0.5, H * 0.38), label, font=HEAD(fs), fill=GOLD2, anchor="mm")
        d.text((W * 0.5, H * 0.78), under, font=BOLD(int(H * 0.13)), fill=WHITE, anchor="mm")
    elif kind.startswith("towers:"):  # "towers:14.76 g:9.05 g" = a tall prime tower beside a short one
        _, a, b = kind.split(":")
        base = H * 0.72
        d.line([W * 0.08, base, W * 0.92, base], fill=WHITE, width=4)
        for cx, top, lab, col in ((W * 0.28, H * 0.1, a, LAYER + (255,)), (W * 0.72, H * 0.34, b, GOLD2)):
            d.rectangle([cx - W * 0.09, top, cx + W * 0.09, base - 3], fill=col)
            for y in range(int(top) + 14, int(base) - 6, 14):       # layer lines, so it reads as printed
                d.line([cx - W * 0.09, y, cx + W * 0.09, y], fill=BG + (255,), width=2)
            d.text((cx, H * 0.87), lab, font=BOLD(int(H * 0.13)), fill=WHITE, anchor="mm")
    elif kind == "offlayers":     # a printed wall where two layers came out the wrong shade
        x0, x1, y0, n, step = W * 0.2, W * 0.8, H * 0.88, 11, H * 0.07
        for i in range(n):
            y = y0 - i * step
            off = i in (5, 6)
            d.rectangle([x0, y - step + 4, x1, y], fill=(150, 118, 60, 255) if off else LAYER + (255,))
        d.line([W * 0.84, y0 - 6.5 * step, W * 0.95, y0 - 6.5 * step], fill=GOLD2, width=6)
        d.line([W * 0.84, y0 - 4.6 * step, W * 0.95, y0 - 4.6 * step], fill=GOLD2, width=6)
    elif kind == "plate":         # four identical parts sharing one build plate
        d.rounded_rectangle([W * 0.08, H * 0.12, W * 0.92, H * 0.9], radius=22, outline=WHITE, width=lw)
        for cx in (0.3, 0.7):
            for cy in (0.34, 0.68):
                d.rounded_rectangle([W * (cx - 0.13), H * (cy - 0.12), W * (cx + 0.13), H * (cy + 0.12)],
                                    radius=12, fill=LAYER + (255,))
                d.rectangle([W * (cx - 0.13), H * (cy - 0.03), W * (cx + 0.13), H * (cy + 0.03)], fill=GOLD2)
    elif kind == "darklight":     # dark to light needs the bigger flush; light to dark the smaller
        for cy, c0, c1, wd in ((0.3, (40, 42, 48), WHITE, 16), (0.74, WHITE, (40, 42, 48), 6)):
            y = H * cy
            for cx, col in ((W * 0.18, c0), (W * 0.82, c1)):
                d.ellipse([cx - H * 0.15, y - H * 0.15, cx + H * 0.15, y + H * 0.15], fill=col, outline=WHITE, width=4)
            d.line([W * 0.36, y, W * 0.6, y], fill=GOLD2, width=wd)
            k = 10 + wd * 1.6
            d.polygon([(W * 0.66, y), (W * 0.6, y - k), (W * 0.6, y + k)], fill=GOLD2)
    elif kind in ("twotone", "stripes"):   # a printed block: one color change, or several
        x0, x1, y0, n = W * 0.22, W * 0.78, H * 0.9, 12
        step = H * 0.066
        for i in range(n):
            y = y0 - i * step
            top = (i >= 7) if kind == "twotone" else ((i // 3) % 2 == 1)
            d.rectangle([x0, y - step + 4, x1, y], fill=GOLD2 if top else LAYER + (255,))
        d.line([W * 0.1, y0 + 2, W * 0.9, y0 + 2], fill=WHITE, width=4)
    elif kind == "slider":        # a sliced part beside the layer slider, the knob at the color's first layer
        x0, x1, y0, n = W * 0.12, W * 0.6, H * 0.9, 12
        step = H * 0.066
        for i in range(n):
            y = y0 - i * step
            d.rectangle([x0, y - step + 4, x1, y], fill=LAYER + (255,))
        sx, ky = W * 0.78, y0 - 7 * step
        d.line([sx, y0, sx, y0 - n * step], fill=WHITE, width=6)
        d.line([x0 - 10, ky, sx, ky], fill=GOLD2, width=4)
        d.ellipse([sx - 22, ky - 22, sx + 22, ky + 22], fill=GOLD2)
        d.polygon([(sx, ky - 58), (sx - 16, ky - 34), (sx + 16, ky - 34)], fill=WHITE)   # drag it up or down
        d.polygon([(sx, ky + 58), (sx - 16, ky + 34), (sx + 16, ky + 34)], fill=WHITE)
    elif kind == "swap":          # the print stops; one spool out, the next one in
        d.rectangle([W * 0.44, H * 0.08, W * 0.48, H * 0.3], fill=GOLD2)
        d.rectangle([W * 0.52, H * 0.08, W * 0.56, H * 0.3], fill=GOLD2)
        r, cy = H * 0.22, H * 0.66
        for cx, col in ((W * 0.22, WHITE), (W * 0.78, GOLD2)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=lw)
            d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], outline=col, width=4)
        d.line([W * 0.4, cy, W * 0.56, cy], fill=GOLD2, width=8)
        d.polygon([(W * 0.62, cy), (W * 0.56, cy - 20), (W * 0.56, cy + 20)], fill=GOLD2)
    elif kind == "plus":          # the slider's plus button, drawn large
        cx, cy, r = W * 0.5, H * 0.46, H * 0.3
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD2)
        d.rectangle([cx - r * 0.55, cy - r * 0.12, cx + r * 0.55, cy + r * 0.12], fill=BG + (255,))
        d.rectangle([cx - r * 0.12, cy - r * 0.55, cx + r * 0.12, cy + r * 0.55], fill=BG + (255,))
        d.line([W * 0.2, H * 0.9, W * 0.8, H * 0.9], fill=WHITE, width=6)          # the slider it sits on
    elif kind == "sametype":      # two spools of the same material: the pair that sticks
        r, cy = H * 0.26, H * 0.4
        for cx, col in ((W * 0.26, WHITE), (W * 0.74, GOLD2)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=lw)
            d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], outline=col, width=4)
            d.text((cx, H * 0.86), "PLA", font=BOLD(int(H * 0.14)), fill=col, anchor="mm")
        d.line([W * 0.44, cy, W * 0.56, cy], fill=GOLD2, width=8)
        d.line([W * 0.5, cy - H * 0.07, W * 0.5, cy + H * 0.07], fill=GOLD2, width=8)
    elif kind.startswith("bar:"):    # "bar:38 min:1.0:0.08 mm layers" = a figure, a bar filled to 1.0, a line under
        _, label, level, under = kind.split(":")
        fs = int(H * 0.34)
        while fs > 20 and d.textlength(label, font=HEAD(fs)) > W * 0.86:
            fs -= 4
        d.text((W * 0.5, H * 0.24), label, font=HEAD(fs), fill=GOLD2, anchor="mm")
        x0, x1, y0, y1 = W * 0.08, W * 0.92, H * 0.5, H * 0.68
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, outline=WHITE, width=4)
        d.rounded_rectangle([x0 + 8, y0 + 8, x0 + 8 + (x1 - x0 - 16) * max(float(level), 0.04), y1 - 8], radius=8, fill=GOLD2)
        d.text((W * 0.5, H * 0.86), under, font=BOLD(int(H * 0.12)), fill=WHITE, anchor="mm")
    elif kind == "spans":         # six bridges of growing length, posts at both ends
        for i, frac in enumerate((1, 2, 3, 4, 5, 6)):
            y = H * (0.12 + 0.145 * i)
            x0, x1 = W * 0.1, W * (0.1 + 0.13 * frac + 0.02)
            d.rectangle([x0, y, x1, y + H * 0.045], fill=GOLD2)
            for px in (x0, x1 - W * 0.03):
                d.rectangle([px, y, px + W * 0.03, y + H * 0.1], fill=LAYER + (255,))
    elif kind.startswith("bridge:"):  # one bridge on two posts: "plain", "nosupport", "underside", "strings"
        mode = kind.split(":")[1]
        base, top, x0, x1, pw = H * 0.86, H * 0.28, W * 0.14, W * 0.86, W * 0.1
        d.line([W * 0.06, base, W * 0.94, base], fill=WHITE, width=4)
        for px in (x0, x1 - pw):
            d.rectangle([px, top, px + pw, base - 3], fill=LAYER + (255,))
        d.rectangle([x0, top, x1, top + H * 0.11], fill=GOLD2)
        gx0, gx1, under = x0 + pw, x1 - pw, top + H * 0.11
        if mode == "nosupport":   # the support that isn't there, drawn dashed and struck out
            sx0, sx1 = W * 0.42, W * 0.58
            for yy in range(int(under) + 12, int(base) - 8, 26):
                d.line([sx0, yy, sx0, min(yy + 14, base)], fill=WHITE, width=4)
                d.line([sx1, yy, sx1, min(yy + 14, base)], fill=WHITE, width=4)
            d.line([W * 0.36, under + 10, W * 0.64, base - 10], fill=(200, 70, 60), width=8)
        elif mode == "underside":  # an arrow pointing up at the face that gets read
            cx = W * 0.5
            d.line([cx, base - 16, cx, under + 40], fill=WHITE, width=6)
            d.polygon([(cx, under + 10), (cx - 22, under + 44), (cx + 22, under + 44)], fill=WHITE)
            d.line([gx0 + 10, under + 4, gx1 - 10, under + 4], fill=WHITE, width=5)
        elif mode == "strings":    # loose strands hanging under the span
            for k in range(7):
                sx = gx0 + (gx1 - gx0) * (k + 0.5) / 7
                d.line([sx, under, sx + (8 if k % 2 else -8), under + H * (0.07 + 0.03 * (k % 3))], fill=GOLD2, width=3)
    elif kind.startswith("fuzz:"):   # "fuzz:0.6" = a smooth wall line beside one jittered by that much
        amp = float(kind.split(":")[1]) * W * 0.06
        y0, y1 = H * 0.1, H * 0.78
        d.line([W * 0.3, y0, W * 0.3, y1], fill=WHITE, width=6)
        pts, n = [], 26
        for k in range(n + 1):
            pts.append((W * 0.68 + (amp if k % 2 else -amp) * (0.55 + 0.45 * ((k * 7) % 5) / 4), y0 + (y1 - y0) * k / n))
        d.line(pts, fill=GOLD2, width=6, joint="curve")
        fs = int(H * 0.12)
        d.text((W * 0.3, H * 0.9), "off", font=BOLD(fs), fill=WHITE, anchor="mm")
        d.text((W * 0.68, H * 0.9), "on", font=BOLD(fs), fill=GOLD2, anchor="mm")
    elif kind == "cupsection":    # a cup cut in half: rough outside, smooth inside
        x0, x1, y0, y1, wall = W * 0.22, W * 0.78, H * 0.12, H * 0.88, W * 0.07
        d.rectangle([x0, y0, x0 + wall, y1], fill=LAYER + (255,))
        d.rectangle([x1 - wall, y0, x1, y1], fill=LAYER + (255,))
        d.rectangle([x0, y1 - wall, x1, y1], fill=LAYER + (255,))
        for xo, sgn in ((x0, -1), (x1, 1)):
            pts = [(xo + sgn * (10 if k % 2 else 0), y0 + (y1 - y0) * k / 24) for k in range(25)]
            d.line(pts, fill=GOLD2, width=6, joint="curve")
        d.line([x0 + wall, y0, x0 + wall, y1 - wall], fill=WHITE, width=5)
        d.line([x1 - wall, y0, x1 - wall, y1 - wall], fill=WHITE, width=5)
    elif kind.startswith("infill:"):  # a block seen from above with its infill drawn: "grid" or "lightning"
        mode = kind.split(":")[1]
        s = min(W, H) * 0.78
        x0, y0 = (W - s) / 2, (H - s) / 2
        if mode == "grid":
            for k in range(1, 6):
                d.line([x0 + s * k / 6, y0, x0 + s * k / 6, y0 + s], fill=GOLD2, width=4)
                d.line([x0, y0 + s * k / 6, x0 + s, y0 + s * k / 6], fill=GOLD2, width=4)
        else:                     # a few branches that only reach toward the top skin
            for bx, by, ex, ey in ((0.5, 0.95, 0.5, 0.5), (0.5, 0.5, 0.25, 0.2), (0.5, 0.5, 0.75, 0.22),
                                   (0.5, 0.7, 0.8, 0.55), (0.25, 0.2, 0.12, 0.08), (0.75, 0.22, 0.9, 0.08)):
                d.line([x0 + s * bx, y0 + s * by, x0 + s * ex, y0 + s * ey], fill=GOLD2, width=5)
        d.rectangle([x0, y0, x0 + s, y0 + s], outline=WHITE, width=lw)
    return im.resize((w, h), Image.LANCZOS)


# ---------- the card ----------

def card(spec, size, show=None, t_in=None):
    """The post. `show` = how many tips are visible (all when None); `t_in` = 0..1,
    how far the newest tip has slid in (for the reel)."""
    W, H = size
    tall = H / W > 1.5
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    if GRID:
        for gx in range(0, W + 1, 45):
            d.line([gx, 0, gx, H], fill=GRID, width=1 if gx % 180 else 2)
        for gy in range(0, H + 1, 45):
            d.line([0, gy, W, gy], fill=GRID, width=1 if gy % 180 else 2)
    # a faint gold glow behind the headline, the one bit of atmosphere
    glow = im.copy()
    ImageDraw.Draw(glow).ellipse([W * 0.1, -H * 0.12, W * 0.9, H * 0.28], fill=GLOW)
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(120)), 0.9)
    d = ImageDraw.Draw(im)
    # the reel keeps everything between y 225 and 1440: TikTok/Reels put their top
    # bar above that and the caption and buttons in the bottom quarter below it
    top = 225 if tall else 40
    lg = logo(66)
    im.paste(lg, ((W - lg.width) // 2, top), lg)
    y = top + 80
    for line, col in spec["headline"]:
        f = HEAD(118 if not tall else 122)
        d.text((W / 2, y), line, font=f, fill=GOLD2 if col == "gold" else WHITE, anchor="mt")
        y += f.size * 0.86
    d.text((W / 2, y + 8), spec["sub"], font=BODY(34), fill=WHITE, anchor="mt")
    y += 76
    tips = spec["tips"]
    n = len(tips) if show is None else show
    # three columns of two: number and title, the picture, then the line of text.
    # (Two columns left no room for the pictures, and they were dropped.)
    cols = 3
    rows = math.ceil(len(tips) / cols)
    gx, gap = 36, 16
    cw = (W - 2 * gx - gap * (cols - 1)) / cols
    bottom = H - (630 if tall else 170)
    ch = (bottom - y - gap * (rows - 1)) / rows
    for i, t in enumerate(tips[:n]):
        c, r = i % cols, i // cols
        x0, y0 = gx + c * (cw + gap), y + r * (ch + gap)
        dy, alpha = 0, 255
        if t_in is not None and i == n - 1:
            ease = 1 - (1 - t_in) ** 3
            dy, alpha = (1 - ease) * 60, int(255 * ease)
        tile = Image.new("RGBA", (int(cw), int(ch)), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=20, fill=PANEL + (255,), outline=LINE + (255,), width=2)
        td.text((18, 10), f"{i + 1:02d}", font=HEAD(78), fill=GOLD2)
        tf = TITLE(27 if not tall else 30)
        lines = wrap(td, t["title"].upper(), tf, cw - 110)
        ty = 18 if len(lines) > 1 else 34
        for ln in lines:
            td.text((92, ty), ln, font=tf, fill=WHITE)
            ty += tf.size + 6
        bf = BODY(20 if not tall else 21)
        body = wrap(td, t["text"], bf, cw - 36)
        lh = bf.size + 7
        by = ch - 16 - lh * len(body)
        for k2, ln in enumerate(body):
            td.text((18, by + k2 * lh), ln, font=bf, fill=SOFT)
        top_pic = 100
        dh = int(by - top_pic - 10)
        if dh > 60:
            dg = diagram(t["picture"], int(cw - 40), dh)
            tile.alpha_composite(dg, (20, top_pic))
        if alpha < 255:
            tile.putalpha(tile.getchannel("A").point(lambda v: v * alpha // 255))
        im.paste(tile, (int(x0), int(y0 + dy)), tile)
    # call to action and source
    cy = bottom + (20 if tall else 22)
    d.rounded_rectangle([gx, cy, W - gx, cy + 84], radius=18, fill=GOLD)
    d.text((W / 2, cy + 44), spec["cta"], font=HEAD(58), fill=BG, anchor="mm")
    sf = BODY(21)
    for k2, ln in enumerate(wrap(d, spec["source"], sf, W - 2 * gx)):
        d.text((W / 2, cy + (96 if tall else 102) + k2 * 28), ln, font=sf, fill=SOFT, anchor="mt")
    return im


def add_bed(silent, bed, out):
    """Lay a music bed under a silent reel: looped to length, faded out over the last
    second, and set to -16 LUFS (the video standard's level). The picture is copied."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(silent)], capture_output=True, text=True, check=True).stdout)
    af = f"afade=t=in:d=0.3,afade=t=out:st={dur - 1.0:.2f}:d=1.0,loudnorm=I=-16:TP=-2:LRA=11"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-stream_loop", "-1", "-i", str(bed),
                    "-map", "0:v", "-map", "1:a", "-t", f"{dur:.3f}", "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(out)], check=True)


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    apply_theme(spec.get("theme"))
    name = spec_path.stem
    card(spec, (1080, 1350)).save(HERE / f"{name}_post.png")
    # the reel: headline alone, then each tip slides in and stays long enough to
    # read (2.2 s each; 0.9 s was too quick), then a hold on the whole card.
    # Frames that don't move are rendered once and copied.
    fps, per, slide, hold0, hold1 = 30, 2.2, 0.45, 1.2, 3.5
    n = len(spec["tips"])
    with tempfile.TemporaryDirectory() as td:
        frames = []
        frames += [card(spec, (1080, 1920), show=0)] * int(hold0 * fps)
        for i in range(1, n + 1):
            moving = int(slide * fps)
            frames += [card(spec, (1080, 1920), show=i, t_in=j / moving) for j in range(moving)]
            still = card(spec, (1080, 1920), show=i, t_in=1.0)
            frames += [still] * (int(per * fps) - moving)
        frames += [card(spec, (1080, 1920))] * int(hold1 * fps)
        for k, im in enumerate(frames):
            im.save(f"{td}/f{k:04d}.png", compress_level=1)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", f"{td}/f%04d.png",
                        "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "18",
                        "-movflags", "+faststart", "-an", str(HERE / f"{name}_reel.mp4")], check=True)
    if spec.get("bed"):
        add_bed(HERE / f"{name}_reel.mp4", ROOT / spec["bed"], HERE / f"{name}_reel_music.mp4")
    print("wrote", HERE / f"{name}_post.png", "and", HERE / f"{name}_reel.mp4")


if __name__ == "__main__":
    main()
