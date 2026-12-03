# Unit 24 Project , Learn Without Labels

## Goal

Turn the lab into a small controlled study: implement a **second pretext task** besides rotation
prediction, run both SSL pipelines on the digits dataset, compare their linear probes against the
random-encoder control and the supervised baseline, and write a findings memo that explains which
pretext learned the more transferable features , and why, with evidence.

## Dataset

scikit-learn `load_digits` (offline, 1797 8x8 images, 10 classes), split with
`random_state=42`. Optional extension (guarded, Colab): MNIST via torchvision.

## Requirements

- [ ] Pretext task A: rotation prediction (from the lab, 4 classes, 0/90/180/270 degrees)
- [ ] Pretext task B implemented from scratch, chosen from: patch permutation (2x2 shuffle, predict permutation), horizontal-flip detection, or inpainting-lite (predict the mean of a masked half)
- [ ] Identical encoder architecture, optimizer, epochs budget, and probe protocol for both variants
- [ ] Random-encoder control probe run for both variants (same architecture, random weights)
- [ ] Results table: pretext accuracy, SSL probe accuracy, random-control probe accuracy, supervised baseline (mean over 2+ seeds where feasible)
- [ ] Findings memo (300-600 words): which pretext won, one hypothesis about why, and one observed failure mode (shortcut learning, weak pretext accuracy, etc.)
- [ ] Reproduction-log style notes: dated entries `hypothesis -> setup -> result -> deviation`
- [ ] All cells runnable top to bottom offline; any download-dependent cell guarded with a Colab note

## Deliverables

- `ssl_variants.ipynb` or `ssl_variants.py` , both pipelines, runnable offline
- `results_table.md` , the comparison table with the seeds you ran
- `findings_memo.md` , the 300-600 word memo
- `reproduction_log.md` , dated experiment notes

## Rubric

| Criterion | Points | Evidence |
|---|---|---|
| Pretext task B correctness | 20 | Sound task definition; labels derived purely from data |
| Fair comparison protocol | 20 | Same architecture/epochs/probe for both variants; controls present |
| Results table completeness | 15 | Pretext acc, SSL probe, control probe, supervised baseline |
| Findings memo quality | 20 | Evidence-based claim about which pretext transfers better; failure mode discussed |
| Log discipline | 10 | Dated hypothesis -> setup -> result -> deviation entries |
| Code reproducibility | 15 | Fixed seeds, offline-runnable, guarded downloads |
| **Total** | **100** | **Pass at 70** |
