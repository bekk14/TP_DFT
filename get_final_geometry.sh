#!/usr/bin/env bash
set -euo pipefail
f=${1:?Usage: ./get_final_geometry.sh output.out}
cell_line=$(grep -n 'CELL_PARAMETERS' "$f" | tail -1 | cut -d: -f1)
pos_line=$(grep -n 'ATOMIC_POSITIONS' "$f" | tail -1 | cut -d: -f1)
if [ -n "$cell_line" ]; then sed -n "${cell_line},$((cell_line+3))p" "$f"; fi
if [ -n "$pos_line" ]; then sed -n "${pos_line},$((pos_line+4))p" "$f"; fi
