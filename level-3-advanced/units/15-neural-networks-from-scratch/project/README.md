# Unit 15 Project — Deep micrograd

## Goal

Build a **scalar autograd engine** in pure Python — the same idea Karpathy's
micrograd teaches in video form — and use it to train a tiny neural network on
XOR. When you finish, `.backward()` will hold no mystery: you will have
implemented it, topological sort and all.

## Dataset

XOR truth table (no downloads needed):

| x1 | x2 | y |
|----|----|---|
| 0  | 0  | 0 |
| 0  | 1  | 1 |
| 1  | 0  | 1 |
| 1  | 1  | 0 |

This 4-point dataset is the perfect test: a linear model provably cannot
solve it, so success proves your engine + network + training loop are all
correct.

## Requirements

- [ ] Implement a `Value` class wrapping a single float, with `data`, `grad`,
      `_prev` (children), and `_backward` (closure).
- [ ] Support at least: `__add__`, `__mul__`, `__neg__` (so `sub` works),
      `tanh` or `relu`, and `__truediv__` by a constant (for learning-rate-free
      loss scaling, optional).
- [ ] Implement `backward()`: topologically sort the graph from the output,
      seed `grad = 1.0`, and call each node's `_backward` in reverse order.
- [ ] Verify correctness: reproduce the numeric example from the video/README
      (e.g., `a = Value(2.0)`, `b = Value(3.0)`, `d = a*b + b`, check
      `d.grad == 1`, `a.grad == 3`, `b.grad == 5` after backward).
- [ ] Build an `MLP` of `Layer`s of `Neuron`s on top of `Value` (2 hidden
      units is enough for XOR).
- [ ] Train on XOR with manual gradient descent: loop `forward -> loss.backward()
      -> p.data -= lr * p.grad`, zeroing grads each step.
- [ ] Print loss and all-4-points accuracy every 20 epochs; reach 4/4 accuracy.
- [ ] Write the README described in Deliverables explaining the value/backward
      graph with at least one hand-drawn (or ASCII) computation graph.
- [ ] Seed everything (`random.seed(42)`) so your README numbers are
      reproducible.

## Deliverables

1. `engine.py` — the `Value` class with `backward()`.
2. `nn.py` — `Neuron`, `Layer`, `MLP` built on `Value`.
3. `train_xor.py` — training script that prints progress and final accuracy.
4. `README.md` — explains: what a Value node stores, how `_backward` closures
   attach gradients to children, why topological order matters, and a worked
   numeric example of a backward pass (your own, not copied).
5. Output of the training run pasted into the README (loss curve as text is fine).

## Rubric

| Criterion | Points |
|---|---|
| `Value` correctness (ops, closures, grad accumulation) | 25 |
| `backward()` correctness incl. topological order | 20 |
| Verification example matches hand-computed gradients | 15 |
| XOR trains to 4/4 accuracy with the engine | 20 |
| README quality: graph explanation + own worked example | 15 |
| Code quality: seeded, readable, no dead code | 5 |
| **Total** | **100** |
