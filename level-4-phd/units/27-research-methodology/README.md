# Unit 27 — Research Methodology

**Level 4 · Unit 27 · Est. 12 h · Prerequisites: Unit 26**

## Overview

Research is a discipline you can practice, not a talent you are born with. This unit turns the
craft questions of Units 23-26 into method: how to shape a research question, run a literature
review with free tools, design experiments with hypotheses and controls, apply the right
statistics (t-tests, multiple-comparison corrections, effect sizes, error bars), write papers that
reviewers respect, and operate as an open scientist. The lab runs a real mini study — 3 optimizers
x 3 seeds on a small NumPy MLP — with per-seed results, mean +/- std, paired t-tests, a Bonferroni
note, and a generated mini paper with threats to validity. The project is a 2-page research
proposal of your own.

## Learning objectives

After this unit you can:

- Convert a vague curiosity into a falsifiable research question.
- Run a literature review with Semantic Scholar and Connected Papers and map the state of the art.
- Design experiments with hypotheses, controls, ablations, and seed variance planned in advance.
- Apply paired t-tests, Bonferroni corrections, and effect sizes to your own results.
- State error bars honestly and explain what non-significance does and does not mean.
- Write abstract-first with figures that carry claims and a reproducibility appendix.
- Write a peer review, and respond to one (rebuttal) without conceding or stonewalling.
- Run your work as open science: reproducibility checklists, released code, negative results.

## Theory

- **From curiosity to research question.** A research question is falsifiable, scoped, and worth
  answering: "does X improve Y on Z under C?" Write it in one sentence; if you cannot, you are not
  ready to run experiments. The Unit 27 lab's question: does the optimizer change final test
  accuracy on this task?
- **Literature review workflow.** Semantic Scholar (https://www.semanticscholar.org/) for search,
  citation graphs, and TLDRs; Connected Papers (https://www.connectedpapers.com/) for the visual
  map of a field; Google Scholar for coverage. Track: what is established, what is contested, what
  is missing. The missing part is your entry point.
- **Experiment design.** State hypotheses before running. Plan controls (paired designs: shared
  init, shared batch order — as in Units 23/27), ablations (one component removed at a time), and
  seed count before the first run. Changing the design after seeing results is how bias enters.
- **Seed variance.** Deep learning results wobble. Report mean +/- std over seeds (ddof=1); a
  single-seed table is an anecdote. Where seeds are expensive, say so and treat conclusions as
  provisional.
- **t-tests.** The paired t-test compares within-seed differences and removes much run-to-run
  variance; with n seeds it has n-1 degrees of freedom — three seeds is df=2, genuinely low power.
- **Multiple comparisons.** Every extra pair tested inflates the chance of a false positive.
  Bonferroni is the blunt fix: require p < alpha / number_of_comparisons. State the family of
  comparisons before testing.
- **Effect sizes.** p-values answer "is there a difference"; effect sizes (e.g., paired Cohen's d)
  answer "how big is it". With tiny samples, report effect sizes even when p is not significant.
- **Error bars and honesty.** Error bars = std over seeds (state which). A non-significant result
  is absence of evidence, not evidence of absence — write that sentence when it applies.
- **Writing.** Abstract-first: one paragraph with question, method, key numbers, caveat. Figures
  and tables carry claims; every number in the abstract traces to a table. The reproducibility
  appendix (seeds, environment, one-command rerun) is what makes reviewers trust you.
- **Peer review and rebuttals.** A good review is specific, actionable, and separated into
  strengths/weaknesses; a good rebuttal concedes what is wrong, answers what is checkable, and
  promises artifacts. Reviewing others' work is also the fastest way to improve your own.
- **Open science.** Reproducibility checklists, released code and configs, and negative results
  published rather than buried. The Capstone IV deliverables (log, code, results, report) are a
  portable proof of this practice.
- **Research ethics.** Authorship reflects contribution; report both favorable and unfavorable
  conditions; never tune on the test set; disclose compute and data provenance; get consent for any
  human-subject data.

## Lab walkthrough

Open `27-research-methodology.ipynb` and run it top to bottom (NumPy + SciPy, offline, ~30 seconds on CPU):

1. **Design (cells 1–3).** The research question and two hypotheses (H1: Adam converges faster;
   H2: final accuracies indistinguishable) are stated before any run, with the 3x3 factor plan.
2. **Harness (cell 4).** The Unit 23 protocol rebuilt as a paired design: per-seed shared
   initialization, one shared batch order (RNG seed 7), dataset built once outside the loop.
3. **Run (cells 5–6).** The 3x3 grid executes and prints per-seed results — no means without the
   seeds visible — then the accuracy grid table.
4. **Statistics (cells 7–8).** Mean +/- std per optimizer; paired t-tests for three comparisons;
   Bonferroni alpha 0.05/3; paired Cohen's d per comparison; an explicit low-power reminder.
5. **Mini paper (cells 9–10).** A markdown mini paper is generated with the results injected —
   abstract, method, results table, threats to validity, reproducibility appendix — ready to save
   as `mini_paper.md`.
6. **Open science (cells 11–12).** A machine-readable config dump and the open-science checklist
   (seeds reported, paired design documented, variance reported, comparisons pre-stated,
   environment pinned, one-command rerun).

Typical outcome: no comparison survives Bonferroni (p around 0.4 with df=2) — and that is the
lesson: the design honestly reports that three seeds cannot resolve a ~0.3% difference, exactly
what the abstract claims it can and cannot resolve.

## Tools

- NumPy + SciPy (`scipy.stats.ttest_rel`) — the entire statistical toolkit for the lab.
- Semantic Scholar (https://www.semanticscholar.org/) and Connected Papers
  (https://www.connectedpapers.com/) for the literature workflow.
- Papers to study claims-and-evidence style: Scaling Laws https://arxiv.org/abs/2001.08361 ,
  Chinchilla https://arxiv.org/abs/2203.15556

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Stanford CS25: Transformers United — seminar talks that model how research is framed and defended | Stanford | https://web.stanford.edu/class/cs25/ |
| Stanford CS224n course page — lecture structure and readings as a model for study design | Stanford | https://web.stanford.edu/class/cs224n/ |
| Deep dive into LLMs like ChatGPT — how empirical claims about models are built and tested | Andrej Karpathy | https://www.youtube.com/watch?v=7xTGNNLPyMI |

## Exercises

1. **Ten-seed replication** — Re-run the 3x3 mini study with 10 seeds per optimizer instead of 3, preserving the paired design (shared initialization and shared batch order within each seed). Recompute mean +/- std, the paired t-tests, the Bonferroni-corrected alpha (0.05/3), and paired Cohen's d, then state whether any comparison now survives and what changed besides the p-values.
2. **Swap the endpoint metric** — Change the outcome from final test accuracy to epochs-to-0.90-train-accuracy, the convergence measure behind H1, and redo the full analysis on the same runs. Discuss whether H1 is easier to resolve on this metric, and what the metric's larger seed variance does to the power of a paired t-test with 3 seeds.
3. **Review your own mini paper** — Save the generated mini paper as `mini_paper.md` and write a 3-strengths / 3-weaknesses referee report on it, specific and actionable enough that you could act on every point. Then draft your own rebuttal: concede one weakness outright, answer one with a checkable artifact, and rewrite one abstract sentence so every number in it traces to the results table.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Complete `project/README.md` — **Research proposal**. Write a 2-page proposal: a falsifiable
question, related work (5+ free sources), an experiment plan with seeds and ablations, expected
results, and a risks section.

## Assessment

`assessment.md` holds a 10-question knowledge quiz (questions, review workflow, design, t-tests,
Bonferroni, effect sizes, writing, open science, ethics), three practical tasks, the answer key,
and the grading rubric (quiz 40, practicals 45, code quality 15; pass at 70).

## Files in this unit

- [README.md](README.md) — this file
- [27-research-methodology.ipynb](27-research-methodology.ipynb) — the 3x3 mini study with statistics and mini paper
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — Research proposal project spec

## Further reading

- Scaling Laws for Neural Language Models — claims and evidence at compute scale:
  https://arxiv.org/abs/2001.08361
- Training Compute-Optimal Large Language Models (Chinchilla) — a study design worth dissecting:
  https://arxiv.org/abs/2203.15556
- Adam: A Method for Stochastic Optimization — the paper behind the lab's optimizer comparison:
  https://arxiv.org/abs/1412.6980
- Semantic Scholar (free literature search): https://www.semanticscholar.org/
- Connected Papers (free tier): https://www.connectedpapers.com/
- MLOps Zoomcamp (engineering hygiene that supports reproducible research):
  https://github.com/DataTalksClub/mlops-zoomcamp
