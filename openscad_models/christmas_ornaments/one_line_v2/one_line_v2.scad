// One-Line Christmas ornaments, v2 (2026-12-03). v1 is kept as it was, in ../one_line/.
//
// Scott on v1: "The village looks good. Try to make the single line ones look better." v1 read
// as stiff clip-art: straight zigzags on the tree, a wobbly stocking drawn in straight runs, a
// stubby scarf, small bows. v2 keeps the six motifs and the rules, and draws them the way a
// one-line drawing should look: curves that flow, a curl where a line ends, loops that are
// big enough to read.
//
//   1 tree        scalloped tiers, a garland swag across the lowest, a star, a pot with a rim
//   2 bauble      as v1 (Scott's reaction aside, it was the one that already read well)
//   3 stocking    smooth, a fluffy scalloped cuff, the toe curled up in a spiral
//   4 snowman     curving twig arms with forked hands, a scarf with its tail down the front,
//                 a top hat
//   5 bell        a bell flaring out to its rim, a big bow
//   6 present     a box and its ribbon under a big bow
//
// "One line": each design can be drawn without lifting the pen. The line may cross itself,
// double back over itself (a twig arm out and back), or pass under the one solid piece (pot,
// cap, cuff, hat, rim, lid), which carries the maker's mark on its back. The hanging loop is
// the hanger, not part of the drawing. The order each is drawn in is written by its module.
// Sizes and rules: ../line_art_lib.scad.
//
// design = 1..6     part = "art" (one design) | "all" (preview)
include <../line_art_lib.scad>

design = 1;
part = "art";

module path_of(p, smooth = true) if (smooth) curve(p, steps = 8); else ln(p);
module solid(p, r = 1.0) offset(r = r, $fn = 16) offset(delta = -r) polygon(p);
function star(c, R, r, n = 5) = [for (i = [0 : 2 * n - 1]) let (a = 90 + 180 * i / n) c + (i % 2 ? r : R) * [cos(a), sin(a)]];
function spiral(c, r0, a0, turns, pitch, dir = 1, n = 72) =
    [for (i = [0 : n * turns]) let (t = i / n, a = a0 + dir * 360 * t) c + (r0 + pitch * t) * [cos(a), sin(a)]];
function mirror_x(p) = [for (i = [len(p) - 1 : -1 : 0]) [-p[i][0], p[i][1]]];   // the other half, run backwards
function sag(a, b, d, n = 16) = [for (i = [0 : n]) let (t = i / n) a + (b - a) * t - [0, d * 4 * t * (1 - t)]];

// ---- 1 tree ----------------------------------------------------------------------------------
// the left half, pot to tip of the tree: trunk, then each tier's underside out to a round
// lobe and its top edge back in to the notch
TREE_L = concat(
    [[-3.5, 11], [-3.5, 16.5], [-18, 16.5]],
    arc([-20.5, 19.6], 3.1, 270, 90, 16),                       // lowest lobe
    smooth_path([[-20.5, 22.7], [-14.5, 25.4], [-8.5, 30]], splinesteps = 6),
    [[-13.5, 30.6]],
    arc([-16, 33.4], 2.8, 270, 90, 16),
    smooth_path([[-16, 36.2], [-11, 38], [-6.5, 41.3]], splinesteps = 6),
    [[-10, 41.8]],
    arc([-12, 44.4], 2.6, 270, 90, 16),
    smooth_path([[-12, 47], [-7.5, 50.4], [-3.2, 55], [0, 57.9]], splinesteps = 6));
module tree() {
    solid([[-8.5, 0], [8.5, 0], [10, 9.5], [-10, 9.5]]);                        // the pot
    solid([[-11.5, 8.5], [11.5, 8.5], [11.5, 12.5], [-11.5, 12.5]], 0.8);       // its rim
    // drawn from the garland's left end, across to its right end, then round the whole tree
    // (through the pot) back to where the garland began
    ln(concat(TREE_L, mirror_x(TREE_L)));
    ln(sag([-16.6, 24.5], [16.6, 24.5], 2.2));                                 // the garland
    solid(star([0, 60.9], 8.5, 4), 0.6);                                       // the star
    loop2d(0, 69.2);
}

// ---- 2 bauble (as v1) ------------------------------------------------------------------------
module bauble() {
    solid([[-9, 47.5], [9, 47.5], [9, 56], [-9, 56]]);
    path_of(concat(arc([0, 26], 24, 70, -250, 96), [[0, 48]],
                   spiral([0, 26], 16, 90, 2, -5.5, -1)), false);
    loop2d(0, 56);
}

// ---- 3 stocking ------------------------------------------------------------------------------
STK_LOOP = 5.9;
module stocking() {
    // the cuff, fluffy: a band with a scalloped lower edge
    union() {
        solid([[-16, 54], [14, 54], [14, 61], [-16, 61]]);
        for (x = [-13 : 6 : 11]) translate([x, 54.2]) circle(r = 3, $fn = 32);
    }
    // from the toe's curl out round it, back along the sole, round the heel, up the back
    // into the cuff; out of it, down the front and along the top of the foot into the curl
    path_of(spiral([26, 17], 2.5, 360, 1.25, 5.5, -1), false);
    path_of([[26, 7.6], [16, 7.8], [5, 8.6], [-4.5, 10.6], [-10.5, 15], [-13.2, 22.5],
             [-13.6, 33], [-13.2, 43], [-12.8, 53]]);
    path_of([[10.5, 53], [10.6, 44], [11.6, 35.5], [14.2, 29.5], [18.5, 25.4], [24.1, 23.1]]);
    loop2d(STK_LOOP, 61);
}

// ---- 4 snowman -------------------------------------------------------------------------------
module snowman() {
    solid([[-12.5, 51], [12.5, 51], [12.5, 55], [-12.5, 55]], 0.8);             // the hat's brim
    solid([[-8.5, 54], [8.5, 54], [8.5, 65], [-8.5, 65]]);                      // and crown
    // a twig arm, out from the body and back: it curves up to a forked hand
    arm = function(s) let (a = [[s * 13.4, 24], [s * 18.5, 28.2], [s * 23.5, 30.6], [s * 28.5, 31.2]],
                             f1 = [[s * 23.5, 30.6], [s * 25.5, 35.4]], f2 = [[s * 28.5, 31.2], [s * 32.2, 34.2]])
        concat(a, [f2[1]], [a[3]], [a[2]], [f1[1]], [a[2]], [a[1]], [a[0]]);
    head_l = arc([0, 44], 9, 110, 232, 20);
    body_l = arc([0, 20], 14, 113, 163, 10);
    body_b = arc([0, 20], 14, 163, 377, 44);
    body_r = arc([0, 20], 14, 17, 67, 10);
    head_r = arc([0, 44], 9, -52, 70, 20);
    // the head's left, the body's left to the arm and back, round the bottom to the other arm
    // and back, up to the neck, across it as the scarf, its two tails out and back, and up
    // the head's right into the brim
    // the scarf: across the neck, and its tail hanging down the front as a long loop
    scarf = concat([[5.5, 34.5], [3.5, 34.6]],
                   smooth_path([[3.5, 34.6], [1.8, 27.8], [-0.8, 21.2], [-4.4, 19.8], [-7.6, 21.8], [-4.2, 28.4], [-1.8, 34.6]], splinesteps = 6),   // angled, blowing out
                   [[-5.5, 34.5], [5.5, 34.5]]);
    ln(concat(head_l, body_l, arm(-1), body_b, arm(1), body_r, scarf, head_r));
    loop2d(0, 65);
}

// ---- 5 bell ----------------------------------------------------------------------------------
BELL_SIDE = [[-17, 13.5], [-14, 17.2], [-12.4, 23], [-11.2, 30], [-9.6, 37.5], [-6.6, 42.2], [-2.8, 44.3], [0, 44.6]];
BOW_L = [[0, 47.5], [-5, 51], [-11, 55], [-16.5, 54.5], [-18, 50.5], [-14, 48.4], [-7, 48.8], [0, 47.5]];
module bell() {
    solid([[-18, 9.5], [18, 9.5], [17, 16], [-17, 16]]);                       // the flared rim
    translate([0, 7]) circle(r = 4.5, $fn = 48);                               // the clapper
    // from the rim up the left side, flaring in from the lip, up the neck to the knot,
    // round both bow loops, down the neck and the right side into the rim
    path_of(BELL_SIDE); path_of(mirror_x(BELL_SIDE));
    ln([[0, 44.6], [0, 47.5]]);                                                 // the neck
    path_of(BOW_L); path_of(mirror_x(BOW_L));
    ln([[0, 47.5], [0, 55]]);                                                   // the tie up to the loop
    loop2d(0, 55);
}

// ---- 6 present -------------------------------------------------------------------------------
BOW6 = [[0, 41], [-5, 45], [-12, 50], [-18, 49], [-19, 44.5], [-14, 41.8], [-7, 41.8], [0, 41]];
module present() {
    solid([[-19, 30], [19, 30], [19, 37], [-19, 37]]);                          // the lid
    // from the foot of the ribbon, left along the bottom and up into the lid; out of its top
    // round the bow's two loops and back; down the right side, back along the bottom, and up
    // the ribbon into the lid
    ln([[-16, 31], [-16, 2], [16, 2], [16, 31]]);                               // the box
    ln([[0, 31], [0, 2]]);                                                      // the ribbon
    ln([[0, 36], [0, 41]]);
    path_of(BOW6); path_of(mirror_x(BOW6));
    ln([[0, 41], [0, 51]]);                                                     // the tie up to the loop
    loop2d(0, 51);
}

// [the design, the mark's place on its solid piece]
module art(n) {
    if (n == 1) ornament([0, 4.8]) { tree(); union() {} }
    if (n == 2) ornament([0, 51.7]) { bauble(); union() {} }
    if (n == 3) ornament([-1, 57.6]) { stocking(); union() {} }
    if (n == 4) ornament([0, 59.5]) { snowman(); union() {} }
    if (n == 5) ornament([0, 12.75]) { bell(); union() {} }
    if (n == 6) ornament([0, 33.5]) { present(); union() {} }
}

if (part == "art") art(design);
if (part == "all") for (n = [1 : 6]) translate([((n - 1) % 3 - 1) * 80, -(floor((n - 1) / 3) - 0.5) * 92, 0]) art(n);
