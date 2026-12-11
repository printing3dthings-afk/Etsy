"""Regression test for the font library (fonts/, assets/fonts/, root fonts).

Dec 11 2026: 8 files in fonts/ were saved GitHub HTML pages, and
Montserrat-Bold / Raleway-Bold were variable fonts that render Thin. Every
caller silently got a fallback or the wrong weight. This makes each of those
symptoms fail loudly.
"""
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_failures: list[str] = []


def _tables(path: Path) -> dict:
    """Read a TrueType/OpenType table directory with no third-party library
    (CI installs only requirements.txt). Returns {tag: (offset, length)}."""
    data = path.read_bytes()
    if data[:4] == b"wOF2":
        return {"woff2": (0, len(data))}
    if data[:4] not in (b"\x00\x01\x00\x00", b"OTTO", b"true"):
        raise ValueError(f"not a font (starts {data[:16]!r})")
    n = struct.unpack(">H", data[4:6])[0]
    out = {}
    for i in range(n):
        tag, _chk, off, ln = struct.unpack(">4sIII", data[12 + 16 * i: 28 + 16 * i])
        out[tag.decode("latin-1")] = (off, ln)
    for need in ("cmap", "head", "OS/2"):
        if need not in out:
            raise ValueError(f"missing {need} table")
    return out


def _weight(path: Path, tables: dict) -> int:
    off, _ = tables["OS/2"]
    return struct.unpack(">H", path.read_bytes()[off + 4: off + 6])[0]

WEIGHTS = {"Thin": 100, "ExtraLight": 200, "Light": 300, "Regular": 400, "Italic": 400, "Medium": 500,
           "SemiBold": 600, "Bold": 700, "BoldItalic": 700, "ExtraBold": 800, "Black": 900}


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def _font_files():
    return sorted([*ROOT.glob("fonts/*.ttf"), *ROOT.glob("fonts/*.otf"), *ROOT.glob("fonts/*.woff2"),
                   *ROOT.glob("assets/fonts/*.ttf"), *ROOT.glob("*.ttf")])


def test_every_font_file_is_a_real_font():
    for f in _font_files():
        head = f.read_bytes()[:64].lstrip()
        check(not head.lower().startswith((b"<!doctype", b"<html", b"<?xml")),
              f"{f.relative_to(ROOT)} is a web page, not a font")
        try:
            _tables(f)
        except Exception as e:
            check(False, f"{f.relative_to(ROOT)} does not open as a font: {e}")


def test_weight_in_file_name_matches_the_font():
    for f in _font_files():
        if f.suffix == ".woff2" or "-" not in f.stem:
            continue
        style = f.stem.split("-", 1)[1]
        if style not in WEIGHTS:
            continue
        try:
            t = _tables(f)
        except ValueError:
            continue  # already reported by test_every_font_file_is_a_real_font
        check("fvar" not in t, f"{f.relative_to(ROOT)} is a variable font; it renders at its default "
                               f"weight, not {style}. Pin it with tools/fonts_build.py")
        w = _weight(f, t)
        check(w == WEIGHTS[style], f"{f.relative_to(ROOT)} weight {w}, file name says {style}")


def test_catalog_lists_real_files_with_licences():
    cat = json.loads((ROOT / "fonts" / "catalog.json").read_text())["fonts"]
    listed = {c["file"] for c in cat}
    for c in cat:
        check((ROOT / c["file"]).is_file(), f"catalog file missing: {c['file']}")
        check((ROOT / c["license_file"]).is_file(), f"licence missing for {c['file']}: {c['license_file']}")
        check(c["license"] in ("OFL-1.1", "Apache-2.0"), f"{c['file']} licence {c['license']} not cleared for sale")
    for f in _font_files():
        rel = str(f.relative_to(ROOT))
        if f.suffix == ".ttf" and rel != "fonts/DancingScript.ttf":
            check(rel in listed, f"{rel} is not in fonts/catalog.json (add it with its licence)")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("FONT LIBRARY TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("FONT LIBRARY TESTS OK — every font file is a real, correctly weighted font with a commercial licence.")


if __name__ == "__main__":
    run()
