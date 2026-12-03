# Unit 06 - Assessment

## Knowledge quiz

1. For independent events A and B, `P(A and B)` equals:
   - A) `P(A) + P(B)`
   - B) `P(A) P(B)`
   - C) `P(A | B)`
   - D) 0

2. Bayes' theorem states:
   - A) `P(H | E) = P(H) / P(E)`
   - B) `P(H | E) = P(E | H) P(H) / P(E)`
   - C) `P(H | E) = P(E | H)`
   - D) `P(H | E) = P(H) P(E)`

3. The mean of a binomial(n=10, p=0.5) distribution is:
   - A) 5
   - B) 0.5
   - C) 2.5
   - D) 10

4. For a Poisson(lambda) distribution, the variance is:
   - A) Less than the mean
   - B) 1
   - C) Greater than the mean
   - D) Equal to the mean

5. The Law of Large Numbers says the sample mean converges to:
   - A) 0
   - B) The population mean as n grows
   - C) Infinity
   - D) The sample median

6. The Central Limit Theorem says the (standardized) sampling distribution of the mean approaches:
   - A) A normal distribution
   - B) A uniform distribution
   - C) An exponential distribution
   - D) A chi-squared distribution

7. A 95% confidence interval means:
   - A) 95% of the data points lie inside it
   - B) About 95% of intervals constructed this way contain the true parameter
   - C) The parameter has a 95% prior probability of being inside
   - D) The estimate is unbiased

8. A p-value is:
   - A) The probability of data at least as extreme as observed, assuming H0 is true
   - B) The probability that H0 is true
   - C) The probability that H1 is true
   - D) The size of the effect

9. A Type I error is:
   - A) Failing to reject a false H0
   - B) Rejecting a true H0
   - C) Using alpha = 0.05
   - D) Low statistical power

10. Correlation does not imply causation because:
   - A) Correlation is always spurious
   - B) Causation requires r > 0.9
   - C) A hidden confounder (or reverse causality) can drive both variables
   - D) Correlation coefficients are bounded

## Practical tasks

**Task 1 - die simulation.** Simulate 100,000 fair-die rolls and estimate `P(>4)`. Expected output: approximately 1/3 within 0.01, printed alongside the theoretical value.

**Task 2 - bootstrap CI.** Draw 500 samples from an exponential distribution with scale 2 and build a 95% percentile bootstrap CI (10,000 resamples) for the median. Expected output: an interval around 1.39 that contains the true median `2 * ln(2)`.

**Task 3 - multiple testing preview.** Simulate 20 independent hypothesis tests where H0 is true (alpha = 0.05) and count experiments with at least one false positive. Expected output: about `1 - 0.95^20 ≈ 64%` of experiments show at least one false positive.

## Answer key

1. B - Independence multiplies probabilities.
2. B - That is the definition, with P(E) as the normalizing evidence.
3. A - Binomial mean is np = 10 x 0.5 = 5.
4. D - Poisson's variance equals its mean, lambda.
5. B - LLN: running averages converge to the true population mean.
6. A - CLT: standardized sample means converge to a normal distribution.
7. B - Frequentist CIs are about the long-run behavior of the procedure.
8. A - The p-value conditions on H0, not the reverse.
9. B - Type I is a false alarm; Type II is a miss.
10. C - Confounders and reverse causality create correlation without causation.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (seeded, vectorized simulations, clear prints) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
