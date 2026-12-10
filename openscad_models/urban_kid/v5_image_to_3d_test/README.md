# Urban Kid v5 test: image-to-3D run by Claude (2026-12-10)

Scott, Dec 10: "find out if you can make 3d images like benson did for urban kid. With the highest detail
possible", then "Yes" to running Hunyuan3D-2 on this machine with the output kept private.

**Answer: yes.** Tencent's open Hunyuan3D-2 shape model runs on the cloud container's CPU (no graphics card, no
account, no cost) and returns a closed mesh from one picture.

**Status: a test, not a product.** Nothing here is printed. `compare_three_RENDER.jpg` is a design-review render,
not a photo. The meshes were not committed; the two scripts and the settings below rebuild them.

## What was run
- **Input:** a front render of Benson's own mesh (`../v3_hunyuan/source/hunyuan-white-mesh.glb`), because his
  concept art (`concept-front.webp`) is not in the repo. A copy of a copy, so some detail was lost before the model
  saw it.
- **Model:** `tencent/Hunyuan3D-2` from Hugging Face, shape only, no texture.

| Run | Settings | Time on 4 CPU cores | Result |
|---|---|---|---|
| Fast | `hunyuan3d-dit-v2-0-turbo`, 5 steps, mesh grid 380 | 140 s shape + 49 s mesh | 398,284 triangles, closed after dropping one 2-triangle speck |
| Fast, finer mesh | same shape, mesh grid 512 | 79 s mesh | 701,164 triangles, closed |
| Full | `hunyuan3d-dit-v2-0`, 50 steps, mesh grid 512 | 2,607 s shape + 72 s mesh | 728,644 triangles, largest body closed, `mesh_gate` PASSED at 190 mm tall |

## What the comparison shows
- The full run keeps the chain and pendant, the cargo pockets and the hoodie pocket. The fast run loses the pendant.
- **Both are softer than Benson's in the face:** no eyebrows, no mouth line. Benson worked from colour concept art;
  these runs worked from a one-colour render.
- So the method works here, and the input picture is the limit that matters next.

## How to run it again
1. `python3 -m venv venv`, then inside it: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`
   and `pip install transformers==4.48.3 diffusers==0.32.2 einops omegaconf opencv-python-headless accelerate rembg onnxruntime pygltflib trimesh`.
2. `git clone --depth 1 https://github.com/Tencent-Hunyuan/Hunyuan3D-2` and set `HUNYUAN3D_SRC` to that folder.
3. Cut the picture's background out first, in its own process (`rembg`, model `u2net`), and save an RGBA PNG.
4. `python hunyuan_generate.py cutout.png out 512 50 hunyuan3d-dit-v2-0` writes `out.latents.pt`.
5. `python hunyuan_decode.py out.latents.pt out.glb 512` writes the mesh.

## Four things that broke on the way (each cost a run)
- **Newest `transformers` (5.x) cannot load the model's image encoder:** its layer names changed. Pin 4.48.3, and
  `diffusers` 0.32.2 to match.
- **Out of memory with everything in one process** (15 GB machine). The background remover, the generator and the
  mesh decoder each run in their own process; steps 3 to 5 above.
- **The fast decoder loads as half precision,** which the CPU path cannot mix with full precision. The scripts cast
  it to float32.
- **Hosted demos (TRELLIS.2, Hi3DGen, Hunyuan3D-2.1 on Hugging Face) refuse anonymous use:** "exceeded your ZeroGPU
  runs limit". They need an account token, which this session does not have.

## Licence: same as v3
Tencent Hunyuan3D 2.0 Community Licence. It does not cover the EU, the United Kingdom or South Korea. Scott's
decision of Nov 26 stands for anything made this way: private only, not public, not listed, not in posts, until he
says otherwise. See `../v3_hunyuan/README.md`.

## Not tried
- **TRELLIS.2**, which one Nov 2026 paper (SuperFine3D, arXiv 2611.29630) found keeps finer relief than
  Hunyuan3D-2.1. It needs a CUDA graphics card or a Hugging Face token.
- **Hunyuan3D-2.1** on CPU: its shape model is about three times the size and would not fit in this machine's memory.
- **A colour concept image as input.**
