# Unit 22 Project , Drift alarm

## Goal

Package your Unit 22 detectors into a reusable module with a test suite, run
it against calm and drifted streams, and write the operations runbook a
team would follow when the alarm fires at 3 a.m.

## Dataset

Synthetic streams you generate in code (numpy/pandas). No downloads , the
deliverable is the module, the tests, and the runbook.

## Requirements

- [ ] `drift.py` exposing `ks_drift(ref, recent, features)` and `psi(ref, recent, bins)` with docstrings
- [ ] `test_drift.py` with pytest tests: PSI rises monotonically with injected shift magnitude; KS flags the shifted feature only; both detectors return numeric, finite values on empty-safe inputs
- [ ] A demo notebook/script running both detectors over a 30-window calm stream and a shifted stream
- [ ] An alarm policy (threshold + consecutive-window rule) with measured false-alarm count = 0 on the calm stream
- [ ] `RUNBOOK.md`: what the alarm means, first 5 diagnostic steps, escalation criteria, and the rollback decision tree
- [ ] All seeds fixed; module imports cleanly

## Deliverables

- `drift.py`, `test_drift.py`, demo notebook or script
- `RUNBOOK.md`

## Rubric

| Criterion | Points |
|---|---|
| Detector implementation quality (correctness, docstrings) | 25 |
| Test suite passes and covers the required behaviors | 25 |
| Demo: calm stream (0 false alarms) + shifted stream (detected) | 20 |
| Runbook practicality (specific, ordered, actionable) | 20 |
| Code hygiene (seeds, structure, no dead code) | 10 |

**Total: 100. Pass: 70.**
