# Unit 13 Project , Tune with discipline

## Goal

Tune ONE model properly end to end: define a justified search space, run an Optuna
study, wrap the whole procedure in nested cross-validation, and publish one unbiased
score alongside the (optimistic) flat CV score , clearly labeled. The point is the
discipline, not squeezing out 0.1% more accuracy.

## Dataset

- Pick one sklearn built-in and stick with it: `load_breast_cancer`,
  `load_wine`, or a 1000-sample stratified slice of `load_digits`.
- No external downloads; keep total tuning compute under ~15 minutes on a laptop.

## Requirements

- [ ] Choose the model (recommend `HistGradientBoostingClassifier` or
      `RandomForestClassifier`) and split off an untouched test set up front
      (stratified, `random_state=42`, never used before the final table).
- [ ] Document the search space in a markdown table: parameter | range/choices |
      scale (log/linear) | rationale for why it matters for this model.
- [ ] Run an Optuna study (`TPESampler(seed=42)`, 20 trials max) with CV inside the
      objective; report `best_value` and `best_params`.
- [ ] Attempt `optuna.importance.get_param_importances` (guarded with try/except)
      and use the ranking to comment on which axes were worth searching.
- [ ] Run nested CV: at least 3 outer folds, an inner search (may reuse the study's
      space with a smaller budget) inside each outer-train part; report the mean
      outer score +/- std.
- [ ] Produce the final table: flat CV of the winner (labeled "selection-biased"),
      nested CV mean (labeled "procedure estimate"), untouched test accuracy
      (labeled "one-shot final check").
- [ ] Write a 5-8 sentence honest-reporting note: what you would tell a team lead
      about expected real-world performance, and what you would do differently with
      a bigger budget.
- [ ] Seeds pinned everywhere; the notebook runs top-to-bottom without errors.

## Deliverables

- One notebook (e.g. `project/tune_with_discipline.ipynb`) with space table, study,
  importance attempt, nested CV, and final table.
- The three-score comparison with correct labels.
- The honest-reporting note as a final markdown cell.

## Rubric

| Criterion | Points |
|---|---|
| Untouched test set isolated before tuning | 15 |
| Search space documented with rationale (log scales where right) | 20 |
| Optuna study: seed, <= 20 trials, CV objective, results reported | 20 |
| Importance call guarded and interpreted | 10 |
| Nested CV implemented correctly (inner search sees outer-train only) | 20 |
| Final table with correctly labeled scores + honest note | 15 |
| **Total** | **100** |
