# Capstone II - Grading Rubric

Total: 100 points. Pass mark: 70. The deployment row is bonus credit and can push a
score above 100 conceptually - cap the recorded total at 100.

| # | Criterion | Points | What earns full marks | What loses marks |
|---|---|---|---|---|
| 1 | Model quality | 20 | Beats a stated baseline with a tuned ensemble; CV protocol documented; untouched-test score reported separately | Random split leakage; tuned on test; no baseline comparison |
| 2 | Feature pipeline reproducibility | 15 | One sklearn Pipeline/ColumnTransformer from raw rows to prediction; saved via joblib; retrains cleanly with seed 42 | Manual preprocessing outside the pipeline; artifact/metrics mismatch; unreproducible run |
| 3 | API correctness & validation | 20 | `/predict` accepts single + batch rows via pydantic with type/range validation; `/health` reports model metadata; bad input returns 422 with a clear message; never 500 on user error | Unvalidated input; silent wrong-type coercion; endpoints that crash; served artifact not the trained one |
| 4 | UI usability | 15 | Streamlit form covers all model inputs, calls the API, shows prediction + metadata, handles API-down errors with a readable message | UI crashes without API; raw errors shown; inputs out of sync with schema |
| 5 | Tests | 15 | pytest covers health, happy-path predict, and validation failure; runs green on a clean clone without raw data | Tests require the raw dataset; only happy-path tested; failing or skipped tests |
| 6 | Experiment tracking | 10 | MLflow logs params, metrics, and artifact per run (or an equivalent documented tracking file set); reported score traceable to a run | Ad-hoc numbers with no traceable run |
| 7 | Deployment (bonus) | 5 | Public free-hosted demo (Streamlit Community Cloud or HF Spaces) with instructions in README | Link broken; only "works on my machine" |
| | **Total** | **100** | **Pass >= 70** | |
