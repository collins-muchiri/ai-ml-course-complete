# Unit 23 Project - Paper Dissection

## Goal

Prove you can *read* a paper like a reproducer before you run anything. Choose exactly one paper
from the approved list below, read it with the three-pass method, and produce the blueprint you
will execute in Capstone IV: a claims-extraction table, a feasibility assessment, and a concrete
reproduction plan with a stated tier.

Approved papers (all free on arXiv):

| Paper | arXiv | Why it dissects well |
|---|---|---|
| Adam: A Method for Stochastic Optimization | https://arxiv.org/abs/1412.6980 | small datasets, cheap experiments, algorithm stated precisely |
| LoRA: Low-Rank Adaptation | https://arxiv.org/abs/2106.09685 | clear claim structure, small fine-tuning experiments |
| Denoising Diffusion Probabilistic Models | https://arxiv.org/abs/2006.11239 | MNIST-scale tier available; strong ablations in paper |
| SimCLR | https://arxiv.org/abs/2002.05709 | augmentation ablations are the heart of the paper |
| Attention Is All You Need | https://arxiv.org/abs/1706.03762 | Table 2 ablations reproduce cheaply at toy scale |
| GAN | https://arxiv.org/abs/1406.2661 | historic paper; MNIST/CIFAR-scale claims |
| VAE | https://arxiv.org/abs/1312.6114 | ELBO derivation plus small-scale experiments |
| GPT-3 | https://arxiv.org/abs/2005.14165 | few-shot claims dissectable at trend tier only |
| InstructGPT | https://arxiv.org/abs/2203.02155 | human-eval claims; good for methodology critique |
| Scaling Laws | https://arxiv.org/abs/2001.08361 | power-law claims, trend-tier dissection |
| Chinchilla | https://arxiv.org/abs/2203.15556 | compute-optimal claims, feasibility reasoning |
| MAE | https://arxiv.org/abs/2111.06377 | masking-ratio ablations |
| DINO | https://arxiv.org/abs/2104.14294 | emergent-properties claims, kNN/probe evaluation |

## Dataset

No new dataset is required. Your dissection must identify the paper's datasets, their license and
availability, and the smallest public version of each that could support a Tier 2 reproduction
(for example MNIST instead of ImageNet).

## Requirements

- [ ] Three-pass reading documented: pass 1 date + 5-line relevance note; pass 2 notes; pass 3 re-derivation of the paper's core objective in your own symbols
- [ ] Claims-extraction table with at least 5 rows: claim | where stated (section/table) | metric | expected direction | tolerance; at least one row marked "not testable" with a reason
- [ ] Compute/feasibility assessment: estimated GPU-hours and wall-clock for Tier 1 and Tier 2, named datasets, and the single biggest blocker per tier
- [ ] Reproduction plan: chosen tier stated explicitly, milestone list with checkpoints, environment/seeds strategy, and a risks section
- [ ] Reproduction log file started (`reproduction_log.md`) with a dated entry zero describing the plan
- [ ] Every claim in the table traceable to a section, figure, or table number in the paper
- [ ] One paragraph contrasting your plan with what the paper actually reports (deviations you expect)

## Deliverables

- `claims_table.md` - the claims-extraction table (5+ rows)
- `feasibility.md` - the compute/feasibility assessment and tier decision
- `reproduction_plan.md` - milestones, controls, seeds, risks
- `reproduction_log.md` - started log with entry zero
- A short `README.md` naming the paper, its arXiv link, and your chosen tier

## Rubric

| Criterion | Points | Evidence |
|---|---|---|
| Claims table completeness and traceability | 25 | 5+ claims, each pinned to a section/table and a tolerance |
| Feasibility realism | 20 | GPU-hour estimates and blockers are reasoned, not guessed |
| Tier decision and honesty | 15 | Tier stated explicitly and justified by the feasibility numbers |
| Reproduction plan quality | 20 | Milestones with checkpoints; controls and seeds strategy present |
| Reproduction log started | 10 | Dated entry zero with hypothesis and setup |
| Writing clarity | 10 | Another learner could pick up the plan and start |
| **Total** | **100** | **Pass at 70** |
