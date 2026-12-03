# Capstone II — Ship a Complete ML Product

**Level 2 capstone · Est. 25 h · Prerequisites: Units 09-14**

## Mission

Train a strong tabular model, then wrap it in a real product: a FastAPI service, a
Streamlit UI that talks to it, and tracked experiments. Units 09-14 gave you the
modeling toolkit (ensembles, boosting, feature engineering, tuning discipline); this
capstone forces the practitioner's leap — a model nobody can call is not a product.
By the end you will have a repository that trains, serves, tests, and (optionally)
deploys a complete ML feature, the same shape as a first week on an ML team.

## What you will build

1. **Choose a dataset** — pick one and commit to it:
   - Titanic: https://www.kaggle.com/competitions/titanic (free account required)
   - MovieLens 100k: https://grouplens.org/datasets/movielens/100k/
   - Or your own tabular dataset of at least a few thousand rows with mixed types.
2. **Model with a pipeline** — feature engineering (Unit 12) into an ensemble
   (Units 09-10), tuned with your Unit 13 discipline; serialize the fitted pipeline
   with `joblib`.
3. **FastAPI app** — `/predict` endpoint accepting one or many rows via pydantic
   request/response models (fields, types, bounds), `/health` endpoint returning
   model metadata; the app loads the joblib artifact at startup and validates every
   input before it touches the model.
4. **Streamlit UI** — a small form for feature input that calls the running API and
   displays the prediction plus the model's metadata; handle API errors gracefully.
5. **MLflow tracking** (optional but recommended) — log each training run's params,
   metrics, and the saved artifact so any reported score can be traced to a run.
6. **pytest tests for the API** — happy-path prediction, validation error (bad input
   returns 422, not 500), and health check; tests must run without the training data.
7. **Optional free deployment** — Streamlit Community Cloud or Hugging Face Spaces;
   a public URL is a bonus, not a requirement.

## Repository layout you should produce

```text
your-capstone-repo/
├── README.md                  <- setup, run instructions, design decisions
├── requirements.txt           <- pinned dependencies
├── data/
│   └── .gitkeep               <- raw data lives here locally, never committed
├── model/
│   ├── train.py               <- builds features, trains, saves pipeline + metrics
│   └── artifacts/
│       ├── pipeline.joblib    <- the fitted sklearn Pipeline (produced by train.py)
│       └── metrics.json
├── app/
│   ├── main.py                <- FastAPI app: /predict, /health
│   ├── schemas.py             <- pydantic request/response models
│   └── ui.py                  <- Streamlit UI calling the API
├── tests/
│   └── test_api.py            <- pytest: health, happy path, validation error
└── mlruns/                    <- MLflow tracking output (optional)
```

## Deliverables

- The repository above, running locally from a clean clone with two commands
  (train + serve).
- `model/train.py` printing and saving final CV metrics with the tuning protocol
  documented (search space, budget, seed).
- A working `/predict` round trip demonstrated by the Streamlit UI and by pytest.
- A README that a stranger can follow: environment setup, training, serving, UI,
  tests, and (if done) the deployed URL.
- A short `DECISIONS.md` or README section: dataset choice, 3-5 design decisions
  (encodings, model choice, thresholds), and known limitations.

## Rules

- `random_state` / `np.random.seed` pinned (42) everywhere; a retrain reproduces the
  same metrics within trivial variance.
- No raw data committed to git; commit code, small synthetic fixtures for tests are fine.
- The API must validate input with pydantic (types, ranges) and never trust the client.
- Tests must pass with `pytest` on a clean clone; tests may not depend on the raw
  dataset (use a tiny fixture or a synthetic row).
- The served artifact must be the exact pipeline that produced the reported metrics.
- Report the untouched-test score separately from CV scores, per Unit 13.

## Where this leads

Capstone II is the bridge from notebook ML to the Level 3 MLOps units (21-22), where
these same pieces gain CI/CD, containerization, monitoring, and automated retraining.
If you can explain every file in your repository and reproduce your headline metric
from scratch, you are ready for Level 3.
