#!/bin/bash
# Team Room page tests: drives the real page in the artifact viewer emulator with a stand-in database.
# Needs the emulator (artifact-emulator skill, step 1). Usage: SHELL_DIR=... RUNTIME_DIR=... ./run_all.sh
set -u -o pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../../.." && pwd)
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT
python3 -c "import sys,json; sys.path.insert(0,'$HERE/..'); import relay; print(json.dumps(relay.board(open('$ROOT/STATUS.md').read())))" > "$WORK/board.json"
fail=0
for a in "empty|db" "seeded|db" "phone|db" "phone320dark|db" "phone430dark|db" "dark|db" "wake|db" "wakegone|db" "wakeconsent|db" "wakeclaude|db" "wakeoff|db,comments" "offline|db|--knob|dbOffline" "readonly|db|--viewer|view-only" "nodb"; do
  IFS='|' read -r sc caps rest1 rest2 <<< "$a"
  extra=""; [ -n "${caps:-}" ] && extra=", \"--caps\", \"$caps\""; [ -n "${rest1:-}" ] && extra="$extra, \"$rest1\", \"$rest2\""
  ARGS="[\"$HERE/../team_room.html\", \"--shell-dir\", \"$SHELL_DIR\", \"--runtime-dir\", \"$RUNTIME_DIR\"$extra]"
  echo "== $sc"
  sed -e "s#__SERVE_ARGS__#$ARGS#" -e "s#__SCENARIO__#$sc#" -e "s#__BOARD__#$WORK/board.json#" "$HERE/runner.js" \
    | ( cd / && HOME=/ NODE_OPTIONS= NODE_PATH= NODE_COMPILE_CACHE= NODE_DISABLE_COMPILE_CACHE=1 "${NODE:-/opt/node22/bin/node}" - ) 2>&1 | grep -v '^\[frame-emulator\]' || fail=1
done
exit $fail
