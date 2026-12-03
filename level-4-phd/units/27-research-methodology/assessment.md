# Unit 27 — Assessment

## Knowledge quiz

Answer from the unit README and notebook. One correct option per question.

1. A good research question is:
   - A) Broad enough to cover any result you might get
   - B) Falsifiable and scoped: does X affect Y on Z under C
   - C) Guaranteed to produce a positive result
   - D) Phrased so it cannot be measured

2. Connected Papers is most useful for:
   - A) Running experiments
   - B) Seeing a visual map of related work around a seed paper
   - C) Storing datasets
   - D) Formatting citations automatically

3. Hypotheses should be stated:
   - A) After seeing the results, to match them
   - B) Before running experiments, with the analysis plan
   - C) Only in the final paper
   - D) Never, in exploratory work

4. A paired t-test across seeds is appropriate here because:
   - A) Seeds are independent samples from different populations
   - B) Each seed shares initialization and batch order across methods, so differences are paired
   - C) It avoids computing any variance
   - D) It replaces the need for seeds

5. With 3 comparisons and family-wise alpha 0.05, Bonferroni requires each test to satisfy:
   - A) p < 0.05
   - B) p < 0.025
   - C) p < 0.05/3
   - D) p < 0.005 regardless of the number of tests

6. An effect size (paired Cohen's d) is worth reporting because:
   - A) It replaces the p-value entirely
   - B) It communicates how large the difference is, especially when power is low
   - C) It is always larger than the p-value
   - D) It removes seed variance

7. "Absence of evidence is not evidence of absence" applies when:
   - A) The test is highly powered and p is significant
   - B) The test has low power (few seeds) and p is not significant
   - C) The effect size is huge
   - D) The correction is applied

8. Abstract-first writing means:
   - A) Writing the abstract last, like everyone else
   - B) The abstract contains question, method, key numbers, and caveat — and everything else supports it
   - C) Publishing only the abstract
   - D) Removing all numbers from the abstract

9. The reproducibility appendix of a paper should contain:
   - A) The full source code inline
   - B) Seeds, environment versions, protocol, and a way to rerun with one command
   - C) Only the dataset link
   - D) A statement that results cannot be reproduced

10. Which behavior violates research ethics?
   - A) Reporting both favorable and unfavorable conditions
   - B) Tuning hyperparameters directly on the test set and reporting it as test performance
   - C) Releasing code with pinned dependencies
   - D) Disclosing compute used

## Practical tasks

1. **Power study.** Extend the notebook to 5 seeds per optimizer and rerun the statistics; report
   which comparisons (if any) survive Bonferroni at 5 seeds versus 3.

2. **Review exercise.** Swap mini papers with another learner (or self-review after 48 hours) and
   write a 10-line review: 3 strengths, 3 weaknesses, 2 actionable fixes, 2 questions for the
   authors.

3. **Threats section.** Rewrite your mini paper's threats-to-validity section to include: seed
   count, dataset choice, untuned learning rates, and one additional threat you identify yourself,
   each with one sentence on how a future study would address it.

## Answer key

1. B — Falsifiability and scope make a question answerable.
2. B — Connected Papers builds a graph of related work around a seed paper.
3. B — Pre-registration of hypotheses and analysis prevents post-hoc bias.
4. B — Shared init/order per seed pairs the observations across methods.
5. C — Bonferroni splits alpha across the family: 0.05/3.
6. B — Effect sizes convey magnitude; p-values only detect presence.
7. B — Low power makes non-significance uninformative about equality.
8. B — The abstract carries the whole claim chain; the paper supports it.
9. B — Seeds, environment, protocol, one-command rerun.
10. B — Test-set tuning invalidates the reported metric and is unethical.

## Grading rubric

| Component | Points | Notes |
|---|---|---|
| Knowledge quiz (10 questions) | 40 | 4 points per correct answer |
| Practical 1 — 5-seed power study | 15 | Statistics rerun; 3-vs-5-seed comparison stated |
| Practical 2 — peer review | 15 | All 10 lines present; specific and actionable |
| Practical 3 — threats section | 15 | Four threats each paired with a mitigation |
| Code quality | 15 | Notebook reruns top to bottom; seeds fixed; stats code correct |
| **Total** | **100** | **Pass at 70** |
