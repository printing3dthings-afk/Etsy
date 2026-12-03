#!/bin/bash
# Export the six One-Line Christmas v3 ornaments, one STL each:  ./build.sh
# Fails loudly on any OpenSCAD error or warning.
set -e
cd "$(dirname "$0")"
export OPENSCADPATH="$(cd ../../../assets/openscad_libs && pwd)"
mkdir -p logs
for n in 1 2 3 4 5 6; do
  openscad -D design=$n -o one_line_v3_ornament_$n.stl one_line_v3.scad > logs/build_$n.log 2>&1 &
done
wait
if grep -h "WARNING\|ERROR" logs/build_*.log; then echo "BUILD FAILED"; exit 1; fi
python3 ../line_art_check.py one_line_v3_ornament_{1..6}.stl
