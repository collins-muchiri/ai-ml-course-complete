# Capstone I - Grading Rubric

Score yourself honestly before submitting; a reviewer would check every row.
**Pass: 70 / 100.**

| # | Criterion | What excellent looks like | Points |
|---|---|---|---|
| 1 | EDA & insights | Distributions, missingness, correlations shown; ≥ 5 written insights that informed later decisions | 15 |
| 2 | Cleaning & features | Explicit per-column missing strategy; justified drops; log target; engineered features with reasoning | 20 |
| 3 | Baselines | Median baseline present; every model compared against it | 10 |
| 4 | Modeling & tuning | Ridge/Lasso/RF in Pipelines; hyperparameters tuned on CV only; results table | 20 |
| 5 | CV rigor | 5-fold CV with mean ± std; no leakage (scaling inside Pipeline); test set used once | 15 |
| 6 | Submission | Valid `submission.csv`; Kaggle score recorded in report | 10 |
| 7 | Report clarity | `REPORT.md` readable by a stranger; decisions and surprises explained; next steps listed | 10 |

## Bonus

- +5 for a prediction blend that improves CV RMSE
- +5 for a feature you invented (not from notebooks) with evidence it helps

## Common failure modes

- Scaling before the train/test split (leakage) - Criterion 5 zeroed
- Hyperparameters tuned by test-set score - Criterion 5 zeroed
- Notebook with stale outputs that does not run top-to-bottom - Criteria 1–4 capped at half
