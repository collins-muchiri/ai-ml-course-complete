# Unit 08 Project , Evaluation Audit

## Goal

Take the two models you built in Unit 07 (California Housing regression and breast cancer classification) and give them a professional evaluation: cross-validated scores, confusion-matrix analysis, an explicit leakage check, and a one-page metrics report a reviewer could trust. The audit matters more than the model.

## Dataset

The same datasets as Unit 07: `fetch_california_housing` (downloads on first use, then cached) and the bundled breast cancer dataset. Reuse your Unit 07 Pipelines.

## Requirements

- [ ] Classification: 5-fold StratifiedKFold CV (seeded) for logistic regression, k-NN, and one tree-based model, reporting mean ± std ROC-AUC
- [ ] Classification: confusion matrix at threshold 0.5 plus precision/recall/F1 at thresholds 0.3 and 0.7, with a two-sentence interpretation of the trade-off
- [ ] Regression: 5-fold KFold CV reporting mean ± std RMSE and R2 for your best model
- [ ] Leakage audit: show the scale-before-split mistake and its Pipeline fix side by side, and state the score difference
- [ ] Baseline row in every table (DummyClassifier / mean predictor) so improvements are honest
- [ ] A reusable `metrics_report` function included and used for the final numbers
- [ ] A one-page metrics report (markdown cell or REPORT.md): setup, tables, and three conclusions a non-expert could follow
- [ ] Every split and estimator seeded with `random_state=42`

## Deliverables

- `audit.ipynb` implementing the audit end to end
- `REPORT.md` (or a final markdown cell) , the one-page metrics report
- The `metrics_report` function definition included in the notebook

## Rubric

| Criterion | Points |
| --- | --- |
| Cross-validation completeness (models, folds, seeds, mean ± std) | 25 |
| Confusion-matrix and threshold analysis with interpretation | 20 |
| Leakage audit performed and explained | 15 |
| Reusable metrics report function | 20 |
| One-page report clarity (baseline rows, honest conclusions) | 20 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
