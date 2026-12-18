#!/usr/bin/env python3
"""The hinge coupon's test guide, one page (2026-12-02; numbers and pictures redone 2026-12-18 with the
OBC mark). Pictures are design-review renders."""
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
IMG = HERE.parent / "images"
pdfmetrics.registerFont(TTFont("Head", str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("Body", str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", str(ROOT / "assets" / "fonts" / "Poppins-SemiBold.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyB", italic="Body", boldItalic="BodyB")
INK, MUTED, ACC = HexColor("#22252B"), HexColor("#5E6470"), HexColor("#3E6DB5")
W, H = letter
M = 40
BODY = ParagraphStyle("b", fontName="Body", fontSize=9.8, leading=13.6, textColor=INK)
SMALL = ParagraphStyle("s", parent=BODY, fontSize=8.4, leading=11.2, textColor=MUTED)


def para(c, text, x, y, w, style=BODY):
    p = Paragraph(text, style)
    _, h = p.wrap(w, 500)
    p.drawOn(c, x, y - h)
    return y - h


c = canvas.Canvas(str(HERE / "Hinge_Coupon_Guide.pdf"), pagesize=letter)
c.setTitle("Market Stall hinge coupon: how to test it")
c.setFillColor(ACC); c.rect(0, H - 8, W, 8, fill=1, stroke=0)
c.setFillColor(INK); c.setFont("Head", 24); c.drawString(M, H - 56, "Market Stall: hinge test")
c.setFont("Body", 10.5); c.setFillColor(MUTED)
c.drawString(M, H - 74, "Print this before the stall. Every hinge in the stall is this one. 29 min, 8.3 g, PLA, no supports.")
iw = (W - 2 * M - 20) / 3
for i, (deg, cap) in enumerate([(0, "As it prints"), (90, "Folded to 90°"), (180, "Folded flat, 180°")]):
    im = Image.open(IMG / f"hinge_coupon_{deg}deg_RENDER.png").convert("RGB")
    s = min(im.size); im = im.crop(((im.width - s) // 2, int(im.height * 0.18), (im.width + s) // 2, int(im.height * 0.18) + int(s * 0.62)))
    x = M + i * (iw + 10)
    c.drawImage(ImageReader(im), x, H - 110 - iw * 0.62, iw, iw * 0.62)
    c.setFont("BodyB", 9); c.setFillColor(INK); c.drawString(x, H - 124 - iw * 0.62, cap)
c.setFont("Body", 8); c.setFillColor(MUTED)
c.drawString(M, H - 136 - iw * 0.62, "Design-review renders of the real exported parts, not photos.")
y = H - 160 - iw * 0.62
c.setFont("Head", 15); c.setFillColor(INK); c.drawString(M, y, "What's on the plate"); y -= 8
y = para(c, "Three hinges, side by side, each a pair of panels already joined. The <b>dots</b> on the "
         "panel with the two ears say which gap it is: <b>1 dot 0.35 mm</b> (tightest), <b>2 dots 0.45</b> "
         "(the gap from the Fold Stand's hinge you tested), <b>3 dots 0.55</b> (loosest). The other panel of each pair "
         "carries our mark, OBC, raised on its top.", M, y, W - 2 * M) - 14
c.setFont("Head", 15); c.drawString(M, y, "How to test"); y -= 8
steps = ["Let the plate cool, then take the coupon off. Each pair comes off as one piece.",
         "Hold the dotted panel flat. Lift the other panel up to stand at 90°, then on over until it lies flat on top (180°). "
         "Back again. The first turn may be stiff; work it a few times.",
         "Try to pull the panels apart sideways and away from each other. They shouldn't come apart.",
         "Stand each one at 90° on the table and give the top a light nudge."]
for i, st in enumerate(steps, 1):
    y = para(c, f"<b>{i}.</b> {st}", M, y, W - 2 * M) - 6
y -= 8
c.setFont("Head", 15); c.drawString(M, y, "Tell me"); y -= 8
for st in ["Which one (1, 2 or 3 dots) feels best: turns freely, with the least wobble.",
           "Any that is stuck, came apart, or printed rough under the round knuckles.",
           "A photo of the three, one of them standing at 90°."]:
    y = para(c, "• " + st, M, y, W - 2 * M) - 4
para(c, "The full stall uses the gap you pick. Nothing else is built until then.", M, y - 10, W - 2 * M, SMALL)
c.setFont("Body", 8); c.setFillColor(MUTED); c.drawString(M, 30, "OnBrandCraftz · Fold-Flat Market Stall · hinge coupon v2 (OBC mark added, Dec 18)")
c.showPage(); c.save()
