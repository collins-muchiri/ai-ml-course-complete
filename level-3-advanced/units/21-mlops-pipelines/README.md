# Unit 21 — MLOps Pipelines

**Level 3 · Unit 21 · Est. 14 h · Prerequisites: Unit 20**

## Overview

Models in notebooks are science; models in production are engineering. This
unit installs the operational discipline that separates the two: experiment
tracking with MLflow (params, metrics, artifacts — locally, free), data and
model versioning concepts with DVC, reproducibility hygiene (seeds, pinned
environments, data snapshots), and the pipeline view of ML: data → training →
evaluation → serving → monitoring, looping. You will also study the CI that
runs on this very repository as a living example of automated quality gates.

## Learning objectives

By the end of this unit you can:

- Draw the full ML lifecycle loop and locate each tool in it.
- Track a scikit-learn experiment with MLflow: params, metrics, and an artifact.
- Query and compare MLflow runs programmatically and in the UI.
- Explain what DVC versioning adds over plain Git and when to reach for it.
- Apply a reproducibility checklist: seeds, pinned requirements, relative paths, data snapshots.
- Describe pipeline orchestration (DAG, triggers, retraining) at design level.
- Relate CI gates (lint, notebook smoke tests) to ML quality assurance.

## Theory

The ML lifecycle is a loop, not a line: **frame → data → features → train →
evaluate → deploy → monitor → back to data**. Each stage produces artifacts
that must be attributable or the loop is unmanageable.

**Experiment tracking.** An MLflow *run* records parameters (what you set),
metrics (what you measured), and artifacts (what you produced: plots, model
files, confusion matrices). With a local file store (`mlruns/`) everything
stays on disk — no server, no account. The discipline it enforces is the
point: if a result is not in a run, it did not happen.

**Versioning.** Git versions code well but chokes on data and model binaries.
DVC versions large files by storing lightweight `.dvc` pointer files in Git
while the content lives in a cache or remote. The pattern: `dvc add data/train.csv`
commit the pointer, `dvc push` to sync storage.

**Reproducibility.** Minimum checklist: fix all seeds (numpy, random, torch,
scikit `random_state`), pin dependencies (`pip freeze > requirements.lock`),
use relative paths, record dataset version alongside the run, and make the
pipeline runnable with one command.

**Orchestration.** Production pipelines are DAGs of steps (ingest, validate,
featurize, train, evaluate) triggered by schedule or data change. Tools
differ, the concepts do not: idempotent steps, cached inputs, failure
isolation.

**CI for ML.** This repository's `.github/workflows/ci.yml` lints Python and
executes the smoke-listed notebooks on every push. The same gates scale up:
lint, unit tests, data contract tests, and notebook execution are the
cheapest way to catch rot before it ships.

## Lab walkthrough

The notebook takes ~15 minutes on CPU:

1. **Track a real experiment** — train two Ridge variants on California
   Housing; log hyperparameters, RMSE, and a residual-plot artifact with
   `mlflow` (guarded: if MLflow is missing, the cell prints setup instructions).
2. **Query runs** — use `MlflowClient` to list runs and pick the best by metric.
3. **Reproducibility drill** — set seeds, run twice, confirm identical metrics.
4. **DVC walkthrough (text)** — step-by-step commands for `dvc init`, `dvc add`,
   and what the generated pointer files mean. Not executed; DVC needs no
   remote to demonstrate.
5. **This repo's CI** — read `.github/workflows/ci.yml` and
   `.ci/notebook-smoke.txt` and explain each gate in a markdown cell.

## Tools

| Tool | Why it is used here |
|---|---|
| MLflow | Local, free experiment tracking; the de-facto standard |
| DVC | Data/model versioning that complements Git |
| scikit-learn | The experiment subject |
| GitHub Actions | CI example already wired into this repository |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| MLOps Zoomcamp (free course, 9 modules) | DataTalks.Club | https://github.com/DataTalksClub/mlops-zoomcamp (playlist linked in the repo) |
| Full Stack Deep Learning lectures | FSDL | https://fullstackdeeplearning.com/course/ |
| MLflow deep dive | Channel: DataTalks.Club — search: "MLflow crash course" | search phrase |

## Exercises

1. **Third run, ranked** — Log a third Ridge run (a new alpha) to the lab's California Housing experiment with a tag such as `variant=alpha-10`, then use `MlflowClient` to list all runs, sort by RMSE, and print the best run's params, metrics, and artifact URI. Confirm the programmatic ranking matches a manual read of the logged metrics.
2. **Sabotage the reproducibility drill** — Rerun the stage-3 drill with one seed deliberately removed (for example `random_state` on the train/test split), run twice, and show the RMSEs diverge. Restore the full checklist — seeds, pinned requirements, relative paths — assert identical metrics across two runs, and record the one-line lesson in a markdown cell.
3. **One-command pipeline** — Wrap the lab's train, log, and query steps into a single script that runs end to end with one command and a fixed seed, writing to the local `mlruns/` store. Map each step to a lifecycle stage (data -> train -> evaluate -> monitor) and say which stage you would re-trigger on a data change in production.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Retrofit MLOps discipline onto a model you built in Level 2: wrap training in
a single command, log every run to MLflow, and produce a reproducibility
report. Full spec: [`project/README.md`](project/README.md).

## Assessment

Quiz + practical tasks + rubric: [`assessment.md`](assessment.md).

## Files in this unit

- [README.md](README.md)
- [21-mlops-pipelines.ipynb](21-mlops-pipelines.ipynb)
- [assessment.md](assessment.md)
- [project/README.md](project/README.md)

## Further reading

- MLflow docs: https://mlflow.org/docs/latest/
- DVC docs: https://dvc.org/doc
- MLOps Zoomcamp: https://github.com/DataTalksClub/mlops-zoomcamp
- scikit-learn user guide (experiment subject): https://scikit-learn.org/stable/user_guide.html
