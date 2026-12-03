# Unit 06 — Probability & Statistics

**Level 1 · Unit 06 · Est. 8 h · Prerequisites: Unit 05**

## Overview

Machine learning is applied statistics under uncertainty: every metric, every confidence claim, and every "significant improvement" is a probability statement. This unit builds the probability rules and conditional thinking behind Bayes' theorem, introduces the workhorse distributions, and then makes the two most important theorems concrete through simulation — the Law of Large Numbers and the Central Limit Theorem. You finish with the tools of honest inference: bootstrap confidence intervals, hypothesis testing with p-values and error types, and the discipline of separating correlation from causation.

## Learning objectives

- Apply addition, multiplication, and conditional probability rules to concrete events
- Compute posterior probabilities with Bayes' theorem and explain base-rate effects
- Compare uniform, binomial, normal, and Poisson distributions by their means and variances
- Explain the Law of Large Numbers and the Central Limit Theorem (including the 1/sqrt(n) shrinkage)
- Build bootstrap confidence intervals for a statistic such as the median
- Run a two-sample t-test and interpret p-values, Type I, and Type II errors
- Recognize confounding and explain why correlation does not imply causation

## Theory

Probability rules: for events A and B, `P(A or B) = P(A) + P(B) - P(A and B)`; for independent events `P(A and B) = P(A) P(B)`; and conditional probability is `P(A | B) = P(A and B) / P(B)`. Bayes' theorem flips conditioning:

```text
P(H | E) = P(E | H) P(H) / P(E)
```

which turns "test accuracy" into the question that matters, "probability of disease given a positive" — and shows why rare conditions yield many false positives.

Key distributions: uniform(a, b) has mean (a+b)/2 and variance (b-a)^2/12; binomial(n, p) counts successes with mean np and variance np(1-p); normal(mu, sigma) is fully described by two parameters; Poisson(lambda) models rare event counts with variance equal to the mean. Expectation `E[X]` is the long-run average and `Var[X] = E[(X - E[X])^2]` the spread.

The LLN says a running sample mean converges to the true mean; the CLT says sample means become approximately normal with standard deviation `sigma / sqrt(n)` no matter the source distribution — the reason the normal distribution is everywhere. Confidence intervals report estimate plus uncertainty; a 95% CI means about 95% of intervals built this way contain the true parameter. Hypothesis testing sets H0 (no effect) and alpha (false-positive budget); the p-value is `P(data at least this extreme | H0 true)`, and it is not the probability that H0 is true. Type I error rejects a true H0; Type II misses a real effect. Finally, a hidden common cause can make two unrelated series correlate — always ask what drives both.

## Lab walkthrough

1. **Probability rules** — simulate 100,000 die rolls, verify the addition rule and conditional probability empirically.
2. **Bayes** — compute the positive predictive value of the classic medical test exactly, then cross-check with a 1,000,000-person simulation.
3. **Distributions** — draw large samples from uniform, binomial, normal, and Poisson and compare empirical means/variances against theory.
4. **LLN and CLT** — watch the running proportion of heads converge, then compute standardized sample means of uniform draws for n = 2, 10, 100 and watch the skew melt away.
5. **Bootstrap CI** — percentile bootstrap for the median of an exponential sample; check whether the interval covers the true median `scale * ln(2)`.
6. **Hypothesis testing** — Welch t-test on two synthetic groups, plus the ice-cream/drownings confounder demo.
7. **Wrap-up** — connect simulations to the theorems they demonstrate.

## Tools

| Tool | Why it is used here |
| --- | --- |
| numpy Generator | Fast, seeded simulations (rolls, flips, draws, bootstrap) |
| scipy.stats | t-tests and skewness for the CLT check |
| Jupyter Notebook | Iterative simulation with printed outputs |
| None of the above need internet | The whole lab runs offline |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Bayes theorem | 3Blue1Brown | https://www.youtube.com/watch?v=HZGCoVF3YvM |
| p-values | StatQuest | https://www.youtube.com/watch?v=vemZtEM63GY |
| Confidence intervals | StatQuest | https://www.youtube.com/watch?v=TqOeMYtOc1w |
| Maximum likelihood | StatQuest | https://www.youtube.com/watch?v=XepXtl9YKwc |

## Exercises

1. **Bayes with new numbers** — Re-run the medical-test analysis with sensitivity 0.90, specificity 0.95, and prevalence 0.5%: compute the positive predictive value exactly with Bayes' theorem, then confirm it with the 1,000,000-person simulation from the lab. Write two sentences on why the PPV collapses as the condition gets rarer.
2. **Bootstrap the mean vs the median** — For an exponential sample of 200 draws, build 95% percentile bootstrap intervals for both the mean and the median with B = 2,000 resamples, and check the median interval against the true value `scale * ln(2)` from the lab. Re-run with B = 10,000 and report how much the endpoints move.
3. **CLT from a skewed source** — Repeat the standardized-sample-mean experiment with exponential draws instead of uniform, for n = 2, 10, 100, and 1,000, tracking skewness at each size. State the smallest n at which the means look plausibly normal and connect the observed `sigma / sqrt(n)` shrinkage to the CLT statement.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Simulate to understand**: answer two questions by simulation — how large must n be before sample means look normal, and what false-positive rate emerges from testing 20 independent hypotheses at alpha = 0.05 — then write up your conclusions. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [06-probability-statistics.ipynb](06-probability-statistics.ipynb) — offline simulation lab (prints only, no plots)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Simulate-to-understand specification

## Further reading

- NumPy random Generator reference: https://numpy.org/doc/stable/reference/random/generator.html
- Python statistics module: https://docs.python.org/3/library/statistics.html
- statsmodels documentation (inference toolkit): https://www.statsmodels.org/stable/index.html
- pandas documentation (grouped statistics): https://pandas.pydata.org/docs/
