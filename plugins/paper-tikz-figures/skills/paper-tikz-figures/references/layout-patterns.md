# Layout Patterns, Clearance Rules & Quantitative Plots

## 1. Two-Column Paper Sizing Guide

- **Full-width `\figure*` (`width=0.98\linewidth`)**:
  - Target natural TikZ canvas: `~19.8 cm` wide x `9.5-10.2 cm` tall (~1.95:1 ratio).
  - Recommended **3-panel `1 + 2` grid** (System + Decoder + Protocol/Visual Proof):
    - Top Panel `(a)`: `x in [0.0, 19.8], y in [5.45, 10.15]` — end-to-end architecture with shared backbone, task branches, ceiling skip bridge, and headline outputs.
    - Bottom-Left Panel `(b)`: `x in [0.0, 11.15], y in [0.0, 5.15]` — core module / tensor field / operator zoom-in with an open Row 1 -> Row 2 inter-row highway.
    - Bottom-Right Panel `(c)`: `x in [11.40, 19.80], y in [0.0, 5.15]` — real image overlay + empirical summary sub-card (`subBg`) + diagnostic callout banner (`orangeFill!45`).
  - Alternative **2-panel `1 + 1` grid**: `(a)` Left `x in [0.0, 9.6]`, `(b)` Right `x in [10.0, 19.8]`.

- **Single-column `\figure` (`width=0.98\linewidth`)**:
  - Target canvas for **2-panel geometric method figure**: `~10.45 cm` wide x `5.25 cm` tall (`x in [0.0, 4.85]` and `x in [5.05, 10.45]`, effective font `>= 7pt` after scaling). See `./assets/geom_method_template.tex`.

## 2. Routing & Clearance Checklist (Visual QA)

Inspect the 300 DPI PNG against every item below before finalizing:

1. **Panel Header Clearance**: Leave at least `0.85 cm` between panel title baseline (`panellbl`, e.g., `y = 4.86`) and any `above=` caption above Row-1 thumbnails/nodes.
2. **Cylinder Rim Margin**: Leave `>= 0.75 cm` clear horizontal arrow segment before a `cylinder` node's left curve so edge labels never touch the curved rim.
3. **Orthogonal `|-` / `-|` Label Placement**: Never blindly place labels at `pos=0.5` near a corner; place on straight horizontal/vertical spans with `fill=white, inner sep=1.5pt` when crossing background whitespace.
4. **Junction Dots**: Whenever a trunk line splits into two branches, add `\filldraw[black!78] (split) circle (1.4pt);` at the fork.
5. **Ceiling Skip Bridge**: Route cross-stage skip lines above the top row inside `y ~ 9.48` (below panel title `y ~ 9.86`) instead of tunneling diagonally behind intermediate blocks.
6. **Inter-Row Highway**: In 2-row sub-panels, dedicate an open horizontal lane (`y ~ 1.88-2.22`) sitting `>= 0.45 cm` clear of Row-1 bottom labels and Row-2 top labels.
7. **Metric-Sync Gate**: Cross-check every number inside `.tex` architecture/output cards against the final compiled result tables before PDF build.

## 3. Quantitative & Diagnostic Plots (`figures4papers` Style)

Reserve TikZ for conceptual/geometric diagrams; use Python Matplotlib (`300 dpi` vector `.pdf` + preview `.png`, see `./assets/mpl_q1_presets.py`) for empirical data.

### Global Formatting Rules
- Serif font hierarchy (`Times New Roman` / `Times` / `DejaVu Serif`) matching LaTeX `mathptmx`.
- Despine top and right axes (`spines['top'].set_visible(False)`, `spines['right'].set_visible(False)`).
- Subtle dashed background grid (`linestyle='--'`, `alpha=0.35`, `set_axisbelow(True)`).
- Bold the proposed model's tick label, markers, and value annotations; mark non-applicable cells (`N/A`) explicitly rather than plotting zero bars silently.

### Five Proven Chart Archetypes

| Archetype | When to Use | Key Design Details |
|---|---|---|
| **1. Dual-Metric Horizontal Bars** | Comparing `8-14+` baselines on two primary metrics (e.g., IoU vs Chamfer-F) | Paired `y +/- h/2` horizontal bars, dotted separator dividing Baseline Family vs Proposed Family, direct numeric labels outside bar tips |
| **2. Accuracy-vs-Compute Pareto Scatter** | Highlighting efficiency (`Params` or `GFLOPs` vs accuracy) | Distinct marker per baseline family, star (`*`, `s=155`) for Ours, leader lines only on overlapping labels, bold dashed delta callout (`"+X.XX pts (k-seed)"`) |
| **3. 100% Stacked Error-Distance Profile** | Diagnosing boundary localization vs missed instances (`<= 2px`, `2-16px`, `> 16px`) | Reversed horizontal stacks summing to `100%`, interior percentages on end segments, right-margin column for median per-image score (`p50`) & `FP <= 2px` |
| **4. Single-Ckpt Sweep + Cross-Dataset Bars** | Showing decoding flexibility vs fixed baselines, and matched-budget multi-benchmark transfer | Left: continuous parameter sweep (`w`) vs horizontal baseline ceiling lines with annotated peaks; Right: paired grouped bars with `(+delta)` badges floating above proposed bars |
| **5. Automated Qualitative & Failure Grids** | Honest visual proof across normal + hard regimes | Top/Main grid: GT vs baselines vs Ours (`3x4` or `2x4`). Failure strip (`1x4`): deterministic quantile/worst-slice sampling for Empty-GT FP, Night, Rainy, Dense Urban using color key **Green=TP, Red=FP, Amber=FN** |
