# Unit 17 — Convolutional Neural Networks

**Level 3 · Unit 17 · Est. 12 h · Prerequisites: Unit 16**

## Overview

Images broke the flat-network paradigm: a 1-megapixel photo would need
millions of weights per neuron, and a cat in the top-left corner would be a
completely different problem from a cat in the bottom-right. Convolutional
neural networks solve both problems with two ideas — **locality** (kernels
look at small patches) and **weight sharing** (the same kernel slides
everywhere). This unit builds the intuition on an offline dataset (sklearn
digits), then goes Colab-scale with real MNIST and a pretrained ResNet18.
Download-dependent cells are guarded and print skip messages without
internet.

## Learning objectives

By the end of this unit you can:

- Describe a 2D convolution as a sliding dot product and compute output sizes
  from input size, kernel, padding, stride, and dilation.
- Explain max pooling and its effect on translation robustness and the
  receptive field.
- Account for the receptive field of a neuron in a conv stack.
- Trace the classic architecture timeline: LeNet, AlexNet, VGG, ResNet — and
  say what problem ResNet's skip connections solved.
- Name the standard data augmentations for images and why they act as
  regularization.
- Apply transfer learning: freeze a pretrained backbone, retrain the head.
- Argue when CNNs are the wrong tool (tabular data, small non-spatial inputs,
  sequence data) and pick a better alternative.

## Theory

**Convolution and kernels.** A convolution slides a small weight matrix (a
kernel, e.g. 3x3) over the image, computing a dot product at each position;
the result is a feature map answering "how strongly does this pattern appear
here?" Edge detectors (Sobel), blurs, and texture detectors are all kernels —
a CNN simply *learns* thousands of them instead of hand-designing one.

**Padding, stride, dilation.** Padding pads the border with zeros so spatial
size survives a convolution (padding=1 with a 3x3 kernel is "same"). Stride
is the step size; stride 2 halves each dimension and is an alternative to
pooling. Dilation spaces out kernel taps, widening the view without adding
parameters — stacked dilated convolutions cover large contexts cheaply.

**Pooling.** Max pooling takes the maximum in each 2x2 window: it halves the
map, adds a little translation invariance, and (crucially for receptive-field
arithmetic) grows how much of the original image each deeper neuron sees.

**BatchNorm.** Normalizes each channel's activations across the batch using
batch statistics (with running statistics saved for inference), which
stabilizes and accelerates training of deep stacks; it also has a mild
regularization effect. Remember it behaves differently in `train()` vs
`eval()`.

**Receptive field.** The input region a neuron can "see". With 3x3 kernels
and stride 1: conv1 sees 3x3, conv2 (after one 2x2 pool) sees 5x5, conv3
(after two pools) sees ~8x8. Design takeaway: if your objects are bigger
than your receptive field, add depth, pooling, or dilation — and say why in
your project report.

**The classic timeline.** LeNet (1998) — small digits, conv + pool + FC.
AlexNet (2012) — the ImageNet moment: depth, ReLU, GPUs, dropout (search
"AlexNet ImageNet paper explained" for background). VGG (2014) — uniform
stacks of 3x3 convs showed depth beats exotic kernels. ResNet (2015) —
residual/skip connections `y = F(x) + x` let 100+ layer networks actually
train, solving vanishing-gradient degradation; see the ResNet paper in
Further Reading.

**Data augmentation.** Random crops, flips, rotations, color jitter, and
Cutout/erasing multiply the effective dataset for free and reduce overfit
— pixels-level label-preserving transformations. Augmentation choices are
domain decisions: horizontal flips help cats, not digits (6/9).

**Transfer learning.** Pretrained backbone (ImageNet) + frozen features +
fresh head beats from-scratch training on small datasets nearly always.
Two regimes: feature extraction (freeze all, train head) and fine-tuning
(unfreeze late layers with a small lr). Free tier takeaway: a frozen
ResNet18 head has ~500 trainable parameters.

**When CNNs are the wrong tool.** Tabular data (gradient-boosted trees, Unit
09-10), pure sequence data (recurrent/transformer models, Unit 19), very
low-dimensional inputs where an MLP already saturates, or tasks where global
long-range structure dominates local texture. Choose the inductive bias that
matches the data's structure.

## Lab walkthrough

`17-convolutional-neural-networks.ipynb` has an offline core and two guarded, Colab-friendly
extensions:

1. **Offline core (digits, no downloads):**
   - guarded torch import + seeds + device;
   - a **fixed Sobel kernel** run through `F.conv2d` on 8x8 digit images —
     print shapes and activation statistics before/after to see a
     hand-written "learned-feature" detector in action;
   - a `SmallCNN` (2 conv layers, 2 pools, one FC): overfit-one-batch sanity
     check, then 6 real epochs;
   - a flat MLP baseline with a similar parameter budget, trained the same
     way — parameter counts and test accuracies printed side by side.
2. **Colab-friendly, guarded:** the same CNN on real MNIST via torchvision
   (4,000-image subset, 2 epochs; skips with a message without internet).
3. **Colab-friendly, guarded:** transfer learning — pretrained ResNet18,
   backbone frozen, 10-class head trained 1 epoch on a 2,000-image CIFAR-10
   subset; prints the trainable-parameter ratio.

## Tools

- Python 3.10+, PyTorch, scikit-learn (digits data is offline).
- torchvision for the optional MNIST/CIFAR-10 cells (internet required).
- CPU is fine for the offline core; free Colab GPU comfortable for the
  optional cells.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| CS231n lecture playlist (CNNs, architectures, training) | Stanford | https://www.youtube.com/playlist?list=PL3FW7Lu3i5JvHM8ljYj-zLfQRF3EO8sYv |
| But what is a neural network? (visual NN foundations) | 3Blue1Brown | https://www.youtube.com/watch?v=aircAruvnKk |
| ResNet paper review (fallback if the playlist link moves) | Yannic Kilcher | Channel: Yannic Kilcher — search: "ResNet paper review" |

## Exercises

1. **Kernel zoo** — Following the stage-1 Sobel demo, push blur, vertical-edge, and identity kernels through `F.conv2d` on 8x8 digit images and print feature-map shapes and activation statistics for each. Verify the output-size formula by hand for padding=1/stride=1 versus padding=0/stride=2, and state what each configuration does to spatial resolution.
2. **Augmentation ablation** — Retrain the `SmallCNN` on sklearn digits with small random rotations and translations added on the fly, holding seeds and the 6-epoch budget fixed. Compare test accuracy against the unaugmented CNN and the flat MLP baseline, and explain why horizontal flips — helpful for cats — would be the wrong augmentation for digits.
3. **Frozen head vs fine-tune** — Extend the guarded ResNet18 cell on the 2,000-image CIFAR-10 subset with a second regime that unfreezes `layer4` and trains it at a 10x smaller learning rate. Print the trainable-parameter ratio and test accuracy for both regimes, and argue which one you would ship under free-tier compute.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Digit detector** — build a CNN on sklearn digits that beats a flat MLP
baseline, run an augmentation ablation, and write a report that includes
receptive-field reasoning for your architecture — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`17-convolutional-neural-networks.ipynb`](17-convolutional-neural-networks.ipynb) — conv demo + CNN lab (offline core, guarded extras)
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "Digit detector" project spec

## Further reading

- ResNet paper (He et al., 2015, "Deep Residual Learning for Image
  Recognition"): https://arxiv.org/abs/1512.03385
- PyTorch tutorials — the CIFAR-10 training walkthrough:
  https://pytorch.org/tutorials/
