# Capstone III - Deploy a Deep-Learning Application

**Level 3 capstone · Est. 25 h · Prerequisites: Units 15–22**

## Mission

Ship a real, public, free-hosted deep-learning demo - with tests, CI, and a
model card. Units 15–22 gave you the full stack: models (PyTorch, fine-tuned
transformers), serving (FastAPI/Gradio), quality (pytest), and operations
(tracking, drift, runbooks). This capstone compresses all of it into one
artifact anyone in the world can click and use. A public URL that works is
the strongest portfolio proof there is.

## What you will build

1. **Choose a model** - commit to one:
   - **Option A (recommended):** the fine-tuned sentiment classifier from
     Unit 20 (distilbert on SST-2 subset).
   - **Option B:** the digit CNN from Unit 17 (or a Fashion-MNIST CNN).
2. **Build a Gradio demo** - input textbox (or image upload), output label +
   confidence; clean title, examples included; runs on CPU in < 2 s per call.
3. **Deploy FREE on Hugging Face Spaces**
   - Docs: https://huggingface.co/docs/hub/spaces
   - Create a Space (Gradio SDK), push `app.py`, `requirements.txt`, and the
     model weights (or download the model at startup from the Hub).
   - Free tier is CPU-only: keep models small; verify the Space builds.
4. **Write the model card** - intended use, training data, metrics (include
   your TF-IDF baseline comparison from Unit 20 where applicable), limitations,
   bias notes, and how to reproduce. Template: any model page on
   https://huggingface.co/models.
5. **Test suite** - pytest covering: model loads, one known-positive and one
   known-negative input produce expected labels, batch inference does not
   crash, and one behavior test from Unit 22 (e.g., "great" scores above "okay").
6. **CI** - the repo badge must be green: `ruff` plus the pytest suite run on
   every push.

## Free hosting constraints

- HF Spaces free tier: 2 vCPU, no GPU, sleeps when idle.
- If the model is large, prefer Hub-hosted weights fetched at startup, or a
  smaller variant - the demo must boot within the free-tier limits.

## Deliverables

- Public Space URL (working demo) + public GitHub repo containing:
  - `app.py` (Gradio), `requirements.txt`, model assets or Hub reference
  - `tests/` pytest suite
  - `MODEL_CARD.md`
  - GitHub Actions CI (lint + tests) with a green badge
- `REPORT.md` - architecture sketch, metrics, latency on CPU, limitations.

## Rules

- Free hosting only (HF Spaces or Streamlit Community Cloud).
- The demo must work without any API keys.
- Every claim in the model card must be reproducible from the repo.

## Where this leads

This is the portfolio centerpiece for Level 3 and the natural springboard to
Capstone IV, where the same rigor applies to reproducing a published paper.
Log completion in [`progress/PROGRESS_TRACKER.md`](../../progress/PROGRESS_TRACKER.md).


## Production readiness assessment

Use the [Production Readiness Checklist](PRODUCTION_READINESS_CHECKLIST.md) as the acceptance criteria for the final submission. A deployed public demo is only one part of the evidence; the capstone must also demonstrate validation, tests, monitoring, rollback, responsible-use boundaries and reproducibility.
