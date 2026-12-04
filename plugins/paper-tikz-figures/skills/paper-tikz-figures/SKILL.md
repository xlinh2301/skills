---
name: paper-tikz-figures
description: "Trigger: overview figure, architecture diagram, TikZ figure, pipeline diagram, publication plot, vẽ hình paper. Build IEEE/CVF-style LaTeX TikZ schematics and Matplotlib quantitative/diagnostic charts."
license: MIT
metadata:
  author: linhnx_gmoe
  version: "1.1"
---

## Activation Contract

Use this skill when generating publication-quality figures for technical reports or journal/conference papers (IEEE T-ITS/T-PAMI, CVPR/WACV/ICCV/ACL):
- **System overviews, multi-task architectures, geometric target/operator schematics** -> LaTeX `standalone` + `TikZ` vector PDF.
- **Quantitative benchmarks, Pareto curves, error-distance diagnostics, qualitative/failure grids** -> Python Matplotlib (`300 DPI` PDF + PNG) using `Times` serif styling matching `mathptmx`.

## Hard Rules

- **Never** draw architecture or geometric formulation diagrams with crude Matplotlib boxes or ASCII blocks; always use LaTeX `TikZ` with `mathptmx`.
- Use the muted pastel palette, dashed rounded panels, junction dots, and orthogonal `|-`/`-|` routing in `./references/palette-and-styles.md`.
- Always set `inner sep=0pt` on real image thumbnails and place vector overlays in normalized `[0,1]^2` `scope` coordinates anchored at `south west`.
- **Metric-Sync Rule**: keep every headline metric, parameter/FLOP count, split name, and seed badge inside TikZ diagrams bit-exact with the manuscript's canonical final tables.
- Always compile standalone `.tex` to vector `.pdf` + preview `.png` (`./scripts/compile_tikz_fig.sh`), visually inspect the PNG for overlaps/overfull boxes, and verify the rendered page inside the target paper PDF.

## Decision Gates

| Figure Type | Entry Point | Reference |
|---|---|---|
| Full-Width `1 + 2` System / Multi-Task Architecture | `./assets/arch_pipeline_template.tex` | `./references/layout-patterns.md` |
| Side-by-Side `2-Panel` Geometric Method Schematic | `./assets/geom_method_template.tex` | `./references/palette-and-styles.md` |
| Empirical Charts (Bars, Pareto, Error Stack, Sweeps) | `./assets/mpl_q1_presets.py` | `./references/layout-patterns.md` |
| Qualitative & TP/FP/FN Failure Grids | Color-coded full-res overlays (Sec. 3) | `./references/layout-patterns.md` |

## Execution Steps

1. **Plan grid & budget**: Select `1 + 2` (`19.8 x 10.1 cm`) for `\figure*` overviews, `2-panel` (`10.15 x 5.25 cm`) for method geometry, or Matplotlib multi-panel figures (`figsize=(11.4, 4.1-4.7)` for `\figure*`, `(13.0, 2.75-4.9)` for `4`-column visual strips).
2. **Prepare real inputs & verified stats**: Export crisp RGB thumbnails (`<= 500 px` for TikZ, full-res crops for Matplotlib overlays) and pull chart numbers directly from locked evaluation JSONs or canonical paper tables.
3. **Author vector/plot source**: Start from `./assets/arch_pipeline_template.tex`, `./assets/geom_method_template.tex`, or `./assets/mpl_q1_presets.py`.
4. **Compile & gate**: Run `./scripts/compile_tikz_fig.sh <input.tex> <output_stem> [300]` for TikZ (verify zero `Overfull`/`!` errors), or save both `.pdf` and `300 DPI .png` in Matplotlib.
5. **Visual QA loop**: Inspect the rendered `.png` against all routing clearance rules (`>= 0.85 cm` header drop, ceiling skip bridges, legible bar/point labels) and iterate until zero collisions remain.
6. **Embed & page-check**: Insert `<output_stem>.pdf` (`\includegraphics[width=0.98\linewidth]{...}`), run 2-pass `pdflatex` on the paper, and inspect the compiled page image.

## Output Contract

Return clickable links (`file:///...`) to:
- Source (`.tex` or `.py`), vector `.pdf`, and preview `.png`.
- Verified checks: clean LaTeX compile (no Overfull boxes/errors), PNG visual inspection pass, and target paper page verification.

## References

- `./references/palette-and-styles.md` — CVF/IEEE TikZ colors, node styles, 3D tensor cuboids, vector geometry grids, skip bridges, and bbox macros.
- `./references/layout-patterns.md` — Canvas sizing, clearance checklist, and the 5 Matplotlib chart archetypes (`figures4papers` style).
- `./assets/arch_pipeline_template.tex` — Ready-to-compile 3-panel (`1 + 2`) system overview starter.
- `./assets/geom_method_template.tex` — Ready-to-compile 2-panel geometric target & decoding starter.
- `./assets/mpl_q1_presets.py` — Serif `rcParams`, `style_ax`, dual-metric bar, Pareto scatter, error-profile, and TP/FP/FN overlay helpers.
- `./scripts/compile_tikz_fig.sh` — Compiler script producing vector `.pdf` + `300 DPI .png` while surfacing LaTeX warnings.
