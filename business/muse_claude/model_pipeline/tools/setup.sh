#!/bin/sh
# Installs the headless toolchain the weekly model pipeline needs (cloud workspace only).
# Copies of mesh_gate.py, virtual_printer.py, blender_render.py and bambu_slice.py come from
# the Etsy repo, branch claude/new-session-o245bl (commit 9db92d6), Dec 11 2026.
set -e
sudo apt-get update -qq || apt-get update -qq
(sudo apt-get install -y -qq prusa-slicer blender xvfb admesh || apt-get install -y -qq prusa-slicer blender xvfb admesh)
python3 -m pip install -q -U manifold3d
python3 -m pip install -q trimesh numpy scipy networkx shapely rtree pillow svgelements uharfbuzz fonttools brotli scikit-image
python3 tools/blender_render.py --check
