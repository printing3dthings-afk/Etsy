#!/usr/bin/env python3
"""OnBrandCraftz animated-video pipeline.

  python3 obc_video.py make specs/name_snow_globe.yaml        # one video
  python3 obc_video.py make specs/x.yaml --preview             # a few stills only, fast
  python3 obc_video.py batch queue.yaml                        # every item with status: todo

Makes a 1080x1920 MP4 (and a 1080x1080 cut) from a model file (STL/3MF) and a
short spec: result-first lit hook, layer-by-layer build with a hotend, turntable,
battery-LED light-up, snowfall, captions, RENDER label, end card with the
question, "OnBrandCraftz on Payhip" and the cutoff line, and an original
music-box bed of a public-domain carol.
"""
import argparse, datetime, json, os, shutil, subprocess, sys, time
import numpy as np
import yaml
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pipeline"))
import mesh_io, overlay, music  # noqa: E402

BLENDER = os.environ.get("BLENDER", shutil.which("blender") or "/opt/blender-4.2.5-linux-x64/blender")
DEFAULT_TIMES = dict(hook=1.6, build=5.6, turntable=5.0, lightup=4.6, end=4.6)
BANNED = ["link in bio", "colour", "candle flame", "real flame"]


def log(*a):
    print(time.strftime("[%H:%M:%S]"), *a, flush=True)


def resolve(path, base):
    return path if os.path.isabs(path) else os.path.normpath(os.path.join(base, path))


def check_copy(spec):
    txt = json.dumps(spec).lower()
    bad = [b for b in BANNED if b in txt and not (b == "real flame" and "never a real flame" in txt)]
    if bad:
        raise SystemExit(f"Spec copy breaks a house rule: {bad}")


def build_parts(spec, base, work):
    m = spec["model"]
    files = m["files"] if isinstance(m["files"], list) else [m["files"]]
    colors = m.get("colors", {}); finishes = m.get("finishes", {}); objs = m.get("objects", {})
    exclude = m.get("exclude", [])
    parts = []
    for fi, f in enumerate(files):
        f = resolve(f, base)
        for p in mesh_io.explode_to_stls(f, os.path.join(work, "parts", f"{fi:02d}")):
            label = p["part"]
            if any(e in label or e == p["object"] for e in exclude):
                continue
            col = None
            for k, v in colors.items():
                if k.startswith("extruder:") and int(k.split(":")[1]) == p["extruder"]:
                    col = col or v
            for k, v in colors.items():  # part-name match wins over extruder
                if not k.startswith("extruder:") and k in label:
                    col = v
            col = col or m.get("default_color", "#D9D4CC")
            fin = {}
            for k, v in finishes.items():
                if k in label:
                    fin.update(v)
            M = np.eye(4)
            o = objs.get(p["object"], {})
            if "translate" in o:
                M[:3, 3] = o["translate"]
            parts.append(dict(file=p["file"], name=label, object=p["object"], color=col, matrix=M.tolist(), **fin))
    return parts


def phase_frames(times, fps):
    t = 0; out = {}
    for k in ("hook", "build", "turntable", "lightup", "end"):
        out[k] = int(round(t * fps)) + 1; t += times[k]
    out["total"] = int(round(t * fps))
    out["end_render"] = out["end"] - 1  # last rendered frame
    return out


def run_blender(job, logf):
    jp = os.path.join(job["frames_dir"], "job.json")
    json.dump(job, open(jp, "w"), indent=1)
    cmd = [BLENDER, "-b", "--factory-startup", "-noaudio", "-P", os.path.join(HERE, "pipeline", "blender_scene.py"), "--", jp]
    with open(logf, "a") as lf:
        r = subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        raise SystemExit(f"Blender failed, see {logf}")


def caption_at(spec, ph, f, fps):
    """Return (text, alpha, rise) for the phase caption at frame f."""
    caps = spec.get("captions", {})
    order = ["build", "turntable", "lightup"]
    for i, k in enumerate(order):
        a, b = ph[k], ph[order[i + 1]] if i + 1 < len(order) else ph["end"]
        if a <= f < b and caps.get(k):
            items = caps[k] if isinstance(caps[k], list) else [caps[k]]
            seg = (b - a) / len(items)
            j = min(len(items) - 1, int((f - a) / seg))
            s0 = a + j * seg; s1 = s0 + seg
            fin = (f - s0) / (0.25 * fps); fout = (s1 - f) / (0.2 * fps)
            al = max(0, min(1, fin, fout))
            return items[j], al, (1 - overlay.ease(fin)) * 30
    return None, 0, 0


def load_frame(p):
    """Upscale a half-res render to 1440x1920, sharpen, add a soft bloom on the highlights."""
    im = Image.open(p).convert("RGB")
    if im.size != (1440, 1920):
        im = im.resize((1440, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    small = im.resize((360, 480), Image.BILINEAR)
    a = np.asarray(small).astype(np.float32)
    hi = np.clip((a.max(axis=2, keepdims=True) - 215) / 40, 0, 1) * a
    bl = Image.fromarray(hi.astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)).resize(im.size, Image.BILINEAR)
    out = np.asarray(im).astype(np.float32) + np.asarray(bl).astype(np.float32) * 0.45
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def compose(spec, ph, frames_dir, out_dir, fmt, fps, crop_y0=None, only=None):
    W, H = (1080, 1920) if fmt == "vertical" else (1080, 1080)
    sc = 1.0 if fmt == "vertical" else 0.70
    F = overlay.font
    f_hook = F("Montserrat-ExtraBold.ttf", int(90 * sc))
    f_cap = F("Poppins-Bold.ttf", int(60 * sc))
    f_pill = F("Montserrat-ExtraBold.ttf", int(34 * sc))
    f_brand = F("Poppins-Bold.ttf", int(32 * sc))
    f_q = F("Montserrat-ExtraBold.ttf", int(92 * sc))
    f_cta = F("Poppins-Bold.ttf", int(58 * sc))
    f_cut = F("Poppins-Bold.ttf", int(46 * sc))
    snow = overlay.Snow(W, H, n=150 if fmt == "vertical" else 110, seed=hash(spec["slug"]) % 1000)
    os.makedirs(out_dir, exist_ok=True)
    last = None
    endbg = None
    draw0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for f in range(1, ph["total"] + 1):
        t = (f - 1) / fps
        if only and f not in only:
            continue
        if f < ph["end"]:
            src = load_frame(os.path.join(frames_dir, f"f_{f:04d}.png"))  # 1440x1920
            if fmt == "vertical":
                src = src.crop((180, 0, 1260, 1920))
            else:
                y0 = crop_y0 if crop_y0 is not None else 230
                src = src.crop((0, y0, 1440, y0 + 1440)).resize((1080, 1080), Image.LANCZOS)
            img = src; last = src
        else:
            if endbg is None:
                endbg = ImageEnhance.Brightness(last.filter(ImageFilter.GaussianBlur(14))).enhance(0.55)
            k = 1 + 0.03 * (f - ph["end"]) / max(1, ph["total"] - ph["end"])
            im = endbg.resize((int(W * k), int(H * k)), Image.BILINEAR)
            img = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
        img = snow.draw(img, t, 0.55 if ph["build"] <= f < ph["turntable"] else 1.0)
        # RENDER label on every frame + brand
        img = overlay.pill(img, "RENDER", f_pill, int(56 * sc), int((150 if fmt == "vertical" else 44) * sc), fg=(255, 255, 255), bg=(200, 40, 50, 225))
        img = overlay.pill(img, "OnBrandCraftz", f_brand, W - int(56 * sc), int((152 if fmt == "vertical" else 46) * sc), anchor="rt", bg=(18, 18, 22, 150))
        # hook text: arrives after the picture (0.25 s), holds through the hook
        if f < ph["build"]:
            p = (t - 0.25) / 0.35
            if p > 0:
                lines = overlay.wrap(spec["hook"], f_hook, W - 200, draw0)
                cy = int(H * (0.165 if fmt == "vertical" else 0.135))
                img = overlay.text_block(img, lines, f_hook, cy, alpha=min(1, p), rise=(1 - overlay.ease(p)) * 40)
        elif f < ph["end"]:
            txt, al, rise = caption_at(spec, ph, f, fps)
            if txt:
                lines = overlay.wrap(txt, f_cap, W - 200, draw0)
                cy = int(H * (0.80 if fmt == "vertical" else 0.86))
                img = overlay.text_block(img, lines, f_cap, cy, alpha=al, rise=rise,
                                         box=dict(pad=int(34 * sc), fill=(14, 16, 28, 170), r=int(30 * sc)))
        else:
            te = (f - ph["end"]) / fps
            q = overlay.wrap(spec["question"], f_q, W - 150, draw0)
            img = overlay.text_block(img, q, f_q, int(H * (0.40 if fmt == "vertical" else 0.36)), alpha=min(1, te / 0.4), rise=(1 - overlay.ease(te / 0.4)) * 40)
            p2 = (te - 0.7) / 0.4
            if p2 > 0:
                img = overlay.text_block(img, [spec.get("cta", "OnBrandCraftz on Payhip")], f_cta, int(H * (0.60 if fmt == "vertical" else 0.64)),
                                         fill=(255, 205, 120), alpha=min(1, p2))
            p3 = (te - 1.2) / 0.4
            if p3 > 0 and spec.get("cutoff"):
                lines = overlay.wrap(spec["cutoff"], f_cut, W - 160, draw0)
                img = overlay.text_block(img, lines, f_cut, int(H * (0.69 if fmt == "vertical" else 0.76)), alpha=min(1, p3),
                                         box=dict(pad=int(26 * sc), fill=(150, 30, 40, 200), r=int(24 * sc)))
        img.convert("RGB").save(os.path.join(out_dir, f"c_{f:04d}.jpg"), quality=94)


def compose_preview(spec, ph, frames_dir, cdir, fmt, fps, fr, crop_y0):
    """Composite only the preview frames; the end card is drawn over the last preview frame."""
    import types
    tmp = os.path.join(cdir, "_src"); os.makedirs(tmp, exist_ok=True)
    last = max(f for f in fr if f < ph["end"])
    for f in fr:
        if f < ph["end"]:
            shutil.copy(os.path.join(frames_dir, f"f_{f:04d}.png"), os.path.join(tmp, f"f_{f:04d}.png"))
    shutil.copy(os.path.join(frames_dir, f"f_{last:04d}.png"), os.path.join(tmp, f"f_{ph['end'] - 1:04d}.png"))
    end_frames = [ph["end"] + int(2.5 * fps)]
    compose(spec, ph, tmp, cdir, fmt, fps, crop_y0, only=set(list(fr) + [ph["end"] - 1] + end_frames))


def make(spec_path, preview=False, frames=None, samples=None, reuse=False):
    t_start = time.time()
    base = os.path.dirname(os.path.abspath(spec_path))
    spec = yaml.safe_load(open(spec_path))
    check_copy({k: v for k, v in spec.items() if k not in ("model", "notes")})
    slug = spec["slug"]
    fps = spec.get("fps", 30)
    times = dict(DEFAULT_TIMES, **spec.get("times", {}))
    ph = phase_frames(times, fps)
    work = os.path.join(HERE, "renders", slug)
    frames_dir = os.path.join(work, "frames" if not (preview or frames) else "preview")
    os.makedirs(frames_dir, exist_ok=True)
    logf = os.path.join(work, "render.log")
    log(f"{slug}: phases {ph}")
    parts = build_parts(spec, base, work)
    bg_day = os.path.join(work, "bg_day.png"); bg_night = os.path.join(work, "bg_night.png")
    overlay.make_backdrop(bg_day, 1080, 1920, night=False, seed=spec.get("seed", 7))
    overlay.make_backdrop(bg_night, 1080, 1920, night=True, seed=spec.get("seed", 7))
    sc = spec.get("scene", {})
    res_scale = sc.get("render_scale", 0.5)
    job = dict(parts=parts, frames_dir=frames_dir, width=int(1440 * res_scale), height=int(1920 * res_scale), fps=fps,
               phases=dict(hook=ph["hook"], build=ph["build"], turntable=ph["turntable"], lightup=ph["lightup"], end=ph["end_render"]),
               frame_start=1, frame_end=ph["end_render"], bg_day=bg_day, bg_night=bg_night,
               samples=samples or sc.get("samples", 12), **{k: v for k, v in sc.items() if k not in ("samples", "render_scale")})
    if preview or frames:
        fr = frames or [ph["hook"] + 10, ph["build"] + int((ph["turntable"] - ph["build"]) * 0.5), ph["turntable"] + 20,
                        ph["lightup"] + int(0.8 * fps), ph["end_render"]]
        job["only_frames"] = fr
        run_blender(job, logf)
        # composite the same frames (plus the end card) so text can be checked too
        last = max(f for f in fr if f < ph["end"])
        if os.path.exists(os.path.join(frames_dir, f"f_{last:04d}.png")):
            for f in range(1, ph["end"]):
                if f not in fr:
                    continue
            for fmt in ("vertical", "square"):
                cdir = os.path.join(work, f"preview_comp_{fmt}"); shutil.rmtree(cdir, ignore_errors=True)
                compose_preview(spec, ph, frames_dir, cdir, fmt, fps, fr, sc.get("square_crop_y0"))
        log(f"preview frames in {frames_dir}: {fr}  ({time.time()-t_start:.0f}s)")
        return
    if reuse:  # keep good frames, re-render only the missing or unreadable ones
        todo = []
        for f in range(1, ph["end_render"] + 1):
            p = os.path.join(frames_dir, f"f_{f:04d}.png")
            try:
                Image.open(p).load()
            except Exception:
                todo.append(f)
        if todo:
            log(f"re-rendering {len(todo)} missing/bad frames")
            job["only_frames"] = todo
            run_blender(job, logf)
            job.pop("only_frames")
    else:
        run_blender(job, logf)
    t_r = time.time()
    log(f"render done in {t_r - t_start:.0f}s")
    # music + sound design
    total_s = ph["total"] / fps
    wav = os.path.join(work, "music.wav")
    hits = [("whoosh", (ph["build"] - 1) / fps - 0.15), ("click", (ph["lightup"] + int(1.3 * fps) + 2) / fps), ("chime", (ph["end"] - 1) / fps)]
    title = music.render(spec.get("music", "jingle_bells"), total_s, wav, hits=hits)
    out_root = resolve(spec.get("output_dir", os.path.join(HERE, "finished", slug)), base)
    os.makedirs(out_root, exist_ok=True)
    outs = {}
    for fmt, name in (("vertical", "final.mp4"), ("square", "square_1080.mp4")):
        if fmt == "square" and not spec.get("square", True):
            continue
        cdir = os.path.join(work, f"comp_{fmt}")
        shutil.rmtree(cdir, ignore_errors=True)
        compose(spec, ph, frames_dir, cdir, fmt, fps, crop_y0=sc.get("square_crop_y0"))
        out = os.path.join(out_root, name)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", os.path.join(cdir, "c_%04d.jpg"), "-i", wav,
                        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out], check=True)
        outs[fmt] = out
    lic = (f"Music: original music-box arrangement of \"{title}\", synthesized by the OnBrandCraftz video pipeline "
           f"(tools/video_pipeline/pipeline/music.py) on {datetime.date.today():%b %d, %Y}. No samples or downloaded audio. "
           "The composition is in the public domain (published before 1929), and the recording is our own, so it is cleared for "
           "commercial use on every platform. Sound effects (click, whoosh, chime) are synthesized in the same file.\n"
           "Fonts: Montserrat and Poppins (SIL Open Font License).\nPicture: Blender 4.2 Cycles render of our own design files: RENDER, not a photo.\n")
    open(os.path.join(out_root, "MUSIC_LICENSE.txt"), "w").write(lic)
    log(f"done {slug} in {time.time() - t_start:.0f}s -> {outs}")
    return outs, time.time() - t_start


def batch(queue_path, **kw):
    base = os.path.dirname(os.path.abspath(queue_path))
    q = yaml.safe_load(open(queue_path))
    for item in q.get("videos", []):
        if item.get("status", "todo") != "todo":
            continue
        spec = resolve(item["spec"], base)
        log(f"batch: {spec}")
        try:
            outs, secs = make(spec, reuse=True, **kw)
            item["status"] = "rendered"; item["rendered_at"] = time.strftime("%Y-%m-%d %H:%M %Z"); item["render_seconds"] = int(secs)
        except SystemExit as e:
            item["status"] = f"failed: {e}"
        yaml.safe_dump(q, open(queue_path, "w"), sort_keys=False, allow_unicode=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("make"); a.add_argument("spec"); a.add_argument("--preview", action="store_true")
    a.add_argument("--frames", type=int, nargs="*"); a.add_argument("--samples", type=int); a.add_argument("--reuse", action="store_true")
    b = sub.add_parser("batch"); b.add_argument("queue"); b.add_argument("--samples", type=int)
    args = ap.parse_args()
    if args.cmd == "make":
        make(args.spec, preview=args.preview, frames=args.frames, samples=args.samples, reuse=args.reuse)
    else:
        batch(args.queue, samples=args.samples)
