// Village Line Art ornaments (2026-12-03), a set of six: our Victorian Christmas village's
// buildings drawn as line art, each standing in a bank of snow, a loop at the top. Scott
// picked this form (1 of 5) with One-Line Christmas (2). Sizes and rules: ../line_art_lib.scad.
//
// The six, from the village (openscad_models/christmas_village/victorian/):
//   1 cottage        gable, chimney, arched door, two cross-barred windows, a round gable window
//   2 church         the bell tower and spire at the centre, its belfry arch, lancet windows in
//                    the aisles either side
//   3 clock tower    the square tower with its clock, a pyramid roof, the round drum with
//                    arched windows round its foot
//   4 Santa's workshop  sawtooth hall roofs, the crenellated gatehouse with a wreath over its
//                    doors, a turret with a cone at each end, a flag
//   5 toy shop       the gabled shop with its big shop window and the round corner tower
//                    under its flared cone, a flag over the gable
//   6 townhouse      three storeys, the bow window up its front under a bell cone, a door with
//                    a fanlight, the mansard with a dormer and two chimneys
//
// Every window, wreath and clock is joined to a wall by a sill, a string course or a post:
// a shape floating inside a wall would print as a loose piece. The snow bank carries the
// mark, cut into its back.
//
// design = 1..6     part = "art" (one design) | "all" (preview)
include <../line_art_lib.scad>

design = 1;
part = "art";

// the snow bank, solid, y 0 to about 7.5, hw either side of the centre
module snow(hw) offset(r = 1.2, $fn = 24) offset(delta = -1.2)
    polygon(concat([[-hw, 0], [hw, 0]], [for (x = [hw : -1 : -hw]) [x, 7.5 + 1.0 * cos(x * 360 / 18)]]));

// an arched opening: sides at x0 and x1 from y0 up to y1, a half-round head; open at the foot
function arch(xa, xb, y0, y1) = let (x0 = min(xa, xb), x1 = max(xa, xb))
    concat([[x0, y0]], arc([(x0 + x1) / 2, y1], (x1 - x0) / 2, 180, 0), [[x1, y0]]);
// a pointed (lancet) head instead
function lancet(x0, x1, y0, y1, tip) = [[x0, y0], [x0, y1], [(x0 + x1) / 2, tip], [x1, y1], [x1, y0]];
function rect(x0, y0, x1, y1) = [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, y0]];

// ---- 1 cottage -------------------------------------------------------------------------------
module cottage_o() {
    snow(32);
    ln([[-26, 5], [-26, 34]]); ln([[26, 5], [26, 34]]);                       // walls
    ln([[-32, 32], [0, 60], [32, 32], [-32, 32]]);                            // roof and eave
    ln([[14, 47.75], [14, 57], [21, 57], [21, 41.6]]);                        // chimney
    loop2d(0, 60);
}
module cottage_d() {
    ln(arch(-5, 5, 5, 18), DW);                                               // door
    for (s = [-1, 1]) {
        ln([[s * 26, 14], [s * 5, 14]], DW);                                  // sill, wall to door
        ln(rect(s * 10, 14, s * 20, 25), DW);                                 // window
        ln([[s * 15, 14], [s * 15, 25]], DW); ln([[s * 10, 19.5], [s * 20, 19.5]], DW);
    }
    ring([0, 43], 5, DW); ln([[0, 48], [0, 59]], DW); ln([[0, 32], [0, 38]], DW);   // gable window on its king post
}

// ---- 2 church --------------------------------------------------------------------------------
module church_o() {
    snow(34);
    ln([[-10, 5], [-10, 47]]); ln([[10, 5], [10, 47]]);                       // tower
    ln([[-12.5, 47], [0, 74], [12.5, 47], [-12.5, 47]]);                      // spire on its cornice
    for (s = [-1, 1]) {
        ln([[s * 30, 5], [s * 30, 24]]);                                      // aisle wall
        ln([[s * 32.5, 22.5], [s * 10, 33.75]]);                              // aisle roof to the tower
    }
    loop2d(0, 74);
}
module church_d() {
    ln(arch(-4.5, 4.5, 5, 15), DW);                                           // door
    ln([[-10, 30], [10, 30]], DW);                                            // string course
    ln(arch(-4.5, 4.5, 30, 37), DW);                                          // belfry arch, on the course
    for (s = [-1, 1]) {
        ln([[s * 30, 12], [s * 10, 12]], DW);                                 // aisle sill
        ln(lancet(s * 22.5, s * 16.5, 12, 18, 22.5), DW);                     // lancet window
    }
}

// ---- 3 clock tower ---------------------------------------------------------------------------
module clock_o() {
    snow(35);
    ln([[-14, 5], [-14, 56]]); ln([[14, 5], [14, 56]]);                       // tower
    ln([[-16.5, 56], [0, 74], [16.5, 56], [-16.5, 56]]);                      // pyramid on its cornice
    for (s = [-1, 1]) {
        ln([[s * 30, 5], [s * 30, 22]]);                                      // the drum
        ln([[s * 32.5, 21], [s * 14, 30.75]]);                                // its cone, to the tower
    }
    ring([0, 42], 9); ln([[0, 51], [0, 56]]); ln([[0, 28], [0, 33]]);         // the clock, on its posts
    loop2d(0, 74);
}
module clock_d() {
    ln(arch(-4.5, 4.5, 5, 15), DW);                                           // door
    ln([[-14, 28], [14, 28]], DW);                                            // string course
    ln([[0, 42], [0, 51]], DW); ln([[0, 42], [3.6, 44.1]], DW);               // the hands at two: the long one to the rim, the short one on it
    for (s = [-1, 1]) {
        ln([[s * 30, 12], [s * 14, 12]], DW);                                 // drum sill
        ln(arch(s * 25, s * 19, 12, 17), DW);                                 // drum window
    }
}

// ---- 4 Santa's workshop ----------------------------------------------------------------------
module workshop_o() {
    snow(36);
    ln([[-10, 5], [-10, 44]]); ln([[10, 5], [10, 44]]);                       // gatehouse
    ln([[-13, 44], [13, 44]]);                                                // its parapet
    for (x = [-10.5, 0, 10.5]) translate([x - 2.5, 44]) offset(r = 0.6, $fn = 16) offset(delta = -0.6) square([5, 5]);   // solid merlons
    for (s = [-1, 1]) {
        ln([[s * 33, 5], [s * 33, 36]]); ln([[s * 26, 5], [s * 26, 36]]);     // turret
        ln([[s * 35.5, 36], [s * 29.5, 53], [s * 23.5, 36], [s * 35.5, 36]]); // its cone
        ln([[s * 26, 35], [s * 18, 28], [s * 18, 35], [s * 10, 28]]);        // sawtooth roofs
    }
    loop2d(0, 49);
}
module workshop_d() {
    ln(arch(-5, 5, 5, 14), DW);                                               // the doors
    ln([[-10, 37], [10, 37]], DW);                                            // string course
    ring([0, 28.5], 4, DW); ln([[0, 32.5], [0, 37]], DW);                     // wreath on its ribbon
    for (s = [-1, 1]) {
        ln([[s * 26, 12], [s * 10, 12]], DW);                                 // hall sill
        ln(arch(s * 21, s * 15, 12, 18), DW);                                 // hall window
        ln([[s * 33, 22], [s * 26, 22]], DW);                                 // turret band
    }
}

// ---- 5 toy shop ------------------------------------------------------------------------------
TOY_FLAG = -1.5;   // the flag's x, over the ornament's balance point (see the check)
module toyshop_o() {
    snow(34);
    ln([[-30, 5], [-30, 40]]); ln([[6, 5], [6, 50]]); ln([[24, 5], [24, 50]]);   // shop and tower walls
    ln([[-34, 40], [-14, 58], [6, 40], [-34, 40]]);                           // gable and eave
    offset(r = 0.8, $fn = 16) offset(delta = -0.8)                            // flared cone, solid slate
        polygon(smooth_path([[3, 49], [9, 56], [13, 65], [15, 74], [17, 65], [21, 56], [27, 49]], splinesteps = 10));
    let (yr = 58 - (TOY_FLAG + 14) * 0.9) ln([[TOY_FLAG, yr], [TOY_FLAG, 72]]);  // flagpole
    polygon([[TOY_FLAG, 70.5], [TOY_FLAG - 9, 67.5], [TOY_FLAG, 64.5]]);          // its pennant
    loop2d(TOY_FLAG, 72);
}
module toyshop_d() {
    ln([[-30, 12], [6, 12]], DW);                                             // sill
    ln(rect(-24, 12, 0, 22), DW);                                             // shop window
    ln([[-16, 12], [-16, 22]], DW); ln([[-8, 12], [-8, 22]], DW);
    ln([[-30, 27], [6, 27]], DW);                                             // string course
    ln(rect(-24, 27, -16, 35), DW); ln(rect(-8, 27, 0, 35), DW);              // upper windows
    ln(arch(11.5, 18.5, 5, 12), DW);                                          // tower door
    ln([[6, 26], [24, 26]], DW); ln(arch(12, 18, 26, 32), DW);                // tower window
}

// ---- 6 townhouse -----------------------------------------------------------------------------
module townhouse_o() {
    snow(28);
    ln([[-18, 5], [-18, 56]]); ln([[18, 5], [18, 56]]);                       // walls
    ln([[-21, 56], [-16, 70], [16, 70], [21, 56], [-21, 56]]);                // mansard
    for (s = [-1, 1]) ln([[s * 16, 70], [s * 16, 77], [s * 10, 77], [s * 10, 70]]);   // chimneys
    loop2d(0, 70);
}
module townhouse_d() {
    ln(arch(-4, 4, 5, 12), DW);                                               // door, fanlight
    ln([[-18, 21], [18, 21]], DW); ln([[-18, 36], [-9, 36]], DW); ln([[9, 36], [18, 36]], DW);   // storeys
    ln(rect(-9, 21, 9, 46), DW);                                              // the bow window
    ln([[0, 21], [0, 46]], DW); ln([[-9, 33.5], [9, 33.5]], DW);
    offset(r = 0.8, $fn = 16) offset(delta = -0.8) polygon([[-11.5, 45], [0, 52], [11.5, 45]]);   // its bell cone, solid
    ln(arch(-4, 4, 56, 61), DW);                                              // dormer
}

// [outline, detail, mark x, mark y] by design; the mark sits in the snow bank's back
module art(n) {
    if (n == 1) ornament([0, 3.6]) { cottage_o(); cottage_d(); }
    if (n == 2) ornament([0, 3.6]) { church_o(); church_d(); }
    if (n == 3) ornament([0, 3.6]) { clock_o(); clock_d(); }
    if (n == 4) ornament([0, 3.6]) { workshop_o(); workshop_d(); }
    if (n == 5) ornament([0, 3.6]) { toyshop_o(); toyshop_d(); }
    if (n == 6) ornament([0, 3.6]) { townhouse_o(); townhouse_d(); }
}

if (part == "art") art(design);
if (part == "all") for (n = [1 : 6]) translate([((n - 1) % 3 - 1) * 80, -(floor((n - 1) / 3) - 0.5) * 92, 0]) art(n);
