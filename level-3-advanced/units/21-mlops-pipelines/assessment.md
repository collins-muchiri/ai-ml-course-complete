# Unit 21 - Assessment

## Knowledge quiz

1. In MLflow, an artifact is:
   - A) A hyperparameter you set
   - B) A metric over time
   - C) Any output file attached to a run (plot, model, confusion matrix)
   - D) The Git commit hash

2. The main reason DVC exists alongside Git is:
   - A) Git cannot store code
   - B) Git is inefficient for large binary data and models
   - C) DVC is faster for Python
   - D) Git lacks branches

3. Which is NOT part of a minimal reproducibility checklist?
   - A) Pinned dependencies
   - B) Fixed seeds
   - C) Recording dataset version with the run
   - D) Using the largest GPU available

4. A `.dvc` pointer file contains:
   - A) The full dataset
   - B) A hash/metadata reference to content in the DVC cache or remote
   - C) The model weights
   - D) A Dockerfile

5. In a production pipeline DAG, an *idempotent* step is one that:
   - A) Runs only once ever
   - B) Produces the same result when re-run with the same inputs
   - C) Never fails
   - D) Runs in parallel with all others

6. The notebook-smoke CI gate in this repo exists to:
   - A) Grade student notebooks
   - B) Catch notebooks that silently stop running top-to-bottom
   - C) Deploy models
   - D) Track experiments

7. MLflow's local file store writes runs to:
   - A) A cloud database
   - B) A local `mlruns/` directory
   - C) The Git history
   - D) RAM only

8. The most reproducible way to record the exact environment is:
   - A) Mention it in the README
   - B) `pip freeze` into a committed lock file
   - C) Screenshot of the terminal
   - D) Trust the latest versions

9. "Evaluate → deploy → monitor" differs from notebook workflow mainly because:
   - A) Metrics change meaning under real traffic; monitoring catches that
   - B) Notebooks cannot train models
   - C) Deployment deletes the training data
   - D) Monitoring replaces evaluation

10. Hyperparameters, metrics, and artifacts in one MLflow run let you:
   - A) Avoid cross-validation
   - B) Attribute every result to its exact configuration
   - C) Skip version control
   - D) Ship models to phones

## Practical tasks

1. **Run tracker** - Train any sklearn model on any built-in dataset; log ≥ 3
   params, ≥ 2 metrics, and 1 artifact to MLflow. Paste the run ID.
2. **Run comparison** - Create two runs differing in exactly one
   hyperparameter; use `MlflowClient` to print both metrics sorted best-first.
3. **Gate design** - Write (as text) the CI gates you would add for an ML repo
   beyond lint and smoke tests, with one sentence of justification each.

## Answer key

1. C - artifacts are files; params are A, metrics B.
2. B - that is DVC's core purpose.
3. D - hardware size is not reproducibility hygiene.
4. B - pointers reference cache/remote content.
5. B - idempotency enables safe retries and caching.
6. B - silent notebook rot is the classic failure; smoke tests catch it.
7. B - `mlruns/` under the working directory.
8. B - a lock file is the machine-readable source of truth.
9. A - production data drifts and behaves differently; monitoring exists for exactly this.
10. B - that attribution is the entire value proposition of tracking.

## Grading rubric

| Criterion | Points |
|---|---|
| Quiz (10 × 4) | 40 |
| Practical 1 - complete run with artifact | 15 |
| Practical 2 - correct comparison query | 15 |
| Practical 3 - gates plausible and justified | 15 |
| Code quality (seeds, structure, no dead code) | 15 |

**Pass: 70 / 100.**
