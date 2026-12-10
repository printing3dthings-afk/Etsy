"""build123d test: a wall hook with a blended (concave) fillet where the arm
meets the plate, rounded outer edges, a chamfered bed edge and countersunk
screw holes. Exports STL for the slicer and STEP for other CAD programs."""
import sys
import time

from build123d import *

t0 = time.time()

plate_w, plate_h, plate_t = 36.0, 70.0, 5.0
arm_len, arm_w, arm_t = 42.0, 22.0, 8.0
tip_h = 16.0
junction_r = 6.0     # the blend OpenSCAD cannot make without a hand-built cutter
edge_r = 1.6
bed_chamfer = 0.5    # hides elephant's foot on the face that sits on the plate
screw_d, head_d = 4.4, 8.6

# Printed lying on its side (the profile is the XY outline, extruded along Z),
# so the load on the arm runs along the layers, not across them.
with BuildPart() as hook:
    with BuildSketch() as profile:
        with BuildLine():
            Polyline(
                (0, 0), (plate_t, 0), (plate_t, 14),
                (plate_t + arm_len, 14), (plate_t + arm_len, 14 + tip_h),
                (plate_t + arm_len - arm_t, 14 + tip_h),
                (plate_t + arm_len - arm_t, 14 + arm_t),
                (plate_t, 14 + arm_t), (plate_t, plate_h), (0, plate_h), close=True,
            )
        make_face()
        # every inside corner of the outline gets the big blend, every outside one a small round
        inside = profile.vertices().filter_by(lambda v: plate_t - 0.01 < v.X < plate_t + arm_len - 0.01 and 13 < v.Y < 14 + arm_t + 0.01 and not (abs(v.Y - 14) < 0.01))
        fillet(inside, junction_r)
    extrude(amount=arm_w)

    # round every remaining long edge, then chamfer only the bed face
    bed_edges = hook.edges().filter_by(lambda e: abs(e.center().Z) < 1e-6)
    top_edges = hook.edges().filter_by(lambda e: abs(e.center().Z - arm_w) < 1e-6)
    fillet(top_edges, edge_r)
    chamfer(bed_edges, bed_chamfer)

    # two countersunk screw holes through the plate, along X
    for y in (plate_h - 12, plate_h - 34):
        with Locations(Plane.YZ.offset(plate_t) * Pos(y, arm_w / 2)):
            CounterSinkHole(radius=screw_d / 2, counter_sink_radius=head_d / 2, depth=plate_t)

part = hook.part
out = sys.argv[1]
export_stl(part, out + ".stl", tolerance=0.01, angular_tolerance=0.1)
export_step(part, out + ".step")

print(f"built in {time.time() - t0:.1f}s")
print(f"valid solid: {part.is_valid}   volume {part.volume:.1f} mm3   faces {len(part.faces())}   edges {len(part.edges())}")
bb = part.bounding_box()
print(f"size {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")
# the model can be asked about itself: which faces are the blends, and their radius
blends = [f for f in part.faces() if f.geom_type == GeomType.CYLINDER and abs(f.radius - junction_r) < 1e-3]
print(f"junction blends found by query: {len(blends)} cylindrical faces of radius {junction_r}")
