"""2D layer: backdrops, snowfall, captions, RENDER label, end card (Pillow + numpy)."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")


def font(name, size):
    for d in (FONT_DIR, os.path.join(HERE, "..", "..", "..", "assets", "fonts")):  # box copy, then repo assets/fonts
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)


# ---------------- backdrops ----------------
def make_backdrop(path, w, h, night, seed=7):
    """Out-of-focus cozy room: gradient + warm bokeh string lights + window glow."""
    rnd = random.Random(seed)
    W, H = w // 2, h // 2
    y = np.linspace(0, 1, H)[:, None]
    if night:
        top, bot = np.array([16, 22, 44]), np.array([40, 30, 34])
    else:
        top, bot = np.array([86, 98, 122]), np.array([196, 176, 150])
    base = (top * (1 - y) + bot * y)[:, None, :].repeat(W, 1)
    img = Image.fromarray(base.astype(np.uint8)[:, :, :3].reshape(H, W, 3))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    warm = [(255, 190, 110), (255, 160, 80), (255, 214, 150), (230, 70, 60), (90, 170, 110)]
    # two drooping strands of string lights across the upper part
    for strand in range(3):
        y0 = H * (0.10 + 0.17 * strand) + rnd.uniform(-20, 20)
        sag = rnd.uniform(30, 70)
        for i in range(16):
            x = (i + rnd.uniform(-0.3, 0.3)) / 15 * W * 1.1 - W * 0.05
            yy = y0 + sag * math.sin(math.pi * x / W) + rnd.uniform(-6, 6)
            r = rnd.uniform(10, 26)
            c = rnd.choice(warm[:3] if rnd.random() < 0.8 else warm)
            a = 1.0 if night else 0.55
            d.ellipse([x - r, yy - r, x + r, yy + r], fill=tuple(int(v * a) for v in c))
    # lower soft blobs (far window lights)
    for i in range(10):
        x, yy, r = rnd.uniform(0, W), rnd.uniform(H * 0.55, H * 0.8), rnd.uniform(25, 60)
        c = rnd.choice(warm[:3]); a = 0.35 if night else 0.18
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=tuple(int(v * a) for v in c))
    glow = glow.filter(ImageFilter.GaussianBlur(9))
    halo = glow.filter(ImageFilter.GaussianBlur(40))
    out = np.asarray(img).astype(np.float32) + np.asarray(glow).astype(np.float32) * 0.9 + np.asarray(halo).astype(np.float32) * 0.8
    out = np.clip(out, 0, 255).astype(np.uint8)
    Image.fromarray(out).resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)).save(path)


# ---------------- snow ----------------
class Snow:
    def __init__(self, w, h, n=140, seed=3):
        r = random.Random(seed)
        self.w, self.h = w, h
        self.f = [dict(x=r.uniform(0, w), y=r.uniform(0, h), z=r.uniform(0.25, 1.0), ph=r.uniform(0, 6.28)) for _ in range(n)]

    def draw(self, img, t, amount=1.0):
        if amount <= 0:
            return img
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        sx, sy = img.size[0] / self.w, img.size[1] / self.h
        for f in self.f:
            spd = 60 + 140 * f["z"]
            y = (f["y"] + t * spd) % (self.h + 40) - 20
            x = (f["x"] + 18 * math.sin(t * 0.9 + f["ph"]) * f["z"]) % self.w
            r = (1.2 + 3.6 * f["z"]) * sx
            a = int((70 + 120 * f["z"]) * amount)
            d.ellipse([x * sx - r, y * sy - r, x * sx + r, y * sy + r], fill=(255, 255, 255, a))
        layer = layer.filter(ImageFilter.GaussianBlur(1.1 * sx))
        return Image.alpha_composite(img.convert("RGBA"), layer)


# ---------------- text helpers ----------------
def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def text_block(img, lines, fnt, cy, fill=(255, 255, 255), stroke=(20, 16, 24), alpha=1.0, box=None, rise=0.0, max_w=None, spacing=1.12):
    """Centered multi-line text with soft shadow; optional rounded box behind it."""
    if alpha <= 0:
        return img
    W, H = img.size
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sizes = [d.textbbox((0, 0), ln, font=fnt) for ln in lines]
    lh = int(fnt.size * spacing)
    total = lh * len(lines)
    y = cy - total / 2 + rise
    if box:
        bw = max(b[2] - b[0] for b in sizes) + box["pad"] * 2
        x0 = (W - bw) / 2
        d.rounded_rectangle([x0, y - box["pad"] * 0.6, x0 + bw, y + total + box["pad"] * 0.4], radius=box.get("r", 28), fill=box["fill"])
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    for i, ln in enumerate(lines):
        b = sizes[i]; x = (W - (b[2] - b[0])) / 2 - b[0]
        sd.text((x + 3, y + i * lh + 5), ln, font=fnt, fill=(0, 0, 0, 170))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    layer = Image.alpha_composite(shadow, layer)
    d = ImageDraw.Draw(layer)
    for i, ln in enumerate(lines):
        b = sizes[i]; x = (W - (b[2] - b[0])) / 2 - b[0]
        d.text((x, y + i * lh), ln, font=fnt, fill=fill, stroke_width=max(2, fnt.size // 22), stroke_fill=stroke)
    if alpha < 1:
        a = layer.split()[3].point(lambda v: int(v * alpha))
        layer.putalpha(a)
    return Image.alpha_composite(img.convert("RGBA"), layer)


def pill(img, text, fnt, x, y, fg=(255, 255, 255), bg=(18, 18, 22, 190), anchor="lt", pad=(18, 10)):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    b = d.textbbox((0, 0), text, font=fnt)
    w, h = b[2] - b[0] + pad[0] * 2, b[3] - b[1] + pad[1] * 2
    if anchor == "rt":
        x = x - w
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + pad[0] - b[0], y + pad[1] - b[1]), text, font=fnt, fill=fg)
    return Image.alpha_composite(img.convert("RGBA"), layer)


def wrap(text, fnt, max_w, draw):
    out = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if draw.textbbox((0, 0), t, font=fnt)[2] <= max_w:
                cur = t
            else:
                if cur:
                    out.append(cur)
                cur = wd
        out.append(cur)
    return out
