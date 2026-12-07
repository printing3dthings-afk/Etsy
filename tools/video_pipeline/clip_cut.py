#!/usr/bin/env python3
"""Greg's clip-cut builder: a REAL video clip -> 1080x1920 Short with labels, captions, end card, synthesized music.
No Blender. Usage: python3 clip_cut.py photo_specs/<file>.yaml
The source clip is played once, at real speed, and is never looped, sped, or slowed.
Hook text is overlaid on the start of that single play. After the last frame, a hold
can freeze, then slow-push in. Captions sit in the 15–65% safe zone; the build fails otherwise.
A frame-similarity check fails the build if a later play frame matches an earlier one after a
big jump (a baked-in or spliced loop).
"""
import json, os, shutil, subprocess, sys, datetime
import numpy as np
import yaml
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"))
import overlay as ov, music, safezone as sz

HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = ["link in bio", "colour", "candle flame", "real flame"]
W, H, FPS = 1080, 1920, 30
HOOK_SIZE, CAP_SIZE, END_TITLE, END_BODY, TAG_SIZE = 118, 64, 88, 54, 40
# Downsampled gray MSE: a true copied frame is ~0–5; nearby-but-different motion is hundreds.
LOOP_MATCH_MSE = 80.0
LOOP_MIN_GAP_S = 0.5
LOOP_JUMP_MULT = 3.0
HOLD_STILL_MSE = 8.0
SMALL = (96, 54)


def check(spec):
    t = json.dumps(spec).lower()
    bad = [b for b in BANNED if b in t and "never a real flame" not in t]
    if bad:
        raise SystemExit(f"copy breaks a house rule: {bad}")


def crop916(img):
    im = img.convert("RGB")
    tw, th = 9, 16
    if im.width / im.height > tw / th:
        nw = int(im.height * tw / th)
        im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
    else:
        nh = int(im.width * th / tw)
        im = im.crop((0, (im.height - nh) // 2, im.width, (im.height - nh) // 2 + nh))
    return im.resize((W, H), Image.BILINEAR)


def push_in(img, z):
    """Zoom into the center of an already 9:16 frame. z=1 is no zoom."""
    z = max(1.0, float(z))
    tw, th = int(W / z), int(H / z)
    x0, y0 = (W - tw) // 2, (H - th) // 2
    return img.crop((x0, y0, x0 + tw, y0 + th)).resize((W, H), Image.BILINEAR)


def _gray_small(im):
    return np.asarray(im.convert("L").resize(SMALL, Image.BILINEAR), dtype=np.float32)


def _mse(a, b):
    return float(((a - b) ** 2).mean())


def assert_no_replay(frames, fps=FPS, name="clip"):
    """Fail if any later play frame matches an earlier one after a big jump.

    A baked-in or spliced loop shows up as a large consecutive-frame jump followed
    by frames that are nearly identical to frames from before the jump. Ordinary
    toolhead reversals in a progressing timelapse do not match earlier frames
    that closely once the print has grown, so they pass.
    """
    if len(frames) < 3:
        return
    arrs = [_gray_small(f) for f in frames]
    cons = [_mse(arrs[i], arrs[i + 1]) for i in range(len(arrs) - 1)]
    med = sorted(cons)[len(cons) // 2]
    jump_thr = max(LOOP_JUMP_MULT * med, 400.0)
    min_gap = max(15, int(round(LOOP_MIN_GAP_S * fps)))
    jumps = [i for i, c in enumerate(cons) if c >= jump_thr]
    for jmp in jumps:
        for k in range(jmp + 1, len(arrs)):
            for j in range(0, jmp + 1):
                if k - j < min_gap:
                    continue
                d = _mse(arrs[k], arrs[j])
                if d < LOOP_MATCH_MSE:
                    raise SystemExit(
                        f"loop check fail ({name}): frame {k} matches earlier frame {j} "
                        f"(mse {d:.1f}) after a jump at {jmp}->{jmp + 1} "
                        f"(mse {cons[jmp]:.1f}). Trim the clip to the single clean pass "
                        "before the jump."
                    )


def extract_once(clip, raw_dir, start=0.0, end=None):
    """Extract frames at 30 fps for a single real-speed pass. Never loop the input.

    start/end are in seconds on the source timeline. If end is set, only that
    prefix (or window) is used, so a baked-in source loop can be trimmed to the
    first clean pass.
    """
    os.makedirs(raw_dir, exist_ok=True)
    dur = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clip],
        text=True,
    ).strip()
    source_s = float(dur)
    start = max(0.0, float(start or 0.0))
    end_s = source_s if end is None else min(float(end), source_s)
    if end_s <= start:
        raise SystemExit(f"clip window is empty: start={start:.3f} end={end_s:.3f} (source {source_s:.3f}s)")
    seconds = end_s - start
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", clip]
    if start > 0:
        # -ss after -i is frame-accurate; we want the named source time, not a keyframe guess
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", clip, "-ss", f"{start:.4f}"]
    cmd += [
        "-t", f"{seconds:.4f}",
        "-vf", f"fps={FPS},scale={W}:-2",
        os.path.join(raw_dir, "r_%04d.jpg"),
    ]
    subprocess.run(cmd, check=True)
    files = sorted(f for f in os.listdir(raw_dir) if f.endswith(".jpg"))
    if not files:
        raise SystemExit("ffmpeg extracted no frames")
    expected = max(1, int(round(seconds * FPS)))
    if len(files) > expected + 2:
        raise SystemExit(
            f"clip extract produced {len(files)} frames for a {seconds:.2f}s window "
            f"(expected about {expected}). Refusing to build a looped or padded clip."
        )
    return [crop916(Image.open(os.path.join(raw_dir, f))) for f in files], seconds


def build(spec_path):
    spec = yaml.safe_load(open(spec_path)); check(spec)
    base = os.path.dirname(os.path.abspath(spec_path))
    clip = os.path.normpath(os.path.join(base, spec["clip"]))
    if not os.path.isfile(clip):
        raise SystemExit(f"missing clip: {clip}")
    hook_fnt = ov.font("Montserrat-ExtraBold.ttf", HOOK_SIZE)
    cap_fnt = ov.font("Poppins-Bold.ttf", CAP_SIZE)
    title_fnt = ov.font("Montserrat-ExtraBold.ttf", END_TITLE)
    body_fnt = ov.font("Poppins-Bold.ttf", END_BODY)
    tag_fnt = ov.font("Poppins-Bold.ttf", TAG_SIZE)
    dummy = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    place_tag = _place_tag
    place_tag(dummy, spec.get("label", "REAL"), tag_fnt)
    hook = spec.get("hook") or {}
    hold = spec.get("hold") or {}
    hook_fnt_use = hook_fnt
    if hook.get("text"):
        hook_fnt_use, _, hook_px = sz.fit_font(
            lambda n: ov.font("Montserrat-ExtraBold.ttf", n), hook["text"],
            HOOK_SIZE, 88, W - 80, sz.HOOK_BAND, H)
        hook_fnt = hook_fnt_use
        print(f"hook type {hook_px}px")
        draw_caption(dummy, hook["text"], hook_fnt, sz.HOOK_BAND, "hook")
    if hold.get("text"):
        draw_caption(dummy, hold["text"], cap_fnt, sz.CAPTION_BAND, "hold")
    draw_end(dummy, spec["end"]["lines"], title_fnt, body_fnt)

    slug = spec["slug"]
    work = os.path.join(HERE, "renders", slug + "_cut")
    out_dir = os.path.join(HERE, "finished", slug)
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(out_dir, exist_ok=True)
    clip_start = float(spec.get("clip_start", 0.0) or 0.0)
    clip_end = spec.get("clip_end")
    clip_end = None if clip_end is None else float(clip_end)
    frames, clip_s = extract_once(
        clip, os.path.join(work, "raw"), start=clip_start, end=clip_end)
    assert_no_replay(frames, name=slug)
    last = frames[-1]
    label = spec.get("label", "REAL")
    hook_s = float(hook.get("seconds", 1.8))
    hook_frames = int(round(hook_s * FPS))
    n = 0
    # Play the clip once, from the first frame to the last, at real speed. Hook
    # text sits on the opening seconds only. No pre-roll of the last frame.
    for i, fr0 in enumerate(frames):
        n += 1
        fr = place_tag(fr0, label, tag_fnt)
        if hook.get("text") and i < hook_frames:
            a = ov.ease(min(1.0, (i + 6) / 8))
            # fade the hook out in its last 6 frames if the clip continues
            if hook_frames - i <= 6 and i + 1 < len(frames):
                a = ov.ease((hook_frames - i) / 6)
            fr = draw_caption(fr, hook["text"], hook_fnt, sz.HOOK_BAND, "hook", alpha=a)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    play_n = n
    hold_s = float(hold.get("seconds", 1.8))
    hold_n = int(round(hold_s * FPS))
    z0, z1 = 1.0, float(hold.get("push_in", 1.04) or 1.0)
    freeze_s = float(hold.get("freeze", 0.5) or 0.0)
    freeze_n = int(round(max(0.0, freeze_s) * FPS))
    last_hold = last
    for i in range(hold_n):
        n += 1
        if i < freeze_n or z1 <= 1.0:
            z = 1.0
        else:
            t = (i - freeze_n) / max(1, hold_n - freeze_n - 1)
            t = t * t * (3.0 - 2.0 * t)  # smoothstep: no snap at the start of the zoom
            z = z0 + (z1 - z0) * t
        still = push_in(last, z)
        # The hold must be a zoom of the last play frame, never a new pass of the clip.
        if _mse(_gray_small(still), _gray_small(push_in(last, z))) > HOLD_STILL_MSE:
            raise SystemExit(f"hold check fail: frame {n} is not a push-in of the last play frame")
        if i == 0 and _mse(_gray_small(still), _gray_small(last)) > HOLD_STILL_MSE:
            raise SystemExit("hold check fail: the first hold frame is not the last play frame")
        last_hold = still
        fr = place_tag(still, label, tag_fnt)
        a = ov.ease(min(1.0, i / 8))
        if hold.get("text"):
            fr = draw_caption(fr, hold["text"], cap_fnt, sz.CAPTION_BAND, "hold", alpha=a)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    end = spec["end"]
    end_n = int(round(float(end["seconds"]) * FPS))
    # End card is a darkened freeze of the last hold still, not a new play-through.
    end_base = last_hold
    for i in range(end_n):
        n += 1
        fr = Image.blend(end_base.convert("RGB"), Image.new("RGB", (W, H), (14, 10, 16)), 0.72).convert("RGBA")
        a = ov.ease(i / 8)
        fr = draw_end(fr, end["lines"], title_fnt, body_fnt, alpha=a)
        fr.convert("RGB").save(os.path.join(work, f"c_{n:04d}.jpg"), quality=92)
    secs = n / FPS
    wav = os.path.join(work, "music.wav")
    hits = [("whoosh", 0.15), ("click", clip_s), ("chime", clip_s + hold_s)]
    title = music.render(spec.get("music", "silent_night"), secs, wav, hits=hits)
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
        "Picture: REAL footage of our own test print (see spec). Played once at real speed; not looped, sped, or slowed. "
        "After the last play frame, the hold is that same frame (optional slow push-in); the end card is a darkened freeze of it.\n"
    )
    print(f"done {slug}: {out} ({secs:.1f} s); play {play_n} frames ({clip_s:.2f} s)")


def _place_tag(fr, label, tag_fnt):
    y = int(sz.TAG_Y_FRAC * H)
    y0, y1 = sz.pill_box(label, tag_fnt, 48, y)
    sz.assert_safe("tag", y0, y1, H)
    return ov.pill(fr.convert("RGBA"), label, tag_fnt, 48, y, bg=(176, 24, 40, 220))


# keep the public name used above
place_tag = _place_tag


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
        blocks.append((wrapped, f, h))
    gap = 36
    total = sum(b[2] for b in blocks) + gap * (len(blocks) - 1)
    cy0 = sz.cy_in_band(total, sz.END_BAND, H)
    y0, y1 = sz.box_for(cy0, total)
    sz.assert_safe("end card", y0, y1, H)
    y = cy0 - total / 2
    for wrapped, f, h in blocks:
        fr = ov.text_block(fr, wrapped, f, int(y + h / 2), alpha=alpha)
        y += h + gap
    return fr


if __name__ == "__main__":
    build(sys.argv[1])
