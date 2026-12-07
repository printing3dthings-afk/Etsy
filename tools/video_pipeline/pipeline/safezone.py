"""Safe-zone placement and checks for Shorts (1080x1920).

Captions and hooks must sit in the 15–65% band from the top. The build fails
if any text box enters the top 10% or the bottom 20% (app UI covers those).
"""
from PIL import ImageDraw

HARD_TOP, HARD_BOT = 0.10, 0.80
SAFE_TOP, SAFE_BOT = 0.15, 0.65
HOOK_BAND = (0.15, 0.42)
CAPTION_BAND = (0.48, 0.65)
END_BAND = (0.18, 0.65)
# REAL / RENDER tag: fully inside the 15–65% band, near its top
TAG_Y_FRAC = 0.155


def measure(lines, fnt, spacing=1.12):
    """Return (block_height, line_height) for a centered text block."""
    if not lines:
        return 0, 0
    lh = int(fnt.size * spacing)
    return lh * len(lines), lh


def box_for(cy, block_h, pad=10):
    """Inclusive vertical span, including shadow and stroke padding."""
    return cy - block_h / 2 - pad, cy + block_h / 2 + pad + 8


def cy_in_band(block_h, band, height, pad=10):
    """Vertical center that keeps the padded box inside band. Raises if it cannot."""
    top, bot = band[0] * height, band[1] * height
    need = block_h + 2 * pad + 8
    if need > bot - top + 1:
        raise SystemExit(
            f"safe-zone fail: a text block is {need:.0f}px tall and cannot fit in the "
            f"{band[0]:.0%}–{band[1]:.0%} band of a {height}px frame. Shorten the copy or the type."
        )
    return (top + bot) / 2 if need < (bot - top) * 0.9 else top + need / 2


def assert_safe(name, y0, y1, height):
    """Fail the build if a text box leaves the hard limits (top 10% / bottom 20%).
    Also fail if it leaves the 15–65% caption band, except for the REAL tag which
    may sit at the top edge of that band."""
    if y0 < HARD_TOP * height - 0.5 or y1 > HARD_BOT * height + 0.5:
        raise SystemExit(
            f"safe-zone fail: {name} sits at {y0 / height:.0%}–{y1 / height:.0%} of the frame; "
            "captions must stay between 15% and 65% from the top "
            "(never in the top 10% or the bottom 20%, where app UI covers them)."
        )
    if name != "tag" and (y0 < SAFE_TOP * height - 0.5 or y1 > SAFE_BOT * height + 0.5):
        raise SystemExit(
            f"safe-zone fail: {name} sits at {y0 / height:.0%}–{y1 / height:.0%} of the frame; "
            "captions and hooks must stay in the 15–65% safe zone."
        )


def pill_box(text, fnt, x, y, pad=(18, 10)):
    # Draw is only used for textbbox
    from PIL import Image, ImageDraw as D
    d = D.Draw(Image.new("RGB", (8, 8)))
    b = d.textbbox((0, 0), text, font=fnt)
    w, h = b[2] - b[0] + pad[0] * 2, b[3] - b[1] + pad[1] * 2
    return y, y + h


def fit_font(make_font, text, start, min_size, max_w, band, height, spacing=1.12):
    """Largest type from start down to min_size whose wrapped block fits in band."""
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    last = None
    for size in range(int(start), int(min_size) - 1, -2):
        fnt = make_font(size)
        lines = wrap(text, fnt, max_w, d)
        h, _ = measure(lines, fnt, spacing)
        need = h + 2 * 10 + 8
        last = (fnt, lines, size, need)
        if need <= (band[1] - band[0]) * height + 1:
            return fnt, lines, size
    raise SystemExit(
        f"safe-zone fail: even at {min_size}px, {text!r} needs {last[3] if last else '?'}px "
        f"and cannot fit in the {band[0]:.0%}–{band[1]:.0%} band."
    )


def wrap(text, fnt, max_w, draw):

    out = []
    for para in (text or "").split("\n"):
        words, cur = para.split() or [""], ""
        if not para.split():
            out.append(para)
            continue
        for wd in words:
            t = (cur + " " + wd).strip()
            if draw.textbbox((0, 0), t, font=fnt)[2] <= max_w:
                cur = t
            else:
                if cur:
                    out.append(cur)
                cur = wd
        if cur:
            out.append(cur)
    return out or [""]
