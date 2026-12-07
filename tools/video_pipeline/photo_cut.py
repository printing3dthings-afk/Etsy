#!/usr/bin/env python3
"""Greg's photo-cut builder: REAL photos -> 1080x1920 Short with labels, captions, end card, synthesized music.
No Blender. Usage: python3 photo_cut.py photo_specs/<file>.yaml   (writes finished/<slug>/final.mp4)
House rules are enforced on the copy (no 'link in bio', American spelling, no flame claims)."""
import json, os, shutil, subprocess, sys, datetime
import yaml
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"))
import overlay as ov, music

HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = ["link in bio", "colour", "candle flame", "real flame"]
W, H, FPS = 1080, 1920, 30


def check(spec):
    t = json.dumps(spec).lower()
    bad = [b for b in BANNED if b in t and "never a real flame" not in t]
    if bad:
        raise SystemExit(f"copy breaks a house rule: {bad}")


_BG = {}


def frame_for(img, z):
    """Blurred fill + whole photo, slow push-in by factor z."""
    key = id(img)
    if key not in _BG:
        _BG[key] = _bg(img)
    bg = _BG[key].copy()
    fw = int(W * z); fh = int(img.height * fw / img.width)
    if fh > H * 0.80 * z:
        fh = int(H * 0.80 * z); fw = int(img.width * fh / img.height)
    ph = img.resize((fw, fh), Image.BILINEAR)
    bg.paste(ph, ((W - fw) // 2, int(H * 0.47 - fh / 2)))
    return bg.convert("RGBA")


def _bg(img):
    bg = img.copy(); s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s) + 2, int(bg.height * s) + 2)).filter(ImageFilter.GaussianBlur(40))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    return Image.blend(bg, Image.new("RGB", (W, H), (12, 10, 14)), 0.45)


def build(spec_path):
    spec = yaml.safe_load(open(spec_path)); check(spec)
    base = os.path.dirname(os.path.abspath(spec_path))
    slug = spec["slug"]; out_dir = os.path.join(HERE, "finished", slug); work = os.path.join(HERE, "renders", slug + "_cut")
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work); os.makedirs(out_dir, exist_ok=True)
    big = ov.font("Montserrat-ExtraBold.ttf", 88); mid = ov.font("Poppins-Bold.ttf", 54); tag = ov.font("Poppins-Bold.ttf", 40)
    n = 0; t_cuts = []
    shots = spec["shots"]
    for si, sh in enumerate(shots):
        img = Image.open(os.path.normpath(os.path.join(base, sh["image"]))).convert("RGB")
        frames = int(sh["seconds"] * FPS); t_cuts.append(n / FPS)
        for i in range(frames):
            z = 0.92 + 0.08 * (i / max(1, frames - 1))
            fr = frame_for(img, z)
            fr = ov.pill(fr, sh.get("label", spec.get("label", "REAL")), tag, 48, 150, bg=(176, 24, 40, 220))
            txt = sh.get("text")
            if txt:
                a = ov.ease(min(1.0, (i + (6 if si == 0 else 0)) / 8))
                d = __import__("PIL.ImageDraw", fromlist=["x"]).Draw(fr)
                fr = ov.text_block(fr, ov.wrap(txt, big if si == 0 else mid, W - 140, d), big if si == 0 else mid, int(H * 0.86), alpha=a)
            n += 1; fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    end = spec["end"]; t_cuts.append(n / FPS)
    last = Image.open(os.path.normpath(os.path.join(base, shots[-1]["image"]))).convert("RGB")
    for i in range(int(end["seconds"] * FPS)):
        fr = frame_for(last, 1.0)
        fr = Image.blend(fr.convert("RGB"), Image.new("RGB", (W, H), (14, 10, 16)), 0.72).convert("RGBA")
        d = __import__("PIL.ImageDraw", fromlist=["x"]).Draw(fr)
        a = ov.ease(i / 8)
        y = int(H * 0.36)
        for j, ln in enumerate(end["lines"]):
            f = big if j == 0 else mid
            lines = ov.wrap(ln, f, W - 140, d)
            fr = ov.text_block(fr, lines, f, y, alpha=a); y += int(f.size * 1.25 * len(lines)) + 40
        n += 1; fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    secs = n / FPS
    wav = os.path.join(work, "music.wav")
    hits = [("click", t) for t in t_cuts[1:-1]] + [("chime", t_cuts[-1])]
    title = music.render(spec.get("music", "jingle_bells"), secs, wav, hits=hits)
    out = os.path.join(out_dir, "final.mp4")
    subprocess.run(["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(work, "c_%04d.jpg"), "-i", wav,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out], check=True)
    open(os.path.join(out_dir, "MUSIC_LICENSE.txt"), "w").write(
        f"Music: original music-box arrangement of \"{title}\", synthesized by the OnBrandCraftz pipeline (pipeline/music.py) on "
        f"{datetime.date.today():%b %d, %Y}. No samples or downloaded audio; public-domain composition, our own recording.\n"
        "Fonts: Montserrat and Poppins (SIL Open Font License).\nPicture: REAL photos of our own print (see spec).\n")
    print(f"done {slug}: {out} ({secs:.1f} s)")


if __name__ == "__main__":
    build(sys.argv[1])
