#!/usr/bin/env python3
"""Build long-form wk1 (1920x1080, 30 fps): TTS narration (Kokoro af_heart), overlays (PIL),
per-shot ffmpeg segments, concat, music bed (pipeline/music.py, synthesized public-domain carols),
burned captions + SRT + chapters. Writes assemble.sh with every ffmpeg command it ran.
Usage: python3 build.py [--only-audio] [--shots s01,s02]
"""
import os, sys, json, subprocess, shlex, textwrap, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from script import SHOTS, TITLE

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join("/tmp/obc-lf", "out"); os.makedirs(OUT, exist_ok=True)
WORK = os.path.join(HERE, "work"); os.makedirs(WORK, exist_ok=True)
FONTS = "/workspace/obc-video-pipeline/pipeline/fonts/"
W, H, FPS = 1920, 1080, 30
LEAD, GAP, TAIL = 0.5, 0.5, 0.85
VOICE, SPEED = "af_heart", 0.93
CMDS = []

def F(name, size): return ImageFont.truetype(FONTS + name, size)
F_TAG = F("Poppins-Bold.ttf", 28); F_HEAD = F("Montserrat-ExtraBold.ttf", 52); F_CAP = F("Poppins-Bold.ttf", 40)
F_SMALL = F("Poppins-Bold.ttf", 24); F_CARD1 = F("Montserrat-ExtraBold.ttf", 64); F_CARD2 = F("Montserrat-ExtraBold.ttf", 92)
F_LOB = F("Lobster-Regular.ttf", 64); F_DATE = F("Montserrat-ExtraBold.ttf", 50)
CREAM = (247, 236, 214); RED = (198, 47, 58); GOLD = (232, 184, 48)

def run(cmd):
    CMDS.append(cmd)
    r = subprocess.run(["bash", "-c", "nice -n 10 " + cmd], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit("ffmpeg failed: " + cmd[:200])

# ---------------- TTS ----------------
def tts_all():
    sys.path.insert(0, "/workspace/obc-longform/tts/venv/lib/python3.13/site-packages")
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro("/workspace/obc-longform/tts/kokoro-v1.0.onnx", "/workspace/obc-longform/tts/voices-v1.0.bin")
    cache = os.path.join(WORK, "tts"); os.makedirs(cache, exist_ok=True)
    meta = {}
    for sh in SHOTS:
        for i, line in enumerate(sh["lines"]):
            p = os.path.join(cache, f"{sh['id']}_{i}.wav"); key = f"{sh['id']}_{i}"
            tp = p + ".txt"
            if not (os.path.exists(p) and open(tp).read() == line):
                spoken = line.replace("O B C", "O. B. C.")
                s, sr = k.create(spoken, voice=VOICE, speed=SPEED, lang="en-us")
                # trim leading/trailing silence
                a = np.abs(s); idx = np.where(a > 0.01)[0]
                if len(idx): s = s[max(0, idx[0] - 600): idx[-1] + 2400]
                sf.write(p, s, sr); open(tp, "w").write(line)
            import soundfile as sf2
            d = sf2.info(p).duration
            meta[key] = dict(path=p, dur=d)
    return meta

# ---------------- timeline ----------------
def timeline(meta):
    t = 0.0; out = []
    for sh in SHOTS:
        lines = []; c = LEAD
        for i, line in enumerate(sh["lines"]):
            m = meta[f"{sh['id']}_{i}"]; lines.append(dict(text=line, start=c, dur=m["dur"], path=m["path"])); c += m["dur"] + GAP
        D = (c - GAP + TAIL) if lines else sh.get("hold", 4.0)
        D = round(D * FPS) / FPS
        out.append(dict(sh=sh, start=t, dur=D, lines=lines)); t += D
    return out, t

def chunks(text, maxc=88):
    # split a narration line into caption chunks at sentence / comma boundaries
    import re
    parts = re.split(r'(?<=[.!?:])\s+', text); res = []
    for p in parts:
        if len(p) <= maxc: res.append(p); continue
        sub = re.split(r'(?<=,)\s+', p); cur = ""
        for s in sub:
            if len(cur) + len(s) + 1 <= maxc: cur = (cur + " " + s).strip()
            else:
                if cur: res.append(cur)
                cur = s
        if cur: res.append(cur)
    return res

def cap_cues(tl):
    cues = []
    for seg in tl:
        for ln in seg["lines"]:
            cs = chunks(ln["text"]); tot = sum(len(c) for c in cs); t = ln["start"]
            for c in cs:
                d = ln["dur"] * len(c) / tot
                cues.append(dict(seg=seg["sh"]["id"], t0=seg["start"] + t, t1=seg["start"] + t + d, rel0=t, rel1=t + d, text=c)); t += d
    return cues

# ---------------- overlays ----------------
def tag_color(tag):
    return (RED if tag.startswith("REAL") else (47, 75, 124) if tag.startswith("RENDER") else (90, 90, 96))

def text_shadow(d, xy, txt, font, fill, anchor="la", sh=3):
    x, y = xy; d.text((x + sh, y + sh), txt, font=font, fill=(0, 0, 0, 170), anchor=anchor); d.text(xy, txt, font=font, fill=fill, anchor=anchor)

def dates_block(d, cx, y):
    rows = [("PERSONALIZED PRINTS + GINGERBREAD TIN", "DEC 13"), ("OTHER IN-STOCK PRINTS", "DEC 16"),
            ("LAST SHIP DAY", "DEC 17"), ("VILLAGE FILES (DIGITAL DOWNLOAD)", "INSTANT")]
    for a, b in rows:
        d.rounded_rectangle((cx - 720, y, cx + 720, y + 92), 18, fill=(40, 18, 22, 215))
        d.text((cx - 690, y + 46), a, font=F_DATE, fill=CREAM, anchor="lm"); d.text((cx + 690, y + 46), b, font=F_DATE, fill=GOLD, anchor="rm")
        y += 108
    return y

def base_overlay(seg, path):
    sh = seg["sh"]; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # REAL / RENDER / STOCK tag, every frame
    tw = d.textlength(sh["tag"], font=F_TAG)
    d.rounded_rectangle((44, 38, 44 + tw + 36, 38 + 52), 12, fill=tag_color(sh["tag"]) + (235,))
    d.text((62, 64), sh["tag"], font=F_TAG, fill="white", anchor="lm")
    # watermark
    text_shadow(d, (W - 48, 64), "OnBrandCraftz", F_SMALL, CREAM + (230,), anchor="rm", sh=2)
    if sh.get("head"):
        text_shadow(d, (48, 118), sh["head"], F_HEAD, CREAM)
    if sh.get("credit"):
        text_shadow(d, (48, 186), sh["credit"], F_SMALL, CREAM, sh=2)
    if sh.get("card"):
        a, b, c = sh["card"]
        text_shadow(d, (W // 2, 360), a, F_CARD1, GOLD, anchor="mm")
        text_shadow(d, (W // 2, 470), b, F_CARD2 if len(b) < 30 else F_CARD1, CREAM, anchor="mm")
        if c: text_shadow(d, (W // 2, 590), c, F_LOB, CREAM, anchor="mm")
    if sh.get("dates"):
        d.text((W // 2, 200), "ORDER-BY DATES FOR CHRISTMAS", font=F_CARD1, fill=GOLD, anchor="mm")
        y = dates_block(d, W // 2, 270)
        text_shadow(d, (W // 2, y + 40), "payhip.com/OnBrandCraftz", F_DATE, CREAM, anchor="mm")
    if sh.get("endcard"):
        text_shadow(d, (W // 2, 300), "Whose name would you put", F_CARD1, CREAM, anchor="mm")
        text_shadow(d, (W // 2, 390), "on a snow globe?", F_CARD1, CREAM, anchor="mm")
        d.rounded_rectangle((W // 2 - 520, 480, W // 2 + 520, 590), 26, fill=RED + (240,))
        d.text((W // 2, 535), "payhip.com/OnBrandCraftz", font=F_CARD1, fill="white", anchor="mm")
        text_shadow(d, (W // 2, 680), "Personalized + Gingerbread Tin: order by Dec 13", F_DATE, GOLD, anchor="mm")
        text_shadow(d, (W // 2, 750), "Other in-stock prints: Dec 16  ·  Village files: instant download", F_SMALL.font_variant(size=36), CREAM, anchor="mm")
        text_shadow(d, (W // 2, 860), "Village houses: battery LED tea light only", F_SMALL.font_variant(size=30), CREAM, anchor="mm")
    im.save(path)

def caption_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = textwrap.wrap(text, 52)
    lh = 54; h = lh * len(lines) + 28; y0 = H - 64 - h
    wmax = max(d.textlength(l, font=F_CAP) for l in lines)
    d.rounded_rectangle((W / 2 - wmax / 2 - 26, y0, W / 2 + wmax / 2 + 26, y0 + h), 16, fill=(0, 0, 0, 165))
    for i, l in enumerate(lines): d.text((W / 2, y0 + 14 + lh * i + lh / 2), l, font=F_CAP, fill="white", anchor="mm")
    im.save(path)

def chapter_png(name, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = "CHAPTER  ·  " + name.upper(); tw = d.textlength(t, font=F_SMALL.font_variant(size=34))
    d.rounded_rectangle((44, 820, 44 + tw + 48, 884), 14, fill=(40, 18, 22, 225))
    d.rectangle((44, 820, 54, 884), fill=GOLD)
    d.text((76, 852), t, font=F_SMALL.font_variant(size=34), fill=CREAM, anchor="lm")
    im.save(path)

def photo_bg(src, path):
    im = Image.open(src).convert("RGB"); r = max(W / im.width, H / im.height)
    bg = im.resize((int(im.width * r) + 1, int(im.height * r) + 1)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v * 0.6)); bg.save(path)
    fit = min(1000 / im.height, 1800 / im.width); return int(im.width * fit) // 2 * 2, int(im.height * fit) // 2 * 2, im.size

def probe(src):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", src]))
    return j["streams"][0]["width"], j["streams"][0]["height"]

# ---------------- segments ----------------
def build_segment(seg, cues):
    sh = seg["sh"]; sid = sh["id"]; D = seg["dur"]; N = int(round(D * FPS))
    ov = os.path.join(WORK, f"{sid}_ov.png"); base_overlay(seg, ov)
    capfiles = []
    for j, c in enumerate([c for c in cues if c["seg"] == sid]):
        p = os.path.join(WORK, f"{sid}_cap{j}.png"); caption_png(c["text"], p); capfiles.append((p, c["rel0"], c["rel1"]))
    if sh.get("chapter") and sid != "s01":
        p = os.path.join(WORK, f"{sid}_chap.png"); chapter_png(sh["chapter"], p); capfiles.append((p, 0.0, min(4.0, D)))
    out = os.path.join(WORK, f"{sid}.mp4")
    ins = []; fc = []
    k = sh["kind"]
    if k in ("photo", "still_render"):
        bgp = os.path.join(WORK, f"{sid}_bg.png"); fw, fh, (iw, ih) = photo_bg(sh["src"], bgp)
        ins += [f"-loop 1 -framerate {FPS} -t {D:.3f} -i {shlex.quote(bgp)}", f"-i {shlex.quote(sh['src'])}"]
        up = 4000 / ih
        fc.append(f"[1:v]scale={int(iw*up)//2*2}:4000,zoompan=z='1+0.07*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={fw}x{fh}:fps={FPS},setsar=1[fg]")
        fc.append(f"[0:v][fg]overlay=(W-w)/2:(H-h)/2-12:shortest=1[v0]")
    else:
        src = sh["src"]; vw, vh = probe(src); ss = sh.get("ss", 0.0); ds = sh.get("dur_src", D)
        factor = 1.0 if k == "card" else min(max(D * 0.88 / ds, 1.0), 2.5)
        loop = "-stream_loop -1 " if k == "card" else ""
        ins.append(f"{loop}-ss {ss} -t {ds if k!='card' else D:.3f} -i {shlex.quote(src)}")
        pre = f"[0:v]fps={FPS},setpts={factor:.4f}*(PTS-STARTPTS),tpad=stop_mode=clone:stop_duration={D:.3f},trim=duration={D:.3f},setsar=1"
        if k == "card":
            fc.append(pre + f",scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,scale=480:270,boxblur=6:2,scale=1920:1080,eq=brightness=-0.18:saturation=0.85[v0]")
        elif vw >= vh:
            fc.append(pre + f",scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080[v0]")
        else:
            fc.append(pre + ",split[a][b]")
            fc.append("[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,scale=480:270,boxblur=10:2,scale=1920:1080,eq=brightness=-0.2[bg]")
            cr = sh.get("crop")
            fc.append(f"[b]{'crop='+cr+',' if cr else ''}scale=-2:{sh.get('fg_h', 1000)}:flags=lanczos[fg]")
            fc.append("[bg][fg]overlay=(W-w)/2:(H-h)/2-12[v0]")
    n = len(ins)
    ins.append(f"-loop 1 -framerate {FPS} -t {D:.3f} -i {shlex.quote(ov)}")
    fc.append(f"[v0][{n}:v]overlay=0:0[v1]"); last = "v1"
    for j, (p, a, b) in enumerate(capfiles):
        n = len(ins); ins.append(f"-loop 1 -framerate {FPS} -t {D:.3f} -i {shlex.quote(p)}")
        fc.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{j}]"); last = f"c{j}"
    fade = []
    if sh.get("chapter") or sid in ("s03",): fade.append(f"fade=in:st=0:d=0.35")
    if sid == SHOTS[-1]["id"]: fade.append(f"fade=out:st={D-1.0:.3f}:d=1.0")
    fc.append(f"[{last}]" + (",".join(fade) + "," if fade else "") + f"format=yuv420p,trim=duration={D:.3f}[vout]")
    cmd = (f"ffmpeg -v error -y {' '.join(ins)} -filter_complex {shlex.quote(';'.join(fc))} -map '[vout]' -r {FPS} -frames:v {N} "
           f"-c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -threads 4 {shlex.quote(out)}")
    cf = out + ".cmd"
    if os.path.exists(out) and os.path.getsize(out) > 10000 and (not os.path.exists(cf) or open(cf).read() == cmd):
        open(cf, "w").write(cmd); CMDS.append(cmd); return out  # unchanged segment already built
    if os.path.exists(cf): os.remove(cf)
    run(cmd); open(cf, "w").write(cmd); return out

# ---------------- audio ----------------
def build_audio(tl, total):
    import soundfile as sf
    SR = 24000; n = int((total + 1) * SR); voice = np.zeros(n, np.float32)
    for seg in tl:
        for ln in seg["lines"]:
            s, sr = sf.read(ln["path"], dtype="float32"); assert sr == SR
            i = int((seg["start"] + ln["start"]) * SR); voice[i:i + len(s)] += s[:n - i]
    voice = voice[:int(total * SR)]
    vp = os.path.join(WORK, "voice.wav"); sf.write(vp, voice, SR)
    # music bed: synthesized public-domain carols (pipeline/music.py), one per chapter block, looped
    sys.path.insert(0, "/workspace/obc-video-pipeline/pipeline"); import music
    blocks = []; cur = None
    for seg in tl:
        if seg["sh"].get("chapter") or cur is None:
            cur = dict(start=seg["start"], dur=0.0); blocks.append(cur)
        cur["dur"] += seg["dur"]
    songs = ["deck_the_halls", "silent_night", "jingle_bells"]; parts = []; titles = set()
    for i, b in enumerate(blocks):
        p = os.path.join(WORK, f"music_{i}.wav"); titles.add(music.render(songs[i % 3], b["dur"], p, seed=i + 1)); parts.append(p)
    lst = os.path.join(WORK, "music_list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp = os.path.join(WORK, "music.wav")
    run(f"ffmpeg -v error -y -f concat -safe 0 -i {lst} -ar 48000 -ac 2 {mp}")
    mix = os.path.join(WORK, "mix.wav")
    run(f"ffmpeg -v error -y -i {vp} -i {mp} -filter_complex "
        f"\"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-16:TP=-1.5:LRA=11[v];[1:a]volume=0.11[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]\" "
        f"-map '[a]' -t {total:.3f} {mix}")
    return mix, sorted(titles)

def fmt(t, srt=True):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}" if srt else (f"{m}:{int(s):02d}" if h == 0 else f"{h}:{m:02d}:{int(s):02d}")

def main():
    only = None
    if "--shots" in sys.argv: only = sys.argv[sys.argv.index("--shots") + 1].split(",")
    meta = tts_all(); tl, total = timeline(meta); cues = cap_cues(tl)
    print(f"total {total:.1f}s = {fmt(total, False)}")
    json.dump(dict(total=total, segs=[dict(id=s["sh"]["id"], start=s["start"], dur=s["dur"], chapter=s["sh"].get("chapter")) for s in tl]), open(os.path.join(OUT, "timeline.json"), "w"), indent=1)
    with open(os.path.join(OUT, "captions.srt"), "w") as f:
        for i, c in enumerate(cues, 1): f.write(f"{i}\n{fmt(c['t0'])} --> {fmt(c['t1'])}\n{c['text']}\n\n")
    with open(os.path.join(OUT, "chapters.txt"), "w") as f:
        for s in tl:
            if s["sh"].get("chapter"): f.write(f"{fmt(0 if s['sh']['id']=='s01' else s['start'], False)} {s['sh']['chapter']}\n")
    if "--only-audio" in sys.argv: return
    segs = []
    for seg in tl:
        if only and seg["sh"]["id"] not in only: continue
        print("segment", seg["sh"]["id"], f"{seg['dur']:.2f}s", flush=True); segs.append(build_segment(seg, cues))
    if only: open(os.path.join(HERE, "assemble_partial.sh"), "w").write("#!/bin/bash\nset -e\n" + "\n".join(CMDS) + "\n"); return
    mix, titles = build_audio(tl, total)
    lst = os.path.join(WORK, "concat.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    final = os.path.join(OUT, "longform_2026-12-10.mp4")
    run(f"ffmpeg -v error -y -f concat -safe 0 -i {lst} -i {mix} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest {final}")
    json.dump(dict(music=titles), open(os.path.join(OUT, "music_titles.json"), "w"))
    open(os.path.join(HERE, "assemble.sh"), "w").write("#!/bin/bash\n# Generated by build.py: every ffmpeg command, in order.\nset -e\n" + "\n".join(CMDS) + "\n")
    print("done", final)

if __name__ == "__main__":
    main()
