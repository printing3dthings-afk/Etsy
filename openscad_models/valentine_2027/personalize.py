#!/usr/bin/env python3
"""One personalised order: two names and a date in, a checked print file out (2026-12-22).

    python3 personalize.py heart "Ava & Noah" 06.21.2027 --out ~/obc_orders/1234

Until now a personalised Valentine piece meant a hand rebuild and then remembering every
check. The Standing Heart's first lettering did not read as sliced, and one long pair
("Christopher & Elizabeth") exported a part that was not a closed solid; both were found by
hand. This does the whole order the same way every time and says PASS or FAIL:

  1. the names are checked before anything is built: every character is in the font, and the
     letters come out no smaller than the smallest size that has been through a slice;
  2. only the lettering is rebuilt (about 4 minutes); the frame, glass, scene and lip are the
     product's own committed parts, byte for byte;
  3. the same checks as the product itself (check_valentine.py): parts closed with no overlap,
     the product gate on the welded body, the print file, print fidelity, fragility;
  4. the names are rendered from the slicer's toolpath, so a person can read them before the
     file goes to a buyer. That look is part of the order: PASS means "ready to be looked at".

A buyer's names are customer data and the Etsy repo is public, so the order folder must be
outside the repository. The tool refuses a folder inside it.

Pieces: heart (the Standing Heart v2). The Swan Crown's names are wrapped round its plinth by
its own build.sh and are not wired in here yet.
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE))

# NW, the sizes and the two-line rule mirror standing_heart_lantern_v2.scad (names2d). MIN is
# not a printability limit: it is the smallest letter size that has been built, sliced and read
# ("Christopher & Elizabeth", 3.23 mm). Smaller has simply not been tested.
PIECES = {
    "heart": dict(key="standing_heart_v2", fixed=("frame", "glass", "art", "lip"), text="text",
                  # fontconfig offers two files for "Montserrat:style=ExtraBold" here; a character has
                  # to be in both, whichever OpenSCAD is handed
                  fonts=(ROOT / "assets" / "fonts" / "Montserrat-ExtraBold.ttf", ROOT / "fonts" / "Montserrat-Bold.ttf"),
                  NW=42.0, MIN=3.2),
}


def layout(names, date, nw):
    """The lines and letter sizes the .scad will produce, so a bad order stops before the build."""
    one = min(6.0, nw / max(len(names), 1))
    amp = names.find("&")
    two = amp >= 0 and one < 3.6
    if two:
        n1, n2 = names[:amp + 1], names[amp + 2:]
        size = min(4.6, nw / max(len(n1), len(n2)))
        lines = [n1, n2]
    else:
        size, lines = one, [names]
    dsize = min(3.2 if two else 3.8, (nw - 8) / (len(date) * 0.9))
    return lines, size, dsize


def glyphs_missing(fonts, text):
    from fontTools.ttLib import TTFont
    miss = set()
    for f in fonts:
        cmap = TTFont(str(f)).getBestCmap()
        miss |= {c for c in text if c != " " and ord(c) not in cmap}
    return sorted(miss)


def inside_repo(path):
    try:
        path.resolve().relative_to(ROOT)
        return True
    except ValueError:
        return False


def sh(cmd, log):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    Path(log).write_text(r.stdout + r.stderr)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("piece", choices=sorted(PIECES))
    ap.add_argument("names", help='e.g. "Ava & Noah"')
    ap.add_argument("date", help="e.g. 06.21.2027")
    ap.add_argument("--out", required=True, help="the order's folder, outside the repository")
    ap.add_argument("--no-picture", action="store_true", help="skip the as-sliced picture (about 3 minutes)")
    a = ap.parse_args()
    P = PIECES[a.piece]
    out = Path(a.out).expanduser()
    if inside_repo(out):
        sys.exit("FAIL: the order folder is inside the public repository. Buyers' names never go there.")

    # ---- 1. the names, before anything is built ------------------------------------------
    names, date = " ".join(a.names.split()), a.date.strip()
    problems = []
    if '"' in names + date or "\\" in names + date:
        problems.append('a " or a \\ cannot be passed to the build')
    fonts = [f for f in P["fonts"] if f.exists()]
    if fonts:
        miss = glyphs_missing(fonts, names + date)
        if miss:
            problems.append("not in the font: " + " ".join(miss))
    elif not re.fullmatch(r"[A-Za-z0-9 &.'/\-]+", names + date):
        problems.append("the font file is not here to check against, and these are not all plain letters and digits")
    lines, size, dsize = layout(names, date, P["NW"])
    print(f"names: {' / '.join(lines)}   letters {size:.2f} mm   date {date} at {dsize:.2f} mm")
    if size < P["MIN"]:
        longest = max(len(x) for x in lines)
        problems.append(f"the letters would be {size:.2f} mm; the smallest size that has been sliced and read is "
                        f"{P['MIN']} mm. The longest line is {longest} characters and {int(P['NW'] / P['MIN'])} fit. "
                        "Ask the buyer for a shorter form (first names, or initials).")
    if dsize < 2.6:
        problems.append(f"the date would be {dsize:.2f} mm; under 2.6 mm has not been tested")
    if problems:
        sys.exit("FAIL before building:\n  - " + "\n  - ".join(problems))

    from check_valentine import PIECES as VAL
    V = VAL[P["key"]]
    name, src = V["name"], HERE / P["key"]
    scad = src / f"{name}.scad"
    out.mkdir(parents=True, exist_ok=True)
    logs = out / "logs"
    logs.mkdir(exist_ok=True)
    env_path = str(ROOT / "assets" / "openscad_libs")
    import os
    os.environ["OPENSCADPATH"] = env_path
    D = ["-D", f'NAMES="{names}"', "-D", f'DATE="{date}"']

    # ---- 2. the lettering: the shipping part, and the one sunk into the body for the weld ----
    t0 = time.time()
    jobs = [subprocess.Popen(["openscad", *D, "-D", f'part="{P["text"]}"', "-o", str(out / f"{name}_{P['text']}.stl"), str(scad)],
                             stdout=open(logs / "text.log", "w"), stderr=subprocess.STDOUT),
            subprocess.Popen(["openscad", *D, "-D", f'part="{P["text"]}"', "-D", "EMB=0.05", "-o", str(logs / "u_text.stl"), str(scad)],
                             stdout=open(logs / "u_text.log", "w"), stderr=subprocess.STDOUT)]
    # the fixed parts sunk for the weld do not depend on the names: built once, kept in the
    # product's own logs/ (not committed), reused by every order after
    cache = src / "logs"
    cache.mkdir(exist_ok=True)
    need = [p for p in P["fixed"] if not (cache / f"u_{p}.stl").exists()]
    if need:
        print(f"first order on this machine: building the fixed parts for the weld ({', '.join(need)}), about 15 minutes")
        jobs += [subprocess.Popen(["openscad", "-D", f'part="{p}"', "-D", "EMB=0.05", "-o", str(cache / f"u_{p}.stl"), str(scad)],
                                  stdout=open(cache / f"u_{p}.log", "w"), stderr=subprocess.STDOUT) for p in need]
    codes = [j.wait() for j in jobs]
    if any(codes):
        sys.exit(f"FAIL: OpenSCAD stopped with an error. See {logs}/text.log")
    for log in (logs / "text.log", logs / "u_text.log"):
        bad = [line for line in log.read_text().splitlines() if "WARNING" in line or "ERROR" in line]
        if bad:
            sys.exit("FAIL: OpenSCAD warned while building the lettering:\n  " + "\n  ".join(bad[:5]))
    print(f"lettering built in {time.time() - t0:.0f} s")
    for p in P["fixed"]:
        shutil.copy(src / f"{name}_{p}.stl", out / f"{name}_{p}.stl")
    union = out / V["unions"][0]
    r = sh([sys.executable, TOOLS / "part_mesh.py", "union", union, *[cache / f"u_{p}.stl" for p in P["fixed"]], logs / "u_text.stl"],
           logs / "union.txt")
    if r.returncode or not union.exists():
        sys.exit(f"FAIL: the parts did not weld into one body. See {logs}/union.txt")

    # ---- 3. the product's own checks, on this order's files ---------------------------------
    from model_checks import run_checks
    cfg = dict(label=V["label"], note=V["note"], objects=V["objects"], unions=V["unions"],
               source=f"order/{name}.3mf", gate_args=["--wall", "0.8"], work=str(logs / "work"))
    read = lambda f: (logs / f).read_text() if (logs / f).exists() else ""
    # parts and gate first: a failed gate ends the order there, without the eight minutes of
    # slicing and rendering that follow (the first order through this tool failed its gate)
    run_checks(out, name, cfg, ["parts", "gate"])
    if "PARTS OK" not in read("parts.txt") or "PRODUCT GATE PASSED" not in read("gate.txt"):
        why = [line.strip() for line in (read("parts.txt") + read("gate.txt")).splitlines() if "FAIL" in line or "OPEN" in line]
        print("\nORDER FAIL at the first checks. Nothing goes to the buyer.\n  " + "\n  ".join(why[:8]) + f"\nLogs: {logs}")
        sys.exit(1)
    run_checks(out, name, cfg, ["3mf", "fidelity", "fragility"])
    flagged = re.search(r"flagged for review[^:]*:\s*(\d+)", read("fidelity.txt"))
    frag = re.search(r"FRAGILITY\s+(\d+) high.*?(\d+) watch", read("fragility.txt"))
    results = [
        ("parts closed, none overlap", "PARTS OK" in read("parts.txt")),
        ("product gate", "PRODUCT GATE PASSED" in read("gate.txt")),
        ("print file written", (out / f"{name}.3mf").exists()),
        ("print fidelity: nothing flagged", bool(flagged) and flagged.group(1) == "0"),
        ("fragility: nothing slender", bool(frag) and frag.group(1) == "0" and frag.group(2) == "0"),
    ]

    # ---- 4. the names as the slicer lays them down, for a person to read ---------------------
    picture = out / "names_as_sliced.png"
    if not a.no_picture:
        # as_printed.py's own steps, with the camera square on the front where the names are
        # (its single view is a three-quarter one, and its --views renders three)
        import as_printed as AP
        gcode = logs / "work" / "fid0" / "fidelity.gcode"
        colours = list(dict.fromkeys(c for _, c in V["objects"][0]))
        got = AP.meshes(str(gcode), logs / "as_printed", hidden=AP.HIDDEN | AP.INTERIOR_TYPES)
        parts = sum([["--part", f"{f}:{AP._rgb(colours[k] if k < len(colours) else '#9A9A9A')}"] for k, f in got.items()], [])
        sh([sys.executable, TOOLS / "blender_render.py", *parts, "-o", picture, "--samples", "64", "--no-cache",
            "--azimuth", "0", "--elevation", "6", "--resolution", "1600", "--timeout", "1800"], logs / "as_printed.txt")
        if picture.exists():
            from PIL import Image
            im = Image.open(picture)
            w, h = im.size      # the pedestal: the lower middle of the front view
            im.crop((int(w * 0.25), int(h * 0.60), int(w * 0.75), int(h * 0.95))).resize((1600, 1120), Image.LANCZOS) \
              .save(out / "names_as_sliced_closeup.png")
        results.append(("as-sliced picture rendered", picture.exists()))

    ok = all(v for _, v in results)
    print()
    for label, v in results:
        print(f"  {'ok  ' if v else 'FAIL'}  {label}")
    flags = [line.strip() for line in read("fidelity.txt").splitlines() if line.strip().startswith("FLAG")]
    if flags:
        print(f"\n  {len(flags)} places where the slice differs from the model (print fidelity):")
        for line in flags[:6]:
            print("    " + line[:150])
    f3 = out / f"{name}.3mf"
    if f3.exists():
        b = f3.read_bytes()
        print(f"\n  file: {f3}\n  {len(b)} bytes, MD5 {hashlib.md5(b).hexdigest()}")
    if ok:
        print(f"\nORDER PASS. Now look at {picture.name}: if the names read, the file can go out."
              if not a.no_picture else "\nORDER PASS (no picture made: render one and read the names before the file goes out).")
    else:
        print(f"\nORDER FAIL. Nothing goes to the buyer. Logs: {logs}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
