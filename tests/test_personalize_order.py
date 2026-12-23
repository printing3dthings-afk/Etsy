"""personalize.py: the checks that stop a personalised order before anything is built.

Grounded in the two real failures of 2026-12-21/22: the Standing Heart's names that did not
read, and "Christopher & Elizabeth", whose letters came out 3.23 mm and exported an open part.
The build itself needs OpenSCAD and takes minutes, so it is not run here; what is tested is
that the tool's idea of the layout is still the .scad's, and that it refuses the orders it must.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAL = ROOT / "openscad_models" / "valentine_2027"
sys.path.insert(0, str(VAL))

import personalize as P  # noqa: E402

_failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def test_layout_matches_the_real_orders():
    nw = P.PIECES["heart"]["NW"]
    lines, size, dsize = P.layout("Emma & James", "02.14.2027", nw)
    check(lines == ["Emma &", "James"] and abs(size - 4.6) < 1e-9, f"Emma & James: {lines} at {size}")
    check(abs(dsize - 3.2) < 1e-9, f"date beside two-line names should be 3.2 mm, got {dsize}")
    lines, size, _ = P.layout("Al & Jo", "02.14.2027", nw)
    check(lines == ["Al & Jo"] and abs(size - 6.0) < 1e-9, f"Al & Jo: {lines} at {size}")
    lines, size, _ = P.layout("Christopher & Elizabeth", "02.14.2027", nw)
    check(lines == ["Christopher &", "Elizabeth"] and abs(size - 42 / 13) < 1e-9,
          f"Christopher & Elizabeth: {lines} at {size}")


def test_layout_constants_are_still_the_scads():
    """layout() mirrors names2d() in the .scad by hand. If the .scad's lines change, this fails
    and layout() has to be brought back in step before another order is taken."""
    scad = (VAL / "standing_heart_v2" / "standing_heart_lantern_v2.scad").read_text()
    for line in ("NW = PW - 2 * 6 - 4;",
                 "ONE = min(6.0, NW / (len(NAMES) * 1.0));",
                 "TWO = len(AMP) > 0 && ONE < 3.6;",
                 "NSZ = TWO ? min(4.6, NW / (max(len(N1), len(N2)) * 1.0)) : ONE;",
                 "DSZ = min(TWO ? 3.2 : 3.8, (NW - 8) / (len(DATE) * 0.9));"):
        check(line in scad, f"the .scad no longer has: {line}")
    pw = re.search(r"^PW = (\d+);", scad, re.M)
    check(bool(pw) and int(pw.group(1)) - 16 == P.PIECES["heart"]["NW"], "NW is no longer PW - 16 = 42")
    check("op = OPEN" in scad, "the lettering no longer drops slivers (glow_out's op): the open-part bug can come back")


def test_characters_outside_the_font_are_caught():
    fonts = [f for f in P.PIECES["heart"]["fonts"] if f.exists()]
    check(bool(fonts), "no Montserrat file found to check characters against")
    if fonts:
        check(P.glyphs_missing(fonts, "Zoë & Łukasz 02.14.2027") == [], "accented Latin letters should be in the font")
        check(P.glyphs_missing(fonts, "你 & Jo") == ["你"], "a character the font lacks was not reported")


def _run(*args):
    return subprocess.run([sys.executable, str(VAL / "personalize.py"), *args], capture_output=True, text=True)


def test_refuses_before_building():
    with tempfile.TemporaryDirectory() as d:
        r = _run("heart", "Christopher Alexander & Elizabeth", "02.14.2027", "--out", d)
        check(r.returncode != 0 and "FAIL before building" in r.stderr and "1.83 mm" in r.stderr,
              f"letters under the tested size were not refused: {r.stderr[-300:]}")
        check(not any(Path(d).iterdir()), "a refused order still wrote files")
        r = _run("heart", "你 & Jo", "02.14.2027", "--out", d)
        check(r.returncode != 0 and "not in the font" in r.stderr, f"missing glyph not refused: {r.stderr[-300:]}")


def test_refuses_an_order_folder_inside_the_public_repo():
    r = _run("heart", "Al & Jo", "02.14.2027", "--out", str(ROOT / "openscad_models" / "_order_test"))
    check(r.returncode != 0 and "inside the public repository" in r.stderr, f"not refused: {r.stderr[-300:]}")
    check(not (ROOT / "openscad_models" / "_order_test").exists(), "the refused folder was created in the repo")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("PERSONALIZE ORDER TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("PERSONALIZE ORDER TESTS OK — layout matches the .scad, and bad orders stop before the build.")


if __name__ == "__main__":
    run()
