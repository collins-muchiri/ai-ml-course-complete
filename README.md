# AI & ML Course - Complete, Free, Four-Level Curriculum

> **Interactive course website:** [Launch AI and Machine Learning Course ↗](https://collins-muchiri.github.io/ai-ml-course-complete/)


[![CI](https://github.com/collins-muchiri/ai-ml-course-complete/actions/workflows/ci.yml/badge.svg)](https://github.com/collins-muchiri/ai-ml-course-complete/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**From zero Python to research-grade AI. 27 units, 4 progressive levels, 4 capstone projects - free and open.**

This repository is a complete, self-paced AI/ML curriculum. Every unit pairs **theory** with a hands-on **notebook lab**, a **mini project**, an **assessment**, and **free video lessons**. No paid tools are required anywhere in the course - all compute runs on your laptop, Google Colab, or Kaggle Notebooks (both free).

---

## Decision-first unit notes

Use the [27 one-page decision-first notes](DECISION_FIRST_NOTES.md) before working through each unit's notebook and assessment. Every note opens with a course artefact, gives the plain-language decision path, names a common wrong intuition and provides an optional formalism lane. The same file defines how repeated cohort questions feed the next revision.

## Who this is for

- Complete beginners who want a rigorous path into machine learning
- Developers who want to add ML/deep learning to their toolkit
- Practitioners preparing for production MLOps work
- Students and researchers who want to reproduce papers and run experiments properly

**Prerequisites:** none for Level 1 beyond basic computer use. Units 05 and 06 review selected mathematics, but they are not a complete algebra or calculus course. Use the [math readiness guide](docs/MATH_READINESS.md) to identify topics to review before progressing.

---

## The four levels

| Level | Folder | Units | Focus | Capstone |
|---|---|---|---|---|
| 1 - Beginner | [`level-1-beginner/`](level-1-beginner) | 01–08 | Python, NumPy, pandas, visualization, linear algebra, probability, core supervised learning, evaluation | House Prices regression |
| 2 - Intermediate | [`level-2-intermediate/`](level-2-intermediate) | 09–14 | Tree ensembles, gradient boosting, clustering/DR, feature engineering, tuning, time series | Ship an ML product (API + UI) |
| 3 - Advanced | [`level-3-advanced/`](level-3-advanced) | 15–22 | Neural nets from scratch, PyTorch, CNNs, NLP, transformers, fine-tuning, MLOps, testing/monitoring | Deploy a deep-learning app |
| 4 - Research practice | [`level-4-phd/`](level-4-phd) | 23-27 | Paper reproduction, self-supervised learning, generative models, LLM engineering, research methodology | Reproduce a published paper |

The 27 unit estimates sum to **275 hours**. This is not a complete course total because capstone time is not separately estimated. See the [workload calculation](docs/WORKLOAD_ESTIMATE.md). At 10 hours per week, the unit estimates represent about 27.5 weeks before capstone work. Actual time depends on prior experience, compute access, troubleshooting, and assessment depth. Most learners should plan about six weeks for the 60 estimated Level 1 unit hours at 10 hours per week.

---

## Full unit index

### Level 1 - Beginner

| # | Unit | Est. time |
|---|---|---|
| 01 | [Python Foundations](level-1-beginner/units/01-python-foundations) | 8 h |
| 02 | [NumPy - Numerical Computing](level-1-beginner/units/02-numpy-numerical-computing) | 6 h |
| 03 | [pandas - Data Wrangling](level-1-beginner/units/03-pandas-data-wrangling) | 8 h |
| 04 | [Data Visualization](level-1-beginner/units/04-data-visualization) | 6 h |
| 05 | [Linear Algebra for ML](level-1-beginner/units/05-linear-algebra) | 8 h |
| 06 | [Probability & Statistics](level-1-beginner/units/06-probability-statistics) | 8 h |
| 07 | [Regression & Classification](level-1-beginner/units/07-regression-and-classification) | 10 h |
| 08 | [Model Evaluation](level-1-beginner/units/08-model-evaluation) | 6 h |

**Capstone I:** [House Prices - end-to-end regression](level-1-beginner/capstone-house-prices)

### Level 2 - Intermediate

| # | Unit | Est. time |
|---|---|---|
| 09 | [Decision Trees & Random Forests](level-2-intermediate/units/09-decision-trees-random-forests) | 8 h |
| 10 | [Gradient Boosting](level-2-intermediate/units/10-gradient-boosting) | 8 h |
| 11 | [Clustering & Dimensionality Reduction](level-2-intermediate/units/11-clustering-dimensionality-reduction) | 8 h |
| 12 | [Feature Engineering](level-2-intermediate/units/12-feature-engineering) | 8 h |
| 13 | [Hyperparameter Tuning](level-2-intermediate/units/13-hyperparameter-tuning) | 6 h |
| 14 | [Time Series Forecasting](level-2-intermediate/units/14-time-series-forecasting) | 10 h |

**Capstone II:** [Build and ship a complete ML product](level-2-intermediate/capstone-ml-product)

### Level 3 - Advanced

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

### Level 4 - Research practice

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

```bash
git clone https://github.com/collins-muchiri/ai-ml-course-complete.git
cd ai-ml-course-complete

# Option A: local environment (Python 3.10+)
bash setup/setup_env.sh              # Levels 1-2
bash setup/setup_env.sh --full       # Levels 1-4 (adds PyTorch, transformers, MLOps tools)

# Option B: zero install - open any notebook in Google Colab or Kaggle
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
| `notebook.ipynb` | The hands-on lab - run every cell top to bottom |
| `assessment.md` | Quiz + practical tasks + answer key and rubric |
| `project/README.md` | Mini-project spec you complete before moving on |

**Recommended loop:** read the README, watch 1–2 videos, run and finish the notebook, complete the mini project, pass the assessment, then update [`progress/PROGRESS_TRACKER.md`](progress/PROGRESS_TRACKER.md).

---

## Free compute options

| Option | GPU | Limits | Best for |
|---|---|---|---|
| Google Colab (free tier) | Yes (T4, variable) | Sessions expire; ~12 h/day | Levels 3–4 training runs |
| Kaggle Notebooks | Yes (T4/P100, 30 h/week) | 9 h per session | Same, plus dataset hosting |
| Local laptop | No | - | Levels 1–2, all notebook labs |
| HF Spaces (free tier) | No (CPU) | 2 vCPU | Hosting demo apps (Capstone III) |
| Streamlit Community Cloud | No | Resource limits | Hosting demo UIs (Capstone II) |

---

## Progress tracking

Open [`progress/PROGRESS_TRACKER.md`](progress/PROGRESS_TRACKER.md), copy it into your fork or notes, and tick boxes as you complete units. Level checklists act as gates: finish a level (units + capstone) before the next.

---

## Resources

- [`resources/DATASETS.md`](resources/DATASETS.md) - every dataset used in the course, all free
- [`resources/TOOLS.md`](resources/TOOLS.md) - the complete free toolchain
- [`resources/YOUTUBE_LIBRARY.md`](resources/YOUTUBE_LIBRARY.md) - curated video lessons per unit
- [`resources/RESEARCH_PAPERS.md`](resources/RESEARCH_PAPERS.md) - arXiv papers referenced from Unit 15 onward

---

## FAQ

**Is this really free?** Yes. Every library is open source, every dataset is free to download, every video is on YouTube, and free compute tiers cover the whole course.

**Do I need a GPU?** Not for Levels 1–2. From Unit 15 onward, Colab/Kaggle free GPUs are recommended, but small models still train on CPU.

**Why no paid courses or certificates?** Because the goal is skill, not paperwork. Everything verifiable lives in this repo and in your own fork.

**How do I prove I finished?** Your fork holds your completed notebooks, projects, and capstones, plus the checked-off tracker. That portfolio is the proof.

---

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Fixes to broken links, clearer explanations, and new unit proposals are all welcome - CI will lint and smoke-test your changes.

## License

MIT - see [`LICENSE`](LICENSE).

---

## Learner support and quality standards

- **[Mathematics readiness](docs/MATH_READINESS.md):** a self-check and bridge route for algebra, statistics, linear algebra and optimisation.
- **[Workload estimate](docs/WORKLOAD_ESTIMATE.md):** unit-hour arithmetic and the unestimated capstone work.
- **[Choose your learning pathway](LEARNING_PATHWAYS.md):** prerequisites, level selection, pacing, compute needs and completion evidence.
- **[Learning experience standard](docs/LEARNING_EXPERIENCE_STANDARD.md):** the expected sequence and quality criteria for every unit.

- **[Accessibility guide](docs/ACCESSIBILITY.md):** text alternatives, notebook access, compute constraints and manual review.
- **[Learner pilot protocol](docs/LEARNER_PILOT.md):** proposed learner testing, evidence collection and release criteria.
- **[Learner support](SUPPORT.md):** how to ask reproducible questions and participate in peer review.
- **[Contribute](CONTRIBUTING.md):** propose lesson corrections, tests and learning improvements.

The course separates static curriculum validation from notebook execution. The CI workflow checks the required structure of all 27 units and executes only the fast, offline notebooks listed in `.ci/notebook-smoke.txt`. Other notebooks remain subject to unit-specific or manual execution review, especially where downloads or GPU resources are required.

- **[Choose your Kamama course](docs/COURSE_ECOSYSTEM.md):** compare the three curricula and select an entry pathway.
- **[Portfolio evidence standard](docs/PORTFOLIO_EVIDENCE_STANDARD.md):** common expectations for provenance, implementation, reproducibility, evaluation and communication.


---

## Specialist pathway: Model Optimization, Inference & End-to-End Engineering

The four core levels are complemented by a nine-module specialist pathway for engineers who need to measure, optimise, deploy and operate production inference systems. It extends Units 16 and 19-22 without duplicating their foundations.

- [Specialist course guide](specializations/model-optimization-inference-engineering/README.md)
- [Five-perspective design review](specializations/model-optimization-inference-engineering/DESIGN_REVIEW.md)
- [Capstone specification](specializations/model-optimization-inference-engineering/CAPSTONE.md)
- [Assessment rubric](specializations/model-optimization-inference-engineering/ASSESSMENT_RUBRIC.md)
- [External resource catalog](specializations/model-optimization-inference-engineering/RESOURCE_CATALOG.md)
- [Specialist progress tracker](specializations/model-optimization-inference-engineering/PROGRESS_TRACKER.md)

The specialist modules cover performance measurement, inference execution paths, computation graphs and compilers, precision and quantisation, hardware-aware optimisation, LLM inference engines, API serving, Azure ML deployment, and production operations. The open-source core can be completed locally without a GPU or paid cloud account.
