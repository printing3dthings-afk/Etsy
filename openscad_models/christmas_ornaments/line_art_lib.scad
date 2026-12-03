// Shared pieces for the two line-art ornament sets (2026-12-03): Village Line Art and
// One-Line Christmas. Scott picked both from five forms after sending SliQ's "Christmas
// Ornaments Line Art" (MakerWorld 3354016) as the kind of thing he wants. That model is
// under a Standard Digital File License: these are our own drawings, our village and our
// motifs, not copies of its shapes.
//
// Sizes, and why:
// - Lines are 3.0 mm wide and 3.6 tall (outlines), 2.6 wide and 3.2 tall (detail). Each
//   one's cross-section is over 8 mm2, the size under which tools/fragility.py counts a long
//   run as a bar that snaps in the hand; line art is nothing but long runs, so every line is
//   built over it rather than explained away. The detail lines sit 0.4 lower than the
//   outlines, so a one-colour print still reads outline over detail in the light.
// - Every opening between two lines is 2.0 mm or more across: under that the slicer closes
//   it over (print_fidelity's FILLED) or leaves a hairline that fills with stringing.
// - Every height is on the 0.2 mm layer grid (DETAIL_STANDARD rule 2).
// - Each ornament is one body, flat on its back, every wall vertical: no supports.
include <BOSL2/std.scad>
include <../brand/obc_mark.scad>

OW = 3.0;  OH = 3.6;    // outline line: width, height
DW = 2.6;  DH = 3.2;    // detail line
LOOP_R = 5.5;           // hanging loop, outside radius
LOOP_HOLE = 2.4;        // its hole's radius: 4.8 across takes a hook or ribbon
MARK_H = 4.0;           // the maker's mark's cap height (snowflakes used 4.0 too)

// a line through points: corners rounded, ends round (a hull of two circles per segment;
// BOSL2's stroke() warns on this OpenSCAD, so it isn't used)
module ln(p, w = OW, closed = false) let (q = closed ? concat(p, [p[0]]) : p)
    for (i = [0 : len(q) - 2]) hull() { translate(q[i]) circle(d = w, $fn = 24); translate(q[i + 1]) circle(d = w, $fn = 24); }
// a smooth line through points (a cubic spline that passes through every one)
module curve(p, w = OW, closed = false, steps = 10) ln(smooth_path(p, splinesteps = steps, closed = closed), w, closed);
// a circular arc, centre c, radius r, from angle a0 to a1 (degrees)
function arc(c, r, a0, a1, n = 24) = [for (i = [0 : n]) let (a = a0 + (a1 - a0) * i / n) c + r * [cos(a), sin(a)]];
// a line round a circle
module ring(c, r, w = OW) translate(c) difference() { circle(r = r + w / 2, $fn = 96); circle(r = r - w / 2, $fn = 96); }

// the hanging loop, its bottom overlapping the point it hangs from (x, y)
module loop2d(x, y) translate([x, y + LOOP_R - 1.5]) difference() { circle(r = LOOP_R, $fn = 64); circle(r = LOOP_HOLE, $fn = 48); }

// the mark, cut into the back at (x, y): turned 180 from obc_mark's so it reads when the
// ornament is turned over on its loop, side to side (as name_ring.scad)
module mark_at(x, y) translate([x, y, 0]) rotate([0, 0, 180]) obc_engrave(MARK_H, 0.8, 0.15, ridges = false);

// the ornament: outline lines 3.6 tall, detail lines 3.2, the mark cut in the back
module ornament(mark) difference() {
    union() {
        linear_extrude(OH) children(0);
        linear_extrude(DH) children(1);
    }
    mark_at(mark[0], mark[1]);
}
