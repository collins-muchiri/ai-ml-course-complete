# Unit 23 — Assessment

## Knowledge quiz

Answer from the unit README and notebook. One correct option per question.

1. In the three-pass reading method, what is the primary goal of pass 1?
   - A) Re-derive every equation in the paper
   - B) Decide whether the paper is relevant, in 5–10 minutes, using abstract and figures
   - C) Run the released code end to end
   - D) Write the claims-extraction table

2. Which of the following makes a claim testable in a reproduction?
   - A) It appears in the abstract
   - B) It is stated by a famous author
   - C) It names a metric, a dataset, and a comparison to measure it against
   - D) It has a mathematical proof

3. Reproduction Tier 2 ("verify trends") means:
   - A) Reproducing the exact headline numbers to two decimal places
   - B) Confirming the direction/shape of the paper's result without matching exact magnitudes
   - C) Applying the method to a brand-new dataset
   - D) Running the paper's code with its original settings unchanged

4. You have a laptop CPU and the paper trained on 8 GPUs for two weeks. The best move is:
   - A) Give up entirely
   - B) Down-tier to a trend-level reproduction on a smaller proxy dataset, and state that tier in writing
   - C) Reproduce only the smallest table and claim full success
   - D) Quietly switch to a different paper and keep the original title in your report

5. Why seed data order, initialization, and sampling separately?
   - A) Python forbids reusing one seed
   - B) So that a documented change to one source of randomness does not silently alter the others, and results are attributable
   - C) To make runs faster
   - D) Because libraries ignore seeds otherwise

6. In a paired experiment (as in the lab), every optimizer shares:
   - A) The same learning rate
   - B) The same initialization and the same batch order
   - C) The same number of parameters but different data
   - D) The same loss function only

7. An ablation is best described as:
   - A) Training longer than the paper did
   - B) Removing or disabling one component and measuring the performance delta
   - C) Testing on a larger dataset
   - D) Averaging results over many seeds

8. Which of these is the honest way to handle a failed reproduction?
   - A) Delete the log entries that look bad
   - B) Report only the metrics that matched
   - C) Keep dated log entries (hypothesis -> setup -> result -> deviation) and discuss probable causes
   - D) Claim the paper was wrong without any documented attempt

9. Which is NOT a red flag when choosing a paper to reproduce?
   - A) Released code with pinned requirements
   - B) Results reported only at extreme scale
   - C) "Code coming soon" with no hyperparameter table
   - D) A private dataset nobody else can access

10. The reproduction log's four-part entry format is:
    - A) Title -> abstract -> conclusion -> references
    - B) Hypothesis -> setup -> result -> deviation
    - C) Claim -> proof -> experiment -> citation
    - D) Goal -> code -> plot -> tweet

## Practical tasks

1. **Claims table.** Pick any paper from the approved arXiv list and extract 5 claims into a table
   (claim | where stated | metric | expected direction | tolerance). Mark at least one claim
   "not testable" with a one-line reason.

2. **Mini reproduction.** Rerun the Unit 23 notebook end to end, then change exactly one control —
   the SGD learning rate to 0.05 — rerun, and add a dated log entry documenting the deviation and
   its effect on the C1–C3 claims check.

3. **Feasibility memo.** Write a 10-line memo estimating the GPU-hours needed to reproduce the
   headline result of your chosen paper at Tier 1 vs Tier 2, naming the dataset, metric, and the
   single biggest blocker for each tier.

## Answer key

1. B — Pass 1 is a fast relevance filter built on title, abstract, figures, and conclusion.
2. C — Without a named metric, dataset, and comparison there is nothing to measure.
3. B — Tier 2 confirms direction/shape of trends rather than exact numbers.
4. B — Honest down-tiering with a stated tier keeps the work valid; C and D involve misleading claims.
5. B — Separate seeds keep randomness sources independent and changes attributable.
6. B — Sharing init and batch order is what makes runs comparable and the later t-test paired.
7. B — Ablations isolate the contribution of a single component by removing it.
8. C — Documented deviations and causes are the scientific record; hiding results is misconduct.
9. A — Released, pinned code is a positive signal, not a red flag.
10. B — Hypothesis -> setup -> result -> deviation is the log format used in this unit and Capstone IV.

## Grading rubric

| Component | Points | Notes |
|---|---|---|
| Knowledge quiz (10 questions) | 40 | 4 points per correct answer |
| Practical 1 — claims table | 15 | All 5 claims present with metric + tolerance; "not testable" justified |
| Practical 2 — rerun + deviation log entry | 15 | Exactly one variable changed; dated entry explains the effect |
| Practical 3 — feasibility memo | 15 | Both tiers estimated with dataset, metric, and named blocker |
| Code quality | 15 | Notebook reruns top to bottom; seeds fixed; changes documented in comments/log |
| **Total** | **100** | **Pass at 70** |
