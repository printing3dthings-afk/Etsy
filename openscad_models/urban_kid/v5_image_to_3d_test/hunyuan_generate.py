"""Run Tencent's open Hunyuan3D-2 shape model on the CPU (no GPU here).
Usage: hunyuan_cpu.py <image> <out.glb> [octree_resolution] [steps] [subfolder]"""
import os
import sys
import time

sys.path.insert(0, os.environ["HUNYUAN3D_SRC"])   # a clone of github.com/Tencent-Hunyuan/Hunyuan3D-2

import torch
from PIL import Image

from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline

image_path, out = sys.argv[1], sys.argv[2]
octree = int(sys.argv[3]) if len(sys.argv) > 3 else 380
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 5
subfolder = sys.argv[5] if len(sys.argv) > 5 else "hunyuan3d-dit-v2-0-turbo"

t0 = time.time()
pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
    "tencent/Hunyuan3D-2", subfolder=subfolder, use_safetensors=True,
    device="cpu", dtype=torch.float32,
)
if "turbo" in subfolder:
    pipeline.enable_flashvdm()
    pipeline.vae.to(dtype=torch.float32)   # the turbo decoder loads as half precision, which the CPU path cannot mix
print(f"model loaded in {time.time() - t0:.0f}s", flush=True)

image = Image.open(image_path)
if image.mode != "RGBA":
    # only when no cutout was made beforehand: this loads a second large model
    from hy3dgen.rembg import BackgroundRemover
    image = BackgroundRemover()(image.convert("RGB"))

t1 = time.time()
latents = pipeline(image=image, num_inference_steps=steps, octree_resolution=octree,
                   num_chunks=8000, generator=torch.manual_seed(12345), output_type="latent")
torch.save(latents, out + ".latents.pt")
print(f"shape latents generated in {time.time() - t1:.0f}s -> {out}.latents.pt", flush=True)
