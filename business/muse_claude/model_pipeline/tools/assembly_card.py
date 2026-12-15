#!/usr/bin/env python3
"""Assembly card: one PNG that shows how a multi-piece model goes together (Scott, Dec 15:
"any multi piece you include the visual card on how to put together").

    python3 assembly_card.py SPEC.json OUT.png

SPEC.json:
{
  "title": "Heart Keepsake Box",
  "subtitle": "How to put it together",            (optional)
  "images": [["RENDER_parts.png", "What prints"], ["RENDER_done.png", "Put together"]],   (1 to 3)
  "need": ["18 BBs, 6 mm (not printed)"],          ("Nothing else" if empty)
  "steps": ["Set the base down ...", "..."],
  "notes": ["Battery LED tea light only."],        (optional, shown under the steps)
  "footer": "Images are renders. ..."              (optional; a default render note is used)
}
Images are cropped to the object (the flat background of a render is trimmed) and fitted.
House colours: navy #0C2340, white, Yankees gray #C4CED3. Russo One for headings.
"""
import json, sys, textwrap
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
NAVY, WHITE, GRAY, DGRAY, LIGHT = (12, 35, 64), (255, 255, 255), (196, 206, 211), (89, 101, 110), (240, 243, 245)
W, PAD = 1600, 64


def _font(names, size):
    for n in names:
        for p in [HERE.parent / "assets/fonts" / n, Path("/usr/share/fonts/opentype/inter") / n,
                  Path("/usr/share/fonts/truetype/dejavu") / n]:
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


HEAD = lambda s: _font(["RussoOne-Regular.ttf", "DejaVuSans-Bold.ttf"], s)
BODY = lambda s: _font(["Inter-Regular.otf", "DejaVuSans.ttf"], s)
BOLD = lambda s: _font(["Inter-SemiBold.otf", "Inter-Bold.otf", "DejaVuSans-Bold.ttf"], s)


def crop_object(im, pad=24):
    im = im.convert("RGB")
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if not box:
        return im
    l, t, r, b = box
    return im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def build(spec, out):
    imgs = [(crop_object(Image.open(p)), cap) for p, cap in spec["images"]]
    n = len(imgs)
    gap = 28
    cell_w = (W - 2 * PAD - gap * (n - 1)) // n
    cell_h = 560 if n > 1 else 760
    canvas = Image.new("RGB", (W, 4000), WHITE)
    d = ImageDraw.Draw(canvas)
    # header band
    d.rectangle((0, 0, W, 170), fill=NAVY)
    d.text((PAD, 34), spec["title"], font=HEAD(60), fill=WHITE)
    d.text((PAD, 112), spec.get("subtitle", "How to put it together"), font=BODY(34), fill=GRAY)
    obc = "OBC"
    f = HEAD(54)
    d.text((W - PAD - d.textlength(obc, font=f), 48), obc, font=f, fill=WHITE)
    y = 170 + 40
    # images with step-like labels
    for i, (im, cap) in enumerate(imgs):
        x = PAD + i * (cell_w + gap)
        d.rounded_rectangle((x, y, x + cell_w, y + cell_h), radius=18, fill=LIGHT)
        s = min((cell_w - 24) / im.width, (cell_h - 24) / im.height)
        im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        canvas.paste(im2, (x + (cell_w - im2.width) // 2, y + (cell_h - im2.height) // 2))
        cf = BOLD(30)
        for j, line in enumerate(wrap(d, cap, cf, cell_w)):
            d.text((x, y + cell_h + 14 + j * 38), line, font=cf, fill=NAVY)
    y += cell_h + 14 + 38 * max(len(wrap(d, c, BOLD(30), cell_w)) for _, c in imgs) + 36
    # two columns: need | steps
    lw = 440
    rx = PAD + lw + 48
    rw = W - PAD - rx
    d.text((PAD, y), "You need", font=HEAD(38), fill=NAVY)
    d.text((rx, y), "Steps", font=HEAD(38), fill=NAVY)
    y0 = y + 62
    yl = y0
    need = spec.get("need") or ["Nothing else"]
    for item in need:
        for j, line in enumerate(wrap(d, item, BODY(30), lw - 30)):
            if j == 0:
                d.ellipse((PAD, yl + 13, PAD + 12, yl + 25), fill=NAVY)
            d.text((PAD + 26, yl), line, font=BODY(30), fill=(30, 30, 30))
            yl += 40
        yl += 12
    yr = y0
    for k, step in enumerate(spec["steps"], 1):
        d.ellipse((rx, yr, rx + 48, yr + 48), fill=NAVY)
        t = str(k); f = HEAD(28)
        d.text((rx + 24 - d.textlength(t, font=f) / 2, yr + 6), t, font=f, fill=WHITE)
        for j, line in enumerate(wrap(d, step, BODY(30), rw - 70)):
            d.text((rx + 68, yr + 4 + j * 40), line, font=BODY(30), fill=(30, 30, 30))
        yr += 40 * len(wrap(d, step, BODY(30), rw - 70)) + 22
    for note in spec.get("notes", []):
        lines = wrap(d, note, BOLD(28), rw - 40)
        h = 36 * len(lines) + 28
        d.rounded_rectangle((rx, yr + 4, rx + rw, yr + 4 + h), radius=12, fill=LIGHT)
        for j, line in enumerate(lines):
            d.text((rx + 20, yr + 18 + j * 36), line, font=BOLD(28), fill=NAVY)
        yr += h + 16
    y = max(yl, yr) + 30
    d.line((PAD, y, W - PAD, y), fill=GRAY, width=3)
    foot = spec.get("footer", "Pictures are renders, not photos. OnBrandCraftz, designed with AI (Claude).")
    for j, line in enumerate(wrap(d, foot, BODY(26), W - 2 * PAD)):
        d.text((PAD, y + 18 + j * 34), line, font=BODY(26), fill=DGRAY)
    y += 18 + 34 * len(wrap(d, foot, BODY(26), W - 2 * PAD)) + PAD // 2
    canvas.crop((0, 0, W, max(y, 1200))).save(out, optimize=True)
    return out


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text())
    base = Path(sys.argv[1]).parent
    spec["images"] = [[str((base / p) if not Path(p).is_absolute() else p), c] for p, c in spec["images"]]
    print(build(spec, sys.argv[2]))
