# Unit 21 Project , Trained, tracked, reproducible

## Goal

Take any tabular model you built during Level 2 and retrofit full MLOps
discipline: one-command training, MLflow tracking for every run, and a
reproducibility report a stranger could follow. This is the smallest unit of
"ML engineering" , the same shape as a production retraining job.

## Dataset

Any free tabular dataset you already used in Level 2 (e.g., California
Housing via `sklearn.datasets.fetch_california_housing`, or seaborn's
`penguins`). No new data hunting needed , the project is about process, not
novel data.

## Requirements

- [ ] A `train.py` (or `train.ipynb` ending in a single entry function) that trains with fixed seeds and accepts the model choice + one hyperparameter via CLI/variable
- [ ] Every run logs params, ≥ 2 metrics, and 1 artifact to local MLflow (`mlruns/`, not committed)
- [ ] A `requirements.lock` produced with `pip freeze` and committed
- [ ] Two runs differing in exactly one hyperparameter, both tracked
- [ ] A query script/cell that prints the best run by chosen metric
- [ ] `REPRODUCIBILITY.md` with: seeds used, data version note, env pins, and the exact one-command run line
- [ ] Nothing large committed (`.gitignore` already covers `mlruns/` and data)

## Deliverables

- `train.py` + `query_runs.py` (or notebook equivalent)
- `requirements.lock`
- `REPRODUCIBILITY.md`

## Rubric

| Criterion | Points |
|---|---|
| One-command, seeded training script | 20 |
| MLflow tracking complete (params/metrics/artifact) | 25 |
| Two-run controlled comparison + best-run query | 20 |
| Reproducibility report completeness | 20 |
| Repo hygiene (no data/mlruns committed, clean structure) | 15 |

**Total: 100. Pass: 70.**
