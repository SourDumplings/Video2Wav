#!/usr/bin/env bash
# Force bash even if called with `sh run.sh`
[ -n "$BASH_VERSION" ] || exec bash "$0" "$@"

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
IN_DIR="$SCRIPT_DIR/in"
OUT_DIR="$SCRIPT_DIR/out"

python3 "$SCRIPT_DIR/extract.py" "$IN_DIR" "$OUT_DIR"
