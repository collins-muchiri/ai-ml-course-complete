# Unit 06 Project — Simulate to Understand

## Goal

Use simulation — not formulas — to answer two questions that every working data scientist eventually faces: how large must a sample be before the Central Limit Theorem makes sample means look normal, and how often does a batch of hypothesis tests produce false alarms? You will design the experiments, run them with a seeded generator, and defend your conclusions in writing.

## Dataset

Self-generated simulation data with `np.random.default_rng(42)` — skewed and uniform source populations, plus synthetic H0-true test statistics. No downloads, fully offline.

## Requirements

- [ ] Experiment 1 (CLT): pick at least one strongly skewed population (e.g., exponential) and one uniform population; for n in {1, 2, 5, 10, 30, 100} draw at least 10,000 sample means each and record their skewness and a normality statistic
- [ ] Report the smallest n at which the sample-mean distribution is visually and statistically close to normal for each population, and justify your threshold
- [ ] Experiment 2 (multiple testing): run 1,000 experiments of 20 independent hypothesis tests each, with H0 true for every test and alpha = 0.05; record the fraction of experiments with at least one "significant" result
- [ ] Compare the observed false-positive rate to the analytic `1 - 0.95^20` value and explain the gap or agreement
- [ ] Seed everything (`np.random.seed(42)` / `default_rng(42)`) so your numbers are reproducible
- [ ] Write a conclusions section (300+ words) answering: what should a team do when a paper reports that 1 of 20 tests was significant?

## Deliverables

- `simulate.ipynb` (or script) with both experiments, printed result tables, and the conclusions section
- A results table for experiment 1 (population, n, skewness, verdict) and one number for experiment 2 (observed FPR)
- One-paragraph answer to the 1-of-20 question in plain language

## Rubric

| Criterion | Points |
| --- | --- |
| Experiment 1 designed and executed correctly (populations, ns, sample sizes) | 30 |
| Experiment 2 correct multiple-testing simulation | 20 |
| Conclusions match the evidence (thresholds justified, FPR compared to theory) | 25 |
| Write-up clarity and honest caveats | 15 |
| Code quality (seeded, vectorized, readable) | 10 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
