#!/usr/bin/env python3
"""QR codes for the shops that sell, Etsy left out (Scott, 2026-12-02).

    python3 make_shop_qr.py     # writes <shop>_qr.png per shop, shops_qr_sheet.png and .pdf

The shops come from docs/SYSTEMS_AND_ACCOUNTS.md on main (Dec 1): Payhip is the only live store;
Patreon sells the memberships. Etsy is down and left out by Scott's ask; Marketplace is off and
TikTok Shop dormant. Each code carries a QR tag (utm_source=qr) so a scan can be told apart from
a social click once GA4 is connected (business/growth/TRACKED_LINKS.md); the page opens the same.
Every code is decoded back after it's drawn, and the script stops if one doesn't read as its URL.
"""
from pathlib import Path

import cv2
import numpy as np
import segno
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HEAD = str(ROOT / "fonts" / "Fredoka-SemiBold.ttf")
BODY = str(ROOT / "assets" / "fonts" / "Poppins-Regular.ttf")
INK, BG = (34, 30, 34), (255, 255, 255)
TAG = "utm_source=qr&utm_medium=print&utm_campaign=shop-qr"

SHOPS = [
    ("payhip", "Payhip Store", "payhip.com/OnBrandCraftz", f"https://payhip.com/OnBrandCraftz?{TAG}"),
    ("patreon", "Patreon", "patreon.com/OnBrandCraftz", f"https://www.patreon.com/OnBrandCraftz?{TAG}"),
]
W = 1200        # each card, px (4 in at 300 dpi)


def decode(img):
    data, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR))
    return data


def card(label, shown, url):
    qr = segno.make(url, error="m")
    qpath = HERE / "_tmp_qr.png"
    qr.save(qpath, scale=1, border=0, dark="#000000", light="#ffffff")
    q = Image.open(qpath).convert("RGB")
    qpath.unlink()
    side = 860 // q.width * q.width                      # whole pixels per module: crisp edges
    q = q.resize((side, side), Image.NEAREST)
    im = Image.new("RGB", (W, 1450), BG)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(HEAD, 120)
    tw = d.textlength(label, font=f)
    d.text(((W - tw) / 2, 70), label, font=f, fill=INK)
    im.paste(q, ((W - side) // 2, 250))                  # the quiet zone is the white round it
    fs = ImageFont.truetype(BODY, 54)
    sw = d.textlength(shown, font=fs)
    d.text(((W - sw) / 2, 250 + side + 50), shown, font=fs, fill=INK)
    got = decode(im)
    if got != url:
        raise SystemExit(f"{label}: the code reads {got!r}, not {url!r}")
    return im


cards = []
for key, label, shown, url in SHOPS:
    im = card(label, shown, url)
    im.save(HERE / f"{key}_qr.png", dpi=(300, 300))
    cards.append(im)
    print(f"{key}_qr.png  reads back as {url}")
sheet = Image.new("RGB", (W * len(cards), cards[0].height), BG)
for i, im in enumerate(cards):
    sheet.paste(im, (i * W, 0))
sheet.save(HERE / "shops_qr_sheet.png", dpi=(300, 300))
sheet.save(HERE / "shops_qr_sheet.pdf", resolution=300)
for key, label, shown, url in SHOPS:
    assert decode(sheet.crop((SHOPS.index((key, label, shown, url)) * W, 0, (SHOPS.index((key, label, shown, url)) + 1) * W, sheet.height))) == url
print("shops_qr_sheet.png / .pdf: both codes read back")
