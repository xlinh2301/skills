# Q1 Manuscript Writing & LaTeX Table QA

## 1. Differentiating Method Novelty Formally

When reviewers warn that individual building blocks exist in prior art (heatmap + offset, orientation fields, NMS, splines), avoid vague "we are the first to combine..." wording. Define a concise **structural tuple** comparing paradigms directly:

- Example contrast: represent each family as `(Support T_sup, Extraction N, Decoding D)` — e.g., dense discrete mask vs integer-grid sparse voting vs continuous sub-pixel distance-band field + continuous vector-normal NMS + width-parameterized decoding.
- Summarize algorithmic properties explicitly (`one forward pass`, `query cost`, `post-hoc re-threshold/width without retraining`) inside a clean **Comparison Table (Table 1)** using `\cmark` / `\xmark` (`\usepackage{pifont}`).

## 2. Calibrating Mathematical Formulations & Remarks

- **Remark vs Proposition/Theorem**: Never label heuristic derivations, geometric design rationales, or complexity estimates as `Proposition` or `Theorem` unless a complete formal proof (with stated hypotheses) appears in the text or Appendix. Use `\textbf{Remark 1}` / `Geometric Property`.
- **Continuity Transparency**: When a target formulation uses piecewise definitions (e.g., hard flat core `1` inside `d <= 0.5`, Gaussian decay for `0.5 < d <= 3 sigma`, zero cutoff outside), state left/right limits explicitly (e.g., `H(0.5^-) = 1` vs `e^{-1/8} = 0.8825`, outer tail `e^{-4.5} = 0.0111 -> 0`) and justify empirically why the piecewise discontinuity preserves flat-core classification without harming sub-pixel regression.
- **Projection Uniqueness & Ambiguity**: For nearest-point or Voronoi targets (e.g., KD-tree polyline projection), state the exact regularity condition guaranteeing uniqueness (`dist(x, C_i) < reach / 2`) and analyze ties explicitly (lane forks, close parallel double lines, crosswalks — double-angle invariance helps collinear ambiguity while bifurcations remain a bounded limitation).

## 3. Readable Two-Column IEEE/CVF Table Design

Two-column LaTeX crashes readability when wide data or horizontal sub-tables are squashed with tiny `\resizebox`:

- **Symbols in `pdflatex`**: Always import `\usepackage{pifont}` and define:
  ```latex
  \newcommand{\cmark}{\ding{51}}
  \newcommand{\xmark}{\ding{55}}
  ```
  Never paste raw UTF-8 `✓` or `✗` (they silently render blank under standard `pdflatex`).
- **Ablation Sub-Tables `(a)`, `(b)`, `(c)`**: Never pack 3 ablation tables side by side in one row. Place `(a)` and `(b)` side-by-side (`0.48\linewidth` each) in Row 1, add `\vspace{6pt}`, and stretch `(c)` cleanly across `0.94\linewidth` in Row 2.
- **Multi-Benchmark Wide Tables (`10+` sub-columns)**: Instead of cramming Dataset-1 scenarios + Dataset-2 + Dataset-3 into 14 ultra-narrow columns, split `table*` into **stacked horizontal panels** `(a) Dataset-1 Scenario Breakdown`, `(b) Dataset-2 / Single-Task`, `(c) Cross-Dataset + Budget Efficiency` separated by clean `\midrule` headers.
- **Keep Captions Self-Contained**: Every table caption must specify dataset/split (`n = ...`), metric unit/thickness, seed count (`3-seed mean +/- SD`), and tier key.

## 4. Handling Pareto Variants & Negative Findings

When a variant beats the primary model on a secondary metric (e.g., `+2.16` Det AP for `PAN-Lite`) while trading off the primary metric (`-0.76` Lane IoU), or when one head suffers gradient dominance (`ratio 16.5x`):

- Present the variant explicitly as a **Pareto Operating Point** with measured loss/gradient ratios or PCGrad experiments rather than hiding it or quietly swapping architectures post-hoc.
- Explain clearly *why* the primary model stays fixed (e.g., preserving thin-geometry IoU and minimal parameter count while offering the variant for detection-heavy ADAS budgets).

## 5. Pre-Submission Visual & Compiler Gate

Before sending any draft:
1. Run `pdflatex` **twice** (`bibtex` if needed, then 2 passes) so forward/backward cross-references and page counts settle.
2. Require **zero** `Overfull \hbox` wider than `2pt`, zero `??` undefined references/citations, and zero missing-glyph warnings.
3. Convert every changed page to PNG via `pdftoppm -png -r 180` and inspect tables, equations, and wrapped captions visually for clipping or column collisions.
