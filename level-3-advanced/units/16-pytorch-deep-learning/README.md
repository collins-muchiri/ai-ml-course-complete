# Unit 16 — PyTorch Deep Learning

**Level 3 · Unit 16 · Est. 12 h · Prerequisites: Unit 15**

## Overview

Unit 15 taught you what a neural network *is*; this unit teaches how the
industry actually builds one. PyTorch is the dominant research and
production framework: tensors instead of NumPy arrays, autograd instead of
hand-derived gradients, `nn.Module` instead of loose dictionaries. You will
rebuild the Unit 15 skills — datasets, models, training loops, checkpoints —
in idiomatic PyTorch, entirely on an offline dataset, on CPU or a free Colab
GPU. If PyTorch is not installed, the lab degrades gracefully: it prints
install instructions instead of crashing.

## Learning objectives

By the end of this unit you can:

- Explain what a tensor is, how devices (CPU/GPU/MPS) work, and why model and
  inputs must live on the same device.
- Describe how autograd builds a dynamic graph and what `loss.backward()` and
  `optimizer.step()` actually do.
- Define a model with `nn.Module` (and `nn.Sequential`).
- Implement a `Dataset` (`__len__`/`__getitem__`) and use `DataLoader` with
  batching and shuffling.
- Write the canonical 5-step training loop from memory
  (zero_grad -> forward -> loss -> backward -> step).
- Use `model.train()` / `model.eval()` correctly and say which layers care.
- Apply the overfit-a-single-batch debugging protocol before any real run.
- Save and restore checkpoints with `state_dict` and explain why that format
  is preferred over pickling whole models.
- Compare SGD, SGD+momentum, and Adam, and sketch when each is appropriate.

## Theory

**Tensors.** A tensor is a multi-dimensional array with two superpowers over
NumPy: a `device` (computation runs on CPU, CUDA GPU, or Apple MPS) and
optional `requires_grad`, which tells autograd to track operations. Moving
data with `.to(device)` is explicit on purpose — data transfer is a real cost
and you should know where every tensor lives.

**The autograd graph.** Every operation on tracked tensors records itself into
a dynamic graph. `loss.backward()` walks that graph in reverse (the chain
rule, exactly as in Unit 15) and accumulates into each leaf's `.grad`.
`optimizer.zero_grad()` exists because gradients *accumulate* by design —
forgetting it silently sums gradients across steps, a classic bug.

**`nn.Module`.** The model contract: register sublayers and parameters in
`__init__`, define data flow in `forward`. Modules nest (a Sequential inside
a Module inside a Module), and `model.parameters()` walks the whole tree —
this is what optimizers and `state_dict` iterate over.

**Datasets and DataLoaders.** `Dataset` answers "what is sample i";
`DataLoader` answers "how do samples become shuffled batches". Separating
them means the same model trains on tensors, images, or remote rows with no
changes to the loop. `shuffle=True` reshuffles every epoch; deterministic
runs need both a seed and, for GPU ops, care about nondeterministic kernels.

**Optimizers.** SGD steps in the raw gradient direction. Momentum adds a
velocity term that damps oscillation and accelerates through ravines.
Adam (Kingma & Ba, 2014; linked in Further Reading) keeps running estimates
of the first and second moments of the gradient and adapts a per-parameter
step size — a robust default at lr ~1e-3 for small models and ~5e-5 for
fine-tuning pretrained transformers (Unit 20).

**Training-loop anatomy.** Five lines, always the same: zero the grads,
forward, compute loss, backward, step. Everything else (logging, scheduling,
validation) hangs off this skeleton.

**train()/eval() modes.** `Dropout` randomly zeroes activations during
training but must be disabled at evaluation; `BatchNorm` uses batch
statistics while training and running statistics at inference. Calling
`model.eval()` before validation (and `torch.no_grad()`) is not optional.

**The overfit-a-single-batch trick.** Before training for real, memorize one
batch. A correct loop drives the loss to ~0 in a few hundred steps. If it
cannot, your bug is in code — not in hyperparameters. This single habit
saves hours of blind tuning.

**Weight initialization.** Same story as Unit 15: default PyTorch inits are
sane; for custom stacks use Kaiming/He for ReLU layers and Xavier for
tanh/sigmoid. Poor init shows up as loss that never moves or activations
that explode layer by layer.

**Saving/loading.** `torch.save(model.state_dict(), path)` stores parameter
tensors, not pickled classes — more robust to refactors, portable across
devices, and exactly the mechanism transfer learning (Unit 17) uses to load
pretrained backbones. Load with `load_state_dict(..., map_location=...)`.

**LR schedules, briefly.** Step decay, cosine decay, and warmup change the
learning rate during training. You only need the concept now: the rate is a
schedule, not a constant; Unit 20 uses warmup implicitly through `Trainer`.

## Lab walkthrough

`16-pytorch-deep-learning.ipynb` trains an MLP on sklearn's `digits` dataset (1,797 8x8
images, shipped with scikit-learn — offline) in 5 stages, each guarded so the
whole notebook degrades to skip messages without PyTorch:

1. **Guarded imports + seeds** — torch import in try/except with install
   instructions; device auto-detection (cuda > mps > cpu); `torch.manual_seed(42)`.
2. **Data** — train/test split with `random_state=42`, a `DigitsDataset`
   class, `DataLoader`s, and a printed batch-shape sanity check.
3. **Model + overfit-a-single-batch** — `MLP(64 -> 64 -> 10)` and a 200-step
   memorization run on 32 samples, asserted to reach near-zero loss.
4. **Real training** — 10 epochs (CPU-friendly), weighted epoch loss, test
   accuracy asserted > 90% (typically ~96%).
5. **Checkpoint round trip** — `state_dict` saved to a temp file, reloaded
   into a fresh model, accuracies asserted identical.

## Tools

- Python 3.10+, PyTorch (CPU build suffices: `pip install torch`),
  scikit-learn (for the offline digits data only).
- Optional: Google Colab free GPU — the notebook auto-detects it.
- The repo's `setup/setup_env.sh --full` installs torch.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| PyTorch full course (zero-to-hero style, long) | freeCodeCamp | https://www.youtube.com/watch?v=V_xro1bcAuA |
| Micrograd: spelled-out intro to neural networks (watch first if you skipped Unit 15) | Andrej Karpathy | https://www.youtube.com/watch?v=VMj-3S1tku0 |

## Exercises

1. **Sabotage the training loop** — Comment out `optimizer.zero_grad()` in the stage-4 loop on the digits MLP and observe the damage to loss and test accuracy over the 10 epochs. Explain the failure using autograd's gradient accumulation, restore the line, and confirm the ~96% test accuracy returns.
2. **Optimizer shootout** — Train the same `MLP(64 -> 64 -> 10)` on the digits split with SGD, SGD+momentum 0.9, and Adam under identical seeds and epochs, logging weighted epoch loss and final test accuracy for each. Report which optimizer you would default to for a small model and why Adam's ~1e-3 learning rate makes it a robust choice.
3. **Resumable checkpointing** — Extend the stage-5 round trip into a true mid-training resume: after epoch 5, save the model and optimizer `state_dict`s, rebuild a fresh model, load with `map_location`, and continue training to epoch 10. Assert the resumed run reaches the same final test accuracy as the uninterrupted run.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**From scratch to torch** — port your Unit 15 NumPy MLP (or the lab's) to
PyTorch on the same two-spiral data, run both side by side under identical
seeds and epochs, and write migration notes explaining what mapped 1:1, what
shrank to nothing (your backward pass becomes one line), and what you gained
(device handling, batching, free gradients) — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`16-pytorch-deep-learning.ipynb`](16-pytorch-deep-learning.ipynb) — the PyTorch lab (offline data; guarded cells)
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "From scratch to torch" project spec

## Further reading

- PyTorch documentation: https://pytorch.org/docs/stable/
- PyTorch official tutorials (60-minute blitz is the classic entry): https://pytorch.org/tutorials/
- Adam paper (Kingma & Ba, 2014): https://arxiv.org/abs/1412.6980
