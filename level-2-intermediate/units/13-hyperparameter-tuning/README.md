# Unit 13 — Hyperparameter Tuning

**Level 2 · Unit 13 · Est. 6 h · Prerequisites: Unit 12**

## Overview

You already tune models implicitly every time you try a new parameter. This unit
makes the process systematic and honest: why repeatedly peeking at validation data
overfits it, how grid and random search differ (and why random search usually wins),
how Optuna's TPE sampler learns from finished trials, and how nested cross-validation
gives an almost-unbiased estimate of your *entire tuning procedure*. You will tune a
`HistGradientBoostingClassifier` on digits three ways — random search, Optuna with
20 trials, and a nested CV sketch — and compare all of them on a test set they never
influenced.

## Learning objectives

- Enforce train/validation/test discipline and explain validation overfitting.
- Contrast grid vs random search using the Bergstra & Bengio argument.
- Write an Optuna study: objective, `suggest_*` API, sampler seed, trials.
- Use pruning and early-stopped trials conceptually (and know when they pay off).
- Read hyperparameter importances from a finished study.
- Sketch nested CV and state what its mean outer score estimates.
- Report tuning results without inflating them.

## Theory

**Split discipline.** Test data is spent every time you look at it. Each evaluation
is a random draw; picking the best of 50 evaluations selects an upward-fluctuating
draw. The score you report is then optimistic — *validation overfits over time*.
Protect a final test set (one look), select on CV scores over the training pool, and
when you must characterize the whole procedure, wrap it in nested CV.

**Grid vs random search (Bergstra & Bengio, 2012).** With a grid of G values over d
hyperparameters you try G^d configurations, spending the same budget on every
dimension. In practice only a few hyperparameters matter per model — for gradient
boosting, roughly learning rate, tree size, and regularization. Random search samples
each configuration independently: important dimensions get many distinct values while
unimportant ones vary harmlessly. With the same budget it explores the important
subspace far better. Budget tip: search on log scale (`loguniform`, Optuna's
`log=True`) for learning rates, regularizers, and anything spanning orders of magnitude.

**Bayesian optimization with Optuna.** TPE (tree-structured Parzen estimator) keeps
two distributions over each parameter — one fitted to good trials, one to bad — and
samples the next candidate from where `l(x)/g(x)` is highest. It is sequential
learning: each finished trial sharpens the next suggestion. Optuna API in one glance:

```python
def objective(trial):
    lr = trial.suggest_float('learning_rate', 0.01, 0.3, log=True)
    leaves = trial.suggest_categorical('max_leaf_nodes', [15, 31, 63])
    return cross_val_score(model(**params), X, y, cv=3).mean()

study = optuna.create_study(direction='maximize',
                            sampler=optuna.samplers.TPESampler(seed=42))
study.optimize(objective, n_trials=20)
study.best_value, study.best_params
```

**Pruning.** Optuna can kill unpromising trials early using intermediate reports —
with GBMs, report validation loss after a fraction of iterations and use
`optuna.pruners.MedianPruner`; combined with model early stopping it cuts wasted
compute dramatically on large datasets. On small data, run trials to completion.

**Hyperparameter importance.** `optuna.importance.get_param_importances(study)`
(fANOVA by default) estimates how much each parameter influenced the objective.
Use it to freeze useless knobs and shrink the next search.

**Nested CV.** Outer loop (e.g. 3 folds) holds out outer-test parts; the inner search
(tuning + inner CV) runs on each outer-train part only, then the winner is scored on
the untouched outer-test part. The mean outer score estimates the *procedure* —
search included — almost unbiasedly. Cost: `outer_folds x (candidates x inner_folds)`
extra fits, so run it once to validate, not for every idea.

**Reporting honestly.** Report the tuning protocol (space, budget, sampler, seed),
the best CV score, and the untouched-test score separately; never quote the CV score
of the winner as the expected performance — selection bias is already inside it.

## Lab walkthrough

`13-hyperparameter-tuning.ipynb` (12 cells, ~5 min of compute):

1. Load digits; stratify 1000 samples into a tuning pool, keep 797 as an untouched
   test set (seed 42).
2. `RandomizedSearchCV` (10 iterations, 3-fold CV) over learning rate, max leaf
   nodes, min samples per leaf, and L2 regularization for `HistGradientBoostingClassifier`.
3. Optuna study with `TPESampler(seed=42)`, 20 trials, same space; print best value
   and params.
4. Compare both winners on the untouched test set in one table.
5. `optuna.importance.get_param_importances` in a `try/except` (evaluators evolve
   across versions) — print the influence ranking.
6. Nested CV sketch: 3 outer folds x small inner random search (3 candidates, 2-fold
   inner CV); print per-fold inner-vs-outer scores and the mean outer estimate next
   to the flat CV score for contrast.

## Tools

| Tool | Where it is used |
|---|---|
| sklearn `RandomizedSearchCV`, `StratifiedKFold` | baseline search, nested CV |
| Optuna (`TPESampler`, importance) | Bayesian search, 20 trials, importances |
| sklearn `HistGradientBoostingClassifier` | the model being tuned |
| numpy / pandas | score tables |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Cross validation — clearly explained | StatQuest | https://www.youtube.com/watch?v=fSytzGwwBVw |
| Bias and variance (context for overfitting validation) | StatQuest | https://www.youtube.com/watch?v=EuBBz3bI-aA |
| Machine Learning for Everybody (tuning chapters) | freeCodeCamp | https://www.youtube.com/watch?v=i_LwzRVP7bg |

## Exercises

1. **Double the budget** — Re-run `RandomizedSearchCV` with 40 iterations instead of 10, keeping the same distributions and seed, and compare best CV score, untouched-test score, and chosen parameters against the lab's run. Comment on diminishing returns and on whether the winner's test score moved more than selection noise alone would predict.
2. **Prune the study** — Add `optuna.pruners.MedianPruner` to the Optuna study, report an intermediate value from each trial, and rerun the 20 trials. Report how many trials were pruned, whether the best value changed, and the wall-clock savings versus the lab's unpruned study.
3. **Nested vs flat, explained** — Run the nested CV sketch three times with different outer seeds and collect the three mean-outer estimates next to the flat CV score. Write a short paragraph explaining why the outer estimates sit lower on average, and state which number you would quote as expected production performance in the project report.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Tune with discipline** — spec in [`project/README.md`](project/README.md).
You will tune one model with Optuna under nested CV, document the search space and
its rationale, and report one unbiased score plus one plain-CV score, labeled
correctly.

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [13-hyperparameter-tuning.ipynb](13-hyperparameter-tuning.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Tune with discipline" project spec

## Further reading

- Bergstra & Bengio, Random Search for Hyper-Parameter Optimization (free JMLR): http://www.jmlr.org/papers/v13/bergstra12a.html
- Optuna documentation and tutorials: https://optuna.org/
- scikit-learn user guide (model selection): https://scikit-learn.org/stable/user_guide.html
