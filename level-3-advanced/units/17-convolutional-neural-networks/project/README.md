# Unit 17 Project - Digit detector

## Goal

Build a CNN classifier on the sklearn `digits` dataset (1,797 offline 8x8
images, 10 classes) that **beats a flat MLP baseline**, quantify the effect
of data augmentation with a small ablation, and justify your architecture
with receptive-field reasoning. Everything runs offline on CPU.

## Dataset

- sklearn `load_digits`: 1,797 samples, 8x8 grayscale (0-16), 10 classes
  (digits 0-9). No downloads.
- Split: 75/25 train/test with `random_state=42`, stratified.
- Baselines: the lab's `FlatMLP` (64 -> 100 -> 10) and your CNN.

## Requirements

- [ ] Train the flat MLP baseline first (seeded, `random_state=42`,
      `torch.manual_seed(42)`); record its test accuracy and parameter count.
- [ ] Build a CNN (2+ conv layers, at least one pool) whose test accuracy is
      **higher** than the MLP baseline on the same split and epochs - tune
      until it is; if digits saturates for both, widen the gap via
      augmentation (next point).
- [ ] Augmentation ablation: train the CNN three times - (1) no augmentation,
      (2) small random translations/rotations (implement with torch ops or
      scipy, no torchvision required offline), (3) augmentation + one extra
      regularizer (dropout or weight decay). Report a 3-row table of test
      accuracies.
- [ ] Receptive-field reasoning: a short section computing the input region
      each conv/pool stage sees, and an argument connecting it to the size of
      digit strokes (hint: an 8x8 digit's stroke features live in ~3x5
      windows).
- [ ] Keep epochs <= 20 per run so all experiments finish in minutes on CPU.
- [ ] Report parameter counts for MLP vs CNN and comment on the
      efficiency per accuracy point.
- [ ] All results reproducible: fixed seeds, no randomness without a seed.
- [ ] Write everything up in `REPORT.md` with the tables filled in.

## Deliverables

1. `train_mlp_baseline.py` - the flat baseline with printed metrics.
2. `train_cnn.py` - your CNN with augmentation ablation flags.
3. `REPORT.md` - must include: the 3-row ablation table, MLP-vs-CNN table
   (accuracy + params), receptive-field section, and a 5-sentence conclusion
   on when the CNN's inductive bias pays off at this input size.
4. (Optional) `train_cnn_augment.py` if you keep augmentation separate.

## Rubric

| Criterion | Points |
|---|---|
| MLP baseline trained, seeded, metrics reported | 15 |
| CNN beats the baseline on the same split | 20 |
| Augmentation ablation: 3 seeded runs + correct table | 25 |
| Receptive-field reasoning with correct arithmetic | 20 |
| REPORT.md quality: tables, conclusion, reproducibility notes | 10 |
| Code quality: seeds, <= 20 epochs, clean structure | 10 |
| **Total** | **100** |
