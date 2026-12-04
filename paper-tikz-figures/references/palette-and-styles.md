# CVPR / IEEE / WACV TikZ Palette and Reusable Styles

All definitions below are verified against standard TeX Live `pgf/tikz` (`arrows.meta`, `positioning`, `shapes.geometric`, `fit`, `calc`, `backgrounds`) and `mathptmx`.

## 1. Preamble & Font Setup

```latex
\documentclass[tikz,border=4pt]{standalone}
\usepackage{mathptmx}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,calc,backgrounds}
```

## 2. Pastel Color Palette

| Role | Fill RGB | Stroke RGB | Typical Usage |
|---|---|---|---|
| Blue (Model / Encoder / Core) | `217,232,251` | `68,114,176` | Backbones, Detectors, Necks, Feature Maps, Baseline Curves |
| Green (Input / Geometric Target / Pass) | `219,240,225` | `58,136,86` | Inputs, Segmentation/Heatmap Heads, Normalized Strips, Pass Gate |
| Purple (Operator / Reconciler / Gate) | `233,225,248` | `118,84,168` | Geometric Decoders, Normal-NMS, Cross-Check Engine, Decision Gate |
| Red (Audit / Error Vector / Mismatch) | `250,218,218` | `186,62,62` | Residual/Offset Vectors, Audit Queue, Mismatch Tiles |
| Orange (DB / Det / Diagnostic Banner) | `253,222,190` | `192,116,44` | Memory DB `cylinder`, Detection Heads, Diagnostic Callouts |
| Detection BBox | — | `30,205,65` | Ground-truth / predicted detection bounding boxes |
| Sub-card / Panel Border | `244,246,249` | `120,125,135` | Nested gray summary cards (`subBg`) & dashed rounded panels |

## 3. Core Node & Connector Styles

```latex
\begin{tikzpicture}[
    font=\footnotesize,
    >=Stealth,
    flow/.style={-{Stealth[length=4.5pt,width=3.2pt]}, line width=0.68pt, draw=black!78},
    dashflow/.style={-{Stealth[length=4.5pt,width=3.2pt]}, line width=0.6pt, draw=black!50, densely dashed},
    panel/.style={rounded corners=5pt, draw=panelBorder, line width=0.65pt, densely dashed, fill=white},
    boxnode/.style={rounded corners=3pt, draw=black!65, line width=0.6pt, fill=white, align=center, inner sep=4pt, minimum height=0.72cm},
    bluenode/.style={rounded corners=3pt, draw=blueDraw, line width=0.7pt, fill=blueFill, align=center, inner sep=4pt, minimum height=0.72cm},
    greennode/.style={rounded corners=3pt, draw=greenDraw, line width=0.7pt, fill=greenFill, align=center, inner sep=4pt, minimum height=0.72cm},
    purplenode/.style={rounded corners=3pt, draw=purpleDraw, line width=0.7pt, fill=purpleFill, align=center, inner sep=4pt, minimum height=0.72cm},
    rednode/.style={rounded corners=3pt, draw=redDraw, line width=0.7pt, fill=redFill, align=center, inner sep=4pt, minimum height=0.72cm},
    orangenode/.style={rounded corners=3pt, draw=orangeDraw, line width=0.7pt, fill=orangeFill, align=center, inner sep=4pt, minimum height=0.72cm},
    db/.style={cylinder, shape border rotate=90, aspect=0.25, draw=orangeDraw, line width=0.7pt, fill=orangeFill, align=center, minimum width=1.70cm, minimum height=1.05cm, inner sep=2.5pt},
    tile/.style={rectangle, draw=black!65, line width=0.5pt, minimum size=0.40cm, inner sep=0pt, font=\scriptsize\bfseries},
    tileerr/.style={rectangle, draw=redDraw, line width=0.8pt, fill=redFill, text=redDraw!90!black, minimum size=0.40cm, inner sep=0pt, font=\scriptsize\bfseries},
    lbl/.style={font=\scriptsize, text=black!85, align=center},
    panellbl/.style={font=\small\bfseries, text=black!90, anchor=west}
]
```

## 4. Signature Visual Elements

### A. Real Image Thumbnail + Exact Vector BBox Overlay
Set `inner sep=0pt` so `south west` aligns strictly to image corners, then draw in normalized `[0,1]^2` coordinates (origin = bottom-left):

```latex
\node[inner sep=0pt, draw=black!55, line width=0.5pt] (detimg) at (5.85, 3.44)
    {\includegraphics[width=1.42cm,height=1.42cm]{sample_input.jpg}};
\begin{scope}[shift={(detimg.south west)}, x={(1.42cm,0)}, y={(0,1.42cm)}]
    \draw[yoloGreen, line width=1.15pt] (0.26, 0.57) rectangle (0.68, 0.70);
\end{scope}
```

### B. 3D Stacked Feature Tensor Cuboid
```latex
\begin{scope}[shift={(6.00, 0.90)}]
    \foreach \z in {0.16, 0.08, 0.0} {
        \filldraw[fill=blueFill!75!white, draw=blueDraw!85, line width=0.45pt]
            (\z*0.7, \z*0.55) rectangle ++(0.62, 0.68);
    }
    \draw[step=0.155cm, draw=blueDraw!40, line width=0.35pt] (0,0) grid (0.62,0.68);
    \node[lbl] at (0.36, -0.26) {\scriptsize Features};
\end{scope}
```

### C. Aligned Colored Digit / Patch Tiles
```latex
\foreach \d [count=\idx] in {0,1,4,9,5} {
    \pgfmathsetmacro{\xpos}{13.48 + (\idx-1)*0.45}
    \ifnum\idx=4
        \node[tileerr] (mt\idx) at (\xpos, 2.48) {\d};
    \else
        \node[tile, fill=greenFill] (mt\idx) at (\xpos, 2.48) {\d};
    \fi
}
```

### D. Sub-Pixel Grid + Vector Curve Overlay
Draw pixel cells with `\draw[step=1.0]` inside a shifted/scaled `scope`, shade active support cells (`greenFill!95` vs `greenFill!55`), trace a smooth cubic Bézier curve (`.. controls ... ..`), and mark discrete cell centers vs sub-pixel nearest projections:

```latex
\begin{scope}[shift={(0.55, 0.96)}, scale=0.88]
    \fill[greenFill!55] (1,1) rectangle (2,2);
    \fill[greenFill!95] (1,2) rectangle (2,3);
    \draw[step=1.0, draw=black!45, line width=0.5pt] (0,0) grid (4,4);
    \draw[blueDraw, line width=1.6pt] (0.45, 0.25) .. controls (1.35, 1.50) and (2.15, 2.75) .. (3.35, 3.85);
    \filldraw[black!85] (1.50, 2.50) circle (2.0pt);
    \filldraw[redDraw] (1.82, 2.28) circle (2.0pt);
    \draw[redDraw, line width=1.1pt, -{Stealth[length=4pt,width=2.8pt]}] (1.50, 2.50) -- (1.82, 2.28);
\end{scope}
```

### E. High-Res Skip Bridge & Empirical Diagnostic Banner
When skip connections bypass intermediate necks or adapters, route them cleanly over the top ceiling lane (`dashflow`) and place a white-backed inline tag; under Panel (c) overlays, summarize the key quantitative insight inside a rounded `orangeFill!45` banner:

```latex
\draw[dashflow] (enc.north) -- (4.15, 9.48) -- (11.15, 9.48) -- (11.15, 7.98) -- (head.west);
\node[lbl, fill=white, inner sep=1.5pt] at (7.75, 9.48) {\scriptsize Multi-scale skips: $s_4, s_2$};

\draw[rounded corners=4pt, draw=orangeDraw, line width=0.60pt, fill=orangeFill!45]
    (11.68, 0.28) rectangle (19.52, 1.48);
\node[lbl, anchor=west] at (11.84, 1.24) {\textbf{Key Diagnostic Finding}};
```
