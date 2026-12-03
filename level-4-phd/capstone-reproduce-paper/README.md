# Capstone IV , Reproduce a Published Paper End-to-End

**Level 4 capstone · Est. 30 h · Prerequisites: Units 23-27**

## Mission

Pick ONE paper below, reproduce its core claim, and write a reproduction report. This is the
closing exercise of the curriculum: it combines Unit 23's reproduction craft, Unit 27's statistics
and writing discipline, and the free-compute habits of the whole course. The deliverable is a
portfolio-grade artifact , a dated reproduction log, pinned runnable code, results tables against
the paper's numbers, and an honest report , exactly the evidence MS/PhD admissions committees and
industry research teams look for.

## Candidate papers (all free on arXiv, ranked easiest first)

1. Adam: A Method for Stochastic Optimization , https://arxiv.org/abs/1412.6980 (reproduce optimizer comparison experiments on small datasets)
2. LoRA: Low-Rank Adaptation , https://arxiv.org/abs/2106.09685 (reproduce LoRA vs full fine-tuning on a small text classification task)
3. Denoising Diffusion Probabilistic Models , https://arxiv.org/abs/2006.11239 (reproduce DDPM on MNIST)
4. SimCLR , https://arxiv.org/abs/2002.05709 (linear probe on CIFAR-10 subset)
5. Attention Is All You Need , https://arxiv.org/abs/1706.03762 (reproduce one attention variant ablation)

You may propose a different paper, but it must satisfy the tractability test from Unit 23: public
data, published hyperparameters, and a compute budget that fits free tiers.

## Reproduction tiers (choose one, state it explicitly)

- Tier 1 Verify: reproduce headline numbers/trends
- Tier 2 Verify+: add one ablation not in the paper
- Tier 3 Extend: apply the method to a new small dataset

Rule of thumb from Unit 23: with free compute, Tier 2 on a small-scale variant usually delivers
more learning per GPU-hour than a partial Tier 1. Down-tiering is legitimate , undocumented
down-tiering is not.

## Required deliverables

1. reproduction_log.md (dated entries: hypothesis -> setup -> result -> deviation)
2. code/ (pinned requirements, seeds, one-command run)
3. results/ (tables comparing your numbers to the paper's)
4. REPORT.md (abstract, method, results, deviations & explanations, limitations)

## Rules

- Fixed seeds; report mean +/- std over >= 3 seeds where feasible
- Every deviation from the paper must be documented
- Free compute only (Colab/Kaggle)

## Where this leads

Finishing this capstone gives you portfolio-grade proof you can do research: a public artifact
showing you can read a paper critically, plan and run a controlled study, handle seed variance and
statistics honestly, write about results including the negative ones, and release code someone
else can rerun. This is exactly what MS/PhD admission committees and industry research teams look
for , and it is the habit that makes everything you build afterwards more credible. Keep the repo
public, keep the log, and consider writing a short blog post walking through your biggest deviation
and what it taught you.
