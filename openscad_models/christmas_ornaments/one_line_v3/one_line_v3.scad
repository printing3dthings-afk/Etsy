// One-Line Christmas ornaments, v3 (2026-12-03). v1 (../one_line/) and v2 (../one_line_v2/)
// are kept as they were.
//
// Scott on v2: "The one-line ornaments are better. Try again. See if you can get better
// details. It's almost there." v3 keeps v2's drawings and adds detail in the three ways a
// one-colour print can show it, the same ways the Village set (which he liked) does:
//   - a second, finer line (2.6 wide) standing 0.4 lower than the main line (3.0 wide, 3.6
//     tall), so it reads as detail on the drawing, not more drawing;
//   - details cut 0.6 mm (three layers) into the top of the solid pieces, grooves 0.8 wide
//     and dots 1.8 or more across: DETAIL_STANDARD sizes that print as drawn;
//   - small added touches drawn by the same line.
//
//   1 tree        a beaded garland on each of the two lower tiers, a star cut with a smaller
//                 star, two bands round the pot
//   2 bauble      a highlight curving round its upper left, ribs cut down its cap
//   3 stocking    a heel patch, a candy cane standing in the top, holly cut into the cuff
//   4 snowman     a face: his head is solid, with coal eyes, a carrot nose and a dotted smile
//                 cut into it; a band round the hat, a twig on each arm
//   5 bell        two bands round its waist, a solid knot in the bow, grooves round the rim
//   6 present     a ribbon round it both ways, the bow's tails down the front, dots cut along
//                 the lid
//
// "One line": each design can be drawn without lifting the pen. The line may cross itself,
// double back over itself (a twig, a tail, the cane: out and back), or pass under a solid
// piece. The hanging loop is the hanger, not the drawing. Sizes and rules: ../line_art_lib.scad.
//
// design = 1..6     part = "art" (one design) | "all" (preview)
include <../line_art_lib.scad>

design = 1;
part = "art";

CUT = 0.6;     // detail cut into the top of a solid: three layers
GROOVE = 0.8;  // a cut line's width: two beads

module path_of(p, smooth = true, w = OW) if (smooth) curve(p, w, steps = 8); else ln(p, w);
module solid(p, r = 1.0) offset(r = r, $fn = 16) offset(delta = -r) polygon(p);
module groove(p) ln(p, GROOVE);                       // a cut line (2D; cut by ornament3)
module dot(c, r = 0.9) translate(c) circle(r = r, $fn = 24);
function star(c, R, r, n = 5) = [for (i = [0 : 2 * n - 1]) let (a = 90 + 180 * i / n) c + (i % 2 ? r : R) * [cos(a), sin(a)]];
function spiral(c, r0, a0, turns, pitch, dir = 1, n = 72) =
    [for (i = [0 : n * turns]) let (t = i / n, a = a0 + dir * 360 * t) c + (r0 + pitch * t) * [cos(a), sin(a)]];
function mirror_x(p) = [for (i = [len(p) - 1 : -1 : 0]) [-p[i][0], p[i][1]]];
function sag(a, b, d, n = 16) = [for (i = [0 : n]) let (t = i / n) a + (b - a) * t - [0, d * 4 * t * (1 - t)]];
function sag_at(a, b, d, x) = let (t = (x - a[0]) / (b[0] - a[0])) a[1] + (b[1] - a[1]) * t - d * 4 * t * (1 - t);

// main line 3.6 tall, detail line 3.2, the cuts taken from the top, the mark from the back
module ornament3(mark) difference() {
    union() {
        linear_extrude(OH) children(0);
        linear_extrude(DH) children(1);
    }
    translate([0, 0, OH - CUT]) linear_extrude(CUT + 1) children(2);
    mark_at(mark[0], mark[1]);
}

// ---- 1 tree ----------------------------------------------------------------------------------
TREE_L = concat(
    [[-3.5, 11], [-3.5, 16.5], [-18, 16.5]],
    arc([-20.5, 19.6], 3.1, 270, 90, 16),
    smooth_path([[-20.5, 22.7], [-14.5, 25.4], [-8.5, 30]], splinesteps = 6),
    [[-13.5, 30.6]],
    arc([-16, 33.4], 2.8, 270, 90, 16),
    smooth_path([[-16, 36.2], [-11, 38], [-6.5, 41.3]], splinesteps = 6),
    [[-10, 41.8]],
    arc([-12, 44.4], 2.6, 270, 90, 16),
    smooth_path([[-12, 47], [-7.5, 50.4], [-3.2, 55], [0, 57.9]], splinesteps = 6));
G1 = [[-15, 25.3], [15, 25.3], 2.8];     // the garlands: ends and sag
G2 = [[-12.5, 37.4], [12.5, 37.4], 2.0];
module tree_o() {
    solid([[-8.5, 0], [8.5, 0], [10, 9.5], [-10, 9.5]]);                        // the pot
    solid([[-11.5, 8.5], [11.5, 8.5], [11.5, 12.5], [-11.5, 12.5]], 0.8);       // its rim
    ln(concat(TREE_L, mirror_x(TREE_L)));
    solid(star([0, 60.9], 8.5, 4), 0.6);                                       // the star
    loop2d(0, 69.2);
}
module tree_d() {
    // the garlands, crossing the tree edge to edge (each end is a crossing, so the whole still
    // draws as one line), beaded
    for (g = [G1, G2]) ln(sag(g[0], g[1], g[2]), DW);
    for (x = [-9, 0, 9]) dot([x, sag_at(G1[0], G1[1], G1[2], x)], 2.2);
    dot([0, sag_at(G2[0], G2[1], G2[2], 0)], 2.2);
}
module tree_c() {
    difference() { polygon(star([0, 60.9], 4.8, 2.3)); offset(delta = -GROOVE) polygon(star([0, 60.9], 4.8, 2.3)); }   // a star in the star
    groove([[-6.8, 3.2], [6.8, 3.2]]); groove([[-7.6, 6.2], [7.6, 6.2]]);       // bands round the pot
}

// ---- 2 bauble --------------------------------------------------------------------------------
module bauble_o() {
    solid([[-9, 47.5], [9, 47.5], [9, 56], [-9, 56]]);
    path_of(concat(arc([0, 26], 24, 70, -250, 96), [[0, 48]],
                   spiral([0, 26], 16, 90, 2, -5.5, -1)), false);
    loop2d(0, 56);
}
module bauble_d() {
    // the highlight: out of the rim at the upper left and round inside it, out and back
    ln(concat(arc([0, 26], 23.5, 168, 162, 3), arc([0, 26], 19, 158, 118, 24)), DW);
}
module bauble_c() for (x = [-6, -3, 0, 3, 6]) groove([[x, 49.6], [x, 54.2]]);   // ribs down the cap

// ---- 3 stocking ------------------------------------------------------------------------------
STK_LOOP = 3.9;
module stocking_o() {
    union() {
        solid([[-16, 54], [14, 54], [14, 61], [-16, 61]]);
        for (x = [-13 : 6 : 11]) translate([x, 54.2]) circle(r = 3, $fn = 32);
    }
    path_of(spiral([26, 17], 2.5, 360, 1.25, 5.5, -1), false);
    path_of([[26, 7.6], [16, 7.8], [5, 8.6], [-4.5, 10.6], [-10.5, 15], [-13.2, 22.5],
             [-13.6, 33], [-13.2, 43], [-12.8, 53]]);
    path_of([[10.5, 53], [10.6, 44], [11.6, 35.5], [14.2, 29.5], [18.5, 25.4], [24.1, 23.1]]);
    // the candy cane standing in the top: up out of the cuff and round its crook, out and back
    ln(concat([[-10, 60], [-10, 67.5]], arc([-13.4, 67.5], 3.4, 0, 180, 16), [[-16.8, 65.5]]));
    loop2d(STK_LOOP, 61);
}
module stocking_d() {
    path_of([[-13.6, 27.5], [-8.4, 23.2], [-4.6, 18], [-2.2, 13.4], [-1.2, 9.2]], true, DW);   // the heel patch
}
module stocking_c() {
    // holly on the cuff: two leaves and three berries
    // kept 1.2 mm or more inside the cuff's top edge: at first a leaf ran up to it and left a
    // sliver too thin to print (print_fidelity flagged it, 2026-12-03)
    for (a = [15, 165]) translate([5, 56.8]) rotate(a) translate([4.2, 0])
        difference() { scale([3.8, 1.7]) circle(r = 1, $fn = 32); scale([3.8 - GROOVE, 1.7 - GROOVE]) circle(r = 1, $fn = 32); }
    for (c = [[3.6, 55.6], [6.4, 55.6], [5, 58]]) dot(c, 1.0);
}

// ---- 4 snowman -------------------------------------------------------------------------------
module snowman_o() {
    solid([[-12.5, 51], [12.5, 51], [12.5, 55], [-12.5, 55]], 0.8);             // the hat's brim
    solid([[-8.5, 54], [8.5, 54], [8.5, 65], [-8.5, 65]]);                      // and crown
    translate([0, 44]) circle(r = 10.5, $fn = 96);                             // his head, solid for a face
    arm = function(s) let (a = [[s * 13.4, 24], [s * 18.5, 28.2], [s * 23.5, 30.6], [s * 28.5, 31.2]],
                             f1 = [[s * 23.5, 30.6], [s * 25.5, 35.4]], f2 = [[s * 28.5, 31.2], [s * 32.2, 34.2]],
                             f3 = [[s * 18.5, 28.2], [s * 19.2, 23.4]])
        concat(a, [f2[1]], [a[3]], [a[2]], [f1[1]], [a[2]], [a[1]], [f3[1]], [a[1]], [a[0]]);
    body_l = arc([0, 20], 14, 113, 163, 10);
    body_b = arc([0, 20], 14, 163, 377, 44);
    body_r = arc([0, 20], 14, 17, 67, 10);
    ln(concat([[-5.5, 34.5]], body_l, arm(-1), body_b, arm(1), body_r, [[5.5, 34.5]]));
    loop2d(0, 65);
}
module snowman_d() {
    // the scarf: across the neck, and its tail hanging down the front as a long loop
    ln(concat([[5.5, 34.5], [3.5, 34.6]],
              smooth_path([[3.5, 34.6], [1.8, 27.8], [-0.8, 21.2], [-4.4, 19.8], [-7.6, 21.8], [-4.2, 28.4], [-1.8, 34.6]], splinesteps = 6),
              [[-5.5, 34.5], [5.5, 34.5]]), DW);
}
module snowman_c() {
    dot([-3.4, 47], 1.3); dot([3.4, 47], 1.3);                                // coal eyes
    polygon([[0.2, 44.9], [8, 43.2], [0.2, 42.5]]);                            // a carrot nose
    for (a = [215 : 22 : 325]) dot([0, 44.6] + 5.2 * [cos(a), sin(a)], 0.9);   // a dotted smile
    groove([[-7.4, 57.6], [7.4, 57.6]]);                                       // the hat's band
}

// ---- 5 bell ----------------------------------------------------------------------------------
BELL_SIDE = [[-17, 13.5], [-14, 17.2], [-12.4, 23], [-11.2, 30], [-9.6, 37.5], [-6.6, 42.2], [-2.8, 44.3], [0, 44.6]];
BOW_L = [[0, 47.5], [-5, 51], [-11, 55], [-16.5, 54.5], [-18, 50.5], [-14, 48.4], [-7, 48.8], [0, 47.5]];
module bell_o() {
    solid([[-18, 9.5], [18, 9.5], [17, 16], [-17, 16]]);                       // the flared rim
    translate([0, 7]) circle(r = 4.5, $fn = 48);                               // the clapper
    path_of(BELL_SIDE); path_of(mirror_x(BELL_SIDE));
    ln([[0, 44.6], [0, 47.5]]);
    path_of(BOW_L); path_of(mirror_x(BOW_L));
    ln([[0, 47.5], [0, 55]]);
    translate([0, 47.6]) scale([3.4, 2.7]) circle(r = 1, $fn = 32);           // the bow's knot
    loop2d(0, 55);
}
module bell_d() {
    // two bands round the waist, curving down at the middle the way a round bell's would
    for (b = [[-12.3, 24.4], [-11.2, 30.6]]) ln(sag(b, [-b[0], b[1]], 1.4), DW);
}
module bell_c() { groove([[-15.4, 11.6], [15.4, 11.6]]); groove([[-14.8, 13.8], [14.8, 13.8]]); }   // grooves round the rim

// ---- 6 present -------------------------------------------------------------------------------
BOW6 = [[0, 41], [-5, 45], [-12, 50], [-18, 49], [-19, 44.5], [-14, 41.8], [-7, 41.8], [0, 41]];
module present_o() {
    solid([[-19, 30], [19, 30], [19, 37], [-19, 37]]);                          // the lid
    ln([[-16, 31], [-16, 2], [16, 2], [16, 31]]);                               // the box
    ln([[0, 31], [0, 2]]);                                                      // the ribbon down
    ln([[0, 36], [0, 41]]);
    path_of(BOW6); path_of(mirror_x(BOW6));
    translate([0, 41.2]) scale([3.2, 2.6]) circle(r = 1, $fn = 32);           // the bow's knot
    ln([[0, 41], [0, 51]]);
    loop2d(0, 51);
}
module present_d() {
    ln([[-16, 15.6], [16, 15.6]], DW);                                          // the ribbon round
    for (s = [-1, 1]) ln([[s * 5.2, 30.4], [s * 9.2, 22.6]], DW);               // the bow's tails, out and back
}
module present_c() for (x = [-16 : 4 : 16]) dot([x, 33.5], 1.0);              // dots along the lid

// [the design, the mark's place on its solid piece]
module art(n) {
    if (n == 1) ornament3([0, 4.8]) { tree_o(); tree_d(); tree_c(); }
    if (n == 2) ornament3([0, 51.7]) { bauble_o(); bauble_d(); bauble_c(); }
    if (n == 3) ornament3([-1, 57.6]) { stocking_o(); stocking_d(); stocking_c(); }
    if (n == 4) ornament3([0, 59.5]) { snowman_o(); snowman_d(); snowman_c(); }
    if (n == 5) ornament3([0, 12.75]) { bell_o(); bell_d(); bell_c(); }
    if (n == 6) ornament3([0, 33.5]) { present_o(); present_d(); present_c(); }
}

if (part == "art") art(design);
if (part == "all") for (n = [1 : 6]) translate([((n - 1) % 3 - 1) * 80, -(floor((n - 1) / 3) - 0.5) * 92, 0]) art(n);
