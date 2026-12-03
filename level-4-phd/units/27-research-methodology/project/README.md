# Unit 27 Project , Research Proposal

## Goal

Write a 2-page research proposal for a question you can actually answer with free compute. This is
the gate to Capstone IV: a proposal with a falsifiable question, related work grounded in free
sources, an experiment plan with seeds and ablations, expected results, and honest risks. Your
proposal may (but need not) become the Capstone IV reproduction.

## Dataset

No required dataset , your proposal names one. It must be free and small enough to run on Colab or
Kaggle (MNIST, sklearn datasets, a tiny slice of CIFAR-10, or a public text dataset). State its
availability and license.

## Requirements

- [ ] Page 1: title; 1-paragraph abstract (question, why it matters, approach, expected contribution); the research question stated as one falsifiable sentence; a hypothesis with the direction you expect
- [ ] Related work section citing 5+ free sources (arXiv links, official docs, or course pages), each with 1-2 sentences on what it shows and what gap it leaves
- [ ] Page 2: experiment plan with: datasets, model(s), metrics, seed count (>= 3), the ablations you will run, and the statistics you will report (mean +/- std, tests, corrections)
- [ ] Expected results section: what pattern would confirm each hypothesis, and what pattern would refute it
- [ ] Risks section: compute risk, data risk, negative-result risk, each with a mitigation
- [ ] Compute budget estimate in GPU-hours and your free-tier plan (Colab/Kaggle)
- [ ] Reproducibility statement: what you will release (code, seeds, configs) and how another learner reruns it
- [ ] Exactly 2 pages of content (excluding references)

## Deliverables

- `proposal.md` , the 2-page proposal
- `references.md` , the 5+ free sources with links and annotations
- `budget.md` , compute estimate and free-tier plan

## Rubric

| Criterion | Points | Evidence |
|---|---|---|
| Question quality | 20 | One falsifiable sentence; scoped; answerable with free compute |
| Related work | 20 | 5+ free sources, annotated, gap identified |
| Experiment plan rigor | 25 | Seeds >= 3, ablations named, statistics and corrections pre-stated |
| Expected results | 15 | Confirming and refuting patterns both specified |
| Risks and mitigations | 10 | Compute/data/negative-result risks addressed |
| Writing and format | 10 | Abstract-first, 2 pages, clean prose |
| **Total** | **100** | **Pass at 70** |
