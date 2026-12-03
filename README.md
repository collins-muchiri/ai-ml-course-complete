# AI & ML Course — Complete, Free, Four-Level Curriculum

**Repository description:** A comprehensive, four-level, Python-first AI and machine learning curriculum with 27 hands-on units and capstone projects covering classical ML, deep learning, neural networks, LLM engineering, MLOps, and research practice.

[![CI](https://github.com/collins-muchiri/ai-ml-course-complete/actions/workflows/ci.yml/badge.svg)](https://github.com/collins-muchiri/ai-ml-course-complete/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**From zero Python to research-grade AI. 27 units, 4 levels, 4 capstone projects — 100% free and open.**

This repository is a complete, self-paced AI/ML curriculum. Every unit pairs **theory** with a hands-on **notebook lab**, a **mini project**, an **assessment**, and **free video lessons**. No paid tools are required anywhere in the course — all compute runs on your laptop, Google Colab, or Kaggle Notebooks (both free).

---

## Who this is for

- Complete beginners who want a rigorous path into machine learning
- Developers who want to add ML/deep learning to their toolkit
- Practitioners preparing for production MLOps work
- Students and researchers who want to reproduce papers and run experiments properly

**Prerequisites:** none for Level 1 beyond curiosity. Comfortable typing and a stable internet connection are enough. High-school math is revisited inside Units 5–6.

---

## How this course relates to the Kamama Data Analysis Academy

This repository is the **Python-first AI/ML specialization** in the learning pathway. The [Kamama Data Analysis Academy](https://github.com/collins-muchiri/kamama-data-analysis-academy) develops broad analytical foundations across Python and R, including statistics, SQL, data preparation and research practice. This course extends those foundations into machine learning, deep learning, LLM engineering, deployment and MLOps. There is intentional reinforcement in the early units; the two repositories serve different learning goals rather than being duplicate copies.

**Target learner:** beginner-entry through advanced and research practice, delivered in four progressive levels. No prior ML experience is required to begin Level 1; Levels 2–4 assume the preceding units and progressively stronger Python, mathematics and software-engineering skills.

## The four levels

| Level | Folder | Units | Focus | Capstone |
|---|---|---|---|---|
| 1 — Beginner | [`level-1-beginner/`](level-1-beginner) | 01–08 | Python, NumPy, pandas, visualization, linear algebra, probability, core supervised learning, evaluation | House Prices regression |
| 2 — Intermediate | [`level-2-intermediate/`](level-2-intermediate) | 09–14 | Tree ensembles, gradient boosting, clustering/DR, feature engineering, tuning, time series | Ship an ML product (API + UI) |
| 3 — Advanced | [`level-3-advanced/`](level-3-advanced) | 15–22 | Neural nets from scratch, PyTorch, CNNs, NLP, transformers, fine-tuning, MLOps, testing/monitoring | Deploy a deep-learning app |
| 4 — PhD level | [`level-4-phd/`](level-4-phd) | 23–27 | Paper reproduction, self-supervised learning, generative models, LLM engineering, research methodology | Reproduce a published paper |

Estimated total: **~350 focused hours**. Most learners finish Level 1 in 4–6 weeks at 10 h/week.

---

## Navigation

Use the [course navigation index](NAVIGATION.md) for a compact stage-by-stage route through lessons, capstones, environment setup and progress tracking. The notebooks are named after their lesson folders, so the filename identifies the topic at a glance.

## Full unit index

### Level 1 — Beginner

| # | Unit | Est. time |
|---|---|---|
| 01 | [Python Foundations](level-1-beginner/units/01-python-foundations) | 8 h |
| 02 | [NumPy — Numerical Computing](level-1-beginner/units/02-numpy-numerical-computing) | 6 h |
| 03 | [pandas — Data Wrangling](level-1-beginner/units/03-pandas-data-wrangling) | 8 h |
| 04 | [Data Visualization](level-1-beginner/units/04-data-visualization) | 6 h |
| 05 | [Linear Algebra for ML](level-1-beginner/units/05-linear-algebra) | 8 h |
| 06 | [Probability & Statistics](level-1-beginner/units/06-probability-statistics) | 8 h |
| 07 | [Regression & Classification](level-1-beginner/units/07-regression-and-classification) | 10 h |
| 08 | [Model Evaluation](level-1-beginner/units/08-model-evaluation) | 6 h |

**Capstone I:** [House Prices — end-to-end regression](level-1-beginner/capstone-house-prices)

### Level 2 — Intermediate

| # | Unit | Est. time |
|---|---|---|
| 09 | [Decision Trees & Random Forests](level-2-intermediate/units/09-decision-trees-random-forests) | 8 h |
| 10 | [Gradient Boosting](level-2-intermediate/units/10-gradient-boosting) | 8 h |
| 11 | [Clustering & Dimensionality Reduction](level-2-intermediate/units/11-clustering-dimensionality-reduction) | 8 h |
| 12 | [Feature Engineering](level-2-intermediate/units/12-feature-engineering) | 8 h |
| 13 | [Hyperparameter Tuning](level-2-intermediate/units/13-hyperparameter-tuning) | 6 h |
| 14 | [Time Series Forecasting](level-2-intermediate/units/14-time-series-forecasting) | 10 h |

**Capstone II:** [Build and ship a complete ML product](level-2-intermediate/capstone-ml-product)

### Level 3 — Advanced

| # | Unit | Est. time |
|---|---|---|
| 15 | [Neural Networks from Scratch](level-3-advanced/units/15-neural-networks-from-scratch) | 12 h |
| 16 | [PyTorch Deep Learning](level-3-advanced/units/16-pytorch-deep-learning) | 12 h |
| 17 | [Convolutional Neural Networks](level-3-advanced/units/17-convolutional-neural-networks) | 12 h |
| 18 | [NLP & Embeddings](level-3-advanced/units/18-nlp-embeddings) | 12 h |
| 19 | [Transformers & Attention](level-3-advanced/units/19-transformers-attention) | 14 h |
| 20 | [Hugging Face Fine-tuning](level-3-advanced/units/20-huggingface-finetuning) | 12 h |
| 21 | [MLOps Pipelines](level-3-advanced/units/21-mlops-pipelines) | 14 h |
| 22 | [Model Testing & Monitoring](level-3-advanced/units/22-model-testing-monitoring) | 10 h |

**Capstone III:** [Deploy a deep-learning application](level-3-advanced/capstone-deploy-dl-app)

### Level 4 — PhD level

| # | Unit | Est. time |
|---|---|---|
| 23 | [Paper Reproduction Craft](level-4-phd/units/23-paper-reproduction) | 15 h |
| 24 | [Self-Supervised Learning](level-4-phd/units/24-self-supervised-learning) | 12 h |
| 25 | [Generative Models](level-4-phd/units/25-generative-models) | 15 h |
| 26 | [LLM Engineering](level-4-phd/units/26-llm-engineering) | 15 h |
| 27 | [Research Methodology](level-4-phd/units/27-research-methodology) | 12 h |

**Capstone IV:** [Reproduce a published paper end-to-end](level-4-phd/capstone-reproduce-paper)

---

## Repository structure

```text
ai-ml-course-complete/
├── README.md                        <- you are here
├── LICENSE
├── requirements.txt                 <- core deps (Levels 1-2)
├── requirements-dl.txt              <- DL & production deps (Unit 13 onward)
├── .github/workflows/ci.yml         <- lint + notebook smoke tests
├── .ci/notebook-smoke.txt           <- notebooks executed in CI
├── setup/
│   ├── setup_env.sh                 <- one-command environment setup
│   ├── verify_setup.py              <- dependency sanity check
│   └── run_notebook_smoke.py        <- CI helper
├── resources/
│   ├── DATASETS.md                  <- every free dataset used, with links
│   ├── TOOLS.md                     <- the free toolchain
│   ├── YOUTUBE_LIBRARY.md           <- curated free video lessons
│   └── RESEARCH_PAPERS.md           <- arXiv papers referenced
├── progress/PROGRESS_TRACKER.md     <- check off units as you go
├── CONTRIBUTING.md
├── level-1-beginner/ ... level-4-phd/
```

Each level folder contains `units/NN-topic/` (README, notebook, assessment, project) and a `capstone-*` folder.

---

## Quickstart

The default local environment supports Levels 1–2. Install the expanded deep-learning and production stack only when you reach Level 3. On Windows, run the setup script from Git Bash or WSL; alternatively create and activate the virtual environment in PowerShell using the PowerShell commands in [the navigation index](NAVIGATION.md).

```bash
git clone https://github.com/collins-muchiri/ai-ml-course-complete.git
cd ai-ml-course-complete

# Option A: local environment (Python 3.10+)
bash setup/setup_env.sh              # Levels 1-2
bash setup/setup_env.sh --full       # Levels 1-4 (adds PyTorch, transformers, MLOps tools)

# Option B: zero install — open any notebook in Google Colab or Kaggle
```

Verify everything:

```bash
source .venv/bin/activate
python setup/verify_setup.py
jupyter lab
```

Open the notebook for Unit 01, select the `Python 3 (ai-ml-course)` kernel, and start.

---

## How every unit works

Each unit folder contains exactly four things:

| File | What it is |
|---|---|
| `README.md` | Overview, theory summary, lab walkthrough, tools, video lessons, project brief |
| `lesson-named notebook` | The hands-on lab — run every cell top to bottom |
| `assessment.md` | Quiz + practical tasks + answer key and rubric |
| `project/README.md` | Mini-project spec you complete before moving on |

**Recommended loop:** read the README, watch 1–2 videos, run and finish the notebook, complete the mini project, pass the assessment, then update [`progress/PROGRESS_TRACKER.md`](progress/PROGRESS_TRACKER.md).

---

## Free compute options

| Option | GPU | Limits | Best for |
|---|---|---|---|
| Google Colab (free tier) | Yes (T4, variable) | Sessions expire; ~12 h/day | Levels 3–4 training runs |
| Kaggle Notebooks | Yes (T4/P100, 30 h/week) | 9 h per session | Same, plus dataset hosting |
| Local laptop | No | — | Levels 1–2, all notebook labs |
| HF Spaces (free tier) | No (CPU) | 2 vCPU | Hosting demo apps (Capstone III) |
| Streamlit Community Cloud | No | Resource limits | Hosting demo UIs (Capstone II) |

---

## Progress tracking

Open [`progress/PROGRESS_TRACKER.md`](progress/PROGRESS_TRACKER.md), copy it into your fork or notes, and tick boxes as you complete units. Level checklists act as gates: finish a level (units + capstone) before the next.

---

## Learning resources

Start with the [course navigation index](NAVIGATION.md) and progress through the four levels in sequence. Each unit includes its own lesson notes, notebook lab, assessment and mini-project. The references below are free companion materials for study, implementation and research.

### Course resource library

| Resource | Use it for |
|---|---|
| [Free toolchain](resources/TOOLS.md) | Local setup, free notebook/GPU environments, core libraries, hosting and notebook hygiene |
| [Dataset catalogue](resources/DATASETS.md) | Dataset sources, access methods and the units/capstones that use them |
| [Video lesson library](resources/YOUTUBE_LIBRARY.md) | Curated free walkthroughs mapped to the course topics |
| [Research paper library](resources/RESEARCH_PAPERS.md) | Open papers and reading sequence for deep learning, transformers, generative models and LLM engineering |
| [Progress tracker](progress/PROGRESS_TRACKER.md) | Record unit, assessment and capstone completion |

### Official technical documentation

- **Python and data work:** [Python tutorial](https://docs.python.org/3/tutorial/), [NumPy](https://numpy.org/doc/), [pandas](https://pandas.pydata.org/docs/), [SciPy](https://docs.scipy.org/doc/scipy/), [Matplotlib](https://matplotlib.org/stable/), [seaborn](https://seaborn.pydata.org/) and [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html).
- **Deep learning:** [PyTorch tutorials](https://pytorch.org/tutorials/) and [torchvision documentation](https://pytorch.org/vision/stable/index.html).
- **NLP and LLM engineering:** [Hugging Face Transformers](https://huggingface.co/docs/transformers/index), [Datasets](https://huggingface.co/docs/datasets/index) and [PEFT](https://huggingface.co/docs/peft/index).
- **Production and experiment tracking:** [MLflow documentation](https://mlflow.org/docs/latest/index.html), [FastAPI](https://fastapi.tiangolo.com/), [DVC](https://dvc.org/doc) and [GitHub Actions](https://docs.github.com/en/actions).

### Free learning and compute platforms

Use [Google Colab](https://colab.research.google.com/) or [Kaggle Notebooks](https://www.kaggle.com/code) when local hardware is limited. The free tiers and available accelerators can change; check their current limits before starting long training runs. The course can also be completed locally for the foundation and classical-ML units.

**Study rule:** watch a lesson, reproduce the method in the unit notebook, complete the assessment and mini-project, then document the result. Do not treat a completed video playlist as a substitute for working code or a validated capstone.

---

## FAQ

**Is this really free?** Yes. Every library is open source, every dataset is free to download, every video is on YouTube, and free compute tiers cover the whole course.

**Do I need a GPU?** Not for Levels 1–2. From Unit 15 onward, Colab/Kaggle free GPUs are recommended, but small models still train on CPU.

**Why no paid courses or certificates?** Because the goal is skill, not paperwork. Everything verifiable lives in this repo and in your own fork.

**How do I prove I finished?** Your fork holds your completed notebooks, projects, and capstones, plus the checked-off tracker. That portfolio is the proof.

---

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Fixes to broken links, clearer explanations, and new unit proposals are all welcome — CI will lint and smoke-test your changes.

## License

MIT — see [`LICENSE`](LICENSE).
