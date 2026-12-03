# Unit 09 — Decision Trees & Random Forests

**Level 2 · Unit 09 · Est. 8 h · Prerequisites: Unit 08**

## Overview

Unit 08 taught you to evaluate linear models honestly. This unit adds the most
interpretable nonlinear model family — decision trees — and then the ensemble trick
that turns weak, overfitting trees into one of the strongest off-the-shelf classifiers
in machine learning: the random forest. You will train deliberately overfit trees,
watch bagging and feature subsampling fix them, read out-of-bag scores for free
validation, and compare importance measures. These ideas are the foundation Unit 10
builds on with gradient boosting.

## Learning objectives

By the end of this unit you can:

- Explain how CART grows a tree and compute Gini and entropy impurity.
- Predict what an unlimited tree does to training vs test error and why.
- Describe bagging, bootstrap samples, and feature subsampling, and why they
  decorrelate trees.
- Use `oob_score` as validation without a separate split.
- Tune the key forest hyperparameters (`n_estimators`, `max_depth`, `max_features`)
  and know their bias-variance effects.
- Choose between impurity importance and permutation importance when reporting.
- Decide when a tree ensemble beats a linear model, and when it does not.

## Theory

**CART (Classification And Regression Trees).** Starting from all rows at the root,
CART searches every feature and every candidate threshold `s` for the split that
minimizes the weighted child impurity:
`G(split) = (n_left/n) * G(left) + (n_right/n) * G(right)`.
For classification, impurity is per node `t`:

- Gini: `G(t) = 1 - sum_k p(k|t)^2` (probability two random rows differ in class).
- Entropy: `H(t) = -sum_k p(k|t) * log2 p(k|t)` (0 = pure node, log2(K) = uniform).

Example: a node with classes (9, 1) has Gini `1 - 0.81 - 0.01 = 0.18`; a pure node has
Gini 0. Splitting stops at `max_depth`, `min_samples_leaf`, or when no split improves
impurity. For regression, CART minimizes variance: split cost is the sum of within-node
variances of the target, and each leaf predicts the mean of its rows. One tree is a
piecewise-constant function: interpretable, fast, but high variance — fit it on two
resamples of the data and you often get two different trees.

**Bagging.** Fit `B` trees, each on a bootstrap sample (n rows drawn with replacement).
A bootstrap sample misses ~37% of rows (the out-of-bag set) and duplicates others;
averaging `B` noisy-but-diverse predictors cuts variance roughly like `1/B` when the
members are independent — the catch is that trees on resampled data are still highly
correlated, so plain bagging helps less than it should.

**Random forests.** Fix the correlation problem: at *every split*, consider only
`max_features` randomly chosen features (commonly `sqrt(n_features)` for
classification). Now trees disagree more, and the average cancels their noise. Given
enough trees a forest rarely overfits more as `B` grows; bias stays, variance drops.

**Out-of-bag score.** Each tree predicts its own ~37% left-out rows; aggregating those
predictions over all trees gives an honest generalization estimate computed *during
training* — free cross-validation, useful when data is small.

**Feature importance.** Impurity importance sums each feature's impurity decreases
over the forest; it is cheap but biased toward high-cardinality/continuous features.
Permutation importance shuffles one feature and measures the score drop on held-out
data; it is slower but reflects actual predictive value. Always report which one you used.

**Key hyperparameters.** `n_estimators` (more is safer, diminishing returns past a few
hundred), `max_depth` / `min_samples_leaf` (cap tree complexity), `max_features`
(smaller = more decorrelation = lower variance, more bias), `min_samples_leaf`,
`bootstrap`/`oob_score`. The scikit-learn defaults are a strong starting point.

**Trees vs linear models.** Trees win with nonlinearities and feature interactions
(no scaling or one-hot needed, robust to outliers, handle missing-ish patterns).
Linear models win when the signal is (close to) linear, data is tiny and high
dimensional, or you need calibrated probabilities and interpretable coefficients.
Neither dominates — hence the Unit 09 project compares them under the same CV protocol.

## Lab walkthrough

`09-decision-trees-random-forests.ipynb` (12 cells, ~20 min):

1. Load the breast cancer dataset with a stratified train/test split (seed 42).
2. Train an unlimited tree vs a `max_depth=3` tree; compare train/test accuracy and
   leaf counts to see overfitting concretely.
3. Visualize the depth-3 tree with `plot_tree` and read a path as a rule.
4. Fit a 200-tree forest with `oob_score=True`; compare test accuracy and OOB against
   both single trees.
5. Sweep `n_estimators` (5/25/100/200) x `max_depth` (3/None) and read the printed table.
6. Compute permutation importance and the top-5 features; finish with a regression
   sanity check: `RandomForestRegressor` vs `LinearRegression` on `make_friedman1`,
   where nonlinear interactions let the forest win clearly.

## Tools

| Tool | Where it is used |
|---|---|
| scikit-learn `DecisionTreeClassifier/Regressor` | single trees, `plot_tree` |
| scikit-learn `RandomForestClassifier/Regressor` | bagging ensembles, OOB |
| `sklearn.inspection.permutation_importance` | honest feature importance |
| numpy / pandas / matplotlib | data handling and sweeps |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Decision and classification trees | StatQuest | https://www.youtube.com/watch?v=_L39rN6gz7Y |
| Random forests | StatQuest | https://www.youtube.com/watch?v=J4Wdy0Wc_xQ |
| Bias and variance (why ensembles work) | StatQuest | https://www.youtube.com/watch?v=EuBBz3bI-aA |
| Pruning & depth intuition (optional) | Channel: StatQuest — search: "Decision Tree Pruning clearly explained" | search on YouTube |

## Exercises

1. **Leaf budget ladder** — Retrain the breast cancer `DecisionTreeClassifier` with `max_depth=None` and `min_samples_leaf` in {1, 5, 20, 50}, recording train accuracy, test accuracy, and leaf count for each value. Explain the trend in bias-variance terms and identify which setting behaves most like the depth-3 tree from the lab.
2. **OOB vs cross-validation** — Fit a 500-tree `RandomForestClassifier` with `oob_score=True` on the same stratified split and compare its OOB score against a 5-fold `cross_val_score` run on the training pool. Repeat with `max_features` set to 1, 10, and 30 and describe how the OOB-test gap moves as trees become more or less correlated.
3. **Importance cross-check** — In the Friedman-1 regression setup from the lab's final cell, fit a `RandomForestRegressor` and report impurity-based `feature_importances_` next to `permutation_importance` computed on held-out rows. Write two sentences on where the rankings disagree and which measure you would put in the project's when-to-use note, and why.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Forest vs the rest** — spec in [`project/README.md`](project/README.md).
You will tune a random forest and a logistic regression on the breast cancer dataset
under an identical cross-validation protocol, report permutation importances, and
write a short when-to-use-each note backed by your measured numbers.

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [09-decision-trees-random-forests.ipynb](09-decision-trees-random-forests.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Forest vs the rest" project spec

## Further reading

- scikit-learn user guide — ensembles and tree chapters: https://scikit-learn.org/stable/user_guide.html
- Channel: StatQuest — search: "Random Forests Part 2 - Missing data and clustering" (optional depth)
- Channel: StatQuest — search: "Machine Learning Fundamentals: Bias and Variance" (refresh Unit 08 ideas)
