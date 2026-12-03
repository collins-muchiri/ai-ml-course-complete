# Unit 22 - Assessment

## Knowledge quiz

1. A data-contract test primarily protects:
   - A) Model accuracy
   - B) The training/serving pipeline from malformed inputs
   - C) The Git history
   - D) The user interface

2. "Renaming a column in production breaks training" is exactly what catches:
   - A) A behavior test
   - B) A schema/data test
   - C) Cross-validation
   - D) A KS test

3. An invariance test asserts that a semantically irrelevant change:
   - A) Improves accuracy
   - B) Does not change the prediction
   - C) Raises an exception
   - D) Retrains the model

4. Covariate drift is a shift in:
   - A) P(y|X)
   - B) P(X)
   - C) The loss function
   - D) The learning rate

5. Concept drift is a shift in:
   - A) P(X)
   - B) The number of features
   - C) P(y|X), the input-to-target relation
   - D) The batch size

6. The KS two-sample test compares:
   - A) Two model predictions
   - B) Two sample distributions to detect drift
   - C) Train vs test accuracy
   - D) GPU utilization

7. A common PSI alarm threshold is:
   - A) > 0.01
   - B) > 0.25
   - C) > 2.5
   - D) > 25

8. Best practice when sustained drift triggers an alert is to:
   - A) Auto-retrain immediately
   - B) Page a human to investigate before retraining
   - C) Delete the model
   - D) Ignore it for a quarter

9. A shadow deployment serves:
   - A) The new model's outputs to users
   - B) No user-facing outputs - the new model runs silently for comparison
   - C) Only the old model
   - D) Both models to random halves of users

10. Alert thresholds tuned to fire on any p-value below 0.05 will most likely cause:
    - A) Missed drift
    - B) Alert fatigue from false alarms
    - C) Faster training
    - D) Better accuracy

## Practical tasks

1. **Detector** - implement PSI from scratch; demonstrate its value on a
   no-shift pair (< 0.1) and a shifted pair (> 0.25) you construct.
2. **Behavior suite** - write one invariance test and one directional test
   for any sklearn classifier; both must pass.
3. **Alarm policy** - given a 30-window simulation, set (threshold, consecutive
   windows) so there are zero false alarms on the calm stream and detection
   within 5 windows on the shifted one. Report both numbers.

## Answer key

1. B - contracts guard the pipeline's inputs.
2. B - schema tests catch structural breakage.
3. B - invariance means irrelevant perturbations do not flip outputs.
4. B - covariate drift is about inputs only.
5. C - the relation moves, not (necessarily) the inputs.
6. B - it is a two-sample distribution comparison.
7. B - 0.25 is the widely used "action" threshold.
8. B - automatic retraining on drift can amplify problems; humans first.
9. B - that silent comparison is the definition of shadowing.
10. B - every window would fire; nobody trusts the pager anymore.

## Grading rubric

| Criterion | Points |
|---|---|
| Quiz (10 × 4) | 40 |
| Practical 1 - correct PSI with two demonstrations | 15 |
| Practical 2 - meaningful behavior tests that pass | 15 |
| Practical 3 - policy meets both constraints with evidence | 15 |
| Code quality | 15 |

**Pass: 70 / 100.**
