# Unit 08 — Model Evaluation

**Level 1 · Unit 08 · Est. 6 h · Prerequisites: Unit 07**

## Overview

A model you cannot evaluate honestly is a model you cannot trust. This unit turns the single number most beginners report — accuracy — into a full evaluation toolkit: confusion matrices, precision, recall, F1, ROC curves and AUC, threshold trade-offs, and the traps that imbalanced classes set. On the regression side it covers MAE, MSE, RMSE, and R2. It then teaches the two disciplines that separate professionals from tourists: cross-validation with StratifiedKFold, and data-leakage awareness — demonstrated live by scaling before splitting, watching the score inflate, and fixing it with a Pipeline. The unit ends with the bias-variance trade-off and a reusable metrics report function.

## Learning objectives

- Build and interpret a confusion matrix and derive precision, recall, and F1 from it
- Explain ROC curves and AUC, and how thresholds trade precision against recall
- Diagnose why accuracy misleads under class imbalance and what to report instead
- Choose and compute regression metrics: MAE, MSE, RMSE, R2
- Run stratified k-fold cross-validation and report mean plus standard deviation
- Identify and fix data leakage (scaling before split, duplicate rows, target leakage)
- Explain the bias-variance trade-off and always compare against a baseline

## Theory

From the confusion matrix (TP, FP, FN, TN): accuracy `(TP+TN)/all` collapses under imbalance; precision `TP/(TP+FP)` measures alarm reliability; recall `TP/(TP+FN)` measures coverage of true cases; F1 is their harmonic mean. The ROC curve plots true-positive rate against false-positive rate across all thresholds, and AUC — the area under it — is threshold-independent: 0.5 is chance, 1.0 is perfect. Threshold choice is a business decision: lowering it raises recall and lowers precision.

```text
precision = TP / (TP + FP)        recall = TP / (TP + FN)
F1 = 2 P R / (P + R)              RMSE = sqrt(mean((y - y_hat)^2))
```

Regression metrics: MAE is robust and in target units; MSE/RMSE punish large errors more; R2 measures the fraction of variance explained relative to predicting the mean. Cross-validation rotates held-out folds (StratifiedKFold preserves class proportions) and reports mean ± std instead of a single lucky split. Data leakage is any path by which test information influences training — scaling before splitting, duplicate rows straddling the split, or target-derived features — and it always inflates scores. Bias-variance: underfitting models are stable but systematically wrong (high bias); overfitting models memorize noise (high variance); CV exposes both. Baselines first: a DummyClassifier sets the floor your model must beat.

## Lab walkthrough

1. **Setup and confusion matrix** — stratified split of breast cancer (malignant = positive), a DummyClassifier baseline vs logistic regression, confusion counts.
2. **Metrics deep-dive** — hand-computed precision/recall/F1 verified against sklearn, plus a ROC curve with AUC.
3. **Thresholds and imbalance** — precision/recall/F1 across five thresholds; a 95/5 synthetic dataset where a majority-class dummy looks 95% accurate with 0 recall.
4. **Regression metrics** — MAE/MSE/RMSE/R2 for Ridge on diabetes.
5. **Leakage experiment** — scale before split vs Pipeline; then 5-fold stratified CV comparing logistic regression, k-NN, and a decision tree on ROC-AUC.
6. **Metrics report function** — a reusable report printing counts and headline metrics for two models.
7. **Wrap-up** — bias-variance and baselines-first recap.

## Tools

| Tool | Why it is used here |
| --- | --- |
| sklearn.metrics | Confusion matrix, precision/recall/F1, ROC/AUC, regression metrics |
| sklearn.model_selection | train_test_split, StratifiedKFold, cross_val_score |
| sklearn.dummy | Baselines that set the floor |
| matplotlib | One ROC-curve figure |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| ROC and AUC | StatQuest | https://www.youtube.com/watch?v=4jRBRDbJemM |
| Bias and variance | StatQuest | https://www.youtube.com/watch?v=EuBBz3bI-aA |
| Cross validation | StatQuest | https://www.youtube.com/watch?v=fSytzGwwBVw |

## Exercises

1. **Fine-grained threshold sweep** — Extend the lab's five-threshold table to a 0.01-0.99 grid of decision thresholds for the breast-cancer logistic model, find the threshold that maximizes F1, and report its precision, recall, and confusion matrix against the 0.5 default. Name a deployment scenario where you would deliberately choose a lower threshold.
2. **Imbalance stress test** — Re-run the synthetic imbalance experiment at 90/10, 99/1, and 99.5/0.5 splits, recording the majority-class dummy's accuracy alongside its recall each time. Then refit the classifier with `class_weight="balanced"` and report how much recall recovers — and why accuracy still is not the headline.
3. **Regression metrics under outliers** — Compute MAE, MSE, RMSE, and R2 for the lab's Ridge-on-diabetes predictions, then inflate ten test targets by +500 and recompute all four. Explain which metrics moved most and which one you would report when outliers are present.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Perform an **evaluation audit** of your Unit 07 models: add stratified cross-validation, confusion-matrix analysis, a leakage check, and consolidate everything into a one-page metrics report. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [08-model-evaluation.ipynb](08-model-evaluation.ipynb) — lab (offline; one ROC figure)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Evaluation audit specification

## Further reading

- scikit-learn model evaluation guide: https://scikit-learn.org/stable/modules/model_evaluation.html
- scikit-learn user guide: https://scikit-learn.org/stable/user_guide.html
- Cross-validation guide: https://scikit-learn.org/stable/modules/cross_validation.html
- matplotlib documentation: https://matplotlib.org/stable/
