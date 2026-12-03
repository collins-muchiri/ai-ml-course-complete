# Unit 24 — Self-Supervised Learning

**Level 4 · Unit 24 · Est. 12 h · Prerequisites: Unit 23**

## Overview

Labels are expensive; data is cheap. Self-supervised learning (SSL) manufactures its own training
signal from raw data — predicting rotations, contrasting augmented views, reconstructing masked
patches — and produces encoders that transfer to downstream tasks with few or no labels. This unit
covers the supervised bottleneck, the major SSL families (contrastive, masked modeling,
self-distillation), and the evaluation protocols that make SSL claims comparable. The lab
pretrains a small CNN on scikit-learn digits with a rotation-prediction pretext task, then
evaluates it with a linear probe against a random-encoder control and a supervised baseline —
the exact evaluation pattern used by SimCLR, MAE, and DINO.

## Learning objectives

After this unit you can:

- Explain why the supervised bottleneck exists and when SSL beats label training.
- Describe pretext tasks and give concrete examples across vision and language.
- Walk through SimCLR's pipeline: augmentations, encoder, projection head, InfoNCE, negatives.
- Explain masked modeling and how MAE adapts BERT-style ideas to vision.
- Summarize the DINO self-distillation idea at intuition level.
- Evaluate any frozen encoder correctly with linear probes and kNN probes, including controls.
- Predict SSL failure modes: shortcut learning, augmentation sensitivity, batch-size dependence.

## Theory

- **The supervised bottleneck.** ImageNet-scale labels cost millions of human annotations; most
  domains (medical, industrial, low-resource languages) cannot pay that price. SSL asks: can the
  data supervise itself? The answer at scale is yes — and often better than supervised pretraining.
- **Pretext tasks.** Design a task whose labels are free: predict a rotation, the relative position
  of patches, the colorization, the missing patch, whether two views came from the same image. The
  task itself does not matter; the *features it forces* do.
- **Contrastive learning (SimCLR).** Take two augmented views of the same image (positive pair) and
  views of other images (negatives). The encoder + projection head are trained with InfoNCE to pull
  positives together and push negatives apart in the projected space. SimCLR showed the recipe
  matters more than the trick: strong augmentations (crop, color jitter, blur), a nonlinear
  projection head, more negatives (larger batches), and longer training all help.
- **InfoNCE intuition.** It is a softmax classification over negatives: "which of these 2N-1
  candidates is my partner?" More negatives make the task finer-grained, hence the batch-size
  sensitivity; later methods (MoCo, DINO) removed that dependence.
- **Masked modeling (MAE).** Mask 75% of image patches, encode the visible ones, decode to
  reconstruct the missing pixels. This is BERT's masked-language-modeling transplanted to vision,
  with an asymmetric encoder-decoder that makes it efficient. Masked modeling learns context
  without needing negatives at all.
- **BERT-style vs vision-style.** Text has discrete tokens and a natural mask target (the token);
  images have continuous pixels and heavy spatial redundancy, so vision needs very high mask
  ratios and often reconstructs in a normalized or latent space rather than raw pixels.
- **DINO / self-distillation.** A teacher network (an EMA of the student) and a student both embed
  different crops; the student is trained to match the teacher's distribution over a prototype
  vocabulary. No labels, no negatives — and the resulting features show striking emergent
  segmentation properties.
- **Evaluation: linear probe.** Freeze the encoder, train only a linear classifier on features.
  It measures how *linearly separable* the learned representation is — the standard SSL metric.
- **Evaluation: kNN probe.** Classify a test point by voting among its nearest neighbors in feature
  space. No training at all; quick sanity check that tracks linear probes closely.
- **Controls.** Always compare against a random-encoder probe (is SSL better than nothing?) and,
  where feasible, a supervised baseline (what do labels still buy?). The lab implements both.
- **When SSL wins.** Large unlabeled corpora, few downstream labels, transfer across domains, and
  any setting where label acquisition is the bottleneck. It is the default paradigm at scale.
- **Failure modes.** Shortcut learning (the pretext is solved by low-level cues like color or
  watermark), augmentation mismatch (task features that the downstream metric ignores), batch-size
  and temperature sensitivity in contrastive methods, and representation collapse without proper
  mechanisms (this is what DINO's teacher and MAE's masking are designed to prevent).

## Lab walkthrough

Open `24-self-supervised-learning.ipynb` and run it top to bottom (PyTorch, offline, well under a minute on CPU):

1. **Data (cell 4).** Load `sklearn.datasets.load_digits`, split with `random_state=42`; build the
   rotation pretext pool by adding 0/90/180/270-degree versions of every training image — 4x signal,
   zero labels.
2. **Pretraining (cells 5–6).** A small CNN encoder (two conv layers, global average pooling,
   32-dim features) plus a 4-way rotation head, trained for 15 epochs with Adam; the printed
   pretext accuracy climbs well above the 25% chance level.
3. **Linear probe (cell 8).** Freeze the encoder, cache features, train a linear classifier on the
   labeled digits; the identical protocol is applied to a fresh random encoder as the control.
4. **Supervised baseline (cell 10).** Train the same architecture end-to-end on labels for 30
   epochs, then print the three-row comparison table and the SSL-vs-control gain.
5. **Optional MNIST extension (cell 12).** Fully guarded: without torchvision or offline, it
   prints a skip message; in Colab it repeats the pretext pipeline on 28x28 MNIST.

Typical outcome: SSL probe clearly beats the random control (roughly +0.14 accuracy), while the
supervised baseline stays ahead — labels are cheap on 1,300 tiny images. The trade-off inverts at
scale, which is the papers' whole argument.

## Tools

- PyTorch (CPU suffices), scikit-learn `load_digits` and `train_test_split`.
- Optional, guarded: torchvision + MNIST for the extension (Colab recommended).
- Papers as primary sources: SimCLR https://arxiv.org/abs/2002.05709 , MAE
  https://arxiv.org/abs/2111.06377 , DINO https://arxiv.org/abs/2104.14294

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| SimCLR paper review — augmentations, InfoNCE, projection head, and why negatives matter | Channel: Yannic Kilcher — search: "SimCLR paper review" | search phrase |
| Masked Autoencoders (MAE) paper review — high mask ratios, asymmetric encoder-decoder | Channel: Yannic Kilcher — search: "Masked Autoencoders paper review" | search phrase |
| Stanford CS25: Transformers United — seminar talks including self-supervised frontiers | Stanford | https://web.stanford.edu/class/cs25/ |

## Exercises

1. **Swap the pretext to masking** — Keep the same `load_digits` split, CNN encoder, and probe protocol, but replace the rotation head with a masked-reconstruction pretext: zero out one quadrant of each 8x8 image and train a small decoder to restore it from the encoder's 32-dim features. Compare the masked model's linear probe against the rotation encoder and the random-encoder control, and state which pretext forced the more transferable features.
2. **Add a kNN probe** — Reuse the cached features from all three encoders (pretrained, random, supervised) and classify the test digits with a 5-nearest-neighbor vote instead of a trained linear head. Report the six numbers in one table and comment on why the kNN probe tracks the linear probe closely at zero training cost.
3. **Pretext-quality stress test** — Deliberately weaken the pretext: retrain the rotation head for 1 epoch and for 5 epochs instead of 15, re-probing after each. Tabulate linear-probe accuracy against pretext strength and explain the trend using the "features the task forces" idea from the Theory section, including what a near-chance pretext should predict.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Complete `project/README.md` — **Learn without labels**. Run the SSL pipeline on digits with two
pretext-task variants, compare their linear probes, and write a findings memo explaining which
pretext learned the more transferable features and why.

## Assessment

`assessment.md` holds a 10-question knowledge quiz (pretext tasks, SimCLR mechanics, MAE vs BERT,
DINO, probes, failure modes), three practical tasks, the answer key, and the grading rubric
(quiz 40, practicals 45, code quality 15; pass at 70).

## Files in this unit

- [README.md](README.md) — this file
- [24-self-supervised-learning.ipynb](24-self-supervised-learning.ipynb) — rotation-prediction SSL lab with linear-probe evaluation
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — Learn without labels project spec

## Further reading

- SimCLR — A Simple Framework for Contrastive Learning: https://arxiv.org/abs/2002.05709
- MAE — Masked Autoencoders Are Scalable Vision Learners: https://arxiv.org/abs/2111.06377
- DINO — Emerging Properties in Self-Supervised ViTs: https://arxiv.org/abs/2104.14294
- Attention Is All You Need (the architecture underneath ViT-style SSL):
  https://arxiv.org/abs/1706.03762
- Stanford CS25 seminar page (talk notes and videos): https://web.stanford.edu/class/cs25/
- Hugging Face Transformers documentation (SSL-pretrained backbones in practice):
  https://huggingface.co/docs/transformers
