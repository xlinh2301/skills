#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <input_tikz.tex> <output_stem> [dpi=300]" >&2
  exit 1
fi

INPUT_TEX="$1"
OUT_STEM="$2"
DPI="${3:-300}"

WORKDIR="$(cd "$(dirname "$INPUT_TEX")" && pwd)"
BASENAME="$(basename "$INPUT_TEX")"
STEM="${BASENAME%.tex}"

cd "$WORKDIR"
pdflatex -interaction=nonstopmode "$BASENAME" >/dev/null

if [ "${STEM}.pdf" != "${OUT_STEM}.pdf" ]; then
  cp "${STEM}.pdf" "${OUT_STEM}.pdf"
fi

pdftoppm -png -r "$DPI" -singlefile "${OUT_STEM}.pdf" "$OUT_STEM"
rm -f "${STEM}.aux" "${STEM}.log"
echo "Built ${OUT_STEM}.pdf and ${OUT_STEM}.png (${DPI} DPI)"
