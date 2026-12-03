# Unit 10 , Assessment

## Knowledge quiz

Each question is worth 4 points (10 x 4 = 40). Verify uncertain answers in the notebook.

**Q1. The fundamental difference between bagging and boosting is:**
- A. Bagging uses deeper trees
- B. Boosting fits members sequentially, each correcting the ensemble's current error
- C. Boosting requires one-hot encoded features
- D. Bagging cannot be used for regression

**Q2. In AdaBoost, after a weak learner errs on a row, that row's weight:**
- A. Is reset to uniform
- B. Is increased (misclassified rows matter more next round)
- C. Is decreased
- D. Is removed from the dataset

**Q3. For squared-error loss, the pseudo-residual that gradient boosting fits at
stage m is:**
- A. The gradient of the loss w.r.t. the features
- B. `y_i - F_{m-1}(x_i)`, the negative gradient w.r.t. current predictions
- C. The residual of the previous tree alone
- D. The log-odds of the target

**Q4. Halving the learning rate in gradient boosting typically requires:**
- A. Half as many trees for the same quality
- B. Roughly twice as many trees for similar quality
- C. No change in the number of trees
- D. A smaller tree depth to converge

**Q5. Early stopping in a GBM works by:**
- A. Pruning leaves after training
- B. Monitoring loss on an internal validation split and pausing when it stops improving
- C. Reducing the learning rate automatically
- D. Stopping when training loss reaches zero

**Q6. What does the histogram trick in LightGBM / HistGradientBoosting do?**
- A. Removes duplicate rows
- B. Bins each feature into ~255 buckets so split finding scans counts, not sorted values
- C. Converts regression into classification
- D. Sorts residuals once per dataset

**Q7. Compared to classic gradient boosting, XGBoost additionally uses:**
- A. Only first-order gradients
- B. Second-order (Hessian) statistics and regularized leaf weights
- C. Exponential loss exclusively
- D. Random forests as base learners

**Q8. In your hand-rolled lab, the ensemble prediction was updated as `F += lr * stump.predict(X)`.
What role does `lr` play?**
- A. It scales each tree's correction; smaller values slow overfitting
- B. It is the tree depth multiplier
- C. It controls bootstrap sampling
- D. It only affects training speed, not accuracy

**Q9. Which statement about early stopping results in the lab is true?**
- A. Early stopping used more trees than the fixed run
- B. Early stopping used far fewer trees with comparable test accuracy
- C. Early stopping always halves test accuracy
- D. Early stopping is only valid for regression

**Q10. `HistGradientBoostingClassifier` handles missing values by:**
- A. Dropping rows with NaNs
- B. Native NaN support: splits learn which direction sends missing values
- C. Requiring you to impute first, always
- D. Treating NaN as the largest value by definition

## Practical tasks

**P1. Learning-rate x depth grid (15 points).** On the unit's 1D synthetic data,
run `HistGradientBoostingRegressor` for `learning_rate` in {0.02, 0.1, 0.5} and
`max_leaf_nodes` in {4, 31} (`early_stopping=False, max_iter=300, random_state=42`).
Print a table of test MSE for the 6 combinations. Which cell wins, and does the
winner surprise you given the smooth 1D signal?

**P2. Early-stopping forensics (15 points).** Fit two `HistGradientBoostingClassifier`
models on breast cancer (`max_iter=1000, random_state=42`): one with
`early_stopping=True, validation_fraction=0.25, n_iter_no_change=15`, one without.
Report trees used (`n_iter_`) and test accuracy for both, plus the validation score of
the early-stopped model. In 2-3 sentences: what did early stopping trade away, and
what did it protect against?

**P3. Hand-rolled variant (15 points).** Modify the lab's hand-rolled loop to use
`max_depth=1` stumps and `lr=0.1` with 400 stages. Report final train/test MSE and
compare with the lab's depth-2/`lr=0.3` run. Explain in one sentence which
configuration reduces bias faster and which is more prone to overfitting.

## Answer key

Quiz: 1-B, 2-B, 3-B, 4-B, 5-B, 6-B, 7-B, 8-A, 9-B, 10-B.
- 1-B: boosting is sequential error correction; bagging fits independent resamples.
- 2-B: AdaBoost multiplies misclassified row weights by e^alpha.
- 3-B: for squared error the negative gradient is the plain residual.
- 4-B: shrinkage trades learning speed for stages , halve lr, double trees, roughly.
- 5-B: early stopping watches internal validation loss with a patience counter.
- 6-B: histogram binning replaces exact split scans with bucket counts.
- 7-B: XGBoost's gain uses gradient + Hessian with L1/L2 regularization.
- 8-A: the learning rate shrinks each correction; too large overshoots.
- 9-B: in the lab early stopping stopped near ~76 trees with comparable accuracy.
- 10-B: HGB learns a default direction for missing values during training.

Practical answers: P1 on a smooth 1D signal, small trees (`max_leaf_nodes=4`) are
enough capacity, so the small-leaf cells usually win or tie, and the higher learning
rates reach that quality within the 300-stage budget; `max_leaf_nodes=31` adds
variance without benefit here. P2 early stopping typically
stops near a few hundred trees with equal-or-better test accuracy; it risks stopping
slightly early but protects against late-stage overfit. P3 stumps at lr=0.1 need all
400 stages and still trail the lab run on train MSE (less bias reduction per stage)
but overfit less; depth-2/lr=0.3 reduces bias faster.

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 , lr x leaves grid | 15 | 6-cell table, correct seed, sensible winner analysis |
| Practical 2 , early-stopping forensics | 15 | trees used + accuracy for both, clear trade-off note |
| Practical 3 , hand-rolled variant | 15 | correct modification, bias-vs-overfit explanation |
| Code quality | 15 | seed 42, comments, runs top-to-bottom, no leakage |
| **Total** | **100** | **pass >= 70** |
