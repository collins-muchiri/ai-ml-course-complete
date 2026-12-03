# Unit 09 - Assessment

## Knowledge quiz

Answer without running code first, then verify in the notebook. Each question is
worth 4 points (10 x 4 = 40).

**Q1. CART picks a split by:**
- A. Choosing the feature with the highest correlation to the target
- B. Minimizing the weighted child impurity over all features and thresholds
- C. Splitting on the feature with the largest variance
- D. Growing until every leaf is pure, then pruning randomly

**Q2. A node with class counts (6, 2, 2) has Gini impurity:**
- A. 0.36
- B. 0.44
- C. 0.56
- D. 0.20

**Q3. An unlimited decision tree typically shows:**
- A. Low train and low test error
- B. High train and high test error
- C. ~100% train error and poor test error (high variance)
- D. Perfectly calibrated probabilities

**Q4. In a bootstrap sample of n rows drawn with replacement, the expected fraction
of unique rows left out (out-of-bag) is about:**
- A. 63%
- B. 37%
- C. 50%
- D. 5%

**Q5. The main difference between bagging and a random forest is that random
forests additionally:**
- A. Use deeper trees
- B. Sample a random subset of features at each split
- C. Use gradient-based updates
- D. Require scaling all features first

**Q6. The OOB score is useful because it:**
- A. Replaces the need for any hyperparameter tuning
- B. Gives a held-out-style estimate without a separate validation split
- C. Measures training accuracy more precisely
- D. Removes bias from the model

**Q7. Decreasing `max_features` in a random forest generally:**
- A. Increases tree correlation and variance
- B. Decreases tree correlation (more decorrelation, lower variance, more bias)
- C. Has no effect on the ensemble
- D. Makes OOB invalid

**Q8. Impurity-based feature importance can be misleading because it:**
- A. Is computed on the test set
- B. Is biased toward high-cardinality or continuous features
- C. Requires permutation of the target
- D. Only works for regression

**Q9. On `make_friedman1` (nonlinear interactions), which typically wins and why?**
- A. Linear regression, because friedman data is linear
- B. Random forest, because trees model interactions without feature engineering
- C. Neither, both get R2 near 0
- D. K-nearest neighbors, because it is parametric

**Q10. Which statement about forests and scaling is true?**
- A. Features must be standardized before fitting a forest
- B. One-hot encoding is always required
- C. Trees are invariant to monotonic feature scaling, so scaling is unnecessary
- D. Scaling only matters if `n_estimators` > 100

## Practical tasks

**P1. Depth sweep (15 points).** On the breast cancer dataset (stratified split,
`random_state=42`), fit `DecisionTreeClassifier` for `max_depth` in 1..12. Print a
table of train accuracy, test accuracy, and leaf count. Identify the depth with the
best test accuracy and state in one sentence whether the default unlimited tree
overfits.

**P2. OOB vs validation (15 points).** Fit `RandomForestClassifier(n_estimators=300,
oob_score=True, random_state=42)` on a training split and report: (a) OOB score,
(b) test accuracy, (c) a 5-fold `cross_val_score` mean on the training split. Comment
(on 2-3 sentences) on how close the three estimates are and what that implies about
how many validation rows you really need.

**P3. Importance report (15 points).** For your best forest, compute impurity
importances and `permutation_importance` on the test split. List the top 5 features
under each method, note any features that rank very differently between methods, and
explain in one sentence which method you would report to a stakeholder and why.

## Answer key

Quiz: 1-B, 2-C, 3-C, 4-B, 5-B, 6-B, 7-B, 8-B, 9-B, 10-C.
- 1-B: CART evaluates the weighted child impurity over every candidate split.
- 2-C: with p = (0.6, 0.2, 0.2), Gini = 1 - (0.36 + 0.04 + 0.04) = 0.56.
- 3-C: unlimited trees memorize training data - near-perfect train accuracy, weak test accuracy.
- 4-B: each draw misses ~1/e ≈ 36.8% of rows.
- 5-B: random forests subsample features at every split, decorrelating trees.
- 6-B: OOB rows act as a built-in validation set during training.
- 7-B: fewer candidate features per split decorrelates trees, lowering variance at some bias cost.
- 8-B: impurity importance favors features with many possible split points.
- 9-B: friedman's function is built from interactions; trees capture them natively.
- 10-C: splits are order-based thresholds, so monotonic rescaling changes nothing.

Practical answers: P1 best test accuracy usually lands at depth 3-6 (~0.94-0.95);
unlimited tree reaches train 1.000 with lower test accuracy. P2 OOB, CV, and test
scores typically agree within ~1-2 points on this dataset. P3 impurity and
permutation rankings usually agree on the top 2-3 ("worst perimeter", "worst
concave points", "worst radius") but diverge mid-table; report permutation.

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 - depth sweep | 15 | correct table, seed 42, correct overfit conclusion |
| Practical 2 - OOB vs validation | 15 | three estimates reported and compared |
| Practical 3 - importance report | 15 | both methods computed, difference explained |
| Code quality | 15 | seed 42, comments, no leakage, runs top-to-bottom |
| **Total** | **100** | **pass >= 70** |
