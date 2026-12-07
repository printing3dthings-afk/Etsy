#!/usr/bin/env bash
# Fetch the design files the specs use into ./models (they live on the design branch; the Tin 3MF is Git LFS).
# Run from tools/video_pipeline/ (or the box copy). Needs git + curl. Re-runnable.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE"
REPO_URL=https://github.com/printing3dthings-afk/Etsy.git
BR=claude/new-session-o245bl
SRC="${SRC_REPO:-$HERE/.src_repo}"
[ -d "$SRC/.git" ] || git clone -q --filter=blob:none --no-checkout "$REPO_URL" "$SRC"
git -C "$SRC" fetch -q origin "$BR"
get() { mkdir -p "models/$(dirname "$1")"; git -C "$SRC" show "origin/$BR:openscad_models/$1" > "models/$1"
        if head -c 40 "models/$1" | grep -q git-lfs; then curl -sSL -o "models/$1" "https://media.githubusercontent.com/media/printing3dthings-afk/Etsy/$BR/openscad_models/$1"; fi; }
for p in frame glass snow; do get christmas_ornaments/name_globe/name_globe_$p.stl; done
for p in body roof trim accent; do get christmas_village/gingerbread/cookie_clock_tower/gingerbread_cookie_clock_tower_$p.stl; done
get clickers/gingerbread_tin/gingerbread_tin_canister.3mf
for h in candy_cane_chapel cocoa_cafe cottage; do for p in body roof trim accent; do get christmas_village/gingerbread/$h/gingerbread_${h}_$p.stl; done; done
for p in body roof trim accent; do get christmas_village/victorian/cottage/victorian_cottage_$p.stl; done
mkdir -p pipeline/fonts
for f in Montserrat-ExtraBold Poppins-Bold; do git -C "$SRC" show "origin/main:assets/fonts/$f.ttf" > "pipeline/fonts/$f.ttf" 2>/dev/null || true; done
echo "models ready in $HERE/models"
