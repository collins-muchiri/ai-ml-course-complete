# Unit 23 — Paper Reproduction Craft

**Level 4 · Unit 23 · Est. 15 h · Required prerequisite: Unit 20 · Recommended background: Units 21–22**

## Prerequisites

Unit 20 (Hugging Face fine-tuning) is the required technical prerequisite. Units 21 (MLOps pipelines) and 22 (model testing and monitoring) are recommended background for learners who want to extend the reproduction workflow into a production-quality research pipeline; they are not mandatory to complete this unit.

## Overview

Reproducing published results is the daily craft of research engineers — and the fastest way to
level up, because you inherit a finished idea and your job is to make it run, make it match, and
make it honest. This unit teaches the full workflow: three-pass reading, extracting testable
claims, choosing a reproduction tier, pinning environments and seeds, running controlled ablations,
and reporting negative results without spin. The lab reproduces a "mini classic" — the
Adam-vs-SGD comparison from the Adam paper (arXiv:1412.6980) — on a small NumPy MLP with fixed
seeds; the project applies the same workflow to a real arXiv paper of your choice. These are the
exact muscles Capstone IV (reproduce a published paper end-to-end) will exercise at full weight.

## Learning objectives

After this unit you can:

- Read a paper in three passes (scan, understand, re-derive) and produce a claims-extraction table.
- Classify a claim (headline number, trend, or robustness) and pick a reproduction tier to match.
- Judge tractability before committing: data size, compute, code availability, hyperparameter detail.
- Pin environments, seeds, and dataset versions so two runs are genuinely comparable.
- Design controlled, paired experiments and ablations that isolate one factor at a time.
- Keep a reproduction log (`hypotheses -> setup -> result -> deviation`) others can rerun.
- Report negative or ambiguous results honestly, with an explicit statement of what they rule out.

## Theory

- **Why reproduction matters.** Science runs on verification, and most ML papers ship code that
  does not run out of the box. Reproducing is how you internalize methods, catch bugs upstream,
  and build the portfolio signal that MS/PhD admissions and industry research teams look for.
- **The three-pass reading method.** Pass 1 (5–10 min): title, abstract, figures, conclusion —
  decide relevance. Pass 2 (~1 h): read everything but skip proofs; list every claim. Pass 3:
  re-derive the math, reimplement the method, compare your numbers to the paper's.
- **Extracting testable claims.** A claim is testable only if it names a metric, a dataset, and a
  comparison. Build a table: claim | where stated | metric | expected direction | tolerance.
  Claims that cannot be pinned to numbers get marked "not testable" — not silently ignored.
- **Reproduction tiers.** Tier 1: verify headline numbers. Tier 2: verify trends (same direction,
  different magnitude — usually enough on small compute). Tier 3: extend (new dataset, added
  ablation). State your tier in writing before you start, and do not quietly change it later.
- **Feasibility triage.** Estimate GPU-hours from the paper's compute hints. Small data + released
  code + published hyperparameters = tractable. Private data + missing training details = walk
  away, or down-tier to a trend-level reproduction on a proxy dataset.
- **Pinning environments.** Freeze library versions (`requirements.txt`), record Python version and
  hardware, checksum datasets. A run you cannot recreate next month is a demo, not a reproduction.
- **Seeds.** Seed data order, initialization, and any stochastic process separately, and write down
  which seed controls what. A single-seed result is an anecdote; Unit 27 turns it into statistics.
- **Controls.** Change one factor at a time. Prefer paired runs — shared initialization and shared
  batch order across methods — exactly the design the lab uses.
- **Ablations.** Disable one component and measure the delta. Ablations are how you find which part
  of a paper actually carries the result, and they are the cheapest publishable addition.
- **Negative results.** Document deviations and failures in the log with hypotheses about causes. A
  well-documented failed reproduction is a contribution; silent abandonment is not.
- **The reproduction log.** Dated entries of the form `hypothesis -> setup -> result -> deviation`.
  It is the primary deliverable of Capstone IV and the artifact that makes your work auditable.
- **Red flags when choosing a paper.** Results only at extreme scale, missing hyperparameters,
  "code coming soon", private datasets, and no variance reported anywhere.

## Lab walkthrough

Open `notebook.ipynb` and run it top to bottom (pure NumPy, offline, ~10 seconds on a CPU):

1. **Framing (cells 1–3).** The lab restates the Adam paper's central claim as three falsifiable
   claims C1–C3, each with a metric and a tolerance stated before looking at results.
2. **Dataset (cell 4).** A pure-NumPy two-moons generator with fixed data seed (42), train/test
   split, and standardization using training statistics only.
3. **Model + optimizers (cells 5–6).** A 2-32-32-2 tanh MLP with manual backprop, plus SGD,
   SGD+momentum, and Adam implemented verbatim from Algorithm 1 of the paper.
4. **Paired harness (cells 7–8).** One shared batch schedule (RNG seed 7) and identical
   initialization for every optimizer, so any difference between runs is attributable.
5. **Results table (cell 10).** Final loss, test accuracy, epochs-to-0.90-train-accuracy, and
   wall-clock time per optimizer — the columns a reproduction log needs.
6. **Claims check + log (cells 11–12).** Each claim is marked VERIFIED / NOT VERIFIED against its
   pre-stated tolerance, and a JSON reproduction log records setup, results, and documented
   deviations (toy dataset instead of MNIST, fewer seeds, etc.).

Typical outcome: Adam and momentum reach 0.90 training accuracy in roughly half the epochs of
plain SGD, while final test accuracies agree within a few points — the paper's trend, honestly
reported at toy scale.

## Tools

- NumPy only for the lab; `time` and `json` for the wall-clock and log records.
- `requirements.txt` / `pip freeze` for environment pinning; Git for the reproduction log.
- Free compute: Google Colab or Kaggle Notebooks for anything bigger than this lab.
- [Semantic Scholar](https://www.semanticscholar.org/) and
  [Connected Papers](https://www.connectedpapers.com/) (free tier) for feasibility checks and
  related-work sweeps before you commit to a paper.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Let's build GPT-2 (124M) — watch as a reimplementation exemplar: Karpathy rebuilds a published model from scratch, narrating every deviation from the paper | Andrej Karpathy | https://www.youtube.com/watch?v=l8pRSuU81PU |
| Adam optimizer paper review | Channel: Yannic Kilcher — search: "Adam optimizer paper review" | search phrase |

## Exercises

1. **RMSprop row** — Implement RMSprop (Algorithm 2 of the Adam paper) in the lab's NumPy style and slot it into the paired harness, reusing the shared initialization and the batch schedule from RNG seed 7 so the comparison stays attributable. Add its row to the results table and issue a VERIFIED / NOT VERIFIED verdict against the same pre-stated tolerances you used for SGD, momentum, and Adam.
2. **Five-seed stress test** — Rerun the full optimizer comparison under 5 different batch-order seeds (e.g., 7, 11, 13, 42, 99) and report mean +/- std for epochs-to-0.90-train-accuracy and final test accuracy per optimizer. Answer in two sentences: which of claims C1-C3 is most sensitive to the seed, and does the lab's single-seed conclusion survive?
3. **Claims table for a second paper** — Skim the Scaling Laws paper (arXiv:2001.08361, listed in Further reading) in Pass 2 style and extract at least three claims into the full table format (claim | where stated | metric | expected direction | tolerance), marking any claim that is not testable on free compute rather than dropping it. Close with a feasibility-triage paragraph: which reproduction tier would you choose on free Colab compute, and which red flags from the Theory section does the paper trip?

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Complete `project/README.md` — **Paper dissection**. Pick one paper from the approved arXiv list,
read it in three passes, and produce three artifacts: a claims-extraction table, a
compute/feasibility assessment, and a reproduction plan with your stated tier. No training is
required yet — this project is the blueprint Capstone IV executes.

## Assessment

`assessment.md` holds a 10-question knowledge quiz (three-pass reading, tiers, seeds, controls,
ablations, negative results), three practical tasks, the answer key, and the grading rubric
(quiz 40, practicals 45, code quality 15; pass at 70).

## Files in this unit

- [README.md](README.md) — this file
- [notebook.ipynb](notebook.ipynb) — the offline reproduction lab (pure NumPy)
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — Paper dissection project spec

## Further reading

- Adam: A Method for Stochastic Optimization (the paper reproduced in miniature):
  https://arxiv.org/abs/1412.6980
- Scaling Laws for Neural Language Models — a case study in claims that live or die by compute
  budget: https://arxiv.org/abs/2001.08361
- Training Compute-Optimal Large Language Models (Chinchilla) — reading compute claims critically:
  https://arxiv.org/abs/2203.15556
- Semantic Scholar (free literature search): https://www.semanticscholar.org/
- Connected Papers (free tier, graph view of related work): https://www.connectedpapers.com/
- PyTorch documentation (for Capstone IV reproductions): https://pytorch.org/docs/stable/
