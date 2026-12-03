# Unit 10 Project — Boosting bake-off

## Goal

Run a fair three-way race — `HistGradientBoostingRegressor` vs
`RandomForestRegressor` vs `Ridge` — on a real regression dataset, and write the
one-page verdict a practitioner actually needs: when does boosting win, when is it
not worth the complexity?

## Dataset

- **California Housing** via `sklearn.datasets.fetch_california_housing()`
  (20,640 rows, 8 numeric features, target = median house value; downloads ~2 MB
  on first use, then cached). No Kaggle account needed.
- Cap features to their raw values (no feature engineering) — this is a model
  bake-off, not a feature project.

## Requirements

- [ ] Fix one protocol: stratified-free hold-out test (25%, `random_state=42`) plus
      5-fold CV on the training pool; identical for all three models.
- [ ] Baseline Ridge inside a `Pipeline(StandardScaler(), Ridge())` with `alpha`
      tuned over a small log grid.
- [ ] `RandomForestRegressor` tuned over at least `n_estimators`, `max_depth`,
      `max_features` (keep the grid small; `random_state=42`).
- [ ] `HistGradientBoostingRegressor(early_stopping=True)` tuned over at least
      `learning_rate` and `max_leaf_nodes`.
- [ ] Report per model: best CV RMSE, test RMSE, test MAE, R2, and fit time; print
      one combined comparison table.
- [ ] Plot predicted vs actual on the test set for the boosting model
      (`plt.show()`, matplotlib only) and note where it misses (high-value homes).
- [ ] Write a 6-10 sentence verdict: which model you would ship, what you would
      need to see to change your mind, and when boosting is overkill.
- [ ] Everything runnable top-to-bottom with seeds pinned at 42.

## Deliverables

- One notebook (e.g. `project/boosting_bake_off.ipynb`) with protocol, tuning, table.
- The comparison table plus the predicted-vs-actual plot.
- The written verdict as a final markdown cell.
- One paragraph of honest caveats (selection bias from tuning, one-dataset scope).

## Rubric

| Criterion | Points |
|---|---|
| One identical CV protocol for all models, seeds pinned | 20 |
| Ridge baseline with tuned alpha (pipeline, no leakage) | 15 |
| Forest tuned and reported | 15 |
| HistGB tuned with early stopping and reported | 20 |
| Comparison table (CV RMSE, test RMSE/MAE/R2, time) | 15 |
| Verdict write-up grounded in measured numbers | 15 |
| **Total** | **100** |
