include <BOSL2/std.scad>
use <../brand/obc_mark.scad>

// ============================================================
// Plush Polar Bear ornament (Printmas 2026; form 1 of 5, "Sitting Bear with a
// scarf", Greg's call for Scott, 2026-12-02 6 PM).
// A seated polar bear cub, printed upright, so most of what you see is side wall:
// the slicer's fuzzy skin (Scott's approved 0.12 / 0.18, outer walls only) turns
// that wall into "fur". Fuzzy skin never touches tops and bottoms, so a flat
// face-up ornament would only have been fuzzy round its edge.
//
// Four parts, by what the slicer does to them:
//   fur     white, fuzzy skin ON  (body, head, ears, arms, feet, tail)
//   muzzle  white, fuzzy skin OFF (the smooth face)
//   eyes    black (eyes and nose), inlaid into the muzzle and head
//   scarf   red, smooth: a knitted-rib scarf with a hanging tail
//   (the hanging loop is part of the fur)
// Faces -Y. Sits flat on its base; no supports: every underside slopes at
// 45 degrees or less, using `under()` (each part is hulled down toward the
// body's axis, so its underside is a slope, not a ledge).
//
//   part = fur | muzzle | eyes | scarf | union | union_mono (one colour) | (one body, for the gates) | all
// ============================================================

part = "all";
$fa = 3;
$fs = 0.35;

// ---------- the skeleton (mm) ----------
BODY_H = 25;            // seat to neck
HEAD_Z = 35;            // head centre
HEAD_R = 12.5;
NECK_R = 9.8;
OY = 0.88;              // everything round is a little shallower front to back
eps = 0.01;

// a slope under any blob: hulled with a copy moved `d` toward the axis and 2 d
// down (27 degrees off vertical). Its underside is then never steeper than that.
// At exactly 45 the gate's slicer still put support under every one (2026-12-02:
// 13,433 support moves), as on the Dumpling Bun; at 1.5 down per 1 in, 930 were left.
module under(d, p) hull() { children(); translate([-p.x, -p.y, 0] / max(norm([p.x, p.y]), eps) * d + [0, 0, -2 * d]) children(); }

// ---------- the body: a seated pear, flat on the bed ----------
body_ctrl = [[14.0, 0], [15.6, 3.5], [16.2, 8], [15.2, 14], [12.6, 20], [NECK_R, BODY_H], [NECK_R - 0.4, BODY_H + 3]];
body_prof = smooth_path(body_ctrl, method="corners", size=3, splinesteps=10);
module body() scale([1, OY, 1]) rotate_extrude() polygon(concat([[0, 0]], body_prof, [[0, BODY_H + 3]]));

module head() translate([0, 0, HEAD_Z]) scale([1, 0.94, 0.92]) sphere(r = HEAD_R);

EAR = [9.0, 1.0, HEAD_Z + 9.5];
module ears() for (s = [-1, 1]) let(p = [s * EAR.x, EAR.y, EAR.z])
    under(2.2, p) translate(p) scale([1, 0.7, 1]) sphere(r = 4.2);

// the muzzle: a soft oval snout, its underside sloped into the chin
MUZ = [0, -10.2, HEAD_Z - 1.7];   // 1.5 higher than first drawn: lower, its chin slope hid the front of the scarf (render, 2026-12-02)
// the chin's slope ends inside the scarf (d 4): at d 3 it ended 0.8 mm in front of it, a ledge
module muzzle_solid() under(4.0, [0, -1, 0]) translate(MUZ) scale([1.15, 0.9, 0.82]) sphere(r = 5.6);

// arms: shoulder to a paw resting on the belly
module arms() for (s = [-1, 1]) {
    sh = [s * 12.0, -1.5, 21.5]; paw = [s * 7.0, -12.6, 11.0];
    under(3.0, [s, -1, 0]) hull() { translate(sh) sphere(r = 4.6); translate(paw) scale([1, 0.85, 0.9]) sphere(r = 4.2); }
}

// feet: two soft domes poking forward, sitting on the bed
module feet() for (s = [-1, 1]) intersection() {
    translate([s * 8.2, -11.8, 2.2]) scale([0.78, 1, 0.62]) sphere(r = 7.4);
    translate([-50, -50, 0]) cube([100, 100, 30]);
}

// the tail runs down to the bed behind: hung on the body, its underside drew support
module tail() hull() { translate([0, 13.2, 6.5]) sphere(r = 3.2); translate([0, 11, 0]) cylinder(r = 3, h = 0.1); }

// clipped at the bed: the steeper slopes reach below z 0 under the tail (2026-12-02)
// the fur's collar: a slope 1.5 down per 1 in that carries the scarf's flat underside
module collar() let(z0 = SC_Z - SC_H / 2) scale([1, OY, 1])
    rotate_extrude($fn = 176) polygon([[SC_IN, z0 - 1.5 * (SC_OUT - SC_IN)], [SC_OUT, z0], [SC_IN, z0]]);
module fur_solid() intersection() { union() { body(); head(); ears(); arms(); feet(); tail(); collar(); } translate([-60, -60, 0]) cube([120, 120, 80]); }

// ---------- the scarf: knitted ribs, a tail down the chest ----------
SC_Z = BODY_H + 0.6;    // scarf centre height (it hides the neck seam)
SC_IN = NECK_R - 0.6;   // tucked into the neck
SC_OUT = 13.0;
SC_H = 5.6;             // band height at the outer face
// cross-section: a flat underside resting on the fur's collar (below), an upright knitted
// face, a rounded top falling back into the neck. The slope under the scarf is fur, not
// scarf: in red it added ~29 layers of colour changes (2026-12-02 slices).
sc_sec = [[SC_IN, SC_Z - SC_H / 2], [SC_OUT, SC_Z - SC_H / 2], [SC_OUT, SC_Z + SC_H / 2 - 1.2],
          [SC_OUT - 1.2, SC_Z + SC_H / 2], [SC_IN, SC_Z + SC_H / 2 + 1.0]];
RIBS = 32;              // knitted ribs: upright grooves 0.6 wide, 0.5 deep (DETAIL_STANDARD floor).
                        // 44 left 1.0 mm ridges between them, under the 1.2 wall floor; 32 leaves about 1.8
module scarf_band() scale([1, OY, 1]) difference() {
    rotate_extrude($fn = 176) polygon(sc_sec);
    // each groove's top runs out to the surface at 60 degrees: square-topped, the
    // 32 little ceilings each drew support from the bed (2026-12-02, z 1-27)
    for (i = [0 : RIBS - 1]) rotate([0, 0, i * 360 / RIBS]) let(z0 = SC_Z - SC_H / 2 + 0.4, l = SC_H - 2.4) hull() {
        translate([SC_OUT - 0.5, -0.3, z0]) cube([2, 0.6, l]);
        translate([SC_OUT + 0.05, -0.3, z0 + l + 0.9]) cube([2, 0.6, 0.01]);
    }
}
// the tail hangs down the chest on the bear's left, lying on the body; its foot
// is cut at 45 degrees, and two fringe grooves end it. It ends above the paw: run
// down to z 9.5 it went behind the paw and read as a tangle (first render, 2026-12-02)
TAIL_X = 5.0;
// bot 20: at 15.5 it cost ~22 more layers of colour changes
module scarf_tail() let(top = SC_Z - 1, bot = 20.0) difference() {
    hull() {
        // the same offset from the chest all the way down: set 1.2 further in at the top, its
        // outer face met the lower one at an acute edge 0.1 mm thick (wall check, 2026-12-02)
        translate([TAIL_X, -body_r(top) * OY - 0.6, top]) rotate([0, 0, -12]) cube([7, 2.6, eps], center = true);
        translate([TAIL_X + 1.2, -body_r(bot + 2) * OY - 0.6, bot + 2]) rotate([0, 0, -12]) cube([7, 2.6, eps], center = true);
        // an upright 1.5 mm at the outer foot before the slope: without it the foot was a
        // knife edge, 0.1 mm thick at the outer face (wall check, 2026-12-02)
        translate([TAIL_X + 1.2, -body_r(bot + 2) * OY - 0.6, bot + 0.5]) rotate([0, 0, -12]) cube([7, 2.6, eps], center = true);
        translate([TAIL_X + 1.2, -body_r(bot + 2) * OY + 1.6, bot - 2.9]) rotate([0, 0, -12]) cube([7, 0.6, eps], center = true);
    }
    // fringe cuts, their tops pointed (a flat 0.6 ceiling draws support)
    for (dx = [-1.6, 1.6]) hull() {
        translate([TAIL_X + 1.2 + dx, -body_r(bot) * OY - 3, bot - 1]) cube([0.6, 6, 3.5]);
        translate([TAIL_X + 1.5 + dx, -body_r(bot) * OY - 3, bot + 3.0]) cube([0.01, 6, 0.01]);
    }
}
function body_r(z) = let(i = [for (k = [0 : len(body_prof) - 2]) if (body_prof[k].y <= z && body_prof[k + 1].y >= z) k])
    len(i) == 0 ? NECK_R : let(a = body_prof[i[0]], b = body_prof[i[0] + 1], t = (z - a.y) / max(b.y - a.y, eps)) a.x + t * (b.x - a.x);

// the hanging loop: a ring standing on the crown, in white as part of the fur. In red it cost ~50 layers of colour changes at the top
// (first slice: 5 h 24 m, 93 g, mostly purge).
LOOP_Z = HEAD_Z + HEAD_R * 0.92 + 2.6;
// Its hole is a teardrop, pointed at the top: a round hole's flat ceiling drew
// support in the gate's slice (z 48-50, 2026-12-02). The point still takes a hook.
module teardrop2d(r) hull() { circle(r = r, $fn = 40); translate([0, r * 2]) circle(r = 0.01, $fn = 4); }   // 30 degrees off vertical
// A stem 8 x 3 runs from the ring down into the head: without it the fur between the
// ring's curve and the dome came out as wedges too thin to print (print_fidelity, 31 mm3
// dropped at z 44-45.4, 2026-12-02).
module loop() union() {
    translate([0, 0, LOOP_Z]) rotate([90, 0, 0]) translate([0, 0, -1.5])
        linear_extrude(3) difference() { circle(r = 5.1, $fn = 64); teardrop2d(2.2); }
    translate([-4, -1.5, HEAD_Z + 6]) cube([8, 3, LOOP_Z - 2.6 - (HEAD_Z + 6)]);
}

module scarf_solid() union() { scarf_band(); scarf_tail(); }

// ---------- eyes and nose (black) ----------
EYE_Y = -9.6;           // flush with the face: at -10.4 they stood 0.8 proud and their round undersides drew support
module eyes_solid() {
    for (s = [-1, 1]) translate([s * 4.6, EYE_Y, HEAD_Z + 2.6]) scale([0.9, 0.6, 1.15]) sphere(r = 1.7);
    // the nose, flush with the muzzle: proud, it needed a slope under it that added ~12 black layers
    translate([0, -13.75, MUZ.z + 1.6]) scale([1.4, 0.75, 0.9]) sphere(r = 1.7);
}

// the one-colour print's eye and nose sockets, hooded as on the Dumpling Bun: each hulled
// with a copy moved out and 1.5x up, so its ceiling rises to the opening. Plain, the
// sockets' ceilings drew 2,615 support moves (2026-12-02)
module eyes_hooded() for (i = [0 : 2]) hull() { eye_i(i); translate([0, -1.6, 2.4]) eye_i(i); }
module eye_i(i) if (i < 2) translate([(i * 2 - 1) * 4.6, EYE_Y, HEAD_Z + 2.6]) scale([0.9, 0.6, 1.15]) sphere(r = 1.7);
    else translate([0, -13.75, MUZ.z + 1.6]) scale([1.4, 0.75, 0.9]) sphere(r = 1.7);

// ---------- the parts, each minus whatever sits in front of it ----------
module mark() translate([0, 0, -eps]) obc_engrave(5, depth = 0.8);
module scarf_part() scarf_solid();
module eyes_part() difference() { eyes_solid(); scarf_solid(); }
module muzzle_part() difference() { muzzle_solid(); eyes_solid(); scarf_solid(); }
// the loop is part of the fur: as its own white part, the slicer left gaps along the
// seam between them (print_fidelity: 129 mm3 dropped at z 41-45, 2026-12-02)
module fur_part() difference() { union() { fur_solid(); loop(); } muzzle_solid(); eyes_solid(); scarf_solid(); mark(); }

echo(SIZE_HINT = [2 * 16.2, 2 * 16.2 * OY, LOOP_Z + 5.1]);

if (part == "fur") fur_part();
else if (part == "muzzle") muzzle_part();
else if (part == "eyes") eyes_part();
else if (part == "scarf") scarf_part();
else if (part == "sockets") eyes_hooded();   // the one-colour sockets, for the wall check's detail skip
// the one-colour print (NOT YET PASSING, 2026-12-02): no eyes part, the eyes and nose are
// hooded dimples. 0 supports, but the dimples' rims read 1.02 mm on the wall check
else if (part == "union_mono") difference() { union() { fur_solid(); muzzle_solid(); scarf_solid(); loop(); } eyes_hooded(); mark(); }
else if (part == "union") difference() { union() { fur_solid(); muzzle_solid(); eyes_solid(); scarf_solid(); loop(); } mark(); }
else {
    color("#F4F1EA") fur_part();
    color("#ECE6DC") muzzle_part();
    color("#24201F") eyes_part();
    color("#C62F3A") scarf_part();
}
