#!/usr/bin/env python3
"""OnBrandCraftz business card, v2: two halves glued together (Dec 11 2026).

Scott's test print of the one-piece card: the small words were mushy and the
back (top surface) was rough. So each face now prints FACE DOWN on the plate
in its own 0.8 mm half, and the two halves are glued back to back (1.6 mm).

Colours are geometry only. Each half is two parts that run the full 0.8 mm:
  *_dark  : the dark colour (black today, navy later)
  *_light : the light colour (gold today, white later)
Both parts go full thickness, so the light colour never sits on top of the
dark one (no show-through) and the card edge is one clean colour.

Alignment: 3 pins on the glue side of the back half drop into 3 holes in the
glue side of the front half. Uneven layout, so the halves only fit one way.
Pins and holes are on the top surface, so no supports.

Print orientation in the STLs: face on z=0, glue side up. The artwork looks
mirrored from above in the slicer; it reads right once printed and flipped.

  python3 build_card_halves.py --url https://onbrandcraftz.com/card --out DIR
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, "/mnt/project-files/model_pipeline/tools")
from print_shapes import text_section, fit, thin_report, save_stl  # noqa: E402
from manifold3d import CrossSection, JoinType, Manifold, OpType  # noqa: E402
import qrcode  # noqa: E402

W, H, R = 89.0, 51.0, 3.0           # card size, corner radius (mm)
HALF = 0.8                           # each half: 4 layers at 0.2 mm
INLAY = 0.6                          # face inlay: 3 layers
LOGO_FONT = "Montserrat-Bold.ttf"    # base for the striped OBC mark
TEXT_FONT = "ArchivoBlack-Regular.ttf"  # heavy strokes: 0.8 mm+ at 3.4 mm caps
SMALL_CAP = 3.6                      # cap height of every small line (mm)
QR_SIZE = 36.0
PANEL_INSET = 2.0
STRIPE = 0.8                         # dark lines through the logo (was 0.7)
PIN_D, PIN_H = 2.4, 0.4              # pins on the back half's glue side
HOLE_D, HOLE_H = 2.9, 0.4            # holes in the front half's glue side
# pin centres in the card frame (x as seen looking at the BACK face, origin centre)
PINS = [(-38.5, -19.5), (-38.5, 19.5), (38.5, -19.5)]


def rrect(w, h, r):
    return CrossSection.square((w - 2 * r, h - 2 * r), center=True).offset(r, JoinType.Round, quality=96)


def circle(d):
    return CrossSection.circle(d / 2, 64)


def obc_mark(width=58.0):
    cs = text_section("OBC", LOGO_FONT, cap=20.0, tracking=0.02)
    cs = cs.scale((1.12, 1.0)).offset(0.35, JoinType.Round)
    cs = fit(cs, width=width)
    x0, y0, x1, y1 = cs.bounds()
    pitch = 2.6
    y = y0 + pitch - STRIPE / 2
    while y + STRIPE < y1 - 0.8:
        cs = cs - CrossSection.square((x1 - x0 + 2, STRIPE)).translate((x0 - 1, y))
        y += pitch
    return cs


def qr_section(url, size=QR_SIZE):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=1)
    q.add_data(url)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    p = min(size / n, (H - 2 * PANEL_INSET) / (n + 9))
    sq = [CrossSection.square((p + 0.002, p + 0.002)).translate((c * p, (n - 1 - r) * p))
          for r, row in enumerate(m) for c, v in enumerate(row) if v]
    cs = CrossSection.batch_boolean(sq, OpType.Add).translate((-n * p / 2, -n * p / 2))
    return cs, q.version, n, p


def small(text, cap=SMALL_CAP, tracking=0.06):
    cs = text_section(text, TEXT_FONT, cap=cap, tracking=tracking)
    return fit(cs)  # centre only, no scaling


def stroke_check(cs, min_stroke=0.8):
    """Every glyph piece must survive an erosion of min_stroke/2: a piece that
    vanishes has a stroke thinner than min_stroke."""
    pieces = cs.decompose()
    gone = sum(1 for p in pieces if p.offset(-min_stroke / 2 + 0.01, JoinType.Round).area() <= 1e-6)
    return {"pieces": len(pieces), "pieces_thinner_than_mm": gone, "min_stroke_mm": min_stroke,
            "lost_pct_at_0.8_line": thin_report(cs, min_stroke)["thin_area_pct"],
            "lost_pct_at_0.42_line": thin_report(cs)["thin_area_pct"]}


def layout(url):
    card = rrect(W, H, R)

    # front face artwork, card frame (mirrored, because the card frame is the back's view)
    mark = obc_mark().translate((0, 4.0))
    name = small("ONBRANDCRAFTZ", cap=SMALL_CAP, tracking=0.12).translate((0, -15.0))
    front_light = (mark + name).mirror((1, 0))

    # back face
    panel = rrect(W - 2 * PANEL_INSET, H - 2 * PANEL_INSET, R - 1.0)
    qr, ver, n, mod = qr_section(url)
    qs = n * mod
    qx = -W / 2 + PANEL_INSET + 4.5 * mod + qs / 2
    qr = qr.translate((qx, 0))
    tx = (qx + qs / 2 + W / 2 - PANEL_INSET) / 2
    lines = [small("SCAN TO").translate((tx, 12.2)),
             fit(text_section("SHOP", TEXT_FONT, cap=7.0, tracking=0.04)).translate((tx, 4.2)),
             small("ALL OUR").translate((tx, -4.6)),
             small("LINKS").translate((tx, -11.4))]
    text = CrossSection.batch_boolean(lines, OpType.Add)
    back_dark = (card - panel) + qr + text
    back_light = card - back_dark
    return dict(card=card, front_light=front_light, front_dark=card - front_light, back_dark=back_dark,
                back_light=back_light, qr=qr, text=text, panel=panel, mark=mark, name=name,
                ver=ver, n=n, mod=mod, lines=lines)


def build(url, out: Path):
    """Multicolour, for the P1S + AMS. Each half: the face artwork is a flush
    inlay INLAY deep (3 layers), and one WHITE backing layer behind it, so the
    last layer is a single colour (fewer filament swaps) and white is never
    printed thin over navy (no show-through).
      slot 1 navy  : front background, back border, QR modules, back text
      slot 2 white : OBC logo, back panel, backing layer, back pins
      slot 3 gray  : ONBRANDCRAFTZ on the front
    """
    out.mkdir(parents=True, exist_ok=True)
    L = layout(url)
    card = L["card"]
    pins = CrossSection.batch_boolean([circle(PIN_D).translate(p) for p in PINS], OpType.Add)
    holes = CrossSection.batch_boolean([circle(HOLE_D).translate(p) for p in PINS], OpType.Add)
    hole_cut = holes.extrude(HOLE_H + 0.01).translate((0, 0, HALF - HOLE_H))
    backing = card.extrude(HALF - INLAY).translate((0, 0, INLAY))

    # FRONT: face on the bed (z=0). Card frame is the back's view, so the art is mirrored.
    name = L["name"].mirror((1, 0))
    logo = L["mark"].mirror((1, 0))
    front = {
        "navy": (card - logo - name).extrude(INLAY) - hole_cut,
        "white": (logo.extrude(INLAY) + backing) - hole_cut,
        "gray": name.extrude(INLAY) - hole_cut,
    }
    # BACK: face on the bed too, so the back artwork is mirrored the same way.
    bnavy = L["back_dark"].mirror((1, 0))
    bwhite = L["back_light"].mirror((1, 0))
    pin_solid = pins.mirror((1, 0)).extrude(PIN_H).translate((0, 0, HALF))
    back = {
        "navy": bnavy.extrude(INLAY),
        "white": bwhite.extrude(INLAY) + backing + pin_solid,
    }
    files = {}
    for half, parts in (("front", front), ("back", back)):
        for col, m in parts.items():
            f = f"{half}_{col}.stl"
            save_stl(m, str(out / f))
            files[f] = m

    qx0, qy0, qx1, qy1 = L["qr"].bounds()
    px0, py0, px1, py1 = L["panel"].bounds()
    tx0 = L["text"].bounds()[0]
    quiet = min(qx0 - px0, qy0 - py0, py1 - qy1, tx0 - qx1) / L["mod"]
    checks = {
        "url": url, "qr_version": L["ver"], "qr_modules": L["n"], "module_mm": round(L["mod"], 3),
        "quiet_zone_modules_min": round(quiet, 2),
        "small_text_cap_mm": SMALL_CAP, "text_font": TEXT_FONT,
        "back_text_strokes": stroke_check(L["text"]),
        "front_name_strokes": stroke_check(L["name"]),
        "front_logo_white": thin_report(L["mark"]), "front_navy_gaps": thin_report(card - L["mark"] - L["name"]),
        "back_navy": thin_report(L["back_dark"]), "back_white": thin_report(L["back_light"]),
        "inlay_mm": INLAY, "half_mm": HALF, "card_mm": [W, H, 2 * HALF],
        "pins": {"pin_d": PIN_D, "pin_h": PIN_H, "hole_d": HOLE_D, "hole_h": HOLE_H, "centres_back_view": PINS},
        "volumes_mm3": {k: round(m.volume(), 1) for k, m in files.items()},
    }
    (out / "build_checks.json").write_text(json.dumps(checks, indent=2))
    preview(L, out)
    assembled(front, back, out)
    return checks


def assembled(front, back, out):
    """The glued card in one frame, for renders and the pin-fit check."""
    flip = lambda m: m.rotate((0, 180, 0)).translate((0, 0, 2 * HALF))  # back half, face up
    asm = dict({f"front_{k}": v for k, v in front.items()}, **{f"back_{k}": flip(v) for k, v in back.items()})
    for k, m in asm.items():
        save_stl(m, str(out / f"_assembled_{k}.stl"))
    f_all = sum(front.values(), Manifold())
    b_all = sum((flip(v) for v in back.values()), Manifold())
    clash = (f_all ^ b_all).volume()
    (out / "_fit.json").write_text(json.dumps({"overlap_mm3": round(clash, 4)}))


def _paint(img, cs, colour, tx):
    from PIL import Image, ImageDraw, ImageChops
    m = Image.new("1", img.size, 0)
    for poly in cs.to_polygons():
        tmp = Image.new("1", img.size, 0)
        ImageDraw.Draw(tmp).polygon([tx(x, y) for x, y in poly], fill=1)
        m = ImageChops.logical_xor(m, tmp)
    img.paste(colour, mask=m)


def preview(L, out, ppm=20):
    """Flat pictures of each face as a person sees it, in navy / white / gray."""
    from PIL import Image
    NAVY, WHITE, GRAY = (12, 35, 64), (245, 245, 245), (141, 144, 146)
    tx = lambda x, y: ((W / 2 + 4 + x) * ppm, (H / 2 + 4 - y) * ppm)
    size = (int((W + 8) * ppm), int((H + 8) * ppm))
    img = Image.new("RGB", size, (255, 255, 255))           # front, as seen
    _paint(img, L["card"], NAVY, tx); _paint(img, L["mark"], WHITE, tx); _paint(img, L["name"], GRAY, tx)
    img.save(out / "PREVIEW_front_flat.png")
    img = Image.new("RGB", size, (255, 255, 255))           # back, as seen
    _paint(img, L["card"], NAVY, tx); _paint(img, L["back_light"], WHITE, tx)
    img.save(out / "PREVIEW_back_flat.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    print(json.dumps(build(a.url, Path(a.out)), indent=2))
