"""Runs inside Blender (blender -b -P blender_scene.py -- job.json).

Builds a cozy product scene from a job file and renders clean PNG frames
(no text). Phases, in frames: hook (finished + lit), build (layer-by-layer
reveal with a hotend), turntable, lightup (lights dim, battery-LED glow on).
"""
import bpy, json, math, sys, os
from mathutils import Vector, Matrix

job = json.load(open(sys.argv[sys.argv.index("--") + 1]))
S = 0.001  # mm -> m


def hex_rgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c] + [1.0]


# ---------- clean scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
fps = job.get("fps", 30)
scn.render.fps = fps
ph = job["phases"]  # frame numbers
F_END = ph["end"]
scn.frame_start, scn.frame_end = job.get("frame_start", 1), job.get("frame_end", F_END)

r = scn.render
r.engine = "CYCLES"
scn.cycles.device = "CPU"
scn.cycles.samples = job.get("samples", 24)
scn.cycles.use_adaptive_sampling = True
scn.cycles.adaptive_threshold = 0.02
scn.cycles.use_denoising = True
scn.cycles.denoiser = "OPENIMAGEDENOISE"
scn.cycles.max_bounces = 6
scn.cycles.transparent_max_bounces = 24
scn.cycles.diffuse_bounces = 3
scn.cycles.glossy_bounces = 2
scn.cycles.transmission_bounces = 4
scn.cycles.caustics_reflective = False
scn.cycles.caustics_refractive = False
scn.cycles.blur_glossy = 1.0
r.use_persistent_data = True
r.resolution_x, r.resolution_y = job["width"], job["height"]
r.resolution_percentage = 100
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.filepath = os.path.join(job["frames_dir"], "f_")
scn.view_settings.view_transform = "AgX"
scn.view_settings.look = "AgX - Medium High Contrast"
r.threads_mode = "AUTO"

# ---------- product ----------
root = bpy.data.objects.new("product_root", None)  # display pose (turntable spins this)
scn.collection.objects.link(root)
lift = bpy.data.objects.new("product_lift", None)  # print pose -> display pose
scn.collection.objects.link(lift)
lift.parent = root

mats = []
cut_nodes = []


def make_mat(name, p):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial")
    bsdf = N.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = hex_rgb(p["color"])
    fin = p.get("finish", "matte")
    bsdf.inputs["Roughness"].default_value = {"matte": 0.62, "satin": 0.42, "silk": 0.28, "glass": 0.35}.get(fin, 0.55)
    bsdf.inputs["Specular IOR Level"].default_value = 0.45
    shader = bsdf
    tr = p.get("translucent", 0.0)
    if tr > 0:
        tl = N.new("ShaderNodeBsdfTranslucent")
        tl.inputs["Color"].default_value = hex_rgb(job.get("pane_tint", "#FF9040")) if p.get("emit_when_lit", 0) > 0 else hex_rgb(p["color"])  # light through glazing is warm
        mix = N.new("ShaderNodeMixShader"); mix.inputs[0].default_value = tr
        L.new(bsdf.outputs[0], mix.inputs[1]); L.new(tl.outputs[0], mix.inputs[2])
        shader = mix
    em = p.get("emit_when_lit", 0.0)  # e.g. glazed panes: a little self-glow when the LED is on
    if em > 0:
        es = N.new("ShaderNodeEmission")
        es.inputs["Color"].default_value = hex_rgb(job.get("pane_color", "#FF7410"))  # lit glazing reads warm orange, not white
        es.inputs["Strength"].default_value = 0.0
        add = N.new("ShaderNodeAddShader")
        L.new(shader.outputs[0], add.inputs[0]); L.new(es.outputs[0], add.inputs[1])
        shader = add
        mats.append(("emit", es, em))
    # cross-section cap: inside (back) faces seen through the cut show as solid plastic, not a hollow shell
    geo = N.new("ShaderNodeNewGeometry")
    cap = N.new("ShaderNodeEmission"); cap.inputs["Color"].default_value = [c * 0.55 for c in hex_rgb(p["color"])[:3]] + [1]
    cap.inputs["Strength"].default_value = 1.0
    capmix = N.new("ShaderNodeMixShader")
    L.new(geo.outputs["Backfacing"], capmix.inputs[0]); L.new(shader.outputs[0], capmix.inputs[1]); L.new(cap.outputs[0], capmix.inputs[2])
    shader = capmix
    # layer-by-layer cut in print (object) coordinates: show z < cut
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    cut = N.new("ShaderNodeValue"); cut.outputs[0].default_value = 10.0
    cut.name = "cut"
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"
    L.new(sep.outputs[2], lt.inputs[0]); L.new(cut.outputs[0], lt.inputs[1])
    # glowing fresh layer band just under the cut
    d = N.new("ShaderNodeMath"); d.operation = "SUBTRACT"
    L.new(cut.outputs[0], d.inputs[0]); L.new(sep.outputs[2], d.inputs[1])
    band = N.new("ShaderNodeMath"); band.operation = "LESS_THAN"; band.inputs[1].default_value = 0.00045
    L.new(d.outputs[0], band.inputs[0])
    bes = N.new("ShaderNodeEmission"); bes.inputs["Color"].default_value = hex_rgb("#FF8A3D"); bes.inputs["Strength"].default_value = 6.0
    bmix = N.new("ShaderNodeMixShader")
    L.new(band.outputs[0], bmix.inputs[0]); L.new(shader.outputs[0], bmix.inputs[1]); L.new(bes.outputs[0], bmix.inputs[2])
    tsp = N.new("ShaderNodeBsdfTransparent")
    cmix = N.new("ShaderNodeMixShader")
    L.new(lt.outputs[0], cmix.inputs[0]); L.new(tsp.outputs[0], cmix.inputs[1]); L.new(bmix.outputs[0], cmix.inputs[2])
    L.new(cmix.outputs[0], out.inputs[0])
    cut_nodes.append(cut)
    return m


objs = []
for i, p in enumerate(job["parts"]):
    bpy.ops.wm.stl_import(filepath=p["file"])
    ob = bpy.context.selected_objects[0]
    ob.name = f"part_{i}_{p.get('name','')}"[:60]
    M = Matrix(p.get("matrix")) if p.get("matrix") else Matrix.Identity(4)
    ob.data.transform(Matrix.Scale(S, 4) @ M)  # bake assembly placement into the mesh: object coords = assembled print coords
    ob.data.materials.append(make_mat(f"mat_{i}", p))
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    ob.parent = lift
    objs.append(ob)

# bounds in print coords
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for ob in objs:
    for v in ob.data.vertices:
        for k in range(3):
            mn[k] = min(mn[k], v.co[k]); mx[k] = max(mx[k], v.co[k])
ctr = (mn + mx) / 2
size = mx - mn
z0, z1 = mn.z, mx.z
# center parts on the lift empty
for ob in objs:
    ob.location = (-ctr.x, -ctr.y, -ctr.z)
pose = job.get("display_rotation", [0, 0, 0])  # degrees, print pose -> display pose
lift_rot_display = [math.radians(a) for a in pose]
# display bounds (rotate bbox corners)
R = Matrix.Rotation(lift_rot_display[0], 4, "X") @ Matrix.Rotation(lift_rot_display[1], 4, "Y") @ Matrix.Rotation(lift_rot_display[2], 4, "Z")
R = Matrix.Rotation(lift_rot_display[2], 4, "Z") @ Matrix.Rotation(lift_rot_display[1], 4, "Y") @ Matrix.Rotation(lift_rot_display[0], 4, "X")
corners = [R @ Vector(((mn.x if a else mx.x) - ctr.x, (mn.y if b else mx.y) - ctr.y, (mn.z if c else mx.z) - ctr.z)) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
dmin = Vector([min(c[k] for c in corners) for k in range(3)])
dmax = Vector([max(c[k] for c in corners) for k in range(3)])
dh = dmax.z - dmin.z
dw = max(dmax.x - dmin.x, dmax.y - dmin.y)
hover = job.get("hover_mm", 0.0) * S
root.location = (0, 0, -dmin.z + hover)  # display pose sits on the floor (z=0) or hovers
flat_build = job.get("build_pose") == "flat"
ph_h_print = size.z
# flat build: during build the object lies in print pose on the floor
flat_root_z = ph_h_print / 2

# ---------- animation ----------
def key(obj, path, frame, value, idx=-1):
    if idx >= 0:
        getattr(obj, path)[idx] = value
        obj.keyframe_insert(path, index=idx, frame=frame)
    else:
        setattr(obj, path, value)
        obj.keyframe_insert(path, frame=frame)

H0, B0, T0, L0 = ph["hook"], ph["build"], ph["turntable"], ph["lightup"]
# lightup: true  -> tea-light village pieces: lights dim, battery-LED glow comes on.
# lightup: false -> everything else: a lit hero/reveal beat (full light, slow push-in). Never a flame.
LIGHTUP = job.get("lightup", True)
front = math.radians(job.get("front_yaw", 0))
# yaw (turntable) on root z
key(root, "rotation_euler", H0, front + math.radians(-18), 2)
key(root, "rotation_euler", B0 - 1, front + math.radians(8), 2)
key(root, "rotation_euler", B0, front + math.radians(-35), 2)
key(root, "rotation_euler", T0, front + math.radians(25), 2)
if job.get("lightup_spin", True) and LIGHTUP:
    key(root, "rotation_euler", L0, front + math.radians(25 + 360), 2)
    key(root, "rotation_euler", F_END, front + math.radians(360 + 360 + 0), 2)
else:  # flat pieces and reveals: land on the front, then a gentle sway
    l0 = 360 if not job.get("lightup_spin", True) else 25 + 360  # same as the turntable always ended
    key(root, "rotation_euler", L0, front + math.radians(l0), 2)
    key(root, "rotation_euler", F_END, front + math.radians(l0 + job.get("reveal_sway", 12)), 2)
# lightup: ease the last turn to land on the front
for fc in root.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"
fc = root.animation_data.action.fcurves[0]
fc.keyframe_points[-1].interpolation = "BEZIER"; fc.keyframe_points[-2].interpolation = "SINE"; fc.keyframe_points[-2].easing = "EASE_OUT"
fc.keyframe_points[0].interpolation = "LINEAR"

if flat_build:
    # hook: display pose; build: print pose lying on the plate; then stand up
    key(lift, "rotation_euler", H0, Vector(lift_rot_display))
    key(lift, "rotation_euler", B0 - 1, Vector(lift_rot_display))
    key(lift, "rotation_euler", B0, Vector((0, 0, 0)))
    key(lift, "rotation_euler", T0 - int(0.2 * fps), Vector((0, 0, 0)))
    key(lift, "rotation_euler", T0 + int(0.6 * fps), Vector(lift_rot_display))
    rz_disp = -dmin.z + hover
    rz_flat = ph_h_print / 2
    key(root, "location", H0, rz_disp, 2); key(root, "location", B0 - 1, rz_disp, 2)
    key(root, "location", B0, rz_flat, 2); key(root, "location", T0 - int(0.2 * fps), rz_flat, 2)
    key(root, "location", T0 + int(0.6 * fps), rz_disp, 2)
else:
    lift.rotation_euler = lift_rot_display

# layer cut: hook shows everything, build reveals bottom -> top
build_end = B0 + int((T0 - B0) * 0.86)
for cut in cut_nodes:
    v = cut.outputs[0]
    v.default_value = 10.0; v.keyframe_insert("default_value", frame=H0)
    v.default_value = 10.0; v.keyframe_insert("default_value", frame=B0 - 1)
    v.default_value = z0 - 0.0002; v.keyframe_insert("default_value", frame=B0)
    v.default_value = z1 + 0.0006; v.keyframe_insert("default_value", frame=build_end)
    v.default_value = 10.0; v.keyframe_insert("default_value", frame=build_end + 1)
    m = cut.id_data
    for fcu in m.animation_data.action.fcurves:
        for kp in fcu.keyframe_points:
            kp.interpolation = "CONSTANT"
        fcu.keyframe_points[2].interpolation = "LINEAR"

# hotend: a stylized nozzle that rides over the layer being printed.
# The tip sits a hair ABOVE the current layer top and follows the real outline of the layer
# (taken from the model's own vertices at that height). Everything above the cut is invisible,
# so the nozzle body can never intersect printed geometry.
noz = None
if job.get("hotend", True):
    import numpy as np
    hs = min(1.7, max(0.8, min(size.x, size.y) / 0.06))
    clr = 0.0007 * hs  # apex clearance above the layer top
    def mk(prim, name, col, metal, rough, **kw):
        getattr(bpy.ops.mesh, prim)(**kw)
        o = bpy.context.object; o.name = name
        mm = bpy.data.materials.new(name); mm.use_nodes = True
        b = mm.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = hex_rgb(col); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
        o.data.materials.append(mm); return o
    tip = mk("primitive_cone_add", "noz_tip", "#C9A227", 1.0, 0.3, vertices=24, radius1=0.0022 * hs, radius2=0.0004 * hs, depth=0.0035 * hs)
    tip.rotation_euler = (math.pi, 0, 0); tip.location = (0, 0, 0.00175 * hs)
    blk = mk("primitive_cube_add", "noz_block", "#2B2D31", 0.2, 0.3, size=0.0075 * hs)
    blk.scale = (1.0, 1.0, 1.0); blk.location = (0, 0, 0.0035 * hs + 0.0045 * hs)
    rod = mk("primitive_cylinder_add", "noz_rod", "#2B2D31", 0.2, 0.4, vertices=16, radius=0.0016 * hs, depth=0.07 * hs)
    rod.location = (0, 0, 0.0035 * hs + 0.009 * hs + 0.035 * hs)
    noz = bpy.data.objects.new("hotend", None); scn.collection.objects.link(noz)
    for o in (tip, blk, rod):
        o.parent = noz
    # printed vertices in print coordinates (meters), all parts
    def _verts(ob):
        a = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("co", a); return a.reshape(-1, 3)
    V = np.concatenate([_verts(ob) for ob in objs])
    cxy = V[:, :2].mean(axis=0)
    ang = np.arctan2(V[:, 1] - cxy[1], V[:, 0] - cxy[0])
    n = build_end - B0
    last_xy = None
    for f in range(B0, build_end + 1, 2):
        t = (f - B0) / max(1, n)
        zc = (z0 - 0.0002) + t * (z1 - z0 + 0.0008)  # the layer top, same ramp as the cut
        band = np.abs(V[:, 2] - zc) < 0.0016 * hs
        if band.sum() < 8:  # fall back to the nearest layers
            band = np.abs(V[:, 2] - zc) <= np.sort(np.abs(V[:, 2] - zc))[min(len(V) - 1, 200)]
        P = V[band]; A = ang[band]
        a = t * math.pi * 2 * 7
        d = np.abs((A - a + math.pi) % (2 * math.pi) - math.pi)
        sel = np.argsort(d)[:max(6, min(60, len(d) // 20))]
        x, y = P[sel, 0].mean(), P[sel, 1].mean()
        if last_xy is not None:  # keep the path smooth
            x = 0.5 * x + 0.5 * last_xy[0]; y = 0.5 * y + 0.5 * last_xy[1]
        last_xy = (x, y)
        scn.frame_set(f)
        wp = lift.matrix_world @ Vector((x - ctr.x, y - ctr.y, zc - ctr.z))
        noz.location = (wp.x, wp.y, wp.z + clr); noz.keyframe_insert("location", frame=f)
    for o in (noz, tip, blk, rod):
        for f, hide in ((1, True), (B0, False), (build_end + 1, True)):
            o.hide_render = hide; o.keyframe_insert("hide_render", frame=f)
    scn.frame_set(1)

# ---------- world, floor, backdrop ----------
world = bpy.data.worlds.new("w"); scn.world = world; world.use_nodes = True
wb = world.node_tree.nodes["Background"]
wb.inputs["Color"].default_value = hex_rgb(job.get("world_color", "#1B2338"))
wb.inputs["Strength"].default_value = 0.35

# floor: soft snow with a radial fade so it melts into the backdrop
bpy.ops.mesh.primitive_plane_add(size=1.2, location=(0, 0, 0))
floor = bpy.context.object
fm = bpy.data.materials.new("floor"); fm.use_nodes = True
nt = fm.node_tree; N = nt.nodes; L = nt.links
fb = N["Principled BSDF"]
fb.inputs["Base Color"].default_value = hex_rgb(job.get("floor_color", "#A39A8D"))
fb.inputs["Roughness"].default_value = 0.85
tc = N.new("ShaderNodeTexCoord"); grad = N.new("ShaderNodeTexGradient"); grad.gradient_type = "SPHERICAL"
mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (5.0, 5.0, 5.0)
L.new(tc.outputs["Object"], mp.inputs[0]); L.new(mp.outputs[0], grad.inputs[0])
ramp = N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[1].position = 0.55
L.new(grad.outputs[1], ramp.inputs[0])
tsp = N.new("ShaderNodeBsdfTransparent"); mix = N.new("ShaderNodeMixShader")
L.new(ramp.outputs[0], mix.inputs[0]); L.new(tsp.outputs[0], mix.inputs[1]); L.new(fb.outputs[0], mix.inputs[2])
L.new(mix.outputs[0], N["Material Output"].inputs[0])
floor.data.materials.append(fm)

# camera
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); scn.collection.objects.link(cam)
scn.camera = cam
cam_d.lens = job.get("lens", 70)
cam_d.sensor_fit = "VERTICAL"; cam_d.sensor_height = 24 * 16 / 9  # vertical FOV fixed; extra width is for the square cut
elev = math.radians(job.get("camera_elevation", 14))
# fit: product height takes `fill` of the frame height (vertical frames keep room for text)
fill = job.get("fill", 0.42)
vfov = 2 * math.atan(cam_d.sensor_height / 2 / cam_d.lens)
target_h = max(dh, dw * 1.15)
dist = (target_h / fill) / (2 * math.tan(vfov / 2)) + dw * 0.25
look = Vector((0, 0, hover + dh * job.get("look_height", 0.48)))
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = job.get("fstop", 5.6)
cam_d.clip_start = 0.005; cam_d.clip_end = 20


def cam_at(f, d, e, yaw=0.0, lz=None):
    lz = look.z if lz is None else lz
    p = Vector((d * math.sin(yaw) * math.cos(e), -d * math.cos(yaw) * math.cos(e), lz + d * math.sin(e)))
    cam.location = p
    dirv = Vector((0, 0, lz)) - p
    cam.rotation_euler = dirv.to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    cam_d.dof.focus_distance = dirv.length; cam_d.dof.keyframe_insert("focus_distance", frame=f)


cam_at(H0, dist * 0.98, elev); cam_at(B0 - 1, dist * 0.90, elev)
if flat_build:
    lzf = ph_h_print / 2
    cam_at(B0, dist * 0.92, math.radians(42), lz=lzf); cam_at(T0 - int(0.2 * fps), dist * 0.86, math.radians(36), lz=lzf)
    cam_at(T0 + int(0.6 * fps), dist * 1.0, elev)
else:
    cam_at(B0, dist * 1.02, elev + math.radians(10)); cam_at(T0 - 1, dist * 0.94, elev + math.radians(6))
cam_at(T0 + (0 if not flat_build else int(0.6 * fps) + 1), dist * 1.0, elev)
cam_at(L0, dist * 0.97, elev)
if LIGHTUP:
    cam_at(F_END, dist * 0.86, elev * 0.9)
else:  # reveal: slow push-in on the hero detail (name, lid ...)
    cam_at(F_END, dist * job.get("reveal_dist", 0.70), elev * job.get("reveal_elev", 0.8),
           lz=hover + dh * job.get("reveal_look", job.get("look_height", 0.48)))
for fcu in cam.animation_data.action.fcurves:
    for kp in fcu.keyframe_points:
        kp.interpolation = "SINE"; kp.easing = "EASE_IN_OUT"
# hard cuts between phases
for fcu in cam.animation_data.action.fcurves:
    for kp in fcu.keyframe_points:
        if int(kp.co.x) in (B0 - 1,):
            kp.interpolation = "CONSTANT"

# backdrop: emissive plane far behind the product with the bokeh images (day/night), locked to camera
bpy.ops.mesh.primitive_plane_add(size=1.0)
bd = bpy.context.object
bd.parent = cam
bd_dist = dist * 3.0
hh = 2 * bd_dist * math.tan(vfov / 2) * 1.08
bd.scale = (hh * job["width"] / job["height"], hh, 1)
bd.location = (0, 0, -bd_dist)
bm = bpy.data.materials.new("backdrop"); bm.use_nodes = True
nt = bm.node_tree; N = nt.nodes; L = nt.links; N.clear()
o = N.new("ShaderNodeOutputMaterial")
tday = N.new("ShaderNodeTexImage"); tday.image = bpy.data.images.load(job["bg_day"])
tnight = N.new("ShaderNodeTexImage"); tnight.image = bpy.data.images.load(job["bg_night"])
mixc = N.new("ShaderNodeMix"); mixc.data_type = "RGBA"
night = N.new("ShaderNodeValue"); night.name = "night"
L.new(night.outputs[0], mixc.inputs[0]); L.new(tday.outputs[0], mixc.inputs[6]); L.new(tnight.outputs[0], mixc.inputs[7])
em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.0
L.new(mixc.outputs[2], em.inputs[0])
# backdrop is only seen by the camera (no light into the scene)
lp = N.new("ShaderNodeLightPath"); tsp = N.new("ShaderNodeBsdfTransparent"); m2 = N.new("ShaderNodeMixShader")
L.new(lp.outputs["Is Camera Ray"], m2.inputs[0]); L.new(tsp.outputs[0], m2.inputs[1]); L.new(em.outputs[0], m2.inputs[2])
L.new(m2.outputs[0], o.inputs[0])
bd.data.materials.append(bm)
bd.visible_shadow = False

# ---------- lights ----------
def area(name, loc, energy, color, size_m):
    ld = bpy.data.lights.new(name, "AREA"); ld.energy = energy; ld.color = color; ld.size = size_m
    lo = bpy.data.objects.new(name, ld); scn.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector((0, 0, look.z)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ld

k = max(dh, dw)
key_l = area("key", (-k * 2.2, -k * 2.6, k * 2.6), 0, (1.0, 0.93, 0.85), k * 1.6)
fill_l = area("fill", (k * 2.8, -k * 1.5, k * 1.2), 0, (0.85, 0.9, 1.0), k * 2.0)
rim_l = area("rim", (k * 0.6, k * 2.8, k * 2.0), 0, (1.0, 0.75, 0.45), k * 1.2)
# energies scale with distance^2 (1 m reference)
ks = (k / 0.07) ** 2
day = dict(key=2.4 * ks, fill=0.8 * ks, rim=2.2 * ks, world=0.07)
nightv = dict(key=0.35 * ks, fill=0.12 * ks, rim=1.6 * ks, world=0.02)  # dusk teaser (the hook)
dark = dict(key=0.30 * ks, fill=0.10 * ks, rim=0.28 * ks, world=0.010)  # lights out: 12-13% of day (key 2.4, fill 0.8, rim 2.2)

glow_mode = job.get("glow", "interior")
gl = bpy.data.lights.new("led", "POINT"); gl.color = tuple(hex_rgb(job.get("glow_color", "#FFA957"))[:3])
gl.shadow_soft_size = 0.006
glo = bpy.data.objects.new("led", gl); scn.collection.objects.link(glo)
if glow_mode == "interior":
    glo.parent = root
    glo.location = (0, 0, -dh / 2 * 0 + job.get("led_height_frac", 0.22) * dh)  # root origin is at product center height
    glo.location = (0, 0, (-dh / 2 + job.get("led_height_frac", 0.22) * dh))
    glow_on = job.get("glow_energy", 12.0) * (k / 0.07) ** 2
else:  # backlight halo: warm light behind and above the product
    glo.location = (0, k * 0.9, look.z + k * 0.2)
    gl.shadow_soft_size = k * 0.6
    glow_on = job.get("glow_energy", 18.0) * ks

def light_state(f, s, glow):
    key_l.energy = s["key"]; key_l.keyframe_insert("energy", frame=f)
    fill_l.energy = s["fill"]; fill_l.keyframe_insert("energy", frame=f)
    rim_l.energy = s["rim"]; rim_l.keyframe_insert("energy", frame=f)
    wb.inputs["Strength"].default_value = s["world"]; wb.inputs["Strength"].keyframe_insert("default_value", frame=f)
    night.outputs[0].default_value = 1.0 if s is not day else 0.0
    night.outputs[0].keyframe_insert("default_value", frame=f)
    em.inputs["Strength"].default_value = 0.35 if s is dark else (0.85 if s is nightv else 1.0)  # room behind goes dim too
    em.inputs["Strength"].keyframe_insert("default_value", frame=f)
    gl.energy = glow; gl.keyframe_insert("energy", frame=f)
    for kind, es, amt in mats:
        es.inputs["Strength"].default_value = amt * (glow / glow_on if glow_on else 0)
        es.inputs["Strength"].keyframe_insert("default_value", frame=f)

light_state(H0, nightv, glow_on)
light_state(B0 - 1, nightv, glow_on)
light_state(B0, day, 0)
light_state(L0 + int(0.3 * fps), day, 0)
if LIGHTUP:
    light_state(L0 + int(0.8 * fps), dark, 0)  # lights go down to ~12% over 0.5 s
    light_state(L0 + int(1.0 * fps), dark, glow_on * 0.2)  # click: the LED comes on
    light_state(L0 + int(1.8 * fps), dark, glow_on)  # warm up like an LED tea light, then HOLD to the end card
    light_state(F_END, dark, glow_on)  # explicit hold: no key after this, nothing can drift back to daylight
else:
    light_state(F_END, day, 0)  # reveal: stays in full light
for idb in (key_l, fill_l, rim_l, gl):
    for fcu in idb.animation_data.action.fcurves:
        for kp in fcu.keyframe_points:
            kp.interpolation = "LINEAR"
        fcu.keyframe_points[1].interpolation = "CONSTANT"
for idb in (world.node_tree, bm.node_tree):
    if idb.animation_data:
        for fcu in idb.animation_data.action.fcurves:
            for kp in fcu.keyframe_points:
                kp.interpolation = "LINEAR"
            fcu.keyframe_points[1].interpolation = "CONSTANT"
for kind, es, amt in mats:
    for fcu in es.id_data.animation_data.action.fcurves:
        if "Strength" in fcu.data_path or "inputs" in fcu.data_path:
            for kp in fcu.keyframe_points:
                kp.interpolation = "LINEAR"

# bake summary for the compositor
json.dump({"frames": [scn.frame_start, scn.frame_end], "dist": dist, "dh": dh, "dw": dw},
          open(os.path.join(job["frames_dir"], "scene_info.json"), "w"))
if job.get("save_blend"):
    bpy.ops.wm.save_as_mainfile(filepath=job["save_blend"])
if job.get("only_frames") is not None:
    for f in job["only_frames"]:
        scn.frame_set(f)
        r.filepath = os.path.join(job["frames_dir"], f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
