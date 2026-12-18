// Fold-Flat Market Stall: the hinge coupon (2026-12-02). Print this BEFORE the stall.
//
// Scott picked form 1, the Awning Stall (2026-12-02). It prints flat as one piece, as a net:
// floor, counter front, back wall, two side walls and awning, joined by print-in-place
// hinges. It folds up into the stall and back down flat to store. Every hinge is the joint
// below, so it is tested first (mechanism handbook, section 7, step 5).
//
// The joint: the Fold Stand v4 prop hinge Scott passed ("It works well", 2026-11-14), on a
// panel edge. Panel A has two ears; panel B has a tab between them, on the same axis. Cones on
// the ears' inner faces sit in sockets in the tab's ends. The cone grows from 2.0 to 2.7 in a
// 4.0 knuckle: stall_calc.py failed the 2.0 cone against the 3x rule here.
// The axis sits 1 mm above the panels' top face, so B folds up 90 and on to 180, flat on A,
// without hitting it.
//
// Three hinges on one plate, cone gap 0.35 / 0.45 / 0.55 (1 / 2 / 3 dots on panel A). 0.45 is
// the tested gap. Scott: fold each to 90 and to 180 and back, and tell me which turns freely
// with the least wobble.

T = 3;                  // panel thickness
KR = 4.0;               // knuckle radius
AXZ = KR;               // axis height: the knuckle's foot is on the bed
CONE_R = 2.7;
CONE_A = 50;            // half-angle: the cone's underside is 40 off vertical as it prints
SIDE_GAP = 0.4;         // ear face to tab end
RADIAL_GAP = 0.5;       // a knuckle's sweep to the other panel
TD = 35;                // teardrop flanks under the knuckles, off vertical
HL = 24;                // hinge length
EAR = 6;                // each ear's length
TILE = 16;              // each panel's depth from the axis
DOT_D = 0.6;            // the variant dots, cut into panel A's top
MARK_W = 20;            // the OBC mark's width, on panel B's top
MARK_UP = 0.6;          // how far it stands up: three layers
GAPS = [0.35, 0.45, 0.55];
PITCH = HL + 8;
$fn = 72;

module yz(h) rotate([90, 0, 90]) linear_extrude(height = h, center = true) children();   // 2D (y, z), along x

// the knuckle, 2D (y, z): a circle round the axis, a teardrop under it to the bed
module knuckle2d() intersection() {
    hull() { translate([0, AXZ]) circle(r = KR, $fn = 96); translate([0, AXZ - KR / sin(TD)]) square(0.01, center = true); }
    translate([-1000, 0]) square(2000);
}
// the farthest any knuckle reaches from the axis (its teardrop's corners on the bed)
SWEEP = let(d = AXZ, w = (KR / sin(TD) - d) * tan(TD)) sqrt(d * d + w * w);
CUT = SWEEP + RADIAL_GAP;

module cone(dir, grow = 0) let(dr = grow / cos(CONE_A))
    rotate([0, dir * 90, 0]) translate([0, 0, grow > 0 ? -1 : 0])
        cylinder(h = (CONE_R + dr) / tan(CONE_A) + (grow > 0 ? 1 : 0), r1 = CONE_R + dr + (grow > 0 ? tan(CONE_A) : 0), r2 = 0, $fn = 64);

// one hinge: panel A (-y) with the ears and cones, panel B (+y) with the tab and sockets
module panel_a(gap, dots) difference() {
    union() {
        translate([-HL / 2, -TILE, 0]) cube([HL, TILE - CUT, T]);                       // the panel, cut back from the axis
        for (s = [-1, 1]) translate([s * (HL / 2 - EAR / 2), 0, 0]) yz(EAR) knuckle2d();   // the ears
        for (s = [-1, 1]) translate([s * (HL / 2 - EAR / 2), -CUT / 2 - 0.01, 0])          // each ear to the panel
            translate([-EAR / 2, -CUT / 2, 0]) cube([EAR, CUT / 2 + 0.5, T]);
        // the cones, on the ears' inner faces, pointing at the tab
        for (s = [-1, 1]) translate([s * (HL / 2 - EAR), 0, AXZ]) cone(-s);
    }
    for (i = [0 : dots - 1]) translate([-HL / 2 + 4 + i * 4, -TILE + 4, T - DOT_D]) cylinder(r = 1.2, h = 1);
}
TAB = HL - 2 * EAR - 2 * SIDE_GAP;
module panel_b(gap) difference() {
    union() {
        translate([-TAB / 2, 0, 0]) cube([TAB, TILE, T]);                                 // under the tab
        translate([-HL / 2, CUT, 0]) cube([HL, TILE - CUT, T]);                          // the panel, clear of the ears' sweep
        yz(TAB) knuckle2d();                                                             // the tab
    }
    // the sockets: the cones grown so their faces stand `gap` off
    for (s = [-1, 1]) translate([s * (HL / 2 - EAR), 0, AXZ]) cone(-s, gap);
}
// maker's mark, raised 0.6 on panel B's top (2026-12-18: the coupon had none, and every print carries
// OBC). The shop's approved print vector (openscad_models/OBC.svg) at its own 20 mm width. It is
// raised, not cut in: cut in, the islands inside the letters measured 1.10 to 1.15 mm against the
// gate's 1.2 mm wall floor, as plain text and as this vector. Raised, the thinnest thing is a
// letter's own stroke. B's top stands 2 mm off A's when folded flat, so 0.6 clears.
module mark() translate([0, (CUT + TILE) / 2, T - 0.01]) linear_extrude(MARK_UP + 0.01)
    resize([MARK_W, 0], auto = true) import("../../../OBC.svg", center = true);

echo(SWEEP = SWEEP, CUT = CUT, TAB = TAB, CONE_H = CONE_R / tan(CONE_A));

part = "all";   // a | b | all
for (k = [0 : 2]) translate([(k - 1) * PITCH, 0, 0]) {
    if (part != "b") panel_a(GAPS[k], k + 1);
    if (part != "a") { panel_b(GAPS[k]); mark(); }
}
