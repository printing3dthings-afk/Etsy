"""Product masks for the caption-avoid check.

Runs inside Blender: blender -b -P mask_probe.py -- <frames/job.json> <outdir>
Rebuilds the same scene as blender_scene.py (same job file, so the same camera and animation),
then renders a fast 360x480 object-index pass: white = product parts or nozzle. Writes
<outdir>/mask_####.png for every rendered frame. Takes about 1-2 min per reel.
"""
import bpy, json, os, sys
args = sys.argv[sys.argv.index("--") + 1:]
job_path, out = args[0], args[1]
os.makedirs(out, exist_ok=True)
job = json.load(open(job_path))
job["frames_dir"] = out
job.pop("only_frames", None)
job.pop("save_blend", None)
jp = os.path.join(out, "job_probe.json"); json.dump(job, open(jp, "w"))
sys.argv = sys.argv[:sys.argv.index("--") + 1] + [jp]
code = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scene.py")).read()
marker = "if job.get(\"only_frames\") is not None:"
assert marker in code
code = code[:code.index(marker)]  # build the scene, do not render it
exec(compile(code, "blender_scene.py", "exec"), {"__name__": "__main__"})
scn = bpy.context.scene
for o in scn.objects:
    o.pass_index = 1 if (o.name.startswith("part_") or o.name.startswith("noz")) else 0
bpy.context.view_layer.use_pass_object_index = True
scn.cycles.samples = 1
scn.cycles.use_denoising = False
scn.cycles.use_adaptive_sampling = False
scn.render.resolution_x, scn.render.resolution_y = 360, 480
scn.render.resolution_percentage = 100
scn.render.use_compositing = True
scn.use_nodes = True
nt = scn.node_tree; nt.nodes.clear()
rl = nt.nodes.new("CompositorNodeRLayers")
gt = nt.nodes.new("CompositorNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5
fo = nt.nodes.new("CompositorNodeOutputFile")
fo.format.file_format = "PNG"; fo.format.color_mode = "BW"; fo.base_path = out
fo.file_slots[0].path = "mask_"
nt.links.new(rl.outputs["IndexOB"], gt.inputs[0])
nt.links.new(gt.outputs[0], fo.inputs[0])
comp = nt.nodes.new("CompositorNodeComposite"); nt.links.new(gt.outputs[0], comp.inputs[0])
scn.render.filepath = os.path.join(out, "x_")
bpy.ops.render.render(animation=True)
