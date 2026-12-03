// One-Line Christmas ornaments (2026-12-03), a set of six. Each is drawn as ONE continuous
// line, never lifted: it may cross itself, double back over itself (a twig arm out and back)
// or pass under one solid piece (a pot, a cap, a cuff, a hat, a rim, a lid), which carries
// the maker's mark on its back. Scott picked this form (2 of 5) with Village Line Art (1).
// Sizes and rules: ../line_art_lib.scad.
//
//   1 tree        a wavy fir, three tiers, a star on top, standing in a pot
//   2 bauble      a round bauble with a peppermint swirl inside, under its cap
//   3 stocking    an elf stocking, its toe curled up in a spiral, under a cuff
//   4 snowman     two snowballs, twig arms, a scarf tail, a top hat
//   5 bell        a flared bell, a bow on top, its clapper below the rim
//   6 present     a box and its ribbon, a bow on the lid
//
// Each path is a single list of points, drawn in order (path_of below), so "one line" is
// true of the file, not only of the look.
//
// design = 1..6     part = "art" (one design) | "all" (preview)
include <../line_art_lib.scad>

design = 1;
part = "art";

// the line itself: a spline through `p` (smooth) or straight between them
module path_of(p, smooth = true) if (smooth) curve(p, steps = 8); else ln(p);
module solid(p, r = 1.0) offset(r = r, $fn = 16) offset(delta = -r) polygon(p);
function star(c, R, r, n = 5) = [for (i = [0 : 2 * n - 1]) let (a = 90 + 180 * i / n) c + (i % 2 ? r : R) * [cos(a), sin(a)]];
// a spiral round c, from radius r0 at angle a0, through `turns` turns, growing by `pitch` a
// turn; dir -1 clockwise
function spiral(c, r0, a0, turns, pitch, dir = 1, n = 72) =
    [for (i = [0 : n * turns]) let (t = i / n, a = a0 + dir * 360 * t) c + (r0 + pitch * t) * [cos(a), sin(a)]];

// ---- 1 tree ----------------------------------------------------------------------------------
module tree() {
    solid([[-9, 0], [9, 0], [11.5, 13], [-11.5, 13]]);                          // the pot
    // out of the pot, up the trunk's left, round the three tiers to the top and down the
    // right; straight runs, every corner rounded by the line itself
    path_of([[-3, 10], [-3, 18], [-24, 18], [-11, 29.5], [-19, 29.5], [-8, 41], [-14, 41],
             [0, 55], [14, 41], [8, 41], [19, 29.5], [11, 29.5], [24, 18], [3, 18], [3, 10]], false);
    solid(star([0, 58.5], 9, 4.2), 0.6);                                        // the star
    loop2d(0, 67.5);
}

// ---- 2 bauble --------------------------------------------------------------------------------
module bauble() {
    solid([[-9, 47.5], [9, 47.5], [9, 56], [-9, 56]]);                          // the cap
    // round the bauble from under the cap's right, clockwise, to under its left; back up
    // into the cap, out of its middle, and round the swirl to its heart
    path_of(concat(arc([0, 26], 24, 70, -250, 96), [[0, 48]],
                   spiral([0, 26], 16, 90, 2, -5.5, -1)), false);
    loop2d(0, 56);
}

// ---- 3 stocking ------------------------------------------------------------------------------
STK_LOOP = 5.9;    // the loop's x, over the balance point (see the check)
module stocking() {
    solid([[-15.5, 51.5], [13, 51.5], [13, 61], [-15.5, 61]]);                 // the cuff
    // from the toe's curl, out round it to the sole, the heel, up the back into the cuff,
    // out of its right, down the front and along the top of the foot back into the curl
    path_of(spiral([27, 19], 2.5, 360, 1.25, 5.5, -1), false);
    path_of([[27, 9.6], [14, 9.6], [2, 10.4], [-8, 13.8], [-12.6, 21], [-13, 36], [-12.5, 52]]);
    path_of([[10, 53], [10.4, 41], [11.8, 31.5], [16, 26.6], [22.8, 23.2]]);
    loop2d(STK_LOOP, 61);
}

// ---- 4 snowman -------------------------------------------------------------------------------
module snowman() {
    solid([[-12, 51], [12, 51], [12, 55], [-12, 55]], 0.8);                     // the hat's brim
    solid([[-8.5, 54], [8.5, 54], [8.5, 65], [-8.5, 65]]);                      // and crown
    head_l = arc([0, 44], 9, 110, 232, 20);
    body_l = arc([0, 20], 14, 113, 163, 10);                                    // neck to the left arm
    body_b = arc([0, 20], 14, 163, 377, 44);                                    // round the bottom to the right arm
    body_r = arc([0, 20], 14, 17, 67, 10);                                      // up to the neck
    head_r = arc([0, 44], 9, -52, 70, 20);
    // the head's left, the body's left to the arm, out to the twig's fork and back, round
    // the bottom and up the right to the other arm and back, up to the neck, the scarf's
    // tail out and back, and up the head's right into the brim
    arm = function(s) [[s * 13.4, 24], [s * 26, 33], [s * 30, 31], [s * 26, 33], [s * 28, 38.5],
                       [s * 26, 33], [s * 13.4, 24]];
    path_of(concat(head_l, body_l, arm(-1), body_b, arm(1), body_r,
                   [[5.5, 34.5], [-4, 34.5], [-8, 29], [-6.5, 24], [-8, 29], [-4, 34.5], [5.5, 34.5]], head_r), false);   // the scarf round the neck and its tail, out and back
    loop2d(0, 65);
}

// ---- 5 bell ----------------------------------------------------------------------------------
module bell() {
    solid([[-16.5, 10], [16.5, 10], [16.5, 16.5], [-16.5, 16.5]]);              // the rim
    translate([0, 7]) circle(r = 4.5, $fn = 48);                               // the clapper
    // up the left side, round the left bow loop, the right one, down the right side
    // drawn as four smooth runs end to end: a spline can't turn back on itself at a point
    for (run = [[[-14, 16], [-12.5, 24], [-11, 33], [-9, 41], [-5, 46], [0, 47.5]],
                [[0, 47.5], [-7, 49.5], [-13, 51.5], [-16, 47.5], [-12, 44.5], [-5, 46], [0, 47.5]],
                [[0, 47.5], [7, 49.5], [13, 51.5], [16, 47.5], [12, 44.5], [5, 46], [0, 47.5]],
                [[0, 47.5], [5, 46], [9, 41], [11, 33], [12.5, 24], [14, 16]]]) path_of(run);
    ln([[0, 47.5], [0, 52.5]]);                                                 // the knot's tie up to the loop
    loop2d(0, 52.5);
}

// ---- 6 present -------------------------------------------------------------------------------
module present() {
    solid([[-19, 30], [19, 30], [19, 37], [-19, 37]]);                          // the lid
    // from the foot of the ribbon, left along the bottom and up into the lid; out of its
    // top, round the bow's two loops and back; down the right, back along the bottom and
    // up the ribbon into the lid
    path_of([[0, 2], [-16, 2], [-16, 31], [0, 36], [0, 41]], false);
    for (s = [-1, 1]) path_of([[0, 41], [s * 5, 45], [s * 12, 49.5], [s * 17, 46.5], [s * 14, 42.5], [s * 7, 42], [0, 41]]);   // the bow's loops
    path_of([[0, 41], [0, 36], [16, 31], [16, 2], [0, 2], [0, 31]], false);
    ln([[0, 41], [0, 50]]);                                                     // the knot's tie up to the loop
    loop2d(0, 50);
}

// [the design, the mark's place on its solid piece]
module art(n) {
    if (n == 1) ornament([0, 6.0]) { tree(); union() {} }
    if (n == 2) ornament([0, 51.7]) { bauble(); union() {} }
    if (n == 3) ornament([-1.2, 56.2]) { stocking(); union() {} }
    if (n == 4) ornament([0, 59.5]) { snowman(); union() {} }
    if (n == 5) ornament([0, 13.2]) { bell(); union() {} }
    if (n == 6) ornament([0, 33.5]) { present(); union() {} }
}

if (part == "art") art(design);
if (part == "all") for (n = [1 : 6]) translate([((n - 1) % 3 - 1) * 80, -(floor((n - 1) / 3) - 0.5) * 92, 0]) art(n);
