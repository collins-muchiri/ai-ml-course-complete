# Unit 13 , Assessment

## Knowledge quiz

Each question is worth 4 points (10 x 4 = 40).

**Q1. Validation overfitting happens because:**
- A. Validation sets are too small by definition
- B. Repeatedly selecting the best of many evaluations picks upward-random fluctuations
- C. Validation data must be shuffled differently
- D. Models memorize the validation set labels

**Q2. The core Bergstra & Bengio argument for random search over grid search is that:**
- A. Random search is always faster per trial
- B. Only a few hyperparameters matter per model, and random search covers them with more distinct values
- C. Grids cannot use log scales
- D. Random search needs no seed

**Q3. Optuna's TPE sampler chooses the next parameters by:**
- A. Pure uniform sampling
- B. Fitting distributions to good vs bad trials and sampling where good trials concentrate
- C. Gradient descent on the objective
- D. Exhaustive enumeration

**Q4. Hyperparameters spanning orders of magnitude (like learning rate) should be
sampled:**
- A. Uniformly on the raw scale
- B. On a log scale
- C. As integers
- D. Only via grid

**Q5. Optuna pruning is most valuable when:**
- A. Trials are cheap
- B. Trials are expensive and can report intermediate progress (e.g., per-iteration validation loss)
- C. The search space is categorical only
- D. You only run 2 trials

**Q6. `study.best_value` is:**
- A. An unbiased estimate of generalization performance
- B. The best cross-validated score among tried configurations , optimistic due to selection
- C. The test-set score
- D. The average of all trial scores

**Q7. Nested CV estimates:**
- A. The best single model's score
- B. The performance of the entire tuning procedure on new data
- C. Hyperparameter importance
- D. Nothing useful; it is redundant

**Q8. In the lab's nested sketch, the inner search runs on:**
- A. The full dataset including outer-test rows
- B. Only the outer-train part of each fold
- C. The test set
- D. Random subsets of the test set

**Q9. `optuna.importance.get_param_importances` tells you:**
- A. Which model to use
- B. Which hyperparameters influenced the objective most, so you can freeze the rest
- C. The optimal learning rate directly
- D. How many trials you ran

**Q10. The most honest way to report a tuned model is:**
- A. Quote `study.best_value` as final performance
- B. Report protocol + best CV score + separate untouched-test score
- C. Report the maximum test accuracy seen while tuning
- D. Report training accuracy

## Practical tasks

**P1. Space redesign (15 points).** Take the lab's random search. Replace the
learning-rate distribution with a uniform raw-scale range 0.01-0.3, run 10
iterations (`cv=3, random_state=42`), and compare best CV score against the lab's
log-scale run. Report both scores and explain in 2-3 sentences why log-sampling
helps parameters that span orders of magnitude.

**P2. Optuna with a categorical axis (15 points).** Add one new parameter to the
study's objective: `max_iter` via
`trial.suggest_categorical('max_iter', [60, 100])` , and rerun a 20-trial study
(`TPESampler(seed=42)`). Report best value/params and the importance ranking if
computable. Did adding the axis change the winner meaningfully?

**P3. Honest report card (15 points).** From the lab artifacts (search, study,
nested scores), fill in a small report table with rows: flat CV of the winner
(`search.best_score_`), Optuna `best_value`, nested CV mean +/- std, and untouched
test accuracy of the Optuna winner. Under each row, one line stating what that
number is allowed to claim. Rank the four by optimism.

## Answer key

Quiz: 1-B, 2-B, 3-B, 4-B, 5-B, 6-B, 7-B, 8-B, 9-B, 10-B.
- 1-B: selection over noisy evaluations inflates the apparent best score.
- 2-B: important dimensions get many sampled values; unimportant ones vary harmlessly.
- 3-B: TPE models l(x) and g(x) from good/bad trial groups and maximizes l/g.
- 4-B: log sampling gives equal coverage per order of magnitude.
- 5-B: pruning pays when intermediate signals exist and trials cost real compute.
- 6-B: best-of-N CV is selection-biased; the test set stays separate.
- 7-B: the outer loop scores a procedure that never saw outer-test data.
- 8-B: inner tuning must never touch outer-test rows.
- 9-B: importance ranking guides which knobs to freeze next time.
- 10-B: protocol transparency plus separated scores is the honest standard.

Practical answers: P1 the raw-uniform run wastes most samples near the top of the
range; best CV typically comes out a few tenths of a percent lower than log-sampled.
P2 with both `max_iter` values decent, TPE usually keeps the same leaf/regularization
winner; importance now splits across the extra axis , the point is the importance
table, not the exact winner. P3 optimism ranking, most to least: `search.best_score_`
and `study.best_value` (selection-biased, roughly tied), then nested CV mean (almost
unbiased for the procedure), then the untouched test score of one pre-declared winner
(no selection on test , but only valid because it was chosen without looking at test).

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 , space redesign | 15 | both runs reported, correct log-scale reasoning |
| Practical 2 , extra Optuna axis | 15 | 20 trials, seed 42, importance attempted |
| Practical 3 , honest report card | 15 | four rows, correct claims per row, correct optimism order |
| Code quality | 15 | seed 42, guarded importance call, runs top-to-bottom |
| **Total** | **100** | **pass >= 70** |
