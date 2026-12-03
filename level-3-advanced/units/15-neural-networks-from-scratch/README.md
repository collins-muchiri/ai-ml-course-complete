# Unit 15 — Neural Networks from Scratch

**Level 3 · Unit 15 · Est. 12 h · Prerequisites: Unit 08**

## Overview

You already know how to train models with scikit-learn. Now you open the box:
in this unit you build a neural network — forward pass, loss, backpropagation,
gradient descent — in pure NumPy, with no framework to hide behind. This is
the unit where "deep learning" stops being a black box. Everything later in
Level 3 (PyTorch, CNNs, transformers) is a variation on the machinery you
build here, which is why this lab is deliberately small enough to run in
seconds and to be executed automatically in CI.

## Learning objectives

By the end of this unit you can:

- Explain what a perceptron is and why stacking linear layers without
  nonlinearity collapses into a single linear model.
- Write a multi-layer perceptron's forward pass as matrix multiplication
  (batched affine layers, ReLU, softmax).
- Derive backpropagation for a 2-layer network by hand using the chain rule.
- Implement the backward pass in NumPy and verify it with numerical gradient
  checking.
- Choose between activation functions (ReLU, sigmoid, tanh, softmax) and
  losses (MSE vs cross-entropy) and say why.
- Diagnose learning-rate problems from loss curves (too big: divergence; too
  small: crawl).
- Explain why He initialization matters for ReLU networks.
- Articulate what autograd frameworks like PyTorch automate, and why Unit 16
  will feel easy after this unit.

## Theory

**From perceptron to multi-layer.** A perceptron computes a weighted sum and
thresholds it; it can only draw straight lines. The XOR function proved in
1969 that a single such unit cannot even represent simple non-linear problems,
which froze neural network research for a decade. The fix is layers: hidden
units learn intermediate features, and the output layer combines them.

**Why nonlinearity is required.** Two stacked linear maps are one linear map:
`X @ W1 @ W2 == X @ (W1 @ W2)`. Without a nonlinearity between them, a
"deep" network is exactly as limited as a single linear layer. The nonlinearity
between layers is the entire source of expressive power.

**Activations.** ReLU `max(0, x)` is the default: cheap, non-saturating for
positive inputs, and its derivative is an indicator function. Sigmoid squashes
to (0, 1) but saturates — gradients vanish at both tails — and is now mostly
used for binary outputs. Tanh squashes to (-1, 1) and is zero-centered but also
saturates. Softmax converts a vector of logits into a probability distribution
and is used at classification outputs.

**Forward pass as matrix math.** For a batch `X (N, d_in)`: `Z1 = X @ W1 + b1`,
`A1 = relu(Z1)`, `Z2 = A1 @ W2 + b2`, `P = softmax(Z2)`. Every "layer" is an
affine map plus an elementwise nonlinearity. Batching is just stacking rows —
the same code trains on one sample or one million.

**Losses.** MSE regresses toward the mean of targets and pairs poorly with
softmax outputs (vanishing gradients at the extremes). Cross-entropy with
softmax collapses during differentiation to `dL/dZ = (P - onehot(y)) / N` —
clean, strong gradients, which is why it is the classification default.

**Backprop as chain rule.** Backpropagation is the chain rule organized
backwards through the computation graph, reusing forward-pass intermediates.
That reuse is why it costs roughly twice a forward pass regardless of the
number of parameters. The ReLU derivative `1[Z1 > 0]` is where dead neurons
(and gradient flow problems) live.

**Gradient descent and learning rate.** `param -= lr * grad`. Too large a
learning rate diverges or oscillates; too small crawls. Watch the loss curve
before touching anything else. Full-batch, mini-batch, and stochastic
gradient descent differ only in how many samples each gradient estimate uses.

**Numerical gradient checking.** `(L(w+eps) - L(w-eps)) / (2*eps)` estimates
any gradient to float64 precision. If your analytic backprop matches the
numerical estimate to ~1e-8, it is correct; if it matches to ~1e-2, you have
a bug. This is the deepest debugging habit in the craft.

**Why frameworks exist.** Autograd (PyTorch, JAX, micrograd) records the graph
of operations at runtime and applies the chain rule automatically. After
hand-deriving backprop once, you understand exactly what `.backward()` is
doing — and you can debug it when it lies.

## Lab walkthrough

The notebook `15-neural-networks-from-scratch.ipynb` is a **smoke lab**: pure NumPy, no plots, no
downloads, executed automatically in CI, running in under a minute.

1. **Setup** — imports, seed 42, timer.
2. **Network + forward pass** — He initialization, batched forward with a
   numerically stable softmax, cross-entropy loss.
3. **Backprop by hand** — the chain-rule derivation in comments, then the
   ~20-line `backward()` implementation.
4. **Numerical gradient check** — central differences over every parameter of
   a tiny network; prints `max |analytic - numeric|` (~1e-11) and asserts it
   is tiny.
5. **Training** — XOR (the sanity problem) and the two-spiral dataset (the
   non-linear boundary problem), full-batch gradient descent, accuracy printed
   every 100 epochs, final spiral accuracy asserted > 95%.

## Tools

- Python 3.10+, NumPy only (already in the Level 1 environment).
- No GPU, no internet, no plotting libraries required.
- For the project: any text editor; the scalar autograd engine is pure Python.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| But what is a neural network? | 3Blue1Brown | https://www.youtube.com/watch?v=aircAruvnKk |
| Gradient descent, how do neural networks learn? | 3Blue1Brown | https://www.youtube.com/watch?v=IHZwWFHWa-w |
| Backpropagation, intuitively | 3Blue1Brown | https://www.youtube.com/watch?v=Ilg3gGewQ5U |
| Backpropagation calculus | 3Blue1Brown | https://www.youtube.com/watch?v=tIeHLnjs5U8 |
| Micrograd: spelling-out intro to neural networks (build autograd live) | Andrej Karpathy | https://www.youtube.com/watch?v=VMj-3S1tku0 |

## Exercises

1. **Tanh backward + gradient check** — Swap ReLU for tanh in the lab's NumPy network, re-derive the backward pass by hand (the hidden-gradient term becomes `1 - A1²`), and re-run the stage-4 numerical gradient check. Confirm the analytic and numeric gradients still agree to ~1e-11, and add a comment where the dead-ReLU indicator `1[Z1 > 0]` logic changed.
2. **Learning-rate stress test** — Retrain the two-spiral network with full-batch gradient descent at learning rates {0.01, 0.1, 1.0, 10.0}, printing final loss and spiral accuracy for each. Identify which rate diverges and which crawls, then justify in one sentence the default you would keep.
3. **Smallest network that clears 95%** — Run a width/depth ablation on the two-spiral problem (hidden widths 4, 8, 16, 32 across one vs two hidden layers) and find the smallest architecture that still passes the lab's >95% accuracy assertion. Explain the result using the Theory section: why stacked linear layers collapse into one linear map, and why the nonlinearity carries the expressive power.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Deep micrograd** — build a scalar autograd engine in pure Python: a `Value`
class that records every operation into a graph, supports `+`, `*`, `tanh`,
and `relu`, and computes gradients for the whole graph with one `backward()`
call. Then train a tiny 2-layer network on XOR using only your engine. The
project README walks through the value/backward graph in detail — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`15-neural-networks-from-scratch.ipynb`](15-neural-networks-from-scratch.ipynb) — the NumPy smoke lab (offline, CI-executed)
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "Deep micrograd" project spec

## Further reading

- Andrej Karpathy, micrograd — the ~100-line autograd engine this unit's
  project is modeled on: https://github.com/karpathy/micrograd
- Michael Nielsen, *Neural Networks and Deep Learning* (free online book; the
  best slow-motion treatment of backprop ever written):
  http://neuralnetworksanddeeplearning.com/
