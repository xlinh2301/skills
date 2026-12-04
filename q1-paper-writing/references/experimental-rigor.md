# Q1 Experimental Rigor Checklist

Use this protocol before submission or rebuttal to eliminate major reviewer objections.

## 1. Three-Tier SOTA Comparison Structure

When comparing against published baselines that differ in training data, target thickness, or evaluation scripts, separate rows into explicit tiers inside the main table and add compact protocol tags (`split`, `cal`, `tasks`):

- **Tier A — Literature / Native Protocol**: metrics quoted from original papers under their native dataset split, input size, and post-processing. Label explicitly as reference (`> 5M` heavyweight or single-task specialists).
- **Tier B — Public Checkpoint Re-evaluated**: official released weights evaluated on your exact test split with raw native decoding vs threshold/dilation calibration (`cal`).
- **Tier C — Identically Trained (Same Split, Budget, Recipe)**: baselines re-trained from scratch with matching optimizer, epochs, augmentations, and resolution. Reserve primary superiority claims (`+Delta`) for Tier C and Tier B (`cal`).

## 2. Multi-Seed Stability & Paired Image-Level Statistics

Never present paired sample significance (`n = 5,000+`) as proof of training stability across random initializations:

- **Training Stability**: run `>= 3` independent seeds for the proposed model and primary identically trained competitor; report `Mean ± SD` explicitly in main tables and figure callouts.
- **Image-Level Paired Tests**: compute per-image deltas `d_i = metric_ours(x_i) - metric_base(x_i)` on the exact same validation/test set:
  - Paired **Wilcoxon signed-rank test** (`p`-value) alongside **effect size**: paired Cohen's `d_z = mean(d) / std(d)` and rank-biserial correlation `r`.
  - **Paired percentile bootstrap 95% CI** (`B >= 2,000` resamples) so improvements read cleanly (`+X.XX pts [CI_low, CI_high]`, `d_z = ...`).
- Always state clearly in prose that paired tests measure cross-frame consistency for fixed checkpoints, while seed `SD` measures optimization variance.

## 3. Causal Stepwise Ablation & Nuisance-Parameter Checks

Component tables showing only final IoU invite questions about *why* an operator helped or whether a small heuristic caused the gain:

- **Mechanism Isolation**: on the exact same checkpoint or ablation sweep, decompose precision vs recall (`Prec@tau`, `Rec@tau`) alongside error-distance profiles (`<= 2px` fine shift vs `> 16px` missed instances) and topological continuity (component count ratio, orientation jitter).
- **Nuisance / Convention Sensitivity**: if target generation uses a dataset-specific raster alignment constant (e.g., sub-pixel shift `delta_r` or Gaussian sigma), report a `delta_r = 0` sensitivity run comparing both rasterized-GT metrics and float geometry metrics (`Chamfer-F` against unrasterized polylines).
- **Sub-grid Precision Check**: verify predicted offset residuals directly against continuous geometry inside the active core (`RMSE < cell_width / sqrt(6)` beats uniform quantization expectation).

## 4. Honest Edge Runtime & Static-Graph Benchmarking

Real-time deployment claims fail Q1 review if tested only with PyTorch eager FP32/AMP:

- Report **three execution modes** on the same hardware (`batch = 1`, warmup `>= 30`, timed `>= 200` iterations, `torch.cuda.synchronize()`):
  1. **Eager FP32** (baseline reference) + peak allocated VRAM.
  2. **Compiled Static Graph FP16** (`torch.compile` / TorchInductor, ONNX Runtime, or TensorRT FP16) — proves custom post-processing/NMS ops do not cause graph breaks or eager dispatch stalls.
  3. **Full End-to-End Pipeline**: image decode/resize/pad (`CPU preproc`) + `H2D` transfer + model inference + decoding/NMS (`postproc`).
- Never omit non-trivial `CPU preproc + H2D` or custom NMS times when claiming edge FPS.

## 5. Data Provenance, Deduplication & Stratified Failure Regimes

- **Leakage Hygiene**: compute exact file SHA-256 and perceptual hash overlaps across train/val/test splits; record the frozen split SHA-256 manifest digest inside the paper's Reproducibility section.
- **Failure Taxonomy**: evaluate the full validation/test set across stratified slices rather than only reporting aggregate mean:
  - Empty-GT frames (`FP frame rate %`, spurious `px/frame` — tests precision on no-lane scenes like parking lots/intersections).
  - Hard lighting & weather (`night`, `rainy`, `glare/shadow`).
  - Scene density (`sparse <= 3` vs `dense >= 6` instances) and low-score tail (`% frames < 15% IoU`).
