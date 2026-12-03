# Unit 09 Project , Forest vs the rest

## Goal

Settle the classic question with data instead of folklore: on one dataset, under one
honest protocol, how much does a tuned random forest actually beat plain logistic
regression , and where does it lose? You will produce a small, reproducible
comparison notebook plus a short written verdict that another learner could check.

## Dataset

- scikit-learn built-in **breast cancer** dataset (`load_breast_cancer`, 569 rows,
  30 features, binary target). No downloads needed.
- Optional stretch: repeat the whole protocol on `load_wine` (3 classes) and report
  whether the verdict changes.

## Requirements

- [ ] Use one fixed split protocol: either a stratified hold-out test set
      (`test_size=0.25, stratify=y, random_state=42`) with 5-fold CV on train, **or**
      nested-free repeated CV , but apply the identical protocol to both models.
- [ ] Tune the random forest over a small grid (at least `n_estimators`,
      `max_depth`, `max_features`) with `GridSearchCV` or `RandomizedSearchCV`
      (`random_state=42`) and report its best CV score and params.
- [ ] Tune logistic regression fairly too (at least `C` and whether scaling helps;
      scaling must live inside a `Pipeline`).
- [ ] Evaluate both tuned models on the untouched test set; report accuracy, and
      ROC AUC or F1 for context.
- [ ] Compute `permutation_importance` on the test set for the forest; list the
      top 5 features and compare them to logistic regression's largest absolute
      coefficients (with scaling).
- [ ] Print a single comparison table (model | best CV | test accuracy | AUC/F1).
- [ ] Write a 5-10 sentence "when to use which" note referencing your measured
      numbers (speed, accuracy, interpretability, preprocessing needs).
- [ ] Every cell runs top-to-bottom with `np.random.seed(42)` / `random_state=42`.

## Deliverables

- One notebook (e.g. `project/forest_vs_the_rest.ipynb`) with the full comparison.
- The printed comparison table and top-5 feature list.
- The short when-to-use write-up as a final markdown cell.
- A one-paragraph self-check: what could still bias your comparison?

## Rubric

| Criterion | Points |
|---|---|
| Identical, leakage-free protocol for both models | 25 |
| Forest tuning (grid/params reported, seed fixed) | 20 |
| Fair logistic regression baseline (pipeline scaling, tuned) | 15 |
| Test-set evaluation + comparison table | 15 |
| Permutation importance + coefficient comparison | 15 |
| When-to-use write-up tied to measured numbers | 10 |
| **Total** | **100** |
