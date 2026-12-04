"""Reusable Matplotlib styling and publication figure presets matching IEEE/CVF mathptmx."""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def apply_q1_style(font_size: float = 8.5, dpi: int = 300) -> None:
    """Configure Times serif typography, tight margins, and high-DPI vector/raster output."""
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
        "font.size": font_size,
        "axes.titlesize": font_size + 1.0,
        "axes.titleweight": "bold",
        "axes.labelsize": font_size,
        "xtick.labelsize": font_size - 0.7,
        "ytick.labelsize": font_size - 0.7,
        "legend.fontsize": font_size - 1.2,
        "figure.dpi": dpi,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    })


def style_ax(ax: plt.Axes, grid_axis: str = "x") -> None:
    """Remove top/right spines and apply subtle dashed background gridlines."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=grid_axis, linestyle="--", alpha=0.35, linewidth=0.6)
    ax.set_axisbelow(True)


def plot_dual_metric_barh(
    ax: plt.Axes,
    labels: list[str],
    metric_a: list[float],
    metric_b: list[float],
    name_a: str,
    name_b: str,
    family_split_idx: int | None = None,
    split_labels: tuple[str, str] = ("Baselines", "Proposed (Ours)"),
    highlight_last: bool = True,
) -> None:
    """Plot paired horizontal bar chart for clean 10+ baseline comparison without tilted labels."""
    y = np.arange(len(labels))
    h = 0.36
    ax.barh(y - h / 2, metric_a, height=h, color="#7AA6D6", edgecolor="#3B6EA5", lw=0.6, label=name_a)
    ax.barh(y + h / 2, metric_b, height=h, color="#4B9B6E", edgecolor="#2B6B47", lw=0.6, label=name_b)

    max_val = max(max(metric_a), max(metric_b))
    pad = max_val * 0.012
    for i in range(len(labels)):
        bold = highlight_last and (i == len(labels) - 1)
        ax.text(metric_a[i] + pad, y[i] - h / 2, f"{metric_a[i]:.1f}", va="center",
                fontsize=6.6, fontweight="bold" if bold else "normal", color="#244B73")
        if metric_b[i] > 0:
            ax.text(metric_b[i] + pad, y[i] + h / 2, f"{metric_b[i]:.1f}", va="center",
                    fontsize=6.6, fontweight="bold" if bold else "normal", color="#1D4F33")

    if family_split_idx is not None:
        ax.axhline(family_split_idx - 0.5, color="#666666", linestyle=":", linewidth=0.9)
        ax.text(max_val * 1.18, family_split_idx - 0.72, split_labels[0], fontsize=6.5, color="#555555", ha="right", va="top")
        ax.text(max_val * 1.18, family_split_idx - 0.25, split_labels[1], fontsize=6.6, color="#1D4F33", ha="right", va="bottom", fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    if highlight_last:
        ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_xlim(0, max_val * 1.22)
    style_ax(ax, "x")


def plot_stacked_error_profile(
    ax: plt.Axes,
    run_labels: list[str],
    near_pct: np.ndarray,
    mid_pct: np.ndarray,
    far_pct: np.ndarray,
    side_notes: list[str] | None = None,
    group_split_idx: int | None = None,
    highlight_first: bool = True,
) -> None:
    """Plot 100% stacked error-distance breakdown separating fine shift from missed instances."""
    yb = np.arange(len(run_labels))[::-1]
    ax.barh(yb, near_pct, height=0.55, color="#88C9A1", edgecolor="#2E6B47", lw=0.5, label="Near <= 2px (thin shift)")
    ax.barh(yb, mid_pct, left=near_pct, height=0.55, color="#F6C98E", edgecolor="#9B6622", lw=0.5, label="Mid (2, 16]px")
    ax.barh(yb, far_pct, left=near_pct + mid_pct, height=0.55, color="#E48484", edgecolor="#9E2D2D", lw=0.5, label="Far > 16px (missed)")

    for i in range(len(run_labels)):
        ax.text(near_pct[i] / 2, yb[i], f"{near_pct[i]:.1f}%", va="center", ha="center", fontsize=6.7, color="#153B24")
        ax.text(near_pct[i] + mid_pct[i] + far_pct[i] / 2, yb[i], f"{far_pct[i]:.1f}%", va="center", ha="center",
                fontsize=6.8, fontweight="bold", color="#5C0E0E")
        if side_notes:
            ax.text(101.5, yb[i], side_notes[i], va="center", ha="left", fontsize=6.3, color="#333333")

    if group_split_idx is not None:
        ax.axhline(len(run_labels) - group_split_idx - 0.5, color="#563587", linestyle="--", lw=0.9)

    ax.set_yticks(yb)
    ax.set_yticklabels(run_labels)
    if highlight_first:
        ax.get_yticklabels()[0].set_fontweight("bold")
    ax.set_xlim(0, 123 if side_notes else 104)
    style_ax(ax, "x")


def colorize_tp_fp_fn(rgb: np.ndarray, pred_mask: np.ndarray, gt_mask: np.ndarray) -> np.ndarray:
    """Render TP=green, FP=red, FN=amber pixel overlay for crisp failure-regime inspection."""
    import cv2  # local import keeps non-vision charts lightweight
    canvas = rgb.copy()
    tp = pred_mask & gt_mask
    fp = pred_mask & (~gt_mask)
    fn = (~pred_mask) & gt_mask
    k = np.ones((3, 3), np.uint8)
    canvas[cv2.dilate(fn.astype(np.uint8), k) > 0] = (255, 195, 0)
    canvas[cv2.dilate(fp.astype(np.uint8), k) > 0] = (235, 55, 55)
    canvas[cv2.dilate(tp.astype(np.uint8), k) > 0] = (45, 225, 105)
    return canvas
