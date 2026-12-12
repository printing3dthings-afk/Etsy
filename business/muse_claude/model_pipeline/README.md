# Model pipeline
Weekly: research -> pick 3 original ideas (Mondays) -> build in code -> mesh gate -> slicer check (no supports) -> renders checked by eye -> fact sheet -> hand-off to Scott's private MakerWorld.
- ROUTINE_PROMPT.md: the weekly routine's prompt.
- tools/: setup.sh, clearance_check.py (print-in-place gap gate), models.py (Dec 11 test batch builders), mesh_gate.py, virtual_printer.py, blender_render.py, bambu_slice.py (Bambu Studio CLI; needs Flathub, which this workspace's network blocks).
- tools/print_shapes.py (Dec 11): text in any catalog font and SVG artwork -> raised, cut-in or two-colour inlay shapes, plus a too-thin-to-print check. Fonts: /mnt/project-files/assets/fonts/ (README.md and catalog.json list each font's licence and smallest printable letter height). SVGs: /mnt/project-files/assets/svg/ (README.md says which artwork may be used). Same files in the repo: fonts/, assets/svg/, tools/print_shapes.py.
- <date>/<model>/: STLs, RENDER_*.png (renders, not photos), slicer check JSON, FACTS.md.
- LOG.md: every model made or rejected, with the reason.
