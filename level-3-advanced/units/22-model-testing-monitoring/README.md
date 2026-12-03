# Unit 22 — Model Testing & Monitoring

**Level 3 · Unit 22 · Est. 10 h · Prerequisites: Unit 21**

## Overview

Unit 21 made results attributable; this unit makes systems trustworthy.
You will build three layers of defense: data tests that catch bad inputs
before training, model behavior tests that catch wrong predictions before
serving, and drift detection that catches the world changing after
deployment. Everything runs offline with pytest and scipy — no dashboards,
no vendors, just the concepts that monitoring tools wrap.

## Learning objectives

By the end of this unit you can:

- Write data-contract tests: schema, types, ranges, null-rate thresholds.
- Write model behavior tests: invariance, directional expectation, minimum functionality.
- Structure a pytest suite for an ML component and run it in CI.
- Distinguish covariate drift from concept drift with examples.
- Implement a KS-test-based drift detector and a PSI scorer from scratch.
- Set alerting thresholds that balance false alarms against missed drift.
- Describe shadow deployment and rollback as safe rollout strategies.

## Theory

**Data tests.** A data contract is a promise: columns, dtypes, value ranges,
null-rate ceilings. Tests enforce it at ingest: fail fast and loudly. The
cheapest bugs to fix are the ones caught before training.

**Model behavior tests.** Beyond accuracy on a test set, models have expected
*behaviors*: an invariance test asserts paraphrasing a review does not flip
sentiment; a directional test asserts "terrible" scores worse than "fine";
minimum functionality checks obvious cases. These catch logic errors metrics
hide.

**Drift.** The world moves after deployment:
- *Covariate drift*: input distribution shifts (users age, a new region
  appears) while the P(y|X) relation may hold.
- *Concept drift*: the relation itself moves (a pandemic changes what
  "spend" predicts).

Detection via two-sample tests: the Kolmogorov–Smirnov test compares feature
distributions between a reference window and a recent window; PSI (Population
Stability Index) sums binned distribution shifts:

```
PSI = Σ (recent_pct_i − reference_pct_i) · ln(recent_pct_i / reference_pct_i)
```

PSI > 0.25 is a common alarm threshold; between 0.1 and 0.25 is "watch".

**Alerting.** Every detector has a false-alarm rate. Tune thresholds on
historically calm periods, alert on *sustained* drift (N consecutive windows),
and page a human — automated retraining on drift is usually a mistake.

**Safe rollout.** Shadow deployment runs the new model on live traffic
without serving its outputs, comparing quietly; rollback keeps the previous
model one command away. Treat models like code: staged, observable,
reversible.

## Lab walkthrough

The notebook is fully offline (~10 minutes):

1. **Synthetic production stream** — build a feature stream, then inject a
   mean shift to simulate drift.
2. **KS-test detector** — implement `ks_drift(reference, recent)` with
   `scipy.stats.ks_2samp`; report p-values per feature before and after injection.
3. **PSI detector** — implement PSI with quantile bins; verify it rises with shift size.
4. **pytest suite** — a data-contract test, an invariance test, and a minimum
   functionality test for a small sklearn model; run pytest from the notebook
   and show it passing.
5. **Alert simulation** — roll a 30-window stream; print "ALERT" when 3
   consecutive windows exceed threshold; count false alarms on a calm stream.

## Tools

| Tool | Why it is used here |
|---|---|
| pytest | The standard test harness; CI-integrated |
| scipy.stats | KS test implementation |
| numpy/pandas | Stream simulation and binning |
| scikit-learn | The model under test |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Full Stack Deep Learning lectures (testing & monitoring weeks) | FSDL | https://fullstackdeeplearning.com/course/ |
| MLOps Zoomcamp monitoring module | DataTalks.Club | https://github.com/DataTalksClub/mlops-zoomcamp |
| Testing ML systems talk | Channel: Full Stack Deep Learning — search: "Testing and monitoring machine learning" | search phrase |

## Exercises

1. **Add a directional test** — Extend the lab's pytest suite with a directional-expectation test: push the most influential feature of the small sklearn model toward its extremes and assert the prediction moves in the expected direction in each case. Include one near-boundary input, run pytest from the notebook, and show the whole suite passing.
2. **Bin-count sensitivity** — Re-run the PSI detector with 5, 10, and 20 quantile bins over the same reference and recent windows, printing PSI at each injected shift size. Identify the binning that first crosses the 0.25 alarm threshold at the smallest shift, and discuss how finer bins trade sensitivity against false-alarm rate.
3. **Tune the 3 a.m. alarm** — Extend the stage-5 simulation into a small grid: thresholds {0.1, 0.2, 0.25, 0.3} sustained for N in {1, 3, 5} consecutive windows, evaluated on both the calm and the drifted streams. Report false alarms and detection delay per cell, pick an operating point, and justify it against the page-a-human guidance from Theory.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Build a reusable drift-alarm module with tests, then write the operations
document a team would actually use at 3 a.m. Full spec:
[`project/README.md`](project/README.md).

## Assessment

Quiz + practical tasks + rubric: [`assessment.md`](assessment.md).

## Files in this unit

- [README.md](README.md)
- [22-model-testing-monitoring.ipynb](22-model-testing-monitoring.ipynb)
- [assessment.md](assessment.md)
- [project/README.md](project/README.md)

## Further reading

- pytest docs: https://docs.pytest.org/en/stable/
- scipy.stats KS test: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html
- MLOps Zoomcamp: https://github.com/DataTalksClub/mlops-zoomcamp
