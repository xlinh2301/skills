# skills

Reusable AI agent skills and plugins.

## Available Skills

### `paper-tikz-figures`

Generate CVPR/WACV-style LaTeX TikZ architecture/pipeline schematics (`mathptmx`, pastel nodes, real-image bbox overlays, 3D feature slabs, colored diff tiles) and Matplotlib quantitative figures.

- **Packaged `.skill` plugin**: [`dist/paper-tikz-figures.skill`](./dist/paper-tikz-figures.skill)
- **Skill directory**: [`paper-tikz-figures/`](./paper-tikz-figures/)
- **Antigravity plugin bundle**: [`plugins/paper-tikz-figures/`](./plugins/paper-tikz-figures/)

#### Quick Install

- **Skill folder (`~/.skill/` or `.agents/skills/`)**:
  ```bash
  cp -r paper-tikz-figures ~/.skill/
  ```
- **Antigravity plugin (`~/.gemini/config/plugins/` or `.agents/plugins/`)**:
  ```bash
  cp -r plugins/paper-tikz-figures ~/.gemini/config/plugins/
  ```
