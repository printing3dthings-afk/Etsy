// Standing Heart Love Lantern (Valentine's 2027). Scott's brief, 2026-10-26;
// form 1 of five (../concepts/lantern_forms.jpg), picked with the Swan Crown.
//
// A heart standing in a pedestal over a battery LED tealight. Its front and
// back are thin glowing panes; the couple under the lamppost is built on the
// back of the front pane, the two swans on the back of the back pane, so unlit
// the heart is plain and lit the scenes show dark on the glow (Scott,
// 2026-10-26). The names and date are raised on the pedestal's front, where
// they read in daylight.
//
// Printed in one piece, upright, no supports, single colour (matte white).
// The base is open: it lifts off and goes back down over the light.

// ===== PERSONALISE: edit these two lines per order =========================
NAMES = "Emma & James";
DATE  = "02.14.2027";
// ============================================================================
// v2 (2026-12-21): the names. In v1 they were Playfair Display, grown 0.25, standing 1.0 out.
// Standing that far out of an upright wall, each letter's underside is cut back 1.6 mm by the
// face so it prints without supports (glow_out), and on letters under 5 mm tall that left
// bars with notches: the as-printed render of v1 shows "Emma & James" close to unreadable.
// v2 uses a bold sans with no hairlines, standing 0.6 out, so the cut-back is 1 mm and every
// stroke is thick enough to survive it. Everything else is v1, part for part.
FONT  = "Montserrat:style=ExtraBold";
FAT   = 0.0;        // no growing: the strokes are already 0.7 mm and more at these sizes
RELIEF = 0.6;       // how far the names stand out of the pedestal
// The date is smaller than the names (3.2 on two-line names), and there its strokes are 0.4 to
// 0.53 wide once cut back: the slice dropped ten slivers of them (print_fidelity, 2026-12-21,
// all in the date, 0.05 to 0.14 mm3 each). Grown 0.12 a side they clear a bead.
DFAT   = 0.12;
// And it stands 0.4 out, not 0.6: the cut-back under each stroke is then 0.64, which leaves
// the digits' bottoms (the as-printed render at 0.6 showed them soft).
DRELIEF = 0.4;
// Slivers under 0.16 mm wide are dropped from every step of the lettering (glow_out's op). Without
// it "Christopher & Elizabeth" exported open: its two h's each kept a sliver joined at a point.
OPEN = 0.08;

part = "all";       // frame | glass | art | lip | text | all | union
EMB  = 0;           // for the gate's one-body union: parts sink this far into each other
SH   = 1.6;         // relief undersides climb 1.6 per 1 out (58 deg); see the hex lantern
$fa = 3; $fs = 0.4;

include <../../christmas_lanterns/lantern_scenes.scad>    // SW, glow_out, glow_clean
include <../../christmas_village/relief_lib.scad>         // art_in
include <../../brand/obc_mark.scad>
include <../valentine_scenes.scad>

// ---- size ------------------------------------------------------------------------------------
HW   = 104;         // the heart's width
ZT   = 20;          // its point's height; the pedestal swallows the point
D    = 26;          // half its depth: 52 front to back
PANE = 0.9;         // the glowing panes: two lines
RIM  = 3.0;         // the heart's side wall
LIP  = 1.0;         // the outline standing out of front and back, read in daylight
LIPW = 2.4;
ART_D = 2.0;        // the scenes, out of the back of the pane: 2.9 mm in all
PW = 58; PD = 60;   // the pedestal's foot: 53 x 55 inside, 48 behind the ledge
PS = 18;            // its upright band, where the names go
ZH = 38;            // its shoulders meet the heart here: their insides lean 41 deg
PT = 2.4;           // its walls
LEDGE = 7;          // a shelf inside its front, on the plate, for the maker's mark

HR = HW * 0.28;  HC = HW / 2 - HR;  HZ = ZT + HW * 0.68;    // the heart's lobes: radius, centres
RI = HR - RIM;

module heart_outer() translate([0, ZT]) heart2(HW);
// The hollow's ceiling is one tent, its peak at the notch, its sides rising TS
// per 1 (58 deg) from the heart's side walls. A tent per lobe looked better on paper and was not printable:
// the two met in a valley under the notch that ran pane to pane in mid-air,
// and the slicer could only prop it up or bridge it (2026-10-26). One peak
// has no valley: every part of the ceiling leans down to a wall. The outside
// stays round; slots (below) keep the panes thin above the tent.
TS = 1.6;
CZ = HZ + sqrt(RI * RI - HC * HC);    // the notch, inside
module tents() polygon([[-300, CZ - 300 * TS], [0, CZ], [300, CZ - 300 * TS]]);
module inner2d() offset(delta = -RIM) heart_outer();
module cavity2d() intersection() { inner2d(); tents(); }
// Above the tent the hollow carries on only as slots behind each pane, each
// SHC up per 1 in, so the panes stay thin right up to the lobes' curve (a
// heart lit everywhere, not an M): the first version stopped the hollow at
// the tent and the lobes' tops showed dark (2026-10-26). Where a slot's
// ceiling meets the tent the two make a crease shallower than either; at
// 50 deg tent and 63 deg slots it ran at 39 deg and the slicer propped it up.
// 58 and 72 keep every crease over 50.
SHC = 3.0;
module cap2d() difference() { inner2d(); cavity2d(); }
// One exact solid per side: the cap, less what lies within SHC per 1 in of
// its top, measured in from the pane (a shear in z), so no stack of slices.
// SLOT deep at most: that is enough for the flame to see every point of the
// panes, and slots any deeper met in the middle in a ridge too shallow to
// print (the slicer propped up everything above it).
SLOT = 12;
module slots() for (sd = [-1, 1]) intersection() {
    xz(sd < 0 ? -(D - PANE) : D - PANE - SLOT, sd < 0 ? -(D - PANE) + SLOT : D - PANE) cap2d();
    multmatrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, sd * SHC, 1, -SHC * (D - PANE)], [0, 0, 0, 1]]) xz(-D - 40, D + 40) cap2d();
}

// a 2D shape in (x, z) as a prism through the heart's depth
module xz(h0, h1) translate([0, h1, 0]) rotate([90, 0, 0]) linear_extrude(h1 - h0) children();
// on the front face: (u, v) -> (x, z), local z out of the face (-y)
module on_front(d = D) translate([0, -d, 0]) rotate([90, 0, 0]) children();
module on_back(d = D) translate([0, d, 0]) rotate([90, 0, 180]) children();
module above(z) intersection() { children(); translate([-300, z]) square([600, 300]); }

// ---- the pedestal --------------------------------------------------------------------------
module rrect(w, d, r) offset(r = r) square([w - 2 * r, d - 2 * r], center = true);
module slice(z) intersection() { children(); translate([-200, -200, z]) cube([400, 400, 0.01]); }
module ped_outer() hull() { linear_extrude(PS) rrect(PW, PD, 6); slice(ZH) xz(-D, D) heart_outer(); }
module ped_inner() hull() {
    translate([0, 0, -1]) linear_extrude(PS + 1) rrect(PW - 2 * PT, PD - 2 * PT, 6 - PT);
    slice(ZH) xz(-D + PANE, D - PANE) cavity2d();
}

// ---- frame ---------------------------------------------------------------------------------
module hollow() { ped_inner(); intersection() { xz(-D + PANE, D - PANE) cavity2d(); translate([-200, -200, ZH - 0.01]) cube(400); } slots(); }
module heart_shell() difference() { intersection() { xz(-D, D) heart_outer(); translate([-200, -200, ZH - 0.5]) cube(400); } hollow(); }
module ledge() translate([-14, -PD / 2 + PT - 0.5, 0]) cube([28, LEDGE + 0.5, PT]);
module frame_raw() { difference() { ped_outer(); hollow(); } heart_shell(); ledge(); }
module frame() difference() {
    frame_raw();
    glass_region();
    // the maker's mark under the ledge, read tipped back (obc_mark.scad)
    translate([0, -PD / 2 + PT + LEDGE / 2, 0]) obc_engrave(4.4, 0.8, 0.15, ridges = false);
}
// the panes: where the hollow comes within PANE of the faces
module glass_region() intersection() { heart_shell(); xz(-D - 1, D + 1) above(ZH) inner2d(); }
module glass() glass_region();

// ---- inside the panes: the scenes, hidden until lit ---------------------------------------
PANE_IN = 1.0;      // scenes stay this far inside the pane's edge
module front_scene() intersection() { offset(delta = -PANE_IN) above(ZH) inner2d(); translate([0, ZH + 4]) couple_lamppost(64, 62); }
module back_scene()  intersection() { offset(delta = -PANE_IN) above(ZH) inner2d(); translate([0, ZH + 14]) swans_heart(78, 60); }
module art() {
    on_front() translate([0, 0, -PANE + EMB]) art_in(ART_D, 4) glow_clean() front_scene();
    on_back() translate([0, 0, -PANE + EMB]) art_in(ART_D, 4) glow_clean() mirror([1, 0]) back_scene();
}

// ---- outside: the outline lip and the names -------------------------------------------------
module lip2d() above(ZH + 0.5) difference() { heart_outer(); offset(delta = -LIPW) heart_outer(); }
module lip() { on_front() translate([0, 0, -EMB]) glow_out(LIP, 2) lip2d(); on_back() translate([0, 0, -EMB]) glow_out(LIP, 2) lip2d(); }
// The names fitted to the flat of the front, NW wide between its rounded corners. A pair too
// long for 3.6 mm letters on one line breaks after the "&" onto two. Spaced 1.08, the date
// 1.25, cleaned with letter_clean (closes only gaps under 0.4, drops only strokes under 0.4).
NW = PW - 2 * 6 - 4;
function sub(s, a, b) = b < a ? "" : chr([for (i = [a : b]) ord(s[i])]);
AMP = search("&", NAMES);
// Montserrat ExtraBold runs about 0.98 of its size a letter at spacing 1.08 (measured:
// "Emma & James" at 4.02 came out 47.3 wide), so 1.0 a letter and 0.9 a figure.
ONE = min(6.0, NW / (len(NAMES) * 1.0));
TWO = len(AMP) > 0 && ONE < 3.6;
N1 = TWO ? sub(NAMES, 0, AMP[0]) : NAMES;
N2 = TWO ? sub(NAMES, AMP[0] + 2, len(NAMES) - 1) : "";
NSZ = TWO ? min(4.6, NW / (max(len(N1), len(N2)) * 1.0)) : ONE;
DSZ = min(TWO ? 3.2 : 3.8, (NW - 8) / (len(DATE) * 0.9));
// Names under 4.4 mm get the date's treatment (2026-12-22). At 3.8 and 3.2 mm the slice dropped
// strokes 0.47 to 0.54 mm wide (print_fidelity: 3 flags on "Elizabeth & Nathaniel", 15 on
// "Christopher & Elizabeth"), while the date beside them, the same size but grown and set back,
// lost nothing. So small names are grown SFAT a side, stand SRELIEF out like the date, and are
// spaced a little wider so the growth does not run one letter into the next.
SFAT = 0.06; SRELIEF = 0.4; SSP = 1.12;
SMALL = NSZ < 4.4;
NFAT = SMALL ? SFAT : FAT;
NREL = SMALL ? SRELIEF : RELIEF;
NSP = SMALL ? SSP : 1.08;
module names2d(which = "names") {
    module line(t, y, sz, sp = 1.08, fat = FAT) translate([0, y]) offset(r = fat)
        text(t, size = sz, font = FONT, halign = "center", valign = "baseline", spacing = sp);
    // which = "names" | "date": the date stands less far out than the names (DRELIEF)
    if (which == "names") { if (TWO) { line(N1, 12.0, NSZ, NSP, NFAT); line(N2, 6.8, NSZ, NSP, NFAT); } else line(NAMES, 9.6, NSZ, NSP, NFAT); }
    else line(DATE, TWO ? 2.4 : 3.6, DSZ, 1.25, DFAT);
}
module text_part() on_front(PD / 2) translate([0, 0, -EMB]) { glow_out(NREL, 2, lc = true, op = OPEN) names2d("names"); glow_out(DRELIEF, 2, lc = true, op = OPEN) names2d("date"); }

// ---- parts ---------------------------------------------------------------------------------
// The colour parts stand clear of the body, so the parts check sees them
// disjoint; for the gate's union (EMB > 0) they sink in instead.
module clear() if (EMB > 0) children(); else difference() { children(); frame_raw(); glass_region(); }
module the(p) {
    if (p == "frame") frame();
    else if (p == "glass") glass();
    else if (p == "art") clear() art();
    else if (p == "lip") clear() lip();
    else if (p == "text") clear() text_part();
}
PARTS = ["frame", "glass", "art", "lip", "text"];
COLS  = ["#B8323F", "#F4F1EA", "#7A1F2B", "#F4F1EA", "#D4A64A"];
if (part == "all") for (i = [0 : len(PARTS) - 1]) color(COLS[i]) the(PARTS[i]);
else if (part == "union") union() for (p = PARTS) the(p);
else the(part);
