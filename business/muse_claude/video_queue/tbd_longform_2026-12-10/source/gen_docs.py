import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SHOTS, TITLE
tl = json.load(open("out/timeline.json"))
def mmss(t): return f"{int(t//60)}:{int(t%60):02d}"
REPO = {"/workspace/obc-catchup/real/": "REAL photo (repo: `openscad_models/` path with `__` as `/`, box copy `/workspace/obc-catchup/real/`) ",
        }
L = [f"# SCRIPT and shot list: {TITLE}", "",
     "Long-form wk1 for Thu Dec 10, 2026. 1920x1080, 30 fps, " + mmss(tl['total']) + f" ({tl['total']:.1f} s). Narration: text-to-speech (Kokoro, voice af_heart), not a person.",
     "Built by `source/build.py` from `source/script.py`; every ffmpeg command it ran is in `source/assemble.sh`. Box working folder: `/workspace/obc-longform/wk1/`.", "",
     "| # | Time | Chapter | Tag on screen | Headline on screen | Source file (box path) | Narration |", "|---|---|---|---|---|---|---|"]
segs = {s["id"]: s for s in tl["segs"]}
for sh in SHOTS:
    s = segs[sh["id"]]
    src = sh["src"]
    if sh.get("ss") is not None and sh["kind"] == "video": src += f" ({sh['ss']} to {sh['ss']+sh['dur_src']:.1f} s)"
    head = sh.get("head") or (" / ".join(x for x in sh.get("card", ()) if x)) or ("dates card" if sh.get("dates") else "end card" if sh.get("endcard") else "")
    narr = " ".join(sh["lines"]).replace("|", "/") or "(music only, end card)"
    L.append(f"| {sh['id']} | {mmss(s['start'])}–{mmss(s['start']+s['dur'])} | {sh.get('chapter','') or ''} | {sh['tag']} | {head} | `{src}` | {narr} |")
open("out/SCRIPT.md", "w").write("\n".join(L) + "\n")
print("ok")
