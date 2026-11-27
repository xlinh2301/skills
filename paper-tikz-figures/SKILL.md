---
name: paper-tikz-figures
description: "Trigger: overview figure, architecture diagram, TikZ figure, pipeline diagram, vẽ hình paper. Build CVPR/WACV-style LaTeX TikZ schematics and Matplotlib plots."
license: MIT
metadata:
  author: linhnx_gmoe
  version: "1.0"
---

## Activation Contract

Use this skill when generating publication-quality figures for technical reports or conference papers (CVPR/WACV/ICCV/ACL/System papers):
- **System overviews, ML vision pipelines, SDK/API flows, digit/patch masks** -> LaTeX `standalone` + `TikZ` vector PDF.
- **Quantitative benchmarks, ablations, error breakdowns** -> Python Matplotlib (`figures4papers` style).

## Hard Rules

- **Never** draw architecture/pipeline diagrams using crude Matplotlib boxes or ASCII-like blocks; always use LaTeX `TikZ` with `mathptmx` (Times serif matching IEEE/CVF two-column papers).
- Use the CVF pastel palette, dashed rounded panels, and orthogonal routing defined in `./references/palette-and-styles.md`.
- Always use `inner sep=0pt` on real image thumbnails and place vector bounding-box overlays using bottom-left normalized `scope` coordinates.
- Always compile to vector PDF + 300 DPI PNG (`./scripts/compile_tikz_fig.sh`), visually inspect the rendered PNG before concluding, and verify zero Overfull boxes after embedding in the paper.

## Decision Gates

| Figure Type | Tool & Entry Point | Reference |
|---|---|---|
| Architecture / Multi-stage Pipeline | LaTeX `TikZ` from `./assets/arch_pipeline_template.tex` | `./references/palette-and-styles.md` |
| Layout sizing (`\figure*` vs `\figure`) | Multi-panel grids & clearance rules | `./references/layout-patterns.md` |
| Quantitative Bar / Line / Ablation Plot | Matplotlib horizontal/grouped bars, mean ± SD | `./references/layout-patterns.md` |

## Execution Steps

1. **Plan panels & canvas**: Choose 2-panel side-by-side or 3-panel `1 + 2` top-bottom grid (`19.8 x 9.8 cm` for full-width `\figure*`; `~9.5 x 5.5 cm` for single-column `\figure`).
2. **Prepare real visual crops (if vision pipeline)**: Export small high-DPI JPG/PNG thumbnails (`<= 500 px`), compute exact normalized bounding-box coords `(x0, y0, x1, y1)` from bottom-left, and verify crops visually.
3. **Author TikZ source**: Copy `./assets/arch_pipeline_template.tex`, customize pastel nodes, 3D tensor cuboids, colored patch/digit tiles, DB cylinders, and orthogonal `|-`/`-|` connectors.
4. **Compile vector PDF + preview PNG**: Run `./scripts/compile_tikz_fig.sh <input.tex> <output_stem> [300]`.
5. **Visual QA loop**: Open `<output_stem>.png` directly; check clearances below panel titles (`>= 0.85 cm`), around DB cylinder rims, and along inter-row arrow highways (`./references/layout-patterns.md`). Iterate coordinates until zero overlaps remain.
6. **Embed in manuscript**: Include `<output_stem>.pdf` cleanly (`\includegraphics[width=0.98\linewidth]{...}`), recompile the paper PDF, and visually verify the rendered manuscript page.

## Output Contract

Return clickable paths to:
- `.tex` source, vector `.pdf`, and 300 DPI `.png` preview.
- Confirmed checks: `pdflatex` clean compile, visual PNG inspection pass, and target paper page verification.

## References

- `./references/palette-and-styles.md` — Verified CVF/WACV TikZ colors, node styles, 3D feature slabs, tile strips, and bbox overlay macro.
- `./references/layout-patterns.md` — Canvas geometry, routing clearance checklist, and quantitative `figures4papers` chart guidelines.
- `./assets/arch_pipeline_template.tex` — Ready-to-compile 3-panel (`1 + 2`) TikZ starter template.
- `./scripts/compile_tikz_fig.sh` — Compiler script producing vector `.pdf` and 300 DPI `.png`.
