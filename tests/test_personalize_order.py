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


def test_swan_crown_layout_is_still_its_scads():
    """The Swan Crown (wired in 2026-12-23, as v2) shares the heart's formulas on a 56 mm band,
    with its own caps: the band is 15 mm tall, so one line stops at 5.6 mm and two at 4.0 mm."""
    sw = P.PIECES["swan"]
    check(sw["key"] == "swan_crown_v2", "the tool no longer builds the Swan Crown v2: v1's serif names do not read below about 5 mm")
    scad = (VAL / "swan_crown_v2" / "swan_crown_lantern_v2.scad").read_text()
    for line in ("NW = 56;",
                 "ONE = min(5.6, NW / (len(NAMES) * 1.0));",
                 "TWO = len(AMP) > 0 && ONE < 4.0;",
                 "NSZ = TWO ? min(4.0, NW / (max(len(N1), len(N2)) * 1.0)) : ONE;",
                 "DSZ = min(TWO ? 3.0 : 3.8, (NW - 8) / (len(DATE) * 0.9));"):
        check(line in scad, f"the Swan Crown v2 .scad no longer has: {line}")
    check((sw["NW"], sw["per"], sw["dtwo"], sw["dpad"], sw["dper"], sw["omax"], sw["tat"], sw["tmax"])
          == (56.0, 1.0, 3.0, 8, 0.9, 5.6, 4.0, 4.0), "the swan's numbers in PIECES are no longer the .scad's")
    # the rows that keep every letter on the plinth's upright face (its top is y = 14.4 in the
    # flat part): a tall letter is 1.12 of its size, so the top row's baseline plus that must fit
    check("line(N1, 9.8, NSZ, NSP, NFAT); line(N2, 4.7, NSZ, NSP, NFAT)" in scad and "line(DATE, TWO ? 1.0 : 2.4" in scad,
          "the swan's two-line rows moved: re-measure that the letters still end on the upright face")
    check(9.8 + 4.0 * 1.12 + 0.06 <= 14.4 and 8.0 + 5.6 * 1.12 <= 14.4, "the swan's largest letters no longer fit the band")
    check("op = OPEN" in scad, "the swan's lettering no longer drops slivers (glow_out's op)")
    lines, size, dsize = P.piece_layout(sw, "Emma & James", "02.14.2027")
    check(lines == ["Emma & James"] and abs(size - 56 / 12) < 1e-9 and abs(dsize - 3.8) < 1e-9,
          f"Emma & James on the swan: {lines} at {size}, date {dsize}")
    lines, size, dsize = P.piece_layout(sw, "Christopher & Elizabeth", "02.14.2027")
    check(lines == ["Christopher &", "Elizabeth"] and abs(size - 4.0) < 1e-9 and abs(dsize - 3.0) < 1e-9,
          f"Christopher & Elizabeth on the swan: {lines} at {size}, date {dsize}")
    lines, size, _ = P.piece_layout(sw, "Olivia & Henry", "02.14.2027")
    check(lines == ["Olivia & Henry"] and abs(size - 4.0) < 1e-9, f"14 characters should stay on one line at 4.0: {lines} at {size}")
    lines, size, _ = P.piece_layout(sw, "Al & Jo", "02.14.2027")
    check(abs(size - 5.6) < 1e-9, f"a short pair on the swan is capped at 5.6 mm, got {size}")
    # the heart's layout must not have moved when the formulas were shared
    check(P.piece_layout(P.PIECES["heart"], "Christopher & Elizabeth", "02.14.2027")[1] == 42 / 13,
          "the heart's letter size changed when the swan was added")


def test_swan_crown_v2_changes_only_the_names():
    """v2 is v1 with new lettering. Every other part is v1's file, byte for byte."""
    for part in ("frame", "glass", "art", "lid", "crown", "crown_shown"):
        a = VAL / "swan_crown" / f"swan_crown_lantern_{part}.stl"
        b = VAL / "swan_crown_v2" / f"swan_crown_lantern_v2_{part}.stl"
        check(a.exists() and b.exists() and a.read_bytes() == b.read_bytes(), f"the swan v2's {part} is not v1's file")


def test_swan_crown_wrap_numbers_come_from_its_build_sh():
    """The tool wraps the names with the radii and heights on build.sh's own line. If that line
    goes, the tool must not fall back to a guess."""
    k = dict(re.findall(r"\b(RI|RP|ZA|ZN)=([\d.]+)", (VAL / "swan_crown_v2" / "build.sh").read_text()))
    check(set(k) == {"RI", "RP", "ZA", "ZN"}, f"build.sh no longer gives RI, RP, ZA and ZN on one line: {k}")
    scad = (VAL / "swan_crown_v2" / "swan_crown_lantern_v2.scad").read_text()
    check("R     = 40;" in scad and "PANE  = 0.9;" in scad and k.get("RI") == "39.1", "RI is no longer R - PANE = 39.1")
    check("RP    = R + 4;" in scad and k.get("RP") == "44", "RP is no longer R + 4 = 44")
    check(all(f.exists() for f in P.PIECES["swan"]["fonts"]), "no Montserrat file to check the swan's names against")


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


def test_swan_refuses_a_line_over_14_characters():
    """ "Anne-Marie & Christopher-James" was built on 2026-12-23: 3.29 mm letters, every check
    passed, and the as-sliced picture did not read. The tool has to stop it before the build."""
    with tempfile.TemporaryDirectory() as d:
        r = _run("swan", "Anne-Marie & Christopher-James", "02.14.2027", "--out", d)
        check(r.returncode != 0 and "FAIL before building" in r.stderr and "3.29 mm" in r.stderr and "14 fit" in r.stderr,
              f"a 17-character line on the swan was not refused: {r.stderr[-300:]}")
        check(not any(Path(d).iterdir()), "a refused swan order still wrote files")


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
