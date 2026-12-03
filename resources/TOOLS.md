# The Free Toolchain

Everything used in this course is free and open. Nothing requires a credit card.

## Compute

| Tool | What it gives you | Cost |
|---|---|---|
| [Google Colab](https://colab.research.google.com/) | Browser notebooks with free GPU (T4) sessions | Free tier |
| [Kaggle Notebooks](https://www.kaggle.com/code) | Browser notebooks, free GPU (30 h/week), dataset hosting | Free |
| Local JupyterLab | `pip install jupyterlab`, full control | Free (your hardware) |
| VS Code + Jupyter extension | Best local notebook editing experience | Free |

## Libraries

| Stage | Libraries |
|---|---|
| Data | numpy, pandas, scipy |
| Visualization | matplotlib, seaborn |
| Classical ML | scikit-learn, statsmodels |
| Gradient boosting | XGBoost, LightGBM, sklearn `HistGradientBoosting*` |
| Deep learning | PyTorch, torchvision |
| NLP / LLMs | transformers, datasets, tokenizers, sentence-transformers, PEFT |
| Tuning | optuna, sklearn `GridSearchCV`/`RandomizedSearchCV` |
| MLOps | MLflow (tracking), DVC (data/model versioning) |
| Serving | FastAPI, uvicorn, Streamlit, Gradio, HF Spaces |
| Vector search | FAISS (`faiss-cpu`) |
| Quality | pytest, ruff, GitHub Actions |

## Free hosting for your capstones

| Platform | Hosts | Notes |
|---|---|---|
| [HF Spaces](https://huggingface.co/spaces) | Gradio/Streamlit apps | Free CPU tier, public demos |
| [Streamlit Community Cloud](https://streamlit.io/cloud) | Streamlit apps | Free, deploys from GitHub |
| [GitHub Pages](https://pages.github.com/) | Static reports | Free; good for capstone write-ups |
| [GitHub Actions](https://github.com/features/actions) | CI/CD | Free for public repos |

## Version control & collaboration

- Git + GitHub (this repo)
- DVC for dataset/model versioning (Unit 21)
- MLflow local server for experiment tracking (Unit 21)

## Notebook hygiene (applies everywhere)

1. Restart kernel and run all cells before committing.
2. Clear large outputs; keep the notebook under a few MB.
3. Random seeds fixed (`np.random.seed`, `torch.manual_seed`).
4. No hardcoded absolute paths; use relative paths from the unit folder.
5. Say explicitly which cells need internet or GPU.
