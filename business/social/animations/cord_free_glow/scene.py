"""Blender scene for the cord-free glow test (run by make.py, not directly).

    blender -b --python scene.py -- <config.json>

One Gingerbread village house on a shelf in a dim room, over a battery LED tealight.
The house is the real exported parts in their README colours: a hollow shell with
an open base (each building's PRINTING.md). It glows, lifts straight up and leaves
the tealight lit on the shelf, tips over to show the open base, and goes back down.
Then a second house stands beside it on a different colour of tealight.

The glow through the plastic is the village-at-night model (animations/village_night/
scene.py): emission per face from the wall thickness measured under it. Here it also
falls away as the house leaves the light; that fall-off is a modelling choice, not a
measurement (FACTS.md says so). The tealight is a plain prop, 38 mm across and 30 mm
tall with its flame tip, inside the listing's "up to 38 mm across and 45 mm tall".
"""
import json
import math
import random
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1]))
FPS, FRAMES = 30, cfg["frames"]
MM = 0.001

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, FRAMES
sc.render.fps = FPS


def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def mat(name, rgb, rough=0.55, emit=None, strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def glow_mat(name, rgb, warm, level):
    """The plastic, plus the tealight shining through it (village_night's model)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.55
    lum = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    passes = lum ** 1.5
    b.inputs["Emission Color"].default_value = (*(w * c * passes for w, c in zip(warm, rgb)), 1)
    att = nt.nodes.new("ShaderNodeAttribute")
    att.attribute_name = "glow"
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(att.outputs["Fac"], mul.inputs[0])
    mul.inputs[1].default_value = 0.0
    level.append(mul.inputs[1])
    nt.links.new(mul.outputs[0], b.inputs["Emission Strength"])
    return m


def through(tree, start, d):
    """mm of plastic a ray crosses from this surface before it reaches the air inside."""
    pos, total, inside = 0.0, 0.0, True
    o = start + d * 0.01
    for _ in range(10):
        hit = tree.ray_cast(o, d, 60.0)
        if hit[0] is None:
            return 99.0
        step = hit[3]
        if inside:
            total = pos + step
        elif step > 0.8:
            return total
        pos += step
        inside = not inside if step > 1e-4 or inside else inside
        o = hit[0] + d * 0.01
        pos += 0.01
    return total


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def track(keys, f):
    """Value at frame f of [[frame, value], ...], eased between keys."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f <= f1:
            return v0 + (v1 - v0) * smooth((f - f0) / (f1 - f0))
    return keys[-1][1]


def away(lift_mm, tilt_deg):
    """Share of the tealight's glow the shell still shows: all of it seated, almost none
    once its base is clear of the flame (30 mm) or it is tipped off the light."""
    return max(0.04, (1 - smooth(lift_mm / 45.0)) * (1 - smooth(abs(tilt_deg) / 25.0)))


report = {"fps": FPS, "frames": FRAMES, "houses": []}
for b in cfg["houses"]:
    objs, levels = [], []
    warm = tuple(b["light"])
    for path, colour in b["parts"]:
        bpy.ops.object.select_all(action="DESELECT")
        bpy.ops.wm.stl_import(filepath=path)
        o = bpy.context.selected_objects[0]
        o.data.materials.append(glow_mat(o.name, srgb(colour), warm, levels))
        objs.append(o)
    verts, tris = [], []
    for o in objs:
        base = len(verts)
        verts += [v.co.copy() for v in o.data.vertices]
        tris += [[base + i for i in p.vertices] for p in o.data.polygons]
    tree = BVHTree.FromPolygons(verts, tris)
    for o in objs:
        g = o.data.attributes.new("glow", "FLOAT", "FACE")
        g.data.foreach_set("value", [math.exp(-max(through(tree, p.center, -p.normal) - 1.4, 0.0) / 0.9)
                                     for p in o.data.polygons])
    zs = [v.z for v in verts]
    xs, ys = [v.x for v in verts], [v.y for v in verts]
    cx, cy, z0, top = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, min(zs), max(zs)
    ax, ay = b["at"]
    pivot_z = (top - z0) * 0.45 * MM            # it turns about a point a little under its middle
    bpy.ops.object.empty_add(location=(ax, ay, pivot_z))
    rig = bpy.context.active_object
    rig.name = b["name"] + "_rig"
    for o in objs:
        o.scale = (MM, MM, MM)
        o.location = (ax - cx * MM, ay - cy * MM, -z0 * MM)
    bpy.context.view_layer.update()
    for o in objs:
        o.parent = rig
        o.matrix_parent_inverse = rig.matrix_world.inverted()
    lift, tilt, show = b.get("lift", [[1, 0.0]]), b.get("tilt", [[1, 0.0]]), b.get("show_from", 1)
    rows = []
    for f in range(1, FRAMES + 1):
        lz, tz = track(lift, f), track(tilt, f)
        rig.location = (ax, ay, pivot_z + lz * MM)
        rig.rotation_euler = (math.radians(tz), 0, 0)
        rig.keyframe_insert("location", frame=f)
        rig.keyframe_insert("rotation_euler", frame=f)
        rows.append([f, round(lz, 3), round(tz, 3), round(away(lz, tz), 4)])
    for o in objs:
        for f, hide in ((1, show > 1), (show, False)):
            o.hide_render = hide
            o.keyframe_insert("hide_render", frame=f)
    # the tealight: a plain 38 mm prop with a flame-shaped tip, and the light it gives
    cream = mat(b["name"] + "_tl", (0.85, 0.80, 0.70), rough=0.4, emit=warm, strength=0.35)
    cream.shadow_method = "NONE"                # a thin plastic cup: it glows, and throws no hard ring on the shelf
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.019, depth=0.016, location=(ax, ay, 0.008))
    body = bpy.context.active_object
    body.data.materials.append(cream)
    bpy.ops.object.shade_smooth()
    flame = mat(b["name"] + "_flame", warm, emit=warm, strength=6.0)
    flame.shadow_method = "NONE"                # the light sits inside it
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.0038, radius2=0.0008, depth=0.014,
                                    location=(ax, ay, 0.023))
    tip = bpy.context.active_object
    tip.data.materials.append(flame)
    bpy.ops.object.shade_smooth()
    bpy.ops.object.light_add(type="POINT", location=(ax, ay, 0.024))
    lt = bpy.context.active_object
    lt.data.color = warm
    lt.data.shadow_soft_size = 0.004
    lt.data.shadow_buffer_clip_start = 0.0005
    lt.data.use_contact_shadow = True
    lt.data.contact_shadow_distance = 0.01
    lt.data.contact_shadow_thickness = 0.001
    lt.data.shadow_buffer_bias = 0.0002
    lt.data.use_custom_distance = True
    lt.data.cutoff_distance = 0.30
    rnd = random.Random(b["name"])
    flick, level_now = b.get("flicker", 0.0), 1.0
    for f in range(1, FRAMES + 1):
        if flick and (f - 1) % 3 == 0:          # a flicker LED: a new brightness every tenth of a second
            level_now = 1.0 - flick * rnd.random()
        on = 0.0 if f < show else 1.0
        lt.data.energy = b["watts"] * level_now * on
        lt.data.keyframe_insert("energy", frame=f)
        flame.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0 * level_now
        flame.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for sock in levels:
            sock.default_value = b["glow"] * level_now * rows[f - 1][3] * on
            sock.keyframe_insert("default_value", frame=f)
        rows[f - 1].append(round(level_now, 3))
    for o in (body, tip):
        for f, hide in ((1, show > 1), (show, False)):
            o.hide_render = hide
            o.keyframe_insert("hide_render", frame=f)
    report["houses"].append({"name": b["name"], "height_mm": round(top - z0, 1), "show_from": show,
                             "rows": rows})   # [frame, lift mm, tilt deg, share of glow, light level]

# ---- the room: a wooden shelf and a dark wall, one dim lamp behind the camera ----
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -0.9, -0.0003))
shelf = bpy.context.active_object
shelf.scale = (3.0, 2.1, 1)
shelf.data.materials.append(mat("shelf", srgb("#6B4A32"), rough=0.62))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.15, 0.6), rotation=(math.radians(90), 0, 0))
wall = bpy.context.active_object
wall.scale = (3.0, 1.6, 1)
wall.data.materials.append(mat("wall", srgb("#27303A"), rough=0.9))
world = bpy.data.worlds.new("room")
sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.012, 0.013, 0.017, 1)
bpy.ops.object.light_add(type="AREA", location=(-0.25, -0.75, 0.45))
lamp = bpy.context.active_object
lamp.data.size = 0.5
lamp.data.color = (1.0, 0.93, 0.85)
lamp.data.energy = cfg.get("lamp", 2.6)
lamp.rotation_euler = (math.radians(62), 0, math.radians(-18))

# ---- cameras: one per shot, switched on the shot's first frame ----
for i, s in enumerate(cfg["shots"]):
    bpy.ops.object.empty_add(location=s["look"][0])
    tgt = bpy.context.active_object
    bpy.ops.object.camera_add()
    cam = bpy.context.active_object
    cam.data.sensor_fit = "VERTICAL"
    cam.data.angle = math.radians(s["fov"])
    cam.data.clip_start = 0.005
    c = cam.constraints.new("TRACK_TO")
    c.target, c.track_axis, c.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
    f0, f1 = s["frames"]
    for f, k in ((f0, 0), (f1, 1)):
        cam.location = s["pos"][k]
        cam.keyframe_insert("location", frame=f)
        tgt.location = s["look"][k]
        tgt.keyframe_insert("location", frame=f)
    for o in (cam, tgt):
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"      # a steady drift from the first frame, no ease from rest
    mk = sc.timeline_markers.new(f"shot{i}", frame=f0)
    mk.camera = cam
    if i == 0:
        sc.camera = cam

if cfg.get("report"):
    json.dump(report, open(cfg["report"], "w"))

# ---- render ----
sc.render.engine = "BLENDER_EEVEE"
ee = sc.eevee
ee.taa_render_samples = cfg["samples"]
ee.use_bloom = True
ee.bloom_threshold = 0.9
ee.bloom_intensity = 0.06
ee.bloom_radius = 5.0
ee.use_soft_shadows = True
ee.shadow_cube_size = "1024"
ee.light_threshold = 0.0005
ee.use_gtao = True
sc.render.resolution_x, sc.render.resolution_y = cfg["size"]
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Filmic"
sc.view_settings.look = "Medium High Contrast"
sc.render.filepath = cfg["out"]
if cfg.get("report_only"):
    print("SCENE_OK")
elif cfg.get("stills"):
    for f in cfg["stills"]:
        sc.frame_set(f)
        sc.render.filepath = cfg["out"] + f"still_{f:04d}.png"
        bpy.ops.render.render(write_still=True)
    print("SCENE_OK")
else:
    sc.frame_start, sc.frame_end = cfg.get("from", 1), cfg.get("to", FRAMES)
    sc.render.use_overwrite = False
    sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
    print("SCENE_OK")
