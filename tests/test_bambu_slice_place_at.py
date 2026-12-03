"""bambu_slice --at: one object placed by hand, checked against the P1S's real limits (2026-12-02).

The QR plaques are 230 mm wide: wider than the row layout's 12 mm margins allow. --at places one
object's front-left corner by hand and refuses a spot off the bed, in the front-left keep-out
corner, or under the prime tower. This proves both plaques' real placements pass and each bad
spot is refused.
"""
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import trimesh  # noqa: E402

import bambu_slice  # noqa: E402

_failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def _plaque(w, h):
    td = Path(tempfile.mkdtemp())
    p = td / "plaque.stl"
    m = trimesh.creation.box(extents=[w, h, 3])
    m.apply_translation([w / 2, h / 2, 1.5])
    m.export(p)
    return [[(p, "#F4F1EA")]]


def _refused(groups, at):
    try:
        bambu_slice.place_at(groups, at)
        return False
    except ValueError:
        return True


def test_real_plaques_place():
    for (w, h), at in (((230, 170), (13, 31)), ((230, 124), (13, 60))):
        try:
            (dx, dy, dz), = bambu_slice.place_at(_plaque(w, h), at)
            check(abs(dx - at[0]) < 1e-6 and abs(dy - at[1]) < 1e-6 and abs(dz) < 1e-6,
                  f"{w}x{h} at {at} placed at {(dx, dy, dz)}")
        except ValueError as e:
            _failures.append(f"{w}x{h} at {at} refused: {e}")


def test_bad_spots_refused():
    g = _plaque(230, 170)
    check(_refused(g, (13, 10)), "a plaque in the front-left keep-out corner was accepted")
    check(_refused(g, (13, 40)), "a plaque running under the prime tower (top at 210) was accepted")
    check(_refused(_plaque(250, 120), (13, 40)), "a plaque off the bed's right edge was accepted")
    check(_refused(g + _plaque(10, 10), (13, 31)), "--at accepted two objects")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("BAMBU SLICE PLACE-AT TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("BAMBU SLICE PLACE-AT TESTS OK -- the plaques' real spots pass; the keep-out, tower and bed edges are refused.")


if __name__ == "__main__":
    run()
