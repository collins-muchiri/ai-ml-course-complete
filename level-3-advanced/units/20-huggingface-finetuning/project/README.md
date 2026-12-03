# Unit 20 Project , Fine-tune and evaluate

## Goal

Fine-tune a small pretrained model on a text classification subset of your
choice, evaluate it honestly against a TF-IDF + LogisticRegression baseline
on the **same split**, and produce an eval report that includes hardware
runtime numbers. This mirrors exactly the comparison Capstone III will ask
you to publish on a model card.

## Dataset

Pick ONE (all free):

- **SST-2** via `load_dataset("glue", "sst2")` , the lab's default; take a
  1,000-example train subset and the first 300 validation examples to keep
  runs tiny.
- **AG News** via `load_dataset("ag_news")` , 4-class topic classification;
  1,000 train / 300 test subset.
- Your own labeled text dataset (>= 500 examples) if you have one.

Seed everything (`seed=42` in TrainingArguments, `random_state=42` in
sklearn).

## Requirements

- [ ] Define the split once and use identical splits for baseline and
      transformer (save the split indices or dataset selections).
- [ ] Train the TF-IDF + LogisticRegression baseline (1-2 grams) on the
      subset; report accuracy and F1.
- [ ] Fine-tune `distilbert-base-uncased` (or a comparable small model) for
      2-3 epochs with `Trainer`, lr 5e-5, batch 16; use `compute_metrics`
      for accuracy and F1.
- [ ] Log per-epoch eval metrics; report the best epoch.
- [ ] Record runtime: total wall-clock for baseline (CPU seconds) and for
      fine-tuning, plus the device used (CPU/CUDA). Two lines in the report.
- [ ] Optional: a LoRA/PEFT variant with trainable-parameter ratio printed.
- [ ] Report must include a fairness paragraph: identical splits, identical
      metrics, and a note that the subset is small enough that differences
      under ~2 points are noise.
- [ ] Guarded code: any cell needing internet/model downloads must be
      try/except-wrapped with a skip message, following the lab pattern.

## Deliverables

1. `baseline.py` , TF-IDF + LogisticRegression, prints metrics.
2. `finetune.py` , the Trainer fine-tuning run, prints metrics + runtime.
3. `EVAL_REPORT.md` , must include:
   - dataset choice and exact subset sizes,
   - results table: baseline vs fine-tuned (accuracy, F1, runtime, device),
   - the best-epoch metrics and a one-line overfit/underfit verdict,
   - fairness paragraph (above),
   - model-card draft: intended use, data, metrics, limitations, bias
     (5 bullet points minimum) , reused in Capstone III.

## Rubric

| Criterion | Points |
|---|---|
| Identical seeded splits used for both systems | 15 |
| Baseline trained and reported (accuracy + F1) | 15 |
| Fine-tune run completed with per-epoch metrics | 20 |
| Runtime and device documented for both | 10 |
| EVAL_REPORT.md: results table + fairness paragraph | 15 |
| Model-card draft present and honest (limitations included) | 15 |
| Code quality: guarded cells, seeds, readable config | 10 |
| **Total** | **100** |
