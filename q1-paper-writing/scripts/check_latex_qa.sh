#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: $0 <main_paper.tex> [page_list_csv e.g. 1,6,7]" >&2
  exit 1
fi

MAIN_TEX="$1"
PAGES="${2:-}"

WORKDIR="$(cd "$(dirname "$MAIN_TEX")" && pwd)"
BASENAME="$(basename "$MAIN_TEX")"
STEM="${BASENAME%.tex}"

cd "$WORKDIR"
for pass in 1 2; do
  if ! pdflatex -interaction=nonstopmode "$BASENAME" >"${STEM}.pass${pass}.log" 2>&1; then
    echo "ERROR: pdflatex failed on pass ${pass}:" >&2
    grep -nE '^!|Emergency stop|Fatal error' "${STEM}.pass${pass}.log" >&2 || tail -n 35 "${STEM}.pass${pass}.log" >&2
    exit 1
  fi
done

echo "=== Q1 LaTeX QA Summary (${STEM}.pdf) ==="
grep -E 'Output written on' "${STEM}.pass2.log" || true

echo "--- Overfull / Underfull Warnings ---"
grep -nE 'Overfull \\hbox|Overfull \\vbox' "${STEM}.pass2.log" || echo "NONE (0 Overfull boxes)"

echo "--- Reference / Citation / Glyph Warnings ---"
grep -nE 'There were undefined references|Citation .* undefined|multiply defined|Missing character|\?\?' "${STEM}.pass2.log" || echo "NONE (0 undefined refs or missing glyphs)"

rm -f "${STEM}.pass1.log" "${STEM}.pass2.log"

if [ -n "$PAGES" ]; then
  OUTDIR="${WORKDIR}/qa_pages"
  mkdir -p "$OUTDIR"
  IFS=',' read -ra PAGE_ARR <<< "$PAGES"
  for p in "${PAGE_ARR[@]}"; do
    pdftoppm -png -r 180 -f "$p" -l "$p" -singlefile "${STEM}.pdf" "${OUTDIR}/${STEM}_p${p}"
    echo "Rendered ${OUTDIR}/${STEM}_p${p}.png"
  done
fi
