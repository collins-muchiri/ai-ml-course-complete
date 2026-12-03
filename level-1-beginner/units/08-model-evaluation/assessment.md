# Unit 08 - Assessment

## Knowledge quiz

1. Precision equals:
   - A) TP / (TP + FP)
   - B) TP / (TP + FN)
   - C) TN / (TN + FP)
   - D) (TP + TN) / all

2. Recall equals:
   - A) TP / (TP + FP)
   - B) TN / (TN + FP)
   - C) TP / (TP + FN)
   - D) FP / (FP + TN)

3. F1 is the:
   - A) Arithmetic mean of precision and recall
   - B) Harmonic mean of precision and recall
   - C) Minimum of precision and recall
   - D) Product of precision and recall

4. On a 95% negative / 5% positive dataset, an "always negative" classifier has accuracy:
   - A) 5%
   - B) 50%
   - C) 95%
   - D) 0%

5. The AUC of a random classifier is:
   - A) 0
   - B) 0.5
   - C) 1
   - D) It depends on the threshold

6. Fitting a StandardScaler on the full dataset before train/test splitting causes:
   - A) Faster training
   - B) Data leakage
   - C) Better legitimate CV scores
   - D) Nothing

7. StratifiedKFold preserves:
   - A) The class proportions in every fold
   - B) The original row order
   - C) Identical feature means in every fold
   - D) Memory usage

8. RMSE is expressed in:
   - A) Squared target units
   - B) The same units as the target
   - C) A unitless scale
   - D) Log units

9. An R2 of 0 means the model:
   - A) Is perfect
   - B) Predicts no better than simply predicting the mean
   - C) Is always negative
   - D) Is undefined

10. A high-complexity model typically exhibits:
   - A) High bias and low variance
   - B) Low bias and high variance
   - C) Low bias and low variance
   - D) High bias and high variance

## Practical tasks

**Task 1 - confusion-matrix arithmetic.** Given TN = 85, FP = 5, FN = 4, TP = 48, compute accuracy, precision, recall, and F1 by hand. Expected output: accuracy 0.932, precision 0.906, recall 0.923, F1 0.914 (verify against `sklearn.metrics`).

**Task 2 - cross-validation report.** Run 5-fold stratified CV on breast cancer for logistic regression, k-NN (k=15), and a depth-4 decision tree, scoring ROC-AUC. Expected output: three lines of mean ± std with logistic regression ranking at or near the top and the tree showing the largest variance.

**Task 3 - leakage demonstration.** Fit the scaler on the full breast-cancer data before splitting, train logistic regression, and report its test accuracy next to a Pipeline-based model's. Expected output: the leaky variant scores slightly higher or equal, plus a one-sentence explanation of why that number cannot be trusted.

## Answer key

1. A - Precision conditions on your positive predictions: of the alarms, how many were true.
2. C - Recall conditions on actual positives: of the true cases, how many you caught.
3. B - F1 is the harmonic mean, punishing imbalance between P and R.
4. C - Predicting the majority class matches its 95% frequency.
5. B - A random classifier's ROC hugs the diagonal; its area is 0.5.
6. B - Test-set statistics (mean/std) leak into the scaled training data.
7. A - Stratification samples each class at its overall proportion per fold.
8. B - RMSE is the square root of MSE, returning to target units.
9. B - R2 = 1 - SSE/SST; at 0 the model ties the mean prediction.
10. B - Complexity chases noise: low bias, high variance.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (vectorized, baselines present, clear reports) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
