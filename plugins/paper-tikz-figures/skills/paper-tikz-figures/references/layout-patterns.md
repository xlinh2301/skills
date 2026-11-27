# Layout Patterns, Clearance Rules & Plot Split

## 1. Two-Column Paper Sizing Guide

- **Full-width `\figure*` (`width=0.98\linewidth`)**:
  - Target natural TikZ canvas: `~19.8 cm` wide x `9.5-10.2 cm` tall (~1.95:1 ratio).
  - Recommended **3-panel `1 + 2` grid** (used for full System + Core AI + SDK figures):
    - Top Panel `(a)`: `x in [0.0, 19.8], y in [5.45, 9.85]` — end-to-end workflow from User to Core AI & Audit/DB.
    - Bottom-Left Panel `(b)`: `x in [0.0, 11.35], y in [0.0, 5.15]` — zoomed Vision/ML pipeline with real thumbnails, green bbox, orientation rectification, 3D tensor slab, and recogniser.
    - Bottom-Right Panel `(c)`: `x in [11.60, 19.80], y in [0.0, 5.15]` — SDK JSON payload, padding/alignment sub-card (`subBg`), colored diff tiles, and decision gate.
  - Alternative **2-panel `1 + 1` grid**: `(a)` Left `x in [0.0, 9.6]` (offline index / training / memory construction), `(b)` Right `x in [10.0, 19.8]` (online inference).

- **Single-column `\figure` (`width=0.98\linewidth`)**:
  - Target canvas: `~9.5 cm` wide x `5.0-6.0 cm` tall, `>= 7pt` effective font after scaling.

## 2. Routing & Clearance Checklist (Visual QA)

Inspect the 300 DPI PNG against every item below before finalizing:

1. **Panel Header Clearance**: Leave at least `0.85 cm` between panel title baseline (`panellbl`, e.g., `y = 4.88`) and any `above=` caption above Row-1 thumbnails/nodes.
2. **Cylinder Rim Margin**: Leave `>= 0.75 cm` clear horizontal arrow segment before a `cylinder` node's left curve so edge labels (e.g., `Match (100-k)%`) never touch the curved rim.
3. **Orthogonal `|-` / `-|` Label Placement**: On `|-` or `-|` paths, avoid arbitrary `pos=0.5` near corners; either use `pos=0.75` after the corner or place an explicit `\node[lbl, fill=white, inner sep=1.5pt] at (x, y)` on a straight segment.
4. **Junction Dots**: Whenever a path splits into two branches, add `\filldraw[black!78] (split) circle (1.4pt);` at the junction.
5. **Inter-Row Highway**: When wrapping a 2-row pipeline inside a sub-panel, dedicate an open horizontal lane (`y = 2.22`) sitting `>= 0.45 cm` below Row-1 captions and `>= 0.45 cm` above Row-2 labels.
6. **Future Work Convention**: Draw unimplemented feedback loops (e.g., audit log retraining) with `dashflow` (`densely dashed`, muted gray `black!50`) and label them explicitly as future extension.

## 3. Quantitative Plots (`figures4papers` Style)

Reserve TikZ for conceptual/structural diagrams; use Python Matplotlib (`300 dpi` PDF + PNG) for empirical charts:
- Horizontal bar charts for multi-model comparisons (`14+` baselines remain legible without tilted x-labels).
- Group model families with subtle right-margin bracket/annotations and bold the best method label/bars.
- Display `mean +/- SD` error bars cleanly with `capsize=2.5` and direct value labels outside bar tips.
- Despine top and right axes (`spines['top'].set_visible(False)`), subtle dashed gridlines (`alpha=0.35`), and match paper serif/sans hierarchy cleanly.
