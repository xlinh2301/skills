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
if ! pdflatex -interaction=nonstopmode "$BASENAME" >"${STEM}.compile.log" 2>&1; then
  grep -nE '^!|Emergency stop|Fatal error' "${STEM}.compile.log" >&2 || tail -n 30 "${STEM}.compile.log" >&2
  rm -f "${STEM}.aux" "${STEM}.log" "${STEM}.compile.log"
  exit 1
fi

if grep -nE 'Overfull \\hbox|Overfull \\vbox|Missing character' "${STEM}.compile.log" >/dev/null 2>&1; then
  echo "LaTeX layout warnings detected:" >&2
  grep -nE 'Overfull \\hbox|Overfull \\vbox|Missing character' "${STEM}.compile.log" >&2
fi

if [ "${STEM}.pdf" != "${OUT_STEM}.pdf" ]; then
  cp "${STEM}.pdf" "${OUT_STEM}.pdf"
fi

pdftoppm -png -r "$DPI" -singlefile "${OUT_STEM}.pdf" "$OUT_STEM"
rm -f "${STEM}.aux" "${STEM}.log" "${STEM}.compile.log"
echo "Built ${OUT_STEM}.pdf and ${OUT_STEM}.png (${DPI} DPI)"
