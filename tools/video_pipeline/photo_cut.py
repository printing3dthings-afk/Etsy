#!/usr/bin/env python3
"""Greg's photo-cut builder: REAL photos -> 1080x1920 Short with labels, captions, end card, synthesized music.
No Blender. Usage: python3 photo_cut.py photo_specs/<file>.yaml
House rules: no 'link in bio', American spelling, no flame claims.
Captions and hooks sit in the 15–65% safe zone; the build fails if a text box
enters the top 10% or the bottom 20%. Hooks are large so they read in under 2 s.
"""
import json, os, shutil, subprocess, sys, datetime
import yaml
from PIL import Image, ImageFilter, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"))
import overlay as ov, music, safezone as sz

HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = ["link in bio", "colour", "candle flame", "real flame"]
WHITE_TEST_MARKERS = (
    "white_test", "white-test", "tin_clicker_white",
    "01-photo-assembled-side", "02-photo-lid-and-base",
    "03-photo-switch-mount-underside", "04-photo-tin-top",
)
W, H, FPS = 1080, 1920, 30
HOOK_SIZE, CAP_SIZE, END_TITLE, END_BODY, TAG_SIZE = 118, 60, 88, 54, 40


def check(spec, paths=()):
    t = json.dumps(spec).lower()
    bad = [b for b in BANNED if b in t and "never a real flame" not in t]
    if bad:
        raise SystemExit(f"copy breaks a house rule: {bad}")
    rules = spec.get("rules") or {}
    if rules.get("no_white_test_prints"):
        for p in paths:
            low = p.lower()
            hit = [m for m in WHITE_TEST_MARKERS if m in low]
            if hit:
                raise SystemExit(
                    f"REAL-photo rule: refused white test print {p!r} (matched {hit}). "
                    "Use only colored finished-print photos."
                )


def _crop(img, box):
    w, h = img.size
    l, t, r, b = box
    return img.crop((int(l * w), int(t * h), int(r * w), int(b * h)))


def lerp_box(a, b, t):
    return [x + (y - x) * t for x, y in zip(a, b)]


_BG = {}


def _fill(img):
    key = (id(img), img.size)
    if key not in _BG:
        bg = img.copy()
        s = max(W / bg.width, H / bg.height)
        bg = bg.resize((int(bg.width * s) + 2, int(bg.height * s) + 2)).filter(ImageFilter.GaussianBlur(40))
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
        _BG[key] = Image.blend(bg, Image.new("RGB", (W, H), (12, 10, 14)), 0.45)
    return _BG[key].copy()


def frame_for(img, z=1.0):
    """Blurred fill + the photo, slow push-in by factor z (about 0.92–1.08)."""
    bg = _fill(img)
    fw = int(W * z)
    fh = int(img.height * fw / img.width)
    if fh > int(H * 0.72 * max(z, 1)):
        fh = int(H * 0.72 * max(z, 1))
        fw = int(img.width * fh / img.height)
    ph = img.resize((max(1, fw), max(1, fh)), Image.BILINEAR)
    bg.paste(ph, ((W - fw) // 2, int(H * 0.50 - fh / 2)))
    return bg.convert("RGBA")


def shot_image(base_img, sh, t):
    """t is 0–1 through the shot. Supports crop / crop_end for pans and tighter frames."""
    crop, crop_end = sh.get("crop"), sh.get("crop_end")
    if crop:
        box = lerp_box(crop, crop_end, t) if crop_end else crop
        return _crop(base_img, box)
    return base_img


def place_tag(fr, label, tag_fnt):
    y = int(sz.TAG_Y_FRAC * H)
    y0, y1 = sz.pill_box(label, tag_fnt, 48, y)
    sz.assert_safe("tag", y0, y1, H)
    return ov.pill(fr, label, tag_fnt, 48, y, bg=(176, 24, 40, 220))


def draw_caption(fr, text, fnt, band, name, alpha=1.0):
    if not text or alpha <= 0:
        return fr
    d = ImageDraw.Draw(fr)
    lines = sz.wrap(text, fnt, W - 80, d)
    block_h, _ = sz.measure(lines, fnt)
    cy = sz.cy_in_band(block_h, band, H)
    y0, y1 = sz.box_for(cy, block_h)
    sz.assert_safe(name, y0, y1, H)
    return ov.text_block(fr, lines, fnt, int(cy), alpha=alpha)


def draw_end(fr, lines, title_fnt, body_fnt, alpha=1.0):
    d = ImageDraw.Draw(fr)
    blocks = []
    for j, ln in enumerate(lines):
        f = title_fnt if j == 0 else body_fnt
        wrapped = sz.wrap(ln, f, W - 80, d)
        h, lh = sz.measure(wrapped, f)
        blocks.append((wrapped, f, h, lh))
    gap = 36
    total = sum(b[2] for b in blocks) + gap * (len(blocks) - 1)
    cy0 = sz.cy_in_band(total, sz.END_BAND, H)
    top = cy0 - total / 2
    y0, y1 = sz.box_for(cy0, total)
    sz.assert_safe("end card", y0, y1, H)
    y = top
    for wrapped, f, h, lh in blocks:
        fr = ov.text_block(fr, wrapped, f, int(y + h / 2), alpha=alpha)
        y += h + gap
    return fr


def fit_hook(text, hook_fnt):
    if not text:
        return hook_fnt
    fnt, _, px = sz.fit_font(
        lambda n: ov.font("Montserrat-ExtraBold.ttf", n), text,
        hook_fnt.size if hasattr(hook_fnt, "size") else HOOK_SIZE,
        88, W - 80, sz.HOOK_BAND, H)
    if px != HOOK_SIZE:
        print(f"hook type {px}px")
    return fnt


def preflight(spec, shots, hook_fnt, cap_fnt, title_fnt, body_fnt, tag_fnt):
    """Measure every text box before rendering so a bad layout fails immediately."""
    dummy = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    place_tag(dummy, spec.get("label", "REAL"), tag_fnt)
    for si, sh in enumerate(shots):
        txt = sh.get("text")
        if not txt:
            continue
        is_hook = bool(sh.get("hook") or si == 0)
        fnt = fit_hook(txt, hook_fnt) if is_hook else cap_fnt
        draw_caption(dummy, txt, fnt,
                     sz.HOOK_BAND if is_hook else sz.CAPTION_BAND,
                     "hook" if is_hook else f"caption {si + 1}")
    draw_end(dummy, spec["end"]["lines"], title_fnt, body_fnt)


def build(spec_path):
    spec = yaml.safe_load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    shots = spec["shots"]
    paths = [os.path.normpath(os.path.join(base, sh["image"])) for sh in shots]
    check(spec, paths)
    for p in paths:
        if not os.path.isfile(p):
            raise SystemExit(f"missing photo: {p}")
    hook_fnt = ov.font("Montserrat-ExtraBold.ttf", HOOK_SIZE)
    cap_fnt = ov.font("Poppins-Bold.ttf", CAP_SIZE)
    title_fnt = ov.font("Montserrat-ExtraBold.ttf", END_TITLE)
    body_fnt = ov.font("Poppins-Bold.ttf", END_BODY)
    tag_fnt = ov.font("Poppins-Bold.ttf", TAG_SIZE)
    preflight(spec, shots, hook_fnt, cap_fnt, title_fnt, body_fnt, tag_fnt)

    slug = spec["slug"]
    out_dir = os.path.join(HERE, "finished", slug)
    work = os.path.join(HERE, "renders", slug + "_cut")
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work)
    os.makedirs(out_dir, exist_ok=True)
    label = spec.get("label", "REAL")
    n, t_cuts = 0, []
    last_img = None
    for si, sh in enumerate(shots):
        raw = Image.open(paths[si]).convert("RGB")
        frames = int(round(float(sh["seconds"]) * FPS))
        t_cuts.append(n / FPS)
        is_hook = bool(sh.get("hook") or si == 0)
        fnt = fit_hook(sh.get("text"), hook_fnt) if is_hook else cap_fnt
        band = sz.HOOK_BAND if is_hook else sz.CAPTION_BAND
        name = "hook" if is_hook else f"caption {si + 1}"
        z0, z1 = sh.get("zoom", [0.94, 1.04])
        for i in range(frames):
            t = i / max(1, frames - 1)
            img = shot_image(raw, sh, t)
            last_img = img
            fr = frame_for(img, z0 + (z1 - z0) * t)
            fr = place_tag(fr, sh.get("label", label), tag_fnt)
            if sh.get("text"):
                a = ov.ease(min(1.0, (i + (8 if is_hook else 0)) / 8))
                fr = draw_caption(fr, sh["text"], fnt, band, name, alpha=a)
            n += 1
            fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    end = spec["end"]
    t_cuts.append(n / FPS)
    for i in range(int(round(float(end["seconds"]) * FPS))):
        fr = frame_for(last_img, 1.0)
        fr = Image.blend(fr.convert("RGB"), Image.new("RGB", (W, H), (14, 10, 16)), 0.72).convert("RGBA")
        a = ov.ease(i / 8)
        fr = draw_end(fr, end["lines"], title_fnt, body_fnt, alpha=a)
        n += 1
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    secs = n / FPS
    wav = os.path.join(work, "music.wav")
    hits = [("click", t) for t in t_cuts[1:-1]] + [("chime", t_cuts[-1])]
    title = music.render(spec.get("music", "jingle_bells"), secs, wav, hits=hits)
    out = os.path.join(out_dir, "final.mp4")
    subprocess.run(
        ["nice", "-n", "19", "ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
         "-i", os.path.join(work, "c_%04d.jpg"), "-i", wav,
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium",
         "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
         "-movflags", "+faststart", "-shortest", out],
        check=True,
    )
    open(os.path.join(out_dir, "MUSIC_LICENSE.txt"), "w").write(
        f"Music: original music-box arrangement of \"{title}\", synthesized by the OnBrandCraftz pipeline "
        f"(pipeline/music.py) on {datetime.date.today():%b %d, %Y}. No samples or downloaded audio; "
        "public-domain composition, our own recording.\n"
        "Fonts: Montserrat and Poppins (SIL Open Font License).\n"
        "Picture: REAL photos of our own print (see spec).\n"
    )
    print(f"done {slug}: {out} ({secs:.1f} s)")


if __name__ == "__main__":
    build(sys.argv[1])
