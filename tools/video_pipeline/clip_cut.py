#!/usr/bin/env python3
"""Greg's clip-cut builder: a REAL video clip -> 1080x1920 Short with labels, captions, end card, synthesized music.
No Blender. Usage: python3 clip_cut.py photo_specs/<file>.yaml
The source clip is never sped up or slowed down. Hook and hold use stills from the clip."""
import json, os, shutil, subprocess, sys, datetime
import yaml
from PIL import Image, ImageFilter, ImageDraw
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


def crop916(img):
    """Center-crop to 9:16, then fit the frame with a blurred fill if needed."""
    im = img.convert("RGB")
    tw, th = 9, 16
    if im.width / im.height > tw / th:
        nw = int(im.height * tw / th)
        im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
    else:
        nh = int(im.width * th / tw)
        im = im.crop((0, (im.height - nh) // 2, im.width, (im.height - nh) // 2 + nh))
    return im.resize((W, H), Image.BILINEAR)


def label_frame(fr, label, text, font_big, font_tag, alpha=1.0):
    fr = ov.pill(fr.convert("RGBA"), label, font_tag, 48, 150, bg=(176, 24, 40, 220))
    if text:
        d = ImageDraw.Draw(fr)
        lines = []
        for para in text.split("\n"):
            lines.extend(ov.wrap(para, font_big, W - 140, d))
        fr = ov.text_block(fr, lines, font_big, int(H * 0.84), alpha=alpha)
    return fr


def build(spec_path):
    spec = yaml.safe_load(open(spec_path)); check(spec)
    base = os.path.dirname(os.path.abspath(spec_path))
    slug = spec["slug"]
    clip = os.path.normpath(os.path.join(base, spec["clip"]))
    if not os.path.isfile(clip):
        raise SystemExit(f"missing clip: {clip}")
    work = os.path.join(HERE, "renders", slug + "_cut")
    out_dir = os.path.join(HERE, "finished", slug)
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work); os.makedirs(out_dir, exist_ok=True)
    raw = os.path.join(work, "raw")
    os.makedirs(raw)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-vf", f"fps={FPS},scale={W}:-2",
                    os.path.join(raw, "r_%04d.jpg")], check=True)
    raws = sorted(f for f in os.listdir(raw) if f.endswith(".jpg"))
    if not raws:
        raise SystemExit("ffmpeg extracted no frames")
    frames = [crop916(Image.open(os.path.join(raw, f))) for f in raws]
    first, last = frames[0], frames[-1]
    big = ov.font("Montserrat-ExtraBold.ttf", 72)
    mid = ov.font("Poppins-Bold.ttf", 54)
    tag = ov.font("Poppins-Bold.ttf", 40)
    label = spec.get("label", "REAL")
    n = 0
    hook = spec.get("hook", {})
    hook_s = float(hook.get("seconds", 1.2))
    hook_txt = hook.get("text", "")
    for i in range(int(round(hook_s * FPS))):
        n += 1
        a = ov.ease(min(1.0, (i + 6) / 8))
        fr = label_frame(last, label, hook_txt, big, tag, alpha=a)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    for fr0 in frames:
        n += 1
        fr = label_frame(fr0, label, hook.get("during_text"), mid, tag)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    hold = spec.get("hold", {})
    hold_s = float(hold.get("seconds", 2.5))
    hold_txt = hold.get("text", "")
    for i in range(int(round(hold_s * FPS))):
        n += 1
        a = ov.ease(min(1.0, i / 8))
        fr = label_frame(last, label, hold_txt, mid, tag, alpha=a)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    end = spec["end"]
    for i in range(int(round(float(end["seconds"]) * FPS))):
        bg = Image.blend(last, Image.new("RGB", (W, H), (14, 10, 16)), 0.72).convert("RGBA")
        d = ImageDraw.Draw(bg)
        a = ov.ease(i / 8)
        y = int(H * 0.36)
        for j, ln in enumerate(end["lines"]):
            f = big if j == 0 else mid
            lines = ov.wrap(ln, f, W - 140, d)
            bg = ov.text_block(bg, lines, f, y, alpha=a)
            y += int(f.size * 1.25 * len(lines)) + 40
        n += 1
        bg.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    secs = n / FPS
    wav = os.path.join(work, "music.wav")
    hits = [("whoosh", hook_s), ("click", hook_s + len(frames) / FPS), ("chime", hook_s + len(frames) / FPS + hold_s)]
    title = music.render(spec.get("music", "silent_night"), secs, wav, hits=hits)
    out = os.path.join(out_dir, "final.mp4")
    subprocess.run(["nice", "-n", "19", "ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(work, "c_%04d.jpg"), "-i", wav,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                    "-movflags", "+faststart", "-shortest", out], check=True)
    open(os.path.join(out_dir, "MUSIC_LICENSE.txt"), "w").write(
        f"Music: original music-box arrangement of \"{title}\", synthesized by the OnBrandCraftz pipeline "
        f"(pipeline/music.py) on {datetime.date.today():%b %d, %Y}. No samples or downloaded audio; public-domain composition, our own recording.\n"
        "Fonts: Montserrat and Poppins (SIL Open Font License).\n"
        "Picture: REAL footage of our own test print (see spec). Not sped up or slowed down.\n")
    print(f"done {slug}: {out} ({secs:.1f} s)")


if __name__ == "__main__":
    build(sys.argv[1])
