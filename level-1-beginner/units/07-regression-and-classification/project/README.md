# Unit 07 Project — Two Mini-Models

## Goal

Take two classic problems — predicting house prices and diagnosing tumors — from data to honest model reports. For each, you will build a scikit-learn Pipeline, compare against a trivial baseline, and report train vs test performance without cherry-picking. The deliverable is not a high score; it is a defensible comparison.

## Dataset

1. California Housing via `sklearn.datasets.fetch_california_housing()` — ~20k census-block rows, 8 numeric features, target = median house value. **Note: this downloads the dataset on first use (~1-2 MB) and caches it**; afterwards it works offline.
2. Breast cancer via `load_breast_cancer()` — bundled with scikit-learn, no download.

## Requirements

- [ ] Regression: Pipeline(StandardScaler, model) with LinearRegression AND Ridge, tuned over at least 3 alpha values
- [ ] Classification: Pipeline(StandardScaler, model) with LogisticRegression AND KNeighborsClassifier, at least 3 k values
- [ ] A trivial baseline for each task (predict the mean for regression; predict the majority class for classification)
- [ ] Honest train/test reporting: print train and test scores for every model so overfitting is visible
- [ ] Fixed `random_state=42` on every split and estimator that accepts one
- [ ] Inspect and print the coefficients (or feature importances) of your best regression model, and comment on the largest ones
- [ ] One paragraph per task: which model won, by how much, and why you believe it will generalize
- [ ] Note the download requirement for California Housing in your first markdown cell

## Deliverables

- `two_models.ipynb` — both tasks end to end with the baseline comparisons
- A results table: task, model, train score, test score
- The two short written conclusions

## Rubric

| Criterion | Points |
| --- | --- |
| Regression pipeline correctness (scaling inside, alphas swept) | 25 |
| Classification pipeline correctness (scaling inside, k swept) | 25 |
| Baselines present and honestly compared | 15 |
| Train/test reporting reveals generalization gaps | 20 |
| Code quality (seeds, structure, no dead code) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
