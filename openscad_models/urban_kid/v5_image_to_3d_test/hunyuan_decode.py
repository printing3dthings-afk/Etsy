"""Second half of the CPU run: turn saved Hunyuan3D-2 shape latents into a mesh.
Runs in its own process so the generator model is not in memory.
Usage: hunyuan_decode.py <latents.pt> <out.glb> [octree_resolution]"""
import os
import sys
import time

sys.path.insert(0, os.environ["HUNYUAN3D_SRC"])   # a clone of github.com/Tencent-Hunyuan/Hunyuan3D-2

import torch

from hy3dgen.shapegen.models.autoencoders import ShapeVAE
from hy3dgen.shapegen.pipelines import export_to_trimesh

lat, out = sys.argv[1], sys.argv[2]
octree = int(sys.argv[3]) if len(sys.argv) > 3 else 380
t0 = time.time()
vae = ShapeVAE.from_pretrained("tencent/Hunyuan3D-2", subfolder="hunyuan3d-vae-v2-0-turbo",
                               use_safetensors=True, device="cpu")
vae.to(dtype=torch.float32)
vae.enable_flashvdm_decoder(enabled=True, adaptive_kv_selection=True, topk_mode="mean", mc_algo="mc")
with torch.inference_mode():
    latents = torch.load(lat).to(torch.float32)
    latents = vae(1.0 / vae.scale_factor * latents)
    outputs = vae.latents2mesh(latents, bounds=1.01, mc_level=0.0, num_chunks=8000,
                               octree_resolution=octree, mc_algo="mc", enable_pbar=True)
mesh = export_to_trimesh(outputs)[0]
print(f"decoded at octree {octree} in {time.time() - t0:.0f}s: {len(mesh.faces)} faces, watertight {mesh.is_watertight}", flush=True)
mesh.export(out)
