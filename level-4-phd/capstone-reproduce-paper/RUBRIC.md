# Capstone IV - Grading Rubric

Total: 100 points. Pass at 70. The ablation/extension bonus can carry a borderline reproduction to
a pass, but cannot compensate for missing deliverables (log, code, results, report).

| Criterion | Points | What excellent looks like |
|---|---|---|
| Reproduction correctness | 25 | The chosen tier's claim is actually tested: right metric, right dataset, correct implementation, numbers compared against the paper's |
| Rigor (seeds/statistics) | 15 | >= 3 seeds where feasible, mean +/- std reported, pre-stated analysis (tests/corrections), honest error bars |
| Log quality | 15 | Dated entries in the `hypothesis -> setup -> result -> deviation` format; failures and course corrections visible, not erased |
| Report writing | 15 | Abstract-first; figures/tables carry claims; deviations and limitations discussed without spin; every abstract number traceable |
| Code reproducibility | 15 | Pinned requirements, fixed seeds, one-command run from a fresh clone; works on Colab/Kaggle free tiers |
| Ablation/extension bonus | 15 | Tier 2: one ablation not in the paper, cleanly controlled. Tier 3: new dataset applied with the paper's method and compared to a baseline |
| **Total** | **100** | **Pass at 70** |

## Grade anchors

- 90-100: publishable as a reproduction report; controls, statistics, and writing all clean; a
  reviewer could rerun it without contacting you.
- 80-89: claim reproduced or honestly not reproduced; rigor present; minor gaps in writing or
  environment pinning.
- 70-79: core claim attempted with real evidence and documented deviations; rigor gaps visible
  (e.g., 2 seeds, uncorrected multiple comparisons) but acknowledged.
- Below 70: missing deliverables, single-seed results presented as conclusions, or undocumented
  deviations.

## Integrity notes

- Single-seed results must be labeled as such; presenting them as conclusions caps the score at 69.
- Undocumented deviations found by a reader (mismatched datasets, silently changed hyperparameters)
  cap the score at 59 until documented.
- Reuse of others' reproduction code must be cited; your log must state what you ran vs what you
  reused.
