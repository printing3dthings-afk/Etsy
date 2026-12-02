#!/usr/bin/env python3
"""One-page buyer how-tos for the two live name-ornament customizers (2026-12-02).

    python3 build_name_guides.py      # writes <design>/guide/<Name>_HowTo.pdf and a PNG preview

Greg's brief (Dec 1, item 3): buyers personalise these themselves, with no per-order work.
Both are public on @P3DT with the MakerWorld customizer live: Snow Globe 3682245, Name Ring
3659967 (makerworld-uploads.md on main). The domed Name Ornament is NOT here: Scott replaced it
with these two on Nov 18 after its inlaid name printed lumpy on the curve.

Every number is from the design's FACTS.md / *_PRINTING.md / pmm .scad. The Globe's picture is
Scott's photo (REAL); the Ring isn't printed yet, so its picture is a render, tagged RENDER.
"""
from pathlib import Path

from PIL import Image, ImageOps
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
ORN = HERE.parent
ROOT = HERE.parents[2]

pdfmetrics.registerFont(TTFont("Head", str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("Body", str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyB", italic="Body", boldItalic="BodyB")

INK, MUTED, LINE, PANEL = HexColor("#241E22"), HexColor("#62585E"), HexColor("#E4DCDD"), HexColor("#F7F2F0")
RED = HexColor("#A8232F")     # a shade deeper than the print's #C62F3A, so it reads as text on white
W, H = letter
M = 40

BODY = ParagraphStyle("b", fontName="Body", fontSize=9.6, leading=13.2, textColor=INK)
SMALL = ParagraphStyle("s", parent=BODY, fontSize=8.2, leading=11, textColor=MUTED)

GUIDES = {
    "name_globe": dict(
        title="Snow Globe Name Ornament",
        sub="Personalise it yourself on MakerWorld, then print it flat. No supports.",
        url="makerworld.com/en/models/3682245",
        image=ORN / "name_globe/real/photos/01_front_jesse_2026.jpg", tag="REAL",
        caption="Our print, \"JESSEE 2026\", in black, lavender and gold.",
        steps=[
            "<b>Open the customizer.</b> Go to the model page (link below) and press <b>Customize</b>.",
            "<b>Type the name.</b> Up to about 11 letters. It sizes itself to fit the base: "
            "as large as fits 46 mm, at most 11 mm tall.",
            "<b>Type the year,</b> or leave it empty for none.",
            "<b>Pick three colours.</b> <b>Frame:</b> the rim, the loop and the base. "
            "<b>Glass:</b> the disc behind the scene (a dark colour makes the snow stand out). "
            "<b>Snow:</b> the village scene, the name and the year.",
            "<b>Check the preview,</b> then download the 3MF or send it to your printer.",
            "<b>Print it flat,</b> back on the plate, as it comes. Supports off, 0.2 mm layers. "
            "The colours change by height, so a printer with an AMS does it on its own.",
            "<b>Hang it</b> from the 4.4 mm loop with a hook or ribbon.",
        ],
        facts=[("Size", "62 × 93 × 3.2 mm with the loop"),
               ("Colours", "3: frame, glass, snow"),
               ("Our slice", "1 h 4 m, 17.1 g. Bambu P1S, 0.4 nozzle, PLA, 0.20 mm, 3 walls, 15% infill"),
               ("On the back", "our OBC mark, engraved")],
        note="Times and grams are from our own Bambu Studio slice at the settings shown; yours will vary "
             "with your printer and settings. The glass prints as an opaque disc; a translucent filament "
             "is your choice, and one we haven't tested.",
    ),
    "name_ring": dict(
        title="Openwork Name Ornament",
        sub="Personalise it yourself on MakerWorld, then print it flat. No supports.",
        url="makerworld.com/en/models/3659967",
        image=ORN / "name_ring/images/name_ring_colour_top.png", tag="RENDER",
        caption="Design-review render of the file, \"Olivia 2026\". Not a photo.",
        steps=[
            "<b>Open the customizer.</b> Go to the model page (link below) and press <b>Customize</b>.",
            "<b>Type the name.</b> Up to about 11 letters. It sizes itself to fit: "
            "as large as fits 60 mm, at most 15 mm tall.",
            "<b>Type the year,</b> or leave it empty for none.",
            "<b>Pick two colours.</b> <b>Frame:</b> the ring, the name's outline, and the boughs and holly "
            "underneath. <b>Accent:</b> the name, the year, and the tops of the star, boughs and holly.",
            "<b>Check the preview,</b> then download the 3MF or send it to your printer.",
            "<b>Print it flat,</b> back on the plate, as it comes. Supports off, 0.2 mm layers. "
            "The colours change by height, so a printer with an AMS does it on its own. "
            "In one colour, the name still reads: it's raised 0.8 mm.",
            "<b>Hang it</b> from the 4.4 mm loop. It's open, so the tree's lights show through.",
        ],
        facts=[("Size", "80 × 88 × 3.2 mm with the loop"),
               ("Colours", "2: frame, accent"),
               ("Our slice", "47 m, 11.8 g. Bambu P1S, 0.4 nozzle, PLA, 0.20 mm, 3 walls, 15% infill"),
               ("On the back", "our OBC mark, engraved")],
        note="Times and grams are from our own Bambu Studio slice at the settings shown; yours will vary "
             "with your printer and settings.",
    ),
}


def _chip(c, x, y, text):
    c.setFont("BodyB", 8)
    w = c.stringWidth(text, "BodyB", 8) + 12
    c.setFillColor(INK)
    c.roundRect(x, y, w, 15, 3, fill=1, stroke=0)
    c.setFillColor(white)
    c.drawString(x + 6, y + 4.4, text)


def build(key, g):
    out_dir = ORN / key / "guide"
    out_dir.mkdir(exist_ok=True)
    pdf = out_dir / f"{g['title'].replace(' ', '_')}_HowTo.pdf"
    c = canvas.Canvas(str(pdf), pagesize=letter)
    c.setTitle(f"{g['title']}: how to personalise and print")
    c.setAuthor("OnBrandCraftz")

    # header
    c.setFillColor(RED)
    c.rect(0, H - 8, W, 8, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Head", 25)
    c.drawString(M, H - 58, g["title"])
    c.setFont("Body", 10.5)
    c.setFillColor(MUTED)
    c.drawString(M, H - 77, g["sub"])

    # picture, left column
    img_w = 232
    im = ImageOps.exif_transpose(Image.open(g["image"])).convert("RGB")
    s = img_w / im.width
    img_h = min(im.height * s, 310)
    im = ImageOps.fit(im, (int(img_w * 3), int(img_h * 3)), centering=(0.5, 0.5))
    top = H - 100
    c.drawImage(ImageReader(im), M, top - img_h, img_w, img_h)
    _chip(c, M + 8, top - 24, g["tag"])
    p = Paragraph(g["caption"], SMALL)
    _, ph = p.wrap(img_w, 100)
    p.drawOn(c, M, top - img_h - 6 - ph)

    # facts panel under the picture
    fy = top - img_h - 24 - ph
    rows = [Paragraph(f"<b>{k}</b><br/>{v}", BODY) for k, v in g["facts"]]
    hs = [r.wrap(img_w - 20, 200)[1] for r in rows]
    panel_h = sum(hs) + 8 * (len(rows) - 1) + 22
    c.setFillColor(PANEL)
    c.roundRect(M, fy - panel_h, img_w, panel_h, 6, fill=1, stroke=0)
    y = fy - 11
    for r, h in zip(rows, hs):
        r.drawOn(c, M + 10, y - h)
        y -= h + 8

    # steps, right column
    x2 = M + img_w + 26
    col = W - M - x2
    c.setFillColor(INK)
    c.setFont("Head", 15)
    c.drawString(x2, top - 14, "Make it yours")
    y = top - 30
    for i, st in enumerate(g["steps"], 1):
        p = Paragraph(st, BODY)
        _, ph = p.wrap(col - 30, 300)
        c.setFillColor(RED)
        c.circle(x2 + 9, y - 9, 9, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("BodyB", 9.5)
        c.drawCentredString(x2 + 9, y - 12.4, str(i))
        p.drawOn(c, x2 + 28, y - ph)
        y -= max(ph, 20) + 11

    # link + note + footer
    y = min(y, fy - panel_h) - 18
    c.setStrokeColor(LINE)
    c.line(M, y, W - M, y)
    c.setFillColor(INK)
    c.setFont("BodyB", 10.5)
    c.drawString(M, y - 20, "Customize it here: " + g["url"])
    p = Paragraph(g["note"], SMALL)
    _, ph = p.wrap(W - 2 * M, 200)
    p.drawOn(c, M, y - 30 - ph)
    c.setFont("Body", 8.2)
    c.setFillColor(MUTED)
    c.drawString(M, 30, "OnBrandCraftz  ·  more of our designs: payhip.com/OnBrandCraftz")
    c.showPage()
    c.save()
    return pdf


if __name__ == "__main__":
    import subprocess
    for key, g in GUIDES.items():
        pdf = build(key, g)
        png = pdf.with_suffix(".png")
        subprocess.run(["pdftoppm", "-png", "-r", "80", "-singlefile", str(pdf), str(png.with_suffix(""))], check=True)
        print(pdf.relative_to(ROOT), png.relative_to(ROOT))
