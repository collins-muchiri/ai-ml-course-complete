# Unit 12 Project , Feature foundry

## Goal

Take a raw tabular dataset with genuinely messy columns and ship ONE reproducible
pipeline , from raw rows to cross-validated model , plus an ablation table that shows
the value of each feature group you added. The deliverable is a pipeline someone else
can run on new data unchanged.

## Dataset

Choose one:

- **seaborn penguins** (`sns.load_dataset('penguins')` , needs one-time internet
  access to fetch; then cached locally): mixed numeric columns, a categorical
  species/island/sex, real missing values, target = species.
- **Synthetic Titanic-style data built in-code** (no download at all): ~600 rows with
  numeric + missing values, cabin-like high-cardinality string, ticket-like
  medium-cardinality string, an embedded datetime, and a survived-like target ,
  follow the Unit 12 notebook's generator pattern and document your generator.

## Requirements

- [ ] Split first (stratified, `random_state=42`), then engineer , every fitted
      statistic comes from training rows inside the pipeline.
- [ ] Build one `ColumnTransformer` handling: numeric (impute + scale), low-cardinality
      categorical (impute + one-hot), high-cardinality string (frequency encoding
      fitted on train, unknowns mapped to 0), datetime parts (at least month/dayofweek
      with one cyclical sin/cos pair), and optional TF-IDF for a text column.
- [ ] End the pipeline in a real model (LogisticRegression, HistGradientBoosting
      classifier, or RandomForest) and evaluate with 5-fold CV plus a held-out test.
- [ ] Produce an ablation table: CV score for (1) numerics only, (2) + categorical,
      (3) + datetime, (4) + text/high-cardinality , each row one pipeline run,
      same protocol.
- [ ] Run the leakage demo once (preprocessing fitted on all rows) and record the
      delta versus the clean pipeline.
- [ ] List your top features (permutation importance on the test set) and note any
      that surprise you.
- [ ] Everything runs top-to-bottom, seeds pinned, no downloads except (optionally)
      seaborn's first-time penguins fetch.

## Deliverables

- One notebook (e.g. `project/feature_foundry.ipynb`) containing the pipeline.
- The ablation table (feature groups vs CV score) printed or as a small DataFrame.
- The leakage-demo delta, clearly labeled as the "wrong way".
- A 5-8 sentence engineering note: which feature group paid for itself, which did
  not, and what you would try next (interactions, target encoding inside folds, etc.).

## Rubric

| Criterion | Points |
|---|---|
| Split-first, leakage-free pipeline structure | 25 |
| Correct handling of each column type (numeric/cat/high-card/datetime) | 25 |
| Ablation table with same-protocol CV per feature group | 20 |
| Leakage demo executed and correctly interpreted | 10 |
| Feature importance report | 10 |
| Reproducibility and clean top-to-bottom run | 10 |
| **Total** | **100** |
