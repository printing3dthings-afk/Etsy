#!/usr/bin/env python3
"""The Swan Crown Lantern v2's assembly guide, as a PDF (2026-12-23; v1's guide, with v2's parts).

Scott, 2026-11-10: "Any print that has moving parts or parts that need
assembled, create a pdf for it." Every picture is a Blender render of the
real exported parts (render_guide.py), and every number is the .scad's or
SWAN_CROWN_PRINTING.md's. Layout follows fold_stand/guide.

    python3 render_guide.py && python3 build_guide.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
IMG = HERE / "images"
TMP = HERE.parent / "logs" / "guide"
OUT = HERE / "Swan_Crown_Lantern_Guide.pdf"

pdfmetrics.registerFont(TTFont("Head", str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("Body", str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("BodyI", str(ROOT / "assets" / "fonts" / "Poppins-Italic.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyB", italic="BodyI", boldItalic="BodyB")

INK, MUTED, LINE, PANEL = HexColor("#22202B"), HexColor("#615C6E"), HexColor("#DEDAE6"), HexColor("#F4F2F8")
ACCENT, WARN = HexColor("#B8323F"), HexColor("#B97A12")      # the Valentine red of the model's colour renders
W, H = letter
M = 46
BODY = ParagraphStyle("b", fontName="Body", fontSize=9.8, leading=14, textColor=INK)
SMALL = ParagraphStyle("s", parent=BODY, fontSize=8.4, leading=11.8, textColor=MUTED)
LEDE = ParagraphStyle("l", parent=BODY, fontSize=12, leading=17, textColor=MUTED)


def para(c, text, x, y, w, style=BODY):
    p = Paragraph(text, style)
    _, h = p.wrap(w, 1000)
    p.drawOn(c, x, y - h)
    return h


def toned(name, thr=0.70):
    """A render made readable (thr: how dark a pixel must be to count as a part when
    cropping; step 1 needs it looser, or the crop finds only the grey tea light). The print is one matte white, and the studio backdrop is
    white too, so the raw render is nearly blank (its whole range is about 15 grey levels).
    This takes it to greyscale and stretches that range, with the blacks lifted so the
    shadows stay the greys of a white print. No shape is touched."""
    im = Image.open(IMG / f"{name}.png").convert("L").filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(im).astype(float)
    lo, hi = np.percentile(a, 0.3), np.percentile(a, 99.9)
    b = 0.22 + 0.78 * np.clip((a - lo) / (hi - lo), 0, 1) ** 1.15
    out = TMP / f"{name}_toned.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    # crop to the parts (their shaded pixels), with room round them, so they fill the box
    ys, xs = np.nonzero(b < thr)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    px, py = int(0.10 * (x1 - x0)) + 20, int(0.10 * (y1 - y0)) + 20
    box = (max(0, x0 - px), max(0, y0 - py), min(b.shape[1], x1 + px), min(b.shape[0], y1 + py))
    Image.fromarray((b * 255).astype("uint8")).crop(box).save(out, quality=90)
    return out


def image_in(c, path, x, y, w, h):
    r = ImageReader(str(path))
    iw, ih = r.getSize()
    s = min(w / iw, h / ih)
    dw, dh = iw * s, ih * s
    c.setFillColor(PANEL)
    c.roundRect(x, y, w, h, 8, stroke=0, fill=1)
    c.drawImage(r, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh)


def footer(c, n):
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.line(M, 34, W - M, 34)
    c.setFont("Body", 7.8)
    c.setFillColor(MUTED)
    c.drawString(M, 22, "Swan Crown Lantern  ·  OnBrandCraftz  ·  design-review renders, not photos")
    c.drawRightString(W - M, 22, str(n))


def heading(c, text, y, size=24):
    c.setFillColor(INK)
    c.setFont("Head", size)
    c.drawString(M, y, text)


def step(c, n, text, x, y, w):
    c.setFillColor(ACCENT)
    c.circle(x + 9, y - 8, 9, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("BodyB", 9.4)
    c.drawCentredString(x + 9, y - 11.3, str(n))
    return max(18, para(c, text, x + 28, y - 1, w - 28))


def page1(c):
    heading(c, "Swan Crown Lantern", H - 70, 30)
    para(c, "Three prints, no glue, no tools. This page shows what comes off the plate. "
            "The next page puts it together.", M, H - 84, W - 2 * M, LEDE)
    y = H - 140
    image_in(c, toned("parts"), M, y - 250, W - 2 * M, 250)
    c.setFont("BodyB", 9.6)
    c.setFillColor(INK)
    for x, label in ((M + 78, "crown"), (W / 2 - 4, "drum"), (W - M - 88, "lid")):
        c.drawCentredString(x, y - 266, label)
    y -= 292
    col = (W - 2 * M - 24) / 3
    parts = [
        ("The drum", "The glowing wall, with the pond scene built into its inside and the names on the plinth. "
                     "88 x 89 x 87 mm. Open at both ends."),
        ("The lid", "82 mm across, with six hearts cut through it and a raised boss in the middle. "
                    "The slot in the boss holds the crown."),
        ("The crown", "Two swans whose necks draw a heart, 66 x 52 mm and 4 mm thick. It prints flat on its face. "
                      "The tab under the swans goes into the lid."),
    ]
    for i, (t, body) in enumerate(parts):
        x = M + i * (col + 12)
        c.setFont("BodyB", 10.5)
        c.setFillColor(ACCENT)
        c.drawString(x, y, t)
        para(c, body, x, y - 6, col)
    y -= 96
    heading(c, "Printing it", y, 16)
    rows = [
        ("File", "swan_crown_lantern_v2.3mf: the three parts on one plate"),
        ("Filament", "matte white PLA, one color, on every part"),
        ("Layers", "0.20 mm, 0.4 mm nozzle"),
        ("Supports", "off"),
        ("Plate", "textured PEI"),
        ("Sliced time", "drum about 1 h 26 min, lid 23 min, crown 11 min (each sliced alone)"),
        ("Light", "a battery LED tea light only. Never a flame."),
    ]
    yy = y - 14
    for k, v in rows:
        c.setFont("BodyB", 9.2)
        c.setFillColor(INK)
        c.drawString(M, yy - 10, k)
        para(c, v, M + 92, yy, W - 2 * M - 92)
        yy -= 17
    para(c, "<b>Not test-printed yet.</b> The lantern passed its checks on screen, but nobody has printed it. "
            "The fits on the next page are as designed, not as measured.", M, yy - 10, W - 2 * M,
         ParagraphStyle("w", parent=BODY, textColor=WARN))
    footer(c, 1)


def page2(c):
    heading(c, "Putting it together", H - 70)
    y = H - 96
    bw = (W - 2 * M - 24) / 3
    steps = [
        ("step1", "Switch on the tea light and set it on the table. Lower the drum over it. "
                  "The drum is 78 mm across inside, so any tea light fits. (The grey shape is a stand-in "
                  "for your tea light, not a printed part.)"),
        ("step2", "Lay the lid on the drum's rim, boss up. It drops inside the raised collar, "
                  "with 0.3 mm of room all round, so it should sit loose and level."),
        ("step3", "Stand the crown up and push its tab into the slot in the boss. "
                  "The slot is 0.2 mm bigger than the tab each way: a firm push fit, 5 mm deep."),
    ]
    for i, (img, text) in enumerate(steps):
        x = M + i * (bw + 12)
        image_in(c, toned(img, 0.80 if img == "step1" else 0.70), x, y - 190, bw, 190)
        step(c, i + 1, text, x, y - 202, bw)
    y -= 320
    image_in(c, toned("done"), M, y - 230, 230, 230)
    x = M + 250
    w = W - M - x
    c.setFont("Head", 16)
    c.setFillColor(INK)
    c.drawString(x, y - 14, "Using it")
    h = para(c, "To change or switch off the light, lift the whole lantern straight up by the plinth. "
                "The lid and crown ride along. Unlit, the drum looks plain. Lit in a dim room, the pond scene "
                "shows dark against the glow.", x, y - 24, w)
    yy = y - 24 - h - 18
    c.setFont("Head", 16)
    c.drawString(x, yy, "Test it, and tell us")
    yy -= 10
    for q in ("Does the lid drop into the collar and sit level, or does it bind or rattle?",
              "Does the crown's tab push in by hand and stand straight? Too tight, too loose, or right?",
              "Lit, do the two swans, the heart and the moon show? Is the glow even all round?",
              "Do the names and date read in daylight?",
              "Anything stringy, rough or broken off, and where."):
        yy -= para(c, "•  " + q, x, yy, w) + 4
    para(c, "A phone photo lit and unlit is enough. If a fit is wrong, say which one and which way, "
            "and the next file changes that one number.", x, yy - 6, w, SMALL)
    footer(c, 2)


def main():
    c = canvas.Canvas(str(OUT), pagesize=letter)
    c.setTitle("Swan Crown Lantern: assembly guide")
    c.setAuthor("OnBrandCraftz")
    page1(c)
    c.showPage()
    page2(c)
    c.showPage()
    c.save()
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
