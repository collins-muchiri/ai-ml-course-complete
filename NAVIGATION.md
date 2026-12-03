# Course navigation

This index is the shortest route through the 27-unit AI/ML curriculum. Work through the levels in sequence unless you already have the prerequisite knowledge and can demonstrate it in the unit assessments.

## Start here

1. Read the [main course guide](README.md), including prerequisites and the relationship to the [Kamama Data Analysis Academy](https://github.com/collins-muchiri/kamama-data-analysis-academy).
2. Set up Python 3.10+ with [`setup/setup_env.sh`](setup/setup_env.sh), `requirements.txt` and (for Levels 3–4) `requirements-dl.txt`.
3. Begin with [Unit 01 — Python Foundations](level-1-beginner/units/01-python-foundations/README.md) and its [lesson notebook](level-1-beginner/units/01-python-foundations/01-python-foundations.ipynb).
4. Complete the assessment and project for each unit before advancing; record progress in [`progress/PROGRESS_TRACKER.md`](progress/PROGRESS_TRACKER.md).

## Level map

| Level | Focus | Navigation |
|---|---|---|
| 1 — Beginner | Python, NumPy, pandas, visualization, maths, statistics, supervised ML and evaluation | [Units 01–08](level-1-beginner/) · [House Prices capstone](level-1-beginner/capstone-house-prices/) |
| 2 — Intermediate | Tree ensembles, boosting, clustering, feature engineering, tuning and time series | [Units 09–14](level-2-intermediate/) · [ML product capstone](level-2-intermediate/capstone-ml-product/) |
| 3 — Advanced | Neural networks, PyTorch, CNNs, NLP, transformers, fine-tuning, MLOps and monitoring | [Units 15–22](level-3-advanced/) · [Deep-learning app capstone](level-3-advanced/capstone-deploy-dl-app/) |
| 4 — Research | Paper reproduction, self-supervision, generative models, LLM engineering and research methodology | [Units 23–27](level-4-phd/) · [Paper reproduction capstone](level-4-phd/capstone-reproduce-paper/) |

## Environment and reproducibility

- Core setup: `bash setup/setup_env.sh`
- Full setup: `bash setup/setup_env.sh --full`
- Verify: `python setup/verify_setup.py`
- Launch: `jupyter lab`
- Smoke notebooks: `python setup/run_notebook_smoke.py`

On Windows PowerShell, activate an existing environment with `.\.venv\Scripts\Activate.ps1`. The bash setup script itself should be run through Git Bash or WSL. See the Quickstart and the scripts above for the supported package groups.
