# Unit 10 — Gradient Boosting

**Level 2 · Unit 10 · Est. 8 h · Prerequisites: Unit 09**

## Overview

Random forests average many independent trees (variance reduction). Gradient
boosting does the opposite: it grows trees *sequentially*, each one trained to fix
what the ensemble still gets wrong. That single idea — fit the residuals in function
space — powers AdaBoost, XGBoost, LightGBM, and CatBoost, and historically dominates
tabular ML competitions. You will hand-roll a tiny boosting machine to demystify it,
then use scikit-learn's fast histogram implementation, tune learning rate vs number
of trees, and add early stopping. The unit ends with an optional, guarded look at
xgboost and lightgbm.

## Learning objectives

- Explain boosting as sequential error correction and contrast it with bagging.
- Derive how AdaBoost reweights misclassified rows and why that is a special case.
- Write down the gradient boosting recipe: loss, learning rate, `n_estimators`.
- Implement a minimal residual-boosting loop with decision stumps.
- Use `HistGradientBoosting*` with early stopping and explain what it does.
- Describe second-order (XGBoost) and histogram (LightGBM) extensions conceptually.
- Run a learning-rate sweep and interpret the accuracy/trees trade-off.

## Theory

**Boosting = sequential error correction.** Bagging fits trees in parallel to
independent bootstrap samples; boosting fits trees one after another, each targeting
the current ensemble's mistakes. Members are *dependent by construction*, which is
why boosting can reduce bias as well as variance.

**AdaBoost (1997).** Keep row weights `w_i`, start uniform. After each weak stump:
compute weighted error `err = sum_i w_i * 1[y_i != h(x_i)] / sum_i w_i`; set stump
weight `alpha = 0.5 * ln((1-err)/err)`; multiply weights of misclassified rows by
`e^alpha` (and normalize). Misclassified rows therefore shout louder in the next round;
the final model is `sign(sum_m alpha_m h_m(x))`. It is gradient boosting with the
exponential loss.

**Gradient boosting (Friedman, 2001).** For any differentiable loss `L(y, F)`, iterate:

1. Compute pseudo-residuals `r_i = -dL/dF(x_i)` evaluated at the current ensemble.
   For squared error this is literally `y_i - F(x_i)`.
2. Fit a small regression tree `h_m` to those residuals.
3. Add it with a step size: `F_m(x) = F_{m-1}(x) + lr * h_m(x)`.

Three knobs control everything: the **loss** (squared, absolute, logistic...), the
**learning rate** (shrinkage, typically 0.01-0.3), and the **number of stages**
(`n_estimators`). Small `lr` + many stages usually generalizes better than big `lr` +
few stages, but costs more time — this is the classic trade-off you sweep in the lab.

**Second-order and histogram extensions.** XGBoost adds the Hessian term: each split
maximizes a gain computed from both gradient and curvature statistics, with explicit
L1/L2 regularization on leaf weights. LightGBM bins each feature into ~255 histogram
buckets and grows leaf-wise, making training very fast on large data. Modern
scikit-learn `HistGradientBoosting*` implements the same histogram idea, plus native
NaN handling and early stopping.

**Early stopping.** Hold out an internal validation split (`validation_fraction`),
evaluate loss after each stage, and stop after `n_iter_no_change` non-improving
stages. It converts "how many trees?" from a hyperparameter you guess into one the
data picks — the single most useful GBM trick.

**Regularization in GBMs.** Learning rate shrinkage, tree constraints
(`max_leaf_nodes`, `min_samples_leaf`), row/column subsampling (`subsample`,
`colsample`), and L2 on leaf values all fight overfitting. In practice:
`learning_rate=0.1`, histogram boosting, `early_stopping=True`, then tune
`max_leaf_nodes`/`min_samples_leaf` and lower `learning_rate` as a refinement.

## Lab walkthrough

`10-gradient-boosting.ipynb` (12 cells, ~20 min):

1. Create a 1D synthetic regression problem (trend + wave + noise, seed 42).
2. Hand-roll boosting: 100 depth-2 trees on residuals, `lr=0.3`; print train/test
   MSE at stages 1, 5, 25, 100 and watch error fall.
3. Compare your hand-rolled model with `GradientBoostingRegressor` (should land on
   the same test MSE) and `HistGradientBoostingRegressor` (with fit times).
4. Move to classification on breast cancer: `HistGradientBoostingClassifier` with
   `early_stopping=True` vs `False` — see how few trees early stopping actually uses.
5. Sweep `learning_rate` in {0.01, 0.05, 0.1, 0.3, 1.0} and read the printed table
   of trees-used and test accuracy.
6. Optional guarded cells: the same task with `XGBClassifier` and `LGBMClassifier`;
   each is wrapped in `try/except ImportError` and prints a skip message if the
   library is missing, so the notebook always runs end to end.

## Tools

| Tool | Where it is used |
|---|---|
| sklearn `HistGradientBoostingRegressor/Classifier` | primary GBM, early stopping |
| sklearn `GradientBoostingRegressor` | classic exact-split reference |
| `DecisionTreeRegressor` | base learner in the hand-rolled loop |
| xgboost / lightgbm (optional) | guarded comparison cells |
| numpy / pandas | synthetic data and metric tables |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| AdaBoost — clearly explained | StatQuest | https://www.youtube.com/watch?v=LsK-xG1cLYA |
| Gradient boost part 1 — regression main ideas | StatQuest | https://www.youtube.com/watch?v=3CC4N4z3GJc |
| XGBoost — clearly explained | StatQuest | https://www.youtube.com/watch?v=OtD8wVaFm6E |

## Exercises

1. **Slow the shrinkage** — Re-run the hand-rolled residual-boosting loop with `lr=0.05` and 400 stages instead of `lr=0.3` and 100, printing train/test MSE at stages 1, 5, 25, 100, and 400. Compare the final test MSE against the lab's version and explain the learning-rate/stages trade-off the theory section predicts.
2. **Early-stopping knobs** — On the breast cancer classification cell, sweep `validation_fraction` in {0.1, 0.2, 0.3} crossed with `n_iter_no_change` in {5, 10, 25} for `HistGradientBoostingClassifier(early_stopping=True)`. Report trees used and test accuracy in a small table and state which combination you would ship, and why.
3. **Regularization stress test** — Extend the learning-rate sweep with `l2_regularization` in {0.0, 0.1, 1.0, 10.0} at `learning_rate=0.1`, printing trees used and test accuracy per setting. Write two sentences on whether L2 helped here and when you would expect it to matter more (noisy targets, many redundant features).

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Boosting bake-off** — spec in [`project/README.md`](project/README.md).
You will race `HistGradientBoostingRegressor` vs `RandomForestRegressor` vs `Ridge`
on California Housing under one CV protocol and write up exactly when boosting wins
(and when the simpler models are good enough).

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [10-gradient-boosting.ipynb](10-gradient-boosting.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Boosting bake-off" project spec

## Further reading

- XGBoost: A Scalable Tree Boosting System (free arXiv): https://arxiv.org/abs/1603.02754
- XGBoost docs: https://docs.xgboost.ai/
- LightGBM docs: https://lightgbm.readthedocs.io/
- scikit-learn user guide (ensemble chapter): https://scikit-learn.org/stable/user_guide.html
