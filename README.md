# skills

Reusable AI agent skills and plugins.

## Available Skills

### `paper-tikz-figures`

Generate IEEE/CVF-style LaTeX TikZ architecture/pipeline schematics (`mathptmx`, pastel nodes, real-image bbox overlays, 3D feature slabs, sub-pixel geometry grids, ceiling skip bridges) and Matplotlib Q1 quantitative/diagnostic charts (dual-metric bars, Pareto scatter, stacked error profiles, TP/FP/FN failure grids).

- **Packaged `.skill` plugin**: [`dist/paper-tikz-figures.skill`](./dist/paper-tikz-figures.skill)
- **Skill directory**: [`paper-tikz-figures/`](./paper-tikz-figures/)
- **Antigravity plugin bundle**: [`plugins/paper-tikz-figures/`](./plugins/paper-tikz-figures/)

### `q1-paper-writing`

Harden ML/CV manuscripts for Q1 journals and top conferences: three-tier SOTA comparison discipline, multi-seed + paired effect-size statistics, causal stepwise ablations, static-graph edge runtime audits, calibrated math claims (`Remark` vs `Proposition`), clean 2-column LaTeX tables, and 2-pass PDF visual QA.

- **Packaged `.skill` plugin**: [`dist/q1-paper-writing.skill`](./dist/q1-paper-writing.skill)
- **Skill directory**: [`q1-paper-writing/`](./q1-paper-writing/)
- **Antigravity plugin bundle**: [`plugins/q1-paper-writing/`](./plugins/q1-paper-writing/)

#### Quick Install

- **Skill folder (`~/.skill/` or `.agents/skills/`)**:
  ```bash
  cp -r paper-tikz-figures q1-paper-writing ~/.skill/
  ```
- **Antigravity plugin (`~/.gemini/config/plugins/` or `.agents/plugins/`)**:
  ```bash
  cp -r plugins/paper-tikz-figures plugins/q1-paper-writing ~/.gemini/config/plugins/
  ```
