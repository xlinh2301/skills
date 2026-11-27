# CVPR / WACV TikZ Palette and Reusable Styles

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
| Blue (Model / AI Core) | `217,232,251` | `68,114,176` | Encoders, Detectors, Orientation, OCR, Feature Maps |
| Green (SDK / Input / Pass) | `219,240,225` | `58,136,86` | Client SDK, Normalized Inputs, `AUTO_PASS` |
| Purple (Reconciler / Gate) | `233,225,248` | `118,84,168` | k-NN, Cross-Check Engine, Decision Gate |
| Red (Audit / Error Tile) | `250,218,218` | `186,62,62` | Post-processing, HITL Audit Queue, Mismatch Tiles |
| Orange (DB / Memory) | `253,222,190` | `192,116,44` | Memory Bank / Billing DB `cylinder` shapes |
| Detection BBox | — | `30,205,65` | Ground-truth / YOLO predicted bounding box |
| Sub-card / Panel Border | `244,246,249` | `120,125,135` | Nested metric gray box & outer dashed rounded panels |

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
