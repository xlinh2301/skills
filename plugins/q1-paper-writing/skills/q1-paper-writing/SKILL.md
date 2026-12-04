---
name: q1-paper-writing
description: "Trigger: write paper, revise manuscript, reviewer rebuttal, Q1 journal, viết paper, sửa feedback reviewer. Harden ML/CV papers with Q1 experimental rigor, statistical proof, and zero-warning LaTeX QA."
license: MIT
metadata:
  author: linhnx_gmoe
  version: "1.0"
---

## Activation Contract

Use this skill when drafting, restructuring, or hardening a machine learning / computer vision manuscript for Q1 journals or top conferences (IEEE T-ITS/T-PAMI/RA-L, CVPR/ICCV/ECCV/NeurIPS):
- Structuring Problem -> Formulation -> Architecture -> Fair Evaluation -> Honest Limitations.
- Addressing major reviewer concerns (novelty differentiation, protocol fairness, statistics, edge latency, negative results).
- Enforcing zero-warning IEEE/CVF LaTeX typography and legible tables.

## Hard Rules

- **Strict Evidence Grounding**: report only numbers observed in verified evaluation JSONs, logs, or scripts; never merge mismatched splits, seeds, or task counts under one label.
- **Three-Tier SOTA Separation**: explicitly partition comparison tables into Tier A (Literature Native), Tier B (Public Checkpoint Re-evaluated), and Tier C (Identically Trained Same-Split/Budget).
- **Calibrated Math Claims**: reserve `Proposition`/`Theorem` strictly for formally proved statements; use `Remark` for geometric intuition, and state discontinuity jumps or projection singularities explicitly.
- **Statistical & Causal Discipline**: separate `>= 3`-seed stability (`mean +/- SD`) from paired image-level tests (`Wilcoxon`, `Cohen's d_z`, bootstrap CI); isolate each operator's causal effect (precision vs recall) and check nuisance parameters (`delta = 0`).
- **Zero-Warning Visual Gate**: run 2-pass `pdflatex` (`./scripts/check_latex_qa.sh`), resolve all `Overfull` / `??` / Unicode symbol drops, and inspect rendered PNG pages before finishing.

## Decision Gates

| Manuscript Need / Reviewer Pushback | Action & Target Pattern | Reference |
|---|---|---|
| "SOTA comparison mixes protocols / budgets" | Three-tier table + protocol/calibration flags | `./references/experimental-rigor.md` |
| "Novelty is engineering / math is hand-wavy" | Formal operator tuple + `Remark` + discontinuity/uniqueness bounds | `./references/latex-manuscript-qa.md` |
| "Single seed / p-values overstated / nuisance hack" | `>= 3` seeds + paired `d_z` / CI + stepwise recall/prec + `delta=0` ablation | `./references/experimental-rigor.md` |
| "Eager FPS hides edge bottleneck / NMS overhead" | Report static-graph FP16 (`Inductor`/TRT) + full preproc-to-NMS latency | `./references/experimental-rigor.md` |
| "Cramped tables / missing checkmarks / Overfull" | Split sub-tables `(a)+(b)/(c)`, stack panels, use `pifont` `\cmark`/`\xmark` | `./references/latex-manuscript-qa.md` |

## Execution Steps

1. **Audit claims against artifacts**: Cross-check every table cell, abstract claim, and figure callout against raw experiment JSONs; freeze split manifests and SHA-256 deduplication digests.
2. **Tighten Method formulation**: Contrast related methods via formal target/operator/decoder tuples; document piecewise jumps, boundary cases, and complexity (`O(log M)` vs dense matching).
3. **Close empirical gaps**: Verify `>= 3` seeds on main claims, causal component decomposition, static-graph edge latency, and stratified failure regimes (empty-GT FP%, night, rain, clutter).
4. **Format IEEE/CVF LaTeX**: Replace unicode `✓`/`✗` with `pifont` `\cmark`/`\xmark`; stack dense multi-benchmark tables vertically; keep sub-tables in readable 2-row layouts without severe `\resizebox` shrinking.
5. **Run 2-pass LaTeX & visual QA**: Execute `./scripts/check_latex_qa.sh <main.tex> [page_spec]` to verify zero `Overfull \hbox`, zero `??` refs, and inspect generated PNGs via image viewer.
6. **Balance Discussion**: Report Pareto variants, gradient-norm imbalances, negative/nuisance ablations, and failure modes candidly without overclaiming.

## Output Contract

Provide:
- Updated `.tex` sections compiled cleanly via 2-pass `pdflatex` with exact page count and warning log (`0 Overfull`, `0 undefined`).
- Synchronized numerical claims mapped to exact verified JSON/log sources.
- Visual inspection sign-off on rendered PNG pages containing modified tables or figures.

## References

- `./references/experimental-rigor.md` — Three-tier SOTA rules, multi-seed + paired statistics, causal ablations, static-graph edge benchmarks, and data hygiene.
- `./references/latex-manuscript-qa.md` — Math calibration (`Remark` vs `Proposition`), formal differentiation, readable LaTeX table layouts, and Pareto/negative-result framing.
- `./scripts/check_latex_qa.sh` — Two-pass `pdflatex` warning scanner and `pdftoppm` page renderer.
