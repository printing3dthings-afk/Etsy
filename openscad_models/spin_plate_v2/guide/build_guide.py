#!/usr/bin/env python3
"""Spin Plate v2 test coupon: the one-page guide (2026-12-15).

Scott, Nov 10: "Any print that has moving parts or parts that need assembled, create a pdf for it."
Every picture is a Blender render of the real exported coupon parts (../coupon/RENDER_*.png, made
from build_coupon.py's files); every number is from ../budget.py or the slicer check.

    python3 build_guide.py
"""
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
IMG = HERE.parent / "coupon"
OUT = HERE / "Spin_Plate_v2_Coupon_Guide.pdf"

pdfmetrics.registerFont(TTFont("Head", str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("Body", str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyB")

INK, MUTED, LINE, PANEL, ACCENT = (HexColor("#22202B"), HexColor("#615C6E"), HexColor("#DEDAE6"),
                                   HexColor("#F4F2F8"), HexColor("#2F5F8A"))
W, H = letter
M = 42
body = ParagraphStyle("b", fontName="Body", fontSize=9.6, leading=13.4, textColor=INK)
small = ParagraphStyle("s", fontName="Body", fontSize=8.2, leading=11, textColor=MUTED)


def para(c, text, x, y, w, style=body):
    p = Paragraph(text, style)
    _, h = p.wrap(w, 1000)
    p.drawOn(c, x, y - h)
    return y - h


def picture(c, name, x, y, w, crop=None, caption=""):
    im = Image.open(IMG / name).convert("RGB")
    if crop:
        W0, H0 = im.size
        im = im.crop((int(crop[0] * W0), int(crop[1] * H0), int(crop[2] * W0), int(crop[3] * H0)))
    h = w * im.size[1] / im.size[0]
    c.setFillColor(PANEL)
    c.roundRect(x - 4, y - h - 4, w + 8, h + 8, 6, stroke=0, fill=1)
    c.drawImage(ImageReader(im), x, y - h, w, h)
    yy = y - h - 8
    if caption:
        yy = para(c, caption, x, yy, w, small)
    return yy - 16


def heading(c, text, x, y):
    c.setFont("Head", 13)
    c.setFillColor(ACCENT)
    c.drawString(x, y, text)
    return y - 16


c = canvas.Canvas(str(OUT), pagesize=letter)
c.setTitle("Spin Plate v2 test coupon")
c.setFont("Head", 22)
c.setFillColor(INK)
c.drawString(M, H - 58, "Spin Plate v2: test coupon")
y = para(c, "A 51 mm test piece for the Spin Plate remake. It has the real ball race and the real snap ring, "
            "only smaller across. <b>If this spins, the 100 mm plate gets built the same way.</b> "
            "Pictures are design-review renders, not photos.", M, H - 70, W - 2 * M)

colw = (W - 2 * M - 18) / 2
x2 = M + colw + 18
top = y - 16
yl = heading(c, "What prints", M, top)
yl = picture(c, "RENDER_coupon_parts.png", M, yl, colw, crop=(0.16, 0.12, 0.96, 0.92),
             caption="One plate: the base (with the wall), the plate (it prints upside down, so its top is the smooth "
                     "bed face) and three snap rings. 17.2 g, about 29 minutes, no supports, 0.20 mm layers, PLA. "
                     "Times are PrusaSlicer estimates.")
yl = heading(c, "You also need", M, yl)
yl = para(c, "<b>18 BBs, 6 mm.</b> Plastic airsoft BBs (usually 5.95 mm) or 6 mm steel balls both fit.", M, yl + 4, colw)
yl = heading(c, "The three rings", M, yl - 14)
yl = para(c, "They differ only in how snugly they sit in the wall's groove. Count the small nicks on the edge, "
             "opposite the gap:<br/><b>1 nick:</b> the fit the design expects.<br/><b>2 nicks:</b> 0.1 mm snugger."
             "<br/><b>3 nicks:</b> 0.15 mm looser.", M, yl + 4, colw)

yr = heading(c, "How it goes together", x2, top)
yr = picture(c, "RENDER_coupon_cutaway.png", x2, yr, colw, crop=(0.04, 0.33, 0.96, 0.70),
             caption="Cut through the middle: the BBs roll between a V-groove in the base and one under the plate. "
                     "The ring (orange) sits in a groove in the wall, over the plate's edge, without touching it.")
steps = ["Set the base on the table and drop the 18 BBs into its groove.",
         "Lay the plate on the BBs, smooth face up. It should already turn.",
         "Squeeze the 1-nick ring a little smaller, set one end into the wall's groove and work the rest in "
         "with a thumb until it clicks in all the way round.",
         "Turn it upside down and shake it. Nothing should come out.",
         "To take the ring out, hook its end with a pick at the notch in the wall's lip."]
yr = heading(c, "Steps", x2, yr)
for i, s in enumerate(steps, 1):
    yr = para(c, f"<b>{i}.</b> {s}", x2, yr + 2, colw) - 3

yb = min(yl, yr) - 20
c.setStrokeColor(LINE)
c.line(M, yb + 8, W - M, yb + 8)
yb = heading(c, "The test, and what to tell me", M, yb - 8)
tests = ["<b>Spin:</b> flick the plate. Does it keep turning on its own, and for about how many seconds? "
         "(The first Spin Plate turned by hand but would not spin freely.)",
         "<b>Feel:</b> smooth, gritty, or does it catch in one spot?",
         "<b>Load:</b> put about 1 kg on it (a bag of sugar or flour). Does it still spin?",
         "<b>Ring:</b> which ring went in and stayed put: 1, 2 or 3 nicks? Did any feel as if it might snap?",
         "<b>Rub:</b> does the plate scrape the wall or the ring when it turns?",
         "<b>Your BBs:</b> plastic or steel, and the size on the bag."]
for t in tests:
    yb = para(c, "• " + t, M, yb + 2, W - 2 * M) - 2
para(c, "Never printed or tested: every number here is designed, not measured. Design notes: "
        "openscad_models/spin_plate_v2/DESIGN.md. OnBrandCraftz, designed with AI (Claude).", M, 46, W - 2 * M, small)
c.showPage()
c.save()
print("wrote", OUT, OUT.stat().st_size, "bytes")
